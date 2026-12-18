from typing import Optional
from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import RedirectResponse
from pdf_reader import lees_pdf
from tma_parser import parse_competentiepaspoort, parse_kandidaatrapport
from database.rapportdata import sla_rapport_op
from database.gebruikers import get_gebruiker, get_paspoorthouder

router = APIRouter()


@router.post("/uploadfile/")
async def create_upload_file(
    request: Request,
    file: UploadFile = File(...),
    competentie_file: Optional[UploadFile] = File(None),
    gebruiker_id: int = Form(...),
):
    """Read the candidate report and, when provided, its competency report."""
    sessie_gebruiker_id = request.session.get("gebruiker_id")
    ingelogde = get_gebruiker(sessie_gebruiker_id) if sessie_gebruiker_id else None
    if not ingelogde:
        request.session.clear()
        return RedirectResponse(url="/", status_code=303)
    if ingelogde["rol"] != "admin":
        raise HTTPException(status_code=403, detail="Alleen een beheerder kan rapporten uploaden.")
    if not get_paspoorthouder(gebruiker_id):
        raise HTTPException(status_code=400, detail="Kies een geldige werknemer of werkgever.")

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

    if competentie_file is not None:
        competenties = parse_competentiepaspoort(gelezen["competentiepaspoort"])

    bestandsnamen = {
        sleutel: upload.filename
        for sleutel, upload in uploads
        if upload is not None
    }
    try:
        sla_rapport_op(
            gebruiker_id=gebruiker_id,
            kandidaat=kandidaat,
            competenties=competenties,
            bestandsnamen=bestandsnamen,
        )
    except ValueError as fout:
        raise HTTPException(status_code=400, detail=str(fout)) from fout

    return RedirectResponse(url=f"/medewerker/{gebruiker_id}/paspoort.html", status_code=303)
