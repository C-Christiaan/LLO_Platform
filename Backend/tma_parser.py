"""Parse the text sections and score tables in the two TMA report PDFs."""

import re
import unicodedata


TMA_DIMENSIES = {
    "emotionele_balans": [
        "Eigenwaarde", "Ontzag", "Steunbehoefte", "Stressbestendig & druk",
    ],
    "motieven": ["Aanzienbehoefte", "Afwisseling", "Ambitie & uitdaging"],
    "sociale_talenten": [
        "Conformeren", "Extraversie", "Hulpverlenen", "Sociale empathie",
        "Sociabiliteit & contact",
    ],
    "beinvloedende_talenten": [
        "Dominantie", "Energie & actie", "Confrontatie", "Volharding",
    ],
    "leidinggevende_talenten": [
        "Besluiten nemen", "Onafhankelijk denken & handelen",
        "Verantwoording & leiderschap",
    ],
    "organisatorische_talenten": ["Doelgerichtheid", "Orde & structuur", "Pragmatisme"],
}

DIMENSIE_TITELS = {
    "emotionele_balans": "Emotionele balans",
    "motieven": "Motieven",
    "sociale_talenten": "Sociale talenten",
    "beinvloedende_talenten": "Beïnvloedende talenten",
    "leidinggevende_talenten": "Leidinggevende talenten",
    "organisatorische_talenten": "Organisatorische talenten",
}

COMPETENTIES = [
    "Sociabiliteit", "Commercieel vermogen", "Creativiteit", "Durf",
    "Presenteren", "Stressbestendigheid", "Netwerken", "Onafhankelijkheid",
    "Groepsgericht leidinggeven", "Ondernemerschap", "Overtuigingskracht",
    "Delegeren", "Leervermogen", "Assertiviteit", "Flexibel gedrag",
    "Aandacht voor details", "Besluitvaardigheid", "Initiatief",
    "Inlevingsvermogen", "Luisteren", "Oordeelsvorming", "Prestatiemotivatie",
    "Visie", "Ambitie", "Innoverend vermogen", "Klantgerichtheid",
    "Leidinggeven", "Samenwerken", "Kwaliteitsgerichtheid",
    "Resultaatgerichtheid", "Verantwoordelijkheid", "Aanpassingsvermogen",
    "Onderhandelen", "Organisatiesensitiviteit", "Vasthoudendheid", "Coachen",
    "Energie", "Ontwikkelen van medewerkers", "Optreden", "Plannen & organiseren",
    "Voortgangscontrole", "Discipline", "Omgevingsbewustzijn",
    "Managementidentificatie", "Conflicthantering",
]

OMGEKEERDE_COMPETENTIEDRIJFVEREN = {
    ("Aanpassingsvermogen", "Orde & structuur"),
    ("Onafhankelijkheid", "Steunbehoefte"),
    ("Creativiteit", "Orde & structuur"),
    ("Creativiteit", "Conformeren"),
    ("Durf", "Conformeren"),
    ("Flexibel gedrag", "Orde & structuur"),
    ("Flexibel gedrag", "Conformeren"),
    ("Kwaliteitsgerichtheid", "Afwisseling"),
    ("Delegeren", "Hulpverlenen"),
    ("Delegeren", "Verantwoording & leiderschap"),
    ("Conflicthantering", "Confrontatie"),
}


def _norm(tekst):
    """Normalize accents, whitespace and common PDF extraction artifacts."""
    tekst = unicodedata.normalize("NFKD", tekst or "")
    tekst = "".join(teken for teken in tekst if not unicodedata.combining(teken))
    tekst = tekst.replace("\ufffd", " ").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", tekst).strip()


def _vind_pagina(paginas, kop):
    kop_norm = _norm(kop).casefold()
    for pagina in paginas:
        regels = [regel.strip() for regel in pagina.splitlines() if regel.strip()]
        if regels and _norm(regels[0]).casefold() == kop_norm:
            return pagina
    for pagina in paginas:
        if kop_norm in _norm(pagina[:180]).casefold():
            return pagina
    return ""


def _na_kop(tekst, kop):
    regels = tekst.splitlines()
    for index, regel in enumerate(regels):
        if _norm(regel).casefold() == _norm(kop).casefold():
            return "\n".join(regels[index + 1:]).strip()
    return tekst.strip()


def _lijst_van_zinnen(tekst):
    """Join PDF-wrapped lines into readable sentence/list items."""
    regels = [regel.strip() for regel in tekst.splitlines() if regel.strip()]
    resultaat, huidig = [], ""
    for regel in regels:
        if regel.startswith(("©", "\ufffd")) or re.fullmatch(r"\d+", regel):
            continue
        if huidig:
            huidig += " " + regel
        else:
            huidig = regel
        if re.search(r"[.!?]$", huidig):
            resultaat.append(huidig)
            huidig = ""
    if huidig:
        resultaat.append(huidig)
    return resultaat


def _scores(tekst, namen):
    """Read the first 1-9 score following each talent label on its page."""
    posities = []
    genormaliseerd = _norm(tekst)
    for naam in namen:
        patroon = re.escape(_norm(naam))
        match = re.search(patroon, genormaliseerd, re.IGNORECASE)
        if match:
            posities.append((match.start(), naam, match.end()))
    posities.sort()

    uitkomst = {}
    for index, (begin, naam, einde_naam) in enumerate(posities):
        einde = posities[index + 1][0] if index + 1 < len(posities) else len(genormaliseerd)
        blok = genormaliseerd[einde_naam:einde]
        score_match = re.search(r"(?<!\d)([1-9])(?!\d)", blok)
        if not score_match:
            continue
        beschrijving = blok[:score_match.start()] + " " + blok[score_match.end():]
        naam_pat = re.escape(_norm(naam))
        beschrijving = re.sub(
            rf"(?<!\w){naam_pat}(?!\w)",
            " ",
            beschrijving,
            flags=re.IGNORECASE,
        )
        beschrijving = re.sub(r"\b(?:tma|©)\b|\d+", " ", beschrijving, flags=re.IGNORECASE)
        beschrijving = re.sub(r"[^\w&'’-]+", " ", beschrijving, flags=re.UNICODE)
        beschrijving = re.sub(r"\s+", " ", beschrijving).strip()
        uitkomst[naam] = {
            "score": int(score_match.group(1)),
            "profiel": beschrijving or None,
        }
    return uitkomst


def _samenvatting(tekst, marker, einde_marker):
    patroon = r"\s+".join(re.escape(deel) for deel in marker.split())
    match = re.search(patroon + r"\s*:?\s*(.*)", tekst, flags=re.IGNORECASE | re.DOTALL)
    if not match:
        return []
    rest = match.group(1)
    if einde_marker:
        eind_pat = r"\s+".join(re.escape(deel) for deel in einde_marker.split())
        rest = re.split(eind_pat, rest, maxsplit=1, flags=re.IGNORECASE)[0]
    return _lijst_van_zinnen(rest)


def _dimensie_data(pagina, naam):
    titel = DIMENSIE_TITELS[naam]
    score_kop = f"Scores {titel}"
    tekst = _na_kop(pagina, titel)
    score_pos = _norm(tekst).casefold().find(_norm(score_kop).casefold())
    toelichting = tekst if score_pos == -1 else _norm(tekst)[:score_pos]
    samenvatting_kop = f"Samenvatting {titel} van"
    samenvatting = _samenvatting(tekst, samenvatting_kop, score_kop)
    score_tekst = "" if score_pos == -1 else _norm(tekst)[score_pos + len(_norm(score_kop)):]
    return {
        "toelichting": toelichting.strip(),
        "samenvatting": samenvatting,
        "talenten": _scores(score_tekst, TMA_DIMENSIES[naam]),
    }


def _vind_kandidaatnaam(paginas):
    uitsluitingen = {
        "tma talentenanalyse",
        "kandidaat rapportage",
        "kandidaat-rapportage",
        "leven lang ontwikkelen",
    }
    datum_pat = re.compile(r"\d{1,2}[-/]\d{1,2}[-/]\d{4}")
    naam_pat = re.compile(r"[^\W\d_]+(?:[ .’'-]+[^\W\d_]+)*", re.UNICODE)

    for pagina in paginas[:3]:
        regels = [regel.strip() for regel in pagina.splitlines() if regel.strip()]
        for index, regel in enumerate(regels):
            if not re.search(r"kandidaat[\s-]*rapportage", regel, re.IGNORECASE):
                continue

            for kandidaatregel in regels[index + 1:index + 8]:
                schoon = _norm(kandidaatregel)
                if not schoon or datum_pat.fullmatch(schoon):
                    continue
                if schoon.casefold() in uitsluitingen:
                    continue
                if len(schoon.split()) < 2 or len(schoon) > 80:
                    continue
                if naam_pat.fullmatch(schoon):
                    return schoon

    return None


def parse_kandidaatrapport(paginas):
    """Parse narrative sections and the 22 scores from the candidate report."""
    namen = {
        "persoonlijkheid": "Beschrijving van de persoonlijkheid",
        **DIMENSIE_TITELS,
        "kwaliteiten_en_valkuilen": "Kwaliteiten en valkuilen overzicht",
        "communicatie": "Communicatie",
        "werkomgeving": "Ideale werkomgeving en voorkeur in management",
        "ontwikkeling": "Ontwikkeling",
        "leerstijl": "Leer- en ontwikkelstijl",
    }
    paginas_per_onderdeel = {sleutel: _vind_pagina(paginas, kop) for sleutel, kop in namen.items()}

    introductie = _norm(_vind_pagina(paginas, "Inleiding"))
    consistency = re.search(r"Consistentie score\s*:?\s*(\d+)", introductie, re.IGNORECASE)
    persoonlijkheid = paginas_per_onderdeel["persoonlijkheid"]
    summary = _lijst_van_zinnen(_na_kop(persoonlijkheid, "Samenvatting"))

    dimensies = {
        naam: _dimensie_data(paginas_per_onderdeel[naam], naam)
        for naam in DIMENSIE_TITELS
    }

    kwaliteiten_tekst = _na_kop(
        paginas_per_onderdeel["kwaliteiten_en_valkuilen"],
        "Kwaliteiten en valkuilen overzicht",
    )
    kwaliteit_split = re.split(
        r"Mogelijke valkuilen van [^:]+:",
        kwaliteiten_tekst,
        maxsplit=1,
        flags=re.IGNORECASE,
    )
    kwaliteiten = _lijst_van_zinnen(
        re.sub(
            r"Kwaliteiten van [^:]+:",
            "",
            kwaliteit_split[0],
            flags=re.IGNORECASE,
        )
    )
    valkuilen = _lijst_van_zinnen(kwaliteit_split[1]) if len(kwaliteit_split) > 1 else []

    communicatie = paginas_per_onderdeel["communicatie"]
    effectief = re.split(
        r"Effectief communicatiegedrag",
        communicatie,
        maxsplit=1,
        flags=re.IGNORECASE,
    )
    effectief_text = effectief[-1]
    effectief_text = re.split(
        r"Te vermijden communicatiegedrag",
        effectief_text,
        maxsplit=1,
        flags=re.IGNORECASE,
    )[0]
    vermijden_text = re.split(
        r"Te vermijden communicatiegedrag",
        communicatie,
        maxsplit=1,
        flags=re.IGNORECASE,
    )
    effectief_text = re.sub(
        r"Suggesties voor effectieve communicatie met [^:]+:",
        "",
        effectief_text,
        flags=re.IGNORECASE,
    )
    vermijden_tekst = re.sub(
        r"Communicatiegedrag dat bij [^:]+:",
        "",
        vermijden_text[-1],
        flags=re.IGNORECASE,
    )
    werkomgeving_tekst = _na_kop(paginas_per_onderdeel["werkomgeving"], namen["werkomgeving"])
    werkomgeving_tekst = re.sub(
        r"[^:]+ heeft een voorkeur voor:",
        "",
        werkomgeving_tekst,
        count=1,
        flags=re.IGNORECASE,
    )
    leerstijl_tekst = _na_kop(paginas_per_onderdeel["leerstijl"], namen["leerstijl"])
    leerstijl_tekst = re.sub(
        r"De voorkeur in leer- en ontwikkelstijl van [^:]+:",
        "",
        leerstijl_tekst,
        count=1,
        flags=re.IGNORECASE,
    )

    return {
        "naam": _vind_kandidaatnaam(paginas),
        "consistentiescore": int(consistency.group(1)) if consistency else None,
        "persoonlijkheid": {
            "samenvatting": summary,
            "tekst": _na_kop(persoonlijkheid, "Beschrijving van de persoonlijkheid"),
        },
        "dimensies": dimensies,
        "kwaliteiten": kwaliteiten,
        "valkuilen": valkuilen,
        "communicatie": {
            "effectief": _lijst_van_zinnen(effectief_text),
            "vermijden": (
                _lijst_van_zinnen(vermijden_tekst)
                if len(vermijden_text) > 1
                else []
            ),
        },
        "werkomgeving": _lijst_van_zinnen(werkomgeving_tekst),
        "ontwikkeling": _lijst_van_zinnen(
            _na_kop(paginas_per_onderdeel["ontwikkeling"], "Suggesties")
        ),
        "leerstijl": _lijst_van_zinnen(leerstijl_tekst),
        "tekst_per_onderdeel": {
            "kwaliteiten_en_valkuilen": kwaliteiten_tekst,
            "communicatie": _na_kop(communicatie, namen["communicatie"]),
            "werkomgeving": werkomgeving_tekst,
            "ontwikkeling": _na_kop(paginas_per_onderdeel["ontwikkeling"], "Suggesties"),
            "leerstijl": leerstijl_tekst,
        },
    }


def parse_talentbeschrijvingen(pagina):
    """Map each TMA talent to its short description from the companion PDF."""
    tekst = _norm(pagina)
    alle_namen = [naam for namen in TMA_DIMENSIES.values() for naam in namen]
    posities = []
    for naam in alle_namen:
        zoek = _norm(naam)
        eerste = re.search(re.escape(zoek), tekst, re.IGNORECASE)
        if not eerste:
            continue
        tweede = re.search(re.escape(zoek), tekst[eerste.end():], re.IGNORECASE)
        if tweede:
            posities.append((eerste.end() + tweede.start(), naam))
    posities.sort()
    beschrijvingen = {}
    for index, (begin, naam) in enumerate(posities):
        einde = posities[index + 1][0] if index + 1 < len(posities) else len(tekst)
        beschrijving = tekst[begin:einde]
        beschrijving = re.sub(r"\b(?:tma|\d+)\b", " ", beschrijving, flags=re.IGNORECASE)
        beschrijving = re.sub(r"\s+", " ", beschrijving).strip(" -\n")
        if beschrijving:
            beschrijvingen[naam] = beschrijving
    return beschrijvingen


def _competentie_niveaus(pagina):
    """Use the report's own competency overview to assign category labels."""
    tekst = _norm(pagina).casefold()
    koppen = {
        "veel_talent": "Veel talent",
        "talent": "Talent",
        "matig_talent": "Matig talent",
        "weinig_talent": "Weinig talent",
    }
    kop_posities = []
    for niveau, kop in koppen.items():
        if niveau == "talent":
            patroon = r"(?<!veel )(?<!matig )(?<!weinig )\btalent\b"
        else:
            patroon = re.escape(_norm(kop).casefold())
        match = re.search(patroon, tekst)
        if match:
            kop_posities.append((match.start(), niveau))
    kop_posities.sort()

    niveaus = {}
    for naam in COMPETENTIES:
        match = re.search(re.escape(_norm(naam).casefold()), tekst)
        if not match:
            continue
        voorafgaand = [niveau for positie, niveau in kop_posities if positie < match.start()]
        if voorafgaand:
            niveaus[naam] = voorafgaand[-1]
    return niveaus


def _competentie_rijen(paginas, niveaus):
    tekst = "\n".join(paginas)
    kandidaten = []
    for naam in sorted(COMPETENTIES, key=len, reverse=True):
        patroon_naam = r"\s+".join(re.escape(deel) for deel in naam.split())
        patroon = re.compile(rf"(?m)^[ \t]*({patroon_naam})[ \t]*\n")
        for match in patroon.finditer(tekst):
            na_naam = tekst[match.end():match.end() + 180]
            if "●" in na_naam or "" in na_naam:
                kandidaten.append((match.start(), match.end(), naam))
    kandidaten.sort()

    rijen = []
    for start, content_start, naam in kandidaten:
        if rijen and start < rijen[-1][1]:
            continue
        if rijen and naam == rijen[-1][2]:
            continue
        rijen.append((start, content_start, naam))

    uitkomst = []
    talent_namen = [naam for groep in TMA_DIMENSIES.values() for naam in groep]
    for index, (start, content_start, naam) in enumerate(rijen):
        einde = rijen[index + 1][0] if index + 1 < len(rijen) else len(tekst)
        blok = tekst[content_start:einde]
        waarde = re.search(r"(?<!\d)(\d+(?:\.\d+)?)(?!\d)", blok)
        if not waarde:
            continue
        score = float(waarde.group(1))
        scores_drijfveren = _scores(blok[waarde.end():], talent_namen)
        for drijfveer, gegevens in scores_drijfveren.items():
            gegevens["omgekeerd"] = (
                naam,
                drijfveer,
            ) in OMGEKEERDE_COMPETENTIEDRIJFVEREN
        niveau = niveaus.get(naam) or (
            "veel_talent" if score >= 7 else
            "talent" if score >= 4.5 else
            "matig_talent" if score > 2 else
            "weinig_talent"
        )
        uitkomst.append({
            "competentie": naam,
            "leerbaarheid": score,
            "niveau": niveau,
            "drijfveren": scores_drijfveren,
        })
    return uitkomst


def parse_competentiepaspoort(paginas):
    overzicht = _vind_pagina(paginas, "Overzicht talenten per TMA dimensie")
    niveau_overzicht = _vind_pagina(paginas, "Overzicht Competentiepotentieel")
    tabel_paginas = [
        pagina for pagina in paginas
        if "Drijfveer 1" in pagina and "Competentie" in pagina
        or "Prestatiemotivatie" in pagina and "Drijfveer" in pagina
    ]
    return {
        "talentbeschrijvingen": parse_talentbeschrijvingen(overzicht),
        "competenties": _competentie_rijen(tabel_paginas, _competentie_niveaus(niveau_overzicht)),
    }
