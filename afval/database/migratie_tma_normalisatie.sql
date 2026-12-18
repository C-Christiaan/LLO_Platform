USE `lloPlatform`;

ALTER TABLE Drijfveren
    MODIFY Drijfveer_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE Competentie
    MODIFY Competentie_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE ExtractieSchemaVersie
    MODIFY SchemaVersie_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE PdfUpload
    MODIFY Upload_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE PdfExtractie
    MODIFY Run_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE Persoonlijkheid
    MODIFY Persoonlijkheid_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE Kwaliteiten
    MODIFY Kwaliteiten_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE IdealeWerkomgeving
    MODIFY Werkomgeving_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE Communicatie
    MODIFY Communicatie_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE LeerEnOntwikkelstijl
    MODIFY Ontwikkelstijl_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE WerkErvaring
    MODIFY Ervaring_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE Opleiding
    MODIFY Opleiding_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE Onderdeel
    MODIFY Onderdeel_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE TalentenDNA
    MODIFY DNA_id INT UNSIGNED NOT NULL AUTO_INCREMENT;
ALTER TABLE CompetentiePotentieel
    MODIFY Potentieel_id INT UNSIGNED NOT NULL AUTO_INCREMENT;

ALTER TABLE CompetentiePotentieel
    MODIFY Talentniveau ENUM(
        'Veel talent',
        'Talent',
        'Matig talent',
        'Weinig talent'
    ) NOT NULL;

INSERT IGNORE INTO Drijfveren (Drijfveren, CreatedAt) VALUES
('Eigenwaarde', CURDATE()),
('Ontzag', CURDATE()),
('Steunbehoefte', CURDATE()),
('Stressbestendig & druk', CURDATE()),
('Aanzienbehoefte', CURDATE()),
('Afwisseling', CURDATE()),
('Ambitie & uitdaging', CURDATE()),
('Conformeren', CURDATE()),
('Extraversie', CURDATE()),
('Hulpverlenen', CURDATE()),
('Sociale empathie', CURDATE()),
('Sociabiliteit & contact', CURDATE()),
('Dominantie', CURDATE()),
('Energie & actie', CURDATE()),
('Confrontatie', CURDATE()),
('Volharding', CURDATE()),
('Besluiten nemen', CURDATE()),
('Onafhankelijk denken & handelen', CURDATE()),
('Verantwoording & leiderschap', CURDATE()),
('Doelgerichtheid', CURDATE()),
('Orde & structuur', CURDATE()),
('Pragmatisme', CURDATE());

INSERT IGNORE INTO Competentie (Naam) VALUES
('Stressbestendigheid'),
('Initiatief'),
('Leervermogen'),
('Prestatiemotivatie'),
('Ambitie'),
('Ondernemerschap'),
('Energie'),
('Vasthoudendheid'),
('Verantwoordelijkheid'),
('Aanpassingsvermogen'),
('Onafhankelijkheid'),
('Innoverend vermogen'),
('Commercieel vermogen'),
('Creativiteit'),
('Groepsgericht leidinggeven'),
('Leidinggeven'),
('Resultaatgerichtheid'),
('Visie'),
('Assertiviteit'),
('Durf'),
('Besluitvaardigheid'),
('Oordeelsvorming'),
('Organisatiesensitiviteit'),
('Flexibel gedrag'),
('Overtuigingskracht'),
('Omgevingsbewustzijn'),
('Presenteren'),
('Kwaliteitsgerichtheid'),
('Discipline'),
('Managementidentificatie'),
('Optreden'),
('Samenwerken'),
('Delegeren'),
('Onderhandelen'),
('Plannen & organiseren'),
('Sociabiliteit'),
('Voortgangscontrole'),
('Klantgerichtheid'),
('Coachen'),
('Ontwikkelen van medewerkers'),
('Conflicthantering'),
('Netwerken'),
('Aandacht voor details'),
('Inlevingsvermogen'),
('Luisteren');

INSERT IGNORE INTO ExtractieSchemaVersie
    (Versie, VeldMapping, VastgelegdOp)
VALUES
    ('1.0', JSON_OBJECT(
        'kandidaat', '$.kandidaat',
        'talenten_en_competenties', '$.talenten_en_competenties'
    ), NOW());
