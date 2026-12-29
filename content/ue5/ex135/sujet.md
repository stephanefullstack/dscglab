# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 135

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 3.1 – La demande du conseil de surveillance (extrait du procès-verbal de la séance du jeudi 14 décembre 2028 et premiers constats rassemblés par le chargé (la chargée) de mission, janvier 2029)

**A. Extrait du procès-verbal du conseil de surveillance**

« Après deux saisons difficiles pour le système d'information, le conseil de surveillance demande au gérant de faire réaliser un audit du système d'information du groupe, dont le rapport lui sera présenté lors de sa séance du jeudi 14 juin 2029. Les membres du conseil ont posé trois questions :
- Mme Françoise OSPRADEL, présidente : "Notre système d'information tient-il la charge de l'été, quand nos domaines sont pleins et que nos clients réservent pour l'année suivante ?"
- Un membre de la deuxième branche familiale : "Respectons-nous les règles qui protègent les données de nos clients ? On m'a dit que nos barrières photographient les voitures et que personne ne sait ce que deviennent ces photographies."
- Un membre de la troisième branche familiale : "Qui décide des projets informatiques ? J'ai l'impression que chaque directeur lance les siens." »

**B. Premiers constats rassemblés par le chargé (la chargée) de mission**

| Thème | Constat |
|---|---|
| Tenue de la charge en saison | En juillet 2028, une page du site de réservation mettait en moyenne 8 secondes à s'afficher sur un téléphone, contre 3 secondes en mai ; le logiciel de réservation a été inaccessible deux samedis d'arrivée en juillet 2028. Aucun engagement de délai d'affichage n'est fixé à l'ESN qui héberge le site. |
| Données des clients | Les lectures des plaques d'immatriculation aux barrières d'entrée sont conservées sans limite de durée sur le serveur local de chaque domaine, depuis l'installation des barrières (de 2021 à 2024 selon les domaines). Le groupe n'a écrit aucune procédure à suivre en cas de violation de données personnelles. |
| Décision des projets | Aucune instance ne décide des projets du système d'information ni de leur ordre de priorité : chaque direction présente ses demandes au gérant, qui tranche au cas par cas. |
| Suites d'un audit précédent | En 2024, un audit de la sécurité commandé par la gérance à un cabinet a formulé 15 recommandations. Aucun plan d'action n'a été établi, aucun responsable ni aucune échéance n'ont été désignés ; en janvier 2029, la DSI estime que 4 recommandations ont été appliquées, sans pouvoir le démontrer. |

**C. Les moyens disponibles pour l'audit**

- Le groupe n'a pas de service d'audit interne.
- M. Lucas PELISSORT, contrôleur de gestion du siège, s'est porté volontaire : « Je connais bien les données du logiciel de réservation, puisque j'en extrais chaque mois les tableaux de bord de la gérance. Je pourrais y consacrer quinze jours entre février et avril. » Il n'a jamais conduit d'audit et n'a pas de formation aux systèmes d'information ; il travaille chaque jour avec la DSI pour obtenir ses extractions.
- Un cabinet spécialisé dans l'audit des systèmes d'information propose une mission de 30 jours d'auditeur pour 45 k€, qui pourrait commencer à la mi-mars 2029.
- Les domaines ouvrent en avril ; les directeurs de domaine et les assistants de direction sont peu disponibles de mai à septembre.

Aucune norme d'audit, aucun audit légal, aucune écriture, aucune règle comptable et aucun calcul ne sont attendus.

### ANNEXE 3.2 – « Des avis certifiés sur un registre partagé » (extrait de la proposition d'une fédération régionale de l'hôtellerie de plein air et note de Mme Aurélie DESCARVILLE, directrice commerciale, janvier 2029)

**A. Extrait de la proposition de la fédération**

« Notre fédération régionale, qui réunit 180 campings adhérents, lance un registre distribué des avis des clients. Le registre est à permission : seuls les participants admis par la fédération tiennent un nœud, soit la fédération elle-même, douze campings adhérents volontaires et deux plateformes de réservation. Chaque nœud détient une copie complète du registre.

Après chaque séjour, le camping inscrit l'avis du client (note, commentaire, prénom) avec l'empreinte numérique du séjour, calculée à partir de la référence de la réservation et des dates du séjour. Les avis sont regroupés en blocs ; chaque bloc contient l'empreinte du bloc précédent. Un bloc n'est ajouté que si la majorité des nœuds l'a validé, et toutes les copies sont alors mises à jour.

Avec ce registre, un avis inscrit ne peut plus être modifié ni supprimé, par personne : les avis deviennent certifiés et indiscutables. Le coût de participation est de 6 k€ par an et par camping tenant un nœud. »

**B. Note de Mme Aurélie DESCARVILLE au gérant**

- Notre questionnaire, envoyé le lendemain du départ, nous rapporte environ 56 000 avis par an ; une partie est publiée sur notre site. Les plateformes publient leurs propres avis.
- En 2028, nous avons relevé sur les plateformes environ 300 avis que nous croyons faux, déposés par des personnes qui n'ont jamais séjourné chez nous.
- Chaque année, une quarantaine de clients nous demandent de retirer de notre site l'avis qu'ils ont déposé.
- La fédération nous propose de tenir un nœud. Mon avis : « Pourquoi ne pas simplement créer une base de données commune, hébergée par la fédération, dans laquelle chacun inscrirait ses avis ? »

**C. Questions posées par le conseil de surveillance**

« Qu'est-ce qu'un registre distribué ? Qu'est-ce qu'un bloc et à quoi sert une empreinte ? Qui décide qu'un avis est inscrit ? Est-ce vraiment différent d'une base de données partagée ? Les avis seront-ils vraiment indiscutables ? »

Aucun développement, aucune écriture, aucun jeton, aucune cryptomonnaie et aucun droit de la consommation ne sont attendus.

### ANNEXE 3.3 – La fuite des fiches de clients (chronologie établie par M. Damien VELMONTAIS, directeur des systèmes d'information, et extrait du comité de direction, janvier 2029)

**A. Chronologie de l'incident**

- **Mardi 9 janvier 2029** : l'assistant de direction d'un domaine du littoral, référent informatique du domaine, reçoit un courriel qui imite celui de l'éditeur du logiciel de réservation et lui demande de « confirmer son compte avant la nouvelle saison ». Il saisit son identifiant et son mot de passe sur la page indiquée. L'accès au logiciel de réservation ne demande qu'un identifiant et un mot de passe.
- **Nuit du mercredi 10 au jeudi 11 janvier 2029** : avec ces identifiants, un tiers exporte 18 000 fiches de clients (identité, adresse, courriel, téléphone, domaine et dates des séjours). Le compte d'un assistant de direction permet d'exporter les fiches des clients de tous les domaines du groupe, et non de son seul domaine. Aucun numéro de carte bancaire n'est concerné : les paiements par carte passent par un prestataire de paiement et ne sont pas conservés par le groupe.
- **Jeudi 18 janvier 2029**, neuf jours après la saisie des identifiants : une cinquantaine de clients appellent le centre d'appels ; ils ont reçu un courriel au nom du groupe, citant leur séjour, qui leur demande de régler un acompte sur un compte inconnu. L'éditeur, interrogé par la DSI, retrouve l'export dans ses traces. La DSI change le mot de passe du compte.
- **Lundi 22 janvier 2029** : Mme Pauline TRESSAGUE, personne chargée de la protection des données, est informée par un courriel du centre d'appels. Le groupe n'a aucune procédure de gestion des violations de données : personne ne sait qui doit apprécier les conséquences pour les clients, prévenir l'autorité de contrôle ou informer les clients concernés. Aucun client n'a encore été informé.
- **Repères** : depuis 2022, aucune sensibilisation aux faux courriels n'a été organisée ; aucune revue des droits d'accès au logiciel de réservation n'a jamais été faite.

**B. Extrait de la réunion extraordinaire du comité de direction, convoquée après la fuite, le mardi 23 janvier 2029**

- M. Gilles ORNASSIER, directeur de l'exploitation : « Il suffit d'acheter un logiciel de sécurité. PARVELIX Postes protège les postes de travail contre les virus : installons-le dans les 34 domaines et l'affaire est réglée. »
- Mme Aurélie DESCARVILLE, directrice commerciale : « Nous ne sommes pas concernés par ces normes : nous sommes un groupe de campings, pas une banque. »
- Mme Pauline TRESSAGUE : « Il faut d'abord savoir de quoi on parle. On me cite pêle-mêle six références : ISO/IEC 27001:2022, ISO/IEC 27002:2022, le RGPD, NIS 2, COBIT 2019 et PARVELIX Postes. »

PARVELIX Postes est un logiciel de protection des postes de travail proposé par un éditeur. Aucune qualification pénale, aucune sanction, aucun assujettissement à déterminer et aucune démarche de certification ne sont attendus.

### ANNEXE 3.4 – Les équipements techniques des domaines (note commune de M. Yannick POURCHERAN, responsable du service technique, et de M. Damien VELMONTAIS, directeur des systèmes d'information, janvier 2029)

**A. Les équipements**

| Équipement | Nombre et lieu | Fournisseur | Accès à distance du fabricant | Mots de passe |
|---|---|---|---|---|
| Barrières d'entrée à lecture des plaques | 70, dans les 34 domaines | le fabricant des barrières | permanent, pour la maintenance et les mises à jour, sans prévenir le domaine | mot de passe d'origine, le même pour toutes les barrières |
| Bornes électriques des emplacements | 5 500, dans les 34 domaines | le fabricant des bornes et des compteurs | permanent | mot de passe d'origine |
| Gestion technique des piscines (filtration, chauffage, traitement de l'eau) | une par domaine | le fabricant de la gestion technique des piscines | permanent, par un boîtier installé par le fabricant | mot de passe d'origine sur 30 domaines sur 34 |
| Compteurs d'eau et d'énergie connectés | dans 9 domaines | le fabricant des bornes et des compteurs | permanent | mot de passe d'origine |

Tous ces équipements ont été choisis et installés par le service technique avec les trois fabricants, sans la DSI. Ils sont reliés au réseau de chaque domaine, le même que celui des postes de l'accueil, et pilotés par le serveur local du domaine. Les contrats des fabricants, signés par le service technique, ne contiennent aucune clause de sécurité.

**B. Un samedi d'août**

Le samedi 12 août 2028 vers 13 h, le fabricant des barrières installe à distance, sans prévenir, une mise à jour sur les barrières du plus grand domaine du littoral. À 14 h, la barrière d'entrée reste bloquée en position fermée. 300 arrivées sont attendues l'après-midi ; la file des voitures s'allonge sur la route. Le centre de services transmet l'appel au fabricant, dont l'assistance est fermée le samedi. Personne ne sait qui peut décider d'ouvrir la barrière à la main ni comment enregistrer les entrées ; le directeur du domaine la fait lever à 16 h et fait noter les plaques sur papier. La barrière ne fonctionne de nouveau qu'à 18 h 30.

**C. Les positions**

- M. Damien VELMONTAIS : « Ces équipements ne sont pas de l'informatique : ils ne sont pas dans le périmètre de la DSI. »
- M. Yannick POURCHERAN : « Je ne suis pas informaticien. Je sais réparer une barrière, pas dire si un accès à distance est dangereux. »
- Le groupe n'a aucune politique de sécurité du système d'information écrite et pas de responsable de la sécurité des systèmes d'information : la DSI s'occupe de la sécurité en plus de ses autres missions. Avant la fuite de janvier 2029, le comité de direction n'avait jamais inscrit la sécurité à son ordre du jour. Aucune procédure n'est écrite pour faire fonctionner un domaine quand un équipement ou le logiciel de réservation est arrêté.
- Les domaines accueillent leurs clients d'avril à octobre ; les arrivées et les départs se concentrent le samedi, en juillet et en août.

Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucune règle de sécurité des piscines ne sont attendus.

### ANNEXE 3.5 – Accessibilité, assistant et sobriété (note de Mme Aurélie DESCARVILLE, directrice commerciale, retour d'une association et constats de la DSI, février 2029)

**A. Le retour d'une association de personnes aveugles et malvoyantes**

À la demande de la direction commerciale, une association de personnes aveugles et malvoyantes du sud-est de la France a fait tester le site de réservation et l'application par six de ses membres, début février 2029 :
- avec un lecteur d'écran, qui lit à haute voix le contenu des pages, cinq testeurs sur six n'ont pas pu aller jusqu'au bout d'une réservation sur le site ; sur l'application, aucun n'y est parvenu : les boutons sont des images sans texte, le calendrier ne s'utilise qu'à la souris ou au doigt, et la vérification « je ne suis pas un robot » ne propose que des images ;
- le filtre « hébergement adapté », qui permet de trouver les 120 hébergements adaptés aux personnes à mobilité réduite, est placé dans un sous-menu que le lecteur d'écran ne lit pas ; aucun testeur ne l'a trouvé ;
- en 2028, 40 % des réservations des hébergements adaptés ont été faites par téléphone, contre 10 % pour les autres hébergements locatifs.

Le groupe ne collecte aucune information sur le handicap de ses clients : un hébergement adapté se réserve comme un autre type d'hébergement, sans justificatif.

**B. Le projet d'assistant conversationnel de réservation (note de Mme Aurélie DESCARVILLE)**

« L'ESN qui a développé notre site nous propose un assistant conversationnel qui répondrait aux clients sur le site et dans l'application, en six langues, jour et nuit, et leur proposerait des séjours. Il serait fondé sur un grand modèle d'IA générative, le plus puissant du marché, hébergé par son fournisseur hors de l'Union européenne ; les conversations seraient conservées trente jours par ce fournisseur, qui pourrait s'en servir pour améliorer ses modèles. L'ESN affirme que l'assistant "ne se trompe jamais sur les disponibilités". Il pourrait aussi être réglé pour présenter d'abord nos hébergements les plus chers : notre panier moyen augmenterait. Je souhaite l'ouvrir avant l'été 2029. »

**C. Les constats de la DSI**

| Domaine | Constat |
|---|---|
| Photos et vidéos des domaines | le volume stocké des photos et vidéos des domaines est passé de 6 To en 2025 à 24 To en 2028, soit quatre fois plus en trois ans ; chaque photo est conservée en cinq formats ; les photos des hébergements remplacés ne sont jamais supprimées ; une vidéo en haute définition se lance automatiquement à l'ouverture de la page d'accueil du site |
| Serveurs locaux des domaines | 34 serveurs installés en 2019 et en 2020, qui fonctionnent toute l'année, y compris quand les domaines sont fermés, dans des locaux climatisés ; hors de juillet et d'août, leur capacité est utilisée en moyenne à 15 % ; la DSI envisage de les remplacer tous en 2030 par des serveurs plus puissants |
| Liaisons des domaines | 12 domaines de l'arrière-pays n'ont qu'une liaison radio de faible débit ; les clients s'y plaignent de ne pas pouvoir charger le site ni l'application |
| Organisation | aucune instance ne traite des enjeux sociaux et environnementaux du système d'information ; les consommations d'eau et d'énergie des domaines sont suivies par la direction de l'exploitation, sans la DSI ; aucune charte ne fixe de règles pour l'usage du numérique |

Aucune obligation légale d'accessibilité n'est à analyser, aucun calcul d'émissions n'est attendu, aucun chiffre d'étude nationale n'est à citer et aucun assujettissement à un cadre n'est à déterminer.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Gouvernance du SI | COBIT 2019, publié par l'ISACA | Référentiel de gouvernance et de management de l'information et des technologies, organisé en 40 objectifs répartis en cinq domaines : évaluer, diriger et surveiller (EDM) ; aligner, planifier et organiser (APO) ; construire, acquérir et mettre en œuvre (BAI) ; délivrer, servir et soutenir (DSS) ; surveiller, évaluer et apprécier (MEA). | En vigueur, sans version ultérieure |
| Vocabulaire des registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition) | Norme de terminologie (bloc, nœud, consensus, registre distribué…) ; ce n'est pas une norme d'exigences et elle ne donne lieu à aucune certification. | En vigueur |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques, l'implication de la direction et l'amélioration continue (planifier, mettre en œuvre, vérifier, améliorer) ; son annexe A énumère 93 mesures de sécurité. Son application est volontaire. | En vigueur |
| Mesures de sécurité | ISO/IEC 27002:2022, *Mesures de sécurité de l'information* | Guide de mise en œuvre des 93 mesures, réparties en quatre thèmes : organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles des clients (identité, coordonnées, séjours, plaques d'immatriculation, avis) et des salariés et saisonniers sont protégées par des mesures de sécurité appropriées. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est inscrite dans un registre des violations ; si elle présente un risque pour les personnes, elle est notifiée à l'autorité de contrôle dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance ; si le risque est élevé, les personnes concernées en sont informées dans les meilleurs délais. Les transferts de données hors de l'Union européenne sont encadrés. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Cybersécurité | Directive (UE) 2022/2555 du 14 décembre 2022 dite « NIS 2 » | Directive qui impose aux entités essentielles et importantes de certains secteurs des mesures de gestion des risques de cybersécurité et la notification des incidents importants ; elle devait être transposée au plus tard le 17/10/2024. En France, au 31/12/2026, elle n'est pas transposée : le projet de loi est en cours d'examen à l'Assemblée nationale. Aucun assujettissement n'est à déterminer. | Directive en vigueur ; non transposée en France |
| Intelligence artificielle | Règlement (UE) 2024/1689 sur l'intelligence artificielle (« AI Act »), modifié par le règlement (UE) 2026/1744 | Approche par les risques. Depuis le 02/02/2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel et certaines pratiques sont interdites, dont les techniques manipulatrices. Depuis le 02/08/2026, les personnes doivent être informées qu'elles échangent avec un système d'IA. Aucune analyse juridique n'est attendue. | En vigueur ; application échelonnée |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), Arcep, Arcom et ADEME | Critères d'écoconception des services numériques, regroupés par thèmes (stratégie, contenus, interface, hébergement, algorithmie et IA…), dont la compatibilité des services avec des équipements anciens et des connexions de faible débit. | En vigueur depuis le 17/05/2024 |

### Travail à faire

Le conseil de surveillance demande un audit du système d'information après deux saisons difficiles ; une fédération propose d'inscrire les avis des clients sur un registre distribué ; la fuite de 18 000 fiches de clients en janvier 2029 a montré que personne ne savait quoi faire ; les équipements techniques des domaines échappent à toute règle de sécurité ; enfin, le site n'est pas accessible à tous et le numérique du groupe grossit sans pilotage. M. Thibault VARENGEOL vous demande d'auditer, de sécuriser et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La lettre de mission de l'audit du système d'information (2,5 points)**

Après avoir défini l'audit du système d'information, rédigez, à partir de l'annexe 3.1, les éléments de la lettre de mission de l'audit demandé par le conseil de surveillance : trois objectifs (la performance, la conformité réglementaire, la gouvernance), chacun assorti de deux points de contrôle tirés des constats ; le périmètre ; le référentiel retenu ; le choix justifié de l'auditeur, entre le contrôleur de gestion volontaire et le cabinet ; les livrables et le suivi des recommandations. Aucune norme d'audit, aucun audit légal, aucune écriture et aucune règle comptable ne sont attendus.

**3.2 – Le registre distribué des avis (1 point)**

Expliquez au conseil de surveillance, à partir des annexes 3.2 et 3.6, le fonctionnement du registre distribué proposé par la fédération (registre partagé et synchronisé, blocs, empreintes, consensus, permission), distinguez-le d'une base de données distribuée en répondant à Mme DESCARVILLE, puis nuancez l'argument de la fédération selon lequel les avis deviendraient « certifiés et indiscutables ». Aucun développement, aucun jeton et aucun droit de la consommation ne sont attendus.

**3.3 – Après la fuite des fiches de clients : les référentiels et les règles (3 points)**

Classez, à partir des annexes 3.3 et 3.6, les six références citées au comité de direction (norme, référentiel, règlement, directive, solution) et répondez aux deux affirmations de M. ORNASSIER et de Mme DESCARVILLE. Présentez ensuite ce qu'apporterait au groupe un système de management de la sécurité de l'information selon ISO/IEC 27001:2022, en suivant ses quatre temps (planifier, mettre en œuvre, vérifier, améliorer). Présentez enfin les principes du RGPD qui s'appliquent à cet incident (sécurité des données, notification d'une violation, information des personnes) et proposez trois mesures qui en découlent pour le groupe. Aucune qualification pénale, aucune sanction, aucun assujettissement à NIS 2 et aucune démarche de certification ne sont attendus.

**3.4 – Une politique de sécurité qui intègre les équipements des domaines (3 points)**

a) Proposez, à partir de l'annexe 3.4, les principes d'une politique de sécurité du système d'information qui intègre les équipements techniques des domaines : l'inventaire, les responsabilités entre la DSI et le service technique, les accès à distance des fabricants et la priorité donnée aux systèmes critiques, que vous identifierez en justifiant votre choix. (1,5 point)

b) Proposez le pilotage de cette politique et un dispositif de résilience organisationnelle pour la pleine saison (instances, cellule de crise, mode dégradé, exercices), puis un indicateur défini par sa formule, sa source, sa fréquence, sa cible et son axe. (1,5 point)

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – Un système d'information responsable (3,5 points)**

a) Proposez, à partir des annexes 3.5 et 3.6, une gouvernance du système d'information orientée RSE : l'instance, la charte, une mesure pour l'accessibilité numérique du site et de l'application, et les règles éthiques à imposer à l'assistant conversationnel. (1,5 point)

b) Proposez une stratégie de transition numérique responsable en quatre leviers (l'hébergement, le choix du modèle d'IA de l'assistant, le stockage des photos et vidéos, les équipements des domaines), chacun appliqué au cas. (1 point)

c) Construisez une grille de maturité du numérique responsable à quatre niveaux, situez-y le groupe en justifiant votre réponse, puis proposez un indicateur défini par sa formule, sa source, sa fréquence, sa cible et son axe. (1 point)

Aucune obligation légale d'accessibilité n'est à analyser, aucun calcul d'émissions n'est attendu et aucun assujettissement à un cadre n'est à déterminer.
