from database.koppeling.verbinding import maak_verbinding


def maak_rapport_aan(gebruiker_id: int, naam: str) -> int:
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor()
        cursor.execute(
            """
            INSERT INTO TMARapport (User_id, RapportDatum, NaamOpRapport, CreatedAt)
            VALUES (%s, CURDATE(), %s, CURDATE())
            """,
            (gebruiker_id, naam),
        )
        verbinding.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        verbinding.close()


def werk_rapportnaam_bij(rapport_id: int, naam: str):
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor()
        cursor.execute(
            "UPDATE TMARapport SET NaamOpRapport = %s WHERE Rapport_id = %s",
            (naam, rapport_id),
        )
        verbinding.commit()
    finally:
        cursor.close()
        verbinding.close()


def get_rapport_overzicht(gebruiker_id: int):
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT u.Username AS gebruikersnaam,
                   r.NaamOpRapport AS naam,
                   DATE_FORMAT(r.RapportDatum, '%%d-%%m-%%Y') AS datum
            FROM TMARapport r
            JOIN `User` u ON u.User_id = r.User_id
            WHERE u.User_id = %s
            ORDER BY r.RapportDatum DESC
            LIMIT 1
            """,
            (gebruiker_id,),
        )
        return cursor.fetchone()
    finally:
        verbinding.close()
