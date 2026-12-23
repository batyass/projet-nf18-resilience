--La liste des personnes existantes--
SELECT * FROM Personne;

--Les personnes qui font partie de la communauté alliance rebelle--

SELECT p.nom, p.prenom from personne p 
JOIN FaitPartie fp on p.id = fp.idPErsonne 
JOIN Communaute c on fp.idCommunaute=c.id 
WHERE c.nom = 'Alliance Rebelle' and fp.exclu = FALSE;

--Les personnes qui ont déjà été exclues d'une communauté avec precision de la communauté dont ils ont été exclus--
SELECT distinct p.nom, p.prenom, c.nom from personne p 
JOIN FaitPartie fp on p.id = fp.idPErsonne 
JOIN Communaute c on fp.idCommunaute=c.id 
WHERE fp.exclu = TRUE;


--les personnes qui ont un lien entre eux et la nature de ce lien--
SELECT p1.prenom, p1.nom, lp.description,p2.nom, p2.prenom 
FROM personne p1 JOIN LienPersonne lp on p1.id = lp.idPersonneSource 
JOIN personne p2 on p2.id = lp.idPersonneCible;

--les personnes qui ont eliminé un individu--
SELECT p.nom, p.prenom from personne p 
JOIN delivreservice ds on ds.idpersonne=p.id 
JOIN Service on ds.idservice=service.id 
WHERE service.description='Éliminer un individu';

--Le nom des services rendus et le nombre de fois qu'un service a été réalisé--

SELECT count(p.id) as nbServiceRendu, service.description 
FROM personne p 
JOIN delivreservice ds on ds.idpersonne=p.id 
JOIN Service on ds.idservice=service.id  
GROUP BY service.description;


--les messages qui font reference au message 1--
SELECT contenu from message where idRefMessage=1;


--les coordonnees d'un expediteur--
select nom, prenom, latitude, longitude 
from coordonnees c join expediteur e on c.id=e.idCoordonnee 
join personne p on p.id=e.id;

--pour chaque personne le nombre de votes contre elle, avec son nom et prénom, trié du plus voté au moins voté--
SELECT v.idPersonneAVire, pt.nom   AS cible_nom, pt.prenom AS cible_prenom, COUNT(*) AS nb_votes
FROM VoteContre v
LEFT JOIN Personne pt ON pt.id = v.idPersonneAVire
GROUP BY v.idPersonneAVire, pt.nom, pt.prenom
ORDER BY nb_votes DESC;
