from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from database.rapport import get_rapport_overzicht

BASIS = Path(__file__).resolve().parent.parent  # de map "project/"

# Geen /docs en /openapi.json openbaar: minder zichtbaar voor de buitenwereld
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

app.mount("/static", StaticFiles(directory=BASIS / "frontend" / "static"), name="static")
templates = Jinja2Templates(directory=Path(__file__).resolve().parent.parent / "frontend")


@app.get("/", response_class=HTMLResponse)
def overzicht(request: Request):
    gebruiker_id = 1  # later uit login/sessie
    rapport = get_rapport_overzicht(gebruiker_id)
    if not rapport:
        raise HTTPException(status_code=404, detail="Geen rapport gevonden")
    return templates.TemplateResponse(
        request=request, name="index.html", context={"rapport": rapport}
    )