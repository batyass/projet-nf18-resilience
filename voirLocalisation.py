#!/usr/bin/python3
import utils

def afficher(id_user, conn):
    cur = conn.cursor()
    try:
        # 1. Sélection de la communauté
        print("\n--- Sélection de la communauté ---")
        sql_commu = """
            SELECT c.id, c.nom 
            FROM Communaute c 
            JOIN FaitPartie fp ON c.id = fp.idCommunaute 
            WHERE fp.idPersonne = %d AND fp.exclu = FALSE
        """ % id_user
        
        cur.execute(sql_commu)
        commus = cur.fetchall()

        if not commus:
            print("Vous ne faites partie d'aucune communauté.")
            return

        for c in commus:
            print(f"- {c[1]} (ID: {c[0]})")
        
        choix_commu = input("Entrez l'ID de la communauté pour voir ses membres : ")
        if not choix_commu.isdigit():
            print("ID invalide.")
            return
        id_commu = int(choix_commu)

        # 2. Liste des personnes de la communauté
        # On affiche tout le monde, y compris soi-même, au cas où on voudrait vérifier ses propres coordonnées
        sql_membres = """
            SELECT p.id, p.nom, p.prenom 
            FROM Personne p 
            JOIN FaitPartie fp ON p.id = fp.idPersonne 
            WHERE fp.idCommunaute = %d AND fp.exclu = FALSE
        """ % id_commu

        cur.execute(sql_membres)
        membres = cur.fetchall()

        if not membres:
            print("Aucun membre trouvé.")
            return

        print("\n--- Membres de la communauté ---")
        print(f"{'ID':<5} | {'Nom':<20} | {'Prénom'}")
        print("-" * 40)
        for m in membres:
            print(f"{m[0]:<5} | {m[1]:<20} | {m[2]}")

        # 3. Sélection de la personne cible
        cible = input("\nEntrez l'ID de la personne dont vous voulez voir la localisation : ")
        if not cible.isdigit():
            print("ID invalide.")
            return
        id_cible = int(cible)

        # 4. Récupération des coordonnées
        # On fait une jointure entre Personne -> Expediteur -> Coordonnees
        sql_coords = """
            SELECT p.nom, p.prenom, c.latitude, c.longitude
            FROM Personne p
            JOIN Expediteur e ON p.id = e.id
            JOIN Coordonnees c ON e.idCoordonnee = c.id
            WHERE p.id = %d
        """ % id_cible

        cur.execute(sql_coords)
        res = cur.fetchone()

        if res:
            nom = res[0]
            prenom = res[1]
            lat = res[2]
            lon = res[3]
            
            # Génération du lien OpenStreetMap
            # Format: https://www.openstreetmap.org/#map=17/LAT/LON
            url = f"https://www.openstreetmap.org/#map=17/{lat}/{lon}"
            
            print(f"\n--- Localisation de {prenom} {nom} ---")
            print(f"Latitude  : {lat}")
            print(f"Longitude : {lon}")
            print(f"Lien Map  : {url}")
            print("(Copiez ce lien dans votre navigateur pour voir la position)")
        else:
            print("\nCette personne n'a pas renseigné de coordonnées ou est introuvable.")

    except Exception as e:
        print("Erreur lors de la récupération des coordonnées : ", e)