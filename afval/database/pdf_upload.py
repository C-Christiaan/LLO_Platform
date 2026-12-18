from database.koppeling.verbinding import maak_verbinding


def sla_pdf_upload_op(gebruiker_id, rapport_id, bron, bestandsnaam, opslagpad):
    verbinding = maak_verbinding()
    cursor = verbinding.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO PdfUpload
                (User_id, Rapport_id, Bron, Bestandsnaam, PdfOpslagsleutel, OntvangenOp)
            VALUES (%s, %s, %s, %s, %s, NOW())
            """,
            (gebruiker_id, rapport_id, bron, bestandsnaam, opslagpad),
        )
        verbinding.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        verbinding.close()