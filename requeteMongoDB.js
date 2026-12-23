//REQUETE MONGODB

//La liste des personnes existantes
db.Personne.find()


//les messages qui font reference au message 1
db.message.find( {idRefMessage: 1}, {_id: 0, contenu: 1})

//Les services de type Commercial
db.Service.find({type: "Commercial"})

//Les personnes exclues de la communauté 2
db.FaitPartie.find({idCommunaute: 2, exclu: true})

//Service coutant plus de 50
db.Service.find({somme: {$gte: 50}}, {_id:0, description: 1, somme: 1})