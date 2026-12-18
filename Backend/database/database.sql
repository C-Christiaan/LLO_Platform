-- LET OP: dit script verwijdert de volledige lloPlatform-database en alle bestaande gegevens.
-- Gebruik dit alleen om een lege lokale database opnieuw op te bouwen.
DROP DATABASE IF EXISTS `lloPlatform`;
CREATE DATABASE IF NOT EXISTS `lloPlatform`
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE `lloPlatform`;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS CompetentiePotentieelDrijfveer;
DROP TABLE IF EXISTS CompetentiePotentieel;
DROP TABLE IF EXISTS TalentenDNA;
DROP TABLE IF EXISTS Onderdeel;
DROP TABLE IF EXISTS Persoonlijkheid;
DROP TABLE IF EXISTS Kwaliteiten;
DROP TABLE IF EXISTS IdealeWerkomgeving;
DROP TABLE IF EXISTS Communicatie;
DROP TABLE IF EXISTS WerkErvaring;
DROP TABLE IF EXISTS Opleiding;
DROP TABLE IF EXISTS LeerEnOntwikkelstijl;
DROP TABLE IF EXISTS TMARapport;
DROP TABLE IF EXISTS PdfExtractie;
DROP TABLE IF EXISTS PdfUpload;
DROP TABLE IF EXISTS ExtractieSchemaVersie;
DROP TABLE IF EXISTS Competentie;
DROP TABLE IF EXISTS Drijfveren;
DROP TABLE IF EXISTS `User`;

SET FOREIGN_KEY_CHECKS = 1;


-- USER

CREATE TABLE `User` (
    User_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    Username VARCHAR(255) NOT NULL,
    Voornaam VARCHAR(100) NOT NULL,
    Achternaam VARCHAR(155) NOT NULL,
    Role ENUM('werknemer', 'werkgever', 'admin') NOT NULL,
    BedrijfsNaam VARCHAR(255),
    Email VARCHAR(255) UNIQUE NOT NULL,
    PasswordHash VARCHAR(255) NOT NULL,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (User_id)
);


-- DRIJFVEREN

CREATE TABLE Drijfveren (
    Drijfveer_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    UserId INT,
    Drijfveren VARCHAR(255) NOT NULL UNIQUE,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (Drijfveer_id)
);


-- COMPETENTIE

CREATE TABLE Competentie (
    Competentie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    Naam VARCHAR(255) NOT NULL UNIQUE,
    UserId INT,
    PRIMARY KEY (Competentie_id)
);


-- EXTRACTIE SCHEMA VERSIE

CREATE TABLE ExtractieSchemaVersie (
    SchemaVersie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    UserId INT,
    Versie VARCHAR(40) NOT NULL UNIQUE,
    VeldMapping JSON NOT NULL,
    VastgelegdOp DATETIME NOT NULL,
    PRIMARY KEY (SchemaVersie_id)
);


-- PDF UPLOAD

CREATE TABLE PdfUpload (
    Upload_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    Rapport_id INT UNSIGNED NOT NULL,
    Bron VARCHAR(80) NOT NULL,
    Bestandsnaam VARCHAR(255) NOT NULL,
    PdfOpslagsleutel VARCHAR(255) NOT NULL,
    OntvangenOp DATETIME NOT NULL,
    PRIMARY KEY (Upload_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- PDF EXTRACTIE

CREATE TABLE PdfExtractie (
    Run_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    Upload_id INT UNSIGNED NOT NULL,
    SchemaVersie_id INT UNSIGNED NOT NULL,
    UitgevoerdOp DATETIME NOT NULL,
    ResultaatJSON JSON NOT NULL,
    PRIMARY KEY (Run_id),

    FOREIGN KEY (Upload_id)
        REFERENCES PdfUpload(Upload_id),

    FOREIGN KEY (SchemaVersie_id)
        REFERENCES ExtractieSchemaVersie(SchemaVersie_id)
);


-- TMA RAPPORT

CREATE TABLE TMARapport (
    Rapport_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    RapportDatum DATE NOT NULL,
    NaamOpRapport VARCHAR(255) NOT NULL,
    CreatedAt DATE NOT NULL,
    Run_id INT UNSIGNED NULL,
    PRIMARY KEY (Rapport_id),
    UNIQUE (Run_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id),

    FOREIGN KEY (Run_id)
        REFERENCES PdfExtractie(Run_id)
);

ALTER TABLE PdfUpload
    ADD CONSTRAINT fk_pdfupload_rapport
    FOREIGN KEY (Rapport_id) REFERENCES TMARapport(Rapport_id);


-- PERSOONLIJKHEID

CREATE TABLE Persoonlijkheid (
    Persoonlijkheid_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    SamenvattingPersoonlijkheid TEXT NULL,
    Consistency INT NULL,
    CreatedAt DATE NOT NULL,
    UpdatedAt DATE NULL,
    PRIMARY KEY (Persoonlijkheid_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- KWALITEITEN

CREATE TABLE Kwaliteiten (
    Kwaliteiten_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    Kwaliteiten TEXT NULL,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (Kwaliteiten_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- IDEALE WERKOMGEVING

CREATE TABLE IdealeWerkomgeving (
    Werkomgeving_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    IdealeWerkomgeving TEXT NULL,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (Werkomgeving_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- COMMUNICATIE

CREATE TABLE Communicatie (
    Communicatie_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    Effectief TEXT NULL,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (Communicatie_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- LEER EN ONTWIKKELSTIJL

CREATE TABLE LeerEnOntwikkelstijl (
    Ontwikkelstijl_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    Uitleg TEXT NULL,
    Grafiek JSON NULL,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (Ontwikkelstijl_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- WERKERVARING

CREATE TABLE WerkErvaring (
    Ervaring_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    FunctieTitel VARCHAR(255) NOT NULL,
    BedrijfsNaam VARCHAR(255) NOT NULL,
    BeginDatum DATE NOT NULL,
    EindDatum DATE NULL,
    Functies TEXT NULL,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (Ervaring_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- OPLEIDING

CREATE TABLE Opleiding (
    Opleiding_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    User_id INT UNSIGNED NOT NULL,
    Niveau VARCHAR(50) NULL,
    SubNiveau VARCHAR(50) NULL,
    Leerweg VARCHAR(50) NULL,
    Opleiding VARCHAR(255) NOT NULL,
    Onderwijsinstellingen VARCHAR(255) NOT NULL,
    BeginDatum DATE NOT NULL,
    EindDatum DATE NULL,
    CreatedAt DATE NOT NULL,
    UpdatedAt DATE NULL,
    PRIMARY KEY (Opleiding_id),

    FOREIGN KEY (User_id)
        REFERENCES `User`(User_id)
);


-- ONDERDEEL

CREATE TABLE Onderdeel (
    Onderdeel_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    Rapport_id INT UNSIGNED NOT NULL,
    Drijfveer_id INT UNSIGNED NOT NULL,
    Onderdeel VARCHAR(255) NOT NULL,
    Talent VARCHAR(100) NULL,
    Uitkomst VARCHAR(100) NULL,
    TalentCijfer TINYINT UNSIGNED NOT NULL,
    Samenvatting TEXT NULL,
    Toelichting TEXT NULL,
    CreatedAt DATE NOT NULL,
    PRIMARY KEY (Onderdeel_id),

    FOREIGN KEY (Rapport_id)
        REFERENCES TMARapport(Rapport_id),

    FOREIGN KEY (Drijfveer_id)
        REFERENCES Drijfveren(Drijfveer_id)
);


-- TALENTEN DNA

CREATE TABLE TalentenDNA (
    DNA_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    Onderdeel_id INT UNSIGNED NOT NULL,
    PRIMARY KEY (DNA_id),

    FOREIGN KEY (Onderdeel_id)
        REFERENCES Onderdeel(Onderdeel_id)
);


-- COMPETENTIE POTENTIEEL

CREATE TABLE CompetentiePotentieel (
    Potentieel_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    Rapport_id INT UNSIGNED NOT NULL,
    Competentie_id INT UNSIGNED NOT NULL,
    Leerbaarheid DECIMAL(4,2) NOT NULL,
    Talentniveau ENUM('Veel talent', 'Talent', 'Matig talent', 'Weinig talent') NOT NULL,
    PRIMARY KEY (Potentieel_id),

    FOREIGN KEY (Rapport_id)
        REFERENCES TMARapport(Rapport_id),

    FOREIGN KEY (Competentie_id)
        REFERENCES Competentie(Competentie_id)
);


-- COMPETENTIE POTENTIEEL DRIJFVEER

CREATE TABLE CompetentiePotentieelDrijfveer (
    Potentieel_id INT UNSIGNED NOT NULL,
    Volgorde TINYINT UNSIGNED NOT NULL,
    DNA_id INT UNSIGNED NOT NULL,
    Omgekeerd BOOLEAN NOT NULL,

    PRIMARY KEY (Potentieel_id, Volgorde),

    FOREIGN KEY (Potentieel_id)
        REFERENCES CompetentiePotentieel(Potentieel_id),

    FOREIGN KEY (DNA_id)
        REFERENCES TalentenDNA(DNA_id)
);

INSERT IGNORE INTO Drijfveren (Drijfveer_id, Drijfveren, CreatedAt) VALUES
(1, 'Eigenwaarde', CURDATE()),
(2, 'Ontzag', CURDATE()),
(3, 'Steunbehoefte', CURDATE()),
(4, 'Stressbestendig & druk', CURDATE()),
(5, 'Aanzienbehoefte', CURDATE()),
(6, 'Afwisseling', CURDATE()),
(7, 'Ambitie & uitdaging', CURDATE()),
(8, 'Conformeren', CURDATE()),
(9, 'Extraversie', CURDATE()),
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

INSERT IGNORE INTO Competentie (Competentie_id, Naam) VALUES
(1, 'Stressbestendigheid'),
(2, 'Initiatief'),
(3, 'Leervermogen'),
(4, 'Prestatiemotivatie'),
(5, 'Ambitie'),
(6, 'Ondernemerschap'),
(7, 'Energie'),
(8, 'Vasthoudendheid'),
(9, 'Verantwoordelijkheid'),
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

INSERT IGNORE INTO ExtractieSchemaVersie
    (SchemaVersie_id, Versie, VeldMapping, VastgelegdOp)
VALUES
    (1, '1.0', JSON_OBJECT(
        'kandidaat', '$.kandidaat',
        'talenten_en_competenties', '$.talenten_en_competenties'
    ), NOW());
