
from pathlib import Path

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

from config import SECRET_KEY
from authenticatie import controleer_login, hash_wachtwoord
from database.ophalen import get_alles_ophalen
from database.gebruikers import (
    EmailBestaatAl,
    get_alle_gebruikers,
    get_gebruiker,
    get_medewerker,
    get_medewerkers,
    get_paspoorthouder,
    maak_gebruiker,
)

BASIS = Path(__file__).resolve().parent.parent

# Geen /docs en /openapi.json openbaar
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.include_router(router)
app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
    session_cookie="llo_sessie",
    max_age=60 * 60 * 8,
    same_site="lax",
    https_only=False,  # Zet op True zodra de site op HTTPS draait
)

app.mount(
    "/static",
    StaticFiles(directory=BASIS / "Frontend" / "static"),
    name="static",
)

templates = Jinja2Templates(
    directory=BASIS / "Frontend" / "templates"
)

# Pagina's van het skills-paspoort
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
}

ROLLEN = ("werknemer", "werkgever", "admin")


# ---------- Beveiliging ----------

def ingelogde_gebruiker(request: Request, *toegestane_rollen: str):
    """Geeft de ingelogde gebruiker terug, vers uit de database.

    - Niet ingelogd (of gebruiker bestaat niet meer): naar het inlogscherm.
    - Verkeerde rol: 403.
    """
    gebruiker_id = request.session.get("gebruiker_id")
    gebruiker = get_gebruiker(gebruiker_id) if gebruiker_id else None

    if not gebruiker:
        request.session.clear()
        raise HTTPException(
            status_code=303,
            headers={"Location": "/"},
        )

    if toegestane_rollen and gebruiker["rol"] not in toegestane_rollen:
        raise HTTPException(status_code=403, detail="Geen toegang")

    return gebruiker


def startpagina_voor(rol: str):
    return {
        "admin": "/admin.html",
        "werkgever": "/werkgever.html",
    }.get(rol, "/paspoort.html")


def valideer_nieuwe_gebruiker(naam, email, wachtwoord, wachtwoord2):
    """Geeft een foutmelding terug, of None als alles klopt."""
    if not naam:
        return "Vul een naam in."

    if "@" not in email or "." not in email.split("@")[-1]:
        return "Vul een geldig e-mailadres in."

    if len(wachtwoord) < 8:
        return "Het wachtwoord moet minimaal 8 tekens zijn."

    if len(wachtwoord.encode("utf-8")) > 72:
        return "Het wachtwoord mag maximaal 72 tekens zijn."

    if wachtwoord != wachtwoord2:
        return "De wachtwoorden zijn niet gelijk."

    return None


# ---------- Inloggen en uitloggen ----------

@app.get("/", response_class=HTMLResponse)
@app.get("/index.html", response_class=HTMLResponse)
def inlogpagina(request: Request):
    gebruiker_id = request.session.get("gebruiker_id")
    gebruiker = get_gebruiker(gebruiker_id) if gebruiker_id else None

    if gebruiker:
        return RedirectResponse(
            startpagina_voor(gebruiker["rol"]),
            status_code=303,
        )

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"fout": None},
    )


@app.post("/login", response_class=HTMLResponse)
def inloggen(
    request: Request,
    email: str = Form(...),
    wachtwoord: str = Form(...),
):
    gebruiker = controleer_login(email, wachtwoord)

    if not gebruiker:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "fout": "E-mailadres of wachtwoord klopt niet.",
                "email": email,
            },
            status_code=401,
        )

    request.session.clear()
    request.session["gebruiker_id"] = gebruiker["id"]

    return RedirectResponse(
        startpagina_voor(gebruiker["rol"]),
        status_code=303,
    )


@app.get("/uitloggen")
def uitloggen(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=303)


# ---------- Beheerder ----------

def toon_admin(request: Request, status_code: int = 200, **extra):
    context = {
        "gebruikers": get_alle_gebruikers(),
        "rollen": ROLLEN,
        "melding": request.session.pop("melding", None),
    }

    context.update(extra)

    return templates.TemplateResponse(
        request=request,
        name="admin.html",
        context=context,
        status_code=status_code,
    )


@app.get("/admin.html", response_class=HTMLResponse)
def admin(request: Request):
    ingelogde_gebruiker(request, "admin")
    return toon_admin(request)


@app.post("/admin/gebruikers", response_class=HTMLResponse)
def admin_gebruiker_aanmaken(
    request: Request,
    naam: str = Form(...),
    email: str = Form(...),
    rol: str = Form(...),
    bedrijf: str = Form(""),
    wachtwoord: str = Form(...),
    wachtwoord2: str = Form(...),
):
    ingelogde_gebruiker(request, "admin")

    naam = naam.strip()
    email = email.strip()
    bedrijf = bedrijf.strip()

    fout = valideer_nieuwe_gebruiker(
        naam,
        email,
        wachtwoord,
        wachtwoord2,
    )

    if not fout and rol not in ROLLEN:
        fout = "Kies een geldige rol."

    if not fout and rol == "werkgever" and not bedrijf:
        fout = "Vul een bedrijfsnaam in voor een werkgever."

    if rol == "admin":
        bedrijf = ""

    if not fout:
        try:
            maak_gebruiker(
                naam,
                email,
                rol,
                hash_wachtwoord(wachtwoord),
                bedrijf,
            )
        except EmailBestaatAl:
            fout = "Er bestaat al een gebruiker met dit e-mailadres."

    if fout:
        return toon_admin(
            request,
            400,
            fout=fout,
            ingevuld={
                "naam": naam,
                "email": email,
                "rol": rol,
                "bedrijf": bedrijf,
            },
        )

    request.session["melding"] = f"Gebruiker {naam} is aangemaakt."

    return RedirectResponse(
        "/admin.html",
        status_code=303,
    )


# ---------- Werkgever ----------

def toon_werkgever(
    request: Request,
    werkgever: dict,
    status_code: int = 200,
    **extra,
):
    context = {
        "gebruiker": werkgever,
        "medewerkers": get_medewerkers(werkgever["bedrijf"]),
        "melding": request.session.pop("melding", None),
    }

    context.update(extra)

    return templates.TemplateResponse(
        request=request,
        name="werkgever.html",
        context=context,
        status_code=status_code,
    )


@app.get("/werkgever.html", response_class=HTMLResponse)
def werkgever_overzicht(request: Request):
    werkgever = ingelogde_gebruiker(request, "werkgever")
    return toon_werkgever(request, werkgever)


@app.post("/werkgever/gebruikers", response_class=HTMLResponse)
def medewerker_aanmaken(
    request: Request,
    naam: str = Form(...),
    email: str = Form(...),
    wachtwoord: str = Form(...),
    wachtwoord2: str = Form(...),
):
    werkgever = ingelogde_gebruiker(request, "werkgever")

    naam = naam.strip()
    email = email.strip()
    bedrijf = (werkgever["bedrijf"] or "").strip()

    if not bedrijf:
        fout = (
            "Aan jouw account is nog geen bedrijf gekoppeld. "
            "Neem contact op met de beheerder."
        )
    else:
        fout = valideer_nieuwe_gebruiker(
            naam,
            email,
            wachtwoord,
            wachtwoord2,
        )

    if not fout:
        try:
            maak_gebruiker(
                naam,
                email,
                "werknemer",
                hash_wachtwoord(wachtwoord),
                bedrijf,
            )
        except EmailBestaatAl:
            fout = "Er bestaat al een gebruiker met dit e-mailadres."

    if fout:
        return toon_werkgever(
            request,
            werkgever,
            400,
            fout=fout,
            ingevuld={
                "naam": naam,
                "email": email,
            },
        )

    request.session["melding"] = f"Medewerker {naam} is aangemaakt."

    return RedirectResponse(
        "/werkgever.html",
        status_code=303,
    )


# ---------- Skills-paspoort ----------

def toon_paspoortpagina(
    request: Request,
    pagina: str,
    gebruiker_id: int,
    kijker_rol: str,
    bekijkt_ander: bool = False,
):
    if pagina not in PAGINAS:
        raise HTTPException(
            status_code=404,
            detail="Pagina niet gevonden",
        )

    kijker = {
        "kijker_rol": kijker_rol,
        "bekijkt_ander": bekijkt_ander,
    }

    context = get_alles_ophalen(gebruiker_id)

    if not context:
        return templates.TemplateResponse(
            request=request,
            name="geen_rapport.html",
            context=kijker,
        )

    context["actief"] = pagina
    context.update(kijker)

    return templates.TemplateResponse(
        request=request,
        name=f"{pagina}.html",
        context=context,
    )


# Het paspoort van iemand anders:
# - een werkgever ziet alleen werknemers van het eigen bedrijf
# - een admin ziet iedereen die een paspoort kan hebben

@app.get(
    "/medewerker/{medewerker_id}/{pagina}.html",
    response_class=HTMLResponse,
)
def medewerker_pagina(
    request: Request,
    medewerker_id: int,
    pagina: str,
):
    kijker = ingelogde_gebruiker(
        request,
        "werkgever",
        "admin",
    )

    if kijker["rol"] == "admin":
        eigenaar = get_paspoorthouder(medewerker_id)
    else:
        eigenaar = get_medewerker(
            medewerker_id,
            kijker["bedrijf"],
        )

    if not eigenaar:
        raise HTTPException(
            status_code=404,
            detail="Pagina niet gevonden",
        )

    return toon_paspoortpagina(
        request,
        pagina,
        eigenaar["id"],
        kijker["rol"],
        bekijkt_ander=True,
    )


# Het eigen paspoort (het id komt uit de sessie, nooit uit de URL).
# Werknemers en werkgevers hebben er een; een admin niet.

@app.get("/{pagina}.html", response_class=HTMLResponse)
def eigen_pagina(request: Request, pagina: str):
    if pagina not in PAGINAS:
        raise HTTPException(
            status_code=404,
            detail="Pagina niet gevonden",
        )

    gebruiker = ingelogde_gebruiker(request)

    if gebruiker["rol"] == "admin":
        return RedirectResponse(
            "/admin.html",
            status_code=303,
        )

    return toon_paspoortpagina(
        request,
        pagina,
        gebruiker["id"],
        gebruiker["rol"],
    )
