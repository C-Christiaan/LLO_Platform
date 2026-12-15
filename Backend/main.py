from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from upload import router

from database.ophalen import get_alles_ophalen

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
    context["actief"] = pagina  # alleen nodig voor het actieve menu-item in base.html

    return templates.TemplateResponse(
        request=request, name=f"{pagina}.html", context=context
    )