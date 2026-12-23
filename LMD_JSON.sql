
-- ===========================
--  TABLE Expediteur
-- ===========================
INSERT INTO Expediteur (Coordonnee, Compte) VALUES
('{"latitude" : '49.41604', "longitude" : '2.818448'}', ), -- 1 Luke
('{"latitude" : '42.54923', "longitude" : '65.23692'}',), -- 2 Leia
('{"latitude" : '14.40741', "longitude" : '2.64310'}',), -- 3 Han
('{"latitude" : '59.61504', "longitude" : '71.99325'}',), -- 4 Chewbacca
('{"latitude" : '49.41214', "longitude" : '2.816189'}',), -- 5 Obi-Wan
(NULL, NULL), -- 6 Yoda
(NULL, NULL), -- 7 Lando
(NULL, NULL), -- 8 Mon Mothma
(NULL, NULL), -- 9 Vador
(NULL, NULL), -- 10 Palpatine
(NULL, NULL), -- 11 Tarkin
(NULL, NULL), -- 12 Jabba
(NULL, NULL), -- 13 Boba Fett
(NULL, NULL), -- 14 Wedge
(NULL, NULL), -- 15 Ackbar
(NULL, NULL), -- 16 R2-D2
(NULL, '{"solde" : '72985', "Cryptage" : 'SGimVt6RWwSFuOKMAzFXD3gqS'}'), -- 17 Alliance Rebelle
(NULL, '{"solde" : '53886367', "Cryptage" : '3ljIlFA39lAUT3z5YT0YgOn9P'}'), -- 18 Empire Galactique
(NULL, NULL), -- 19 Contrebandiers
(NULL, NULL), -- 20 Ordre Jedi
(NULL, NULL); -- 21 Syndicat du Crime

-- ===========================
--  TABLE Personne
-- ===========================
INSERT INTO Personne (id, nom, prenom) VALUES
(1, 'Skywalker', 'Luke'),
(2, 'Organa', 'Leia'),
(3, 'Solo', 'Han'),
(4, 'Chewbacca', '—'),
(5, 'Kenobi', 'Obi-Wan'),
(6, 'Yoda', '—'),
(7, 'Calrissian', 'Lando'),
(8, 'Mothma', 'Mon'),
(9, 'Vader', 'Darth'),
(10, 'Palpatine', 'Sheev'),
(11, 'Tarkin', 'Wilhuff'),
(12, 'Jabba', 'le Hutt'),
(13, 'Fett', 'Boba'),
(14, 'Antilles', 'Wedge'),
(15, 'Ackbar', 'Gial'),
(16, 'R2-D2', '—');


-- ===========================
--  TABLE Communaute
-- ===========================
INSERT INTO Communaute (id, nom) VALUES
(17, 'Alliance Rebelle'),
(18, 'Empire Galactique'),
(19, 'Contrebandiers'),
(20, 'Ordre Jedi'),
(21, 'Syndicat du Crime');


-- ===========================
--  TABLE FaitPartie
-- ===========================
INSERT INTO FaitPartie (idPersonne, idCommunaute, exclu) VALUES
-- Alliance Rebelle
(1, 17, FALSE), -- Luke
(2, 17, FALSE), -- Leia
(3, 17, FALSE), -- Han
(4, 17, FALSE), -- Chewbacca
(7, 17, FALSE), -- Lando
(8, 17, FALSE), -- Mon Mothma
(14, 17, FALSE), -- Wedge
(15, 17, FALSE), -- Ackbar

-- Ordre Jedi
(1, 20, FALSE), -- Luke
(5, 20, FALSE), -- Obi-Wan
(6, 20, FALSE), -- Yoda
(9, 20, TRUE),  -- Vador (ex-Jedi)
(10, 20, TRUE), -- Palpatine (Sith)
 
-- Empire Galactique
(9, 18, FALSE),  -- Vador
(10, 18, FALSE), -- Palpatine
(11, 18, FALSE), -- Tarkin

-- Contrebandiers
(3, 19, FALSE), -- Han Solo
(4, 19, FALSE), -- Chewbacca
(7, 19, FALSE), -- Lando

-- Syndicat du Crime
(12, 21, FALSE), -- Jabba
(13, 21, FALSE); -- Boba Fett

-- ===========================
--  TABLE LienPersonne
-- ===========================
INSERT INTO LienPersonne VALUES (1, 2, 'est le frère de');
INSERT INTO LienPersonne VALUES (3, 4, 'a pour meilleur ami');
INSERT INTO LienPersonne VALUES (5, 1, 'est le maître de');
INSERT INTO LienPersonne VALUES (9, 1, 'est le père de');
INSERT INTO LienPersonne VALUES (9, 2, 'est le père de');

-- ===========================
--  TABLE SavoirFaire
-- ===========================
INSERT INTO SavoirFaire (description) VALUES ('Manier l''art du sabre');
INSERT INTO SavoirFaire (description) VALUES ('Contrôler la force');
INSERT INTO SavoirFaire (description) VALUES ('Persuader les gens');
INSERT INTO SavoirFaire (description) VALUES ('Piloter un vaisseau spatial');
INSERT INTO SavoirFaire (description) VALUES ('Manier une arme à feu');

-- ===========================
--  TABLE DegreSavoirFaire
-- ===========================
INSERT INTO DegreSavoirFaire VALUES (1, 1, 5);
INSERT INTO DegreSavoirFaire VALUES (4, 17, 4);
INSERT INTO DegreSavoirFaire VALUES (2, 1, 5);
INSERT INTO DegreSavoirFaire VALUES (3, 5, 5);
INSERT INTO DegreSavoirFaire VALUES (5, 16, 1);

-- ===========================
--  TABLE Message
-- ===========================
INSERT INTO Message (idExpediteur, idDestinataire, contenu) VALUES
(10, 20, 'exécutez l''ordre 66');
INSERT INTO Message (idExpediteur, idDestinataire, contenu) VALUES
(6, 1, 'Surmonter tes peurs tu devras');
INSERT INTO Message (idExpediteur, idDestinataire, contenu,idRefMessage) VALUES
(20, 10, 'c''est quoi l''ordre 66 ???',1);



-- ===========================
--  TABLE LienCommunaute
-- ===========================
INSERT INTO LienCommunaute VALUES (17, 18, 'sont en guerre');
INSERT INTO LienCommunaute VALUES (18, 19, 'collaborent pour capturer les rebelles');

-- ===========================
--  TABLE Service
-- ===========================
INSERT INTO Service (description, somme, type) VALUES ('Éliminer un individu', 10000, 'Commercial');
INSERT INTO Service (description, somme, type) VALUES ('Parler à Jabba', NULL, 'Contrepartie Non Identifie');
INSERT INTO Service (description, somme, type) VALUES ('Caresser Chewbacca', NULL, 'Sans Contrepartie');
INSERT INTO Service (description, somme, type) VALUES ('Protéger un individu', 3, 'Commercial');

-- ===========================
--  TABLE DelivreService
-- ===========================
INSERT INTO DelivreService VALUES (7, 1);
INSERT INTO DelivreService VALUES (3,3);
INSERT INTO DelivreService VALUES (12,2);

-- ===========================
--  TABLE VoteContre
-- ===========================
INSERT INTO VoteContre VALUES (10, 9);
INSERT INTO VoteContre VALUES (2, 9);
INSERT INTO VoteContre VALUES (5, 9);
INSERT INTO VoteContre VALUES (4, 9);
INSERT INTO VoteContre VALUES (1, 10);
INSERT INTO VoteContre VALUES (3, 10);
INSERT INTO VoteContre VALUES (7, 10);
INSERT INTO VoteContre VALUES (6, 10);
INSERT INTO VoteContre VALUES (12, 10);
INSERT INTO VoteContre VALUES (10, 11);
