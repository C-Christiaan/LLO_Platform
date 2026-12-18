import logging
import re
import unicodedata
from pathlib import Path

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import RedirectResponse

from authenticatie import hash_wachtwoord
from database.gebruikers import (
    EmailBestaatAl,
    get_gebruiker,
    get_paspoorthouder,
    maak_gebruiker,
)
from database.rapportdata import sla_rapport_op
from pdf_reader import lees_pdf
from tma_parser import parse_competentiepaspoort, parse_kandidaatrapport


router = APIRouter()
logger = logging.getLogger(__name__)


def _genormaliseerde_naam(naam: str) -> str:
    basis = unicodedata.normalize("NFKD", naam or "").casefold()
    zonder_accents = "".join(
        teken for teken in basis if not unicodedata.combining(teken)
    )
    return re.sub(r"[^a-z0-9]+", " ", zonder_accents).strip()


def _bestandsnaam_past_bij(bestandsnaam: str, naam: str) -> bool:
    verwachte_naam = _genormaliseerde_naam(naam)
    bestandsnaam_zonder_extensie = _genormaliseerde_naam(Path(bestandsnaam).stem)
    return (
        bool(verwachte_naam)
        and f" {verwachte_naam} " in f" {bestandsnaam_zonder_extensie} "
    )


def _uploadfout(request: Request, bericht: str, formulier: dict | None = None):
    request.session["upload_fout"] = bericht
    if formulier:
        request.session["upload_formulier"] = formulier
    return RedirectResponse(url="/admin.html#upload", status_code=303)


@router.post("/uploadfile/")
async def create_upload_file(
    request: Request,
    kandidaatbestand: UploadFile | None = File(default=None),
    competentiebestand: UploadFile | None = File(default=None),
    accountmodus: str = Form(default="bestaand"),
    gebruiker_id: int | None = Form(default=None),
    voornaam: str = Form(default=""),
    achternaam: str = Form(default=""),
    email: str = Form(default=""),
    bedrijf: str = Form(default=""),
    wachtwoord: str = Form(default=""),
    wachtwoord2: str = Form(default=""),
):
    sessie_gebruiker_id = request.session.get("gebruiker_id")
    ingelogde = get_gebruiker(sessie_gebruiker_id) if sessie_gebruiker_id else None

    if not ingelogde:
        request.session.clear()
        return RedirectResponse(url="/", status_code=303)

    if ingelogde["rol"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Alleen een beheerder kan gebruikers en rapporten verwerken.",
        )

    rol = accountmodus if accountmodus in {"admin", "werkgever", "werknemer"} else ""
    formulier = {
        "accountmodus": accountmodus,
        "gebruiker_id": gebruiker_id,
        "voornaam": voornaam.strip(),
        "achternaam": achternaam.strip(),
        "email": email.strip(),
        "rol": rol,
        "bedrijf": bedrijf.strip(),
    }

    def toon_fout(bericht: str):
        return _uploadfout(request, bericht, formulier)

    if accountmodus not in {"bestaand", "admin", "werkgever", "werknemer"}:
        return toon_fout("Kies een rol of selecteer een bestaande gebruiker.")

    nieuwe_gebruiker = accountmodus != "bestaand"
    gebruiker_id_nieuw = None
    verwachte_naam = ""

    if nieuwe_gebruiker:
        voornaam = voornaam.strip()
        achternaam = achternaam.strip()
        email = email.strip().lower()
        bedrijf = bedrijf.strip()
        verwachte_naam = f"{voornaam} {achternaam}".strip()

        if not voornaam or not achternaam:
            return toon_fout("Vul de voor- en achternaam van de nieuwe gebruiker in.")
        if "@" not in email or "." not in email.split("@")[-1]:
            return toon_fout("Vul een geldig e-mailadres in.")
        if rol not in {"werknemer", "werkgever", "admin"}:
            return toon_fout("Kies een geldige rol.")
        if rol == "werkgever" and not bedrijf:
            return toon_fout("Vul een bedrijfsnaam in voor een werkgever.")
        if len(wachtwoord) < 8:
            return toon_fout("Het wachtwoord moet minimaal 8 tekens zijn.")
        if len(wachtwoord.encode("utf-8")) > 72:
            return toon_fout("Het wachtwoord mag maximaal 72 tekens zijn.")
        if wachtwoord != wachtwoord2:
            return toon_fout("De wachtwoorden zijn niet gelijk.")

        if rol in {"admin", "werkgever"}:
            try:
                maak_gebruiker(
                    voornaam,
                    achternaam,
                    email,
                    rol,
                    hash_wachtwoord(wachtwoord),
                    bedrijf if rol == "werkgever" else None,
                )
            except EmailBestaatAl:
                return toon_fout("Er bestaat al een gebruiker met dit e-mailadres.")
            except Exception:
                logger.exception("Nieuwe gebruiker zonder rapport kon niet worden aangemaakt")
                return toon_fout("De gebruiker kon niet worden aangemaakt. Probeer het opnieuw.")

            request.session["melding"] = f"Gebruiker {verwachte_naam} is aangemaakt."
            return RedirectResponse(url="/admin.html#gebruikers", status_code=303)

        gebruiker_id = None
    else:
        if not gebruiker_id:
            return toon_fout("Kies eerst de gebruiker bij wie dit rapport hoort.")

        try:
            kandidaat_account = get_paspoorthouder(gebruiker_id)
        except Exception:
            logger.exception("Gekozen gebruiker kon niet worden gecontroleerd")
            return toon_fout("De gekozen gebruiker kon niet worden gecontroleerd. Probeer het opnieuw.")

        if not kandidaat_account:
            return toon_fout("De gekozen gebruiker bestaat niet of kan geen paspoort hebben.")

        verwachte_naam = kandidaat_account["naam"]

    if not kandidaatbestand or not competentiebestand:
        return toon_fout(
            "Kies zowel het kandidaatrapport als het talenten- en competentiepaspoort."
        )

    uploads = (
        ("kandidaatrapport", kandidaatbestand),
        ("competentiepaspoort", competentiebestand),
    )
    gelezen = {}

    for sleutel, upload in uploads:
        bestandsnaam = upload.filename or ""
        soort_rapport = (
            "kandidaatrapport"
            if sleutel == "kandidaatrapport"
            else "talenten- en competentiepaspoort"
        )

        if not bestandsnaam.lower().endswith(".pdf"):
            return toon_fout(f"Kies voor {soort_rapport} een PDF-bestand.")

        if not _bestandsnaam_past_bij(bestandsnaam, verwachte_naam):
            return toon_fout(
                f"De bestandsnaam van {soort_rapport} moet de naam '{verwachte_naam}' bevatten."
            )

        try:
            gelezen[sleutel] = lees_pdf(upload.file)
        except Exception:
            logger.exception("PDF uitlezen mislukt voor %s", bestandsnaam)
            return toon_fout(
                f"{bestandsnaam} kon niet worden uitgelezen. Controleer of het een geldige PDF is."
            )

    try:
        kandidaat = parse_kandidaatrapport(gelezen["kandidaatrapport"])
    except Exception:
        logger.exception("Kandidaatrapport kon niet worden verwerkt")
        return toon_fout(
            "Het kandidaatrapport heeft een onverwachte indeling en kon niet worden verwerkt."
        )

    pdf_naam = kandidaat.get("naam")
    if not pdf_naam:
        return toon_fout("De kandidaatnaam kon niet uit het PDF-rapport worden gehaald.")

    if _genormaliseerde_naam(pdf_naam) != _genormaliseerde_naam(verwachte_naam):
        return toon_fout(
            f"Dit rapport is van '{pdf_naam}', maar je koos '{verwachte_naam}'. "
            "Controleer de gebruiker en de PDF's."
        )

    try:
        competenties = parse_competentiepaspoort(gelezen["competentiepaspoort"])
    except Exception:
        logger.exception("Competentiepaspoort kon niet worden verwerkt")
        return toon_fout(
            "Het talenten- en competentiepaspoort kon niet worden verwerkt. Controleer het PDF-bestand."
        )

    if nieuwe_gebruiker:
        try:
            gebruiker_id_nieuw = maak_gebruiker(
                voornaam,
                achternaam,
                email,
                rol,
                hash_wachtwoord(wachtwoord),
                bedrijf if rol == "werkgever" else None,
            )
            gebruiker_id = gebruiker_id_nieuw
        except EmailBestaatAl:
            return toon_fout("Er bestaat al een gebruiker met dit e-mailadres.")
        except Exception:
            logger.exception("Nieuwe gebruiker kon niet worden aangemaakt")
            return toon_fout("De gebruiker kon niet worden aangemaakt. Probeer het opnieuw.")

    bestandsnamen = {
        sleutel: upload.filename
        for sleutel, upload in uploads
    }

    try:
        sla_rapport_op(
            gebruiker_id=gebruiker_id,
            kandidaat=kandidaat,
            competenties=competenties,
            bestandsnamen=bestandsnamen,
        )
    except ValueError as fout:
        if gebruiker_id_nieuw:
            formulier["accountmodus"] = "bestaand"
            formulier["gebruiker_id"] = gebruiker_id_nieuw
            bericht = (
                f"Gebruiker {verwachte_naam} is aangemaakt, maar het rapport kon niet worden opgeslagen. "
                "De gebruiker is alvast geselecteerd; kies de PDF's opnieuw en verstuur ze nog een keer. "
                f"Details: {fout}"
            )
            return _uploadfout(request, bericht, formulier)
        return toon_fout(str(fout))
    except Exception:
        logger.exception("Rapport kon niet in de database worden opgeslagen")
        if gebruiker_id_nieuw:
            formulier["accountmodus"] = "bestaand"
            formulier["gebruiker_id"] = gebruiker_id_nieuw
            return _uploadfout(
                request,
                f"Gebruiker {verwachte_naam} is aangemaakt, maar het rapport kon niet worden opgeslagen. "
                "De gebruiker is alvast geselecteerd; kies de PDF's opnieuw en verstuur ze nog een keer.",
                formulier,
            )
        return toon_fout(
            "Het rapport kon niet worden opgeslagen. Controleer de databaseverbinding of vraag de beheerder om hulp."
        )

    request.session["melding"] = f"Het rapport van {verwachte_naam} is verwerkt."
    return RedirectResponse(
        url=f"/medewerker/{gebruiker_id}/paspoort.html",
        status_code=303,
    )
