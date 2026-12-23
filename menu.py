#!/usr/bin/python3

import psycopg2
import connPerso


HOST = "tuxa.sme.utc"
USER = "nf18a023"
PASSWORD = "***"
DATABASE = "dbnf18a023"

# Connect to an existing database
conn = psycopg2.connect("host=%s dbname=%s user=%s password=%s" % (HOST, DATABASE, USER, PASSWORD))
#print (conn)

choice = '1'
while choice == '1' :
  print ("Pour vous connecter, entrez 1")
  print ("Pour sortir, entrez autre chose")
  choice = input()  
  if choice == '1':
    connPerso.login(conn)

conn.close()

# Close connection
conn.close()
#print (conn)