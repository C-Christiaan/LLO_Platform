import mysql.connector

from database.koppeling.verbinding import maak_verbinding


class EmailBestaatAl(Exception):
    pass


NAAM_SQL = """
COALESCE(
    NULLIF(
        TRIM(CONCAT_WS(' ', NULLIF({prefix}Voornaam, ''), NULLIF({prefix}Achternaam, ''))),
        ''
    ),
    {prefix}Username
)
"""


def _naam_select(prefix=""):
    return NAAM_SQL.format(prefix=prefix)


def _schoon(tekst):
    return (tekst or "").strip()


def get_gebruiker(gebruiker_id: int):
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            f"""
            SELECT User_id AS id,
                   {_naam_select()} AS naam,
                   Voornaam AS voornaam,
                   Achternaam AS achternaam,
                   Role AS rol,
                   BedrijfsNaam AS bedrijf,
                   Email AS email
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
            f"""
            SELECT User_id AS id,
                   {_naam_select()} AS naam,
                   Voornaam AS voornaam,
                   Achternaam AS achternaam,
                   Role AS rol,
                   PasswordHash AS wachtwoord_hash
            FROM `User`
            WHERE Email = %s
            """,
            (email,),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()


def get_alle_gebruikers():
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            f"""
            SELECT u.User_id AS id,
                   {_naam_select("u.")} AS naam,
                   u.Voornaam AS voornaam,
                   u.Achternaam AS achternaam,
                   u.Email AS email,
                   u.Role AS rol,
                   u.BedrijfsNaam AS bedrijf,
                   DATE_FORMAT(MAX(r.RapportDatum), '%d-%m-%Y') AS rapportdatum
            FROM `User` u
            LEFT JOIN TMARapport r ON r.User_id = u.User_id
            GROUP BY
                u.User_id, u.Username, u.Voornaam, u.Achternaam,
                u.Email, u.Role, u.BedrijfsNaam
            ORDER BY u.Voornaam, u.Achternaam
            """
        )
        return cursor.fetchall()
    finally:
        verbinding.close()


def get_medewerkers(bedrijf: str):
    bedrijf = _schoon(bedrijf)
    if not bedrijf:
        return []

    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            f"""
            SELECT u.User_id AS id,
                   {_naam_select("u.")} AS naam,
                   u.Voornaam AS voornaam,
                   u.Achternaam AS achternaam,
                   u.Email AS email,
                   DATE_FORMAT(MAX(r.RapportDatum), '%d-%m-%Y') AS rapportdatum
            FROM `User` u
            LEFT JOIN TMARapport r ON r.User_id = u.User_id
            WHERE u.Role = 'werknemer' AND u.BedrijfsNaam = %s
            GROUP BY
                u.User_id, u.Username, u.Voornaam, u.Achternaam, u.Email
            ORDER BY u.Voornaam, u.Achternaam
            """,
            (bedrijf,),
        )
        return cursor.fetchall()
    finally:
        verbinding.close()


def get_medewerker(medewerker_id: int, bedrijf: str):
    bedrijf = _schoon(bedrijf)
    if not bedrijf:
        return None

    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            f"""
            SELECT User_id AS id,
                   {_naam_select()} AS naam,
                   Voornaam AS voornaam,
                   Achternaam AS achternaam
            FROM `User`
            WHERE User_id = %s
              AND Role = 'werknemer'
              AND BedrijfsNaam = %s
            """,
            (medewerker_id, bedrijf),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()


def get_paspoorthouder(gebruiker_id: int):
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            f"""
            SELECT User_id AS id,
                   {_naam_select()} AS naam,
                   Voornaam AS voornaam,
                   Achternaam AS achternaam
            FROM `User`
            WHERE User_id = %s
              AND Role IN ('werknemer', 'werkgever')
            """,
            (gebruiker_id,),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()


def maak_gebruiker(
    voornaam: str,
    achternaam: str,
    email: str,
    rol: str,
    wachtwoord_hash: str,
    bedrijf: str | None = None,
) -> int:
    voornaam = _schoon(voornaam)
    achternaam = _schoon(achternaam)
    naam = f"{voornaam} {achternaam}".strip()

    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor()
        cursor.execute(
            """
            INSERT INTO `User`
                (Username, Voornaam, Achternaam, Role, BedrijfsNaam,
                 Email, PasswordHash, CreatedAt)
            VALUES (%s, %s, %s, %s, %s, %s, %s, CURDATE())
            """,
            (
                naam,
                voornaam,
                achternaam,
                rol,
                _schoon(bedrijf) or None,
                email,
                wachtwoord_hash,
            ),
        )
        verbinding.commit()
        return cursor.lastrowid
    except mysql.connector.IntegrityError as fout:
        if fout.errno == 1062:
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


def werk_gebruiker_bij(
    gebruiker_id: int,
    voornaam: str,
    achternaam: str,
    email: str,
) -> None:
    voornaam = _schoon(voornaam)
    achternaam = _schoon(achternaam)
    email = _schoon(email).lower()
    naam = f"{voornaam} {achternaam}".strip()

    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor()
        cursor.execute(
            """
            UPDATE `User`
            SET Username = %s,
                Voornaam = %s,
                Achternaam = %s,
                Email = %s
            WHERE User_id = %s
            """,
            (naam, voornaam, achternaam, email, gebruiker_id),
        )
        verbinding.commit()
    except mysql.connector.IntegrityError as fout:
        if fout.errno == 1062:
            raise EmailBestaatAl() from fout
        raise
    finally:
        verbinding.close()
