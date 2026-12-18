import json

from database.koppeling.verbinding import maak_verbinding


def haal_extracties_op(rapport_id):
    verbinding = maak_verbinding()
    cursor = verbinding.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT pu.Bron, pe.ResultaatJSON
            FROM PdfUpload pu
            JOIN PdfExtractie pe ON pe.Upload_id = pu.Upload_id
            WHERE pu.Rapport_id = %s
            ORDER BY pe.Run_id DESC
            """,
            (rapport_id,),
        )

        rijen = cursor.fetchall()
        for rij in rijen:
            resultaat = rij["ResultaatJSON"]
            if isinstance(resultaat, (str, bytes, bytearray)):
                rij["ResultaatJSON"] = json.loads(resultaat)

        return rijen
    finally:
        cursor.close()
        verbinding.close()