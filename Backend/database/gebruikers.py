import mysql.connector
from database.koppeling.verbinding import maak_verbinding


class EmailBestaatAl(Exception):
    pass


def _schoon(tekst):
    return (tekst or "").strip()


def get_gebruiker(gebruiker_id: int):
    """De huidige gegevens van één gebruiker (of None als hij niet bestaat)."""
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT User_id AS id, Username AS naam, Role AS rol, BedrijfsNaam AS bedrijf
            FROM `User`
            WHERE User_id = %s
            """,
            (gebruiker_id,),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()


def get_gebruiker_op_email(email: str):
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT User_id AS id, Username AS naam, Role AS rol, PasswordHash AS wachtwoord_hash
            FROM `User`
            WHERE Email = %s
            """,
            (email,),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()


def get_alle_gebruikers():
    """Voor de beheerder: alle gebruikers met de datum van hun nieuwste rapport."""
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT u.User_id AS id, u.Username AS naam, u.Email AS email, u.Role AS rol,
                   u.BedrijfsNaam AS bedrijf,
                   DATE_FORMAT(MAX(r.RapportDatum), '%d-%m-%Y') AS rapportdatum
            FROM `User` u
            LEFT JOIN TMARapport r ON r.User_id = u.User_id
            GROUP BY u.User_id, u.Username, u.Email, u.Role, u.BedrijfsNaam
            ORDER BY u.Username
            """
        )
        return cursor.fetchall()
    finally:
        verbinding.close()


def get_medewerkers(bedrijf: str):
    """Voor de werkgever: alleen de werknemers van dit bedrijf."""
    bedrijf = _schoon(bedrijf)
    if not bedrijf:  # zonder bedrijfsnaam mag je niemand zien
        return []
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT u.User_id AS id, u.Username AS naam, u.Email AS email,
                   DATE_FORMAT(MAX(r.RapportDatum), '%d-%m-%Y') AS rapportdatum
            FROM `User` u
            LEFT JOIN TMARapport r ON r.User_id = u.User_id
            WHERE u.Role = 'werknemer' AND u.BedrijfsNaam = %s
            GROUP BY u.User_id, u.Username, u.Email
            ORDER BY u.Username
            """,
            (bedrijf,),
        )
        return cursor.fetchall()
    finally:
        verbinding.close()


def get_medewerker(medewerker_id: int, bedrijf: str):
    """Geeft de werknemer alleen terug als hij bij dit bedrijf hoort, anders None."""
    bedrijf = _schoon(bedrijf)
    if not bedrijf:
        return None
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT User_id AS id, Username AS naam
            FROM `User`
            WHERE User_id = %s AND Role = 'werknemer' AND BedrijfsNaam = %s
            """,
            (medewerker_id, bedrijf),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()


def get_paspoorthouder(gebruiker_id: int):
    """Voor de beheerder: elke gebruiker die een paspoort kan hebben (dus geen beheerders)."""
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT User_id AS id, Username AS naam
            FROM `User`
            WHERE User_id = %s AND Role IN ('werknemer', 'werkgever')
            """,
            (gebruiker_id,),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()
        

def maak_gebruiker(naam: str, email: str, rol: str, wachtwoord_hash: str, bedrijf: str | None = None) -> int:
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor()
        cursor.execute(
            """
            INSERT INTO `User` (Username, Role, BedrijfsNaam, Email, PasswordHash, CreatedAt)
            VALUES (%s, %s, %s, %s, %s, CURDATE())
            """,
            (naam, rol, _schoon(bedrijf) or None, email, wachtwoord_hash),
        )
        verbinding.commit()
        return cursor.lastrowid
    except mysql.connector.IntegrityError as fout:
        if fout.errno == 1062:  # dubbel e-mailadres
            raise EmailBestaatAl() from fout
        raise
    finally:
        verbinding.close()


def stel_wachtwoord_in(email: str, wachtwoord_hash: str) -> bool:
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor()
        cursor.execute(
            "UPDATE `User` SET PasswordHash = %s WHERE Email = %s",
            (wachtwoord_hash, email),
        )
        verbinding.commit()
        return cursor.rowcount > 0
    finally:
        verbinding.close()