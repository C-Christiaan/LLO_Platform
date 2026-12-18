import json

from database.koppeling.verbinding import maak_verbinding
from tma_parser import DIMENSIE_TITELS, TMA_DIMENSIES


SCHEMA_VERSIE = "1.0"

NIVEAUS = {
    "veel_talent": "Veel talent",
    "talent": "Talent",
    "matig_talent": "Matig talent",
    "weinig_talent": "Weinig talent",
}


def _tekst(waarde):
    if waarde is None:
        return None
    if isinstance(waarde, str):
        return waarde.strip() or None
    regels = [str(regel).strip() for regel in waarde if str(regel).strip()]
    return "\n".join(regels) or None


def _uitkomst(score):
    if score == 1:
        return "Zeer laag"
    if score <= 3:
        return "Laag"
    if score <= 6:
        return "Gemiddeld"
    if score <= 8:
        return "Hoog"
    return "Zeer hoog"


def _niveau(competentie):
    niveau = competentie.get("niveau")
    if niveau in NIVEAUS:
        return NIVEAUS[niveau]
    if niveau in NIVEAUS.values():
        return niveau

    leerbaarheid = float(competentie["leerbaarheid"])
    if leerbaarheid >= 7:
        return "Veel talent"
    if leerbaarheid >= 4.5:
        return "Talent"
    if leerbaarheid > 2:
        return "Matig talent"
    return "Weinig talent"


def _controleer_scores(kandidaat):
    ontbrekend = []
    dimensies = kandidaat.get("dimensies") or {}

    for dimensie, namen in TMA_DIMENSIES.items():
        talenten = (dimensies.get(dimensie) or {}).get("talenten") or {}
        for naam in namen:
            gegevens = talenten.get(naam)
            score = gegevens.get("score") if isinstance(gegevens, dict) else None
            if not isinstance(score, int) or not 1 <= score <= 9:
                ontbrekend.append(naam)

    if ontbrekend:
        raise ValueError(
            "Niet alle 22 drijfveerscores zijn gevonden. Ontbrekend of ongeldig: "
            + ", ".join(ontbrekend)
        )


def _sla_tekstonderdelen_op(cursor, gebruiker_id, kandidaat):
    persoonlijkheid = kandidaat.get("persoonlijkheid") or {}
    samenvatting = _tekst(persoonlijkheid.get("samenvatting"))
    if not samenvatting:
        samenvatting = _tekst(persoonlijkheid.get("tekst"))

    cursor.execute(
        """
        INSERT INTO Persoonlijkheid
            (User_id, SamenvattingPersoonlijkheid, Consistency, CreatedAt)
        VALUES (%s, %s, %s, CURDATE())
        """,
        (gebruiker_id, samenvatting, kandidaat.get("consistentiescore")),
    )
    cursor.execute(
        """
        INSERT INTO Kwaliteiten (User_id, Kwaliteiten, CreatedAt)
        VALUES (%s, %s, CURDATE())
        """,
        (gebruiker_id, _tekst(kandidaat.get("kwaliteiten"))),
    )
    cursor.execute(
        """
        INSERT INTO IdealeWerkomgeving (User_id, IdealeWerkomgeving, CreatedAt)
        VALUES (%s, %s, CURDATE())
        """,
        (gebruiker_id, _tekst(kandidaat.get("werkomgeving"))),
    )
    cursor.execute(
        """
        INSERT INTO Communicatie (User_id, Effectief, CreatedAt)
        VALUES (%s, %s, CURDATE())
        """,
        (
            gebruiker_id,
            _tekst((kandidaat.get("communicatie") or {}).get("effectief")),
        ),
    )
    cursor.execute(
        """
        INSERT INTO LeerEnOntwikkelstijl (User_id, Uitleg, CreatedAt)
        VALUES (%s, %s, CURDATE())
        """,
        (gebruiker_id, _tekst(kandidaat.get("leerstijl"))),
    )


def sla_rapport_op(gebruiker_id, kandidaat, competenties, bestandsnamen):
    _controleer_scores(kandidaat)

    verbinding = maak_verbinding()
    cursor = verbinding.cursor()

    try:
        cursor.execute(
            "SELECT SchemaVersie_id FROM ExtractieSchemaVersie WHERE Versie = %s",
            (SCHEMA_VERSIE,),
        )
        schema_rij = cursor.fetchone()
        if not schema_rij:
            raise ValueError(
                "Extractieschemaversie 1.0 ontbreekt. Voer de database-migratie uit."
            )
        schema_versie_id = schema_rij[0]

        cursor.execute(
            """
            INSERT INTO TMARapport (User_id, RapportDatum, NaamOpRapport, CreatedAt)
            VALUES (%s, CURDATE(), %s, CURDATE())
            """,
            (gebruiker_id, kandidaat["naam"]),
        )
        rapport_id = cursor.lastrowid

        resultaten = {
            "kandidaatrapport": {"kandidaat": kandidaat},
        }
        if competenties is not None:
            resultaten["competentiepaspoort"] = {
                "talenten_en_competenties": competenties,
            }

        for bron, resultaat in resultaten.items():
            bestandsnaam = bestandsnamen.get(bron)
            if not bestandsnaam:
                continue

            cursor.execute(
                """
                INSERT INTO PdfUpload
                    (User_id, Rapport_id, Bron, Bestandsnaam, PdfOpslagsleutel, OntvangenOp)
                VALUES (%s, %s, %s, %s, 'NIET_OPGESLAGEN', NOW())
                """,
                (gebruiker_id, rapport_id, bron, bestandsnaam),
            )
            upload_id = cursor.lastrowid

            cursor.execute(
                """
                INSERT INTO PdfExtractie
                    (Upload_id, SchemaVersie_id, UitgevoerdOp, ResultaatJSON)
                VALUES (%s, %s, NOW(), %s)
                """,
                (
                    upload_id,
                    schema_versie_id,
                    json.dumps(resultaat, ensure_ascii=False),
                ),
            )
            run_id = cursor.lastrowid

            if bron == "kandidaatrapport":
                cursor.execute(
                    "UPDATE TMARapport SET Run_id = %s WHERE Rapport_id = %s",
                    (run_id, rapport_id),
                )

        _sla_tekstonderdelen_op(cursor, gebruiker_id, kandidaat)

        cursor.execute("SELECT Drijfveer_id, Drijfveren FROM Drijfveren")
        drijfveer_ids = {naam: drijfveer_id for drijfveer_id, naam in cursor.fetchall()}
        cursor.execute("SELECT Competentie_id, Naam FROM Competentie")
        competentie_ids = {naam: competentie_id for competentie_id, naam in cursor.fetchall()}

        benodigde_drijfveren = {
            talent
            for talenten in TMA_DIMENSIES.values()
            for talent in talenten
        }
        ontbrekende_drijfveren = sorted(benodigde_drijfveren - drijfveer_ids.keys())
        if ontbrekende_drijfveren:
            raise ValueError(
                "Drijfveren ontbreken in de database. Voer de catalogus-seed uit: "
                + ", ".join(ontbrekende_drijfveren)
            )

        dna_ids = {}
        talentbeschrijvingen = (competenties or {}).get("talentbeschrijvingen") or {}
        dimensies = kandidaat.get("dimensies") or {}

        for dimensie, namen in TMA_DIMENSIES.items():
            onderdeel = dimensies[dimensie]
            samenvatting = _tekst(onderdeel.get("samenvatting"))
            for naam in namen:
                gegevens = onderdeel["talenten"][naam]
                score = gegevens["score"]
                cursor.execute(
                    """
                    INSERT INTO Onderdeel
                        (Rapport_id, Drijfveer_id, Onderdeel, Talent,
                         Uitkomst, TalentCijfer, Samenvatting, Toelichting, CreatedAt)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, CURDATE())
                    """,
                    (
                        rapport_id,
                        drijfveer_ids[naam],
                        DIMENSIE_TITELS[dimensie],
                        gegevens.get("profiel"),
                        _uitkomst(score),
                        score,
                        talentbeschrijvingen.get(naam) or samenvatting,
                        None,
                    ),
                )
                onderdeel_id = cursor.lastrowid
                cursor.execute(
                    "INSERT INTO TalentenDNA (Onderdeel_id) VALUES (%s)",
                    (onderdeel_id,),
                )
                dna_ids[naam] = cursor.lastrowid

        if competenties is not None:
            rijen = competenties.get("competenties") or []
            if not rijen:
                raise ValueError(
                    "Er zijn geen competenties uit het competentiepaspoort gehaald."
                )

            for competentie in rijen:
                naam = competentie.get("competentie")
                competentie_id = competentie_ids.get(naam)
                if competentie_id is None:
                    raise ValueError(
                        f"De competentie '{naam}' ontbreekt in de databasetabel Competentie."
                    )

                cursor.execute(
                    """
                    INSERT INTO CompetentiePotentieel
                        (Rapport_id, Competentie_id, Leerbaarheid, Talentniveau)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (
                        rapport_id,
                        competentie_id,
                        competentie["leerbaarheid"],
                        _niveau(competentie),
                    ),
                )
                potentieel_id = cursor.lastrowid

                ruwe_drijfveren = competentie.get("drijfveren") or {}
                if not isinstance(ruwe_drijfveren, dict):
                    continue

                for volgorde, (drijfveer, gegevens) in enumerate(
                    ruwe_drijfveren.items(),
                    start=1,
                ):
                    dna_id = dna_ids.get(drijfveer)
                    if dna_id is None:
                        raise ValueError(
                            f"De drijfveer '{drijfveer}' van competentie '{naam}' "
                            "is niet gevonden in dit rapport."
                        )
                    omgekeerd = bool(
                        gegevens.get("omgekeerd", False)
                        if isinstance(gegevens, dict)
                        else False
                    )
                    cursor.execute(
                        """
                        INSERT INTO CompetentiePotentieelDrijfveer
                            (Potentieel_id, Volgorde, DNA_id, Omgekeerd)
                        VALUES (%s, %s, %s, %s)
                        """,
                        (potentieel_id, volgorde, dna_id, omgekeerd),
                    )

        verbinding.commit()
        return rapport_id
    except Exception:
        verbinding.rollback()
        raise
    finally:
        cursor.close()
        verbinding.close()
