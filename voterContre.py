#!/usr/bin/python3
import utils

def voter(id_votant, conn):
    cur = conn.cursor()
    try:
        # 1. Choisir une communauté (pour filtrer les cibles potentielles)
        print("\n--- Sélection de la communauté ---")
        # On cherche les communautés dont fait partie le votant pour qu'il ne vote que contre des gens qu'il côtoie
        sql_commu = """
            SELECT c.id, c.nom 
            FROM Communaute c 
            JOIN FaitPartie fp ON c.id = fp.idCommunaute 
            WHERE fp.idPersonne = %d AND fp.exclu = FALSE
        """ % id_votant
        
        cur.execute(sql_commu)
        commus = cur.fetchall()

        if not commus:
            print("Vous ne faites partie d'aucune communauté, vous ne pouvez pas voter.")
            return

        print("Dans quelle communauté se trouve la personne contre qui vous voulez voter ?")
        for c in commus:
            print(f"- {c[1]} (ID: {c[0]})")
        
        choix_commu = input("Entrez l'ID de la communauté : ")
        if not choix_commu.isdigit():
            print("ID invalide.")
            return
        id_commu = int(choix_commu)

        # 2. Afficher les membres de cette communauté (Cibles potentielles)
        # On exclut le votant lui-même (on ne vote pas contre soi-même)
        sql_membres = """
            SELECT p.id, p.nom, p.prenom 
            FROM Personne p 
            JOIN FaitPartie fp ON p.id = fp.idPersonne 
            WHERE fp.idCommunaute = %d AND p.id != %d AND fp.exclu = FALSE
        """ % (id_commu, id_votant)

        cur.execute(sql_membres)
        membres = cur.fetchall()

        if not membres:
            print("Il n'y a personne d'autre que vous dans cette communauté.")
            return

        print("\n--- Membres de la communauté ---")
        print(f"{'ID':<5} | {'Nom':<20} | {'Prénom'}")
        print("-" * 40)
        for m in membres:
            print(f"{m[0]:<5} | {m[1]:<20} | {m[2]}")

        # 3. Saisie de la cible
        cible = input("\nEntrez l'ID de la personne que vous voulez exclure : ")
        if not cible.isdigit():
            print("ID invalide.")
            return
        id_cible = int(cible)

        # Vérification basique que la cible est bien dans la liste affichée
        ids_possibles = [m[0] for m in membres]
        if id_cible not in ids_possibles:
            print("Erreur : Cette personne ne fait pas partie de cette communauté.")
            return

        # 4. Enregistrement du vote
        # La table VoteContre est définie comme (idPersonneVotante, idPersonneAVire)
        sql_vote = "INSERT INTO VoteContre (idPersonneVotante, idPersonneAVire) VALUES (%d, %d)" % (id_votant, id_cible)
        
        cur.execute(sql_vote)
        conn.commit()
        
        print("\nVote enregistré avec succès ! Si assez de personnes votent contre ce membre, il sera exclu.")

    except Exception as e:
        print("Erreur lors du vote (vous avez peut-être déjà voté contre cette personne) : ", e)
        conn.rollback()