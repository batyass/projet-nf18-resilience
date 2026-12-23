DROP VIEW IF EXISTS VueProches;
DROP VIEW IF EXISTS VueMessage;
DROP VIEW IF EXISTS VueCommunaute;

-- ============================================================
-- 1. VUE COMMUNAUTÉ
-- Permet de voir les communautés d'une personne et son statut
-- ============================================================
CREATE VIEW VueCommunaute AS
SELECT 
    p.id AS id_personne,
    p.nom AS nom_personne,
    p.prenom AS prenom_personne,
    c.nom AS nom_communaute,
    f.exclu
FROM Personne p
JOIN FaitPartie f ON p.id = f.idPersonne
JOIN Communaute c ON f.idCommunaute = c.id;


-- ============================================================
-- 2. VUE MESSAGE (Récursive)
-- Retrouve le message "Racine" (A) pour n'importe quel message (C)
-- C -> B -> A
-- ============================================================
CREATE VIEW VueMessage AS
WITH RECURSIVE FilDiscussion AS (
    -- Cas de base : Les messages qui sont à l'origine (ou n'importe quel message pour commencer l'arbre)
    SELECT 
        id, 
        idExpediteur, 
        idDestinataire, 
        contenu, 
        idRefMessage, 
        id AS id_origine -- Pour un message racine, l'origine est lui-même
    FROM Message
    WHERE idRefMessage IS NULL

    UNION ALL

    -- Partie récursive : On joint les messages enfants à leurs parents trouvés précédemment
    SELECT 
        m.id, 
        m.idExpediteur, 
        m.idDestinataire, 
        m.contenu, 
        m.idRefMessage, 
        fd.id_origine -- On propage l'ID de l'origine (A) vers les enfants (B, puis C)
    FROM Message m
    JOIN FilDiscussion fd ON m.idRefMessage = fd.id
)
SELECT * FROM FilDiscussion;


-- ============================================================
-- 3. VUE PROCHES (Calcul mathématique)
-- Trouve les entités à moins de 1 KM
-- Utilise la formule Haversine car vos lat/long sont des VARCHAR
-- ============================================================

CREATE VIEW VueProches AS
SELECT
    e1.id AS id_expediteur_1,
    e2.id AS id_expediteur_2,
    (
        6371 * ACOS(
            LEAST(1.0, GREATEST(-1.0, 
                COS(RADIANS(CAST(c1.latitude AS DOUBLE PRECISION))) * COS(RADIANS(CAST(c2.latitude AS DOUBLE PRECISION))) * COS(RADIANS(CAST(c2.longitude AS DOUBLE PRECISION)) - RADIANS(CAST(c1.longitude AS DOUBLE PRECISION))) + 
                SIN(RADIANS(CAST(c1.latitude AS DOUBLE PRECISION))) * SIN(RADIANS(CAST(c2.latitude AS DOUBLE PRECISION)))
            ))
        )
    ) AS distance_km
FROM Expediteur e1
JOIN Coordonnees c1 ON e1.idCoordonnee = c1.id
JOIN Expediteur e2 ON e1.id <> e2.id
JOIN Coordonnees c2 ON e2.idCoordonnee = c2.id
WHERE 
    (
        6371 * ACOS(
            LEAST(1.0, GREATEST(-1.0, 
                COS(RADIANS(CAST(c1.latitude AS DOUBLE PRECISION))) * COS(RADIANS(CAST(c2.latitude AS DOUBLE PRECISION))) * COS(RADIANS(CAST(c2.longitude AS DOUBLE PRECISION)) - RADIANS(CAST(c1.longitude AS DOUBLE PRECISION))) + 
                SIN(RADIANS(CAST(c1.latitude AS DOUBLE PRECISION))) * SIN(RADIANS(CAST(c2.latitude AS DOUBLE PRECISION)))
            ))
        )
    ) < 1;