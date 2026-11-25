# Definition of Done – Skills Paspoort

Een user story is **Done** zodra alle acceptatiecriteria zijn gehaald, de tests uit het testplan zijn geslaagd en de goedgekeurde pull request is gemerged naar `main`. Kopieer het sjabloon hieronder naar het GitHub-issue. Gebruik de acceptatiecriteria en het testplan die bij de Definition of Ready zijn afgesproken.

## User story

**Issue** [#nummer en titel]  
**Eigenaar** [naam]  
**Pull request** [#nummer of link]

## Acceptatiecriteria en testresultaten

Vul voor elk acceptatiecriterium in hoe je het hebt getest en wat je hebt waargenomen. Gebruik extra rijen als er meerdere scenario’s bij één criterium horen.

| Acceptatiecriterium uit het issue | Testgegevens en uitgevoerde actie | Verwacht resultaat | Waargenomen resultaat of link naar testrun | Geslaagd? |
| --- | --- | --- | --- | --- |
| [Criterium] | [Invoer en actie] | [Verwachte uitkomst] | [Werkelijke uitkomst] | [Ja / nee] |

**Voorbeeld voor een story over onvolledige testgegevens**  
Laat de score voor leervoorkeur weg uit een voorbeeldbestand en start de analyse. Als het acceptatiecriterium een specifieke foutmelding vraagt, noteer dan de letterlijke melding. Zo kan de reviewer controleren of de gebruiker ziet welke score ontbreekt.

## Controles voor het Skills Paspoort

Neem de controles over die bij de scope van het issue horen.

| Als de story gaat over… | Controleer dan… |
| --- | --- |
| Lokaal draaien | Of de afgesproken gebruikersactie werkt nadat je de applicatie lokaal hebt gestart. |
| De twee persoonlijkheidstesten | Of de vergelijking met de aangeleverde testgegevens de verwachte overeenkomsten en verschillen oplevert. |
| Generatie met Claude | Of de gegenereerde rubrieken bij de gebruikte testgegevens passen en de getoonde scores overeenkomen met de verwachte waarden. |
| Een downloadbaar paspoort | Of je het bestand kunt downloaden en openen en of het de afgesproken rubrieken en scores van de betreffende gebruiker bevat. |

## Checklist voor afronding

- [ ] De eigenaar heeft alle acceptatiecriteria gecontroleerd en de resultaten hierboven vastgelegd.
- [ ] Alle tests uit het afgesproken testplan zijn uitgevoerd en geslaagd.
- [ ] De pull request is gekoppeld aan het issue.
- [ ] Alle reviewopmerkingen zijn afgehandeld en minimaal één reviewer heeft de pull request goedgekeurd.
- [ ] De goedgekeurde pull request is gemerged naar `main`.

Zet de story op **Done** in het GitHub Project zodra alle vakjes zijn afgevinkt. Staat er nog iets open? Noteer hieronder welke actie nodig is en wie die oppakt.

**Openstaande actie en eigenaar** [indien van toepassing]
