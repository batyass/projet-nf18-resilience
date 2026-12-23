#!/usr/bin/python3
import utils

def create(conn):
    
    cur = conn.cursor()
    
    try:
        service = input("Nom du service : ")
        somme = input("Montant du service (NULL si aucun) : ")

        # Si ce n'est pas NULL, on convertit en int, sinon on garde la chaîne "NULL"
        if somme != "NULL":
            somme = int(somme)

        ts = input("Type de services : \n1 - Commercial, \n2 - Sans Contrepartie, \n3 - Contrepartie Non Identifie,\n4 - Contrepartie Identifie\n ")

        typeService = ""
        if ts == '1':
            typeService = 'Commercial'
        elif ts == '2': 
            typeService = "Sans Contrepartie" 
        elif ts == '3':
            typeService = "Contrepartie Non Identifie"
        elif ts == '4':
            typeService = "Contrepartie Identifie"
        
        # utils.quote ajoute des guillemets simples autour des chaînes
        service = utils.quote(service)
        typeService = utils.quote(typeService)
        
      
        # - Utilisation de %s partout (même pour somme) pour accepter "NULL" ou un nombre
        # - Ajout des parenthèses autour des variables pour le formatage
        sql = "INSERT INTO Service (description, somme, type) VALUES (%s, %s, %s)" % (service, somme, typeService)
        
        cur.execute(sql)
        
        # Sauvegarde des changements dans la base
        conn.commit()
        print("Service créé avec succès !")

    except Exception as e:
        
        print("Erreur lors de la création du service : ", e)
        conn.rollback() # Annule la transaction en cas d'erreur