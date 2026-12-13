# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 89

**DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES BATEAUX CONNECTÉS (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 30, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2028. CHANTIERS VORTANEL est une société anonyme familiale créée en 1962 à Galmerande, une ville portuaire de la façade atlantique, et détenue par la famille VORTANEL. Elle construit des voiliers de croisière de 9 à 15 mètres et des vedettes à moteur, dont une gamme électrique lancée en 2025, sur deux sites de production : Galmerande et un site intérieur situé à 60 km. Elle vend ses bateaux à des plaisanciers et à des loueurs par un réseau de 140 concessionnaires indépendants dans 30 pays, et elle contrôle trois filiales commerciales en Europe. En 2027, le groupe a livré 1 900 bateaux, réalisé un chiffre d'affaires consolidé de 310 M€, dont 72 % à l'export, et employé 1 100 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « VORTANEL 2031 », adopté par le conseil d'administration en janvier 2028, fixe quatre objectifs. Le premier est de porter de 8 % à 20 % la part des services dans le chiffre d'affaires : abonnements d'entretien, location par les concessionnaires et revente certifiée de bateaux d'occasion. Le deuxième est de réduire de moitié les retours sous garantie. Le troisième est de réduire de 30 % l'empreinte carbone par bateau et de publier un état de durabilité fiable. Le quatrième est de sécuriser le système d'information et les bateaux connectés. Le système d'information comprend un progiciel de gestion intégré qui pilote les deux usines, des logiciels de conception, un portail des concessionnaires avec configurateur, une plateforme en nuage qui reçoit les données des boîtiers connectés installés sur 5 000 bateaux, une application des propriétaires et de nombreux tableurs.

Vous êtes chargé(e) de mission « gouvernance et performance du SI » auprès de la directrice des systèmes d'information, Mme Laurine TERVOSSE, depuis février 2028. Le président-directeur général, M. Bastien VORTANEL, petit-fils du fondateur, vous confie trois travaux : aligner le SI sur la stratégie de services et piloter ses projets (dossier 1) ; organiser, analyser et gouverner les données des bateaux connectés (dossier 2) ; auditer, sécuriser et fiabiliser le système d'information et les données de durabilité (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CHANTIERS VORTANEL et chiffres clés

CHANTIERS VORTANEL est une société anonyme à conseil d'administration, non cotée, créée en 1962 à Galmerande, ville portuaire de la façade atlantique, et détenue par la famille VORTANEL. Son président-directeur général, M. Bastien VORTANEL, est le petit-fils du fondateur. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Le groupe**

| Élément | Description |
|---|---|
| Sites de production | Galmerande (voiliers de croisière ; siège et direction des systèmes d'information) et le site intérieur, à 60 km (vedettes à moteur thermiques et électriques) |
| Filiales commerciales | trois filiales détenues par CHANTIERS VORTANEL : la filiale d'Europe du Nord, la filiale d'Europe du Sud et la filiale d'Europe centrale |
| Réseau de distribution | 140 concessionnaires indépendants dans 30 pays, qui vendent les bateaux neufs, assurent l'entretien et les réparations dans leurs ateliers, et pour certains louent des bateaux |
| Clients finaux | des plaisanciers propriétaires et des loueurs, servis par les concessionnaires |

**Les gammes et l'activité en 2027**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires consolidé | 310 M€, dont 72 % à l'export |
| Bateaux livrés | 1 900 |
| Voiliers de croisière de 9 à 15 mètres | 60 % des bateaux livrés |
| Vedettes à moteur | 40 % des bateaux livrés ; les vedettes électriques, gamme lancée en 2025, représentent 15 % des vedettes livrées |
| Services (entretien, pièces, abonnements) | 8 % du chiffre d'affaires |

**L'effectif et le système d'information**

| Donnée | Valeur |
|---|---|
| Effectif au 31/12/2027 | 1 100 salariés, dont 800 en production |
| Direction des systèmes d'information (DSI) | 38 personnes, à Galmerande, dirigées par Mme Laurine TERVOSSE, directrice des systèmes d'information |
| Dépenses du système d'information en 2027 | environ 9 M€, soit environ 3 % du chiffre d'affaires |
| Bateaux connectés | 5 000 bateaux équipés du boîtier embarqué « VORTANEL Bord », proposé en option depuis 2024 et installé de série sur les vedettes depuis 2026 |

**Le système d'information en quelques lignes**

- **Progiciel de gestion intégré (PGI)** : installé en 2012 dans la salle informatique de Galmerande ; il pilote les achats, la production des deux usines, les ventes, les garanties et la comptabilité.
- **Logiciels de conception** des coques et des aménagements intérieurs.
- **Portail des concessionnaires** avec configurateur : commandes, choix des options, suivi des livraisons et demandes de garantie ; développé en 2019 par l'ESN KORALDIS Numérique, qui en assure la maintenance.
- **Plateforme en nuage** chez l'hébergeur NIMBARELLE : elle reçoit les données des boîtiers « VORTANEL Bord » (position, moteur, batteries, alarmes).
- **Application des propriétaires**, alimentée par la plateforme en nuage.
- **Base de connaissances techniques** du service après-vente.
- **De nombreux tableurs**, notamment pour les données environnementales et sociales.

**Le plan « VORTANEL 2031 » (janvier 2028)**

1. Porter la part des services de 8 % à 20 % du chiffre d'affaires : abonnements d'entretien, location par les concessionnaires et revente certifiée de bateaux d'occasion.
2. Réduire de moitié les retours sous garantie.
3. Réduire de 30 % l'empreinte carbone par bateau et publier un état de durabilité fiable.
4. Sécuriser le système d'information et les bateaux connectés.

**La durabilité**

Depuis l'exercice 2025, le groupe publie volontairement un état de durabilité conforme aux normes européennes d'information en matière de durabilité (ESRS), à la demande de ses banques et de grands loueurs.

### ANNEXE 2.1 – Les données des bateaux connectés (note de M. Maël GALVEZIC, responsable des données à la DSI, mai 2028)

**A. Les sources de données**

| Source | Données | Fréquence et volume | Où elles se trouvent |
|---|---|---|---|
| Boîtiers « VORTANEL Bord » | en navigation, un message par minute : position, vitesse et, pour les bateaux à moteur, régime, température et heures de fonctionnement du moteur ; au port, un message par heure sur l'état des batteries ; alarmes envoyées dès qu'elles se produisent (surchauffe du moteur, batterie faible, eau dans la cale, sortie d'une zone choisie par le propriétaire) | environ 90 millions de messages en 2027, dont plus de la moitié de juin à septembre ; environ 250 Go conservés depuis 2024 ; environ 1 000 bateaux de plus chaque année | plateforme en nuage de NIMBARELLE : une seule base, où tous les messages sont conservés tels qu'ils arrivent |
| Progiciel de gestion intégré (PGI) | bateaux livrés (numéro de coque, modèle, moteur, options, date de livraison, concessionnaire vendeur) ; demandes de garantie acceptées (date, pièce, panne déclarée) | quelques milliers de lignes par an | salle informatique de Galmerande |
| Portail des concessionnaires | concessionnaires et ateliers (coordonnées, pays, filiale de rattachement) ; demandes de garantie saisies par les ateliers | quelques milliers de lignes par an | portail maintenu par l'ESN |
| Application des propriétaires | comptes des propriétaires (nom, adresse électronique, bateaux rattachés) ; souscriptions à l'offre « Bord Sérénité » | environ 5 000 comptes | plateforme en nuage de NIMBARELLE |

**B. Le circuit actuel, décrit en texte**

- Les boîtiers envoient leurs messages à la plateforme en nuage par le réseau de téléphonie mobile, ou les gardent en mémoire quand le bateau est hors de portée, puis les envoient d'un coup au retour à la côte. L'application des propriétaires lit directement la base de la plateforme pour afficher la position et les alarmes.
- Un même bateau n'a pas le même identifiant partout : numéro de coque dans le PGI, numéro de série du boîtier sur la plateforme, compte du propriétaire dans l'application. La correspondance entre boîtier et coque est tenue dans un tableur par l'usine du site intérieur ; environ 150 boîtiers, remplacés ou posés par des concessionnaires, ne sont rattachés à aucune coque.
- Chaque mois, j'extrais des fichiers de la plateforme, du PGI et du portail, puis je les rapproche dans des tableurs pour produire le rapport du comité de direction : quatre jours de travail, un rapport remis le 10 du mois suivant, des chiffres qui ne concordent pas toujours d'un mois sur l'autre.
- Les ingénieurs du bureau d'études demandent à NIMBARELLE des extractions de la base pour leurs analyses : trois semaines de délai à chaque demande.
- L'équipe des données de la DSI compte deux personnes : une analyste et moi.

**C. Les besoins exprimés**

| Demandeur | Besoin |
|---|---|
| Mme Gwenola PERDRIAC, directrice des services | « Quand une alarme grave arrive (surchauffe, eau dans la cale), le concessionnaire du bateau doit être prévenu dans les minutes qui suivent, avec le bateau, son propriétaire et son historique. Aujourd'hui, seul le propriétaire la reçoit sur son téléphone. » |
| Responsable de la fiabilité au bureau d'études | « Il nous faut plusieurs années d'historique des moteurs et des batteries, rapprochées des modèles, des options et des demandes de garantie, pour comprendre les pannes. » |
| Comité de direction | un rapport mensuel fiable et produit sans ressaisie : bateaux connectés, abonnés à « Bord Sérénité », alarmes et pannes par modèle |
| Propriétaires | la position et les alarmes de leur bateau en temps réel dans l'application, comme aujourd'hui |

### ANNEXE 2.2 – Les pannes des moteurs électriques (note de Mme Gwenola PERDRIAC, directrice des services, et tableau du bureau d'études, avril 2028)

**A. Note de la directrice des services**

- **Le parc** : 300 vedettes électriques ont été livrées depuis le lancement de la gamme en 2025 ; 280 sont équipées du boîtier. Elles ont deux moteurs possibles : un moteur de 30 kW pour les vedettes de 7 à 8 mètres et un moteur de 60 kW pour celles de 9 à 10 mètres. Toutes sont encore sous garantie : leurs pannes sont connues par les demandes de garantie, que le bureau d'études rapproche à la main des données des boîtiers.
- **Une panne immobilisante** est une panne qui empêche le bateau de naviguer : remorquage, sortie gâchée, client mécontent. Les interventions sur le chargeur des vedettes électriques, dont la cause est désormais connue, ne figurent pas dans le tableau.
- **Les données des capteurs** : sur les 280 vedettes connectées, pendant la saison 2027, environ 10 % sont restées plus d'un mois sans rien envoyer (boîtier débranché, abonnement de communication expiré, capteur en panne) ; environ 5 % envoient des températures impossibles (– 40 °C ou 250 °C). Environ 8 % des messages reçus arrivent en double ou en triple : au retour à la côte, le boîtier renvoie parfois plusieurs fois les messages gardés en mémoire, datés de l'heure de leur envoi et non de l'heure de la mesure. Le compteur d'heures de fonctionnement repart à zéro quand un boîtier est remplacé.
- **Les loueurs** possèdent un quart des vedettes électriques connectées et ont subi la moitié des pannes ; leurs vedettes naviguent en moyenne trois fois plus d'heures par an que celles des plaisanciers.
- **L'hypothèse du bureau d'études** : la panne du moteur de 60 kW viendrait d'une usure du circuit de refroidissement ; elle n'est pas encore démontrée.
- **La demande du président-directeur général** : « Je veux savoir quelles pannes on peut prévoir avant que le client ne les subisse. »
- **Mon projet** : un abonnement d'entretien, à lancer avec les concessionnaires au printemps 2029, qui promettrait au propriétaire que son concessionnaire interviendra avant la panne.

**B. Pannes immobilisantes des vedettes électriques connectées, de 2025 à mars 2028**

| Moteur | Heures de fonctionnement du moteur | Vedettes | Pannes | Pannes pour 100 vedettes |
|---|---|---:|---:|---:|
| 30 kW | moins de 200 h | 70 | 4 | 6 |
| 30 kW | de 200 à 400 h | 50 | 3 | 6 |
| 30 kW | plus de 400 h | 20 | 1 | 5 |
| **30 kW** | **ensemble** | **140** | **8** | **6** |
| 60 kW | moins de 200 h | 50 | 3 | 6 |
| 60 kW | de 200 à 400 h | 50 | 10 | 20 |
| 60 kW | plus de 400 h | 40 | 18 | 45 |
| **60 kW** | **ensemble** | **140** | **31** | **22** |
| **Ensemble** | | **280** | **39** | |

Heures de fonctionnement relevées par le compteur du boîtier au moment de la panne, ou au 31 mars 2028 pour les vedettes sans panne.

**C. Alarmes reçues dans les 30 jours précédant la panne**

| Moteur | Pannes | Précédées d'une alarme de température du moteur | Sans aucune alarme | Boîtier muet pendant ces 30 jours |
|---|---:|---:|---:|---:|
| 30 kW | 8 | 1 | 6 | 1 |
| 60 kW | 31 | 22 | 5 | 4 |

Depuis 2025, 70 vedettes de 60 kW ont émis au moins une alarme de température du moteur : 22 sont tombées en panne dans les 30 jours suivants. Pour le moteur de 30 kW, 30 vedettes ont émis une telle alarme, et une seule est tombée en panne.

### ANNEXE 2.3 – Les données de navigation (note de Mme Armelle CORVENNEC, déléguée à la protection des données, courriels reçus et règles internes, mai 2028)

**A. Note de la déléguée à la protection des données**

- **Les positions** : chaque minute de navigation, le boîtier envoie la position du bateau, la date, l'heure et la vitesse. Plus de 100 millions de positions sont conservées sans limite sur la plateforme de NIMBARELLE depuis 2024, rattachées au bateau et au compte de son propriétaire. Elles disent où se trouve le propriétaire, quand il navigue, et où est le port d'attache de son bateau : ce sont des données personnelles.
- **Les usages** : l'application affiche la position actuelle et l'historique des sorties ; les propriétaires consultent presque uniquement les sorties de l'année écoulée. Le bureau d'études utilise les heures et les zones de navigation (mers chaudes ou froides) pour concevoir les bateaux ; le service commercial voudrait connaître les zones de navigation par pays.
- **Les copies** : 12 tableurs contenant des positions extraites de la plateforme sont stockés sur le serveur partagé de la DSI et du bureau d'études ; 3 d'entre eux contiennent aussi le nom et l'adresse électronique des propriétaires. Aucun n'a de date de suppression.
- **La revente** : environ 300 bateaux connectés ont changé de propriétaire en 2027. L'application ne sait pas quand un bateau est vendu : l'ancien propriétaire garde l'accès à la position du bateau tant qu'il ne l'a pas retiré lui-même de son compte, et le nouveau propriétaire voit tout l'historique des sorties depuis la livraison dès qu'il rattache le bateau à son compte.
- **L'archivage** : NIMBARELLE propose un archivage froid cinq fois moins cher que le stockage actuel, avec un délai de restitution des données de 48 heures. Son commercial conseille d'y « tout mettre, sans limite de durée, puisque cela ne coûte presque rien ».

**B. Courriels reçus**

- **Le nouveau propriétaire d'une vedette d'occasion (avril 2028)** : « En créant mon compte, j'ai découvert tous les trajets de l'ancien propriétaire depuis 2025. Et lui, voit-il encore où je navigue ? »
- **L'ancien propriétaire d'un voilier, vendu en février 2028 (mai 2028)** : « Je ne veux pas que mes trajets restent chez vous ni qu'ils soient montrés à l'acheteur. Je garde mon compte pour mon nouveau bateau VORTANEL. »
- **Un ingénieur du bureau d'études (mai 2028)** : « Je n'ai pas besoin de savoir à qui appartient le bateau. Il me faut les heures et les zones de navigation, et les données des moteurs, sur plusieurs années. »

**C. Règles internes**

- La charte des données des bateaux connectés de 2024 prévoit que « les données sont conservées tant que le boîtier est actif ».
- Le comité de direction a fixé en mai 2028, sur proposition de la déléguée à la protection des données, les durées de conservation suivantes. Ce sont des règles internes à CHANTIERS VORTANEL, et non des durées imposées par un texte.

| Données | Usages autorisés | Durée de conservation | Au terme de la durée |
|---|---|---|---|
| Positions détaillées, rattachées au bateau et à son propriétaire | application des propriétaires (position, historique des sorties, alarmes de sortie de zone) | 12 mois après leur enregistrement, et jamais au-delà d'un mois après le changement de propriétaire | suppression |
| Données techniques des moteurs et des batteries, rattachées au numéro de coque, sans position | alertes aux concessionnaires, analyses de fiabilité, garanties | 10 ans après la livraison du bateau, dont 2 ans en ligne | archivage au-delà de 2 ans, puis suppression |
| Données de navigation agrégées, sans aucun moyen d'identifier un bateau ni son propriétaire (heures et zones par modèle, par pays et par mois) | bureau d'études, service commercial | sans limite | réexamen tous les 5 ans |

### ANNEXE 2.4 – Le pilotage de l'offre « Bord Sérénité » (note de M. Fabrice LAVERNOUX, contrôleur de gestion, et tableau de bord actuel, mai 2028)

**A. Note du contrôleur de gestion**

- **L'offre** : lancée en mars 2026, « Bord Sérénité » est un abonnement annuel gratuit, que le propriétaire active puis renouvelle chaque année dans l'application des propriétaires, réservé aux bateaux équipés du boîtier : alertes sur le téléphone (alarmes du moteur et des batteries, sortie d'une zone choisie), historique des sorties et assistance téléphonique sept jours sur sept en saison.
- **Les abonnés** : 700 fin 2026, 1 500 fin 2027, 1 700 fin avril 2028, sur 5 300 bateaux connectés (5 000 fin 2027).
- **Le renouvellement** : d'après un relevé que j'ai fait à la main en janvier 2028, environ un abonné sur quatre de 2026 n'a pas renouvelé son abonnement. Personne ne sait pourquoi.
- **La satisfaction** : aucune enquête n'a été faite. L'application est notée 3 sur 5 par ses utilisateurs ; les avis négatifs citent des alertes reçues en retard ou en double.
- **Les pannes évitées** : aucune donnée ; personne ne sait si une alerte a permis d'éviter une panne.
- **Les coûts** : la plateforme de NIMBARELLE et les abonnements de communication des boîtiers ont coûté environ 600 k€ en 2027, soit environ 120 € par bateau connecté. Ces coûts croissent avec le nombre de bateaux et le volume des données, que le bateau soit abonné ou non.
- **Les concessionnaires** ne savent pas lesquels de leurs clients sont abonnés et ne reçoivent aucune alerte.

**B. Tableau de bord mensuel de la plateforme (construit par la DSI en 2026, envoyé au comité de direction et à la DSI) : extrait d'avril 2028**

| Indicateur | Avril 2028 | Avril 2027 |
|---|---:|---:|
| Bateaux connectés | 5 300 | 4 300 |
| Messages reçus (millions) | 6 | 5 |
| Volume de données reçues (Go) | 6 | 5 |
| Disponibilité de la plateforme | 99,9 % | 99,8 % |

Le tableau ne comporte ni cible, ni commentaire. Il n'a jamais été modifié depuis sa création, et son auteur a quitté la DSI fin 2027 ; sa production demande une journée par mois. Il n'est envoyé ni à la directrice des services, ni aux concessionnaires.

**C. Témoignages**

- **M. Bastien VORTANEL, président-directeur général** : « Notre abonnement connecté doit préparer l'abonnement d'entretien de 2029. Je veux savoir chaque trimestre si elle tient ses promesses. »
- **Mme Gwenola PERDRIAC, directrice des services** : « Ce tableau me dit que la plateforme fonctionne, pas si nos clients restent ni si l'offre vaut ce qu'elle coûte. »
- **Mme Laurine TERVOSSE, directrice des systèmes d'information** : « Nous avons fait ce tableau avec les données que nous avions. Personne ne nous a dit ce qu'il fallait suivre. »

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel, dont les positions d'un bateau rattachées à son propriétaire, sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; leur protection est prise en compte dès la conception d'un traitement et par défaut ; le responsable du traitement tient un registre de ses traitements ; des données pseudonymisées (le nom remplacé par un code) restent des données personnelles, alors que des données rendues réellement anonymes n'en sont plus ; aucune analyse juridique n'est attendue |
| Gestion des données | DAMA-DMBOK (Data Management Body of Knowledge), 2e édition (2017), révision lancée en 2024, DAMA International | référentiel de bonnes pratiques, et non norme, qui organise la gestion des données en onze domaines autour de la gouvernance, dont l'architecture des données, l'intégration et l'interopérabilité, la qualité, la sécurité et les données de référence |

### Travail à faire

Les boîtiers « VORTANEL Bord » envoient chaque année des dizaines de millions de messages, mais CHANTIERS VORTANEL n'en tire presque rien : les données sont dispersées et rapprochées à la main, les pannes des moteurs électriques ne sont pas anticipées, les positions des plaisanciers sont conservées sans limite, et l'offre « Bord Sérénité » est pilotée par des indicateurs techniques. Mme Laurine TERVOSSE vous demande de proposer l'architecture des données des bateaux connectés, d'organiser le traitement et l'analyse des données des capteurs, de fixer le cycle de vie des données de navigation, puis de revoir le pilotage de l'offre « Bord Sérénité ». Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – L'architecture des données des bateaux connectés (3,5 points)**

Après avoir défini une architecture orientée données, proposez, à partir de l'annexe 2.1, l'architecture adaptée aux flux des boîtiers « VORTANEL Bord » et aux données du PGI, du portail des concessionnaires et de l'application des propriétaires : les zones de stockage et leur rôle, les traitements en continu et par lots, et les restitutions destinées à chaque public. Indiquez deux limites de cette architecture. Aucun schéma technique d'infrastructure, aucun modèle de données ni aucune requête ne sont attendus.

**2.2 – Les pannes des moteurs électriques (4 points)**

a) Après avoir rappelé les étapes d'une chaîne de traitement des données, décrivez, à partir de l'annexe 2.2, celle des données des capteurs des vedettes électriques, de la collecte à la restitution, en précisant le traitement des capteurs muets ou aberrants et des messages en double.

b) Tirez des tableaux de l'annexe 2.2 trois constats argumentés.

c) Après avoir distingué les analyses descriptive, exploratoire et prédictive, recommandez celle qui répond à la demande du président-directeur général et au projet d'abonnement d'entretien, et indiquez deux conditions de sa réussite. Aucun calcul statistique ni aucun algorithme ne sont demandés.

**2.3 – Le cycle de vie des données de navigation (2 points)**

Après avoir défini le cycle de vie des données, proposez, à partir des annexes 2.3 et 2.5, les règles qui s'appliquent aux données de navigation des plaisanciers à chaque étape, de leur création à leur suppression, en tenant compte de la revente des bateaux et des principes du RGPD. Aucune analyse juridique n'est attendue.

**2.4 – Le pilotage de l'offre « Bord Sérénité » (2,5 points)**

a) Après avoir précisé ce qu'est la revue d'un dispositif de pilotage, appréciez, à partir de l'annexe 2.4, le tableau de bord actuel de l'offre « Bord Sérénité » : trois faiblesses.

b) Proposez la revue et l'amélioration continue de ce dispositif : trois améliorations, deux indicateurs précisés chacun par sa formule, sa source, sa fréquence, sa cible et son axe, et le rythme de la revue. Aucun calcul de coût ni aucune analyse d'écarts ne sont demandés.
