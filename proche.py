#!/usr/bin/python3
import utils

def proche(id_user, conn):
    """
    Affiche les personnes et communautés situées à moins de 1km de l'utilisateur.
    """
    cur = conn.cursor()
    try:
        # On sélectionne les voisins via la vue, et on joint avec Personne et Communaute
        # pour récupérer les noms. COALESCE permet de prendre le premier nom non nul trouvé.
        sql = """
            SELECT 
                vp.id_expediteur_2, 
                vp.distance_km,
                p.nom, 
                p.prenom, 
                c.nom
            FROM VueProches vp
            LEFT JOIN Personne p ON vp.id_expediteur_2 = p.id
            LEFT JOIN Communaute c ON vp.id_expediteur_2 = c.id
            WHERE vp.id_expediteur_1 = %d
            ORDER BY vp.distance_km ASC
        """ % id_user

        cur.execute(sql)
        voisins = cur.fetchall()

        print("\n--- Entités proches (moins de 1 km) ---")
        
        if not voisins:
            print("Aucune entité trouvée à proximité.")
            return

        # En-tête du tableau
        print(f"{'Type':<12} | {'Nom':<30} | {'Distance (km)'}")
        print("-" * 60)

        for v in voisins:
            v_id = v[0]
            dist = v[1]
            p_nom = v[2]
            p_prenom = v[3]
            c_nom = v[4]

            # Détermination du type et du nom à afficher
            if p_nom is not None:
                type_entite = "Personne"
                nom_affichage = f"{p_prenom} {p_nom}"
            elif c_nom is not None:
                type_entite = "Communauté"
                nom_affichage = c_nom
            else:
                type_entite = "Inconnu"
                nom_affichage = f"ID {v_id}"

            # Affichage formaté (distance arrondie à 3 décimales, ex: 0.125 km)
            print(f"{type_entite:<12} | {nom_affichage:<30} | {dist:.3f}")
            
    except Exception as e:
        print("Erreur lors de la recherche des proches : ", e)

def toutesProximites(conn):
    """
    Affiche toutes les paires d'entités proches dans la base de données.
    """
    cur = conn.cursor()
    try:
        sql = """
            SELECT 
                vp.id_expediteur_1,
                COALESCE(p1.prenom || ' ' || p1.nom, c1.nom, 'Inconnu'),
                vp.id_expediteur_2,
                COALESCE(p2.prenom || ' ' || p2.nom, c2.nom, 'Inconnu'),
                vp.distance_km
            FROM VueProches vp
            LEFT JOIN Personne p1 ON vp.id_expediteur_1 = p1.id
            LEFT JOIN Communaute c1 ON vp.id_expediteur_1 = c1.id
            LEFT JOIN Personne p2 ON vp.id_expediteur_2 = p2.id
            LEFT JOIN Communaute c2 ON vp.id_expediteur_2 = c2.id
            ORDER BY vp.distance_km ASC
        """
        
        cur.execute(sql)
        lignes = cur.fetchall()

        print("\n--- LISTE GLOBALE DES PROXIMITÉS (< 1 km) ---")
        
        if not lignes:
            print("Aucune proximité trouvée dans la base.")
            return

        # Affichage tableau
        # On définit des largeurs fixes pour que ce soit joli
        print(f"{'Entité A':<30} <--> {'Entité B':<30} | {'Distance'}")
        print("-" * 75)

        for row in lignes:
            nom_1 = row[1]
            nom_2 = row[3]
            dist = row[4]
            
            # row[0] et row[2] sont les IDs si besoin
            
            print(f"{nom_1:<30} <--> {nom_2:<30} | {dist:.3f} km")
            
    except Exception as e:
        print("Erreur lors de la récupération globale : ", e)