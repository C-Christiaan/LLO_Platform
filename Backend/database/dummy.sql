USE `lloPlatform`;

INSERT INTO `User` (User_id, Username, Role, Email, PasswordHash, CreatedAt)
VALUES (1, 'Mats van Splunter', 'werknemer', 'mats@test.nl', 'testhash', CURDATE());

INSERT INTO TMARapport (Rapport_id, User_id, RapportDatum, NaamOpRapport, CreatedAt)
VALUES (1, 1, '2026-11-09', 'Mats van Splunter', CURDATE());

INSERT INTO Drijfveren (Drijfveer_id, Drijfveren, CreatedAt) VALUES
(1,  'Eigenwaarde', CURDATE()),
(2,  'Ontzag', CURDATE()),
(3,  'Steunbehoefte', CURDATE()),
(4,  'Stressbestendig & druk', CURDATE()),
(5,  'Aanzienbehoefte', CURDATE()),
(6,  'Afwisseling', CURDATE()),
(7,  'Ambitie & uitdaging', CURDATE()),
(8,  'Conformeren', CURDATE()),
(9,  'Extraversie', CURDATE()),
(10, 'Hulpverlenen', CURDATE()),
(11, 'Sociale empathie', CURDATE()),
(12, 'Sociabiliteit & contact', CURDATE()),
(13, 'Dominantie', CURDATE()),
(14, 'Energie & actie', CURDATE()),
(15, 'Confrontatie', CURDATE()),
(16, 'Volharding', CURDATE()),
(17, 'Besluiten nemen', CURDATE()),
(18, 'Onafhankelijk denken & handelen', CURDATE()),
(19, 'Verantwoording & leiderschap', CURDATE()),
(20, 'Doelgerichtheid', CURDATE()),
(21, 'Orde & structuur', CURDATE()),
(22, 'Pragmatisme', CURDATE());

INSERT INTO Competentie (Competentie_id, Naam) VALUES
(1,  'Stressbestendigheid'),
(2,  'Initiatief'),
(3,  'Leervermogen'),
(4,  'Prestatiemotivatie'),
(5,  'Ambitie'),
(6,  'Ondernemerschap'),
(7,  'Energie'),
(8,  'Vasthoudendheid'),
(9,  'Verantwoordelijkheid'),
(10, 'Aanpassingsvermogen'),
(11, 'Onafhankelijkheid'),
(12, 'Innoverend vermogen'),
(13, 'Commercieel vermogen'),
(14, 'Creativiteit'),
(15, 'Groepsgericht leidinggeven'),
(16, 'Leidinggeven'),
(17, 'Resultaatgerichtheid'),
(18, 'Visie'),
(19, 'Assertiviteit'),
(20, 'Durf'),
(21, 'Besluitvaardigheid'),
(22, 'Oordeelsvorming'),
(23, 'Organisatiesensitiviteit'),
(24, 'Flexibel gedrag'),
(25, 'Overtuigingskracht'),
(26, 'Omgevingsbewustzijn'),
(27, 'Presenteren'),
(28, 'Kwaliteitsgerichtheid'),
(29, 'Discipline'),
(30, 'Managementidentificatie'),
(31, 'Optreden'),
(32, 'Samenwerken'),
(33, 'Delegeren'),
(34, 'Onderhandelen'),
(35, 'Plannen & organiseren'),
(36, 'Sociabiliteit'),
(37, 'Voortgangscontrole'),
(38, 'Klantgerichtheid'),
(39, 'Coachen'),
(40, 'Ontwikkelen van medewerkers'),
(41, 'Conflicthantering'),
(42, 'Netwerken'),
(43, 'Aandacht voor details'),
(44, 'Inlevingsvermogen'),
(45, 'Luisteren');

INSERT INTO Persoonlijkheid (Persoonlijkheid_id, User_id, SamenvattingPersoonlijkheid, Consistency, CreatedAt)
VALUES (1, 1,
'Uit de resultaten blijkt dat Mats van Splunter er veel voor over heeft om zijn doelen te bereiken en ernaar streeft zijn prestaties steeds weer te vergroten. Dit uit zich met name in zijn ambitieniveau; dit is hoog en geeft aan dat hij zich waarschijnlijk gestimuleerd voelt door competitieve elementen of prestatiedruk binnen zijn werk. Het is waarschijnlijk dat deze juist een motivatie voor hem vormen om steeds weer nieuwe successen te (willen) bereiken. Hij kan goed met grote druk omgaan en is ook onder moeilijke en zware omstandigheden veerkrachtig. Hij dient er wel voor te waken dat hij niet de indruk wekt dat urgente zaken hem nooit raken. Hij is tamelijk zelfstandig en onafhankelijk in oordeelsvorming, kiest daarom ook liever zijn eigen weg om een visie te vormen. Hij heeft niet veel behoefte aan een klankbord of overleg in het algemeen. Hij heeft een relatief hoge eigenwaarde en zelfrespect. Ook heeft hij emotioneel niet veel moeite met het maken van fouten of vergissingen en hij zal hier zelfs bepaalde risico’s in durven aangaan. Hij is iemand met doorzettingsvermogen. Hij is iemand met energie en kan daardoor weleens wat onrustig overkomen. Dit maakt hem tamelijk ondernemend.

Hij is iemand die tamelijk snel en ad rem reageert en conflicten minder snel zal vermijden. Hij is tamelijk assertief, kan voor zichzelf opkomen en zoekt soms de confrontatie. Aan geldende regels of cultuur past hij zich gemakkelijk aan. Hij plaatst zich graag in een leiderschapsrol en neemt verantwoordelijkheid. In relatie tot anderen is hij in het algemeen krachtiger en meer uitgesproken aanwezig wat zijn overtuigingskracht vergroot, maar hij weet ook wanneer hij subtiel te werk moet gaan. Wanneer de situatie erom vraagt, zal hij zijn behulpzaamheid tonen. Hij zal dus situationeel zakelijk of hulpvaardig zijn. Hij gaat uit van de eigen verantwoordelijkheid van anderen wanneer hij denkt dat mensen de situatie zelf aankunnen. Afwisseling binnen zijn taken en werkzaamheden is voor hem van gemiddeld belang.

In de uitvoering van werkzaamheden is hij gericht op het overzicht en de grote lijnen, tevens is hij praktisch ingesteld. Doelgericht handelen is voor hem van functioneel belang; hij weet een evenwicht te vinden tussen enerzijds aansturen op het doel en anderzijds focussen op het proces. Hij is enigszins selectief in zijn contacten met anderen. In moeilijke situaties en als het tegenzit zal hij alleen hulp en ondersteuning vragen als het echt nodig is. Hij heeft namelijk niet heel veel behoefte aan steun uit zijn omgeving. Hij overweegt in zijn besluitvorming meerdere standpunten. Indien nodig kan hij ook snel besluiten nemen. In kleine kring en in 1 op 1 relaties is hij op zijn sterkst. Hij laat in groepen anderen in hun waarde en kan enigszins serieus overkomen. In groepsverband geeft hij ruimte aan anderen en treedt hij zelf minder op de voorgrond, waardoor er enige kans bestaat dat hij soms wat wegvalt in de omgeving.

Hij gaat voornamelijk uit van zichzelf, kijkt tegen weinig mensen op. Durft daardoor hoger geplaatsten makkelijk aan te spreken. Hij staat relativerend tegenover hiërarchische verhoudingen. Hij heeft nauwelijks behoefte aan structuur en netheid. Hij is nagenoeg niet op zoek naar erkenning van zijn prestaties door anderen en is daardoor nauwelijks afhankelijk van complimenten en positieve bevestiging uit zijn omgeving om gemotiveerd te blijven. Op sociale empathie scoort hij lager; hij heeft nagenoeg geen intrinsieke belangstelling in menselijke problemen en het analyseren van gedrag bij anderen. Het is mogelijk dat hij zich functioneel wel in kan leven in situaties, maar in de communicatie met anderen kan hij wat feitelijk overkomen.',
6, CURDATE());

INSERT INTO Kwaliteiten (Kwaliteiten_id, User_id, Kwaliteiten, CreatedAt)
VALUES (1, 1,
'Is prestatiegericht en competitief. Heeft veel ambitie en streeft naar succes.
Is autonoom en vormt een eigen mening en visie. Is onafhankelijk en laat zich niet snel beïnvloeden door anderen.
Heeft veel zelfvertrouwen. Is mentaal evenwichtig en heeft veel incasseringsvermogen. Wordt weinig belemmerd door angst voor mislukking en durft daardoor meer.
Kan goed doorzetten en laat zich niet weerhouden door tegenslag en obstakels. Rondt taken helemaal af. Is een harde werker.
Is ondernemend. Bruist van energie om zaken aan te pakken en te bereiken en is daarom productief. Kan de hele wereld aan.
Is assertief, geeft goed de eigen grenzen aan. Durft zichzelf zeer makkelijk uit te spreken en heeft een sterk rechtvaardigheidsgevoel.
Is plichtsgetrouw en komt afspraken na. Past zich gemakkelijk aan kaders aan. Voldoet moeiteloos aan verwachtingen van anderen.
Treedt vaak leidend op en trekt meer verantwoordelijkheden naar zich toe.
Is stressbestendig en stabiel. Kan goed omgaan met externe druk en relativeert problemen.
Gaat uit van gelijkwaardigheid en zal daardoor gemakkelijk mensen benaderen ongeacht hun positie of prestatie.
Is creatief en innovatief. Is flexibel en kan goed met chaos omgaan. Overziet het grote geheel.
Geeft anderen de ruimte en laat hen in hun waarde.
Bekijkt alles op een feitelijke en zakelijke manier. Kan zeer eenvoudig een harde boodschap overbrengen op anderen. Laat zich niet onnodig beïnvloeden door menselijke emoties. Komt altijd snel ‘to the point’.
Is bescheiden en niet afhankelijk van complimenten. Kan heel goed met kritiek en feedback omgaan, ook als deze scherp en minder opbouwend zijn.',
CURDATE());

INSERT INTO IdealeWerkomgeving (Werkomgeving_id, User_id, IdealeWerkomgeving, CreatedAt)
VALUES (1, 1,
'Een omgeving waarin een laag hiërarchische cultuur heerst, bij voorkeur met korte lijnen, en waarin meedenken en een eigen kijk op zaken worden aangemoedigd of gewaardeerd.
Een meer ‘vrije’ omgeving waarin men minder belang hecht aan structuur en netheid, waarin hij zich niet belemmerd voelt door procedures, kaders en/of regels.
Een omgeving waar de schijnwerpers niet continu op hem gericht zijn maar waar hij op de achtergrond als ‘stille motor’ kan meewerken aan de successen van de organisatie.
Een omgeving waarin mensen grotendeels feitelijk en zakelijk met elkaar praten en waar ‘rechtdoor zee communicatie’ gewaardeerd wordt.
Een omgeving waar mensen niet bovenmatig bezig zijn met het nastreven van erkenning en status. Een organisatie waar ‘gewoon je werk doen’ en elkaar intrinsiek waarderen de norm is.
Een omgeving met doorgroeimogelijkheden naar een andere functie of de mogelijkheid zich te ontwikkelen binnen een functie.
Een omgeving waarin een appel wordt gedaan op zijn verantwoordelijkheidsgevoel.
Een omgeving met aanzienlijke vrijheid om werk naar eigen inzicht in te richten. Werk waarin het resultaat voornamelijk afhankelijk is van de eigen inzet en waarin men (vrijwel) niet afhankelijk is van de inbreng, verantwoordelijkheid of acties van anderen.
Een organisatie of omgeving waarin helder is welke algemeen geaccepteerde normen en omgangsvormen er heersen en die gekenmerkt wordt door heldere communicatie, procedures, kaders of regels.
Een motiverende, resultaatgerichte omgeving waarin doelen of targets gesteld worden en hij voldoende uitgedaagd wordt.
Een omgeving waarin mensen met optimisme en durf kansen grijpen en waar men gewend is om elkaar van positieve en kritische feedback te voorzien.
Een omgeving waar doorzetten, hard werken en volharding in hoge mate wordt gewaardeerd en waar hij niet voortdurend te maken krijgt met veranderende prioriteiten.
Een organisatie met een actiegerichte cultuur waarin ondernemerschap en het nemen van initiatieven wordt gestimuleerd.
Een omgeving waarin het wordt gewaardeerd dat mensen zich assertief opstellen en mogen opkomen voor belangen en grenzen.
Een dynamische omgeving waarin regelmatig (tijds)druk op mensen wordt gelegd en strakke deadlines worden gesteld om zaken nog sneller en efficiënter te bereiken.',
CURDATE());

INSERT INTO Communicatie (Communicatie_id, User_id, Effectief, CreatedAt)
VALUES (1, 1,
'Focus op inhoud en feiten. Vermijd overmatig complimenteren of erkenning geven.
Wees nuchter en direct. Vermijd hiërarchische taal of het verheerlijken van prestaties.
Wees flexibel en open voor spontane ideeën. Vermijd rigide plannen of strakke schema’s.
Respecteer stilte en tijd om na te denken.
Richt je op feitelijke informatie en concrete resultaten. Vermijd teveel focus op emoties of persoonlijke kwesties.
Kom goed voorbereid en georganiseerd voor de dag. Laat zien dat je hem serieus neemt. Verduidelijk welk resultaat nagestreefd wordt (ook voor hem persoonlijk). Leg uit welk nut iets heeft of welk doel het dient.
Geef hem het vertrouwen met betrekking tot het nemen van leiding en verantwoordelijkheid of laat merken dat hij beschouwd wordt als degene die sturing geeft, de verantwoordelijkheid draagt en invloed heeft. Geef hem de ruimte voor zijn visie en inbreng. Spreek hem aan op zijn verantwoordelijkheden.
Geef hem waar mogelijk het vertrouwen, de vrijheid en ruimte om naar eigen inzicht te handelen of zijn eigen mening te ventileren. Laat dit vertrouwen ook blijken. Communiceer op ‘gelijkwaardig’ niveau.
Stuur op mogelijkheden en successen. Benoem de positieve betekenis of het belang van een onderneming, zodat een appel gedaan wordt op het positieve gevoel van het presteren en het neerzetten van iets. Vraag naar eerdere successen of prestaties om deze te prijzen.
Toon respect en erkenning voor hun ideeën. Vermijd twijfelende of zwakke taal.
Wees direct en eerlijk. Vermijd omwegen en ga confrontaties niet uit de weg.',
CURDATE());

INSERT INTO LeerEnOntwikkelstijl (Ontwikkelstijl_id, User_id, Uitleg, Grafiek, CreatedAt)
VALUES (1, 1,
'Hij is van huis uit een bescheiden ‘stille motor’ en vindt het lastig om met leerstof te experimenteren in het gezelschap van anderen. Het is toch belangrijk dat hij in de praktijk oefent met alles wat hij geleerd heeft. Zoek daarom naar leersituaties en oefenpartners waarbij hij zich prettig voelt.

Hij gaat sterk uit van de gelijkwaardigheid van mensen en kijkt niet zo snel op tegen hoger geplaatsten. Hij is dan ook niet zo snel bang om de leerstof in zijn werk toe te passen in het bijzijn van hoger geplaatsten. Laat hem zoveel mogelijk experimenteren met de leerstof in de praktijk en laat hem (op basis van gelijkwaardigheid) andere mensen benaderen om iets van hen te leren.

Hij is iemand van de grote lijnen en is flexibel van aard. Hij bepaalt het liefst zelf wat en hoe hij leert en in welk tempo. Laat hem daarom zoveel mogelijk afspraken op hoofdlijnen maken en vermijd detailplanningen. Het is wel handig dat hij af en toe voortgangsgesprekken voert zodat hij de afgesproken hoofddoelen niet uit het oog verliest.

Hij is van nature meer plichtsgetrouw en werkt het liefst binnen de afgesproken kaders en regels. Let op dat hij bij opleidingsactiviteiten goede afspraken maakt over ‘wat, wanneer en hoe’. Want goede afspraken bieden hem een goede houvast.

Onder druk en spanning blijft hij gemakkelijk leerprestaties leveren. Tijdens leertrajecten kan hij gebruik maken van zijn hoge stressbestendigheid: hij komt tot betere leerprestaties als hij scherpe deadlines stelt en in voldoende mate de tijdsdruk voor zichzelf opvoert. Maar let op dat hij dingen niet te veel uitstelt tot op het laatste moment.

Hij is ambitieus en wil graag presteren. Zorg dat leeractiviteiten voldoende uitdaging bieden. Want zonder uitdaging wordt hij ineffectiever en gaat zijn aandacht sneller uit naar dingen die wel voldoen aan zijn prestatiedrang. Voor betere leerresultaten is het ook handig dat hij regelmatig praat met mensen die al op een hoger niveau werken. Hij kan zich aan deze mensen optrekken en leert daardoor sneller.

Hij is energiek van aard en wil dingen aanpakken. Zorg ervoor dat zijn leeractiviteiten voldoende elementen bevatten waarin hij zijn energie kwijt kan. Als hij te weinig te doen heeft, is de kans aanwezig dat hij zich verveelt en dingen gaat doen die niets met het leertraject te maken hebben.

Hij heeft zelfvertrouwen en kan makkelijker tegen een stootje. Laat hem bij leeractiviteiten dan ook net iets meer risico nemen waarbij hij uit de eigen comfortzone gaat. Hij zal mogelijk iets meer fouten maken, maar daar leert hij van en hij mag daarbij op zijn eigen veerkrachtigheid vertrouwen.

Hij is van huis uit een doorzetter die ervan houdt om dingen af te maken. Als hij goede ontwikkelafspraken maakt, dan bijt hij zich sneller vast in de leeractiviteiten en doet hij wat erover afgesproken is. Let erop bij hem dat volharding geen doel op zich wordt. Soms mag hij zichzelf ook enige ruimte en rust bieden om de leerstof te laten bezinken.',
NULL, CURDATE());

INSERT INTO Onderdeel (Onderdeel_id, Rapport_id, Drijfveer_id, Onderdeel, Talent, Uitkomst, TalentCijfer, Samenvatting, Toelichting, CreatedAt) VALUES
(1,  1, 1,  'Emotionele balans',       'Zelfvertrouwen',   'Hoog',      7, 'Zelfvertrouwen, optimistisch, kans op zelfoverschatting, veerkrachtig', NULL, CURDATE()),
(2,  1, 2,  'Emotionele balans',       'Gelijkwaardig',    'Laag',      2, 'Gelijkwaardig, relativeert hiërarchie, makkelijk hoger geplaatsten benaderen', NULL, CURDATE()),
(3,  1, 3,  'Emotionele balans',       NULL,               'Gemiddeld', 4, 'Balans tussen behoefte aan ondersteuning en zelfstandigheid, weet wanneer support te vragen', NULL, CURDATE()),
(4,  1, 4,  'Emotionele balans',       'Stabiel',          'Hoog',      8, 'Zeer stabiel, soms stoïcijns, relativeert klachten en problemen, stressbestendig, presteert bij druk', NULL, CURDATE()),
(5,  1, 5,  'Motieven',                'Bescheiden',       'Laag',      2, 'Bescheiden, hecht minder waarde aan persoonlijke status, nuchter, gaat beter met feedback om', NULL, CURDATE()),
(6,  1, 6,  'Motieven',                NULL,               'Gemiddeld', 5, 'Focus en variatie in balans, gezond nieuwsgierig, redelijk zicht op omgeving', NULL, CURDATE()),
(7,  1, 7,  'Motieven',                'Prestatiegericht', 'Hoog',      8, 'Zeer ambitieus, competitief, vaker fanatiek, houdt van uitdagingen en presteren', NULL, CURDATE()),
(8,  1, 8,  'Sociale talenten',        'Plichtsgetrouw',   'Hoog',      7, 'Meer formeel, principieel en integer, houdt zich vast aan regels en procedures', NULL, CURDATE()),
(9,  1, 9,  'Sociale talenten',        'Ruimtegevend',     'Laag',      3, 'Onopvallend, acteert liever op de achtergrond, profileert zich minder, geeft anderen ruimte', NULL, CURDATE()),
(10, 1, 10, 'Sociale talenten',        NULL,               'Gemiddeld', 5, 'Functioneel hulpbereid, uitgaan van eigen verantwoordelijkheid', NULL, CURDATE()),
(11, 1, 11, 'Sociale talenten',        'Feitelijk',        'Zeer laag', 1, 'Feitelijk en functioneel, reageert op zichtbaar gedrag, rechtlijnig, prevaleert eerder zakelijk belang', NULL, CURDATE()),
(12, 1, 12, 'Sociale talenten',        NULL,               'Gemiddeld', 4, 'Balans tussen op zichzelf en op anderen gericht zijn, redelijk communicatie- en teamgericht', NULL, CURDATE()),
(13, 1, 13, 'Beïnvloedende talenten',  NULL,               'Gemiddeld', 6, 'Vindt evenwicht tussen subtiel en dominant beïnvloeden, functioneel directief', NULL, CURDATE()),
(14, 1, 14, 'Beïnvloedende talenten',  'Ondernemend',      'Hoog',      7, 'Ondernemend, snel verveeld, ongeduldig, enthousiast, initiatiefrijk, zeer energievol', NULL, CURDATE()),
(15, 1, 15, 'Beïnvloedende talenten',  'Assertief',        'Hoog',      7, 'Confronterend, assertief, bewaakt eigen grenzen, sneller geagiteerd, duidelijk door uitspreken frictie', NULL, CURDATE()),
(16, 1, 16, 'Beïnvloedende talenten',  'Doorzetten',       'Hoog',      7, 'Vastbijten, houdt van doorwerken, doorzetten, taken afronden, hindernissen overwinnen', NULL, CURDATE()),
(17, 1, 17, 'Leidinggevende talenten', NULL,               'Gemiddeld', 4, 'Balans tussen snel beslissen en overwegen, kan van mening veranderen', NULL, CURDATE()),
(18, 1, 18, 'Leidinggevende talenten', 'Autonoom',         'Hoog',      7, 'Vrij, autonoom, denkt en handelt vanuit eigen kaders, sterke eigen mening, soms solistisch', NULL, CURDATE()),
(19, 1, 19, 'Leidinggevende talenten', 'Leidend',          'Hoog',      7, 'Is graag voor zaken verantwoordelijk, neemt het voortouw, treedt vaak leidend op, neemt de nodige groepsbeslissingen', NULL, CURDATE()),
(20, 1, 20, 'Organisatorische talenten', NULL,             'Gemiddeld', 5, 'Gemiddeld doelgericht, heeft enige richting nodig, kan van doelen afwijken', NULL, CURDATE()),
(21, 1, 21, 'Organisatorische talenten', 'Creatief',       'Laag',      2, 'Focus op grote lijnen, creatief, soms slordig, flexibel in werkwijze', NULL, CURDATE()),
(22, 1, 22, 'Organisatorische talenten', NULL,             'Gemiddeld', 5, 'Theorie en praktijk in balans, snapt waarde van rituelen, zowel abstract als concreet', NULL, CURDATE());

INSERT INTO TalentenDNA (DNA_id, Onderdeel_id) VALUES
(1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(7,7),(8,8),(9,9),(10,10),(11,11),
(12,12),(13,13),(14,14),(15,15),(16,16),(17,17),(18,18),(19,19),(20,20),(21,21),(22,22);

INSERT INTO CompetentiePotentieel (Potentieel_id, Rapport_id, Competentie_id, Leerbaarheid, Talentniveau) VALUES
(1,  1, 1,  8.00, 'Veel talent'),
(2,  1, 2,  7.50, 'Veel talent'),
(3,  1, 3,  7.50, 'Veel talent'),
(4,  1, 4,  7.50, 'Veel talent'),
(5,  1, 5,  7.33, 'Veel talent'),
(6,  1, 6,  7.33, 'Veel talent'),
(7,  1, 7,  7.00, 'Veel talent'),
(8,  1, 8,  7.00, 'Veel talent'),
(9,  1, 9,  7.00, 'Veel talent'),
(10, 1, 10, 6.50, 'Veel talent'),
(11, 1, 11, 6.50, 'Veel talent'),
(12, 1, 12, 6.33, 'Talent'),
(13, 1, 13, 6.00, 'Talent'),
(14, 1, 14, 6.00, 'Talent'),
(15, 1, 15, 6.00, 'Talent'),
(16, 1, 16, 6.00, 'Talent'),
(17, 1, 17, 6.00, 'Talent'),
(18, 1, 18, 6.00, 'Talent'),
(19, 1, 19, 5.67, 'Talent'),
(20, 1, 20, 5.67, 'Talent'),
(21, 1, 21, 5.50, 'Talent'),
(22, 1, 22, 5.50, 'Talent'),
(23, 1, 23, 5.50, 'Talent'),
(24, 1, 24, 5.33, 'Talent'),
(25, 1, 25, 5.33, 'Talent'),
(26, 1, 26, 5.00, 'Talent'),
(27, 1, 27, 5.00, 'Talent'),
(28, 1, 28, 4.67, 'Talent'),
(29, 1, 29, 4.50, 'Talent'),
(30, 1, 30, 4.50, 'Talent'),
(31, 1, 31, 4.50, 'Talent'),
(32, 1, 32, 4.50, 'Talent');

INSERT INTO CompetentiePotentieelDrijfveer (Potentieel_id, Volgorde, DNA_id, Omgekeerd) VALUES
(1,1,4,0),
(2,1,7,0),(2,2,14,0),
(3,1,7,0),(3,2,16,0),
(4,1,7,0),(4,2,14,0),
(5,1,7,0),(5,2,16,0),(5,3,14,0),
(6,1,7,0),(6,2,18,0),(6,3,14,0),
(7,1,16,0),(7,2,14,0),
(8,1,16,0),
(9,1,1,0),(9,2,8,0),(9,3,19,0),
(10,1,21,1),(10,2,6,0),
(11,1,18,0),(11,2,3,1),
(12,1,18,0),(12,2,14,0),(12,3,22,0),
(13,1,7,0),(13,2,12,0),
(14,1,21,1),(14,2,18,0),(14,3,8,1),
(15,1,12,0),(15,2,14,0),(15,3,19,0),
(16,1,13,0),(16,2,19,0),(16,3,20,0),
(17,1,7,0),(17,2,22,0),(17,3,20,0),
(18,1,18,0),(18,2,6,0),
(19,1,12,0),(19,2,13,0),(19,3,15,0),
(20,1,18,0),(20,2,1,0),(20,3,8,1),
(21,1,18,0),(21,2,17,0),
(22,1,18,0),(22,2,17,0),
(23,1,12,0),(23,2,8,0),
(24,1,21,1),(24,2,8,1),(24,3,20,0),
(25,1,9,0),(25,2,13,0),(25,3,14,0),
(26,1,6,0),
(27,1,9,0),(27,2,1,0),
(28,1,21,0),(28,2,6,1),(28,3,8,0),
(29,1,21,0),(29,2,8,0),
(30,1,2,0),(30,2,8,0),
(31,1,8,0),(31,2,5,0),
(32,1,12,0),(32,2,10,0);

ALTER TABLE CompetentiePotentieel
  MODIFY Talentniveau ENUM('Veel talent','Talent','Matig talent','Weinig talent') NOT NULL;

INSERT INTO CompetentiePotentieel (Potentieel_id, Rapport_id, Competentie_id, Leerbaarheid, Talentniveau) VALUES
(33, 1, 33, 4.00, 'Matig talent'),
(34, 1, 34, 4.00, 'Matig talent'),
(35, 1, 35, 3.50, 'Matig talent'),
(36, 1, 36, 3.50, 'Matig talent'),
(37, 1, 37, 3.50, 'Matig talent'),
(38, 1, 38, 3.33, 'Matig talent'),
(39, 1, 39, 3.00, 'Matig talent'),
(40, 1, 40, 3.00, 'Matig talent'),
(41, 1, 41, 2.67, 'Weinig talent'),
(42, 1, 42, 2.50, 'Weinig talent'),
(43, 1, 43, 2.00, 'Weinig talent'),
(44, 1, 44, 1.00, 'Weinig talent'),
(45, 1, 45, 1.00, 'Weinig talent');

INSERT INTO CompetentiePotentieelDrijfveer (Potentieel_id, Volgorde, DNA_id, Omgekeerd) VALUES
(33,1,10,1),(33,2,19,1),
(34,1,11,0),(34,2,13,0),(34,3,20,0),
(35,1,21,0),(35,2,20,0),
(36,1,9,0),(36,2,12,0),
(37,1,21,0),(37,2,20,0),
(38,1,12,0),(38,2,11,0),(38,3,10,0),
(39,1,11,0),(39,2,10,0),
(40,1,11,0),(40,2,10,0),
(41,1,12,0),(41,2,11,0),(41,3,15,1),
(42,1,12,0),(42,2,11,0),
(43,1,21,0),
(44,1,11,0),
(45,1,11,0);