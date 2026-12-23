#!/usr/bin/python3

def quote(s):
  if s:
    return '\'%s\'' % s
  else:
    return 'NULL'

def menu(id, conn):
  cur = conn.cursor()


  try:
      choice = input("Que souhaitez vous faire : \n 1 - Ajouter un savoir-faire\n 2 - déclarer un savoir-faire\n")
      if choice == '1':
          savoirfaire = input("Entrez le savoir-faire que vous souhaitez ajouter : ")
          sql = "INSERT INTO SavoirFaire (description) VALUES (%s)" % (quote(savoirfaire))
          cur.execute(sql)
          print("Savoir-faire : '%s' ajouté avec succès !" % (savoirfaire))
      elif choice == '2':
          sql = "SELECT * FROM SavoirFaire"
          cur.execute(sql)
          raw = cur.fetchone()
          print("Voici la liste des savoir-faire disponibles : \n")
          while raw:
              print ("- %d : %s" % (raw[0], raw[1]))
              raw = cur.fetchone()
          savoirfaire = int(input("Entrez l'ID du savoir-faire que vous maîtrisez : "))
          degreSavoirFaire = int(input("Entrez votre degré de maîtrise (1 à 5) : "))
          sql = "INSERT INTO DegreSavoirFaire VALUES (%d, %d, %d)" % (savoirfaire, id, degreSavoirFaire)
          cur.execute(sql)
          print("Degré de savoir-faire ajouté avec succès !")
          sql = "SELECT * FROM DegreSavoirFaire WHERE idExpediteur = %d" % (id)
          cur.execute(sql)
          print("Voici la liste de vos savoir-faire : \n")
          raw = cur.fetchone()
          while raw:
              print ("- Savoir-faire ID %d avec un degré de maîtrise de %d" % (raw[0], raw[2]))
              raw = cur.fetchone()
      
  except TypeError as e:
    print("Personne inconnu")