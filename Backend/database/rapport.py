from database.koppeling.verbinding import maak_verbinding

def get_rapport_overzicht(gebruiker_id: int):
    verbinding = maak_verbinding()
    try:
        cursor = verbinding.cursor(dictionary=True)
        cursor.execute("""...""", (gebruiker_id,))
        return cursor.fetchone()
    finally:
        verbinding.close()