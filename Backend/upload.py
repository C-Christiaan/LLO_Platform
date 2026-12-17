from typing import Optional
from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from fastapi.responses import RedirectResponse
from pdf_reader import lees_pdf
from tma_parser import parse_competentiepaspoort, parse_kandidaatrapport
from database.pdf_upload import sla_pdf_upload_op
from database.extractie_pdf import sla_pdf_extractie_op
from database.rapport import maak_rapport_aan

router = APIRouter()


@router.post("/uploadfile/")
async def create_upload_file(
    file: UploadFile = File(...),
    competentie_file: Optional[UploadFile] = File(None),
    gebruiker_id: int = Form(...),
):
    """Read the candidate report and, when provided, its competency report."""
    uploads = [("kandidaatrapport", file), ("competentiepaspoort", competentie_file)]
    gelezen = {}

    for sleutel, upload in uploads:
        if upload is None:
            continue
        if not (upload.filename or "").lower().endswith(".pdf"):
            raise HTTPException(status_code=400, detail=f"{upload.filename} is geen PDF-bestand.")

        try:
            gelezen[sleutel] = lees_pdf(upload.file)
        except Exception as fout:
            raise HTTPException(status_code=400, detail=f"PDF uitlezen mislukt: {fout}") from fout

    kandidaat_paginas = gelezen["kandidaatrapport"]
    kandidaat = parse_kandidaatrapport(kandidaat_paginas)
    if not kandidaat["naam"]:
        raise HTTPException(
            status_code=400,
            detail="De kandidaatnaam kon niet uit de PDF worden gehaald.",
        )
    competenties = None
    bestandsnamen = {"kandidaatrapport": file.filename}

    if competentie_file is not None:
        competenties = parse_competentiepaspoort(gelezen["competentiepaspoort"])
        bestandsnamen["competentiepaspoort"] = competentie_file.filename

    rapport_id = maak_rapport_aan(gebruiker_id, kandidaat["naam"])
    upload_ids = {}

    for sleutel, upload in uploads:
        if upload is None:
            continue

        upload_ids[sleutel] = sla_pdf_upload_op(
            gebruiker_id=gebruiker_id,
            rapport_id=rapport_id,
            bron=sleutel,
            bestandsnaam=upload.filename,
            opslagpad="NIET_OPGESLAGEN",
        )

    run_ids = {}

    run_ids["kandidaatrapport"] = sla_pdf_extractie_op(
        upload_id=upload_ids["kandidaatrapport"],
        schema_versie_id=1,
        resultaat={"kandidaat": kandidaat},
    )

    if competenties is not None:
        run_ids["competentiepaspoort"] = sla_pdf_extractie_op(
            upload_id=upload_ids["competentiepaspoort"],
            schema_versie_id=1,
            resultaat={"talenten_en_competenties": competenties},
        )
    scores_per_dimensie = {
        dimensie: {
            talent: gegevens["score"]
            for talent, gegevens in onderdeel["talenten"].items()
        }
        for dimensie, onderdeel in kandidaat["dimensies"].items()
    }
    secties = {
        dimensie: onderdeel["toelichting"]
        for dimensie, onderdeel in kandidaat["dimensies"].items()
    }

    return RedirectResponse(url=f"/medewerker/{gebruiker_id}/paspoort.html", status_code=303)
