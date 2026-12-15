from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from upload import router

from database.rapport import get_rapport_overzicht
# Later per pagina een import toevoegen, bijvoorbeeld:
# from database.kwaliteiten import get_kwaliteiten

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


def huidige_gebruiker_id():
    # Later: uit login/sessie. Nu tijdelijk vast.
    return 1


def basis_context(gebruiker_id: int):
    """Gegevens die op ELKE pagina nodig zijn (topbar, naam, datum)."""
    rapport = get_rapport_overzicht(gebruiker_id)
    if not rapport:
        raise HTTPException(status_code=404, detail="Geen rapport gevonden")
    return {"rapport": rapport}


def toon_overzicht(request: Request):
    context = basis_context(huidige_gebruiker_id())
    return templates.TemplateResponse(
        request=request, name="index.html", context=context
    )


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

    gebruiker_id = huidige_gebruiker_id()
    context = basis_context(gebruiker_id)

    # Extra data per pagina: hier voeg je later database-aanroepen toe, bijvoorbeeld:
    # if pagina == "kwaliteiten":
    #     context["kwaliteiten"] = get_kwaliteiten(gebruiker_id)

    return templates.TemplateResponse(
        request=request, name=f"{pagina}.html", context=context
    )