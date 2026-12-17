from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from upload import router
from database.ophalen import get_alles_ophalen
from database.extractie_pdf import haal_extracties_op
from database.radar import bouw_radar

BASIS = Path(__file__).resolve().parent.parent  # de map LLO_Platform/

# Geen /docs en /openapi.json openbaar
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.include_router(router)

app.mount("/static", StaticFiles(directory=BASIS / "Frontend" / "static"), name="static")
templates = Jinja2Templates(directory=BASIS / "Frontend" / "templates")

# Alleen deze pagina's mogen geladen worden (naast index)
PAGINAS = {
    "persoonlijkheid",
    "talenten-dna",
    "competenties",
    "kwaliteiten",
    "communicatie",
    "werkomgeving",
    "leerstijl",
    "werkervaring",
    "opleidingen",
    "paspoort",
    "admin",
}

TMA_DIMENSIES = {
    "emotionele_balans": ("Emotionele balans", "#ee7552"),
    "motieven": ("Motieven", "#f8b500"),
    "sociale_talenten": ("Sociale talenten", "#aecd45"),
    "beinvloedende_talenten": ("Beïnvloedende talenten", "#d0408c"),
    "leidinggevende_talenten": ("Leidinggevende talenten", "#4fb47c"),
    "organisatorische_talenten": ("Organisatorische talenten", "#0083c8"),
}


def huidige_gebruiker_id():
    # Later: uit login/sessie. Nu tijdelijk vast.
    return 1


def basis_context(gebruiker_id: int):
    """Alles wat de frontend nodig heeft, in één oproep."""
    alles = get_alles_ophalen(gebruiker_id)
    if not alles:
        raise HTTPException(status_code=404, detail="Geen rapport gevonden")
    return alles


def toon_overzicht(request: Request):
    # index.html is de inlogpagina en heeft geen database-gegevens nodig
    return templates.TemplateResponse(request=request, name="index.html", context={})


@app.get("/", response_class=HTMLResponse)
def overzicht(request: Request):
    return toon_overzicht(request)


@app.get("/index.html", response_class=HTMLResponse)
def index_html(request: Request):
    return toon_overzicht(request)


@app.get("/{pagina}.html", response_class=HTMLResponse)
def pagina(request: Request, pagina: str):
    if pagina not in PAGINAS:
        raise HTTPException(status_code=404, detail="Pagina niet gevonden")

    context = basis_context(huidige_gebruiker_id())
    extracties = haal_extracties_op(context["rapport"]["id"])
    kandidaat_extractie = next(
        (
            extractie
            for extractie in extracties
            if extractie["Bron"] == "kandidaatrapport"
        ),
        None,
    )
    competentie_extractie = next(
        (
            extractie
            for extractie in extracties
            if extractie["Bron"] == "competentiepaspoort"
        ),
        None,
    )
    kandidaat_data = (
        kandidaat_extractie["ResultaatJSON"].get("kandidaat", {})
        if kandidaat_extractie
        else {}
    )
    competentie_data = (
        competentie_extractie["ResultaatJSON"].get(
            "talenten_en_competenties", {}
        )
        if competentie_extractie
        else {}
    ) or {}

    if pagina == "competenties":
        context["competentie_data"] = competentie_data

    talentbeschrijvingen = competentie_data.get("talentbeschrijvingen", {}) or {}
    dimensies = []
    radar_onderdelen = []
    alle_talenten = []
    for sleutel, dimensie in kandidaat_data.get("dimensies", {}).items():
        titel, kleur = TMA_DIMENSIES.get(sleutel, (sleutel, "#0083c8"))
        talenten = []
        for naam, gegevens in (dimensie.get("talenten") or {}).items():
            score = gegevens.get("score")
            talenten.append(
                {
                    "naam": naam,
                    "score": score,
                    "profiel": gegevens.get("profiel"),
                    "beschrijving": talentbeschrijvingen.get(naam),
                }
            )
            if score is not None:
                radar_onderdelen.append(
                    {"naam": naam, "cijfer": score, "groep": titel}
                )
                if score in (1, 2, 3, 7, 8, 9):
                    alle_talenten.append(
                        {
                            "naam": naam,
                            "profiel": gegevens.get("profiel"),
                            "cijfer": score,
                            "niveau": "hoog" if score >= 7 else "laag",
                        }
                    )

        if talenten:
            dimensies.append(
                {
                    "titel": titel,
                    "kleur": kleur,
                    "samenvatting": dimensie.get("samenvatting", []),
                    "talenten": talenten,
                }
            )

    context["tma_dimensies"] = dimensies
    context["communicatie_data"] = {
        "effectief": context.get("communicatie", []),
        "vermijden": [],
    }
    context["valkuilen"] = []
    context["pdf_leerstijl"] = context.get("leer", {}).get("alineas", [])
    context["pdf_ontwikkeling"] = []

    if kandidaat_extractie:
        context["radar"] = bouw_radar(radar_onderdelen)
        context["talenten"] = sorted(
            alle_talenten, key=lambda talent: (-talent["cijfer"], talent["naam"])
        )

        persoonlijkheid = kandidaat_data.get("persoonlijkheid", {})
        context["pers"] = {
            "alineas": persoonlijkheid.get("samenvatting", []),
            "consistentie": kandidaat_data.get("consistentiescore"),
        }
        context["kwaliteiten"] = kandidaat_data.get("kwaliteiten", [])
        context["valkuilen"] = kandidaat_data.get("valkuilen", [])
        context["communicatie_data"] = kandidaat_data.get(
            "communicatie", {"effectief": [], "vermijden": []}
        )
        context["werkomgeving"] = kandidaat_data.get("werkomgeving", [])
        context["pdf_leerstijl"] = kandidaat_data.get("leerstijl", [])
        context["pdf_ontwikkeling"] = kandidaat_data.get("ontwikkeling", [])

    competenties = competentie_data.get("competenties", [])
    if competentie_extractie:
        totaal_competenties = len(competenties)
        veel_talent = sum(
            1 for item in competenties if item.get("niveau") == "veel_talent"
        )
    else:
        totaal_competenties = context.get("comp", {}).get("totaal", 0)
        veel_talent = len(
            next(
                (
                    niveau["competenties"]
                    for niveau in context.get("comp", {}).get("niveaus", [])
                    if niveau["naam"] == "Veel talent"
                ),
                [],
            )
        )

    context["paspoort_statistieken"] = {
        "talenten": sum(
            len(dimensie.get("talenten", {}))
            for dimensie in kandidaat_data.get("dimensies", {}).values()
        )
        if kandidaat_extractie
        else len(context.get("radar", {}).get("sectoren", [])),
        "competenties_veel_talent": veel_talent,
        "competenties_totaal": totaal_competenties,
        "consistentie": kandidaat_data.get("consistentiescore")
        if kandidaat_extractie
        else context.get("pers", {}).get("consistentie", 0),
    }

    context["actief"] = pagina

    return templates.TemplateResponse(
        request=request, name=f"{pagina}.html", context=context
    )
