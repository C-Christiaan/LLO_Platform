from database.koppeling.verbinding import maak_verbinding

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