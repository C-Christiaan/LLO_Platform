# Definition of Ready – Skills Paspoort

## Doel en gebruik

Dit sjabloon helpt het team om te bepalen of een user story voldoende duidelijk is om op te pakken. Kopieer het naar het bijbehorende GitHub-issue en vul de velden in.

Volgens de README mag een story pas naar de backlog als deze aan de Definition of Ready voldoet. Controleer vóór opname in een sprint ook of de story nog uitvoerbaar is en één eigenaar heeft.

Vink een criterium pas af als de benodigde informatie beschikbaar is. Noteer bij voorwaardelijke criteria waarom deze niet van toepassing zijn. Een openstaande blokkade betekent dat de story nog niet Ready is.

## 1. Gegevens van de user story

| Onderdeel | Invullen |
| --- | --- |
| Titel | [Korte, concrete titel] |
| GitHub-issue | [Nummer of link] |
| Eigenaar | [Naam; uiterlijk vóór sprintopname] |
| Prioriteit | [Hoog / middel / laag + reden] |
| Sprint | [Beoogde sprint; indien bekend] |
| Inschatting | [Storypoints of uren volgens teamafspraak] |

**User story**

Als [type gebruiker] wil ik [functionaliteit], zodat [waarde of resultaat].

**Binnen de scope:** [Wat levert deze story op?]

**Buiten de scope:** [Wat valt buiten deze story?]

## 2. Algemene checklist

- [ ] Het issue bevat één duidelijke user story met een herkenbaar gebruikersdoel.
- [ ] Het team begrijpt de gewenste werking en de waarde voor het Skills Paspoort.
- [ ] De scope is afgebakend en de story is klein genoeg om binnen één sprint af te ronden.
- [ ] De acceptatiecriteria zijn concreet, controleerbaar en met het team afgestemd.
- [ ] Een testplan beschrijft hoe de acceptatiecriteria worden gecontroleerd.
- [ ] De benodigde testgegevens, documentatie en toegangen zijn beschikbaar.
- [ ] Afhankelijkheden van andere stories, het afgesplitste onderdeel of externe diensten zijn bekend en blokkeren de uitvoering niet.
- [ ] Technische keuzes die voor deze story nodig zijn, zijn vastgelegd of als afgerond onderzoek beschikbaar.
- [ ] Het team heeft de benodigde inspanning ingeschat en de prioriteit vastgelegd.
- [ ] Er staan geen onbeantwoorde vragen open die de uitvoering blokkeren.

## 3. Projectspecifieke checklist

Pas de onderstaande criteria toe wanneer de story dit onderdeel raakt. De README laat programmeertaal, database en exportformaat nog open; leg alleen keuzes vast die voor deze story nodig zijn.

| Onderdeel | Criterium vóór de start | Status: akkoord / n.v.t. + reden |
| --- | --- | --- |
| Bestaande applicatie | Het betrokken onderdeel en de grens met het hoofdproject zijn bekend. | [Invullen] |
| Lokaal draaien | De benodigde lokale omgeving, configuratie en toegangen zijn bekend en beschikbaar. | [Invullen] |
| Twee persoonlijkheidstesten | De benodigde gegevens van beide testen zijn beschikbaar en de gebruikte velden en scores zijn beschreven. | [Invullen] |
| Vergelijken van resultaten | Vastgelegd is welke uitkomsten worden vergeleken en hoe overeenkomsten en verschillen worden bepaald. | [Invullen] |
| Volledigheid en juistheid | Verplichte gegevens en geldige waarden zijn bekend. De verwachte melding benoemt concreet welk onderdeel ontbreekt of ongeldig is. | [Invullen] |
| Database | Benodigde gegevens, tabellen, relaties en eventuele wijzigingen zijn beschreven. | [Invullen] |
| Claude-integratie | Invoer, verwachte uitvoer, benodigde API-toegang en gedrag bij fouten of onvolledige uitvoer zijn afgesproken. | [Invullen] |
| Inhoud Skills Paspoort | De betrokken rubrieken en categorieën met scores zijn benoemd, inclusief de bron van de gegevens. | [Invullen] |
| Download | Bestandsformaat, gewenste inhoud en het verwachte downloadgedrag zijn afgesproken. | [Invullen] |
| Front-end | Benodigde velden, acties en meldingen zijn beschreven; een eenvoudige schets is toegevoegd als die nodig is. | [Invullen] |
| Meertaligheid | Indien onderdeel van de story: talen en verwachte vertalingen zijn afgesproken. | [Invullen] |

De mogelijke paspoortrubrieken zijn: **persoonlijkheid**, **leervoorkeur**, **ideale werkomgeving**, **kennis & competenties** en **talenten & drijfveren**. Niet elke story hoeft alle rubrieken te behandelen.

## 4. Acceptatiecriteria

Beschrijf het gewenste gedrag; deze criteria hoeven bij Ready nog niet geïmplementeerd te zijn.

1. Gegeven [beginsituatie], wanneer [actie], dan [controleerbaar resultaat].
2. Gegeven [ontbrekende of ongeldige gegevens], wanneer [actie], dan [concrete melding en verwacht gedrag].
3. [Aanvullend criterium indien nodig.]

## 5. Testplan

| Scenario | Testgegevens / voorbereiding | Actie | Verwacht resultaat |
| --- | --- | --- | --- |
| Geldige invoer | [Representatieve gegevens] | [Actie] | [Resultaat gekoppeld aan acceptatiecriterium] |
| Onvolledige invoer, indien relevant | [Benoem ontbrekend onderdeel] | [Actie] | [Concrete melding over het ontbrekende onderdeel] |
| Ongeldige invoer of fout, indien relevant | [Ongeldige waarde of gesimuleerde fout] | [Actie] | [Verwacht gedrag] |

## 6. Afhankelijkheden en openstaande vragen

| Vraag of afhankelijkheid | Benodigde actie / besluit | Verantwoordelijke | Status |
| --- | --- | --- | --- |
| [Invullen of geen] | [Actie] | [Naam] | [Open / opgelost / niet blokkerend met reden] |

## 7. Beoordeling

**Beoordeeld door:** [Naam / team]

**Datum:** [DD-MM-JJJJ]

**Uitkomst:** [Ready / nog niet Ready]

**Toelichting of resterende acties:** [Invullen]

Een story is Ready wanneer alle algemene criteria zijn afgevinkt, alle toepasselijke projectcriteria akkoord zijn en er geen blokkades openstaan. Voor sprintopname is één eigenaar toegewezen en is de story haalbaar binnen de sprint.

Ready betekent dat de ontwikkeling kan beginnen. Werkende code, uitgevoerde tests en een goedgekeurde en gemergede pull request horen bij de Definition of Done.
