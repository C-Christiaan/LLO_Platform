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