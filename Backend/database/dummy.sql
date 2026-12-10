INSERT INTO `User` (User_id, Username, Role, Email, PasswordHash, CreatedAt)
VALUES (1, 'Mats van Splunter', 'werknemer', 'mats@test.nl', 'testhash', CURDATE());

INSERT INTO TMARapport (Rapport_id, User_id, RapportDatum, NaamOpRapport, CreatedAt)
VALUES (1, 1, '2026-11-20', 'Mats van Splunter', CURDATE());