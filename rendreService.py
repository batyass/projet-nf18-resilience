#!/usr/bin/python3
import utils

def rendre(conn):
    cur = conn.cursor()
    try:
        print("\n--- Identification de la personne ---")
        nom = input("Nom de la personne : ")
        prenom = input("Prénom de la personne : ")

        #Récupérer l'ID de la personne
        # On utilise utils.quote pour sécuriser et formater les chaînes pour SQL
        sql_personne = "SELECT id FROM Personne WHERE nom = %s AND prenom = %s" % (utils.quote(nom), utils.quote(prenom))
        cur.execute(sql_personne)
        res = cur.fetchone()

        if not res:
            print("Erreur : Personne introuvable. Vérifiez l'orthographe.")
            return

        id_personne = res[0]
        print(f"Personne identifiée : {prenom} {nom} (ID: {id_personne})")

        #Afficher les services disponibles
        print("\n--- Choix du service à délivrer ---")
        sql_services = "SELECT id, description, type, somme FROM Service ORDER BY id"
        cur.execute(sql_services)
        services = cur.fetchall()

        if not services:
            print("Aucun service n'est disponible dans la base.")
            return

        # Affichage formaté pour que l'utilisateur puisse choisir
        print(f"{'ID':<5} | {'Description':<30} | {'Type':<25} | {'Coût'}")
        print("-" * 75)
        for s in services:
            s_id = s[0]
            desc = s[1]
            typ = s[2]
            # affichage de la somme si elle n'est pas nulle
            somme = str(s[3]) if s[3] is not None else "N/A"
            print(f"{s_id:<5} | {desc:<30} | {typ:<25} | {somme}")

        #Demander l'ID du service
        choix = input("\nEntrez l'identifiant (ID) du service que cette personne va délivrer : ")

        # Vérification que c'est bien un nombre
        if not choix.isdigit():
            print("Erreur : L'identifiant doit être un nombre entier.")
            return
        
        id_service = int(choix)

        #Insérer le lien dans la table DelivreService
        # Rappel table DelivreService : (idPersonne, idService)
        sql_insert = "INSERT INTO DelivreService (idPersonne, idService) VALUES (%d, %d)" % (id_personne, id_service)
        
        cur.execute(sql_insert)
        conn.commit()
        
        print(f"\nSuccès ! {prenom} {nom} délivre maintenant le service n°{id_service}.")

    except Exception as e:
        # En cas d'erreur (par exemple si la personne délivre déjà ce service), on annule
        print("Erreur lors de l'enregistrement : ", e)
        conn.rollback()