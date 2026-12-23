# Note de Cadrage — Projet NF18 : Résilience

## 1. Contexte et objectifs

Le projet **Résilience** s’inscrit dans une logique d’**entraide et de mise en réseau** des personnes et des communautés.  
L’objectif est de développer une **base de données relationnelle** permettant de modéliser les interactions, savoir-faire et échanges entre individus et groupes.

## 2. Périmètre du projet

Voici une description fonctionnelle du projet:

Personnes(id (clé), nom, prénom) 
- Personne peut faire partie d'une communauté et est administrateur de la communauté (*_*)
- personne peut avoir des liens avec d'autres personnes qui est décrit (*_*) unidirectionnel
- Une personne peut posséder des comptes en G1(1_n)
- Une personne peut se localiser grâce aux coordonnées (*_*)

Communauté(id (clé), nom, sujet)
- Une communauté peut avoir un lien avec d'autres communautés qui est décrit (*_*) unidirectionnel.
- Une communauté peut posséder des comptes en G1 (1_n)
- méthode qui permet d'exclure une personne d'une communauté

Savoir-faire(nom (clé))
- Une communauté peut posséder un savoir-faire avec un degré de 1 à 5 (*_*)
- une personne peut posséder un savoir-faire avec un degré de 1 à 5 (*_*)

Service (nom) héritage avec sous types {sans contrepartie, contrepartie d'un service identifié, contrepartie d'un service non identifié,commercial}
- Si le type est commercial  l'attribut somme est renseigné.

Compte G1(id, solde)
- Lorsqu'un compte est lié à une communauté ou à une personne, une clé publique est créée. et est stocké dans une liste de clés

Message(id_exp, contenu)
- Association entre message et personnes et message communauté (*_*),
- Un message peut être précédé par un autre message (*_*)
Coordonnees(latitude, longitude, url)
- url est généré pour ouvrir openstreetmap.

Nous nous assurerons du développement de **vues spécialisées** :
    - Vue communauté : permet pour chaque personne d'avoir la liste des communautés auxquelles il déclare appartenir avec un booléen qui détermine si la personne est exclue ou non.

    - Vue message : permet de visualiser chaque message en ajoutant l'identifiant du message d'origine lorsque le message s'inscrit dans un fil historique. Par exemple si C → B → A alors on veut voir la référence à A lorsqu'on affiche C.

    - Vue proches : permet de visualiser les communautés et personnes proches de chaque personne et communauté (à une distance inférieure à 1km)

## 3. Livrables attendus et planning

Les livrables attendus sont précisés sur l'espace moodle, voici la version personnalisé pour notre groupe:
Les livrables sont à rendre avant 23h59

    - README (avec le sujet du projet et les noms des membres du groupe) lors de la création du Gitlab du projet
    - NDC + première version du MCD : 8 octobre 2025
    - MCD corrigé + première version du MLD : 22 octobre 2025
    - MLD corrigé + SQL (CREATE et INSERT) : 29 octobre 2025
    - SQL (SELECT, GROUP BY) +première applic. python : 5 novembre 2025
    - Application python finalisée : 3 decembre 2025
    - NoSQL R-JSON : 17 decembre 2025

## 4. Ressources

- PostgreSQL
- python
- GitLab pour la collaboration et la gestion du projet
- technologies vues en cours
- Encadrement : Mme Setitra.

## 5. Risques identifiés

Nous ferons attention à faire des schéma relationnels les moins complexes possibles. Nous veillerons à respecter le planning. Nous éviterons les validations précoces de nos différents modèles. Nous nous assurerons de la bonne implémentation des modèles via de nombreux test. Nous veillerons à faire les calculs les plus simples possible.
Cette liste est bien sûr non exhaustive.

## 6. Parties prenantes

**Encadrante** : Mme Setitra 
**Équipe projet** : Groupe 4 — Étudiants du module NF18 :
- Marilou Ziri
- Titouan Chevalier
- Safiya NGuyen
- Yassir Bizguirne
**Utilisateurs finaux** : Personnes et communautés souhaitant échanger des savoir-faire ou des services
**Commanditaire** : Equipe pédagogique de NF18

