"""Zet uitgelezen competenties om naar gegevens voor de templates."""

COMPETENTIENIVEAUS = (
    ("Veel talent", 4),
    ("Talent", 3),
    ("Matig talent", 2),
    ("Weinig talent", 1),
)


def competenties_uit_pdf(competentie_data):
    """Groepeer competenties en drijfveren voor de HTML-pagina."""
    competentie_data = competentie_data or {}
    niveau_namen = {
        "veel_talent": "Veel talent",
        "talent": "Talent",
        "matig_talent": "Matig talent",
        "weinig_talent": "Weinig talent",
    }
    lijst = []

    for item in competentie_data.get("competenties", []):
        niveau = niveau_namen.get(item.get("niveau"), item.get("niveau"))
        ruwe_drijfveren = item.get("drijfveren") or {}

        if isinstance(ruwe_drijfveren, dict):
            drijfveren = [
                {
                    "naam": naam,
                    "cijfer": gegevens.get("score"),
                    "omgekeerd": gegevens.get("omgekeerd", False),
                }
                for naam, gegevens in ruwe_drijfveren.items()
                if isinstance(gegevens, dict)
            ]
        else:
            drijfveren = ruwe_drijfveren

        lijst.append(
            {
                "naam": item.get("competentie", item.get("naam", "")),
                "leerbaarheid": item.get("leerbaarheid"),
                "niveau": niveau,
                "drijfveren": drijfveren,
            }
        )

    niveaus = [
        {
            "naam": naam,
            "punten": punten,
            "competenties": [
                item for item in lijst if item["niveau"] == naam
            ],
        }
        for naam, punten in COMPETENTIENIVEAUS
    ]

    return {
        "lijst": lijst,
        "niveaus": niveaus,
        "totaal": len(lijst),
        "talent_competenties": [
            item
            for item in lijst
            if item["niveau"] in ("Veel talent", "Talent")
        ],
    }