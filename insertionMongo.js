db = db.getSiblingDB('Resilience_NoSQL');

db.Personne.drop();
db.message.drop();
db.Service.drop();
db.FaitPartie.drop();

db.Personne.insertMany([
  {
    "_id": 1,
    "nom": "Skywalker",
    "prenom": "Luke",
    "localisation": { "latitude": "49.41604", "longitude": "2.818448" },
    "savoir_faire": [
      { "description": "Manier l'art du sabre", "degre": 5 },
      { "description": "Contrôler la force", "degre": 5 }
    ],
    "cle_publique_g1": "PUBKEY_JEDI_LUKE"
  },
  {
    "_id": 3,
    "nom": "Solo",
    "prenom": "Han",
    "localisation": { "latitude": "14.40741", "longitude": "2.64310" },
    "savoir_faire": [
      { "description": "Piloter un vaisseau spatial", "degre": 5 },
      { "description": "Manier une arme à feu", "degre": 5 }
    ],
    "cle_publique_g1": "PUBKEY_SMUGGLER_HAN"
  },
  {
    "_id": 9,
    "nom": "Vader",
    "prenom": "Darth",
    "cle_publique_g1": "PUBKEY_SITH_VADER"
  }
]);

db.message.insertMany([
  {
    "_id": 1,
    "expediteur_id": 10,
    "destinataire_id": 20,
    "contenu": "Exécutez l'ordre 66",
    "idRefMessage": null
  },
  {
    "_id": 101,
    "expediteur_id": 20,
    "destinataire_id": 10,
    "contenu": "C'est quoi l'ordre 66 ???",
    "idRefMessage": 1
  }
]);

db.Service.insertMany([
  { "_id": 501, "type": "Commercial", "description": "Vente de pièces détachées", "somme": 150 },
  { "_id": 502, "type": "Mecanique", "description": "Réparation droïdes", "somme": 30 },
  { "_id": 503, "type": "Commercial", "description": "Achat ferraille", "somme": 60 }
]);

db.FaitPartie.insertMany([
  { "idPersonne": 1, "idCommunaute": 17, "role": "membre", "exclu": false },
  { "idPersonne": 3, "idCommunaute": 17, "role": "membre", "exclu": false },
  { "idPersonne": 1, "idCommunaute": 2, "role": "membre", "exclu": false },
  { "idPersonne": 9, "idCommunaute": 2, "role": "ex-membre", "exclu": true }
]);