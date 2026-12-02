# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 73

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « ÉCRANS 2030 » ET PRÉPARER LE PASSAGE À LA BILLETTERIE UNIQUE (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 25, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2027. CINÉMAS ALVERDAN est une société par actions simplifiée fondée en 1968 à Varendol, une ville moyenne de l'Ouest, par Lucien ALVERDAN. Elle exploite dix-huit cinémas multiplexes, soit 150 salles, dans des villes moyennes de l'Ouest et du Centre ; cinq d'entre eux, des cinémas indépendants, ont été rachetés en 2025. La famille ALVERDAN détient 80 % du capital et une quarantaine de cadres, réunis dans une société holding, en détiennent 20 %. En 2026, le réseau a accueilli 6,2 millions de spectateurs et réalisé un chiffre d'affaires de 78 M€ ; il employait 900 salariés, dont près de la moitié d'étudiants à temps partiel. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Écrans 2030 », adopté en juin 2027 par le comité stratégique, fixe quatre objectifs. Le premier est de retrouver 7 millions de spectateurs par an d'ici 2030, face aux plateformes de vidéo à la demande, grâce aux formats premium, aux événements et à la carte d'abonnement. Le deuxième est de vendre 60 % des billets en ligne ou sur borne, contre 35 % en 2026, avec une billetterie et une application uniques pour les dix-huit cinémas. Le troisième est d'intégrer pleinement les cinq cinémas rachetés et de sécuriser les ventes et les paiements. Le quatrième est de réduire de 20 % l'énergie consommée par les cinémas. Le système d'information s'est construit cinéma par cinéma : quatre logiciels de billetterie différents, des serveurs dans chaque cinéma et de nombreux tableurs.

Vous êtes directeur (directrice) du numérique et des données de CINÉMAS ALVERDAN depuis septembre 2027, poste créé par le plan, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la présidente, Mme Hélène ALVERDAN. Elle vous demande trois travaux : aligner le système d'information sur « Écrans 2030 » et préparer le passage à la billetterie unique (dossier 1) ; organiser, exploiter et valoriser les données des séances et des spectateurs, et maîtriser les coûts de la vente (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information des cinémas (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CINÉMAS ALVERDAN et chiffres clés

CINÉMAS ALVERDAN est une société par actions simplifiée fondée en 1968 à Varendol, une ville moyenne de l'Ouest, par Lucien ALVERDAN. Elle exploite dix-huit cinémas multiplexes, soit 150 salles, dans des villes moyennes de l'Ouest et du Centre : treize cinémas historiques, dont le premier, à Varendol, et cinq cinémas indépendants rachetés en 2025. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Les cinémas**

| Donnée | Valeur |
|---|---|
| Cinémas | 18 cinémas multiplexes : 13 cinémas historiques et 5 cinémas indépendants rachetés en 2025 |
| Salles | 150 salles, dont 12 salles en format premium (grand écran, son immersif, fauteuils animés) |
| Horaires | cinémas ouverts tous les jours, de 10 h à minuit ; pics de fréquentation le mercredi, jour des sorties de films, et le week-end |
| Équipe d'un cinéma | un directeur (une directrice) de cinéma, un ou deux projectionnistes-techniciens et des équipes d'accueil, de caisse et de confiserie |

**Le capital et la gouvernance**

| Instance | Composition et rôle |
|---|---|
| Associés | la famille ALVERDAN détient 80 % du capital ; une quarantaine de cadres, réunis dans une société holding, en détiennent 20 % |
| Présidente | Mme Hélène ALVERDAN, petite-fille du fondateur |
| Comité stratégique | six membres : quatre membres de la famille ALVERDAN, dont la présidente, un représentant des cadres associés et une personnalité extérieure ; il adopte le plan et le budget ; il a adopté le plan « Écrans 2030 » en juin 2027 |
| Directeur général délégué | M. Régis CALMONDE, chargé de l'exploitation ; les dix-huit directeurs (directrices) de cinéma lui sont rattachés |
| Comité de direction | la présidente, le directeur général délégué et les directeurs (directrices) de la programmation, du marketing et de la relation avec les spectateurs, administratif et financier, des ressources humaines, du patrimoine et des travaux, et du numérique et des données |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Spectateurs | 6,2 millions |
| Séances | environ 250 000 |
| Prix moyen du billet | environ 8,70 € |
| Carte d'abonnement « ALVERDAN Illimité » | 38 000 abonnés à la fin de 2026 |
| Canaux de vente des billets | 35 % en ligne (site et application) ou sur borne ; 65 % en caisse |

**Le chiffre d'affaires 2026 (78 M€)**

| Activité | Montant |
|---|---|
| Billetterie | 54 M€ |
| Confiserie | 16 M€ |
| Publicité à l'écran et privatisations de salles | 8 M€ |

Une part des recettes de billetterie, de l'ordre de la moitié, est reversée aux distributeurs des films. Les dépenses du système d'information se sont élevées à 2,3 M€, soit environ 3 % du chiffre d'affaires.

**L'effectif au 31/12/2026 (900 salariés)**

| Site | Effectif |
|---|---|
| Siège, à Varendol | 70, dont la direction des systèmes d'information (DSI) : 14 personnes |
| Dix-huit cinémas | 830, dont environ 430 étudiants à temps partiel |

**Le système d'information en quelques lignes**

- **Billetterie** : quatre logiciels de billetterie différents : l'un est installé sur un serveur dans chacun des treize cinémas historiques ; les trois autres équipent les cinq cinémas rachetés.
- **Confiserie** : des caisses d'un autre éditeur, non reliées à la billetterie.
- **Vente en ligne** : un site web et une application mobile de réservation, développés par une agence ; des bornes de vente automatiques dans dix cinémas.
- **Projection** : 150 serveurs de projection numérique, un par salle, alimentés par les fichiers des films et les clés de diffusion envoyés par les distributeurs.
- **Cinémas** : écrans d'affichage dynamique dans les halls ; vidéoprotection ; réseau Wi-Fi ouvert aux spectateurs.
- **Siège** : comptabilité, paie et gestion des plannings ; messagerie et bureautique en ligne.
- **Parc** : environ 400 postes de travail et terminaux de caisse.
- **Projet décidé en octobre 2027** : une billetterie unique en mode SaaS, GUICHÈNE, de l'éditeur MORVELIA Solutions, pour les dix-huit cinémas, reliée au site, à l'application, aux bornes et aux caisses de confiserie.

**Organigramme simplifié (novembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | présidence de la société | Mme Hélène ALVERDAN, présidente |
| Présidente | direction générale déléguée, chargée de l'exploitation | M. Régis CALMONDE ; sous son autorité, les dix-huit directeurs (directrices) de cinéma |
| Présidente | direction de la programmation | Mme Odile MARCASSOL |
| Présidente | direction du marketing et de la relation avec les spectateurs | Mme Laetitia BRONVILLE |
| Présidente | direction administrative et financière | M. Hervé MAUGENDRE |
| Présidente | direction des ressources humaines | Mme Sylvie ARCHAMBELLE |
| Présidente | direction du patrimoine et des travaux | M. Pascal DUVERNOIS |
| Présidente | direction du numérique et des données | vous, depuis septembre 2027 (poste créé par le plan « Écrans 2030 ») ; sous votre autorité, la DSI (14 personnes), dirigée par M. Franck LESTOURNEL, responsable de la DSI |

### ANNEXE 1.2 – Ce qui change pour les salles (note de Mme Laetitia BRONVILLE, directrice du marketing et de la relation avec les spectateurs, octobre 2027, et écho dans la presse professionnelle)

**A. Cinq constats**

| Constat | Ce que nous observons |
|---|---|
| Les plateformes de vidéo à la demande | dans notre enquête de septembre 2027 auprès de 4 000 spectateurs, deux sur trois sont abonnés à au moins une plateforme ; un sur deux pense qu'un film « arrive en ligne quelques semaines après sa sortie » et préfère attendre pour les films qui ne sont pas des événements |
| Les jeunes spectateurs | les entrées des 15-24 ans aux séances de semaine ont baissé d'environ 20 % entre 2019 et 2026 ; le week-end, elles se maintiennent |
| Les formats premium et les événements | les 12 salles premium sont les premières complètes le samedi soir, malgré un supplément de prix ; les retransmissions (opéras, concerts, matchs) et les avant-premières avec l'équipe du film remplissent les salles un soir de semaine ; elles se décident aujourd'hui cinéma par cinéma |
| La carte « ALVERDAN Illimité » | ses 38 000 abonnés viennent souvent, mais nous ne savons pas leur proposer un film qui leur correspond : la carte est gérée dans les quatre logiciels de billetterie, avec quatre fichiers d'abonnés |
| Le réseau CINÉLIANE | réseau concurrent de taille comparable, présent dans deux des villes où nous exploitons un cinéma ; depuis le printemps 2027, il pratique la tarification dynamique : le prix d'une séance baisse quand la salle se remplit peu et monte quand elle est très demandée ; son application recommande des films à chaque abonné à partir de son historique, grâce à un outil d'apprentissage automatique ; billetterie et application uniques pour tous ses cinémas |

**B. La veille aujourd'hui**

« Chacun lit ce qui passe. La programmation suit les sorties et les lettres professionnelles ; mon équipe suit les réseaux sociaux ; la DSI reçoit les annonces des éditeurs ; les directeurs de cinéma voient la concurrence de leur ville. Aucune source n'est recensée, rien n'est partagé et personne n'est chargé d'en tirer des conséquences. Nous avons appris en septembre que CINÉLIANE pratiquait la tarification dynamique par un spectateur qui s'en plaignait à la caisse de l'un de nos cinémas : "chez eux, le mardi après-midi, c'est 5 €". L'information avait six mois. »

**C. Écho dans la presse professionnelle (brève d'une lettre hebdomadaire de l'exploitation cinématographique, fictive, octobre 2027)**

« Les exploitants qui progressent sont ceux qui transforment la séance en sortie : formats premium, événements, offres pour les groupes d'amis. Plusieurs réseaux testent la tarification dynamique ; d'autres y renoncent, par crainte de brouiller leur image auprès des familles. Tous ceux qui avancent ont un point commun : une billetterie unique et une connaissance fine de leurs spectateurs. "Sans données propres, on subit les plateformes", résume le dirigeant d'un réseau de l'Est. »

### ANNEXE 1.3 – Les dix-huit cinémas face au numérique (évaluation établie par la DSI, octobre 2027, et constats)

**A. La grille de maturité numérique**

La DSI a établi une grille à quatre niveaux pour situer les cinémas. Un cinéma atteint un niveau dans une dimension lorsque tous les éléments décrits pour ce niveau sont réunis.

| Dimension | 1 – Artisanal | 2 – Outillé | 3 – Partagé | 4 – Piloté |
|---|---|---|---|---|
| Outils | outils choisis par chaque cinéma, sans lien entre eux | outils communs à un groupe de cinémas, installés sur place | outils communs aux dix-huit cinémas, reliés entre eux | outils communs, reliés, dont l'usage et la disponibilité sont mesurés |
| Données | chiffres tenus sur tableur ou papier, envoyés au siège à la demande | chiffres envoyés au siège à date fixe, dans un format propre au cinéma | données communes, mises à jour chaque jour, mêmes définitions pour tous | données consultées en temps réel et utilisées pour décider |
| Sécurité | accès et sauvegardes laissés à chacun | règles écrites mais appliquées de façon inégale | règles communes appliquées et vérifiées par la DSI | incidents suivis et règles améliorées à partir des incidents |
| Compétences | les équipes se forment seules, sans appui | formation sur place, par un collègue ou un informaticien local, sans support commun | formation commune à chaque arrivée, avec des supports partagés entre les cinémas | compétences suivies et formation adaptée aux besoins |
| Usages | vente en caisse surtout ; peu de services numériques aux spectateurs | vente en ligne ou sur borne proposée, peu mise en avant | vente en ligne et sur borne encouragée par les équipes | services numériques améliorés à partir des retours des spectateurs |

**B. Les résultats**

| Dimension | Treize cinémas historiques | Cinq cinémas rachetés |
|---|---|---|
| Outils | même logiciel de billetterie dans les treize cinémas, mais un serveur et une base de données par cinéma ; caisses de confiserie non reliées à la billetterie ; quatre directeurs de cinéma ont souscrit eux-mêmes en ligne un outil de planning des équipes ou d'enquête auprès des spectateurs | trois logiciels de billetterie différents, chacun installé sur place ; postes et logiciels achetés par chaque cinéma ; trois cinémas sur cinq n'ont pas de borne |
| Données | ventes envoyées chaque nuit au siège par fichier ; chaque cinéma définit ses propres tarifs et catégories de spectateurs, et chaque directeur tient en outre ses propres tableurs | chiffres envoyés au siège quand il les demande, par courriel, sur trois modèles de tableur différents ; les abonnés à la carte sont suivis dans trois fichiers distincts |
| Sécurité | règles d'accès écrites par la DSI en 2023 ; dans la moitié des cinémas, les caissiers d'une même équipe se partagent un identifiant | aucune règle écrite ; l'informaticien local est le seul à connaître les accès administrateur |
| Compétences | chaque étudiant est formé une demi-journée par un caissier expérimenté de son cinéma, à sa façon, sans support commun ; la DSI ne forme pas les équipes ; les directeurs de cinéma sont à l'aise avec les outils de gestion | dans chaque cinéma, un informaticien à temps partiel (environ deux jours par semaine), apprécié et réactif, assure seul l'installation, le dépannage et la formation |
| Usages | huit cinémas historiques sur treize ont des bornes ; la vente en ligne et sur borne est proposée ; certains cinémas l'encouragent, d'autres non | la vente en ligne est peu proposée et rarement encouragée par les équipes |

**C. Les constats**

- M. Franck LESTOURNEL, responsable de la DSI : « La DSI est entièrement au siège. Nous assurons le support des cinémas du lundi au vendredi, de 9 h à 18 h, alors qu'ils sont ouverts tous les jours jusqu'à minuit. Il faut en moyenne trois semaines pour livrer un poste de caisse. Les cinémas rachetés ne nous appellent presque jamais : ils appellent leur informaticien. »
- M. Julien PORVELLEC, directeur d'un cinéma historique : « Un samedi soir, quand une caisse tombe en panne, le siège ne répond pas. Alors j'ai trouvé mes propres outils, comme d'autres collègues. »
- Mme Aurélie TRÉGAVEN, directrice d'un cinéma racheté : « Notre informaticien connaît chaque câble de la maison. Si tout part au siège, nous perdons notre réactivité. »

**D. Les deux options d'organisation de la fonction système d'information**

| Option | Contenu | Proposée par |
|---|---|---|
| A. Tout centraliser au siège | les cinq informaticiens locaux ne sont plus rémunérés par les cinémas ; tout le support passe par la DSI au siège, joignable par téléphone et par un outil de demandes ; aucun outil ne peut être acheté par un cinéma ; un technicien de la DSI se déplace en cas de panne grave | M. LESTOURNEL, « pour la cohérence et la sécurité, et parce que GUICHÈNE sera la même partout » |
| B. Un réseau de référents numériques de cinéma animé par la DSI | dans chaque cinéma, un référent numérique (un projectionniste-technicien ou un adjoint du directeur, environ 10 % de son temps), formé et animé par la DSI ; les cinq informaticiens locaux deviennent référents de plusieurs cinémas chacun ; la DSI garde les choix d'outils, l'architecture, la sécurité et les contrats | M. CALMONDE, « pour garder la proximité dont les cinémas ont besoin les soirs et le week-end » |

### ANNEXE 1.4 – La billetterie unique GUICHÈNE en mode SaaS (note de M. Franck LESTOURNEL, responsable de la DSI, extraits du projet de contrat de MORVELIA Solutions et positions internes, novembre 2027)

**A. Note de M. LESTOURNEL**

- **Aujourd'hui** : le logiciel de billetterie des cinémas historiques est installé sur un serveur dans chaque cinéma ; les licences ont été achetées en 2016 et les serveurs sont remplacés tous les cinq ans ; la DSI installe chaque mise à jour cinéma par cinéma. Les cinq cinémas rachetés ont leurs propres logiciels et serveurs.
- **Demain** : GUICHÈNE est une application de billetterie fournie en service par MORVELIA Solutions et utilisée par navigateur depuis les caisses, les bornes, le site et l'application. Les dix-huit serveurs de billetterie des cinémas disparaissent ; les serveurs de projection ne changent pas. L'éditeur fait les mises à jour pour tous ses clients en même temps. Déploiement prévu de mars à décembre 2028, en commençant par un cinéma historique et un cinéma racheté.
- **Le prix** : un abonnement facturé par billet vendu, quel que soit le canal, avec un minimum mensuel. Les achats de licences et de serveurs, inscrits jusqu'ici en dépenses d'investissement, sont remplacés par cet abonnement.
- **Les données** : la programmation des séances, les ventes, les comptes des spectateurs qui achètent en ligne et les 38 000 abonnés à « ALVERDAN Illimité » sont hébergés par l'éditeur.
- **Les nouvelles tâches** : les caissiers vendent billets et confiserie sur le même écran, contrôlent les billets électroniques à l'entrée des salles et inscrivent les nouveaux abonnés ; les directeurs de cinéma créent les comptes de leurs équipes et les ferment à chaque départ, adaptent les tarifs locaux dans le cadre fixé par le siège et suivent leurs ventes en temps réel ; la programmation saisit les séances une seule fois pour les dix-huit cinémas.
- **La connexion** : sans accès à internet, un cinéma ne peut plus vendre que par un mode de secours limité de la caisse. Chaque cinéma n'a aujourd'hui qu'un seul accès à internet ; en 2026, trois cinémas ont connu une coupure de plus d'une heure.

**B. Extraits du projet de contrat proposé par MORVELIA Solutions**

- **Article 4 – Disponibilité** : « L'éditeur garantit une disponibilité mensuelle du service de 99,5 %, mesurée par ses soins sur l'ensemble du mois. Les opérations de maintenance planifiées ont lieu en dehors des jours et heures ouvrés et ne sont pas décomptées. » Une disponibilité de 99,5 % sur un mois tolère environ trois heures et demie d'interruption.
- **Article 7 – Pénalités et responsabilité** : « En cas de disponibilité inférieure à l'engagement, le client bénéficie d'un avoir de 1 % de l'abonnement mensuel par tranche de 0,1 point d'écart, plafonné, sur l'année, à un mois d'abonnement. Ces pénalités constituent l'indemnisation forfaitaire et exclusive de tout préjudice du client. »
- **Article 9 – Confidentialité** : « Chaque partie s'engage à garder confidentielles les informations de l'autre partie dont elle a connaissance à l'occasion du contrat. »
- **Article 10 – Hébergement** : « Le service est hébergé dans l'Union européenne. L'éditeur peut recourir à des prestataires de son choix pour l'hébergement. »
- **Article 12 – Fin du contrat** : « Le contrat est conclu pour cinq ans. À son terme, les modalités de réversibilité seront convenues entre les parties. »
- **Article 14 – Suivi** : « L'éditeur adresse chaque année au client un rapport de disponibilité. »
- Le projet ne comporte aucune autre clause sur le suivi de la prestation, ni aucune clause d'audit.

**C. Positions internes**

- **Mme BRONVILLE** : « Les abonnés et leur historique sont notre meilleur atout face aux plateformes. Je veux être sûre qu'ils restent à nous. »
- **M. Hervé MAUGENDRE, directeur administratif et financier** : « Nous n'aurons plus de gros achats de serveurs tous les cinq ans ; en revanche, l'abonnement reviendra chaque mois, et il augmentera avec nos ventes. »
- **M. CALMONDE** : « Le mercredi et le samedi soir, une heure sans billetterie, ce sont des files d'attente et des spectateurs qui repartent. Et nos caissiers changent tous les ans. »
- **Mme TRÉGAVEN** : « Aujourd'hui, mon informaticien installe une mise à jour quand je le décide. Demain, qui décidera ? »

### ANNEXE 1.5 – Ce que savent les cinémas (constats de M. Régis CALMONDE, directeur général délégué, et témoignages, novembre 2027)

**A. Constats du directeur général délégué**

- **Les procédures** de projection (lancement des séances, chargement des clés de diffusion, incidents de son ou d'image), de sécurité (ouverture et fermeture du cinéma, évacuation des salles) et de clôture de caisse sont rangées dans un classeur propre à chaque cinéma, plus ou moins à jour ; une partie n'est écrite nulle part et reste dans la tête de quelques projectionnistes.
- **Les pannes** : en octobre 2027, l'équipe d'un cinéma racheté a cherché pendant trois heures la cause d'un refus de clé de diffusion ; l'équipe de Varendol avait résolu le même problème un mois plus tôt. La séance a été annulée et 180 spectateurs ont été remboursés.
- **Les soirées d'affluence** (avant-premières, sortie d'un grand film populaire, retransmissions) : chaque cinéma s'organise à sa façon ; aucun retour d'expérience n'est partagé entre les cinémas.
- **L'intranet**, ouvert en 2019, publie les notes de service du siège ; il n'est accessible que depuis les postes de bureau, et il est consulté une centaine de fois par mois pour 830 salariés des cinémas. **La GED** est réservée au siège : contrats, comptabilité, ressources humaines.
- **Les équipes** : environ 40 % des étudiants à temps partiel sont renouvelés chaque année, soit environ 170 arrivées ; deux projectionnistes-techniciens partent à la retraite en 2028, M. Daniel FOUGERAN, à Varendol, et un projectionniste d'un cinéma racheté.

**B. Témoignages**

- **M. Daniel FOUGERAN, projectionniste-technicien à Varendol depuis 34 ans** : « Je connais les manies de chaque serveur de projection. Les jeunes m'appellent, même le dimanche. Je veux bien transmettre, mais je n'écris pas de romans : montrez-moi ce qu'il faut faire, je le ferai en le montrant. »
- **Mme Aurélie TRÉGAVEN, directrice d'un cinéma racheté** : « Mes équipes ont de bonnes idées pour les soirées d'affluence, mais elles ne savent pas ce que font les autres cinémas, et personne ne leur demande. »
- **Une étudiante, caissière depuis septembre 2027** : « Pendant ma formation, on m'a montré la caisse en une demi-journée. Le soir où l'imprimante des billets s'est bloquée en pleine affluence, je n'ai trouvé personne ni aucune consigne. Je n'ai pas accès à l'intranet ; j'ai juste mon téléphone. »
- **M. Julien PORVELLEC, directeur d'un cinéma historique** : « Je n'aurai jamais le temps de remplir un wiki le samedi soir. S'il faut écrire, il faut que ce soit court et que cela serve tout de suite. »

### ANNEXE 1.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Veille technologique et analyse d'impact | notion de cours | veille active : choisir des thèmes et des sources, organiser la collecte, l'analyse et la diffusion, puis apprécier les effets d'une technologie ou d'un usage nouveau sur ce que l'entreprise apporte à ses clients, sur ses ressources, sur ses partenaires et sur ses revenus |
| Alignement stratégique du système d'information | notion de cours | mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; elle se refait à chaque changement de stratégie et ne se réduit pas à un choix technique |
| Organisation de la fonction système d'information | notions de cours | organisation centralisée (une DSI unique décide et opère pour toute l'organisation), décentralisée (chaque entité gère son informatique), fédérale (une DSI centrale garde la gouvernance, l'architecture et les infrastructures communes, des correspondants ou des équipes locales répondent aux besoins de proximité) ; informatique fantôme : solution mise en place par un métier sans la DSI |
| Maturité numérique | notions de cours ; CMMI (*Capability Maturity Model Integration*), CMMI Institute (ISACA), version 3.0 (2023) ; COBIT 2019 (ISACA) | une grille de maturité situe une organisation sur des niveaux différenciés, dimension par dimension, pour fixer une cible et un plan de progression ; le CMMI décrit cinq niveaux de maturité, de l'initial à l'optimisation ; COBIT 2019, référentiel de gouvernance et de management du système d'information, évalue la capacité des processus de 0 à 5 |
| Mode SaaS (*Software as a Service*) | notion de cours | application complète fournie en service par un éditeur, utilisée par navigateur et payée par abonnement ; l'éditeur exploite l'infrastructure et fait les mises à jour ; le client reste responsable de ses données, des accès de ses utilisateurs, du paramétrage et des usages ; dépense d'exploitation récurrente au lieu d'une dépense d'investissement |
| Contrats de service informatique | notions de cours | niveaux de service mesurables (disponibilité, horaires de service, délais de prise en charge et de rétablissement), mesure, pénalités ; responsabilité et plafonds ; confidentialité et sécurité ; sous-traitance ; propriété et restitution des données ; réversibilité (restitution des données dans un format exploitable, assistance, délais, test) ; clause d'audit ; gouvernance de la relation à trois niveaux (stratégique, de pilotage, opérationnel) |
| Règlement général sur la protection des données | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | l'entreprise qui détermine les finalités et les moyens d'un traitement de données personnelles en est responsable ; le prestataire qui traite ces données pour son compte est un sous-traitant, lié par un contrat qui encadre ses obligations, y compris le recours à d'autres sous-traitants |
| Gestion des connaissances | notions de cours | connaissances tacites (savoir-faire incorporé dans les personnes) et explicites (formalisées et transmissibles) ; un dispositif de gestion des connaissances identifie, formalise, organise, diffuse, fait utiliser et met à jour les connaissances ; il combine des outils (base de connaissances, GED, intranet, wiki, forums), des processus et une culture du partage ; il ne se réduit pas à la numérisation de documents |

### Travail à faire

« Écrans 2030 » demande au système d'information de reconquérir les spectateurs, de vendre davantage en ligne, d'intégrer les cinq cinémas rachetés et de sécuriser la vente. Or personne n'organise la veille, les cinémas avancent à des rythmes très différents, la billetterie unique GUICHÈNE doit être déployée en 2028 sur un projet de contrat favorable à son éditeur, et le savoir-faire de l'exploitation se perd à chaque départ. Mme ALVERDAN vous demande d'organiser la veille et d'en tirer les orientations du système d'information, de situer la maturité numérique des cinémas et d'organiser la fonction système d'information, d'analyser les impacts de GUICHÈNE et de préparer son contrat, puis de concevoir une base de connaissances de l'exploitation. Vous mobiliserez pour cela les annexes 1.1 à 1.6 ainsi que vos connaissances professionnelles.

**1.1 – La veille, les nouveaux usages et les orientations du système d'information (4 points)**

a) Après avoir défini la veille technologique active, proposez, à partir de l'annexe 1.2, un dispositif de veille pour CINÉMAS ALVERDAN : thèmes, sources, acteurs et diffusion. Analysez ensuite l'impact des plateformes de vidéo à la demande, de la tarification dynamique et des formats premium sur le modèle économique de CINÉMAS ALVERDAN. L'appréciation éthique de la tarification dynamique n'est pas à traiter.

b) Après avoir défini l'alignement stratégique du système d'information, proposez trois orientations du système d'information, chacune reliée à un objectif d'« Écrans 2030 » et à un risque à maîtriser. Aucun chiffrage n'est demandé.

**1.2 – La maturité numérique des cinémas et l'organisation de la fonction système d'information (3 points)**

a) Analysez, à partir de la grille et des résultats de l'annexe 1.3, la maturité numérique des cinémas : situez les cinémas historiques et les cinémas rachetés sur chacune des cinq dimensions, en justifiant chaque niveau par un fait, puis dégagez deux écarts à combler en priorité au regard d'« Écrans 2030 ».

b) Après avoir présenté les organisations centralisée, décentralisée et fédérale de la fonction système d'information, comparez les deux options de l'annexe 1.3 et recommandez-en une ; si vous retenez le réseau de référents, précisez trois missions du référent numérique de cinéma. La gestion des compétences n'est pas à traiter.

**1.3 – Les impacts du passage à la billetterie unique en mode SaaS (2 points)**

Après avoir défini le mode SaaS, analysez, à partir de l'annexe 1.4, les impacts organisationnels, juridiques et comptables du passage à GUICHÈNE. Les impacts juridiques et comptables sont attendus en principe : aucune écriture, aucune règle comptable, aucune analyse juridique.

**1.4 – Le contrat de GUICHÈNE et la relation avec MORVELIA Solutions (2 points)**

a) Relevez, dans les extraits du projet de contrat de l'annexe 1.4, quatre clauses à renforcer (niveaux de service, responsabilité, confidentialité et données des spectateurs, réversibilité) et formulez pour chacune l'amélioration attendue. Aucune rédaction juridique des clauses n'est attendue.

b) Proposez la gouvernance de la relation avec MORVELIA Solutions : les instances, deux indicateurs de suivi, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et le contenu d'une clause d'audit. Aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – La base de connaissances de l'exploitation des cinémas (3 points)**

a) Après avoir distingué connaissances tacites et explicites, proposez, à partir de l'annexe 1.5, l'architecture fonctionnelle d'une base de connaissances de l'exploitation des dix-huit cinémas, puis indiquez comment l'intégrer à l'intranet, à la GED et à un wiki. Aucun produit du marché n'est à nommer.

b) Proposez trois leviers d'appropriation de cette base, un pour chacun des publics suivants : les directeurs de cinéma, les projectionnistes-techniciens et les étudiants à temps partiel. La gouvernance du dispositif (rôles, indicateurs) n'est pas demandée.
