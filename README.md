# Skills-paspoort

Skills-paspoort is een webapplicatie voor het verwerken van TMA-rapporten en het bekijken van persoonlijke skills-paspoorten. De applicatie gebruikt FastAPI, Jinja2 en MySQL.

## Wat de applicatie doet

- Beheerders maken accounts aan en beheren gebruikers.
- Een beheerder voegt bij een werknemer het kandidaatrapport en het talenten- en competentiepaspoort toe.
- De app leest de PDF-inhoud uit en slaat de verwerkte gegevens op in MySQL.
- Werknemers bekijken hun eigen paspoort. Werkgevers bekijken de paspoorten van werknemers die bij hun bedrijf horen.

De originele PDF-bestanden worden niet lokaal bewaard. De uitgelezen gegevens worden in de database opgeslagen.

## Benodigdheden

- Python 3.10 of hoger
- MySQL
- Een databasegebruiker met rechten op de database `lloPlatform`

## Lokaal instellen

Start eerst MySQL. Maak daarna in PowerShell een lokaal configuratiebestand:

1. Kopieer `Backend/.env.example` naar `Backend/.env`.
2. Vul in `Backend/.env` je MySQL-host, databasegebruiker en wachtwoord in.
3. Genereer een unieke sleutel voor `SECRET_KEY` met:

   ```powershell
   py -c "import secrets; print(secrets.token_urlsafe(48))"
   ```

4. Plak de gegenereerde waarde achter `SECRET_KEY=` in `Backend/.env`.
5. Laat `COOKIE_HTTPS_ONLY=false` staan voor lokaal gebruik via HTTP. Zet dit op `true` wanneer de app via HTTPS draait.

`Backend/.env` bevat geheime gegevens en hoort niet in Git.

## Database

`Backend/database/database.sql` bevat de huidige tabellen en benodigde catalogusgegevens. **Dit script verwijdert eerst de bestaande database en alle gegevens.** Gebruik het alleen om een lege lokale ontwikkeldatabase op te bouwen. Voer het nooit uit op een database met gegevens of op de database van een klant.

De oude voorbeelddata en eenmalige migraties staan in `afval/database`. De FastAPI-app voert die bestanden niet uit.

## Installeren en starten

Open PowerShell en voer uit:

```powershell
cd Backend
py -m pip install -r requirements.txt
py maak_beheerder.py
py -m uvicorn main:app --reload
```

`maak_beheerder.py` vraagt om de gegevens voor het eerste beheerdersaccount. Als er al een account met dat e-mailadres bestaat, kan het script het wachtwoord daarvan opnieuw instellen.

Open daarna <http://127.0.0.1:8000> en log in met het beheerdersaccount.

## Een rapport verwerken

Kies in de beheeromgeving de rol **Werknemer**. Vul de accountgegevens in en selecteer beide PDF-bestanden:

1. Het kandidaatrapport.
2. Het talenten- en competentiepaspoort.

De naam in de PDF en de bestandsnamen moeten bij de gekozen kandidaat passen. Na het verwerken bewaart de app de uitgelezen gegevens in MySQL en opent het paspoort.

## Mappen

- `Backend/` bevat de FastAPI-app, PDF-verwerking en databasecode.
- `Backend/database/` bevat de actuele databasestructuur en databasefuncties.
- `Frontend/templates/` bevat de Jinja2-pagina's.
- `Frontend/static/` bevat de CSS en statische bestanden.
- `docs/` bevat projectafspraken.
- `afval/` bevat oude of niet door de app gebruikte bestanden.
