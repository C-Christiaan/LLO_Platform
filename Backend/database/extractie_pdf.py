import json

from database.koppeling.verbinding import maak_verbinding


def sla_pdf_extractie_op(upload_id, schema_versie_id, resultaat):
    verbinding = maak_verbinding()
    cursor = verbinding.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO PdfExtractie
                (Upload_id, SchemaVersie_id, UitgevoerdOp, ResultaatJSON)
            VALUES (%s, %s, NOW(), %s)
            """,
            (
                upload_id,
                schema_versie_id,
                json.dumps(resultaat, ensure_ascii=False),
            ),
        )
        verbinding.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        verbinding.close()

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
            if isinstance(rij["ResultaatJSON"], (str, bytes, bytearray)):
                rij["ResultaatJSON"] = json.loads(rij["ResultaatJSON"])

        return rijen
    finally:
        cursor.close()
        verbinding.close()