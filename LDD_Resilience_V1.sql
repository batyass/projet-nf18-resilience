DROP VIEW IF EXISTS VueProches;
DROP VIEW IF EXISTS VueMessage;
DROP VIEW IF EXISTS VueCommunaute;
DROP TABLE IF EXISTS LienCommunaute;
DROP TABLE IF EXISTS CryptageExpediteur;
DROP TABLE IF EXISTS Compte;
DROP TABLE IF EXISTS Message;
DROP TABLE IF EXISTS DegreSavoirFaire;
DROP TABLE IF EXISTS SavoirFaire;
DROP TABLE IF EXISTS FaitPartie;
DROP TABLE IF EXISTS DelivreService;
DROP TABLE IF EXISTS VoteContre;
DROP TABLE IF EXISTS LienPersonne;
DROP TABLE IF EXISTS service;
DROP TABLE IF EXISTS Communaute;
DROP TABLE IF EXISTS Personne;
DROP TABLE IF EXISTS Expediteur;
DROP TABLE IF EXISTS Coordonnees;

-- ===========================
--  TABLE Coordonnees
-- ===========================
CREATE TABLE Coordonnees (
    id SERIAL PRIMARY KEY,
    latitude VARCHAR(15) NOT NULL,
    longitude VARCHAR(15) NOT NULL
);

-- ===========================
--  TABLE Expediteur
-- ===========================
CREATE TABLE Expediteur (
    id SERIAL PRIMARY KEY,
    idCoordonnee INTEGER DEFAULT NULL,
    FOREIGN KEY (idCoordonnee) REFERENCES Coordonnees(id)
);

-- ===========================
--  TABLE Personne
-- ===========================
CREATE TABLE Personne (
    id INTEGER PRIMARY KEY,
    nom VARCHAR(25) NOT NULL,
    prenom VARCHAR(25) NOT NULL,
    UNIQUE (nom, prenom),
    FOREIGN KEY (id) REFERENCES Expediteur(id)
);

-- ===========================
--  TABLE Communaute
-- ===========================
CREATE TABLE Communaute (
    id INTEGER PRIMARY KEY,
    nom VARCHAR(25) NOT NULL UNIQUE,
    FOREIGN KEY (id) REFERENCES Expediteur(id)
);

-- ===========================
--  TABLE Service
-- ===========================
CREATE TABLE Service (
    id SERIAL PRIMARY KEY,
    description VARCHAR(255) NOT NULL,
    somme INTEGER,
    type VARCHAR(50) NOT NULL CHECK (
        type IN ('Commercial', 'Sans Contrepartie', 'Contrepartie Non Identifie', 'Contrepartie Identifie')
    ),
    CHECK (
    (type = 'Commercial' AND somme IS NOT NULL) 
    OR 
    (type <> 'Commercial' AND somme IS NULL)),
    CHECK (somme IS NULL OR somme >= 0)
);

-- ===========================
--  TABLE LienPersonne
-- ===========================
CREATE TABLE LienPersonne (
    idPersonneSource INTEGER,
    idPersonneCible INTEGER,
    description VARCHAR(255) NOT NULL,
    PRIMARY KEY (idPersonneSource, idPersonneCible),
    FOREIGN KEY (idPersonneSource) REFERENCES Personne(id),
    FOREIGN KEY (idPersonneCible) REFERENCES Personne(id)
);

-- ===========================
--  TABLE VoteContre
-- ===========================
CREATE TABLE VoteContre (
    idPersonneVotante INTEGER,
    idPersonneAVire INTEGER,
    PRIMARY KEY (idPersonneVotante, idPersonneAVire),
    FOREIGN KEY (idPersonneVotante) REFERENCES Personne(id),
    FOREIGN KEY (idPersonneAVire) REFERENCES Personne(id)
);

-- ===========================
--  TABLE DelivreService
-- ===========================
CREATE TABLE DelivreService (
    idPersonne INTEGER,
    idService INTEGER,
    PRIMARY KEY (idPersonne, idService),
    FOREIGN KEY (idPersonne) REFERENCES Personne(id),
    FOREIGN KEY (idService) REFERENCES Service(id)
);

-- ===========================
--  TABLE FaitPartie
-- ===========================
CREATE TABLE FaitPartie (
    idPersonne INTEGER,
    idCommunaute INTEGER,
    exclu BOOLEAN DEFAULT FALSE,
    PRIMARY KEY (idPersonne, idCommunaute),
    FOREIGN KEY (idPersonne) REFERENCES Personne(id),
    FOREIGN KEY (idCommunaute) REFERENCES Communaute(id)
);

-- ===========================
--  TABLE SavoirFaire
-- ===========================
CREATE TABLE SavoirFaire (
    id SERIAL PRIMARY KEY,
    description VARCHAR(255) NOT NULL
);

-- ===========================
--  TABLE DegreSavoirFaire
-- ===========================
CREATE TABLE DegreSavoirFaire (
    idSavoirFaire INTEGER,
    idExpediteur INTEGER,
    degree INTEGER NOT NULL CHECK (degree BETWEEN 1 AND 5),
    PRIMARY KEY (idSavoirFaire, idExpediteur),
    FOREIGN KEY (idSavoirFaire) REFERENCES SavoirFaire(id),
    FOREIGN KEY (idExpediteur) REFERENCES Expediteur(id)
);

-- ===========================
--  TABLE Message
-- ===========================
CREATE TABLE Message (
    id SERIAL PRIMARY KEY,
    idExpediteur INTEGER NOT NULL,
    idDestinataire INTEGER NOT NULL,
    contenu VARCHAR(255),
    idRefMessage INTEGER,
    FOREIGN KEY (idExpediteur) REFERENCES Expediteur(id),
    FOREIGN KEY (idDestinataire) REFERENCES Expediteur(id),
    FOREIGN KEY (idRefMessage) REFERENCES Message(id)
);

-- ===========================
--  TABLE Compte
-- ===========================
CREATE TABLE Compte (
    id SERIAL PRIMARY KEY,
    solde INTEGER CHECK (solde >= 0)
);

-- ===========================
--  TABLE CryptageExpediteur
-- ===========================
CREATE TABLE CryptageExpediteur (
    idCompte INTEGER,
    idExpediteur INTEGER,
    publicKey VARCHAR(50),
    PRIMARY KEY (idCompte, idExpediteur),
    FOREIGN KEY (idCompte) REFERENCES Compte(id),
    FOREIGN KEY (idExpediteur) REFERENCES Expediteur(id)
);

-- ===========================
--  TABLE LienCommunaute
-- ===========================
CREATE TABLE LienCommunaute (
    idCommunauteSource INTEGER,
    idCommunauteCible INTEGER,
    description VARCHAR(255) NOT NULL,
    PRIMARY KEY (idCommunauteSource, idCommunauteCible),
    FOREIGN KEY (idCommunauteSource) REFERENCES Communaute(id),
    FOREIGN KEY (idCommunauteCible) REFERENCES Communaute(id)
);
