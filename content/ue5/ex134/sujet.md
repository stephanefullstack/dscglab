# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 134

**DOSSIER 2 – FIABILISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LE SUPPORT (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 45, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en février 2029. Le groupe VARENGEOL exploite trente-quatre campings et villages de vacances, vingt-deux sur le littoral et douze dans l'arrière-pays, qui proposent des emplacements nus et des hébergements locatifs (mobil-homes, chalets, tentes équipées), avec des piscines, des bars, des restaurants, des épiceries et des animations. Sa société de tête, VARENGEOL et Cie, est une société en commandite par actions non cotée fondée en 1971, dont le siège est à Tamarelle, une ville moyenne du sud-est de la France ; l'associé commandité est une société de la branche fondatrice de la famille, et les actions sont détenues par soixante et un membres de trois branches familiales. Le groupe gère 11 600 emplacements, dont 6 100 hébergements locatifs, et a vendu 310 000 séjours au cours de l'exercice clos le 30 septembre 2028 ; 58 % de ces séjours ont été vendus en direct (site, application, centre d'appels, accueil des domaines) et 42 % par des plateformes de réservation et des voyagistes. Son chiffre d'affaires a atteint 168 M€, dont 131 M€ pour l'hébergement et 37 M€ pour les services (restauration, épiceries, animations, locations de vélos). Il emploie 640 salariés permanents et jusqu'à 2 400 saisonniers en juillet et en août ; les domaines sont ouverts d'avril à octobre. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Horizon 2033 », arrêté par la gérance et présenté au conseil de surveillance en 2028, fixe quatre objectifs : porter la part des ventes directes à 70 % ; allonger la saison des domaines de mars à novembre ; moderniser et fiabiliser le système d'information ; réduire les consommations d'eau et d'énergie et rendre les séjours accessibles aux personnes en situation de handicap. Le système d'information du groupe comprend un logiciel de gestion des réservations et des séjours utilisé en ligne par tous les domaines, un gestionnaire de canaux qui le relie aux plateformes de réservation, un site de réservation et une application des clients développés par une entreprise de services du numérique, un progiciel de gestion intégré (comptabilité, achats), des caisses dans les bars, les restaurants et les épiceries, ainsi que des équipements techniques connectés dans les domaines : barrières d'entrée à lecture des plaques d'immatriculation, bornes électriques des emplacements, gestion technique des piscines et compteurs d'eau et d'énergie. Le service des systèmes d'information du siège compte seize personnes ; dans chaque domaine, un assistant de direction sert de référent informatique. Les dépenses du système d'information se sont élevées à environ 4,6 M€ au cours du dernier exercice.

Vous êtes le chargé (la chargée) de mission auprès du gérant, M. Thibault VARENGEOL, recruté(e) en octobre 2028 après plusieurs années de conseil en organisation. Le directeur des systèmes d'information, M. Damien VELMONTAIS, est rattaché au gérant ; le conseil de surveillance est présidé par Mme Françoise OSPRADEL. Le gérant vous confie trois travaux : planifier, gouverner et faire évoluer le système d'information (dossier 1) ; fiabiliser, analyser et gouverner les données et piloter le support (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe VARENGEOL et chiffres clés

Le groupe VARENGEOL exploite des campings et des villages de vacances, appelés « domaines ». Sa société de tête, VARENGEOL et Cie, fondée en 1971 avec un premier camping, est une société en commandite par actions non cotée ; son siège est à Tamarelle, une ville moyenne du sud-est de la France. L'associé commandité est une société de la branche fondatrice de la famille ; les actions sont détenues par soixante et un membres de trois branches familiales. M. Thibault VARENGEOL est le gérant du groupe ; Mme Françoise OSPRADEL préside le conseil de surveillance ; M. Damien VELMONTAIS, directeur des systèmes d'information (DSI), est rattaché au gérant. L'exercice va du 1er octobre au 30 septembre : l'exercice clos le 30 septembre 2028 est le dernier exercice clos.

**Les activités**

- Hébergement : emplacements nus (tentes, caravanes, camping-cars) et hébergements locatifs (mobil-homes, chalets, tentes équipées).
- Services : piscines, bars, restaurants, épiceries, animations, locations de vélos.
- Vente des séjours en direct (site de réservation, application des clients, centre d'appels, accueil des domaines) et par des plateformes de réservation et des voyagistes.

**Le groupe VARENGEOL en quelques chiffres (exercice clos le 30 septembre 2028)**

| Donnée | Valeur |
|---|---|
| Domaines | 34, dont 22 sur le littoral et 12 dans l'arrière-pays |
| Période d'ouverture des domaines | d'avril à octobre |
| Emplacements | 11 600, dont 6 100 hébergements locatifs |
| Séjours vendus | 310 000 |
| Répartition des ventes de séjours | 58 % en direct ; 42 % par des plateformes de réservation et des voyagistes |
| Chiffre d'affaires | 168 M€, dont 131 M€ pour l'hébergement et 37 M€ pour les services |
| Salariés permanents | 640 |
| Saisonniers | jusqu'à 2 400 en juillet et en août |
| Service des systèmes d'information du siège | 16 personnes |
| Dépenses du système d'information | environ 4,6 M€ |

**Le système d'information en quelques lignes**

- un logiciel de gestion des réservations et des séjours, fourni par un éditeur et utilisé en ligne par tous les domaines ;
- un gestionnaire de canaux, qui relie ce logiciel aux plateformes de réservation ;
- un site de réservation et une application des clients, développés par une entreprise de services du numérique (ESN) ;
- un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ;
- des caisses dans les bars, les restaurants et les épiceries ;
- des équipements techniques connectés dans les domaines : barrières d'entrée à lecture des plaques d'immatriculation, bornes électriques des emplacements, gestion technique des piscines, compteurs d'eau et d'énergie.

Dans chaque domaine, un assistant de direction sert de référent informatique.

**Le plan « Horizon 2033 » (2028)**

1. Porter la part des ventes directes à 70 %.
2. Allonger la saison des domaines de mars à novembre.
3. Moderniser et fiabiliser le système d'information.
4. Réduire les consommations d'eau et d'énergie et rendre les séjours accessibles aux personnes en situation de handicap.

### ANNEXE 2.1 – « Un client, quatre fiches » (extrait du fichier des clients et constats de Mme Nathalie BRUSCAMBEL, responsable de la relation client, janvier 2029)

**A. Extrait du fichier des clients du logiciel de réservation (dix fiches)**

Les numéros de téléphone sont masqués dans cet extrait. La colonne « Créée par » indique le canal par lequel la fiche a été créée.

| Fiche | Créée par | Nom | Prénom | Adresse électronique | Téléphone | Pays | Date de naissance | Accepte les offres du groupe |
|---|---|---|---|---|---|---|---|---|
| C-0097310 | centre d'appels | CHAVRONNET | Émilie | e.chavronnet@exemple.fr | 06 XX XX 45 12 | France | 14/03/1984 | non |
| C-0104522 | site | CHAVRONNET | Émilie | emilie.chavronnet@exemple.fr | +33 6 XX XX 45 12 | France | 14/03/1984 | oui |
| C-0118907 | accueil d'un domaine | CHAVRONET | Emilie | (vide) | 06 XX XX 45 12 | FR | 01/01/1900 | (vide) |
| C-0121344 | plateforme de réservation | Chavronnet | E. | relais-7f3k2@plateforme-a.exemple | (vide) | Fr. | (vide) | (vide) |
| C-0109876 | accueil d'un domaine | HOLSTEDE | Joris | j.holstede@exemple.nl | 06 XX XX XX 88 | Hollande | (vide) | (vide) |
| C-0120015 | plateforme de réservation | HOLSTEDE | Joris | relais-9b1qa@plateforme-b.exemple | (vide) | NL | (vide) | (vide) |
| C-0111203 | site | WENDELHOF | Anja | anja.wendelhof@exemple.de | +49 151 XXXX 2207 | Allemagne | 21/06/1990 | oui |
| C-0122480 | voyagiste (ressaisie au siège) | WENDELHOF | A. | (vide) | (vide) | DE | (vide) | (vide) |
| C-0116652 | centre d'appels | DELVAUQUE | Marc | marc.delvauque@exemple | 0475 XX XX 31 | Belgique | (vide) | oui |
| C-0119934 | accueil d'un domaine | DELVAUQUE | Marc | marc.delvauque@exemple.be | 0475 XX XX 31 | BE | 01/01/1900 | (vide) |

**B. Contrôle de 2 000 fiches tirées au hasard parmi les quelque 1,6 million de fiches créées depuis 2019 (DSI, janvier 2029)**

| Constat | Part des fiches contrôlées |
|---|---|
| Client présent sous au moins deux fiches | 17 % |
| Adresse électronique de relais fournie par une plateforme de réservation (elle cesse de fonctionner après le séjour) | 29 % |
| Téléphone sans indicatif du pays | 24 % |
| Date de naissance vide | 46 % |
| Date de naissance « 01/01/1900 » | 3 % |
| Case « Accepte les offres du groupe » vide | 38 % |

Le pays est saisi de 41 façons différentes pour 12 pays (« France », « FR », « Fr. », « Pays-Bas », « NL », « Hollande »…). Les clients qui résident hors de France représentent 27 % des séjours.

**C. Constats de Mme Nathalie BRUSCAMBEL**

- « À l'accueil, en pleine saison, les saisonniers créent une nouvelle fiche plutôt que de chercher celle du client : la file des arrivées attend. Au centre d'appels, la recherche se fait sur le nom exact ; une faute de frappe suffit à créer un double. »
- « Les plateformes nous transmettent une adresse de relais qui ne marche plus après le séjour : nous ne pouvons plus écrire au client. Les voyagistes ne nous transmettent ni adresse ni téléphone. »
- « Sur le site, le pays se choisit dans une liste ; dans le logiciel de réservation, à l'accueil et au centre d'appels, il se tape en texte libre. Le téléphone n'a aucun format imposé. »
- « La date de naissance est obligatoire dans l'écran de l'accueil et facultative ailleurs : certains saisonniers tapent 01/01/1900 pour pouvoir passer à l'écran suivant. Personne ne sait à quoi elle sert. »
- « La case des offres n'existe pas pour les réservations venues des plateformes et des voyagistes, et, à l'accueil, personne ne pose la question. Quand un client a répondu deux fois, nous ne savons pas quelle réponse est la bonne. »
- « Personne n'est chargé du fichier des clients : la direction commerciale l'utilise, la DSI le fait fonctionner et chaque domaine le remplit. »

**D. Le programme de fidélité**

Le programme de fidélité de la direction commerciale, qui sera lancé en mai 2029, reconnaîtra chaque client par son adresse électronique et cumulera ses séjours depuis 2019 ; les premières récompenses seront attribuées en 2030. La direction commerciale veut aussi adresser par courriel, dès l'automne 2029, des offres de séjours en mars et en novembre aux clients qui les acceptent.

Aucun schéma de données, aucune requête et aucun modèle de données ne sont attendus.

### ANNEXE 2.2 – Quatre questions de la gérance (note de M. Thibault VARENGEOL et données disponibles, janvier 2029)

**A. Note du gérant**

« Le plan « Horizon 2033 » prévoit d'ouvrir les domaines de mars à novembre. Avant de décider quels domaines ouvrir et avec quelles offres, je veux des réponses à quatre questions.
1. Comment s'est réellement passée la saison 2028, domaine par domaine et canal par canal ? Je n'ai aujourd'hui qu'un tableau des séjours par mois pour l'ensemble du groupe.
2. Quels groupes de clients se ressemblent, par leurs séjours (durée, période, type d'hébergement), leurs dépenses et leur provenance ? Je veux savoir à qui proposer des séjours en mars et en novembre.
3. Combien de réservations pouvons-nous attendre en mars et en novembre, et dans quels domaines ? Nous n'avons jamais ouvert ces mois-là.
4. Quelles offres proposer (durée du séjour, services inclus, avantages), à quels clients et à quel moment, pour remplir ces mois ?

J'ai aussi relevé, dans le tableau de M. PELISSORT, qu'en avril et en octobre 2028 les 6 domaines dotés d'une piscine chauffée ont été occupés à 52 %, contre 31 % pour les 28 autres. Faut-il chauffer toutes les piscines ? »

**B. Les données disponibles**

| Données | Où elles se trouvent | Depuis | Remarques |
|---|---|---|---|
| Réservations (dates, domaine, type d'hébergement, canal de vente, nombre de personnes, montant, pays du client) | logiciel de réservation | 2019 | d'avril à octobre seulement ; saisons 2020 et 2021 écourtées par la crise sanitaire ; fiches des clients de qualité inégale (annexe 2.1) |
| Ventes des caisses des bars, des restaurants et des épiceries | progiciel de gestion intégré, par un fichier envoyé chaque soir | avril 2028 | par domaine et par jour ; non rattachées au client ni au séjour |
| Avis des clients (note sur 10 et commentaire) | logiciel de réservation (questionnaire envoyé le lendemain du départ) | 2022 | 18 % des clients répondent |
| Données météorologiques (températures et pluie, par jour et par commune) | service public de données ouvertes | plus de trente ans | jamais utilisées par le groupe |

**C. Informations complémentaires**

- Les 6 domaines dotés d'une piscine chauffée sont tous sur le littoral, à moins de 20 minutes d'une grande ville ; ils proposent surtout des chalets et figurent parmi les domaines les mieux notés par les clients.
- M. Lucas PELISSORT, contrôleur de gestion du siège, produit chaque mois les tableaux de bord de la gérance dans un tableur, à partir d'exports du logiciel de réservation ; il n'a pas de formation en statistique.
- Le groupe n'emploie aucun spécialiste des données ; la DSI n'a ni entrepôt de données ni outil d'analyse.

Aucun calcul statistique, aucune requête, aucun nom de produit et aucune grille de prix ne sont attendus.

### ANNEXE 2.3 – Les données des séjours et leur conservation (inventaire de Mme Pauline TRESSAGUE, personne chargée de la protection des données, et extrait de la politique de conservation du groupe, janvier 2029)

**A. Inventaire de quatre catégories de données**

| Catégorie | Créées par | Stockées | Utilisées pour | Conservation constatée |
|---|---|---|---|---|
| Réservations et factures des séjours (identité et coordonnées du client, dates, hébergement, montants) | site, application, centre d'appels, gestionnaire de canaux, ressaisie des voyagistes, accueil des domaines | logiciel de réservation, hébergé par son éditeur ; états des lieux et factures imprimés dans les domaines | séjour, facturation, réclamations, statistiques | toutes les réservations depuis 2019, y compris celles de clients venus une seule fois ; aucune suppression n'a jamais été faite |
| Lectures des plaques aux barrières (plaque, date et heure, barrière, photographie de l'avant du véhicule) | caméras des barrières d'entrée | serveur local de chaque domaine | ouverture de la barrière ; recherche en cas d'incident signalé (vol, accrochage) | sans limite depuis l'installation des barrières (2021 à 2024 selon les domaines) : environ 9 millions de lectures par saison |
| Avis des clients (note, commentaire, nom, séjour) | questionnaire envoyé le lendemain du départ | logiciel de réservation | amélioration des domaines ; certains avis publiés sur le site avec le prénom et l'initiale du nom | sans limite depuis 2022 : environ 56 000 avis par an |
| Données des saisonniers (identité, coordonnées, poste, plannings) | directeurs de domaine, au recrutement et chaque semaine | tableurs sur le serveur local de chaque domaine ; dossiers papier | plannings de la saison ; éléments transmis au siège pour la paie | tableurs des saisons depuis 2015 sur les serveurs des domaines |

**B. Extrait de la politique de conservation du groupe**

La politique a été arrêtée par la gérance en mars 2024 et diffusée aux directeurs de domaine ; elle n'a jamais été appliquée. Les durées ci-dessous sont fixées par le groupe et sont à prendre telles quelles.

| Catégorie | Usage courant | Archivage (accès restreint) | Sort final |
|---|---|---|---|
| Réservations (données du client et du séjour) | jusqu'à 3 ans après le dernier séjour du client | aucun | suppression, ou anonymisation pour les statistiques |
| Factures des séjours | 2 ans après le séjour | jusqu'à 10 ans après la fin de l'exercice, accès réservé à la comptabilité | destruction |
| Lectures des plaques aux barrières | 30 jours après la sortie du véhicule ; en cas d'incident signalé, les lectures concernées sont gardées jusqu'au règlement de l'incident | aucun | suppression automatique |
| Avis des clients | 3 ans après leur dépôt | aucun | suppression et retrait du site |
| Données des saisonniers dans les domaines | jusqu'à la fin de la saison suivante | dossier transmis au service du personnel du siège | suppression des copies des domaines |

Règles communes : une donnée supprimée disparaît des sauvegardes au plus tard 3 mois après ; un document qui existe sur papier et en version numérique n'a qu'un exemplaire de référence, l'autre étant détruit.

**C. Constats de Mme Pauline TRESSAGUE**

- Le système des barrières permet de régler une durée de conservation des lectures ; personne ne l'a réglée.
- Les sauvegardes des serveurs locaux des domaines sont copiées chaque semaine au siège depuis 2019 et n'ont jamais été purgées ; celles du logiciel de réservation sont gérées par l'éditeur, selon des règles que la DSI ne connaît pas.
- Dans les domaines, les états des lieux signés, les factures imprimées et les fiches des saisonniers sont rangés dans des cartons, à côté de copies numérisées sur le serveur local : personne ne sait quel exemplaire fait foi, ni quand détruire l'un ou l'autre.
- Personne ne sait qui décide de la suppression. M. Damien VELMONTAIS : « La DSI garde tout : personne ne lui a jamais demandé de supprimer quoi que ce soit. » Mme TRESSAGUE : « Je peux conseiller et contrôler, pas décider à la place des directions. » Un directeur de domaine : « Les cartons, c'est le siège qui décide, non ? »
- Le groupe n'a pas de responsable de la sécurité des systèmes d'information : la DSI s'occupe de la sécurité en plus de ses autres missions. Aucune instance ne traite des données.

Aucune base légale à qualifier, aucune durée légale à rechercher et aucune analyse juridique ne sont attendues ; les durées sont celles de la politique du groupe.

### ANNEXE 2.4 – Le support informatique en saison (note de M. Fabien SAUVERGNAT, responsable du centre de services, et données de la saison 2028, octobre 2028)

**A. Le centre de services**

Le centre de services du siège compte 4 personnes toute l'année, renforcées par 2 techniciens saisonniers en juillet et en août. Il est ouvert du lundi au samedi, de 8 h à 20 h, et reçoit par téléphone et par courriel les demandes des référents informatiques des domaines (les assistants de direction) et des services du siège. Pour une panne de barrière ou de borne électrique, il enregistre l'appel et le transmet au technicien du domaine ou au prestataire de maintenance des barrières. Aucun délai n'est convenu avec les domaines et les tickets n'ont pas de priorité.

**B. Le suivi actuel : nombre de tickets ouverts par mois, présenté chaque mois au comité de direction**

| Mois de 2028 | avril | mai | juin | juillet | août | septembre | octobre |
|---|---|---|---|---|---|---|---|
| Tickets ouverts | 300 | 450 | 900 | 3 100 | 2 900 | 700 | 350 |

**C. Les tickets de juillet et d'août 2028, reclassés à la main par M. SAUVERGNAT pour cette note**

| Catégorie | Tickets | Résolus dès le premier appel | Délai moyen de résolution |
|---|---|---|---|
| Comptes et mots de passe (saisonniers, référents) | 1 600 | 85 % | 1 heure |
| Logiciel de réservation (accès, lenteurs, erreurs) | 1 400 | 40 % | 9 heures |
| Postes de travail, imprimantes et téléphones des accueils | 1 000 | 45 % | 2 jours |
| Barrières et bornes électriques | 900 | 5 % | 27 heures |
| Wi-Fi des clients | 600 | 30 % | 1 jour |
| Caisses | 120 | 25 % | 1 jour |
| Autres | 380 | 50 % | 1 jour |
| **Ensemble** | **6 000** | **environ 47 %** | |

Attente moyenne au téléphone avant d'obtenir un technicien : 4 minutes du lundi au vendredi, 35 minutes le samedi, jour des arrivées et des départs.

**D. Les équipements des domaines en juillet et en août 2028**

| Équipement | Nombre | Pannes | Durée moyenne de fonctionnement d'un équipement entre deux pannes | Durée moyenne de réparation |
|---|---|---|---|---|
| Barrières d'entrée | 70 | 140, dont 40 % un samedi | environ 31 jours | 9 heures (2 heures quand le technicien du domaine est présent, soit pour les trois quarts des pannes ; 30 heures pour les autres, survenues le soir ou le week-end, en attendant le prestataire) |
| Bornes électriques des emplacements nus | 5 500 | 1 100 | environ 310 jours | 30 heures |

Les pannes sont relevées dans les comptes rendus des techniciens des domaines et du prestataire ; 340 pannes de bornes, signalées directement au technicien du domaine, n'ont pas donné lieu à un ticket.

**E. La disponibilité du logiciel de réservation (hébergé par son éditeur)**

| Mois | Disponibilité | Interruptions |
|---|---|---|
| juillet 2028 | 98,4 % | deux interruptions, de 5 heures et de 7 heures, deux samedis d'arrivée |
| août 2028 | 100 % | aucune |

Le contrat de l'éditeur prévoit une disponibilité d'au moins 99,5 % par mois.

**F. Enquête auprès des 34 directeurs de domaine (septembre 2028, 30 réponses)**

- Note moyenne donnée au centre de services : 5,8 sur 10.
- 24 directeurs sur 30 jugent l'attente trop longue le samedi ; 25 sur 30 jugent les techniciens compétents.
- « Le samedi, on attend une demi-heure au téléphone pendant que la file des arrivées s'allonge devant la barrière. »
- « Pour une borne en panne, le centre de services prend l'appel mais ne peut rien faire : le client attend son électricité jusqu'au lendemain. »

Aucune analyse d'écarts et aucun calcul au-delà d'une lecture des tableaux ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : la gouvernance des données y est au centre de onze domaines (dont la qualité, la sécurité, les métadonnées, les données de référence) ; il décrit les rôles de propriétaire et d'intendant des données |
| Gestion des services informatiques | ITIL 4 (2019), PeopleCert ; ITIL (version 5) publiée en 2026 | référentiel de bonnes pratiques, ni norme ni logiciel : pratiques de gestion des services, dont le centre de services, la gestion des incidents et des problèmes, les niveaux de service convenus avec les utilisateurs et l'amélioration continue |
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des clients (identité, coordonnées, séjours, plaques d'immatriculation lues aux barrières, avis) et des saisonniers (identité, plannings) sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes et tenues à jour, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; aucune analyse juridique n'est attendue |

### Travail à faire

Le plan « Horizon 2033 » veut porter les ventes directes à 70 % et ouvrir les domaines de mars à novembre. Or un même client figure sous plusieurs fiches que le futur programme de fidélité ne saura pas rapprocher, la gérance pose des questions que personne au groupe ne sait traiter, les données des séjours sont gardées sans limite sans que personne ne décide de leur sort, et le support informatique n'est suivi que par un nombre de tickets. M. VARENGEOL vous demande de fiabiliser, d'analyser et de gouverner les données et de piloter le support. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – La qualité des données des clients (4 points)**

Présentez les dimensions de la qualité des données, en vous appuyant sur ISO/IEC 25012, et le rôle d'un dictionnaire de données. Diagnostiquez ensuite, à partir de l'annexe 2.1, quatre défauts du fichier des clients, en rattachant chacun à une dimension de la qualité et en indiquant sa cause et sa conséquence pour le groupe. Proposez enfin l'entrée du dictionnaire de données pour deux attributs du fichier, deux règles de maintien de la qualité, et le rôle du propriétaire et de l'intendant de ces données au sein du groupe. Aucun schéma de données, aucune requête et aucun modèle de données ne sont attendus.

**2.2 – Les méthodes d'analyse au service de la saison longue (4 points)**

Présentez les analyses descriptive, exploratoire, prédictive et prescriptive, et distinguez la science des données de l'informatique décisionnelle. Associez ensuite chacune des quatre questions du gérant (annexe 2.2) à une méthode d'analyse, en précisant les données mobilisées et une limite. Répondez, en l'argumentant, à la question du gérant sur les piscines chauffées, puis formulez deux conditions d'organisation pour que le groupe puisse répondre à ces questions. Aucun calcul statistique, aucune requête et aucun nom de produit ne sont attendus.

**2.3 – Le cycle de vie et la gouvernance des données des séjours (2,5 points)**

Décrivez, à partir des annexes 2.3 et 2.5, le cycle de vie de deux catégories de données de l'inventaire (création, stockage, usage, archivage, suppression), en appliquant la politique de conservation du groupe, et relevez deux écarts entre cette politique et la pratique. Proposez ensuite une matrice des rôles pour ces deux catégories (propriétaire, intendant, dépositaire, personne chargée de la protection des données, responsable de la sécurité), puis le rôle d'un comité de gouvernance des données, en vous appuyant sur le DAMA-DMBOK. Aucune base légale à qualifier, aucune durée légale à rechercher et aucune analyse juridique ne sont attendues.

**2.4 – Le tableau de bord du centre de services en saison (2,5 points)**

Distinguez les indicateurs de performance et les indicateurs de qualité du système d'information, puis critiquez, à partir de l'annexe 2.4, le suivi actuel du centre de services. Proposez ensuite le tableau de bord du centre de services pour la saison : quatre indicateurs justifiés par l'annexe, dont la résolution au premier contact et un indicateur fondé sur la durée moyenne de réparation (MTTR) ou la durée moyenne entre deux pannes (MTBF) des équipements des domaines ; deux d'entre eux au moins sont précisés par leur formule, leur source, leur fréquence, leur cible et leur axe. Aucune analyse d'écarts n'est attendue.
