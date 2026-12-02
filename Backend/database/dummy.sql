INSERT INTO `User` (User_id, Username, Role, Email, PasswordHash, CreatedAt)
VALUES (1, 'Mats van Splunter', 'werknemer', 'mats@test.nl', 'testhash', CURDATE());

INSERT INTO TMARapport (Rapport_id, User_id, RapportDatum, NaamOpRapport, CreatedAt)
VALUES (1, 1, '02-11-2026', 'Mats van Splunter', CURDATE());