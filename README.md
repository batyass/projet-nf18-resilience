# Projet NF18 — Résilience

## Description

Le projet Résilience s'inscrit dans une logique d'entraide et de mise en réseau des personnes et des communautés.
L'objectif est de développer une base de données relationnelle permettant de modéliser les interactions, savoir-faire et échanges entre individus et groupes.

Projet universitaire UTC, module NF18, groupe 4.

## Architecture technique

### Partie relationnelle (PostgreSQL)

- `LDD_Resilience_V1.sql` : création des tables du modèle relationnel (Personne, Communaute, Service, Message, LienPersonne, VoteContre, DelivreService, FaitPartie, SavoirFaire, DegreSavoirFaire, Coordonnees, Expediteur, Compte, CryptageExpediteur, LienCommunaute).
- `LMD_Resilience_V1.sql` : insertion des données d'exemple.
- `LLD_JSON.sql` : variante du modèle où les coordonnées et les comptes sont stockés dans des attributs JSON.
- `LMD_JSON.sql` : données d'exemple pour la variante JSON.
- `view.sql` : création des 3 vues :
  - `VueCommunaute` : communautés d'une personne et son statut d'exclusion ;
  - `VueMessage` : fil de discussion récursif (retrouve le message racine) ;
  - `VueProches` (vue de proximité) : expéditeurs à moins de 1 km (formule de Haversine).
- `SELECT.sql` : requêtes d'exemple sur la base.

### Partie NoSQL (MongoDB)

- `insertionMongo.js` : création de la base `Resilience_NoSQL` et insertion des documents (Personne, message, Service, FaitPartie) dans `mongosh`.
- `requeteMongoDB.js` : requêtes d'exemple sur la base MongoDB.

## Application Python en ligne de commande

L'application se connecte à PostgreSQL avec `psycopg2`.

- `menu.py` : point d'entrée, connexion à la base et boucle de connexion. Les variables de connexion (`HOST`, `USER`, `PASSWORD`, `DATABASE`) sont masquées par `***` : remplacez-les par vos valeurs avant l'exécution.
- `connPerso.py` : authentification par nom/prénom et menu principal de l'utilisateur.
- `gererCommu.py` : voir, rejoindre, créer et quitter une communauté.
- `gererLien.py` : voir, ajouter et supprimer des liens entre personnes.
- `gererMessage.py` : boîte de réception et envoi de messages.
- `voirLocalisation.py` : afficher la localisation d'une personne d'une communauté.
- `voterContre.py` : voter contre un membre d'une communauté.
- `proche.py` : afficher les personnes et communautés proches (moins de 1 km).
- `rendreService.py` : déclarer un service rendu.
- `creerService.py` : créer un service.
- `gererSavoirFaire.py` : ajouter un savoir-faire et déclarer son degré de maîtrise.
- `utils.py` : fonction utilitaire `quote` pour le formatage SQL.

## Création et remplissage de la base

### PostgreSQL

Exécuter les scripts dans cet ordre :

1. `LDD_Resilience_V1.sql` (création des tables)
2. `LMD_Resilience_V1.sql` (insertion des données)
3. `view.sql` (création des vues)

Pour la variante JSON, utiliser `LLD_JSON.sql` puis `LMD_JSON.sql`.

Exemple : `psql -d <base> -f LDD_Resilience_V1.sql`

### MongoDB

Dans `mongosh`, exécuter :

```
load("insertionMongo.js")
```

Puis, pour les requêtes d'exemple :

```
load("requeteMongoDB.js")
```

## Liste des fichiers

- `LDD_Resilience_V1.sql`
- `LMD_Resilience_V1.sql`
- `LLD_JSON.sql`
- `LMD_JSON.sql`
- `view.sql`
- `SELECT.sql`
- `MLD_Resilience_V1.1.txt`
- `PlantUML_Resilience_V2.1`
- `NDC.md`
- `insertionMongo.js`
- `requeteMongoDB.js`
- `menu.py`
- `connPerso.py`
- `gererCommu.py`
- `gererLien.py`
- `gererMessage.py`
- `voirLocalisation.py`
- `voterContre.py`
- `proche.py`
- `rendreService.py`
- `creerService.py`
- `gererSavoirFaire.py`
- `utils.py`
- `VoirCommu.py` (fichier vide)

## Participants

- Titouan Chevalier
- Marilou Ziri
- Safiya NGuyen
- Yassir Bizguirne

Encadrante : Mme Setitra
