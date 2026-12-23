#!/usr/bin/python3

def quote(s):
    if s:
        return f"'{s}'"
    else:
        return 'NULL'
    
def menu(id, conn):
  while True:
    print("\n--- Gestion des Communautés ---")
    print("1 - Voir mes communautés")
    print("2 - Rejoindre une communauté (Liste disponible)")
    print("3 - Créer une nouvelle communauté")
    print("4 - Quitter une communauté")
    print("5 - Retour au menu principal")
    choice = input("Choisissez une option : ")

    if choice == '1':
        afficher_mes_communautes(id, conn)
    elif choice == '2':
        rejoindre_communaute(id, conn)
    elif choice == '3':
        creer_communaute(id, conn)
    elif choice == '4':
        quitter_communaute(id, conn)
    elif choice == '5':
        break
    else:
        print("Option invalide. Veuillez réessayer.")

def afficher_mes_communautes(id, conn):
    try:
        cur = conn.cursor()
        sql = "SELECT c.nom FROM Communaute c JOIN FaitPartie f ON c.id = f.idCommunaute WHERE f.idPersonne = %d" % (id)
        cur.execute(sql)
        commos = cur.fetchall()
        
        if commos:
            print("\nJe fais partie de :")
            for com in commos:
                print(f" - {com[0]}")
        else:
            print("Vous ne faites partie d'aucune communauté.")
    except Exception as e:
        print(f"Erreur lors de la récupération des communautés : {e}")

def rejoindre_communaute(id, conn):
    cur = conn.cursor()
    try:
        print("\n--- Communautés existantes ---")
        sql_all = "SELECT nom FROM Communaute ORDER BY id"
        cur.execute(sql_all)
        toutes_commos = cur.fetchall()
        for c in toutes_commos:
            print(f" > {c[0]}")
        print("------------------------------")

        nom_commu = input("Nom de la communauté à rejoindre : ")
        
        sql = "SELECT id FROM Communaute WHERE nom = %s" % (quote(nom_commu))
        cur.execute(sql)
        resultat = cur.fetchone()
        
        if resultat:
            id_commu = resultat[0]
            
            sql_verif = "SELECT * FROM FaitPartie WHERE idPersonne = %d AND idCommunaute = %d" % (id, id_commu)
            cur.execute(sql_verif)
            if cur.fetchone():
                print(f"Vous faites déjà partie de {nom_commu} !")
            else:
                sql_insert = "INSERT INTO FaitPartie (idPersonne, idCommunaute) VALUES (%d, %d)" % (id, id_commu)
                cur.execute(sql_insert)
                conn.commit()
                print(f"Félicitations, vous avez rejoint {nom_commu} !")
        else:
            print("Communauté introuvable.")
          
    except Exception as e:
        print(f"Erreur lors de l'adhésion : {e}")
        conn.rollback()

def creer_communaute(id_perso, conn):
    cur = conn.cursor()
    try:
        nom_commu = input("Nom de la nouvelle communauté : ")
        if not nom_commu.strip():
            print("Le nom ne peut pas être vide.")
            return
        sql_verif = "SELECT id FROM Communaute WHERE nom = %s" % (quote(nom_commu))
        cur.execute(sql_verif)
        if cur.fetchone():
            print(f"Erreur : La communauté {nom_commu} existe déjà !")
            return
        sql_expediteur = "INSERT INTO Expediteur (idCoordonnee) VALUES (NULL) RETURNING id"
        cur.execute(sql_expediteur)
        new_id = cur.fetchone()[0]

        sql_commu = "INSERT INTO Communaute (id, nom) VALUES (%d, %s)" % (new_id, quote(nom_commu))
        cur.execute(sql_commu)

        sql_membre = "INSERT INTO FaitPartie (idPersonne, idCommunaute) VALUES (%d, %d)" % (id_perso, new_id)
        cur.execute(sql_membre)

        conn.commit()
        print(f"Succès ! La communauté {nom_commu} a été créée (ID: {new_id}) et vous l'avez rejointe.")

    except Exception as e:
        print(f"Erreur lors de la création de la communauté : {e}")
        conn.rollback()

def quitter_communaute(id, conn):
    cur = conn.cursor()
    try:
        nom_commu = input("Nom de la communauté à quitter : ")
        sql = "SELECT id FROM Communaute WHERE nom = %s" % (quote(nom_commu))
        cur.execute(sql)
        resultat = cur.fetchone()
        
        if resultat:
            id_commu = resultat[0]
            
            sql_delete = "DELETE FROM FaitPartie WHERE idPersonne = %d AND idCommunaute = %d" % (id, id_commu)
            cur.execute(sql_delete)

            if cur.rowcount > 0:
                conn.commit()
                print(f"Vous avez quitté {nom_commu}.")
            else:
                print(f"Vous ne faisiez pas partie de {nom_commu}.")
        else:
            print("Communauté introuvable.")
          
    except Exception as e:
        print(f"Erreur lors du départ de la communauté : {e}")
        conn.rollback()