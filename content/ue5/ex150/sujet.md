# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 150

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 50, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2029. Le Muséum d'Ardemance est un muséum d'histoire naturelle doté d'un planétarium. Il est géré par un établissement public de coopération culturelle créé en 2019 par Ardemance Métropole, une métropole de l'ouest de la France, qui en est le membre majoritaire, par le département et par l'université d'Ardemance. Il exploite deux sites : le muséum du centre-ville, bâtiment de 1880 rénové en 2022, qui réunit les galeries d'exposition, un planétarium de 180 places ouvert en 2022 et une boutique ; le centre de conservation et de recherche, ouvert en 2016 en périphérie, qui abrite les réserves à climat régulé, un laboratoire de numérisation et une bibliothèque scientifique. Ses collections comptent environ 1 800 000 spécimens de zoologie, de botanique, de géologie et de paléontologie, dont 35 % sont inventoriés dans son logiciel de gestion des collections. En 2028, le muséum a accueilli 380 000 entrées, dont 90 000 élèves venus en groupes scolaires, et le planétarium 110 000 spectateurs ; 9 500 personnes sont titulaires du pass annuel. Son programme de sciences participatives réunit 7 000 observateurs volontaires majeurs, qui ont transmis 150 000 observations d'espèces en 2028. L'établissement compte 172 agents permanents : 46 dans la conservation et la recherche, 58 dans l'accueil, la médiation et le planétarium, 30 dans les bâtiments, la sécurité et la technique, et 38 dans l'administration, la communication et les fonctions support. Ses produits de 2028 se sont élevés à 22 M€ : 15 M€ de contributions de ses membres, 3,9 M€ de billetterie, 1,4 M€ de boutique et de locations d'espaces, 0,9 M€ de programmes de recherche et 0,8 M€ de mécénat. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le projet d'établissement « Nature en partage 2033 », adopté en 2028, fixe quatre objectifs : rendre les collections accessibles, en portant à 60 % la part des spécimens inventoriés et en publiant un portail des collections en ligne ; élargir les publics, avec 450 000 entrées en 2033, une offre pour les publics éloignés des musées et l'ouverture en 2031 d'une galerie « Vivant en mouvement » riche en dispositifs interactifs ; développer la recherche et les sciences participatives avec les universités et les réseaux de muséums ; devenir un établissement exemplaire dans la transition écologique, pour ses bâtiments, ses expositions et son numérique. Le service du numérique, de 7 personnes, gère le logiciel de gestion des collections utilisé depuis 2012, installé sur un serveur du centre de conservation ; le réseau et les postes des deux sites ; le logiciel de pilotage du planétarium, maintenu par son fournisseur ; la caisse de la boutique ; la messagerie et la bureautique, en mode SaaS. La billetterie et la réservation des groupes, en mode SaaS, ont été souscrites en 2023 par la direction des publics ; le site internet a été refondu en 2024 par une agence choisie par la direction de la communication ; l'application de sciences participatives a été développée en 2021 avec l'université, qui l'héberge ; la gestion technique des bâtiments, qui régule le climat des réserves, relève du service des bâtiments ; les progiciels de gestion financière et de paie sont mis à disposition par la métropole. Les dépenses du système d'information se sont élevées à environ 1,2 M€ en 2028.

Vous êtes l'administrateur (l'administratrice) général(e) du Muséum, en poste depuis 2028 et rattaché(e) à la directrice, Mme Sylvie ARMANTIER, conservatrice et naturaliste. Vous dirigez l'administration, les finances, les ressources humaines, les bâtiments et le service du numérique, dont le responsable, M. Nicolas DERSANVAL, vous est rattaché. Le conseil d'administration est présidé par Mme Odile PERDILLAC, vice-présidente de la métropole chargée de la culture. La directrice vous confie trois travaux : aligner, organiser et outiller le système d'information de l'établissement (dossier 1) ; fiabiliser, analyser et gouverner les données et piloter le service du numérique (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du Muséum d'Ardemance et chiffres clés

Le Muséum d'Ardemance est un muséum d'histoire naturelle doté d'un planétarium. Il est géré par un établissement public de coopération culturelle créé en 2019 par Ardemance Métropole, métropole de l'ouest de la France et membre majoritaire, par le département et par l'université d'Ardemance. Mme Odile PERDILLAC, vice-présidente de la métropole chargée de la culture, préside le conseil d'administration. Mme Sylvie ARMANTIER, conservatrice et naturaliste, dirige l'établissement. L'administrateur (l'administratrice) général(e), en poste depuis 2028, lui est rattaché(e) : il (elle) dirige l'administration, les finances, les ressources humaines, les bâtiments et le service du numérique, dont le responsable est M. Nicolas DERSANVAL. Les directions métiers sont la direction des collections et de la recherche, la direction des publics (accueil, médiation, planétarium, billetterie) et la direction de la communication et du mécénat. L'année civile sert de référence : 2028 est la dernière année close.

**Les deux sites**

- le muséum du centre-ville, bâtiment de 1880 rénové en 2022 : galeries d'exposition, planétarium de 180 places ouvert en 2022, boutique ;
- le centre de conservation et de recherche, ouvert en 2016 en périphérie : réserves à climat régulé, laboratoire de numérisation, bibliothèque scientifique.

**Le Muséum d'Ardemance en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Collections | environ 1 800 000 spécimens de zoologie, de botanique, de géologie et de paléontologie |
| Part des spécimens inventoriés dans le logiciel de gestion des collections | 35 % |
| Entrées au muséum | 380 000, dont 90 000 élèves venus en groupes scolaires (les élèves ne sont pas enregistrés nominativement) |
| Spectateurs du planétarium | 110 000 |
| Titulaires du pass annuel | 9 500 |
| Observateurs volontaires du programme de sciences participatives | 7 000, tous majeurs |
| Observations d'espèces transmises par les observateurs | 150 000 |
| Produits | 22 M€ : 15 M€ de contributions des membres, 3,9 M€ de billetterie, 1,4 M€ de boutique et de locations d'espaces, 0,9 M€ de programmes de recherche, 0,8 M€ de mécénat |
| Agents permanents | 172 : 46 dans la conservation et la recherche ; 58 dans l'accueil, la médiation et le planétarium ; 30 dans les bâtiments, la sécurité et la technique ; 38 dans l'administration, la communication et les fonctions support, dont les 7 personnes du service du numérique |
| Dépenses du système d'information | environ 1,2 M€ |

**Le système d'information en quelques lignes**

Outils gérés par le service du numérique :
- le logiciel de gestion des collections, utilisé depuis 2012 et installé sur un serveur du centre de conservation ;
- le réseau et les postes de travail des deux sites ;
- le logiciel de pilotage du planétarium, maintenu par son fournisseur ;
- la caisse de la boutique ;
- la messagerie et la bureautique, en mode SaaS.

Outils choisis ou gérés hors du service du numérique :
- la billetterie et la réservation des groupes, en mode SaaS, souscrites en 2023 par la direction des publics ;
- le site internet, refondu en 2024 par une agence choisie par la direction de la communication et du mécénat ;
- l'application de sciences participatives, développée en 2021 avec l'université d'Ardemance, qui l'héberge ;
- la gestion technique des bâtiments, qui régule le climat des réserves et relève du service des bâtiments ;
- les progiciels de gestion financière et de paie, mis à disposition par la métropole.

Les paiements par carte passent par un prestataire de paiement : l'établissement ne conserve pas les données des cartes.

**Le projet d'établissement « Nature en partage 2033 » (adopté en 2028)**

1. Rendre les collections accessibles : porter à 60 % la part des spécimens inventoriés et publier un portail des collections en ligne.
2. Élargir les publics : 450 000 entrées en 2033, une offre pour les publics éloignés des musées et l'ouverture en 2031 de la galerie « Vivant en mouvement », riche en dispositifs interactifs.
3. Développer la recherche et les sciences participatives avec les universités et les réseaux de muséums.
4. Devenir un établissement exemplaire dans la transition écologique, pour ses bâtiments, ses expositions et son numérique.

### ANNEXE 3.1 – La demande d'audit du système d'information des publics (extrait de la délibération du conseil d'administration du jeudi 22 mars 2029 et constats rassemblés par l'administrateur (l'administratrice) général(e), avril et mai 2029)

**A. Extrait de la délibération du conseil d'administration**

« Après plusieurs réclamations de visiteurs et d'enseignants, le conseil d'administration demande à la directrice de faire réaliser un audit du système d'information des publics : billetterie en ligne et réservation des groupes, caisses de l'accueil et de la boutique, vente des séances du planétarium et données des visiteurs. Les conclusions lui seront présentées lors de sa séance du jeudi 29 novembre 2029. Trois membres ont posé chacun une question :
- Mme Odile PERDILLAC, présidente : "Nos visiteurs et nos enseignants peuvent-ils acheter et réserver sans incident, et ce que nous vendons correspond-il à ce que nous encaissons ?"
- Le représentant de l'université : "Les données de nos visiteurs et des enseignants sont-elles protégées et conservées comme elles doivent l'être ?"
- Le représentant du département : "Qui a choisi ces outils, qui en répond et qui les contrôle ?" »

**B. Constats rassemblés par l'administrateur (l'administratrice) général(e)**

| Thème | Constat |
|---|---|
| Ventes en ligne et paiements | Au premier trimestre 2029, sur environ 31 000 commandes passées en ligne, l'agent de l'administration qui compare chaque mois les ventes de la billetterie et les versements du prestataire de paiement relève 140 commandes payées sans billet émis et 60 billets émis sans paiement reçu, soit moins de 1 % des commandes. Personne ne sait expliquer ces écarts : les deux outils ne sont reliés que par un export mensuel. |
| Séances du planétarium | Le week-end et pendant les vacances, la caisse de la boutique vend aussi des billets du planétarium pour réduire l'attente ; ces ventes sont ressaisies le lundi dans la billetterie. En 2028, 35 séances ont été survendues : des spectateurs munis d'un billet n'ont pas trouvé de place. |
| Réservations des groupes | De septembre 2028 à mars 2029, 48 réclamations d'enseignants : 19 réservations introuvables dans le module de réservation des groupes le jour de la visite, 29 confirmations jamais reçues. |
| Contrat de la billetterie | La billetterie et la réservation des groupes ont été souscrites en 2023 par la direction des publics, par l'acceptation en ligne des conditions générales de l'éditeur : aucune clause de réversibilité, aucun engagement de disponibilité négocié ; le service du numérique n'a pas le contrat. |
| Accès | La billetterie compte 92 comptes nominatifs, pour 58 agents permanents de l'accueil, de la médiation et du planétarium et une quinzaine de vacataires présents en 2029 ; la liste n'a jamais été revue depuis 2023. Aux quatre caisses de l'accueil et à la caisse de la boutique, les agents se connectent avec un compte commun par caisse, dont le mot de passe n'a pas changé depuis 2023 ; tous ces comptes peuvent rembourser un billet. |
| Données des visiteurs | Les données des acheteurs en ligne, des titulaires du pass annuel et des enseignants sont conservées depuis mars 2023, sans durée fixée ; la billetterie ne figure pas au registre des activités de traitement tenu par Mme Inès HERVAUDIN, personne chargée de la protection des données. |

**C. Qui peut conduire l'audit ?**

- Mme Claire MORFRESNE, auditrice interne de la métropole : le service d'audit interne de la métropole peut intervenir dans les établissements dont la métropole est membre, à la demande de leur conseil d'administration. Elle a conduit plusieurs audits des systèmes d'information de la métropole ; son service n'est intervenu ni dans le choix ni dans l'exploitation des outils des publics du Muséum. Elle propose 25 jours d'auditeur de septembre à mi-novembre 2029, sans coût pour le Muséum.
- Un cabinet spécialisé dans l'audit des systèmes d'information propose 20 jours d'auditeur pour 30 k€, à partir de septembre 2029.
- M. Nicolas DERSANVAL, responsable du service du numérique : « Nous connaissons les outils mieux que personne : mon équipe peut faire cet audit elle-même, et plus vite. »
- Mme Nadège BRISSAUDEL, directrice des publics : « Je veux bien un auditeur, à condition qu'il comprenne nos métiers et qu'il ne vienne pas pendant les vacances de la Toussaint, notre période la plus chargée. »

Aucune norme d'audit, aucun audit légal, aucune écriture et aucune règle comptable ou budgétaire ne sont attendus ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 3.2 – Le registre des prêts entre muséums (extrait de la proposition du bureau du réseau SYLVALIA et note de la directrice, mai 2029)

**A. Extrait de la proposition du bureau du réseau**

« Le réseau SYLVALIA réunit douze muséums d'histoire naturelle de l'ouest de la France, dont le Muséum d'Ardemance, qui se prêtent des spécimens pour leurs expositions et leurs recherches. Chacun suit aujourd'hui ses prêts dans ses propres fichiers ; en 2027, un spécimen est revenu abîmé d'un prêt et les deux muséums ont produit deux constats d'état de départ différents, sans pouvoir établir lequel était le bon.

Nous proposons un registre distribué à permission des prêts entre les membres. Seuls les douze muséums membres, admis par l'assemblée du réseau, tiennent chacun un nœud ; chaque nœud détient une copie complète du registre. On y inscrit, pour chaque prêt : le numéro d'inventaire du spécimen, le muséum prêteur, le muséum emprunteur, les dates de départ et de retour, ainsi que l'empreinte numérique de chaque document (convention de prêt, constats d'état au départ et au retour, photographies, documents de provenance). Les documents eux-mêmes restent dans chaque muséum, et aucun nom de personne n'est inscrit.

Une inscription n'est acceptée que si elle est signée électroniquement par le muséum prêteur et par le muséum emprunteur. Les inscriptions sont regroupées en blocs chaque nuit ; chaque bloc contient l'empreinte du bloc précédent et n'est ajouté à toutes les copies qu'après avoir été vérifié par au moins sept des douze nœuds. Une inscription ne peut plus être modifiée : une erreur se corrige par une nouvelle inscription. La participation coûte 4 k€ par an et par muséum. »

**B. Note de Mme Sylvie ARMANTIER, directrice**

- En 2028, le Muséum a prêté 140 spécimens au cours de 25 prêts et en a emprunté 60 au cours de 10 prêts ; « Nature en partage 2033 » prévoit davantage de prêts avec les réseaux de muséums.
- « Le réseau a déjà un site commun, tenu par le muséum qui en assure le secrétariat. En quoi ce registre est-il différent d'une base de données commune que ce muséum hébergerait pour nous tous ? »

Le registre ne porte aucun jeton ni aucune monnaie numérique. Aucun développement n'est attendu et aucune règle du code du patrimoine n'est à exposer.

### ANNEXE 3.3 – Deux incidents, une demande et trois positions (chronologie établie par l'administrateur (l'administratrice) général(e), courrier de la métropole et extrait du comité de direction, novembre 2028 à avril 2029)

**A. Deux incidents**

- **Lundi 6 novembre 2028** : le disque du laboratoire de numérisation sur lequel sont enregistrés les modèles 3D tombe en panne. Le laboratoire achète et gère lui-même ses disques, sans le service du numérique. Un technicien copiait chaque vendredi ce disque sur un second disque, rangé dans la même pièce : cette copie est illisible depuis une mise à jour de 2026, sans que personne l'ait remarqué, car aucune restauration n'avait jamais été essayée. Les modèles 3D réalisés en 2027 et en 2028, environ 150, sont perdus. Deux techniciens les refont depuis à partir des fichiers bruts des prises de vue, conservés sur un autre disque : il leur faudra environ huit mois.
- **Mardi 13 mars 2029** : un médiateur reçoit un courriel qui imite l'écran de connexion de la messagerie (« votre boîte est pleine, reconnectez-vous ») et y saisit son identifiant et son mot de passe. La messagerie, en mode SaaS, ne demande qu'un identifiant et un mot de passe : l'authentification à deux facteurs, proposée par l'éditeur, n'a jamais été activée.
- **Du mardi 13 au jeudi 15 mars 2029** : depuis ce compte, un tiers envoie 400 courriels à des enseignants qui avaient réservé une visite. Les courriels, au nom du Muséum, rappellent la date de la visite et demandent un « règlement de réservation » de 90 € par virement sur un compte inconnu. La boîte du médiateur contenait tous ses échanges avec les écoles depuis 2023 : noms, adresses électroniques professionnelles et établissements d'environ 1 200 enseignants, dates des visites.
- **Jeudi 15 mars 2029** : à 10 h, une enseignante appelle l'accueil pour vérifier la demande ; à 16 h, le service du numérique change le mot de passe du compte. Il n'informe personne d'autre : « c'était un simple piratage de boîte ».
- **Lundi 19 mars 2029** : Mme Inès HERVAUDIN, personne chargée de la protection des données, apprend l'incident par le message d'un directeur d'école. Le Muséum n'a aucune procédure de gestion des violations de données. Au 2 avril, aucun enseignant n'a été prévenu par le Muséum ; six établissements ont fait le virement.
- **Repères** : aucune sensibilisation aux faux courriels n'a jamais été organisée ; les agents de l'accueil et de la médiation échangent chaque jour par courriel avec les enseignants.

**B. Le courrier de la direction du numérique de la métropole (avril 2029)**

« La métropole a adopté en 2028 une politique de sécurité du système d'information fondée sur ISO/IEC 27001:2022. Elle demande aux établissements dont elle est membre d'aligner la leur sur cette politique d'ici à la fin de 2030 : désigner un référent de la sécurité, apprécier les risques, appliquer le socle de mesures de la métropole, et rendre compte chaque année au comité de sécurité de la métropole. Aucune certification n'est demandée. »

**C. Extrait du comité de direction du lundi 2 avril 2029**

- M. Nicolas DERSANVAL, responsable du service du numérique : « Appliquer la norme de la métropole à un établissement de 172 agents ? Nous n'avons ni responsable de la sécurité ni le temps. Achetons plutôt un logiciel de filtrage des courriels : cela suffira. »
- M. Corentin QUINTERAC, responsable de la numérisation : « Nos disques sont du matériel de laboratoire : la sécurité informatique ne nous concerne pas. »
- Mme Inès HERVAUDIN : « On me cite cinq références : ISO/IEC 27001:2022, ISO/IEC 27002:2022, EBIOS Risk Manager, le guide d'hygiène informatique de l'ANSSI et le RGPD. Lesquelles s'imposent à nous, et par où commencer ? »

Les modèles 3D ne contiennent aucune donnée personnelle. Aucun test technique de sécurité, aucune démarche de certification, aucune qualification pénale, aucune sanction et aucun assujettissement à déterminer ne sont attendus.

### ANNEXE 3.4 – Les systèmes critiques du muséum (note commune de M. Thierry LANDREVOT, responsable des bâtiments, et de M. Nicolas DERSANVAL, responsable du service du numérique, mai 2029)

**A. Les systèmes**

| Système | Ce qu'il fait | Géré par | Fournisseur et accès à distance | Constats |
|---|---|---|---|---|
| Régulation du climat des réserves, par la gestion technique des bâtiments | maintient la température (18 °C) et l'humidité (50 %, à plus ou moins 5 points) des réserves du centre de conservation, où sont conservés les spécimens en alcool, les herbiers, les peaux naturalisées et les fossiles ; envoie les alarmes par SMS sur le téléphone d'astreinte du service des bâtiments | service des bâtiments | le fournisseur de la gestion technique des bâtiments y accède à distance en permanence, par un boîtier qu'il a installé, avec le mot de passe d'origine | poste de supervision relié au réseau du centre de conservation, le même que celui des bureaux ; les alarmes n'ont jamais été essayées |
| Détection incendie et intrusion des deux sites | déclenche les alarmes et les transmet à une société de télésurveillance | service des bâtiments | le fabricant des centrales, pour la maintenance | liste des personnes à prévenir la nuit et le week-end datée de 2024 |
| Pilotage du planétarium | commande le projecteur, le son et les programmes des séances | direction des publics ; poste maintenu par le fournisseur du logiciel | le fournisseur y accède à distance quand il le souhaite | poste dont le système n'a jamais été mis à jour depuis 2022 (« une mise à jour annulerait notre garantie », selon le fournisseur) ; relié au réseau du muséum pour recevoir les programmes |
| Billetterie en ligne et réservation des groupes | vend les entrées et les séances, en ligne et aux caisses | direction des publics ; éditeur en mode SaaS | l'éditeur, qui héberge le service | aucun engagement de disponibilité ; si elle ne répond plus, les caisses ne peuvent plus vendre et le contrôle des billets à l'entrée s'arrête |

**B. Le week-end du 20 et du 21 janvier 2029**

En janvier, le numéro du téléphone d'astreinte du service des bâtiments a changé, à la suite d'un nouveau contrat de téléphonie de la métropole ; la gestion technique des bâtiments a continué d'envoyer ses alarmes à l'ancien numéro. Le samedi 20 janvier vers 3 h, un déshumidificateur de la réserve des herbiers tombe en panne ; l'humidité monte jusqu'à 72 %. Aucune alerte n'est reçue. Le lundi 22 janvier à 8 h, un régisseur découvre la situation en entrant dans la réserve : 40 planches d'herbier présentent des traces de moisissure et doivent être traitées par un restaurateur. Personne ne savait qui devait vérifier que les alarmes arrivaient.

**C. Les positions**

- M. Thierry LANDREVOT : « La gestion technique des bâtiments, c'est de la climatisation, pas de l'informatique. Le fournisseur s'en occupe. »
- M. Nicolas DERSANVAL : « La supervision des réserves et le poste du planétarium sont sur notre réseau, mais on nous interdit d'y toucher. Nous ne savons même pas qui s'y connecte à distance. »
- Mme Nadège BRISSAUDEL, directrice des publics : « Un dimanche des vacances, nous accueillons jusqu'à 3 000 visiteurs et le planétarium donne 8 séances complètes. Si la billetterie tombe ce jour-là, personne ne sait ce qu'il faut faire. »
- Le Muséum n'a aucune politique de sécurité du système d'information écrite et aucun responsable de la sécurité des systèmes d'information : le service du numérique s'occupe de la sécurité des postes et du réseau, le service des bâtiments de ses équipements, la direction des publics de ses outils. Aucune procédure n'est écrite pour fonctionner quand l'un de ces systèmes s'arrête.

Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucune règle de conservation préventive ne sont attendus.

### ANNEXE 3.5 – Numérique et transition écologique (note de Mme Sylvie ARMANTIER, directrice, et constats, mai 2029)

**A. Note de la directrice**

« "Nature en partage 2033" veut élargir nos publics et faire du Muséum un établissement exemplaire dans la transition écologique, y compris pour son numérique. Je constate au contraire que le numérique commence à exclure certains de nos visiteurs, que des projets sont lancés sans que personne se demande s'ils sont justes ou utiles, et que nous achetons et jetons du matériel sans y penser. Aucune instance ne traite de ces questions : je veux des règles. »

**B. Constats**

| Sujet | Constat |
|---|---|
| Réservation du planétarium | Depuis septembre 2028, les séances du planétarium ne se réservent plus à l'avance qu'en ligne, avec un paiement par carte bancaire, et le billet est envoyé sur un smartphone ; sur place, les caisses ne vendent que les places restantes du jour, alors que les séances du mercredi, du week-end et des vacances sont presque toujours complètes à l'avance. L'accueil renvoie chaque mois une soixantaine de personnes sans smartphone ou sans carte bancaire qui voulaient réserver une séance ; deux centres sociaux, qui réservaient à l'avance pour des familles éloignées des musées, ont renoncé aux séances. |
| Identification automatique des espèces | Une jeune entreprise propose d'ajouter à l'application de sciences participatives une fonction d'IA qui identifie l'espèce à partir d'une photo. Sur un essai de 2 000 photos, elle a reconnu correctement 92 % des espèces communes, mais s'est trompée dans 40 % des cas sur les espèces rares. L'espèce proposée serait affichée comme « espèce identifiée » et l'observation validée sans examen par un validateur. En contrepartie d'un prix réduit, l'entreprise réutiliserait les photos des observateurs, avec leur localisation, pour entraîner son modèle, qu'elle vend à d'autres clients ; les observateurs n'en seraient pas informés. |
| Portail des collections (2031) | La maquette de l'agence prévoit que chaque fiche de spécimen charge d'office son modèle 3D en haute définition, 40 Mo en moyenne, et une vidéo, sans version allégée ; elle n'a été essayée que sur un ordinateur récent, avec une connexion très rapide. |
| Stockage des images | Le laboratoire de numérisation achète chaque année de nouveaux disques, alors que l'université d'Ardemance propose à ses partenaires un service de stockage mutualisé, sauvegardé sur deux sites ; les mêmes images sont aujourd'hui copiées à la fois sur les disques du laboratoire et chez l'université. |
| Tablettes de médiation | Les 120 tablettes utilisées par les médiateurs et prêtées aux classes pendant les ateliers sont toutes renouvelées tous les trois ans, qu'elles fonctionnent ou non (dernier renouvellement en 2027, prochain prévu en 2030). Les tablettes retirées sont entreposées dans un local. |
| Bornes des expositions temporaires | Les galeries actuelles présentent deux expositions temporaires par an ; les écrans et les bornes sont achetés pour chaque exposition et jetés à la fin. En 2028, 14 écrans et bornes en état de marche ont été jetés. |

Aucun calcul d'émissions n'est attendu, aucun chiffre d'étude nationale n'est à citer, aucune analyse juridique n'est attendue et aucun assujettissement à un cadre n'est à déterminer.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques, l'implication de la direction et l'amélioration continue ; son annexe A énumère 93 mesures de sécurité. Son application est volontaire. | En vigueur |
| Mesures de sécurité | ISO/IEC 27002:2022, *Mesures de sécurité de l'information* | Guide de mise en œuvre des 93 mesures, réparties en quatre thèmes : organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Appréciation des risques | EBIOS Risk Manager, version 1.5 (2024), ANSSI | Méthode française d'appréciation et de traitement des risques numériques, conduite en cinq ateliers, du cadrage et du socle de sécurité jusqu'au traitement des risques. | En vigueur |
| Bonnes pratiques | Guide d'hygiène informatique de l'ANSSI, *Renforcer la sécurité de son système d'information en 42 mesures*, version de 2017 | Guide de 42 mesures de sécurité essentielles, à un niveau standard ou renforcé. | En vigueur |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles des visiteurs (billetterie en ligne, pass annuel), des enseignants qui réservent pour leurs classes, des observateurs volontaires (identité, pseudonyme, observations localisées), des chercheurs associés et des agents sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est inscrite dans un registre des violations ; si elle présente un risque pour les personnes, elle est notifiée à l'autorité de contrôle dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance ; si le risque est élevé, les personnes concernées en sont informées dans les meilleurs délais. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Vocabulaire des registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition) | Norme de terminologie (bloc, nœud, consensus, registre distribué…) ; ce n'est pas une norme d'exigences et elle ne donne lieu à aucune certification. | En vigueur |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 sur l'intelligence artificielle (« AI Act »), modifié par le règlement (UE) 2026/1744 | Approche par les risques : les obligations dépendent du niveau de risque du système. Depuis le 02/02/2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel. Depuis le 02/08/2026, des obligations de transparence s'appliquent. Aucun classement d'un système n'est attendu. | En vigueur ; application échelonnée |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), Arcep, Arcom et ADEME | Critères d'écoconception des services numériques, regroupés par thèmes (stratégie, contenus, interface, hébergement, algorithmie et IA…), dont la compatibilité des services avec des équipements anciens et des connexions de faible débit. | En vigueur depuis le 17/05/2024 |

### Travail à faire

Le conseil d'administration demande un audit du système d'information des publics ; le réseau SYLVALIA propose d'inscrire les prêts de spécimens dans un registre distribué ; la perte de deux ans de modèles 3D et les faux courriels envoyés aux enseignants ont montré les failles de la sécurité, au moment où la métropole demande à ses établissements d'aligner leur politique de sécurité ; les systèmes qui protègent les collections et accueillent les publics n'ont pas de responsable clair ; enfin, le numérique commence à exclure des visiteurs et se développe sans règles. Mme ARMANTIER vous demande d'auditer, de sécuriser et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – L'audit du système d'information des publics (2,5 points)**

Présentez la conduite d'une mission d'audit du système d'information : lettre de mission, phases, évaluation des risques, techniques d'investigation et restitution. Organisez ensuite, à partir de l'annexe 3.1, la mission demandée par le conseil d'administration : identifiez trois zones de risque (la performance, la conformité, la gouvernance) en les rattachant aux constats, proposez pour chacune une technique d'investigation, précisez les livrables, puis choisissez, en argumentant au regard de l'indépendance, qui conduira l'audit. Aucune norme d'audit, aucun audit légal, aucune écriture et aucune règle comptable ne sont attendus.

**3.2 – Le registre des prêts entre muséums (1 point)**

Expliquez à la directrice, à partir des annexes 3.2 et 3.6, le fonctionnement du registre distribué à permission proposé par le réseau SYLVALIA (nœuds, blocs, empreintes, consensus, permissions), puis répondez à sa question : en quoi ce registre est-il différent d'une base de données commune ? Aucun développement, aucun jeton et aucune règle du code du patrimoine ne sont attendus.

**3.3 – Les référentiels de la sécurité et la demande de la métropole (3,5 points)**

Présentez et distinguez les cadres de la sécurité du système d'information (norme, guide, méthode, règlement) ainsi que le système de management de la sécurité de l'information. À partir des annexes 3.3 et 3.6, classez les cinq références citées au comité de direction et répondez aux positions de M. DERSANVAL et de M. QUINTERAC. Proposez ensuite une démarche progressive, en trois étapes, pour répondre à la demande de la métropole. Dites enfin ce que les principes du RGPD imposent à l'établissement après la compromission du compte de messagerie du médiateur, et si la perte des modèles 3D relève des mêmes règles. Aucune démarche de certification, aucune qualification pénale, aucune sanction et aucun assujettissement à déterminer ne sont attendus.

**3.4 – La politique de sécurité et les systèmes critiques du muséum (3,5 points)**

Présentez la définition et le pilotage d'une politique de sécurité du système d'information qui intègre la cybersécurité, la résilience organisationnelle et la gouvernance des systèmes critiques. Proposez ensuite, à partir de l'annexe 3.4, les éléments de la politique de sécurité du Muséum : les systèmes critiques, classés par ordre de priorité en justifiant ce classement ; le partage des responsabilités entre le service du numérique, le service des bâtiments, la direction des publics et les fournisseurs ; trois mesures ; le pilotage de la politique ; l'organisation de la résilience (astreinte, mode dégradé) ; un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucune règle de conservation préventive ne sont attendus.

**3.5 – Un numérique inclusif, éthique et sobre (3,5 points)**

Présentez la gouvernance du système d'information orientée RSE (inclusion, éthique, sobriété) et les bonnes pratiques du Green IT (écoconception, mutualisation, cycle de vie des équipements). Proposez ensuite, à partir des annexes 3.5 et 3.6, une instance et trois règles de gouvernance, chacune appliquée à un constat de l'annexe 3.5 (une règle d'inclusion, une règle d'éthique pour l'identification automatique des espèces, une règle de sobriété), puis quatre bonnes pratiques de Green IT appliquées au cas, et un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'émissions, aucun chiffre d'étude nationale, aucune analyse juridique et aucun assujettissement à un cadre ne sont attendus.
