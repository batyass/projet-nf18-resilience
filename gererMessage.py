#!/usr/bin/python3

def quote(s):
  if s:
    return f"'{s}'"
  else:
    return 'NULL'

def menu(id, conn):
  while True:
    print("\n--- Messagerie ---")
    print("1 - Boîte de réception")
    print("2 - Envoyer un nouveau message")
    print("3 - Retour au menu principal")
    choice = input("Votre choix : ")

    if choice == '1':
        lire_boite_reception(id, conn)
    elif choice == '2':
        envoyer_message(id, conn)
    elif choice == '3':
        break
    else:
        print("Choix invalide.")

def lire_boite_reception(id, conn):
    cur = conn.cursor()
    try:
        sql = "SELECT v.id, v.idExpediteur, v.contenu, v.idRefMessage, v.id_origine, p.nom, p.prenom FROM VueMessage v JOIN Personne p ON v.idExpediteur = p.id WHERE v.idDestinataire = %d ORDER BY v.id DESC" % (id)
        
        cur.execute(sql)
        messages = cur.fetchall()

        if not messages:
            print("\nVous n'avez aucun message.")
            return

        print(f"\n--- Vous avez {len(messages)} message(s) ---")
        for msg in messages:
            msg_id = msg[0]
            contenu = msg[2]
            id_ref = msg[3]
            id_origine = msg[4]
            nom_exp = f"{msg[6]} {msg[5]}"

            print(f"\n[ID: {msg_id}] De : {nom_exp}")
            
            if id_ref is None:
                print(f"   (Nouveau sujet)")
            else:
                print(f"   (Réponse au fil commencé au message #{id_origine})")
            
            print(f"   Contenu : {contenu}")

        rep = input("\nEntrez l'ID d'un message pour y répondre (ou Entrée pour quitter) : ")
        if rep and rep.isdigit():
            repondre_a_message(id, int(rep), conn)

    except Exception as e:
        print(f"Erreur lecture messages : {e}")

def envoyer_message(id_expediteur, conn):
    cur = conn.cursor()
    try:
        print("\n--- Nouveau Message ---")
        nom = input("Nom du destinataire : ")
        prenom = input("Prénom du destinataire : ")
        
        sql_dest = "SELECT id FROM Personne WHERE nom = %s AND prenom = %s" % (quote(nom), quote(prenom))
        cur.execute(sql_dest)
        res = cur.fetchone()
        
        if res:
            id_destinataire = res[0]
            contenu = input("Votre message : ")
            
            sql_insert = "INSERT INTO Message (idExpediteur, idDestinataire, contenu) VALUES (%d, %d, %s)" % (id_expediteur, id_destinataire, quote(contenu))
            cur.execute(sql_insert)
            conn.commit()
            print("Message envoyé !")
        else:
            print("Destinataire introuvable.")

    except Exception as e:
        print(f"Erreur envoi : {e}")
        conn.rollback()

def repondre_a_message(id_expediteur, id_message_source, conn):
    cur = conn.cursor()
    try:
        sql_source = "SELECT idExpediteur FROM Message WHERE id = %d" % (id_message_source)
        cur.execute(sql_source)
        res = cur.fetchone()
        
        if res:
            id_destinataire = res[0]
            
            print(f"Réponse au message #{id_message_source}...")
            contenu = input("Votre réponse : ")
            
            sql_insert = "INSERT INTO Message (idExpediteur, idDestinataire, contenu, idRefMessage) VALUES (%d, %d, %s, %d)" % (id_expediteur, id_destinataire, quote(contenu), id_message_source)
            
            cur.execute(sql_insert)
            conn.commit()
            print("Réponse envoyée !")
        else:
            print("Message source introuvable.")

    except Exception as e:
        print(f"Erreur réponse : {e}")
        conn.rollback()