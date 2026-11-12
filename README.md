# Skills Paspoort – Scrum Project

Welkom bij de repository van het Skills Paspoort-project.

Deze repository is de start voor ons projectteam en bevat de basis voor een goede Scrum-workflow in GitHub. Je vindt hier de standaard voor user stories, pull requests, reviews en projectbeheer.

## Over het project

Het project richt zich op het nabouwen en lokaal beschikbaar maken van een bestaand digitaal Skills Paspoort.

Op dit moment draait de bestaande website extern. De wens is om de applicatie lokaal beschikbaar te maken, zodat deze eenvoudiger te beheren, ontwikkelen en overzien is.

De bestaande applicatie wordt opgesplitst. Vanuit het hoofdproject wordt een specifiek onderdeel afgesplitst naar een eigen repository. Dit afgesplitste onderdeel vormt de basis voor onze verdere ontwikkeling.

Het doel is om een werkende applicatie te ontwikkelen die op basis van twee persoonlijkheidstesten een persoonlijk Skills Paspoort samenstelt.

### Functionaliteiten

De gebruiker kan een eigen analyse maken, waarna de resultaten van beide testen met elkaar worden vergeleken. Hiermee wordt gecontroleerd in hoeverre de uitkomsten overeenkomen.

Op basis van de verzamelde gegevens wordt met behulp van Claude een digitaal Skills Paspoort gegenereerd. Dit paspoort moet downloadbaar zijn.

Het Skills Paspoort bevat de volgende onderdelen:

- **Persoonlijkheid** – inzicht in persoonlijke eigenschappen.
- **Leervoorkeur** – inzicht in de manier waarop iemand het liefst leert.
- **Ideale werkomgeving** – inzicht in de werkomgeving die het beste bij iemand past.
- **Kennis & competenties** – overzicht van aanwezige kennis en vaardigheden.
- **Talenten & drijfveren** – inzicht in persoonlijke talenten, motivaties en drijfveren.

Daarnaast geeft het paspoort inzicht in de scores van de gebruiker binnen de verschillende categorieën.

### Testgegevens

De gegevens van de bestaande testen worden aangeleverd en beschikbaar gesteld voor de ontwikkeling.

Tijdens de eerdere testfase is één testpersoon (Mats) gebruikt. Hieruit kwam een melding dat het resultaat niet compleet was, maar het was niet duidelijk welk onderdeel ontbrak.

Het is daarom belangrijk om tijdens de ontwikkeling aandacht te besteden aan de volledigheid en juistheid van de testresultaten.

## Technische uitgangspunten

De technische specificaties die worden aangeleverd, zijn wensen en geen harde eisen. Er is ruimte om zelf technische keuzes te maken.

De nadruk ligt op een goed werkende applicatie. De front-end hoeft niet uitgebreid of complex te zijn. Een eenvoudige implementatie met HTML en CSS is voldoende, zolang alle functionaliteiten correct werken.

Ondersteuning voor meerdere talen is mogelijk en vormt geen beperking.

De volgende technische keuzes moeten bij de start van het project verder worden onderzocht en vastgesteld:

- **Programmeertaal:** nog te bepalen.
- **Database:** nog te bepalen (inclusief relationeel datamodel).
- **Database-relaties:** op basis van de aangeleverde testgegevens en benodigde functionaliteiten.
- **Front-end:** eenvoudige implementatie met HTML/CSS is voldoende.
- **AI-integratie:** gebruik van Claude voor het genereren van het Skills Paspoort.
- **Export:** het gegenereerde Skills Paspoort moet downloadbaar zijn.

## Planning en samenwerking

- **Projectduur:** 5 weken.
- **Voortgangsmeeting:** iedere dinsdag om 14:00 uur.
- **Werken op locatie:** één keer per week of één keer per twee weken.
- **Samenwerking:** ontwikkeling volgens de Scrum-methodiek.

## Wat staat er al in deze repository?

- een template voor user stories
- een pull request template
- een checklist voor Definition of Ready
- een checklist voor Definition of Done
- een handleiding voor de GitHub Project setup
- automatische checks voor de projectstatus

## Hoe werk je met deze repo?

1. Maak een issue aan met een user story.
2. Controleer of de story voldoet aan de Definition of Ready.
3. Zet de story in de backlog of in de sprint.
4. Wijs één persoon aan als eigenaar van de story.
5. Gebruik de gekoppelde branch voor de ontwikkeling.
6. Open een pull request wanneer de story klaar is.
7. Vraag om review en controleer de acceptatiecriteria.
8. Merge pas nadat alles is goedgekeurd.

## Definition of Ready

Een story mag pas naar de backlog als deze voldoet aan de Definition of Ready.

Lees hier:

- `docs/definition-of-ready.md`

## Definition of Done

Een story is pas Done als alle acceptatiecriteria zijn gehaald, de tests zijn uitgevoerd en de pull request is goedgekeurd en gemerged.

Lees hier:

- `docs/definition-of-done.md`

## GitHub Project

Ons team werkt met een GitHub Project voor planning, status, prioriteit en sprintinzicht.

Lees hier:

- `docs/github-project-setup.md`

## Branch protection en review

De `main` branch wordt beschermd tegen onveilige merges. Denk aan:

- pull request verplicht
- minimaal één review
- reviewcommentaar moet opgelost zijn
- geen directe merge zonder goedkeuring

Rulesets worden niet meegekopieerd bij het maken van een repository vanuit deze template. Importeer na het aanmaken `docs/main_branch_protection.json` (Settings → Rules → Rulesets → Import a ruleset). Zie `docs/main-branch-ruleset.md`.

## Werkwijze per sprint

- check de backlog
- kies de stories voor de sprint
- wijs een eigenaar toe
- werk in de gekoppelde branch
- open een PR
- review en merge
- update de status in het project

## Nieuwe team setup

Voor een nieuw team is er een korte handleiding beschikbaar met alle stappen die je moet doen om een nieuwe repo en project op te zetten.

Lees hier:

- `docs/new-team-setup.md`

## Belangrijk

Gebruik altijd één duidelijke user story per issue.

Maak een story klein genoeg om in één sprint af te ronden.

Schrijf acceptatiecriteria en een testplan zodat de story controleerbaar is.

## Structuur van deze repo

- `.github/ISSUE_TEMPLATE/` – templates voor issues
- `.github/workflows/` – automatische checks en workflows
- `.github/scripts/` – scripts voor projectcontrole
- `docs/` – handleidingen en afspraken
