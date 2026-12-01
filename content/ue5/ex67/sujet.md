# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 67

**DOSSIER 1 – CONSTRUIRE LE SCHÉMA DIRECTEUR ET CONDUIRE LE PROJET DE PLATEFORME DE RÉSERVATION ET D'EMBARQUEMENT (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 23, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en décembre 2027. ALCYRANE Traversées est une société anonyme familiale, créée en 1958 à Port-Salvert, port fictif de la côte atlantique, et détenue par les trois branches de la famille LANDREVIC. Elle relie le continent à trois îles, Quérel, Sablonne et Morlenne, avec neuf navires : quatre transbordeurs pour les passagers et les véhicules, trois vedettes rapides et deux caboteurs de fret. Depuis 2022, elle dessert Quérel et Sablonne toute l'année dans le cadre d'une délégation de service public du Département, conclue jusqu'en 2031 ; la ligne de Morlenne, ouverte d'avril à septembre, est exploitée à ses risques. En 2026, la compagnie a transporté 1,9 million de passagers, 210 000 véhicules et 140 000 tonnes de fret, pour un chiffre d'affaires de 78 M€. Elle emploie 560 salariés, dont 380 navigants. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Cap 2031 », adopté en juin 2027 par le conseil d'administration, fixe quatre objectifs. Le premier est de préparer le renouvellement de la délégation en 2031 en mesurant la qualité du service : ponctualité, fiabilité des réservations, accueil des habitants des îles. Le deuxième est de mieux remplir les navires hors saison et de fluidifier l'embarquement en été. Le troisième est de réduire de 15 % la consommation de carburant par traversée d'ici 2031. Le quatrième est de sécuriser les navires connectés et les données, et de capitaliser les savoir-faire des équipages, alors que près d'un tiers des officiers mécaniciens partiront à la retraite d'ici 2031. Le système d'information s'est construit par couches depuis 2009 : réservation, embarquement, recettes et maintenance des navires communiquent mal.

Vous êtes directeur (directrice) de l'organisation et des systèmes d'information d'ALCYRANE Traversées depuis septembre 2027, dans un poste créé par le plan. Vous dirigez la direction des systèmes d'information et vous rendez compte à la présidente-directrice générale, Mme Clémence LANDREVIC. Elle vous demande trois travaux : construire le schéma directeur du système d'information et conduire le projet de nouvelle plateforme de réservation et d'embarquement (dossier 1) ; organiser et exploiter les données des traversées, du fret et des navires (dossier 2) ; piloter, auditer et sécuriser le système d'information, à terre comme à bord (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ALCYRANE Traversées et chiffres clés

ALCYRANE Traversées est une société anonyme à conseil d'administration, créée en 1958 par Joseph LANDREVIC et détenue à 100 % par les trois branches de la famille LANDREVIC. Son siège est à Port-Salvert, port fictif de la côte atlantique. Elle relie le continent à trois îles fictives : Quérel (5 200 habitants permanents), Sablonne (1 900 habitants permanents) et Morlenne, inhabitée l'hiver et ouverte aux visiteurs d'avril à septembre. Depuis 2022, les lignes de Quérel et de Sablonne et la ligne entre les deux îles sont exploitées dans le cadre d'une délégation de service public du Département, conclue jusqu'en 2031 : le Département fixe les tarifs des habitants des îles, accordés sur présentation d'une carte de résident, et verse à la compagnie une contribution forfaitaire. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Les lignes, les navires et les ports**

| Élément | Description |
|---|---|
| Lignes | Port-Salvert – Quérel et Port-Salvert – Sablonne, toute l'année (délégation de service public) ; Quérel – Sablonne, ligne entre les îles, toute l'année (délégation de service public) ; Port-Salvert – Morlenne, d'avril à septembre, exploitée aux risques de la compagnie |
| Navires | neuf navires : quatre transbordeurs (passagers et véhicules), trois vedettes rapides (passagers), deux caboteurs de fret |
| Ports | quatre ports d'escale, chacun avec un guichet : Port-Salvert, Quérel, Sablonne, Morlenne |

**La gouvernance**

| Instance | Composition et rôle |
|---|---|
| Conseil d'administration | six membres : quatre membres de la famille LANDREVIC et deux administrateurs indépendants ; il a adopté le plan « Cap 2031 » en juin 2027 |
| Présidente-directrice générale | Mme Clémence LANDREVIC, troisième génération de la famille, en fonction depuis 2019 |
| Comité de direction | la présidente-directrice générale et les directeurs (directrices) de l'armement, de l'exploitation, commercial et marketing, administratif et financier, des ressources humaines, et de l'organisation et des systèmes d'information |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Passagers transportés | 1,9 million, dont près de la moitié de juin à septembre |
| Véhicules transportés | 210 000 |
| Fret transporté | 140 000 tonnes |
| Départs | environ 16 000 par an, sur les quatre lignes |

**Le chiffre d'affaires 2026 (78 M€)**

| Nature | Montant |
|---|---|
| Passagers | 46 M€ |
| Véhicules | 16 M€ |
| Fret | 9 M€ |
| Contribution forfaitaire du Département | 4 M€ |
| Services à bord et divers | 3 M€ |

Le carburant a coûté 15 M€ en 2026, et le résultat est légèrement positif. Les dépenses du système d'information se sont élevées à 2,3 M€.

**L'effectif (560 salariés)**

| Activité | Effectif |
|---|---|
| Navigants | 380, dont 120 saisonniers d'avril à septembre |
| Ports, billetterie et embarquement | 95 |
| Atelier de maintenance à terre | 35 |
| Siège | 50, dont la direction des systèmes d'information (DSI) : 12 personnes |

**Le système d'information en quelques lignes**

- **Réservation et billetterie** : progiciel de 2009, d'un petit éditeur régional, installé sur les serveurs du siège et maintenu en régie par une entreprise de services du numérique (ESN) régionale ; site de réservation de 2016, relié au progiciel par un transfert de nuit ; guichets dans les quatre ports.
- **Embarquement** : billets papier ou à code, lus par des terminaux portables qui fonctionnent sans connexion ; listes de passagers imprimées.
- **À bord** : caisses du bar et des billets vendus à bord des vedettes ; wifi des passagers sur les quatre transbordeurs ; systèmes de bord fournis par les constructeurs (navigation, surveillance des moteurs), dont la DSI n'a pas la charge.
- **Maintenance des navires** : logiciel de gestion de la maintenance assistée par ordinateur (GMAO) ancien, complété par des tableurs.
- **Gestion** : progiciel comptable et de paie ; messagerie et bureautique en ligne ; tableurs pour les rapports au Département.
- **Parc** : 140 postes de travail, 90 terminaux d'embarquement, des bornes et des tablettes, 60 téléphones.
- **Connexion des navires** : réseau mobile près des côtes, intermittente au large.
- **Projet décidé en octobre 2027** : la plateforme ÉTRAVE, plateforme unique de réservation, de billetterie et d'embarquement, service en ligne sur abonnement, paramétrée et intégrée par l'ESN QUINTRELLE Intégration.

**Organigramme simplifié (décembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | conseil d'administration | présidente : Mme Clémence LANDREVIC |
| Conseil d'administration | présidence et direction générale | Mme Clémence LANDREVIC, présidente-directrice générale |
| Présidente-directrice générale | direction de l'armement : navires, équipages, maintenance | M. Patrice LOUVERGNE ; sous son autorité, les capitaines des neuf navires et l'atelier de maintenance à terre |
| | direction de l'exploitation : ports, billetterie, embarquement | Mme Nadège FOURCAILLE ; sous son autorité, les chefs (cheffes) d'escale des quatre ports |
| | direction commerciale et marketing | M. Olivier SAMBREVAL |
| | direction administrative et financière | Mme Corinne BALMONTE |
| | direction des ressources humaines | M. Julien SERRAVAL |
| | direction de l'organisation et des systèmes d'information | vous ; sous votre autorité, la DSI (12 personnes), dirigée par M. Arnaud TESSELIN, responsable de la DSI |

### ANNEXE 1.2 – Six projets pour « Cap 2031 » (note de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027)

**A. Le constat**

- ALCYRANE Traversées n'a jamais eu de schéma directeur du système d'information. Chaque projet a été lancé à la demande d'une direction, qui l'a souvent présenté directement à la présidente-directrice générale : le site de réservation en 2016 pour la direction commerciale, le wifi des transbordeurs en 2024 pour la même direction, les tableurs des rapports au Département pour la direction de l'exploitation.
- Aucune instance n'arbitre entre les demandes : la DSI les traite dans l'ordre d'arrivée, ou dans l'ordre de l'insistance des directions. La direction de l'armement, qui gère les systèmes de bord avec les constructeurs, ne participe à aucune réunion sur le système d'information.
- Aucun indicateur ne mesure l'avancement des projets ni ce qu'ils apportent à la compagnie.
- La DSI compte 12 personnes : le responsable, 4 personnes pour le support des postes et des terminaux, 4 pour les applications, 2 pour les infrastructures et les réseaux, 1 pour les projets. La moitié de son temps va à l'exploitation et au support. Elle peut consacrer aux projets environ 800 jours de travail par an.
- L'expérience montre qu'au-delà de deux grands projets (400 jours de travail ou plus) menés en même temps, accompagnés d'un seul autre projet de moins de 200 jours, les projets se gênent : ce sont les mêmes personnes qui les conduisent.

**B. Les six projets candidats**

Les coûts sont des ordres de grandeur, hors charge de travail de la DSI.

| Projet | Contenu | Direction demandeuse | Durée | Charge de la DSI (jours de travail) | Coût (k€) | Dépendances et remarques |
|---|---|---|---|---|---|---|
| P1 – Plateforme ÉTRAVE | plateforme unique de réservation, de billetterie et d'embarquement, en ligne sur abonnement ; elle remplace le progiciel de 2009 | exploitation ; commerciale et marketing | janvier à juin 2028, puis stabilisation jusqu'en décembre 2028 | 500, dont 350 avant la bascule | décidée en octobre 2027 : non repris ici | à placer dans le calendrier ; mise en service visée avant l'été 2028 (annexe 1.4) |
| P2 – Remplacement de la GMAO | nouveau logiciel de maintenance des navires : plans de maintenance, interventions, pièces détachées, historique par équipement ; fin des tableurs | armement | 18 mois | 400 | 600 | l'éditeur de la GMAO actuelle a annoncé la fin de son support à la fin de 2029 |
| P3 – Capteurs de consommation de carburant et données de navigation | capteurs sur les neuf navires ; données transmises à terre à chaque escale | armement ; administrative et financière | 12 mois, pose pendant les arrêts techniques d'hiver | 150 | 400 | pose avec les constructeurs des systèmes de bord ; aujourd'hui, la consommation n'est connue que par les pleins de chaque navire |
| P4 – Wifi des passagers sur les vedettes | accès à internet pour les passagers des trois vedettes rapides | commerciale et marketing | 6 mois | 40 | 150 | traversées de 20 à 35 minutes ; connexion intermittente au large |
| P5 – Application mobile de billets et d'information des voyageurs | billets sur téléphone, information en temps réel sur les départs | commerciale et marketing | 9 mois | 350 | 250 | utilise les réservations et les billets de la plateforme : suppose ÉTRAVE en service et stabilisée |
| P6 – Outil d'IA de prévision de l'affluence | outil d'apprentissage automatique qui prévoit l'affluence de chaque départ à partir de l'historique des réservations et des embarquements, pour ajuster l'offre et les tarifs | commerciale et marketing ; exploitation | 9 mois | 250 | 200 | suppose au moins deux saisons de données fiables ; le directeur commercial voudrait le lancer dès 2028 « pour remplir les navires hors saison » |

**C. La grille d'arbitrage proposée par la DSI**

Chaque critère est noté de 1 à 3 ; une note élevée est toujours favorable au projet.

| Critère | Note 1 | Note 2 | Note 3 |
|---|---|---|---|
| Contribution à « Cap 2031 » | indirecte | sert un objectif du plan | indispensable à un objectif du plan |
| Valeur pour les passagers et le Département | faible | visible | forte et attendue |
| Risque (technique, organisationnel, dépendances) | élevé | moyen | faible |
| Urgence | peut attendre 2030 | à engager avant 2030 | à engager en 2028 |

| Projet | Contribution | Valeur | Risque | Urgence |
|---|---|---|---|---|
| P1 – Plateforme ÉTRAVE | 3 | 3 | 2 | 3 |
| P2 – Remplacement de la GMAO | 3 | 2 | 2 | 3 |
| P3 – Capteurs de consommation | 3 | 1 | 2 | 3 |
| P4 – Wifi des vedettes | 1 | 2 | 3 | 1 |
| P5 – Application mobile | 2 | 3 | 2 | 2 |
| P6 – Outil d'IA de prévision | 2 | 2 | 1 | 2 |

### ANNEXE 1.3 – L'embarquement aujourd'hui (récit de Mme Sandrine COURVELLE, cheffe d'escale de Port-Salvert, octobre 2027)

**A. Un départ un samedi d'août**

« Prenons le samedi 14 août 2027, départ de 9 h 30 pour Quérel sur le transbordeur *Ville-de-Quérel*. À la pointe du matin, nous devons embarquer 1 200 passagers et 180 véhicules en 40 minutes, sur deux départs rapprochés.

- **La réservation.** La plupart des passagers ont réservé sur le site ; les autres au guichet, où l'agent imprime le billet. Le site n'envoie ses réservations au progiciel que la nuit : un passager qui a réservé la veille au soir n'apparaît nulle part le matin. Il nous montre son courriel, et nous le croyons.
- **Les résidents.** Pour le tarif des habitants des îles, l'agent regarde la carte de résident et applique le tarif à la main. Nous ne savons pas si la carte est encore valable : le fichier des cartes est tenu dans le progiciel, et personne ne retire les cartes des habitants partis.
- **Les véhicules.** Les voitures attendent en file sur le terre-plein. Un agent vérifie le billet de chaque véhicule à la fenêtre, puis colle un carton de couleur sur le pare-brise selon la catégorie.
- **Le contrôle.** À la passerelle, six agents lisent les billets avec des terminaux portables. Les terminaux sont chargés à 6 h avec la liste du jour, puis travaillent sans connexion : tout ce qui a été vendu après 6 h est refusé comme « inconnu », et l'agent vérifie à la main.
- **La liste.** À la fin, je rapproche la liste imprimée des billets lus, ligne par ligne : quinze minutes par départ. Les passagers sans réservation, achetés au dernier moment au guichet, sont ajoutés au crayon.
- **Le comptage.** Je transmets par radio au capitaine le nombre de passagers et de véhicules à bord, compté à la main. Le capitaine veut ce chiffre avant d'appareiller : s'il manque, il attend.

Le lendemain, le guichet ressaisit dans le progiciel les ventes faites à bord des vedettes la veille, environ 300 billets par jour en été, à partir des tickets de caisse. Jusque-là, personne ne sait exactement combien de passagers ont voyagé. À Quérel, la connexion est intermittente sur le quai, et elle disparaît au large. »

**B. Ce qu'attendent les directions (comité de direction du 4 octobre 2027)**

- **Mme Nadège FOURCAILLE, directrice de l'exploitation** : « Je veux tenir les 40 minutes d'embarquement en août sans rapprocher de liste à la main, avec un comptage exact, dans les quatre ports, y compris à Quérel quand la connexion tombe. »
- **M. Olivier SAMBREVAL, directeur commercial et marketing** : « Je veux voir les places vendues sur tous les canaux au moment où elles le sont, pour ajuster les tarifs hors saison et ne plus vendre deux fois la même place de véhicule. »
- **M. Patrice LOUVERGNE, directeur de l'armement** : « Mes capitaines veulent connaître le nombre exact de personnes et de véhicules à bord avant d'appareiller, sans dépendre d'un appel radio. »

### ANNEXE 1.4 – Le projet ÉTRAVE (note de cadrage et planning proposés par QUINTRELLE Intégration, novembre 2027)

**A. Le cadrage**

- **Objet** : remplacer le progiciel de 2009, le transfert de nuit du site et les listes imprimées par une plateforme unique, en ligne sur abonnement, qui gère les réservations, la billetterie dans les quatre ports et à bord, et le contrôle à l'embarquement, avec un mode hors connexion pour les terminaux.
- **Rôles** : la directrice de l'exploitation est maître d'ouvrage ; la DSI pilote le projet avec QUINTRELLE Intégration, intégrateur au forfait.
- **Démarrage** : lundi 3 janvier 2028. **Gel des changements** : du jeudi 15 juin au vendredi 15 septembre 2028, la direction de l'exploitation interdit toute mise en service touchant la billetterie ou l'embarquement.
- **Équipe de recette** : une seule équipe, composée d'agents d'escale référents et de deux personnes de la DSI. Elle conduit la recette puis l'essai sur la ligne entre les îles : l'essai ne commence qu'à la fin de la recette.
- **Aucun plan qualité** n'est encore rédigé. QUINTRELLE Intégration propose de conduire la recette « sur ses propres jeux d'essai, dans ses locaux », puis de basculer les quatre ports le même jour.

**B. Les tâches**

| Tâche | Contenu | Durée (semaines) | Antériorités |
|---|---|---|---|
| A | Cadrage et conception détaillée | 4 | — |
| B | Paramétrage de la plateforme (lignes, tarifs, catégories, droits des agents) | 9 | A |
| C | Reprise des données (clients, cartes de résident, réservations à venir) | 6 | A |
| D | Interfaces avec la comptabilité et avec le site de réservation | 11 | A |
| E | Équipement des quatre ports (terminaux remplacés, bornes, couverture du réseau sur les quais) | 6 | A |
| F | Recette | 4 | B, C, D |
| G | Essai sur la ligne entre Quérel et Sablonne | 3 | E, F |
| H | Formation des agents des ports et des agents de bord | 2 | F |
| I | Bascule des quatre ports et arrêt du progiciel de 2009 | 3 | G, H |

**Conventions de calcul.** Les dates sont exprimées en semaines écoulées depuis le démarrage (date 0 : lundi 3 janvier 2028). Une tâche commence dès que toutes ses antériorités sont achevées ; une tâche de d semaines commencée à la date t s'achève à la date t + d. La semaine n est la n-ième semaine du projet : la semaine 1 commence le lundi 3 janvier 2028 ; la semaine 23 va du lundi 5 au vendredi 9 juin 2028 ; la semaine 24, du lundi 12 au vendredi 16 juin, contient le premier jour du gel. Pour être mise en service avant le gel, la bascule doit donc être achevée à la date 23 au plus tard (fin de la semaine 23).

**C. Les points de vigilance**

- **Le progiciel de 2009** doit être arrêté à la bascule : son éditeur régional ne le fait plus évoluer, et seule l'ESN régionale qui le maintient en régie en connaît les traitements.
- **Les données des résidents** sont mal tenues : le progiciel compte 9 400 cartes de résident actives pour 7 100 habitants permanents à Quérel et à Sablonne (doublons, cartes des habitants partis, adresses anciennes).
- **Le Département** a annoncé de nouvelles catégories tarifaires pour 2029 et souhaite recevoir chaque mois des statistiques de fréquentation par ligne.
- **Les terminaux** : 40 des 90 terminaux d'embarquement ne peuvent pas lire les nouveaux billets ; ils sont remplacés dans la tâche E.
- **Les accès des agents** : dans chaque port, les agents des guichets partagent un même identifiant ; les saisonniers reçoivent cet identifiant en avril et le gardent après leur départ. La plateforme contiendra les données de 400 000 clients, dont les habitants des îles.

**D. Deux pistes évoquées pour tenir la date**

- **Piste 1 (QUINTRELLE Intégration)** : renforcer son équipe de paramétrage ; la tâche B passerait de 9 à 7 semaines, moyennant un supplément de prix.
- **Piste 2 (DSI)** : avant le gel, ne réaliser que l'interface avec le site de réservation (7 semaines au lieu de 11 pour la tâche D) ; l'interface avec la comptabilité (4 semaines) serait réalisée après le gel. Pendant l'été 2028, les ventes de la plateforme seraient transmises à la comptabilité par un fichier quotidien, contrôlé par la direction administrative et financière.

### ANNEXE 1.5 – Le contrat de maintenance de la plateforme (points saillants du projet de contrat de QUINTRELLE Intégration, novembre 2027)

**A. Le projet de contrat**

| Thème | Ce que prévoit le projet de contrat |
|---|---|
| Objet et durée | maintenance applicative de la plateforme ÉTRAVE à partir de la bascule, pour trois ans : correction des anomalies du paramétrage et des interfaces, évolutions demandées par la compagnie, assistance aux agents de la compagnie, relation avec l'éditeur de la plateforme ; redevance annuelle forfaitaire |
| Niveaux de service | identiques toute l'année : service ouvert les jours ouvrés, de 9 h à 18 h ; prise en charge d'une anomalie bloquante en quatre heures ouvrées ; correction « dans les meilleurs délais » ; aucun engagement de délai de rétablissement ; les niveaux sont mesurés par un rapport trimestriel de l'ESN |
| Responsabilité et pénalités | responsabilité de l'ESN limitée au montant d'un mois de redevance ; pénalités de retard plafonnées à 2 % de la redevance annuelle ; pertes de recettes de la compagnie exclues |
| Confidentialité | « Les parties s'engagent à garder confidentielles les informations échangées dans le cadre du contrat. » |
| Données | pour l'assistance et les corrections, les équipes de l'ESN accèdent aux données de la plateforme (nom, adresse, courriel, téléphone et réservations des clients ; numéro de carte de résident des habitants des îles ; immatriculation des véhicules), depuis son centre de services ou depuis celui de ses partenaires ; aucune clause ne porte sur le traitement de ces données personnelles |
| Suivi | aucune instance de suivi, aucun indicateur ; « un point annuel peut être organisé à la demande de l'une des parties » |
| Audit | aucune clause |

**B. Les positions des directions**

- **Mme Nadège FOURCAILLE, directrice de l'exploitation** : « En été, nos départs s'échelonnent de 6 h à 22 h, sept jours sur sept. Si les terminaux ne lisent plus les billets un samedi à 7 h, ce sont 1 200 passagers sur le quai : je ne peux pas attendre lundi 9 h. »
- **Mme Corinne BALMONTE, directrice administrative et financière** : « Une assistance de 6 h à 22 h toute l'année coûterait cher pour rien : l'hiver, les départs sont deux fois moins nombreux. Et une pénalité plafonnée à 2 % de la redevance n'incite personne à se presser. »

### ANNEXE 1.6 – Les savoir-faire des équipages (note de M. Patrice LOUVERGNE, directeur de l'armement, et témoignages de deux chefs mécaniciens, novembre 2027)

**A. La note du directeur de l'armement**

- La compagnie compte 24 officiers mécaniciens ; 8 d'entre eux partiront à la retraite d'ici 2031, dont les chefs mécaniciens des deux plus anciens transbordeurs.
- Chaque navire a deux équipages, qui se relaient par semaine : 18 équipages pour neuf navires. Les saisonniers renforcent les équipages d'avril à septembre.
- À bord, les procédures des moteurs et des installations sont des classeurs papier, en partie périmés. Les constructeurs fournissent leurs manuels, en anglais pour la plupart.
- La GMAO enregistre les interventions (date, équipement, pièces, durée), mais pas la façon dont une panne a été diagnostiquée et réparée.
- La connexion est intermittente au large ; à quai, à Port-Salvert, le réseau mobile et le wifi du port sont disponibles.
- L'atelier de maintenance à terre (35 personnes) prépare les arrêts techniques d'hiver ; il échange avec les bords surtout par téléphone.

**B. Témoignage de M. Roland FAVERGEAT, chef mécanicien du transbordeur *Ville-de-Quérel*, 34 ans de métier**

« Ce que je sais, je l'ai appris d'un ancien, en salle des machines, et je l'ai noté dans mes carnets. Il y en a douze, à mon nom. Les pannes qui reviennent, je les règle de mémoire : le bruit, l'odeur, la température, je sais ce que ça veut dire sur ce moteur-là. Quand l'autre équipage a un souci, il m'appelle chez moi. Quand je partirai, en 2029, les carnets partiront avec moi : ils sont écrits pour moi. »

**C. Témoignage de M. Kévin MALAPERT, chef mécanicien du transbordeur *Pointe-de-Sablonne*, 9 ans de métier**

« L'an dernier, nous avons eu sur un groupe électrogène une panne que le *Ville-de-Quérel* avait eue trois ans plus tôt. Personne ne le savait chez nous : nous avons perdu une demi-journée, et j'ai fini par appeler Roland. Entre bords, tout passe par le téléphone. Les marins se parlent, ils n'écrivent pas : en mer, on n'a pas le temps de remplir des écrans, et on se méfie des outils "du bureau", qui demandent un réseau qu'on n'a pas au large. Si on nous impose un logiciel de plus, il restera vide. »

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Schéma directeur et portefeuille de projets | notions de cours | le schéma directeur planifie l'évolution du système d'information sur trois à cinq ans, à partir de la stratégie : diagnostic, orientations, cible, plan d'actions, pilotage ; le portefeuille de projets est arbitré selon la valeur, le risque et le coût |
| Comités du système d'information | notions de cours | comité stratégique du système d'information, comité d'arbitrage du portefeuille, comité de pilotage d'un projet, comités de la relation avec un prestataire |
| Processus métier | notion de cours | enchaînement d'activités réalisées par plusieurs acteurs, déclenché par un événement et qui produit un résultat pour un client du processus |
| Réseau des tâches | notions de cours | dates au plus tôt et au plus tard, marge totale (date au plus tard moins date au plus tôt), chemin critique : suite de tâches sans marge, dont tout retard retarde la fin du projet |
| Cahier des charges, risques et plan qualité | notions de cours | exigences fonctionnelles et techniques vérifiables ; risques de maintenance, d'évolutivité et de sécurité ; plan qualité : exigences, organisation, contrôles et critères d'acceptation ; recette et procès-verbal |
| Niveaux de service et clauses d'un contrat de prestation | notions de cours | engagement de service mesurable (horaires, délais de prise en charge et de rétablissement), pénalités, responsabilité, confidentialité, audit |
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD), applicable depuis le 25 mai 2018 | lorsqu'un prestataire traite des données personnelles pour le compte d'une organisation, un contrat fixe ses obligations : traitement sur instructions, confidentialité, sécurité, recours à d'autres sous-traitants, sort des données en fin de contrat |
| Gestion des connaissances | notions de cours | identifier, capter, stocker, diffuser, mettre à jour les savoirs ; outils : gestion électronique des documents (GED), wiki, forum, base de connaissances, communauté de pratique |

### Travail à faire

Le plan « Cap 2031 » attend beaucoup du système d'information : une qualité de service mesurée, un embarquement fluide, des navires qui consomment moins, des savoir-faire qui ne partent pas avec leurs détenteurs. Or la compagnie n'a ni schéma directeur ni instance d'arbitrage, l'embarquement repose sur des listes imprimées et des comptages à la main, le projet ÉTRAVE doit être mis en service avant le gel de l'été, son contrat de maintenance est rédigé par l'ESN, et le savoir des mécaniciens tient dans des carnets personnels. Mme LANDREVIC vous demande de construire le schéma directeur et sa gouvernance, d'analyser l'embarquement et d'en tirer les exigences de la plateforme, de planifier et de sécuriser le projet ÉTRAVE et sa maintenance, puis de proposer un dispositif de gestion des savoir-faire des équipages. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – Le schéma directeur et le portefeuille de projets (3 points)**

a) Présentez les étapes d'une démarche de schéma directeur du système d'information, en précisant pour chacune ce qu'elle produirait chez ALCYRANE Traversées.

b) Classez, à partir de la grille de l'annexe 1.2, les six projets candidats, puis répartissez-les en deux vagues, 2028-2029 et 2030-2031, en justifiant chaque choix par un objectif de « Cap 2031 », une dépendance ou la capacité de la DSI. Appréciez en particulier la place de l'outil d'IA de prévision de l'affluence. Aucun chiffrage supplémentaire n'est demandé.

**1.2 – La gouvernance du schéma directeur et son tableau de bord (2 points)**

a) Proposez la gouvernance du schéma directeur : composition, rôle et fréquence du comité qui le pilote, en montrant comment il associe les directions métiers, dont la direction de l'armement.

b) Proposez trois indicateurs du tableau de bord du schéma directeur, dont un de durabilité, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

**1.3 – Le processus d'embarquement et les exigences de la plateforme (1,5 point)**

a) Après avoir défini un processus métier, relevez, à partir de l'annexe 1.3, trois faiblesses du processus d'embarquement actuel, avec leurs effets, puis montrez comment la plateforme ÉTRAVE peut le rationaliser.

b) Traduisez les attentes de l'annexe 1.3 en quatre exigences du cahier des charges de la plateforme, deux fonctionnelles et deux techniques, chacune mesurable. Aucune architecture technique détaillée n'est demandée.

**1.4 – Le réseau des tâches du projet ÉTRAVE (2 points)**

Établissez, à partir de l'annexe 1.4, le réseau des tâches du projet : dates au plus tôt et au plus tard, marges totales et chemin critique. Indiquez si la bascule peut être achevée avant le gel du 15 juin 2028, puis proposez, à partir des pistes de l'annexe 1.4 D, le moyen de tenir cette date, avec ses conséquences.

**1.5 – Les risques et le plan qualité du projet ÉTRAVE (1,5 point)**

a) Identifiez trois risques du projet, un risque de maintenance, un risque d'évolutivité et un risque de sécurité, chacun appuyé sur un fait de l'annexe 1.4 et assorti d'une mesure.

b) Proposez trois dispositions du plan qualité adaptées à une mise en service juste avant la saison, et indiquez comment leur application sera contrôlée.

**1.6 – Le contrat de maintenance de la plateforme et la relation avec QUINTRELLE Intégration (2 points)**

a) Appréciez, à partir de l'annexe 1.5, le projet de contrat de maintenance au regard des besoins de la compagnie sur quatre points : les niveaux de service, la responsabilité et les pénalités, la confidentialité, et le traitement des données des passagers et des résidents par l'ESN. Proposez pour chacun la modification à obtenir. Aucune rédaction juridique des clauses ni aucune procédure de choix d'un prestataire n'est attendue.

b) Proposez la gouvernance de la relation avec QUINTRELLE Intégration : les instances de suivi, trois indicateurs de suivi, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et une clause d'audit.

**1.7 – Les savoir-faire des équipages (2 points)**

a) Proposez, à partir de l'annexe 1.6, l'architecture fonctionnelle d'un dispositif de gestion des savoir-faire techniques des équipages, en montrant comment il s'intègre à la GED, à un wiki, à un forum entre navires et à la GMAO, et comment il reste consultable à bord sans connexion.

b) Proposez trois leviers d'appropriation de ce dispositif adaptés à des marins. La gestion des compétences n'est pas à traiter.
