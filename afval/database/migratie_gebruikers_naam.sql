-- Eenmalige migratie voor een bestaande database. Maak eerst een back-up en voer dit bestand maar één keer uit.
USE `lloPlatform`;

ALTER TABLE `User`
    ADD COLUMN Voornaam VARCHAR(100) NULL AFTER Username,
    ADD COLUMN Achternaam VARCHAR(155) NULL AFTER Voornaam;

UPDATE `User` u
LEFT JOIN (
    SELECT r.User_id, r.NaamOpRapport
    FROM TMARapport r
    INNER JOIN (
        SELECT User_id, MAX(Rapport_id) AS LaatsteRapport_id
        FROM TMARapport
        GROUP BY User_id
    ) laatste
        ON laatste.User_id = r.User_id
       AND laatste.LaatsteRapport_id = r.Rapport_id
) rapportnaam
    ON rapportnaam.User_id = u.User_id
SET u.Voornaam = SUBSTRING_INDEX(
        COALESCE(NULLIF(rapportnaam.NaamOpRapport, ''), u.Username),
        ' ',
        1
    ),
    u.Achternaam = TRIM(
        SUBSTRING(
            COALESCE(NULLIF(rapportnaam.NaamOpRapport, ''), u.Username),
            CHAR_LENGTH(
                SUBSTRING_INDEX(
                    COALESCE(NULLIF(rapportnaam.NaamOpRapport, ''), u.Username),
                    ' ',
                    1
                )
            ) + 1
        )
    );

ALTER TABLE `User`
    MODIFY COLUMN Voornaam VARCHAR(100) NOT NULL,
    MODIFY COLUMN Achternaam VARCHAR(155) NOT NULL;