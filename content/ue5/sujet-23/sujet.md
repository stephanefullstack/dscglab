# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 23

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | CONSTRUIRE LE SCHÉMA DIRECTEUR ET CONDUIRE LE PROJET DE PLATEFORME DE RÉSERVATION ET D'EMBARQUEMENT | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER ET EXPLOITER LES DONNÉES DES TRAVERSÉES, DU FRET ET DES NAVIRES | 13 points | 58 min |
| DOSSIER 3 | PILOTER, AUDITER ET SÉCURISER LE SYSTÈME D'INFORMATION, À TERRE COMME À BORD | 13 points | 59 min |

Le sujet comporte 19 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation d'ALCYRANE Traversées et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Six projets pour « Cap 2031 » (note de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027) |
|  | Annexe 1.3 | L'embarquement aujourd'hui (récit de Mme Sandrine COURVELLE, cheffe d'escale de Port-Salvert, octobre 2027) |
|  | Annexe 1.4 | Le projet ÉTRAVE (note de cadrage et planning proposés par QUINTRELLE Intégration, novembre 2027) |
|  | Annexe 1.5 | Le contrat de maintenance de la plateforme (points saillants du projet de contrat de QUINTRELLE Intégration, novembre 2027) |
|  | Annexe 1.6 | Les savoir-faire des équipages (note de M. Patrice LOUVERGNE, directeur de l'armement, et témoignages de deux chefs mécaniciens, novembre 2027) |
|  | Annexe 1.7 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les traversées et les réservations (note de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027) |
|  | Annexe 2.2 | Les données attendues par le Département (note de Mme Nadège FOURCAILLE, directrice de l'exploitation, et extrait d'un courrier du Département, octobre 2027) |
|  | Annexe 2.3 | Les retards au départ en 2026 (tableaux de la direction de l'exploitation, octobre 2027) |
|  | Annexe 2.4 | Les données des passagers (note de Mme Agnès PERCHERAN, déléguée à la protection des données, et deux demandes reçues, novembre 2027) |
|  | Annexe 2.5 | Un registre partagé pour le fret des îles (proposition de M. Thierry VAUCHERAND, directeur du port de Port-Salvert, et données de la compagnie, octobre 2027) |
|  | Annexe 2.6 | Les données de consommation des navires (note de Mme Céline TARDENNE, cheffe mécanicienne du transbordeur *Ville-de-Sablonne*, novembre 2027) |
|  | Annexe 2.7 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Ce que coûtera la plateforme ÉTRAVE (argumentaire de QUINTRELLE Intégration et note de M. Damien VIGNARDON, contrôleur de gestion, novembre 2027) |
|  | Annexe 3.2 | L'audit de la chaîne des recettes (constats de Mme Laurence PRADELIOT, responsable de l'audit interne, mission de septembre à novembre 2027) |
|  | Annexe 3.3 | Les navires connectés (note de M. Patrice LOUVERGNE, directeur de l'armement, et de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027) |
|  | Annexe 3.4 | Les terminaux et les habitants des îles (constats de Mme Nadège FOURCAILLE, directrice de l'exploitation, novembre 2027) |
|  | Annexe 3.5 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – CONSTRUIRE LE SCHÉMA DIRECTEUR ET CONDUIRE LE PROJET DE PLATEFORME DE RÉSERVATION ET D'EMBARQUEMENT (14 points)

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

---

## DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DES TRAVERSÉES, DU FRET ET DES NAVIRES (13 points)

### ANNEXE 2.1 – Les traversées et les réservations (note de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027)

**A. Pourquoi modéliser ces données maintenant**

- Les données des traversées et des réservations sont dispersées : les réservations sont dans le progiciel de 2009, les heures de départ dans les journaux de bord et dans un tableur de la direction de l'exploitation, les capacités des navires dans un tableur de la direction de l'armement.
- Le progiciel enregistre une réservation comme une ligne unique : une seule catégorie de passagers et un seul véhicule par réservation. Une famille de deux adultes et deux enfants, avec une voiture et une caravane, doit faire deux réservations, et les guichets contournent la règle en notant le reste dans un commentaire.
- Les cartes de résident sont saisies dans une table à part, sans lien avec le client qui réserve : le guichet ne peut pas vérifier qu'une réservation au tarif des résidents a été faite par un titulaire d'une carte valable.
- La plateforme ÉTRAVE reprendra ces données en 2028. La DSI veut disposer d'un modèle des données validé par les directions métiers avant la reprise.

**B. Les règles de gestion**

- **RG1** – Une ligne est identifiée par un code ; on connaît son port de départ, son port d'arrivée, la durée prévue de la traversée et son régime d'exploitation (délégation de service public ou aux risques de la compagnie). Les ports ne sont décrits que par leur nom.
- **RG2** – Un navire est identifié par un code ; on connaît son nom, son type (transbordeur, vedette rapide, caboteur de fret), sa capacité en passagers et sa capacité en véhicules.
- **RG3** – Une traversée est le départ d'un navire sur une ligne à une date et à une heure prévues ; elle est identifiée par un numéro et on enregistre son heure réelle de départ. Une traversée est assurée par un seul navire, sur une seule ligne. Un navire peut n'assurer aucune traversée de passagers (caboteurs de fret, navire en arrêt technique) ; une ligne saisonnière peut n'avoir encore aucune traversée programmée.
- **RG4** – Un client est identifié par un numéro ; on connaît son nom, son prénom, son adresse, sa commune, son courriel et son téléphone. Un client peut être titulaire d'une carte de résident, dont on connaît le numéro et la date de fin de validité.
- **RG5** – Une réservation est identifiée par un numéro ; on connaît sa date et son canal (site ou guichet). Elle est faite par un seul client et porte sur une seule traversée : un aller-retour donne lieu à deux réservations. Un client a fait au moins une réservation ; une traversée peut n'avoir encore aucune réservation.
- **RG6** – Une catégorie tarifaire est identifiée par un code ; on connaît son libellé (résident, adulte, enfant…) et le justificatif exigé, le cas échéant. Une réservation comprend des passagers d'une ou de plusieurs catégories ; pour chaque catégorie, on connaît le nombre de passagers. Une catégorie peut n'avoir encore aucune réservation, par exemple quand le Département en crée une nouvelle.
- **RG7** – Un véhicule est identifié par son immatriculation ; on connaît son type (voiture, camping-car, utilitaire, deux-roues, caravane) et sa longueur. Une réservation comprend, le cas échéant, un ou plusieurs véhicules ; un même véhicule peut figurer dans plusieurs réservations, du même client ou de clients différents.

Les tarifs, qui dépendent de la ligne, de la saison et de la catégorie, les paiements et l'embarquement ne sont pas à modéliser.

### ANNEXE 2.2 – Les données attendues par le Département (note de Mme Nadège FOURCAILLE, directrice de l'exploitation, et extrait d'un courrier du Département, octobre 2027)

**A. La note de la directrice de l'exploitation**

- **Ce que nous envoyons.** Chaque mois, mon assistante envoie au Département, par courriel, quatre tableurs : la fréquentation par ligne et par mois (passagers et véhicules), la ponctualité par ligne, les réservations des résidents par île et les incidents (départs annulés, avaries, passagers débarqués pour malaise). Elle les prépare à la main, en deux jours, à partir de plusieurs sources ; chaque tableur a sa propre présentation, qui a changé trois fois depuis 2022.
- **Trois sources, trois chiffres.** Pour la ligne Port-Salvert – Quérel en juillet 2026 :

| Source | Passagers de juillet 2026 | Ce qui est compté |
|---|---|---|
| Progiciel de réservation et de billetterie | 110 000 | billets vendus dans le mois, à la date de la vente ; un aller-retour compte pour un billet |
| Listes d'embarquement | 125 000 | passagers embarqués, à la date du voyage ; un aller-retour compte pour deux passages |
| Rapport transmis au Département | 118 000 | chiffre du progiciel, augmenté des billets vendus à bord des vedettes, ressaisis le lendemain à partir des tickets des caisses à bord |

- **Trois définitions du retard.** La direction de l'exploitation compte en retard, depuis mai 2026, tout départ parti plus de 10 minutes après l'heure prévue (15 minutes auparavant) ; la direction de l'armement retient l'heure à laquelle les amarres sont larguées, et un seuil de 15 minutes ; le rapport mensuel au Département a gardé le seuil de 15 minutes et l'heure de fermeture de la rampe des véhicules. Pour la ligne Port-Salvert – Quérel en juillet 2026, la ponctualité est de 75 %, 82 % ou 85 % selon la définition.
- **Les départs annulés** ne figurent dans aucun calcul de ponctualité : un départ annulé n'est ni à l'heure ni en retard.
- **Le Département s'interroge** : en 2027, il a relevé dans nos rapports trois chiffres différents pour la fréquentation d'un même mois, et nous demande de les expliquer.

**B. Extrait du courrier du service des mobilités du Département (septembre 2027)**

« À compter du 1er juillet 2028, le Département souhaite ne plus recevoir de tableurs par courriel. Il demande :
- un accès à vos données de fréquentation, de ponctualité, de réservations des résidents et d'incidents par une interface de programmation (API), qui lui permette de les interroger à tout moment, au jour le jour, sans intervention de vos services ;
- un fichier mensuel de ces mêmes données dans un format ouvert, documenté, que le Département publiera sur son portail de données ouvertes ;
- des définitions écrites de chaque donnée transmise, identiques d'un mois à l'autre ;
- aucune donnée nominative : les réservations des résidents sont transmises en nombres, par île et par mois. »

La plateforme ÉTRAVE doit être mise en service en 2028 ; son éditeur indique qu'elle « dispose d'API ».

### ANNEXE 2.3 – Les retards au départ en 2026 (tableaux de la direction de l'exploitation, octobre 2027)

Conventions : depuis mai 2026, un départ est **en retard** s'il part plus de 10 minutes après l'heure prévue publiée (voir E pour les mois précédents). Hiver : janvier à mars, novembre et décembre ; intersaison : avril, mai et octobre ; été : juin à septembre. Chiffres arrondis.

**A. Départs et retards par ligne**

| Ligne | Navires | Départs | Retards de plus de 10 minutes | Part des départs en retard |
|---|---|---|---|---|
| Port-Salvert – Quérel | transbordeurs, vedettes | 6 000 | 1 500 | 25 % |
| Port-Salvert – Sablonne | transbordeurs, vedettes | 4 000 | 400 | 10 % |
| Quérel – Sablonne | vedettes | 4 000 | 200 | 5 % |
| Port-Salvert – Morlenne (avril à septembre) | vedettes | 2 000 | 300 | 15 % |
| **Ensemble** | | **16 000** | **2 400** | **15 %** |

**B. Départs et retards par période**

| Période | Départs | Retards de plus de 10 minutes | Part des départs en retard |
|---|---|---|---|
| Hiver | 4 000 | 400 | 10 % |
| Intersaison | 4 000 | 200 | 5 % |
| Été | 8 000 | 1 800 | 22,5 % |
| **Ensemble** | **16 000** | **2 400** | **15 %** |

**C. Causes des retards (part des retards de chaque période)**

La cause est choisie par le capitaine dans une liste de quatre rubriques, sans obligation de la renseigner ; une seule cause par retard.

| Cause | Hiver | Intersaison | Été | Ensemble de l'année |
|---|---|---|---|---|
| Embarquement des véhicules | 10 % | 20 % | 55 % | environ 45 % |
| Météo et marée | 60 % | 40 % | 10 % | environ 20 % |
| Attente d'une correspondance (train ou car à Port-Salvert, vedette entre les îles) | 10 % | 20 % | 15 % | environ 15 % |
| Avarie | 10 % | 10 % | 10 % | 10 % |
| Cause non renseignée | 10 % | 10 % | 10 % | 10 % |

**D. L'embarquement des véhicules en été (transbordeurs, ligne Port-Salvert – Quérel)**

Le temps prévu pour l'embarquement est de 40 minutes avant l'heure de départ.

| Véhicules embarqués | Durée moyenne d'embarquement |
|---|---|
| moins de 60 | 25 min |
| de 60 à 120 | 35 min |
| plus de 120 | 55 min |

Les samedis représentent environ 15 % des départs de l'été et 40 % de ses retards.

**E. Comment ces chiffres sont produits, et ce que l'on en sait**

- **L'heure réelle de départ** est notée à la main par l'équipage dans le journal de bord, puis recopiée chaque semaine dans un tableur par l'assistante de la direction de l'exploitation. Les heures sont souvent arrondies aux cinq minutes, et environ 5 % des départs n'ont pas d'heure réelle : ils sont comptés à l'heure.
- **La définition du retard a changé en mai 2026** : jusqu'en avril, un départ n'était compté en retard qu'au-delà de 15 minutes. Les mois de janvier à avril 2026 n'ont pas été recalculés.
- **Les départs annulés ne figurent pas dans les tableaux** : environ 300 en 2026, dont 240 l'hiver pour la météo.
- **L'affluence à quai n'est pas mesurée** : on connaît les véhicules embarqués, mais pas le nombre de véhicules arrivés au port ni leur heure d'arrivée.
- Les tableaux sont présentés une fois par an au comité de direction, sans commentaire.

**F. Une affirmation et une proposition (comité de direction du 8 novembre 2027)**

- **M. Patrice LOUVERGNE, directeur de l'armement** : « Nos retards viennent de la météo, on n'y peut rien. »
- **Mme Nadège FOURCAILLE, directrice de l'exploitation** : « Je voudrais prévoir, quelques jours à l'avance, l'affluence de chaque départ des samedis d'été, à partir des réservations, du calendrier des vacances scolaires et des prévisions météo, pour renforcer les équipes à quai et ouvrir l'embarquement plus tôt quand il le faut. Aujourd'hui, je renforce au jugé. »

### ANNEXE 2.4 – Les données des passagers (note de Mme Agnès PERCHERAN, déléguée à la protection des données, et deux demandes reçues, novembre 2027)

**A. La note de la déléguée à la protection des données**

- **Ce que nous collectons.** À la réservation : nom, prénom, adresse, commune, courriel et téléphone du client, nombre de passagers par catégorie, immatriculation des véhicules. Pour la carte de résident : une copie d'un justificatif de domicile, conservée sur papier dans les guichets et numérisée dans le progiciel depuis 2019. À l'embarquement : la liste des passagers à bord de chaque départ, imprimée et rangée dans des cartons au siège.
- **Combien de temps.** Aucune durée de conservation n'est fixée. Le progiciel contient les données d'environ 400 000 clients, dont les premières réservations remontent à 2009 ; les listes de passagers à bord sont conservées depuis 2009 ; aucune donnée n'a jamais été supprimée, même celles des clients qui n'ont plus voyagé depuis dix ans ou des habitants partis des îles.
- **Où elles sont.** Outre le progiciel, chaque port tient ses propres tableurs (clients habitués, résidents, réclamations), copiés sur des clés USB pour être échangés entre guichets ; le site de réservation garde une copie des réservations ; le Département reçoit des tableaux sans nom.
- **Ce que l'on en fait.** Les données servent à vendre les billets, à embarquer les passagers et à établir les rapports au Département. Depuis 2024, la direction commerciale et marketing envoie aussi une lettre d'information à tous les clients dont elle a l'adresse électronique.

**B. Première demande : l'office de tourisme de l'île de Quérel (courriel de Mme Laure OURSELLE, directrice, octobre 2027)**

« Pour mieux connaître nos visiteurs et préparer la saison 2028, pourriez-vous nous transmettre le fichier de vos clients non résidents qui sont venus à Quérel en 2026 et en 2027 : nom, adresse, commune d'origine, courriel, dates de séjour ? Nous leur enverrions un questionnaire de satisfaction et notre programme d'animations. »

**C. Seconde demande : l'offre de VENDRALIS Audiences (société de marketing fictive, courrier de novembre 2027)**

« Nous vous proposons de racheter votre fichier de clients (nom, adresse, courriel, téléphone, historique de voyages, véhicules) pour 80 k€. Nous le revendrions, par segments, à des loueurs de vacances, à des concessionnaires automobiles et à des assureurs. »

**D. Extraits du comité de direction du 8 novembre 2027**

- **M. Olivier SAMBREVAL, directeur commercial et marketing** : « L'office de tourisme est un partenaire : l'aider, c'est remplir nos navires. Quant aux 80 k€, c'est de l'argent facile. »
- **Mme Corinne BALMONTE, directrice administrative et financière** : « 80 k€, c'est moins de deux millièmes de nos recettes passagers. »
- **Mme Agnès PERCHERAN, déléguée à la protection des données** : « Nos clients nous ont donné leurs coordonnées pour voyager, pas pour recevoir des offres de concessionnaires. Et beaucoup d'habitants des îles sont dans ce fichier. »

### ANNEXE 2.5 – Un registre partagé pour le fret des îles (proposition de M. Thierry VAUCHERAND, directeur du port de Port-Salvert, et données de la compagnie, octobre 2027)

**A. Le fret aujourd'hui**

- En 2026, la compagnie a transporté environ 60 000 envois (palettes, colis, matériaux, produits frais) vers les îles, sur ses deux caboteurs et à bord des transbordeurs, dans des camions.
- Un envoi passe par quatre mains : le transporteur routier qui le prend en charge sur le continent, le port de Port-Salvert qui le stocke sur le terre-plein, la compagnie qui l'embarque, et le commerçant ou l'artisan de l'île qui le reçoit. Chacun tient ses propres documents : un bordereau papier en trois exemplaires, signé à chaque étape, et les tableurs de chacun.
- En 2026, environ 900 envois ont fait l'objet d'un litige, soit 1,5 % des envois : 300 envois perdus ou retrouvés après plusieurs jours, 450 livraisons contestées (« nous n'avons jamais reçu la palette », « elle est arrivée abîmée »), 150 erreurs de documents. La compagnie a versé environ 200 k€ de dédommagements ; chaque litige demande en moyenne deux heures de recherche dans les bordereaux et les tableurs des quatre acteurs.

**B. La proposition du port**

« Nous proposons de créer un registre distribué à permission, partagé entre la compagnie, le port, les 25 transporteurs routiers qui desservent les îles et les quelque 150 commerçants et artisans destinataires. Chaque étape d'un envoi — prise en charge, dépôt sur le terre-plein, embarquement, débarquement, livraison — y serait inscrite par l'acteur concerné, avec l'heure et une photo ; plus personne ne pourrait modifier après coup ce qui a été inscrit. Les nœuds seraient tenus par le port, la compagnie et deux transporteurs. Les commerçants consulteraient leurs envois et confirmeraient la réception sur un téléphone. »

**C. Les coûts pour la compagnie et l'alternative**

| Solution | Mise en place | Chaque année ensuite | Total sur cinq ans |
|---|---|---|---|
| Registre distribué à permission (part de la compagnie) | 120 k€ | 40 k€ | 280 k€ |
| Base de données partagée, hébergée et administrée par le port, accessible aux mêmes acteurs avec des droits par profil, et dont toute modification est conservée dans un journal | 60 k€ | 15 k€ | 120 k€ |

Chaque transporteur paierait en outre 3 k€ par an pour le registre, et 1 k€ par an pour la base partagée ; l'accès serait gratuit pour les commerçants.

**D. L'adhésion des acteurs (enquête du port, septembre 2027)**

- 8 transporteurs sur 25 se disent favorables. Les trois plus grands, qui assurent environ 60 % des tonnes, hésitent : « Nous ne voulons pas que nos concurrents voient nos volumes et nos clients. »
- Les commerçants interrogés veulent surtout « savoir où est la palette » et « ne plus se disputer sur la signature du bordereau ».
- Un transporteur fait remarquer : « Le port est déjà l'arbitre de nos litiges sur le terre-plein ; nous lui faisons confiance. »
- Une partie des envois est déposée sur le terre-plein la nuit, sans agent du port présent.

### ANNEXE 2.6 – Les données de consommation des navires (note de Mme Céline TARDENNE, cheffe mécanicienne du transbordeur *Ville-de-Sablonne*, novembre 2027)

- **Ce qui a été essayé.** De mai à septembre 2027, deux transbordeurs, le *Ville-de-Sablonne* et le *Pointe-de-Sablonne*, ont été équipés à titre d'essai de capteurs de débit de carburant prêtés par le constructeur des moteurs, qui les a repris à la fin de l'essai. Depuis, la consommation de chaque navire n'est de nouveau connue que par les pleins.
- **Ce que l'on a observé** (traversée Port-Salvert – Quérel d'environ 50 minutes, ordres de grandeur) :

| Situation | Consommation par traversée |
|---|---|
| Vitesse de 14 nœuds, mer calme, charge moyenne | environ 400 litres |
| Vitesse de 12 nœuds, mêmes conditions (traversée plus longue d'environ 8 minutes) | environ 300 litres |
| Pleine charge (été) | environ 10 % de plus |
| Mer forte | environ 30 % de plus |
| Départ en retard de 15 minutes, rattrapé en partie en mer | environ 20 % de plus |

- **Les capitaines.** Pendant l'essai, sur le même navire, la même ligne et dans des conditions proches, la consommation par traversée va d'environ 300 à 400 litres selon le capitaine : certains accélèrent et freinent plus que d'autres, certains rattrapent systématiquement le retard pris à quai. Aucun capitaine ne connaît sa propre consommation.
- **Mon idée.** Un tableau de bord d'éco-navigation à la passerelle, qui montrerait en direct au capitaine sa consommation et la vitesse la plus économe compatible avec l'horaire ; puis des bilans pour l'armement et le comité de direction.
- **Les données.** Pendant l'essai, chaque capteur envoyait au siège, chaque seconde, par le réseau mobile, une cinquantaine de mesures (débit, vitesse, régime des moteurs, position, vent…), soit environ 2 Go par navire et par jour ; quand la connexion tombait au large, les envois étaient répétés à l'approche des côtes. Tout est encore stocké sur les serveurs du siège, sans durée de conservation, sur des disques achetés en 2027 pour l'essai. Personne n'a consulté les mesures à la seconde : le constructeur en a tiré, une fois par mois, des moyennes par traversée. Pour les capteurs définitifs, il propose le même réglage.
- **Une crainte.** « Si l'on dit aux capitaines qu'ils consomment moins, la direction ajoutera des départs ou demandera d'aller plus vite pour rattraper les retards. »

### ANNEXE 2.7 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Interopérabilité | notions de cours | capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle, sur les plans technique, syntaxique (formats), sémantique (même sens des données) et organisationnel (responsabilités, règles d'échange) ; une interface de programmation (API) donne un accès programmé et documenté aux données d'un système ; un format ouvert a une spécification publique, utilisable sans dépendre d'un éditeur |
| Chaîne de traitement des données et analyse | notions de cours | collecte, nettoyage, structuration, analyse, restitution ; l'analyse descriptive dit ce qui s'est passé, l'analyse prédictive estime ce qui se passera à partir de l'historique et de facteurs explicatifs, avec une marge d'erreur |
| Cycle de vie des données | notions de cours | création, stockage, usage, archivage, suppression ; à chaque donnée, une durée d'utilité, une durée de conservation et un sort final |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), conservées pendant une durée limitée et protégées contre la perte et l'accès non autorisé ; le délégué à la protection des données conseille l'organisation et contrôle le respect du règlement ; aucune analyse juridique n'est attendue |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués – Vocabulaire* (2e édition) | norme de vocabulaire : elle définit les termes du domaine (registre distribué, bloc, nœud, consensus, contrat intelligent, jeton…) ; ce n'est ni une norme d'exigences ni une solution |
| Numérique responsable | notions de cours | le numérique peut réduire l'empreinte d'une activité (« IT for green »), mais il a sa propre empreinte : fabrication des équipements, réseaux, stockage et traitement des données ; un gain d'efficacité peut accroître l'usage total (effet rebond) ; la sobriété interroge d'abord le besoin |

### Travail à faire

Le plan « Cap 2031 » repose sur des données fiables : la ponctualité et la fréquentation que la compagnie doit montrer au Département, l'embarquement de l'été, la consommation de carburant des navires. Or les données des traversées et des réservations sont mal structurées, trois sources donnent trois chiffres, les retards sont mal mesurés et attribués à la météo, les données des passagers ne sont jamais supprimées et suscitent des demandes, le port propose un registre partagé pour le fret, et un essai de capteurs de consommation a produit des données que personne n'a exploitées. Mme LANDREVIC vous demande d'organiser les données des traversées et des réservations, de préparer la transmission des données au Département, d'analyser les retards, d'éclairer les décisions sur les données des passagers et sur le registre du fret, et de proposer l'exploitation des données de consommation. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.7 ainsi que vos connaissances professionnelles.

**2.1 – Les données des traversées et des réservations (2,5 points)**

À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des traversées et des réservations, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez. Aucune requête n'est attendue.

**2.2 – Les données transmises au Département (1,5 point)**

a) Après avoir défini l'interopérabilité, montrez, à partir de l'annexe 2.2, ce qu'apportent une interface de programmation (API) et un format ouvert pour transmettre les données au Département, et ce qu'ils ne règlent pas. Le fonctionnement technique des échanges n'est pas à détailler.

b) Proposez deux mesures qui assurent la cohérence des données entre les sources, dont une définition commune du retard, écrite de façon précise.

**2.3 – L'analyse des retards au départ (3 points)**

a) Décrivez la chaîne de traitement des données qui produit les tableaux des retards, de la collecte à la restitution, en montrant à chaque étape une limite de l'annexe 2.3 E qu'elle doit traiter.

b) Formulez trois constats argumentés tirés de l'annexe 2.3, puis appréciez l'affirmation de M. LOUVERGNE. Aucun calcul statistique n'est attendu.

c) Après avoir distingué l'analyse descriptive et l'analyse prédictive, expliquez ce qu'une prévision de l'affluence des samedis d'été apporterait à la directrice de l'exploitation et à quelles conditions. Aucun développement d'algorithme n'est attendu.

d) Indiquez la représentation visuelle la plus adaptée pour montrer au comité de direction les causes des retards selon la période, et formulez en cinq lignes au plus le diagnostic que vous lui présenteriez.

**2.4 – Les données des passagers (1,5 point)**

a) Décrivez, à partir de l'annexe 2.4, le cycle de vie des données des passagers, de la réservation à la suppression, et relevez deux défaillances.

b) Appréciez les deux demandes reçues au regard des principes du RGPD rappelés dans l'annexe 2.7 et de la valeur de ces données pour la compagnie, puis proposez une réponse à chacune. Aucune analyse juridique et aucun calcul de valeur ne sont attendus.

**2.5 – Un registre partagé pour le fret des îles (2 points)**

a) Expliquez le fonctionnement d'un registre distribué à permission, puis situez la proposition du port dans la typologie des applications de la chaîne de blocs.

b) Appréciez, à partir de l'annexe 2.5, la valeur ajoutée, les coûts et les limites du registre face à la base de données partagée hébergée par le port, puis donnez votre recommandation. Aucun développement, aucun contrat intelligent et aucun jeton ne sont attendus.

**2.6 – Les données de consommation des navires (2,5 points)**

a) Montrez, à partir de l'annexe 2.6, comment les données de consommation peuvent servir l'objectif de réduction de 15 % de la consommation par traversée : proposez trois usages, de la passerelle au comité de direction, et décrivez la restitution visuelle destinée aux capitaines.

b) Appréciez ce dispositif comme levier d'une transition numérique responsable : les gains attendus, l'effet rebond possible, l'empreinte propre des données (fréquence des envois, stockage), puis proposez deux mesures pour la limiter. Aucun calcul d'empreinte n'est attendu.

---

## DOSSIER 3 – PILOTER, AUDITER ET SÉCURISER LE SYSTÈME D'INFORMATION, À TERRE COMME À BORD (13 points)

### ANNEXE 3.1 – Ce que coûtera la plateforme ÉTRAVE (argumentaire de QUINTRELLE Intégration et note de M. Damien VIGNARDON, contrôleur de gestion, novembre 2027)

**A. L'argumentaire de QUINTRELLE Intégration (extrait, octobre 2027)**

« Avec ÉTRAVE, ALCYRANE Traversées rentabilise son investissement en deux ans. »

| Poste | Montant (k€) | Précision |
|---|---|---|
| *Coûts* | | |
| Abonnement à la plateforme ÉTRAVE, versé à son éditeur | 300 par an | dû dès la signature, en janvier 2028 |
| Intégration au forfait par QUINTRELLE Intégration (paramétrage, interfaces, bascule) | 400 | une fois |
| 40 terminaux d'embarquement, qui remplacent ceux qui ne lisent pas les nouveaux billets, et 10 bornes de vente supplémentaires | 100 | une fois |
| *Gains annoncés* | | |
| Cinq agents de guichet en moins, grâce à la vente en ligne et aux bornes (50 k€ par agent, charges comprises) | 250 par an | |
| Ventes supplémentaires hors saison, grâce à des tarifs ajustés au remplissage de chaque départ | 200 par an | |
| Fin de la maintenance du progiciel de 2009 | 100 par an | |

Calcul de l'ESN : « Investissement : 400 + 100 = 500 k€. Gain net : 550 − 300 = 250 k€ par an. L'investissement est remboursé en deux ans. »

**B. La note de M. VIGNARDON à Mme Corinne BALMONTE, directrice administrative et financière**

*Ce que l'argumentaire ne compte pas*
- L'abonnement court dès janvier 2028, alors que la plateforme ne sera pas en service avant juin : au moins six mois d'abonnement, soit au moins 150 k€, sans aucun gain.
- Le progiciel de 2009 reste maintenu jusqu'à la bascule : six mois de plus, soit 50 k€.
- La formation : 120 agents des ports et de bord, deux jours chacun, remplacés pendant ce temps : environ 60 k€.
- La reprise et le nettoyage des données des clients et des cartes de résident, hors du forfait : environ 50 k€.
- Le temps de la DSI : environ 500 jours de travail en 2028, soit environ 200 k€.
- Les terminaux et les bornes sont renouvelés tous les trois ans (annexe 3.4) : l'argumentaire ne compte leur achat qu'une fois.
- Personne n'a estimé le temps perdu par les agents et les passagers pendant les premières semaines.

*Ce que je pense des gains*
- Les agents de guichet sont aussi, l'été, agents d'embarquement : les cinq postes ne disparaîtront ni en juillet ni en août. Aucun départ n'est prévu ; supprimer cinq postes supposerait de fermer des guichets.
- Hors saison, les deux tiers des billets sont vendus au tarif des habitants des îles, fixé par le Département. L'ESN ne dit pas d'où viennent les 200 k€ ; ils supposent une offre commerciale qui n'existe pas encore, et ce sont des recettes, pas une marge.
- La fin de la maintenance du progiciel est un gain certain, mais à partir de la bascule seulement.

*Comment nous suivons aujourd'hui les dépenses du système d'information*
- Le budget du système d'information (2,3 M€ en 2026) est tenu par la direction administrative et financière **par nature** de dépense : matériel, logiciels et abonnements, prestations, télécommunications. Les salaires des 12 personnes de la DSI sont compris dans la masse salariale du siège.
- Aucune dépense n'est rattachée à un projet, et le temps de la DSI n'est pas relevé. La DSI découvre son budget en mars, une fois l'exercice commencé.
- Personne ne saura dire, en 2029, ce qu'ÉTRAVE aura coûté ni ce qu'elle aura rapporté.

Mme BALMONTE : « Je veux un chiffre que le conseil d'administration puisse croire, et quelqu'un qui en réponde. »

### ANNEXE 3.2 – L'audit de la chaîne des recettes (constats de Mme Laurence PRADELIOT, responsable de l'audit interne, mission de septembre à novembre 2027)

**A. La mission**

- **Demande** : la présidente-directrice générale a demandé cet audit en août 2027, après des écarts de caisse constatés à bord des vedettes.
- **Périmètre** : de la vente d'un billet (sur le site, aux guichets des quatre ports, à bord des vedettes) jusqu'aux recettes enregistrées en comptabilité et déclarées chaque mois au Département.
- **Méthode** : entretiens, observation au guichet de Port-Salvert et à bord de deux vedettes, examen des ventes de juillet à octobre 2027, sondage de 200 billets vendus au tarif des habitants des îles.
- **Les canaux de vente** : en 2026, les recettes des billets (passagers et véhicules, 62 M€) se répartissent ainsi : site de réservation 50 %, guichets 45 %, ventes à bord des vedettes 5 %.

**B. Les constats, dans l'ordre de la mission**

1. **Les ventes à bord des vedettes** sont faites sur une caisse autonome, en espèces ou par carte. Le soir, les tickets de caisse sont rapportés au guichet de Port-Salvert, qui ressaisit les ventes dans le progiciel le lendemain. Les espèces sont déposées à la banque deux fois par semaine. Les caisses n'identifient pas le vendeur.
2. **En juillet et en août 2027**, les ventes à bord ressaisies dépassent les encaissements (espèces déposées et paiements par carte) de 20 k€ en juillet et de 30 k€ en août. Personne n'a su expliquer ces écarts.
3. **Les paiements par carte** des trois canaux sont rapprochés des ventes une fois par mois, à la main, par la direction administrative et financière ; les différences de moins de 500 € ne sont pas recherchées.
4. **Le tarif des habitants des îles** : au guichet, l'agent regarde la carte de résident et choisit le tarif dans une liste ; le progiciel n'exige pas le numéro de la carte. Sur les 200 billets du sondage d'octobre 2027, 30 ne portent aucun numéro de carte et 12 portent le numéro d'une carte expirée ou inconnue. À bord des vedettes, le tarif est accordé sur simple déclaration.
5. **Les recettes déclarées au Département** : chaque mois, en plus de ses tableaux d'activité, la direction de l'exploitation déclare au Département les recettes de chaque ligne. Elle extrait du progiciel les ventes par ligne, les recopie dans un tableur de quatorze onglets, corrige « les lignes qui semblent fausses » et envoie le résultat. Les recettes déclarées pour 2026 diffèrent de 0,4 M€ des ventes enregistrées en comptabilité ; la différence n'est pas expliquée.
6. **Le transfert vers la comptabilité** : chaque mois, une personne de la direction administrative et financière extrait un fichier du progiciel, le corrige à la main dans un tableur (codes de lignes, ventes rejetées), puis le charge dans le progiciel comptable. Aucun total ne permet de vérifier que tout a été transféré ; les corrections ne laissent aucune trace.
7. **Les annulations de billets** : 40 comptes du progiciel peuvent annuler un billet et le rembourser, en espèces au guichet ou sur la carte du client.

| Titulaires des comptes qui peuvent annuler et rembourser | Comptes |
|---|---|
| Identifiants partagés des guichets des quatre ports, connus de tous les agents, saisonniers compris | 4 |
| Chefs (cheffes) d'escale | 4 |
| Agents du service des réservations par téléphone | 8 |
| Personnes de la DSI | 4 |
| Techniciens de l'ESN régionale qui maintient le progiciel | 6 |
| Saisonniers des quais de 2026 et de 2027, partis en septembre, dont les comptes sont restés actifs | 14 |

Le progiciel enregistre l'annulation et le compte utilisé, sans motif ; avec un identifiant partagé, on ne sait pas qui a annulé. De janvier à octobre, les annulations remboursées sont passées de 1 200 en 2025 à 2 400 en 2027. Personne ne les examine.

**C. Les réactions et la demande**

- **Mme Corinne BALMONTE, directrice administrative et financière** : « Les écarts de caisse sont des erreurs de saisie de l'été, pas des vols. Nos comptes sont justes : ce sont les tableaux de l'exploitation qui sont faux. »
- **Mme Clémence LANDREVIC, présidente-directrice générale** : « Le conseil d'administration du 20 janvier 2028 veut savoir si nos recettes sont sous contrôle. Un administrateur indépendant m'a demandé si le chiffre que nous déclarons au Département était fiable : en 2031, nous serons jugés aussi sur nos chiffres. Je veux une synthèse d'une page, pas le rapport. »

### ANNEXE 3.3 – Les navires connectés (note de M. Patrice LOUVERGNE, directeur de l'armement, et de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027)

**A. Ce qui est connecté à bord d'un transbordeur**

| Équipement | Fourni et maintenu par | Usage |
|---|---|---|
| Systèmes de navigation de la passerelle (radar, cartes électroniques, pilote automatique) | constructeur des équipements de passerelle | conduite du navire |
| Surveillance des moteurs et des installations (alarmes, températures, pressions) | constructeur du navire et motoriste | salle des machines et passerelle |
| Ordinateur de passerelle | constructeur des équipements de passerelle | mise à jour des cartes électroniques, manuels des équipements |
| Ordinateur du capitaine | DSI | messagerie, listes des passagers reçues par courriel avant chaque départ, documents de bord, tableurs |
| Caisses du bar et terminaux d'embarquement portables | DSI | ventes à bord, contrôle des billets |
| Wifi des passagers (depuis 2024) | prestataire choisi par la direction commerciale et marketing | accès des passagers à internet |
| Capteurs de consommation de carburant (essayés en 2027 sur deux transbordeurs, puis retirés ; installation envisagée sur les neuf navires) | motoriste | mesure de la consommation |

**B. Les constats**

- **Un seul réseau à bord.** Sur chacun des quatre transbordeurs, tous ces équipements, wifi des passagers compris, sont reliés au même réseau du bord, qui sort vers la terre par un seul boîtier de connexion au réseau mobile. En 2026, un technicien de l'ESN, venu dépanner une caisse, a remarqué que l'ordinateur du capitaine était visible depuis le wifi des passagers. En août 2027, un samedi, le wifi des passagers du *Ville-de-Quérel*, saturé, a bloqué les caisses du bar pendant une heure.
- **Des mots de passe partagés.** L'ordinateur du capitaine et l'ordinateur de passerelle s'ouvrent avec un compte commun, « passerelle », dont le mot de passe est le même sur les quatre transbordeurs et n'a pas changé depuis 2022 : il est connu des 18 équipages, saisonniers compris. Les terminaux d'embarquement et les tablettes n'ont aucun code ; deux ont été perdus en 2027, avec la liste des passagers du jour.
- **Des mises à jour par clé USB.** Les cartes électroniques et les logiciels des constructeurs sont mis à jour par clé USB, apportée par le technicien du constructeur ou préparée par un officier sur son ordinateur personnel. Les prises USB des ordinateurs de bord servent aussi à recharger les téléphones des équipages.
- **L'incident de mars 2027.** L'ordinateur de passerelle du *Pointe-de-Sablonne* a été infecté par un logiciel malveillant, introduit par une clé de mise à jour des cartes. Le radar et le pilote automatique n'ont pas été touchés, et le navire a continué de naviguer avec ses autres moyens, sans conséquence sur la navigation. Le constructeur a mis trois jours à réinstaller l'ordinateur. On ignore d'où venait la clé et si le logiciel malveillant a atteint d'autres équipements du réseau du bord.
- **Les liaisons avec la terre.** La connexion passe par le réseau mobile près des côtes et devient intermittente au large. Les listes des passagers sont envoyées au capitaine par courriel, sans chiffrement. À partir de l'été 2028, la plateforme ÉTRAVE synchronisera les terminaux et les caisses avec la terre à chaque escale.
- **Les constructeurs.** Leurs contrats ne disent rien des mises à jour de sécurité. Le motoriste prévient que ses équipements « ne sont pas conçus pour être reliés à un réseau partagé ».
- **Personne n'est responsable.** M. TESSELIN : « La DSI n'a pas la charge des navires : les systèmes de bord sont ceux des constructeurs, et nos 12 personnes travaillent à terre. » M. LOUVERGNE : « Mes capitaines sont des marins, pas des informaticiens : tout ce qui a un écran relève de la DSI. » Les capitaines appellent tantôt la DSI, tantôt le constructeur. Il n'existe ni responsable de la sécurité des systèmes d'information (RSSI) ni politique de sécurité, et la sécurité n'a jamais été abordée au comité de direction. Mme LANDREVIC envisage de créer un poste de RSSI en 2028 ; M. LOUVERGNE propose de le placer sous l'autorité du responsable de la DSI.
- **Une offre.** Un partenaire de QUINTRELLE Intégration propose « le Zero Trust clés en main pour les navires » : un boîtier à installer sur chaque transbordeur, « qui rend le navire sûr dès sa mise en service ».

**C. L'échelle d'évaluation des risques retenue par le comité de direction**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | faible : moins d'une fois en cinq ans | limitée : gêne pour l'équipage ou les passagers, sans retard de départ ni atteinte à des données |
| 2 | moyenne : au moins une fois en cinq ans | sérieuse : départs retardés, recettes perdues, données personnelles exposées |
| 3 | forte : au moins une fois par an, ou déjà survenu dans l'année | grave : sécurité du navire ou des passagers en jeu, navire immobilisé plusieurs jours, desserte des îles interrompue |

La criticité est le produit de la probabilité et de la gravité, de 1 à 9 : 6 ou plus, risque prioritaire ; 3 ou 4, risque à traiter ; 1 ou 2, risque à surveiller.

### ANNEXE 3.4 – Les terminaux et les habitants des îles (constats de Mme Nadège FOURCAILLE, directrice de l'exploitation, novembre 2027)

**A. Les terminaux, les bornes et les tablettes**

| Appareils | Nombre | Modèles | Usage |
|---|---|---|---|
| Terminaux d'embarquement portables | 90 | trois modèles, de deux fournisseurs | lecture des billets à la passerelle et à bord |
| Bornes de vente dans les ports | 12 | un modèle | vente de billets par carte bancaire |
| Tablettes | 18 | un modèle, d'un troisième fournisseur | chefs (cheffes) d'escale et agents de bord |
| **Total** | **120** | **cinq modèles** | |

- **Le renouvellement** : les appareils sont renouvelés par lots tous les trois ans, à la date prévue par le contrat d'achat, quel que soit leur état. Aucune donnée ne dit combien de temps ils fonctionneraient encore.
- **Les batteries** ne sont presque jamais changées : en été, un terminal de plus de deux ans tient quatre heures au lieu de dix, et les agents en changent en cours de journée.
- **Les pièces de rechange** : chaque port garde ses propres appareils de rechange, chargeurs et batteries, qui ne servent pas d'un modèle à l'autre.
- **Les appareils remplacés** sont stockés dans un local du siège : 70 appareils, dont les données (listes de passagers, identifiants) n'ont pas été effacées. L'inventaire n'est pas tenu : 8 appareils sont introuvables. Les 40 terminaux remplacés en 2028 pour ÉTRAVE (annexe 3.1) s'y ajouteront.
- **Les achats** ne comportent aucun critère de durée de vie, de réparabilité ou de reprise.

**B. Les habitants des îles**

- Quérel compte 5 200 habitants permanents et Sablonne 1 900. À Sablonne, un habitant sur trois a plus de 65 ans, et le réseau mobile ne couvre que le bourg.
- Hors saison, 70 % des billets des habitants des îles sont achetés au guichet, souvent le jour même du départ.
- Pour obtenir l'économie d'agents annoncée par QUINTRELLE Intégration (annexe 3.1), la direction envisage de fermer d'octobre à mars les guichets de Quérel et de Sablonne et de les remplacer par des bornes de paiement par carte.
- **M. Yves CALMARÈDE, président de l'association des habitants de Sablonne** (courrier d'octobre 2027) : « Une borne ne répond pas aux questions. Ma voisine a 82 ans : elle n'a ni téléphone portable ni carte bancaire, et elle va sur le continent pour se soigner. L'hiver, le bateau est notre seule route. »
- **Le Département**, par un courrier de novembre 2027, demande à la compagnie de maintenir un accès au service pour tous les habitants des îles, y compris ceux qui n'utilisent pas internet, et de lui présenter les mesures prévues.
- Le plan « Cap 2031 » retient l'accueil des habitants des îles parmi les critères de la qualité du service. Aucune instance de la compagnie ne traite des effets du numérique sur les habitants ni sur l'environnement.

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles sont limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; une violation de données qui présente un risque pour les personnes est notifiée à l'autorité de contrôle dans les 72 heures. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Architecture de confiance | *Le modèle Zero Trust*, avis scientifique et technique de l'ANSSI (2021) | Aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un réseau : chaque accès est vérifié. La démarche est progressive et complète la défense en profondeur. | Publié en 2021 |
| Cybersécurité des produits | Règlement (UE) 2024/2847 du 23 octobre 2024 (Cyber Resilience Act) | Exigences de cybersécurité pour les produits comportant des éléments numériques, à la charge des fabricants : sécurité dès la conception, gestion des vulnérabilités, mises à jour de sécurité. | Signalement des vulnérabilités activement exploitées et des incidents graves par les fabricants depuis le 11/09/2026 ; application générale à partir du 11/12/2027 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

Le plan « Cap 2031 » demande à la compagnie de prouver la qualité de son service, de sécuriser ses navires connectés et de garder la confiance des habitants des îles. Or le retour sur investissement de la plateforme ÉTRAVE repose sur un argumentaire de l'ESN que personne n'a contrôlé ; l'audit interne a trouvé une chaîne des recettes fragile, jusqu'au chiffre déclaré au Département ; les navires ont connu un premier incident informatique sans que personne en soit responsable ; et l'économie promise aux guichets inquiète les habitants des îles. Mme LANDREVIC vous demande de reprendre en main les coûts de la plateforme, de présenter l'audit des recettes au conseil d'administration et de fiabiliser cette chaîne, de sécuriser les navires connectés, puis de gérer durablement les terminaux sans fermer le service à ceux qui en dépendent. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – Les coûts et le retour sur investissement de la plateforme ÉTRAVE (2 points)**

a) Après avoir distingué les coûts directs, indirects et cachés d'un projet de système d'information, classez les coûts de la plateforme ÉTRAVE à partir de l'annexe 3.1. Appréciez ensuite le retour sur investissement « en deux ans » annoncé par QUINTRELLE Intégration : relevez deux gains surestimés, puis les coûts que l'argumentaire oublie, et indiquez, en sommes rondes, ce qu'ils changent au coût de départ et au délai de récupération. Aucun calcul actualisé n'est attendu.

b) Indiquez comment le contrôle de gestion du système d'information devrait suivre ce projet : le centre de responsabilité, le suivi par projet plutôt que par nature, et deux indicateurs à produire pour la direction générale, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.

**3.2 – La synthèse de l'audit de la chaîne des recettes (2 points)**

Rédigez, à l'attention du conseil d'administration, la synthèse de l'audit de la chaîne des recettes (20 lignes au maximum) : une appréciation d'ensemble ; trois constats, regroupés à partir des notes de l'annexe 3.2 B et hiérarchisés, chacun avec son risque ; trois recommandations, chacune avec son responsable et son échéance. La synthèse répond à l'objection de Mme BALMONTE. La démarche de l'audit n'est pas demandée, et aucune règle comptable n'est à mobiliser.

**3.3 – La fiabilisation du système d'information des recettes (1,5 point)**

Après avoir défini la piste d'audit, proposez trois contrôles qui fiabilisent le système d'information comptable et décisionnel des recettes, du terminal de vente au chiffre déclaré au Département : un contrôle automatique à la saisie, un rapprochement et une piste d'audit. Pour chacun, précisez le constat de l'annexe 3.2 auquel il répond, s'il est préventif ou détectif, et qui l'exerce. Aucune écriture et aucun audit légal ne sont attendus.

**3.4 – Les risques des navires connectés (2,5 points)**

a) Établissez, à partir de l'annexe 3.3, la cartographie des risques des navires connectés : quatre risques de natures différentes — une cybermenace, une défaillance opérationnelle, un risque réglementaire et un risque métier —, chacun formulé comme un événement redouté, appuyé sur un fait de l'annexe et évalué avec l'échelle de l'annexe 3.3 C.

b) Après avoir présenté les options de traitement d'un risque, retenez pour chacun des quatre risques une option, justifiée, et la mesure qui la met en œuvre. Aucun essai technique et aucun paramétrage d'équipement ne sont attendus.

**3.5 – L'architecture de confiance d'un transbordeur et les rôles dans la sécurité des navires (3 points)**

a) Après avoir montré en quoi le Zero Trust est un principe d'architecture et non un produit, proposez, à partir de l'annexe 3.3, l'architecture de confiance d'un transbordeur et de ses liaisons avec la terre : cloisonnement des réseaux du navire, authentification des équipages, chiffrement des terminaux et des liaisons. Appréciez au passage l'offre du partenaire de QUINTRELLE Intégration. Aucun paramétrage et aucune expertise technique des réseaux ne sont attendus.

b) Répartissez les rôles et les responsabilités dans la sécurité des navires entre la direction générale, le capitaine, un officier référent à bord, la DSI, un RSSI, QUINTRELLE Intégration et les constructeurs, puis donnez votre avis sur le rattachement du RSSI proposé par M. LOUVERGNE.

**3.6 – Les terminaux et l'accès des habitants des îles au service (2 points)**

a) Proposez, à partir de l'annexe 3.4, trois bonnes pratiques de gestion du cycle de vie des terminaux, des bornes et des tablettes, de l'achat à la fin de vie, chacune appuyée sur un constat. Aucun calcul d'empreinte n'est attendu.

b) Après avoir montré ce qu'apporte une gouvernance du système d'information orientée vers la RSE, proposez deux mesures qui garantissent l'accès des habitants des îles au service, puis montrez comment l'inclusion s'intègre à cette gouvernance, avec un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. La délégation de service public n'est pas à analyser sur le plan du droit.
