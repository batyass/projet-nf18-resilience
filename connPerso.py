#!/usr/bin/python3

import gererCommu
import creerService
import rendreService
import gererLien
import voterContre
import proche
import voirLocalisation
import gererMessage

def quote(s):
  if s:
    return '\'%s\'' % s
  else:
    return 'NULL'
def login(conn):
  cur = conn.cursor()
  nom = input("Nom : ")
  prenom = input("Prenom : ")

  try:
      sql = "SELECT id FROM personne WHERE nom = %s AND prenom = %s" %(quote(nom), quote(prenom))
      cur.execute(sql)
      raw = cur.fetchone()
      id = raw[0]
      print("\nBonjour %s %s! Que voulez faire ? \n" % (prenom, nom))

      choice = '1'
      while choice == '1' :
        print ("1 - Gerer une communauté")
        print ("2 - Gérer mes messages privé")
        print ("3 - Gérer mes liens avec d'autre personne")
        print ("4 - Gérer les services")
        print ("5 - S'opposer à un membre d'une communauté")
        print ("6 - Voir les proximités")
        print ("7 - Voir localisation d'une personne de ma communauté")
        print("Pour sortir, entrez autre chose\n")
        choice = input()  
        if choice == '1':
            gererCommu.menu(int(id), conn)
        if choice == '2':
            gererMessage.menu(int(id), conn)
        if choice == '3':
            gererLien.menu(int(id), conn)
        if choice == '4':
            print("1 - Créer un service\n 2 - Rendre un service")
            print("Pour sortir, entrez autre chose\n")
            c2 = input()
            if c2 == '1':
                creerService.create(conn)
            elif c2 == "2":
                rendreService.rendre(conn)
        if choice == '5':
            voterContre.voter(int(id), conn)
        if choice == '6':
            print("1 - Voir proche de soi\n 2 - Voir tous ceux qui sont proches entre eux")
            print("Pour sortir, entrez autre chose\n")
            c2 = input()
            if c2 == '1':
                proche.proche(id, conn)
            elif c2 == "2":
                proche.toutesProximites(conn)
        if choice == '7':
            voirLocalisation.afficher(id, conn)

  except TypeError as e:
    print("Personne inconnu")