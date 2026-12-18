
from database.koppeling.verbinding import maak_verbinding
from database.leerstijl import bouw_leerstijl_positie
from database.radar import bouw_radar

# Stanine 1, 2, 3, 7, 8, 9 = Hoog of Zeer hoog
OPVALLEND = (1, 2, 3, 7, 8, 9)


def naar_regels(tekst):
    """Splitst tekst op regeleinden en laat lege regels weg."""
    if not tekst:
        return []

    return [r.strip() for r in tekst.splitlines() if r.strip()]


def _regels_uit(cursor, tabel, kolom, id_kolom, gebruiker_id):
    cursor.execute(
        f"""
        SELECT {kolom} AS tekst
        FROM {tabel}
        WHERE User_id = %s
        ORDER BY {id_kolom} DESC
        LIMIT 1
        """,
        (gebruiker_id,),
    )

    regels = []

    for rij in cursor.fetchall():
        regels += naar_regels(rij["tekst"])

    return regels


def get_alles_ophalen(gebruiker_id: int):
    verbinding = maak_verbinding()

    try:
        cursor = verbinding.cursor(
            dictionary=True,
            buffered=True,
        )

        # --- Rapport (nieuwste) ---
        cursor.execute(
            """
            SELECT
                r.Rapport_id AS id,
                u.Username AS gebruikersnaam,
                r.NaamOpRapport AS naam,
                DATE_FORMAT(r.RapportDatum, '%d-%m-%Y') AS datum
            FROM TMARapport r
            JOIN `User` u ON u.User_id = r.User_id
            WHERE r.User_id = %s
            ORDER BY r.RapportDatum DESC, r.Rapport_id DESC
            LIMIT 1
            """,
            (gebruiker_id,),
        )

        rapport = cursor.fetchone()

        if not rapport:
            return None

        rapport_id = rapport["id"]

        # --- Onderdelen van dit rapport: radar, opvallende talenten en DNA-panels ---
        cursor.execute(
            """
            SELECT
                dr.Drijfveren AS naam,
                o.TalentCijfer AS cijfer,
                o.Onderdeel AS groep,
                o.Talent AS talent,
                o.Uitkomst AS uitkomst,
                o.Samenvatting AS samenvatting,
                o.Toelichting AS toelichting
            FROM Onderdeel o
            JOIN Drijfveren dr
                ON dr.Drijfveer_id = o.Drijfveer_id
            WHERE o.Rapport_id = %s
            ORDER BY o.Onderdeel_id
            """,
            (rapport_id,),
        )

        onderdelen = cursor.fetchall()
        radar = bouw_radar(onderdelen)

        talenten_dna = [
            {
                "naam": groep["naam"],
                "kleur": groep["kleur"],
                "onderdelen": [
                    o for o in onderdelen
                    if o["groep"] == groep["naam"]
                ],
            }
            for groep in radar["legenda"]
        ]

        talenten = [
            {
                "naam": o["naam"],
                "cijfer": o["cijfer"],
                "niveau": "hoog" if o["cijfer"] >= 7 else "laag",
            }
            for o in onderdelen
            if o["cijfer"] in OPVALLEND
        ]

        talenten.sort(
            key=lambda t: (-t["cijfer"], t["naam"])
        )

        # --- Tekstblokken ---
        kwaliteiten = _regels_uit(
            cursor,
            "Kwaliteiten",
            "Kwaliteiten",
            "Kwaliteiten_id",
            gebruiker_id,
        )

        werkomgeving = _regels_uit(
            cursor,
            "IdealeWerkomgeving",
            "IdealeWerkomgeving",
            "Werkomgeving_id",
            gebruiker_id,
        )

        communicatie = _regels_uit(
            cursor,
            "Communicatie",
            "Effectief",
            "Communicatie_id",
            gebruiker_id,
        )

        # --- Persoonlijkheid ---
        cursor.execute(
            """
            SELECT
                SamenvattingPersoonlijkheid AS samenvatting,
                Consistency AS consistentie
            FROM Persoonlijkheid
            WHERE User_id = %s
            ORDER BY Persoonlijkheid_id DESC
            LIMIT 1
            """,
            (gebruiker_id,),
        )

        pers = cursor.fetchone() or {
            "samenvatting": None,
            "consistentie": 0,
        }

        pers["alineas"] = naar_regels(
            pers["samenvatting"]
        )

        pers["consistentie"] = pers["consistentie"] or 0

        # --- Leer- en ontwikkelstijl ---
        cursor.execute(
            """
            SELECT Uitleg
            FROM LeerEnOntwikkelstijl
            WHERE User_id = %s
            ORDER BY Ontwikkelstijl_id DESC
            LIMIT 1
            """,
            (gebruiker_id,),
        )

        leer_rij = cursor.fetchone() or {
            "Uitleg": None,
        }

        leer = {
            "alineas": naar_regels(leer_rij["Uitleg"]),
            "positie": bouw_leerstijl_positie(onderdelen),
        }

        # --- Werkervaring ---
        cursor.execute(
            """
            SELECT
                FunctieTitel AS titel,
                BedrijfsNaam AS bedrijf,
                Functies AS taken,
                YEAR(BeginDatum) AS begin,
                YEAR(EindDatum) AS eind
            FROM WerkErvaring
            WHERE User_id = %s
            ORDER BY BeginDatum DESC
            """,
            (gebruiker_id,),
        )

        ervaringen = cursor.fetchall()

        # --- Opleidingen ---
        cursor.execute(
            """
            SELECT
                Opleiding AS naam,
                Onderwijsinstellingen AS instelling,
                Niveau,
                SubNiveau,
                Leerweg,
                YEAR(BeginDatum) AS begin,
                YEAR(EindDatum) AS eind
            FROM Opleiding
            WHERE User_id = %s
            ORDER BY BeginDatum DESC
            """,
            (gebruiker_id,),
        )

        opleidingen = cursor.fetchall()

        # --- Competenties met drijfveren ---
        cursor.execute(
            """
            SELECT
                cp.Potentieel_id AS pid,
                c.Naam AS naam,
                cp.Leerbaarheid AS leerbaarheid,
                cp.Talentniveau AS niveau,
                cpd.Omgekeerd AS omgekeerd,
                dr.Drijfveren AS drijfveer,
                o.TalentCijfer AS cijfer
            FROM CompetentiePotentieel cp
            JOIN Competentie c
                ON c.Competentie_id = cp.Competentie_id
            LEFT JOIN CompetentiePotentieelDrijfveer cpd
                ON cpd.Potentieel_id = cp.Potentieel_id
            LEFT JOIN TalentenDNA d
                ON d.DNA_id = cpd.DNA_id
            LEFT JOIN Onderdeel o
                ON o.Onderdeel_id = d.Onderdeel_id
            LEFT JOIN Drijfveren dr
                ON dr.Drijfveer_id = o.Drijfveer_id
            WHERE cp.Rapport_id = %s
            ORDER BY cp.Leerbaarheid DESC, c.Naam, cpd.Volgorde
            """,
            (rapport_id,),
        )

        per_id = {}

        for r in cursor.fetchall():
            comp = per_id.setdefault(
                r["pid"],
                {
                    "naam": r["naam"],
                    "leerbaarheid": r["leerbaarheid"],
                    "niveau": r["niveau"],
                    "drijfveren": [],
                },
            )

            if r["drijfveer"] is not None:
                comp["drijfveren"].append(
                    {
                        "naam": r["drijfveer"],
                        "cijfer": r["cijfer"],
                        "omgekeerd": bool(r["omgekeerd"]),
                    }
                )

        lijst = list(per_id.values())

        niveaus = [
            {
                "naam": naam,
                "punten": punten,
                "competenties": [
                    c for c in lijst
                    if c["niveau"] == naam
                ],
            }
            for naam, punten in [
                ("Veel talent", 4),
                ("Talent", 3),
                ("Matig talent", 2),
                ("Weinig talent", 1),
            ]
        ]

        talent_competenties = sorted(
            [
                c for c in lijst
                if c["niveau"] in ("Veel talent", "Talent")
            ],
            key=lambda c: (
                0 if c["niveau"] == "Veel talent" else 1
            ),
        )

        return {
            "rapport": rapport,
            "talenten": talenten,
            "radar": radar,
            "talenten_dna": talenten_dna,
            "kwaliteiten": kwaliteiten,
            "werkomgeving": werkomgeving,
            "communicatie": communicatie,
            "pers": pers,
            "leer": leer,
            "ervaringen": ervaringen,
            "opleidingen": opleidingen,
            "comp": {
                "lijst": lijst,
                "niveaus": niveaus,
                "totaal": len(lijst),
                "talent_competenties": talent_competenties,
            },
        }

    finally:
        verbinding.close()
