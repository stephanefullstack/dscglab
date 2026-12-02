# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 25

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER LE SYSTÈME D'INFORMATION SUR « ÉCRANS 2030 » ET PRÉPARER LE PASSAGE À LA BILLETTERIE UNIQUE | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER, EXPLOITER ET VALORISER LES DONNÉES DES SÉANCES ET DES SPECTATEURS, ET MAÎTRISER LES COÛTS DE LA VENTE | 13 points | 58 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DES CINÉMAS | 13 points | 59 min |

Le sujet comporte 17 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de CINÉMAS ALVERDAN et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Ce qui change pour les salles (note de Mme Laetitia BRONVILLE, directrice du marketing et de la relation avec les spectateurs, octobre 2027, et écho dans la presse professionnelle) |
|  | Annexe 1.3 | Les dix-huit cinémas face au numérique (évaluation établie par la DSI, octobre 2027, et constats) |
|  | Annexe 1.4 | La billetterie unique GUICHÈNE en mode SaaS (note de M. Franck LESTOURNEL, responsable de la DSI, extraits du projet de contrat de MORVELIA Solutions et positions internes, novembre 2027) |
|  | Annexe 1.5 | Ce que savent les cinémas (constats de M. Régis CALMONDE, directeur général délégué, et témoignages, novembre 2027) |
|  | Annexe 1.6 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les séances et les ventes (note de Mme Odile MARCASSOL, directrice de la programmation, octobre 2027) |
|  | Annexe 2.2 | Les échanges avec les distributeurs et les plateformes de réservation (constats de M. Franck LESTOURNEL, responsable de la DSI, novembre 2027) |
|  | Annexe 2.3 | La fréquentation de 2026 (tableaux et constats de M. Bastien GALLORET, contrôleur de gestion, octobre 2027, et position du directeur général délégué) |
|  | Annexe 2.4 | Les données des abonnés (note de Mme Laetitia BRONVILLE, directrice du marketing et de la relation avec les spectateurs, novembre 2027) |
|  | Annexe 2.5 | Les bornes de vente automatiques (note de M. Bastien GALLORET, contrôleur de gestion, octobre 2027) |
|  | Annexe 2.6 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | La projection numérique (demande du comité stratégique et constats de Mme Corinne LOUVENOT, responsable de l'audit interne, novembre 2027) |
|  | Annexe 3.2 | Le premier samedi d'un grand film (récit établi par la direction du numérique et des données et note de M. Hervé MAUGENDRE, directeur administratif et financier, novembre 2027) |
|  | Annexe 3.3 | La sécurité dans les cinémas (note de Mme Morgane TALUREC, responsable de la sécurité des systèmes d'information, novembre 2027) |
|  | Annexe 3.4 | Un numérique plus responsable (note de M. Pascal DUVERNOIS, directeur du patrimoine et des travaux, et courrier de l'association CLAIRSÉANCE, octobre et novembre 2027) |
|  | Annexe 3.5 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « ÉCRANS 2030 » ET PRÉPARER LE PASSAGE À LA BILLETTERIE UNIQUE (14 points)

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

---

## DOSSIER 2 – ORGANISER, EXPLOITER ET VALORISER LES DONNÉES DES SÉANCES ET DES SPECTATEURS, ET MAÎTRISER LES COÛTS DE LA VENTE (13 points)

### ANNEXE 2.1 – Les séances et les ventes (note de Mme Odile MARCASSOL, directrice de la programmation, octobre 2027)

**A. Ce dont la programmation a besoin**

- Chaque mardi, mon équipe arrête les séances de la semaine suivante pour les dix-huit cinémas : quels films, dans quelles salles, à quelles heures, dans quelle version. Nous décidons aujourd'hui à partir des entrées de la semaine passée, que chaque cinéma nous envoie dans son propre tableur.
- Je veux connaître, **pour chaque film et chaque format de salle, le taux d'occupation par créneau horaire et par cinéma**, c'est-à-dire la part des fauteuils offerts qui ont été occupés. Je veux aussi pouvoir distinguer le mercredi, la semaine et le week-end.
- La billetterie unique GUICHÈNE, qui sera déployée en 2028, deviendra la source de ces données. Je demande que le modèle des données des séances et des ventes soit établi et validé par la programmation avant son paramétrage.

**B. Les règles de gestion**

- **RG1** – Un distributeur est identifié par un code ; on connaît sa raison sociale et l'adresse électronique à laquelle il reçoit les déclarations d'entrées. Un distributeur n'est enregistré qu'à l'arrivée de son premier film : il distribue au moins un film.
- **RG2** – Un film est identifié par un code interne ; on connaît son titre, son type (grand film populaire, film d'auteur, film pour enfants, événement), sa durée en minutes et sa date de sortie. Il est distribué par un seul distributeur.
- **RG3** – Un cinéma est identifié par un code ; on connaît son nom, sa ville et son statut (historique ou racheté). Il comprend plusieurs salles ; une salle appartient à un seul cinéma. Une salle est identifiée par un code unique dans le réseau ; on connaît son numéro dans le cinéma, sa capacité en fauteuils et son format (standard ou premium).
- **RG4** – Une séance est identifiée par un numéro ; on connaît sa date, son heure de début et la version projetée (originale sous-titrée ou française). Elle projette un seul film dans une seule salle. Un même film est souvent projeté en version française dans une séance et en version originale sous-titrée dans une autre. Un film annoncé peut n'avoir encore aucune séance ; une salle fermée pour travaux peut n'en avoir aucune.
- **RG5** – Une vente est identifiée par un numéro ; on connaît sa date et son heure, et son canal (caisse, borne, site, application, plateforme de réservation tierce). Elle comprend un ou plusieurs billets.
- **RG6** – Un billet est identifié par un numéro ; on connaît son tarif (plein, réduit, enfant, abonné, invitation), son prix et son statut (valide ou annulé). Il appartient à une seule vente et donne accès à une seule séance ; une séance peut n'avoir vendu aucun billet.
- **RG7** – Un abonné est identifié par le numéro de sa carte « ALVERDAN Illimité » ; on connaît son nom, son prénom, son adresse électronique, sa date d'adhésion et, s'il a résilié, sa date de résiliation. Un billet au tarif abonné est réglé par une seule carte ; les autres billets ne le sont par aucune. Un nouvel abonné peut n'avoir encore utilisé sa carte pour aucun billet.
- **RG8** – Une privatisation (séminaire d'entreprise, anniversaire, projection privée) est identifiée par un numéro ; on connaît sa date, ses heures de début et de fin, le nom du client et son objet. Elle réserve une ou plusieurs salles d'un même cinéma ; une salle peut être privatisée plusieurs fois dans l'année, ou jamais. Pour chaque salle réservée, on enregistre le montant facturé.

Les tarifs, les canaux, les plateformes de réservation et les achats de confiserie ne sont pas à modéliser en entités.

### ANNEXE 2.2 – Les échanges avec les distributeurs et les plateformes de réservation (constats de M. Franck LESTOURNEL, responsable de la DSI, novembre 2027)

**A. Les déclarations d'entrées aux distributeurs**

- Chaque lundi, chaque cinéma déclare à chacun des distributeurs dont il a projeté les films les entrées et les recettes de la semaine écoulée. En 2026, les films de 60 distributeurs ont été programmés ; le réseau envoie environ 350 déclarations par semaine. Une part des recettes de billetterie, de l'ordre de la moitié, revient aux distributeurs : chaque déclaration a donc une conséquence financière.
- Chaque cinéma extrait les entrées de sa billetterie, les ressaisit dans un tableur au modèle demandé par chaque distributeur, puis l'envoie par courriel. Les modèles diffèrent : certains distributeurs veulent les entrées par séance, d'autres par jour ; certains veulent les invitations à part, d'autres non. Les directeurs de cinéma estiment ce travail à une demi-journée par cinéma et par semaine.
- **MORLAVINE Films** a contesté en septembre 2027 les déclarations de trois cinémas pour un grand film populaire : 800 entrées d'écart sur quatre semaines avec ses propres relevés. Le service de la programmation a mis trois semaines à retrouver l'origine de l'écart, des billets vendus en ligne comptés deux fois dans un cinéma racheté.
- **ESTRELON Distribution** relève que deux cinémas rachetés déclarent les entrées par jour et non par séance, et que les invitations sont comptées par certains cinémas et omises par d'autres.
- MORLAVINE Films demande à tous ses exploitants, d'ici 2029, **un échange automatique et normalisé** des entrées et des recettes, sans ressaisie, au moins une fois par jour.

**B. Les plateformes de réservation tierces**

- Deux plateformes de réservation, **SORTÉLIA** et **TICKORAL**, vendent des billets pour les séances des dix-huit cinémas, environ 3 % des billets du réseau. Chaque plateforme dispose d'un contingent fixe de 20 places par séance.
- Chaque matin, elles envoient à chaque cinéma un fichier de leurs ventes de la veille, chacune dans son format ; les équipes de caisse le ressaisissent dans la billetterie, comme des ventes en caisse.
- Entre janvier et octobre 2027, 45 séances ont été survendues, presque toutes un mercredi, un vendredi ou un samedi soir : environ 300 spectateurs ont été replacés dans une autre salle ou remboursés. À l'inverse, une plateforme affiche « complet » dès que son contingent est épuisé, alors que la salle a encore des places.

**C. Ce qui va changer**

La billetterie unique GUICHÈNE, déployée de mars à décembre 2028, enregistrera toutes les ventes des dix-huit cinémas en temps réel. Son éditeur indique qu'elle dispose d'interfaces de programmation (API) documentées pour échanger des données avec d'autres applications.

### ANNEXE 2.3 – La fréquentation de 2026 (tableaux et constats de M. Bastien GALLORET, contrôleur de gestion, octobre 2027, et position du directeur général délégué)

**A. Comment les chiffres sont produits**

- **Collecte** : chaque mois, M. GALLORET reçoit dix-huit extractions des billetteries, produites par les quatre logiciels, chacun dans son format, un fichier de l'agence pour les ventes du site et de l'application, et un fichier du fabricant des bornes.
- **Consolidation** : il copie ces fichiers dans un tableur, les met en forme et les consolide ; cela lui prend environ quatre jours par mois. Le tableau de fréquentation est envoyé au comité de direction vers le 20 du mois suivant.
- **Trois défauts** relevés en 2026 :
  1. *Des doublons* : dans les cinq cinémas rachetés, un billet acheté sur le site ou l'application, puis retiré en caisse, est enregistré une seconde fois par la billetterie ; il figure aussi dans le fichier de l'agence. Environ 30 000 billets ont été comptés deux fois en 2026.
  2. *Des invitations et des annulations comptées différemment* : onze cinémas comptent les invitations, environ 4 % des entrées, comme des entrées, sept ne les comptent pas ; les billets annulés et remboursés sont déduits par les cinémas historiques, mais pas par les cinémas rachetés.
  3. *Des films et des séances codés différemment* : chaque logiciel a ses propres codes de films ; un même film apparaît sous plusieurs titres (titre seul, titre suivi de « VF » ou de « VOST », titre abrégé) ; deux logiciels enregistrent l'heure des séances en texte libre (« 14h », « 14:00 », « AM »). M. GALLORET recode à la main environ 3 000 lignes chaque mois.
- **Autre limite** : la capacité des salles vient d'une liste établie en 2019, qui n'a pas été mise à jour après la rénovation de neuf salles.

**B. Taux d'occupation des séances de 2026 par créneau et par type de jour**

Le taux d'occupation rapporte les fauteuils occupés aux fauteuils offerts. Chiffres arrondis ; les parts et les taux sont donnés, aucun calcul n'est nécessaire. Chaque case donne le taux d'occupation, puis, entre parenthèses, la part de cette case dans l'ensemble des séances de 2026. Taux d'occupation de l'ensemble du réseau en 2026 : **18 %**.

| Créneau | Semaine (lundi, mardi, jeudi, vendredi) | Mercredi | Week-end | Ensemble |
|---|---|---|---|---|
| Matin (10 h – 13 h) | 3 % (6 %) | 16 % (2 %) | 20 % (4 %) | 11 % (12 %) |
| Après-midi (13 h – 18 h) | 10 % (24 %) | 24 % (6 %) | 30 % (13 %) | 18 % (43 %) |
| Début de soirée (18 h – 21 h) | 18 % (15 %) | 28 % (3 %) | 38 % (7 %) | 25 % (25 %) |
| Fin de soirée (21 h – minuit) | 9 % (11 %) | 16 % (3 %) | 24 % (6 %) | 15 % (20 %) |
| **Ensemble** | **11 % (56 %)** | **22 % (14 %)** | **29 % (30 %)** | **18 % (100 %)** |

Pendant les vacances scolaires, le taux d'occupation des matins de semaine atteint environ 6 %, contre 2 % hors vacances. Les séances du matin du mercredi et du week-end projettent surtout des films pour enfants.

**C. Taux d'occupation par format et par type de film (chiffres arrondis)**

| Format | Part des séances | Part des spectateurs | Taux d'occupation |
|---|---|---|---|
| Standard (138 salles) | 92 % | 81 % | 16 % |
| Premium (12 salles) | 8 % | 19 % | 43 % ; 85 % le samedi en début de soirée |

| Type de film | Part des séances | Part des spectateurs | Taux d'occupation |
|---|---|---|---|
| Grand film populaire | 40 % | 55 % | 25 % |
| Film d'auteur | 33 % | 16 % | 9 % |
| Film pour enfants | 25 % | 22 % | 16 % ; 30 % le mercredi et le week-end, 6 % en semaine hors vacances scolaires |
| Événement (avant-première, retransmission d'opéra, de concert ou de match) | 2 % | 6 % | 55 % |

Les événements sont décidés cinéma par cinéma ; en 2026, onze cinémas en ont organisé, sept aucun.

**D. Part des billets vendus par canal en 2026**

| Canal | Caisse | Site web | Application | Bornes | Total |
|---|---|---|---|---|---|
| Part des billets | 65 % | 15 % | 10 % | 10 % | 100 % |

Les billets vendus par SORTÉLIA et TICKORAL, ressaisis en caisse, sont comptés dans la caisse. Pour les séances du samedi soir, la part des billets vendus en ligne ou sur borne atteint 50 %.

**E. La position du directeur général délégué (comité de direction du 9 novembre 2027)**

M. Régis CALMONDE : « Les séances du matin sont vides. Il faut les supprimer dans les dix-huit cinémas dès janvier : nous économiserons du personnel et de l'énergie. »

### ANNEXE 2.4 – Les données des abonnés (note de Mme Laetitia BRONVILLE, directrice du marketing et de la relation avec les spectateurs, novembre 2027)

**A. Ce que nous savons de nos abonnés**

- **Les abonnés** : 38 000 abonnés à « ALVERDAN Illimité » à la fin de 2026, suivis dans quatre fichiers, un par logiciel de billetterie.
- **À l'adhésion**, nous recueillons : nom, prénom, date de naissance, adresse postale, adresse électronique, téléphone, photo (imprimée sur la carte), coordonnées bancaires pour le prélèvement mensuel ; un questionnaire facultatif demande aussi le nombre et l'âge des enfants, la profession et les genres de films préférés.
- **À chaque passage**, la billetterie enregistre le film, le cinéma, la date et l'heure de la séance ; depuis 2025, la remise de 10 % en confiserie s'obtient en présentant la carte, et les achats correspondants sont copiés chaque mois dans le fichier des abonnés.
- **La conservation** : rien n'est jamais supprimé. Les fichiers contiennent aussi environ 25 000 anciens abonnés, dont certains ont résilié en 2012, avec leurs coordonnées bancaires et leur historique.
- **Les copies** : chaque mois, l'ensemble des fichiers, historiques compris, est copié dans un outil d'envoi de courriels en ligne, souscrit par mon service en 2024 sans passer par la DSI, alors qu'il ne sert qu'à envoyer la lettre mensuelle, la même pour tous. Trois directeurs de cinéma exportent en outre la liste de leurs abonnés dans un tableur pour leurs invitations locales.
- **Les désinscriptions** : un abonné qui se désinscrit de la lettre dans l'outil d'envoi est réinscrit à la copie suivante, car la désinscription n'est pas reportée dans les billetteries ; nous avons reçu 40 réclamations en 2027.
- **La responsabilité** : personne n'est désigné comme responsable de ces données ; le registre des traitements tenu par la DSI date de 2019 et ne mentionne ni l'outil d'envoi ni la confiserie.
- **L'usage** : nous n'exploitons pas les historiques ; nous ne savons pas proposer à un abonné un film qui lui corresponde.

**B. Deux propositions reçues en octobre 2027**

- **MORLAVINE Films**, distributeur, propose d'acheter chaque mois les profils des abonnés (âge, ville, films vus, horaires de venue, adresse électronique) pour cibler ses campagnes de lancement sur les réseaux sociaux : 2 € par abonné et par an, soit 76 k€ par an.
- **AUDIVANE Médias**, régie publicitaire, propose d'insérer dans l'application de réservation un module qui suit les écrans consultés et les films réservés par chaque utilisateur, rapproche ces données de l'historique des abonnés et affiche des publicités ciblées pour des annonceurs (restaurants, automobiles, opérateurs de téléphonie). Les données recueillies par le module seraient conservées par la régie. Elle garantit 150 k€ par an, puis la moitié des recettes au-delà.

**C. Les positions**

- **Mme BRONVILLE** : « Nos abonnés sont notre meilleur atout face aux plateformes de vidéo à la demande. Avant de vendre quoi que ce soit, je voudrais m'en servir pour leur proposer les bons films. »
- **M. Hervé MAUGENDRE, directeur administratif et financier** : « 76 k€ d'un côté, au moins 150 k€ de l'autre : ce sont des recettes sans dépense. »

### ANNEXE 2.5 – Les bornes de vente automatiques (note de M. Bastien GALLORET, contrôleur de gestion, octobre 2027)

**A. Le parc et les coûts suivis**

Quarante bornes, achetées en 2023, sont installées dans dix cinémas, quatre par cinéma : huit cinémas historiques et deux cinémas rachetés. Ces dix cinémas accueillent environ 60 % des spectateurs du réseau. En 2026, les bornes ont vendu environ 620 000 billets, soit 10 % des billets du réseau et environ un sixième des billets dans les cinémas équipés. Les ventes par borne vont d'environ 5 000 billets par an dans le cinéma le moins fréquenté à environ 30 000 à Varendol.

Coûts annuels suivis, en milliers d'euros (sommes rondes) :

| Poste | Contenu | Montant annuel |
|---|---|---|
| Achat | 40 bornes à 10 k€, soit 400 k€, pour une durée d'usage de cinq ans | 80 k€ |
| Logiciel des bornes | abonnement annuel à l'éditeur du logiciel de vente | 40 k€ |
| Maintenance | contrat avec le fabricant (pièces et interventions) | 30 k€ |
| Consommables et paiement | papier des billets, location et frais des terminaux de paiement | 20 k€ |
| Connexion | liaisons des bornes avec la billetterie et la banque | 10 k€ |
| Support de la DSI | temps de la DSI (installation, mises à jour, dépannage à distance) | 20 k€ |
| **Total** | | **200 k€** |

**B. Ce qui ne figure nulle part**

- Les agents d'accueil aident les spectateurs qui n'y arrivent pas aux bornes, surtout les soirs d'affluence : les directeurs de cinéma estiment ce temps à environ 2 000 heures par an pour les dix cinémas, soit environ 30 k€.
- En 2026, les bornes ont connu 150 pannes, dont une sur trois un mercredi, un vendredi ou un samedi soir. Pendant une panne, les files se reportent sur les caisses : les directeurs ouvrent alors une caisse de plus, soit environ 10 k€ de temps de caissiers sur l'année. Certains spectateurs renoncent et repartent ; personne ne sait combien.
- Les projectionnistes-techniciens redémarrent souvent eux-mêmes une borne bloquée ; ce temps n'est pas compté.

**C. Le suivi des dépenses du système d'information**

- Toutes les dépenses du système d'information, 2,3 M€ en 2026, sont suivies au siège dans un seul budget, géré par la DSI et présenté par nature (matériel, logiciels, prestations, personnel de la DSI, télécommunications). Aucune dépense n'est imputée aux cinémas : un directeur de cinéma ne sait pas ce que coûtent les bornes, les caisses ou les postes de son cinéma.
- Le directeur général délégué propose d'équiper les huit autres cinémas (cinq historiques et trois rachetés, plus petits) de 32 bornes, quatre par cinéma, soit un achat de 320 k€.

**D. Les positions**

- **M. Julien PORVELLEC, directeur d'un cinéma historique** : « Les bornes ne coûtent rien à mon cinéma. J'en voudrais deux de plus. »
- **M. Hervé MAUGENDRE, directeur administratif et financier** : « Le comité stratégique me demande ce que coûte un billet vendu selon le canal. Je ne sais pas répondre. »
- **M. Franck LESTOURNEL, responsable de la DSI** : « Si l'on impute les coûts du système d'information aux cinémas, je passerai mon temps à justifier des factures internes. »

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Interopérabilité | notions de cours | capacité de systèmes différents à échanger des données et à les utiliser sans ressaisie ; elle se joue sur plusieurs plans : technique (une interface de programmation, ou API, permet à une application d'interroger une autre application ou de lui transmettre des données), syntaxique (un format commun, de préférence ouvert, c'est-à-dire dont la spécification est publique et utilisable sans dépendre d'un éditeur), sémantique (les mêmes données ont le même sens pour tous) et organisationnel (responsabilités, fréquence, traitement des écarts) |
| Chaîne de traitement et analyse des données | notions de cours | collecte, nettoyage (doublons, valeurs manquantes, incohérences), structuration (par exemple dans un entrepôt de données organisé en faits et en dimensions), analyse, restitution ; une moyenne peut masquer des écarts entre sous-groupes ; une corrélation n'est pas une causalité |
| Cycle de vie des données | notions de cours | création, stockage, usage, archivage, suppression ; pour chaque donnée, une durée de conservation et un sort final |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées ; lorsqu'un traitement repose sur le consentement de la personne, celui-ci est libre, spécifique, éclairé et univoque, et il peut être retiré à tout moment ; une personne peut s'opposer à tout moment à l'utilisation de ses données à des fins de prospection ; aucune analyse juridique n'est attendue |
| Valeur et monétisation des données | notions de cours | une donnée a une valeur d'usage (ce qu'elle permet de décider ou de produire) et une valeur d'échange (ce qu'un tiers serait prêt à donner pour l'obtenir) ; la monétisation est directe (vente, location ou mise à disposition contre rémunération) ou indirecte (meilleures décisions, nouveaux services) ; elle s'apprécie au regard du modèle économique, de l'éthique et de la confiance des personnes |
| Contrôle de gestion du système d'information | notions de cours | coût complet : coûts directs, coûts indirects et coûts cachés (temps des utilisateurs, indisponibilités, travail reporté sur d'autres équipes) ; centre de responsabilité : centre de coûts (son responsable répond des coûts qu'il maîtrise), centre de profit (son responsable répond de ses recettes et de ses coûts) ; imputation ou refacturation interne des coûts du système d'information aux entités qui les consomment, au moyen d'inducteurs (nombre de postes, de billets vendus, de demandes de support) |

### Travail à faire

« Écrans 2030 » veut retrouver 7 millions de spectateurs et vendre 60 % des billets en ligne ou sur borne. Or la programmation décide sans connaître l'occupation de ses salles, les déclarations aux distributeurs et les ventes des plateformes sont ressaisies à la main, la fréquentation est consolidée dans un tableur, les données des abonnés sont conservées sans limite et convoitées par des partenaires, et personne ne sait ce que coûtent les bornes. Mme ALVERDAN vous demande de modéliser les données des séances et des ventes, d'organiser les échanges avec les distributeurs et les plateformes, d'analyser l'occupation des salles, d'encadrer les données des abonnés et leur valorisation, puis de rendre lisibles les coûts de la vente sur borne. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Les séances et les ventes (2,5 points)**

a) À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des séances et des ventes, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez.

b) Montrez comment ce modèle permet de répondre au besoin de Mme MARCASSOL, puis indiquez une condition pour que le taux d'occupation obtenu soit fiable. Aucune requête n'est attendue.

**2.2 – Les échanges avec les distributeurs et les plateformes (1,5 point)**

Après avoir défini l'interopérabilité, analysez, à partir de l'annexe 2.2, trois défauts des échanges avec les distributeurs et les plateformes de réservation, en rattachant chacun à un plan de l'interopérabilité, puis proposez une solution d'interopérabilité pour chacun des deux types de partenaires : interface, format, fréquence et organisation. Le fonctionnement technique des échanges n'est pas à détailler, et aucune réglementation des déclarations d'entrées n'est à mobiliser.

**2.3 – L'occupation des salles (4 points)**

a) Décrivez, à partir de l'annexe 2.3 A, la chaîne de traitement des données de fréquentation qui devrait remplacer la consolidation mensuelle, de la collecte à la restitution, puis proposez une règle de nettoyage pour chacun de trois défauts que vous relevez.

b) Formulez, à partir des tableaux de l'annexe 2.3, trois constats sur l'occupation, chacun tiré du croisement d'au moins deux informations et relié à une décision de programmation, puis appréciez l'affirmation de M. CALMONDE. Aucun calcul statistique n'est attendu.

c) Indiquez la représentation visuelle la plus adaptée pour montrer au comité de direction où se trouvent les fauteuils vides, et formulez en cinq lignes au plus le diagnostic que vous lui présenteriez.

**2.4 – Les données des abonnés (2 points)**

a) Décrivez, à partir de l'annexe 2.4, le cycle de vie des données des abonnés, de la collecte à la suppression, et relevez trois manquements aux principes du RGPD rappelés dans l'annexe 2.6.

b) Appréciez les deux propositions reçues au regard de la valeur de ces données pour CINÉMAS ALVERDAN, de l'éthique et de la confiance des abonnés, puis indiquez pour chacune votre réponse et les conditions qui la rendraient acceptable. Aucune analyse juridique et aucun calcul de valeur ne sont attendus.

**2.5 – Le coût des bornes et le contrôle de gestion du système d'information (3 points)**

a) Présentez, à partir de l'annexe 2.5, le coût complet annuel des quarante bornes, en distinguant les coûts suivis et les coûts cachés, puis indiquez ce qu'il faut prendre en compte avant d'équiper les huit autres cinémas et donnez votre avis sur ce projet. Aucun calcul actualisé et aucun chiffrage du projet ne sont attendus.

b) Proposez les principes d'un contrôle de gestion du système d'information pour le réseau : les centres de responsabilité, l'imputation des coûts du système d'information entre le siège et les cinémas, avec ses inducteurs, et l'intérêt de cette imputation, en répondant à M. LESTOURNEL. Proposez enfin un indicateur du coût de la vente sur borne, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts et aucune écriture ne sont attendues.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DES CINÉMAS (13 points)

### ANNEXE 3.1 – La projection numérique (demande du comité stratégique et constats de Mme Corinne LOUVENOT, responsable de l'audit interne, novembre 2027)

**A. La demande du comité stratégique (séance du 28 septembre 2027)**

« La projection est le cœur de notre métier : une séance qui ne démarre pas, ce sont des spectateurs remboursés et une soirée gâchée. Le comité veut savoir si la projection numérique fonctionne aussi bien qu'elle le devrait, si elle respecte nos propres règles, nos contrats et les demandes des distributeurs, et qui en répond. Il demande au service d'audit interne une mission sur la projection numérique des dix-huit cinémas, et attend, à sa séance du 13 décembre 2027, une note de synthèse sur les premiers constats et sur la suite de la mission. »

**B. La mission**

- **Équipe** : Mme LOUVENOT, rattachée à la présidente, et deux auditeurs internes venus de la comptabilité et du contrôle de gestion ; aucun d'eux n'est spécialiste de la projection.
- **Calendrier** : prise de connaissance en octobre et novembre 2027 (entretiens au siège, visites de six cinémas) ; travaux dans les cinémas de janvier à mars 2028 ; rapport au comité stratégique en avril 2028.

**C. Les constats de la prise de connaissance**

- **Le parc** : 150 serveurs de projection, un par salle, et leurs projecteurs ; 60 serveurs ont été installés entre 2012 et 2016, 70 entre 2017 et 2021 et 20 depuis 2022. Ils viennent de trois fabricants et fonctionnent avec sept versions différentes de logiciel. Aucune liste à jour des serveurs, de leurs versions et de leurs dates d'installation n'existe au siège. Chaque directeur de cinéma décide lui-même du remplacement d'un serveur ; deux serveurs ont été achetés en 2026 sans que le siège en soit informé.
- **Les films et les clés de diffusion** : les fichiers des films sont reçus des distributeurs par téléchargement (environ 70 %) ou sur un disque livré au cinéma (environ 30 %), puis chargés par le projectionniste-technicien. Chaque film ne peut être projeté qu'avec une clé de diffusion, un fichier propre à un serveur et valable pour une période donnée, que le distributeur envoie par courriel à l'adresse du cinéma. Les distributeurs demandent que les disques leur soient renvoyés ou effacés à la fin de l'exploitation du film ; dans quatre des six cinémas visités, des disques de films sortis depuis plus de six mois étaient rangés en cabine.
- **La maintenance** : les 115 serveurs des treize cinémas historiques sont entretenus depuis 2019 par SCÉNOVALD Maintenance, pour environ 150 k€ en 2026. Le contrat ne fixe ni délai d'intervention ni indicateur ; le prestataire n'envoie aucun rapport, et ses factures sont payées sur le seul visa du directeur de cinéma. Dans les cinq cinémas rachetés, les 35 serveurs sont dépannés au cas par cas, pour environ 30 k€ en 2026. Le délai moyen entre l'appel d'un cinéma et l'arrivée d'un technicien a été d'environ 30 heures en 2026.
- **Les mises à jour et les mots de passe** : les logiciels des serveurs sont mis à jour par le prestataire « lors de ses passages », sans suivi ; 45 serveurs n'ont reçu aucune mise à jour depuis plus de trois ans. Sur 30 serveurs examinés dans les six cinémas visités, 10 s'ouvrent encore avec le mot de passe d'origine du fabricant.
- **Les séances annulées** : en 2026, 300 séances ont été annulées sur environ 250 000, soit un peu plus d'une pour mille : 120 faute de clé de diffusion valide et 180 après une panne d'un serveur ou d'un projecteur. Environ 7 500 spectateurs ont été remboursés ou replacés dans une autre salle ; 40 de ces séances étaient programmées un mercredi de sortie ou un samedi soir. Dans 80 des 120 cas, la clé était arrivée à temps dans la boîte de courriel du cinéma, mais elle n'avait pas été chargée sur le serveur.
- **Les responsabilités** : aucun responsable de la projection n'est désigné au siège. Le responsable de la DSI estime que « la projection relève de l'exploitation » ; le directeur général délégué, qu'« un serveur, c'est de l'informatique ». Aucune règle écrite ne porte sur la projection, en dehors des procédures propres à chaque cinéma.

### ANNEXE 3.2 – Le premier samedi d'un grand film (récit établi par la direction du numérique et des données et note de M. Hervé MAUGENDRE, directeur administratif et financier, novembre 2027)

**A. Le samedi 23 octobre 2027**

- **Le contexte** : la suite très attendue d'un grand film d'animation familial est sortie le mercredi 20 octobre 2027. Pour le samedi 23 octobre, le réseau attendait environ 60 000 spectateurs, trois à quatre fois un jour moyen ; à 14 h, 25 000 billets avaient déjà été vendus en ligne pour la journée.
- **La panne** : de 14 h à 18 h, le site et l'application de réservation ont été indisponibles. Le trafic a atteint environ dix fois celui d'un samedi ordinaire ; le site est hébergé sur un seul serveur loué par l'agence PIXONDRE, qui l'a développé et qui n'intervient que du lundi au vendredi, de 9 h à 18 h. Son dirigeant a été joint à 16 h 30, sur son téléphone personnel ; le site a été rétabli à 18 h. Le site et l'application étant reliés aux quatre logiciels de billetterie, les dix-huit cinémas ont été touchés.
- **Dans les cinémas** : les spectateurs qui n'ont pas pu acheter en ligne sont venus aux caisses ; à Varendol et dans six autres cinémas, l'attente a dépassé une heure, et des familles sont reparties sans billet. Les places mises dans un panier en ligne au moment de la panne sont restées bloquées dans les billetteries : 35 séances étaient affichées complètes aux caisses alors qu'environ la moitié de leurs fauteuils sont restés vides. Les spectateurs qui avaient acheté en ligne ne pouvaient plus afficher leur billet dans l'application : les équipes les ont laissés entrer sur présentation d'une capture d'écran ou d'un courriel, sans contrôle possible.
- **Les paiements** : environ 500 paiements en ligne ont été débités sans qu'aucun billet soit émis ; ils ont été remboursés en trois semaines, pour environ 15 k€. Environ 200 places ont été vendues deux fois : en ligne avant la panne, puis en caisse pendant la panne.
- **Les spectateurs** : 2 000 invitations ont été offertes aux spectateurs qui se sont plaints ; la note moyenne de l'application sur les magasins d'applications est passée de 4,3 à 2,6 sur 5 en une semaine ; la panne a eu un écho dans la presse régionale.

**B. La note de M. MAUGENDRE**

| Élément (samedi 23 octobre 2027) | Montant estimé |
|---|---|
| Recettes de billetterie attendues | 520 k€ |
| Recettes de billetterie réalisées | 420 k€ |
| Recettes de billetterie perdues, dont environ la moitié serait revenue aux distributeurs | 100 k€ |
| Recettes de confiserie perdues | 30 k€ |
| Invitations offertes (2 000 places, au plein tarif) | 20 k€ |
| Renforts et heures supplémentaires des équipes | 10 k€ |
| Paiements débités sans billet, remboursés | 15 k€ |

« Pendant deux semaines, deux personnes de la comptabilité ont rapproché à la main les paiements reçus par notre prestataire de paiement, les ventes enregistrées par le site et celles des quatre billetteries. La clôture des comptes d'octobre a pris une semaine de retard, et environ 5 k€ d'écarts restent inexpliqués à la fin de novembre. Aucune analyse d'impact n'a jamais été réalisée : nous ne savons pas quelles activités sont critiques, ce que coûte une heure sans vente en ligne un samedi, ni combien de temps nous pouvons tenir. Or, à partir de 2028, la billetterie unique GUICHÈNE concentrera toutes les ventes des dix-huit cinémas, en caisse, sur borne, sur le site et sur l'application : une panne comme celle du 23 octobre arrêterait toutes les ventes du réseau, en dehors d'un mode de secours limité des caisses. Et "Écrans 2030" vise 60 % des billets vendus en ligne ou sur borne. »

### ANNEXE 3.3 – La sécurité dans les cinémas (note de Mme Morgane TALUREC, responsable de la sécurité des systèmes d'information, novembre 2027)

**A. Les constats**

Mme TALUREC est responsable de la sécurité des systèmes d'information (RSSI) depuis mars 2027 ; rattachée au responsable de la DSI, elle travaille seule et consacre environ la moitié de son temps au support.

- **Un seul réseau par cinéma** : dans chaque cinéma, les caisses, les terminaux de paiement, les bornes là où il y en a, le serveur de billetterie, les serveurs de projection, les enregistreurs de vidéoprotection, les écrans d'affichage dynamique, les postes des bureaux et le Wi-Fi des spectateurs sont reliés au même réseau ; depuis n'importe quel équipement, on peut en joindre un autre. Le mot de passe du Wi-Fi des spectateurs est affiché dans le hall ; il n'a pas changé depuis 2022. Un samedi de juillet 2027, dans un cinéma racheté, un appareil connecté à ce Wi-Fi a tenté pendant trois heures de se connecter aux caisses, aux enregistreurs de vidéoprotection et aux serveurs de projection ; personne n'a pu dire s'il avait atteint des données.
- **Des comptes partagés aux caisses** : dans la moitié des cinémas, les caissiers d'une même équipe se partagent un identifiant. En 2026, les annulations de billets payés en espèces ont atteint 40 k€ ; un tiers n'ont aucun motif, et aucune ne peut être attribuée à une personne.
- **La fraude au paiement sur le site** : de janvier à octobre 2027, environ 3 000 tentatives de paiement ont été faites sur le site avec des numéros de cartes bancaires volés ; 400 ont abouti. Les paiements contestés par les titulaires des cartes ont été repris par le prestataire de paiement, pour environ 5 k€ ; en septembre, celui-ci a prévenu qu'il augmenterait ses frais si la part des paiements contestés ne baissait pas.
- **Les robots** : pour chacune des 40 avant-premières de 2027 en présence de l'équipe du film, des programmes automatiques ont acheté des dizaines de billets en quelques secondes ; ces billets ont été revendus trois à quatre fois leur prix sur des sites de revente. Des copies d'un même billet électronique ont été présentées à l'entrée par plusieurs personnes : 600 spectateurs ont été refoulés en 2027. Un compte de spectateur se crée sur le site avec une adresse électronique et un mot de passe d'au moins six caractères.
- **L'accès à distance du prestataire de projection** : SCÉNOVALD Maintenance se connecte à distance aux 115 serveurs de projection des cinémas historiques par un logiciel de prise en main installé en permanence, avec un même compte et un même mot de passe pour tous les serveurs, connus de ses huit techniciens. Aucune trace des connexions n'est conservée ; la DSI ne sait pas quand le prestataire se connecte. En 2026, un exploitant de cinémas de l'Est a vu les serveurs de projection de ses quatre cinémas bloqués pendant tout un week-end, après le vol du mot de passe de son prestataire de maintenance.
- **La vidéoprotection** : les caméras filment les halls, les entrées des salles et les sorties. Les enregistreurs s'ouvrent depuis n'importe quel poste du cinéma avec l'identifiant d'origine ; les images sont conservées jusqu'à ce que le disque soit plein, soit environ 60 jours. En 2027, un directeur de cinéma a remis à un spectateur qui le demandait la copie d'une séquence où apparaissaient d'autres spectateurs.
- **Les règles** : aucune politique de sécurité du système d'information n'a été approuvée par la direction. Seules existent des règles d'accès écrites par la DSI en 2023 pour les cinémas historiques, appliquées de façon inégale ; les cinq cinémas rachetés n'ont aucune règle écrite.

**B. L'échelle d'évaluation des risques proposée par la RSSI**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | faible : jamais survenu dans le réseau ni chez un autre exploitant connu | limitée : gêne pour les spectateurs ou les équipes, sans perte de recettes ni atteinte à des données |
| 2 | moyenne : survenu chez un autre exploitant, ou dans le réseau il y a plus de deux ans, ou dont une partie des causes seulement est présente dans le réseau | sérieuse : ventes ou séances interrompues dans un cinéma, pertes de quelques milliers d'euros, données personnelles exposées en petit nombre, confiance d'un partenaire entamée |
| 3 | forte : survenu dans le réseau depuis moins de deux ans, ou dont toutes les causes sont présentes dans le réseau | grave : ventes ou séances interrompues dans plusieurs cinémas, pertes de plus de 50 k€, données de paiement ou de nombreux spectateurs divulguées |

La criticité est le produit de la probabilité et de la gravité, de 1 à 9 : 6 ou plus, risque prioritaire ; 3 ou 4, risque à traiter ; 1 ou 2, risque à surveiller.

### ANNEXE 3.4 – Un numérique plus responsable (note de M. Pascal DUVERNOIS, directeur du patrimoine et des travaux, et courrier de l'association CLAIRSÉANCE, octobre et novembre 2027)

**A. La note de M. DUVERNOIS**

*L'électricité des dix-huit cinémas en 2026 : environ 20 000 MWh* (répartition estimée par le bureau d'études qui a réalisé l'audit énergétique de 2026 ; aucun sous-compteur ne mesure les usages)

| Usage | Part |
|---|---|
| Chauffage, ventilation et climatisation | 50 % |
| Projection (projecteurs et serveurs de projection) | 20 % |
| Éclairage | 15 % |
| Autres équipements numériques (écrans d'affichage dynamique, caisses, bornes, serveurs de billetterie, réseau, postes, vidéoprotection), environ 1 600 MWh | 8 % |
| Confiserie et divers | 7 % |

- **Les écrans d'affichage dynamique** : 200 écrans, dans les halls, les couloirs et sur les façades, sont allumés tous les jours de 9 h à 1 h, alors que les cinémas accueillent le public de 10 h à minuit ; ceux des couloirs diffusent des bandes-annonces même quand aucune séance ne commence. Ils consomment environ 300 MWh par an. Le service du marketing envisage d'installer en 2028 trente écrans géants supplémentaires sur les façades, allumés jusqu'à 1 h, pour la publicité.
- **La projection** : les serveurs de projection et les projecteurs restent en veille toutes les nuits et, dans la journée, dans les salles sans séance : environ 250 MWh par an.
- **Les terminaux** : les 400 terminaux de caisse et postes de travail sont renouvelés tous les trois ans, par lots, quel que soit leur état ; les anciens sont repris par le fournisseur des nouveaux, sans que l'on sache ce qu'ils deviennent.
- **Le chauffage et la climatisation** fonctionnent selon un horaire fixe, de 9 h à 1 h, dans toutes les salles, qu'une séance y soit programmée ou non. Les équipements de gestion technique des bâtiments pourraient suivre la programmation des séances, mais ils ne reçoivent aucune donnée de la billetterie.
- **Le suivi** : aucun indicateur de l'impact environnemental du système d'information n'existe. « Écrans 2030 » prévoit de réduire de 20 % l'énergie consommée par les cinémas d'ici 2030, par rapport à 2026.

**B. Le courrier de l'association CLAIRSÉANCE (association de spectateurs, fictive, environ 1 200 adhérents dans les villes où sont implantés les cinémas)**

« Madame la Présidente,

Nos adhérents aiment vos cinémas, mais ils s'y sentent de moins en moins bienvenus.

- L'application et les bornes sont difficiles à utiliser pour les personnes malvoyantes ou âgées : textes petits et peu contrastés, application qui ne fonctionne pas avec la lecture vocale des téléphones, huit écrans successifs pour acheter un billet ; les bornes sont placées trop haut pour une personne en fauteuil roulant. À Varendol, une seule caisse est désormais ouverte le matin.
- Les spectateurs sans téléphone sont désavantagés : les billets des avant-premières ne sont vendus qu'en ligne, et le billet acheté en ligne coûte 1 € de moins qu'en caisse.
- Nous avons lu que votre société envisage, comme d'autres réseaux, de faire varier le prix des places selon la demande, par un outil automatique. Nous craignons que les séances les plus demandées, le samedi soir ou le jour d'une sortie, deviennent plus chères pour les familles, et que personne ne sache comment le prix est fixé.

Notre courrier de mars 2027 sur les mêmes sujets est resté sans réponse. »

*Commentaire de Mme Hélène ALVERDAN, en vous transmettant ce courrier* : « Personne n'a répondu, parce qu'aucune instance de la société ne traite ces sujets. Je voudrais que ce soit le cas en 2028. »

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité. | En vigueur |
| Gouvernance du système d'information | COBIT 2019, publié par l'ISACA | Référentiel de gouvernance et de management de l'information et des technologies : 40 objectifs répartis en cinq domaines (évaluer, diriger et surveiller ; aligner, planifier et organiser ; construire, acquérir et mettre en œuvre ; délivrer, servir et soutenir ; surveiller, évaluer et apprécier). | En vigueur |
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles, comme les images de vidéoprotection, sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données est une faille de sécurité qui entraîne, de façon accidentelle ou illicite, la destruction, la perte, l'altération ou la divulgation non autorisée de données personnelles, ou l'accès non autorisé à ces données ; le responsable du traitement consigne toute violation dans un registre et la notifie à l'autorité de contrôle dans les meilleurs délais et, si possible, 72 heures au plus tard, sauf si elle ne présente pas de risque pour les personnes ; il en informe les personnes concernées si le risque est élevé. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

« Écrans 2030 » demande au système d'information de vendre davantage en ligne, de sécuriser les ventes et les paiements et de réduire de 20 % l'énergie consommée par les cinémas. Or la projection numérique n'a pas de responsable, la panne du site un samedi d'affluence a coûté cher sans que personne ait mesuré ce risque, le même réseau relie dans chaque cinéma les caisses, la projection et le Wi-Fi des spectateurs, et aucune instance ne traite de l'accessibilité, de l'éthique ni de l'impact environnemental du numérique. Mme ALVERDAN vous demande de préparer l'audit de la projection numérique, d'analyser l'impact de la panne du 23 octobre, de proposer la politique de cybersécurité et l'architecture de confiance des cinémas, puis une gouvernance du système d'information orientée RSE et ses indicateurs. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – L'audit de la projection numérique (2 points)**

a) Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, les objectifs, le périmètre et la démarche de la mission d'audit de la projection numérique, en précisant ce qu'elle examinera au titre de la performance, de la conformité et de la gouvernance.

b) Établissez, à partir des constats de l'annexe 3.1, le diagnostic de trois constats prioritaires (constat, risque, recommandation, priorité, échéance), puis rédigez la note de synthèse attendue par le comité stratégique (15 lignes au maximum). Aucune norme technique de la projection n'est à citer ; aucune écriture, aucune règle comptable, aucun audit légal.

**3.2 – La panne du 23 octobre 2027 et les référentiels de maîtrise des risques (3,5 points)**

a) Après avoir défini l'analyse d'impact sur l'activité, analysez, à partir de l'annexe 3.2, l'impact de la panne du 23 octobre 2027 sur les processus, sur la continuité de service et sur les états financiers (recettes, remboursements, fiabilité des comptes), puis indiquez ce que la billetterie unique change à cet impact. Aucune écriture n'est attendue, et aucun plan de continuité détaillé ni aucune durée maximale d'interruption n'est à chiffrer.

b) Indiquez trois référentiels qui peuvent guider la maîtrise de ces risques, en précisant la nature de chacun (norme, référentiel de bonnes pratiques ou texte réglementaire) et ce qu'il apporterait à CINÉMAS ALVERDAN, en principe. Aucune démarche de certification n'est à décrire.

**3.3 – La politique de cybersécurité et l'architecture de confiance des cinémas (4 points)**

a) Évaluez, à partir de l'annexe 3.3 et de son échelle, trois risques de sécurité des cinémas, formulés chacun comme un événement redouté, puis déduisez-en, après avoir défini la politique de sécurité du système d'information, quatre principes d'une politique de cybersécurité pour CINÉMAS ALVERDAN, chacun justifié par un risque ou un constat.

b) Proposez l'architecture de confiance d'un cinéma du réseau, en précisant les zones du réseau et les échanges autorisés entre elles, l'authentification des personnes (caissiers, prestataires, administrateurs, spectateurs) et ce qui doit être chiffré. Aucun paramétrage d'équipement ni aucune expertise des réseaux n'est attendu, et aucun produit du marché n'est à nommer.

**3.4 – Une gouvernance du système d'information orientée RSE et ses indicateurs (3,5 points)**

a) Proposez, à partir de l'annexe 3.4, une gouvernance du système d'information orientée RSE pour CINÉMAS ALVERDAN : l'instance (composition, rattachement, missions), puis vos propositions en matière d'inclusion et d'accessibilité, d'éthique de la tarification dynamique et de sobriété numérique, chacune appuyée sur un fait de l'annexe. L'intérêt économique de la tarification dynamique n'est pas à traiter.

b) Proposez quatre indicateurs de l'impact environnemental du système d'information des cinémas, dont au moins un sur l'énergie et un sur la durée de vie ou la fin de vie des équipements ; précisez pour chacun sa formule, sa source, sa fréquence, sa cible et son axe, et sa valeur de départ quand l'annexe la donne. Aucun calcul d'empreinte n'est attendu.
