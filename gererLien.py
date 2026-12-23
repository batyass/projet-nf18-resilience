#!/usr/bin/python3

def quote(s):
  if s:
    return f"'{s}'"
  else:
    return 'NULL'
  
def menu(id, conn):
  cur = conn.cursor()

  while True:
    print("\n--- Gestion des liens ---")
    print("1 - Voir mes liens")
    print("2 - Ajouter un lien")
    print("3 - Supprimer un lien")
    print("4 - Retour au menu principal")
    choice = input("Choisissez une option : ")

    if choice == '1':
        afficherliens(id, conn)
    elif choice == '2':
        ajouterlien(id, conn)
    elif choice == '3':
        supprimerlien(id, conn)
    elif choice == '4':
        break
    else:
        print("Option invalide. Veuillez réessayer.")

def afficherliens(id, conn):
    try:
        cur = conn.cursor()
        sql = "SELECT idPersonneCible, description FROM LienPersonne WHERE idPersonneSource = %d" % (id)
        cur.execute(sql)
        liens = cur.fetchall()
        if liens:
            print("\nMes liens :")
            for lien in liens:
                sql_nom = "SELECT prenom, nom FROM Personne WHERE id = %d" % (lien[0])
                cur.execute(sql_nom)
                personne = cur.fetchone()
                print(f" Tu {lien[1]} {personne[0]} {personne[1]}")
        else:
            print("Vous n'avez aucun lien")
    except Exception as e:
        print(f"Erreur lors de la récupération des liens : {e}")

def ajouterlien(id, conn):
    cur = conn.cursor()
    try:
      nom = input("Nom de la personne : ")
      prenom = input("Prènom de la personne : ")
      description = input("Description du lien : ")
      
      sql = "SELECT id FROM Personne WHERE nom = %s AND prenom = %s" % (quote(nom), quote(prenom))
      print(sql)
      cur.execute(sql)
      resultat = cur.fetchone()
      
      if resultat:
          id_cible = resultat[0]
          sql_insert = "INSERT INTO LienPersonne (idPersonneSource, idPersonneCible, description) VALUES (%d, %d, %s)" % (id, id_cible, quote(description))
          cur.execute(sql_insert)
          conn.commit()
          print(f"Lien ajouté avec {prenom} {nom}")
      else:
          print("Personne non trouvée")
          
    except Exception as e:
        print(f"Erreur lors de l'ajout du lien : {e}")

def supprimerlien(id, conn):
    cur = conn.cursor()
  
    try:
      nom = input("Nom de la personne : ")
      prenom = input("Prènom de la personne : ")
      
      sql = "SELECT id FROM Personne WHERE nom = %s AND prenom = %s" % (quote(nom), quote(prenom))
      cur.execute(sql)
      resultat = cur.fetchone()
      
      if resultat:
          id_cible = resultat[0]
          sql_delete = "DELETE FROM LienPersonne WHERE idPersonneSource = %d AND idPersonneCible = %d" % (id, id_cible)
          cur.execute(sql_delete)
          conn.commit()
          print(f"Lien supprimé avec {prenom} {nom}")
      else:
          print("Personne non trouvée")
          
    except Exception as e:
        print(f"Erreur lors de la suppression du lien : {e}")
