# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 62

**DOSSIER 2 – ORGANISER LES DONNÉES DES PROGRAMMES ET DES DONATEURS ET CAPITALISER LES SAVOIR-FAIRE (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 21, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en octobre 2027. KALIVÈNE est une association de solidarité internationale, régie par la loi de 1901, créée en 1984 à Lyon. Elle conduit des programmes de sécurité alimentaire, d'eau et d'assainissement et de transferts monétaires aux ménages dans douze pays d'Afrique et du Proche-Orient, à partir de quarante bases opérationnelles. En 2026, ses 96 projets ont accompagné 2,1 millions de personnes. Ses ressources se sont élevées à 148 M€, dont 110 M€ de fonds de 38 bailleurs institutionnels et 32 M€ de dons et legs de 210 000 donateurs. L'association emploie 250 salariés au siège de Lyon, 180 salariés expatriés et 2 400 salariés recrutés dans les pays d'intervention ; 600 bénévoles l'aident en France. Les organisations, les personnes et les données de ce cas sont fictives.

Le plan « KALIVÈNE 2030 », adopté en juin 2027 par le conseil d'administration, fixe quatre objectifs. Le premier est de piloter chaque projet, de la réponse à l'appel du bailleur jusqu'au rapport final, dans une plateforme unique, pour répondre plus vite et réduire les dépenses refusées par les bailleurs. Le deuxième est de capitaliser les savoir-faire acquis dans un pays et de les mettre à la disposition des autres. Le troisième est de fidéliser les donateurs réguliers et de porter les dons et legs de 32 M€ à 40 M€. Le quatrième est de protéger les équipes, les bénéficiaires et leurs données, avec un numérique sobre et adapté au terrain. Le système d'information s'est construit pays par pays : le siège dispose de ses propres outils, et chaque mission a ajouté les siens, souvent sur des liaisons lentes.

Vous êtes directeur (directrice) du support aux opérations de KALIVÈNE depuis mai 2027. Vous dirigez la logistique, les achats, les systèmes d'information et la sécurité des équipes, et vous rendez compte au directeur général, M. Bastien OLLIVRAC. Il vous demande trois travaux : aligner le système d'information sur « KALIVÈNE 2030 » et conduire le projet de plateforme (dossier 1) ; organiser les données des programmes et des donateurs et capitaliser les savoir-faire (dossier 2) ; piloter, fiabiliser, sécuriser et rendre plus sobre le système d'information des missions (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de KALIVÈNE et chiffres clés

KALIVÈNE est une association de solidarité internationale, régie par la loi de 1901, créée en 1984 à Lyon (Rhône), où se trouve son siège. Elle conduit trois types de programmes : la sécurité alimentaire, l'eau et l'assainissement, et les transferts monétaires aux ménages. Elle intervient dans douze pays d'Afrique de l'Ouest, d'Afrique centrale, d'Afrique de l'Est et du Proche-Orient, désignés dans ce cas par les lettres A à L ; chaque pays est une mission. Ses projets sont financés par des bailleurs institutionnels (agences publiques de coopération, organisations internationales, collectivités, fondations) et par des donateurs privés. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**La gouvernance**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale | membres de l'association |
| Conseil d'administration | quinze administrateurs bénévoles, présidé par une présidente bénévole, Mme Odile SARRANCOURT ; il a adopté le plan « KALIVÈNE 2030 » en juin 2027 |
| Direction générale | M. Bastien OLLIVRAC, directeur général salarié |
| Comité de direction | le directeur général et les directeurs (directrices) des opérations, de la collecte et de la relation avec les donateurs, des finances, des ressources humaines, et du support aux opérations |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Pays d'intervention et missions | douze pays, une mission par pays |
| Bases opérationnelles | quarante |
| Projets en cours | 96, financés par 38 bailleurs institutionnels |
| Personnes accompagnées | 2,1 millions |
| Transferts monétaires | versés à 160 000 ménages, par téléphone mobile ou en espèces |
| Donateurs actifs | 210 000, dont 90 000 donateurs réguliers par prélèvement mensuel |

**Les ressources en 2026 (148 M€)**

| Origine | Montant |
|---|---|
| Fonds des bailleurs institutionnels | 110 M€ |
| Dons et legs | 32 M€ ; objectif du plan : 40 M€ |
| Autres ressources | 6 M€ |

Les frais de fonctionnement du siège représentent 8 % des ressources ; ce ratio est suivi par les donateurs et par les bailleurs.

**L'effectif**

| Lieu | Effectif |
|---|---|
| Siège de Lyon | 250 salariés : opérations et qualité des programmes 70 ; collecte et relation avec les donateurs 55 ; finances 40 ; support aux opérations 45, dont systèmes d'information 19 ; ressources humaines 20 ; direction générale 20 |
| Missions | 180 salariés expatriés et 2 400 salariés recrutés dans les pays d'intervention, dont un(e) responsable informatique par mission, soit douze, recrutés par les missions et rattachés à leur chef de mission |
| Bénévoles | 600, en France |

**Le système d'information en quelques lignes**

En 2026, les dépenses du système d'information ont atteint 4,4 M€ : 2,9 M€ au siège et 1,5 M€ dans les missions.

- **Au siège** : progiciel de gestion comptable et financière ; outil de suivi des conventions de financement développé en 2011 par un bénévole (base de données locale, maintenue par une seule personne de la DSI) ; outil de gestion de la relation avec les donateurs, en ligne ; paie et gestion des ressources humaines externalisées ; messagerie et bureautique en ligne ; intranet de 2009, trois wikis et des disques partagés.
- **Dans les missions** : logiciel de comptabilité installé sur un poste par mission, dont les données sont envoyées chaque mois au siège par fichier ; application de collecte de données mobile (formulaires sur téléphones, synchronisés quand le réseau le permet) ; listes des bénéficiaires en tableurs ; serveur de fichiers local dans les grandes bases.
- **Connexions** : fibre au siège ; liaisons satellite ou réseau mobile dans les bases, avec des coupures fréquentes.
- **Parc** : 3 300 postes de travail et 1 900 téléphones.
- **Projet en cours** : la plateforme de gestion des projets et des conventions (projet TRAMÈDE), un progiciel en ligne paramétré par un intégrateur, qui remplacera l'outil de 2011.

**Organigramme simplifié (octobre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | conseil d'administration | présidente : Mme Odile SARRANCOURT |
| Conseil d'administration | direction générale | M. Bastien OLLIVRAC, directeur général |
| Directeur général | direction des opérations et de la qualité des programmes | Mme Hélène VAUDRESSE, directrice des opérations |
| | direction de la collecte et de la relation avec les donateurs | M. Florent CAMBELIER, directeur de la collecte |
| | direction des finances | Mme Nathalie ROUSTERGUE, directrice des finances |
| | direction des ressources humaines | M. Laurent MÉZIBAN, directeur des ressources humaines |
| | direction du support aux opérations : logistique, achats, systèmes d'information, sécurité des équipes | vous ; responsable des systèmes d'information (DSI du siège, 19 personnes) : M. Karim DELVEZAN |
| Directrice des opérations | douze missions (pays A à L), chacune dirigée par un chef (une cheffe) de mission | chefs de mission ; dans chaque mission, un(e) responsable informatique rattaché(e) au chef de mission |

### ANNEXE 2.1 – Les conventions et les indicateurs de résultats (note de Mme Clarisse VERDOLAIN, responsable de la qualité des programmes, septembre 2027)

**A. Ce que l'on constate aujourd'hui**

- **Les conventions sont mal reliées aux projets.** L'outil de suivi des conventions de 2011 contient environ 600 conventions enregistrées depuis 2011, dont 130 en cours, pour 96 projets en cours. Il ne connaît que le bailleur, le montant et les dates de chaque convention : les projets qu'elle finance sont écrits dans un champ de commentaire, quand ils le sont. Un même bailleur y figure parfois sous plusieurs noms ; une fondation y apparaît ainsi sous trois noms différents. Sans relire les conventions en PDF, personne ne peut dire quels projets sont financés par chacune des 130 conventions en cours, ni quelles conventions financent un projet donné.
- **Les indicateurs n'ont pas de définition commune.** Les 96 projets en cours suivent environ 1 400 indicateurs de résultats, choisis projet par projet dans le cadre logique remis au bailleur : on compte environ 900 libellés différents, et aucun n'a de définition écrite. L'indicateur « ménages ayant accès à l'eau potable », par exemple, est suivi dans trois pays, de trois façons :

| Mission | Ce qui est compté | Unité | Période |
|---|---|---|---|
| Pays A | ménages dont le point d'eau en état de marche est à moins de 500 mètres du logement | ménages | cumul depuis le début du projet |
| Pays D | personnes qui disposent d'au moins 15 litres d'eau par jour | personnes | chaque trimestre |
| Pays H | kits de traitement de l'eau à domicile distribués | kits | chaque mois |

Dans le rapport d'activité de 2026 présenté au conseil d'administration, ces trois valeurs ont été additionnées pour annoncer « 450 000 personnes ayant accès à l'eau potable ».

- **Des mesures sont saisies deux fois.** Dans la mission du pays A, les équipes des bases enregistrent les mesures dans l'application de collecte mobile ; la mission les recopie ensuite dans son tableur de suivi, où elle ajoute celles que d'autres bases lui envoient par courriel. En 2027, sur 200 mesures contrôlées, 30 y figuraient deux fois. D'autres mesures sont saisies sans période ou sans base, ou dans une autre unité que celle de la cible du projet.
- **Personne n'est chargé de ces définitions.** Chaque mission choisit ses indicateurs ; ni le siège ni les missions ne disposent d'une liste commune. Plusieurs bailleurs demandent désormais des indicateurs comparables d'un projet et d'un pays à l'autre.

**B. Les règles de gestion des conventions, des projets et des indicateurs**

- **RG1** – Un bailleur est identifié par un code ; on connaît son nom et son type (agence publique de coopération, organisation internationale, collectivité ou fondation). Un bailleur a signé une ou plusieurs conventions avec KALIVÈNE.
- **RG2** – Une convention est identifiée par un numéro ; on connaît son montant, sa devise, sa date de début et sa date de fin. Une convention est signée par un seul bailleur.
- **RG3** – Un projet est identifié par un code ; on connaît son intitulé, son secteur (sécurité alimentaire, eau et assainissement, transferts monétaires), sa date de début et sa date de fin. Une convention finance un ou plusieurs projets ; un projet est financé par une ou plusieurs conventions. Pour chaque projet qu'une convention finance, on connaît la part de la convention qui lui est affectée, en pourcentage.
- **RG4** – Un pays est identifié par sa lettre (A à L) ; on connaît sa région et sa langue de travail. Un projet se déroule dans un seul pays ; un pays accueille un ou plusieurs projets.
- **RG5** – Un indicateur de résultat est identifié par un code ; on connaît son libellé, sa définition et son unité. Un projet suit un ou plusieurs indicateurs ; un indicateur peut n'être encore suivi par aucun projet. Pour chaque indicateur qu'il suit, un projet a une cible.
- **RG6** – Une mesure est identifiée par un numéro ; on connaît la période qu'elle couvre, la base opérationnelle où elle a été relevée, sa valeur et sa date de saisie. Une mesure porte sur un seul indicateur et concerne un seul projet ; un indicateur ou un projet peut n'avoir encore aucune mesure.

### ANNEXE 2.2 – Les donateurs réguliers de 2024 à 2026 (données de la direction de la collecte et de la relation avec les donateurs, septembre 2027)

Conventions : un donateur régulier donne chaque mois, par prélèvement. Le **taux d'arrêt** d'une année est le nombre d'arrêts de l'année rapporté au nombre de donateurs réguliers au 1er janvier.

**A. Les donateurs réguliers et leurs mouvements (chiffres publiés)**

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| Donateurs réguliers au 1er janvier | 82 000 | 90 000 | 90 000 |
| Nouveaux donateurs réguliers | 20 000 | 18 000 | 22 500 |
| dont recrutés dans la rue | 8 000 | 9 000 | 12 000 |
| Arrêts | 12 000 | 18 000 | 22 500 |
| Donateurs réguliers au 31 décembre | 90 000 | 90 000 | 90 000 |
| Taux d'arrêt | environ 15 % | 20 % | 25 % |
| Courriers et appels de sollicitation reçus par un donateur régulier dans l'année (moyenne) | 10 | 11 | 12 |

En 2026, les dons réguliers ont rapporté environ 16 M€.

**B. Les arrêts de 2026 selon l'ancienneté du donateur**

| Ancienneté du donateur au moment de l'arrêt | Part des arrêts de 2026 | Part des donateurs réguliers au 1er janvier 2026 |
|---|---|---|
| moins d'un an | 50 % | 15 % |
| d'un an à trois ans | 30 % | 35 % |
| plus de trois ans | 20 % | 50 % |

**C. Les arrêts de 2026 selon le canal de recrutement**

| Canal de recrutement | Donateurs réguliers au 1er janvier 2026 | Arrêts en 2026 | Taux d'arrêt | Don mensuel moyen |
|---|---|---|---|---|
| Rue (recruteurs d'un prestataire) | 30 000 | 10 500 | 35 % | 10 € |
| Téléphone (centre d'appels du même prestataire) | 20 000 | 5 000 | 25 % | 15 € |
| En ligne (site et campagnes de l'association) | 25 000 | 4 000 | 16 % | 20 € |
| Courrier et autres | 15 000 | 3 000 | 20 % | 15 € |
| **Ensemble** | **90 000** | **22 500** | **25 %** | **environ 15 €** |

**D. Les arrêts de 2026 selon le montant du don mensuel**

| Don mensuel | Part des donateurs réguliers au 1er janvier 2026 | Taux d'arrêt |
|---|---|---|
| moins de 10 € | 30 % | 35 % |
| de 10 à 20 € | 45 % | 25 % |
| plus de 20 € | 25 % | 13 % |

**E. Les motifs d'arrêt connus**

Un motif n'est connu que pour 40 % des arrêts de 2026 : ceux des donateurs qui ont appelé ou écrit pour arrêter leur don. Une stagiaire a classé ces motifs à la main, à partir des notes des conseillers : difficultés financières, 35 % ; prélèvement rejeté ou changement de banque, 20 % ; trop de sollicitations, 15 % ; désaccord avec l'association ou perte de confiance, 10 % ; décès ou déménagement, 10 % ; autres motifs, 10 %.

**F. Comment ces chiffres sont produits, et ce que l'on en sait**

- **La production.** Chaque mois, la chargée d'études de la direction de la collecte exporte de l'outil de gestion de la relation avec les donateurs la liste des donateurs réguliers et de leurs prélèvements. Elle y ajoute, dans un tableur, les fichiers des nouveaux donateurs que le prestataire de recrutement envoie chaque semaine et le relevé des prélèvements rejetés transmis par la banque, puis elle compte les arrêts. Les tableaux sont présentés au comité de direction une fois par an.
- **La définition de l'arrêt a changé en 2025.** Jusqu'en 2024, seul le donateur qui demandait l'arrêt de son prélèvement était compté. Depuis le 1er janvier 2025, le donateur dont trois prélèvements de suite ont été rejetés l'est aussi : environ 3 000 arrêts par an relèvent de ce second cas. Les chiffres de 2024 n'ont pas été recalculés.
- **Des donateurs figurent deux fois.** Le prestataire tient ses propres fichiers des donateurs qu'il recrute, importés chaque semaine dans l'outil : un donateur déjà connu de l'association, qui donne en ligne par exemple, reçoit une seconde fiche s'il est recruté dans la rue. En 2026, un nettoyage a clôturé 1 500 fiches en double, qui ont été comptées comme des arrêts.
- **Les motifs sont saisis en texte libre.** Les conseillers notent ce que dit le donateur avec leurs propres mots : « trop de courriers », « sollicité sans arrêt » et « trop de papier » désignent le même motif. Pour 60 % des arrêts, aucun motif n'est connu.

**G. L'affirmation de M. Florent CAMBELIER, directeur de la collecte, au comité de direction du 21 septembre 2027**

« Nos donateurs partent parce que nous les sollicitons trop ; il suffit d'envoyer moins de courriers. »

**H. Le projet de score du prestataire de recrutement**

Le prestataire propose de calculer chaque mois, pour chaque donateur régulier, un « score de risque d'arrêt », à partir de l'historique de ses dons, de ses prélèvements rejetés et de ses contacts avec l'association (courriers reçus, appels, courriels ouverts). Il y ajouterait des données qu'il achète sur le quartier de résidence (revenu moyen et âge moyen des habitants). Les donateurs dont le score est le plus élevé ne recevraient plus de courriers de sollicitation ; le prestataire appellerait les autres pour leur proposer d'augmenter leur don. Le modèle serait construit et hébergé par le prestataire, qui n'en communique pas le détail. Le prestataire est rémunéré pour chaque donateur qu'il recrute et pour chaque don qu'il fait augmenter.

### ANNEXE 2.3 – Que vaut le fichier des donateurs ? (données de la direction de la collecte, propositions reçues et extraits du comité de direction du 5 octobre 2027)

**A. Le fichier des donateurs**

- L'outil de gestion de la relation avec les donateurs contient les fiches de 210 000 donateurs actifs et d'environ 300 000 anciens donateurs : coordonnées postales, téléphone et courriel, historique des dons depuis 1995, coordonnées bancaires des 90 000 donateurs réguliers, projets ou pays qui les intéressent, préférences de contact.
- Un donateur régulier donne en moyenne 15 € par mois, soit environ 180 € par an. Les legs viennent presque tous de donateurs fidèles depuis plus de dix ans.
- Recruter un donateur régulier coûte environ 150 € dans la rue, 100 € par téléphone et 60 € en ligne ; en 2026, le recrutement des 22 500 nouveaux donateurs réguliers a coûté environ 2,6 M€.
- En 2026, 8 % des courriers envoyés aux donateurs sont revenus avec la mention « n'habite pas à l'adresse indiquée ».
- Le prestataire de recrutement garde dans ses propres fichiers une copie des fiches des donateurs qu'il a recrutés.

**B. Deux propositions**

- **L'échange.** Une association française d'aide à l'enfance, dont les donateurs ressemblent à ceux de KALIVÈNE, propose d'échanger 50 000 adresses de donateurs : chacune enverrait une fois un appel au don aux 50 000 donateurs de l'autre. Elle assure que ses échanges passés lui ont apporté de nouveaux donateurs « pour un coût dix fois plus faible que le recrutement dans la rue ».
- **La location.** Le prestataire de recrutement propose de « louer » le fichier à d'autres organisations, pour des envois ponctuels, contre environ 20 k€ par an : « Le fichier ne sortirait pas de chez vous ; nous ferions les envois nous-mêmes. »

**C. Extraits du comité de direction du 5 octobre 2027**

**M. Florent CAMBELIER, directeur de la collecte** : « Ce fichier, c'est notre premier capital : quarante ans de confiance. L'échange nous apporterait des donateurs à bas coût, la location des recettes sans effort. »

**Mme Nathalie ROUSTERGUE, directrice des finances** : « 20 k€ par an, c'est peu à côté de ce que rapportent les dons réguliers. »

**M. Bastien OLLIVRAC, directeur général** : « Deux administratrices m'ont écrit. Elles rappellent que nos donateurs nous ont confié leurs coordonnées pour soutenir nos programmes, et non pour recevoir les courriers d'autres organisations, et qu'en 2025 une autre association a perdu des donateurs après un écho dans la presse sur l'échange de son fichier. »

**Mme Agathe POLMIÈRE, déléguée à la protection des données** (invitée) : « Avant toute décision, il faut relire ce que nous avons annoncé aux donateurs quand nous avons recueilli leurs données. »

### ANNEXE 2.4 – Les savoir-faire dispersés (note de Mme Clarisse VERDOLAIN, responsable de la qualité des programmes, et témoignages recueillis en septembre 2027)

**A. La note de la responsable de la qualité des programmes**

- **Les rapports et les évaluations.** Depuis 2015, les projets clos ont produit environ 250 rapports finaux et 120 évaluations, en français, en anglais ou en arabe. Ils sont rangés en PDF dans les disques partagés des missions et du siège, sans classement par secteur ni par technique ; on ne peut les chercher que par le nom des fichiers.
- **Les wikis.** Trois wikis ont été ouverts : eau et assainissement (2014), sécurité alimentaire (2016) et transferts monétaires (2021). Les deux premiers ne sont plus mis à jour depuis 2019 ; le troisième est tenu par deux personnes du siège, en français.
- **L'intranet de 2009.** Il publie les notes de la direction et les procédures du siège. Il reçoit environ 150 connexions par mois, presque toutes depuis le siège ; ses pages, lourdes, s'ouvrent mal sur les liaisons des bases.
- **Les échanges.** Les échanges techniques les plus utiles se font par courriel ou par messagerie instantanée, entre collègues qui se connaissent ; ils restent dans les boîtes de chacun.
- **Les équipes.** Les salariés expatriés changent de poste ou de pays tous les douze à dix-huit mois. Les 2 400 salariés nationaux restent bien plus longtemps ; beaucoup, très expérimentés, sont peu à l'aise à l'écrit en français, et certains ne lisent pas l'anglais. Trois missions travaillent en anglais et deux en arabe.
- **Le terrain.** Les bases sont reliées par satellite ou par le réseau mobile, avec des coupures fréquentes ; les équipes de terrain travaillent surtout sur des téléphones.
- **La plateforme TRAMÈDE**, en cours de déploiement, gérera pour chaque projet ses conventions, ses indicateurs et son suivi ; on pourra y joindre des documents à chaque projet, et elle propose un mode hors connexion sur téléphone.
- Personne n'est chargé de la capitalisation, dont le plan « KALIVÈNE 2030 » fait pourtant son deuxième objectif.

**B. Témoignages**

**Mme Mariam TOUNKARIA, ingénieure de l'eau de la mission du pays F** : « En 2026, j'ai passé trois mois à étudier les nappes d'une zone de socle rocheux, pour implanter des forages. En mars 2027, lors d'un atelier régional, j'ai appris par hasard que la mission du pays A avait mené une étude presque identique en 2023, avec la même méthode. Son rapport était dans le disque partagé de la mission, sous le nom "Rapport final v3 def". »

**Mme Rana KESSALI, responsable de programme de la mission du pays K** : « Nos équipes ont mis au point une façon de verser les transferts monétaires dans des camps sans réseau. Une mission d'Afrique de l'Est s'y est intéressée : je l'ai expliquée au téléphone, puis j'ai envoyé un document en arabe que personne n'a pu lire là-bas. Écrire un guide en français ? Personne ici n'en a le temps, et notre français écrit n'est pas assez bon. »

**Un animateur communautaire de la mission du pays A, salarié depuis douze ans** : « Je sais faire accepter un point d'eau par un village : qui il faut voir d'abord, comment partager la gestion du point d'eau. Je l'ai appris en regardant les anciens, et je peux le montrer. L'écrire, c'est autre chose. »

**Un chef de mission expatrié, arrivé en juillet 2027** : « J'ai trouvé l'intranet, deux wikis vides et des milliers de fichiers. J'ai fini par appeler mon prédécesseur. »

### ANNEXE 2.5 – Trois propositions d'un administrateur (courriel de M. Thibaut LORANCHET, administrateur bénévole, à M. Bastien OLLIVRAC, août 2027, et faits recueillis par la direction des opérations)

**A. Le courriel**

« Monsieur le directeur général,

Voici trois idées pour moderniser KALIVÈNE.

1. **Des transferts monétaires en jetons stables.** Versons une partie des transferts monétaires en jetons adossés à l'euro, émis sur une chaîne de blocs publique. Chaque euro serait suivi, du compte de l'association jusqu'au téléphone du ménage, et les frais seraient plus faibles que les 2 à 3 % du montant que prélèvent aujourd'hui les opérateurs de paiement mobile.
2. **Des dons en cryptoactifs.** Acceptons les dons en cryptoactifs sur notre site : de jeunes donateurs aisés le demandent, et d'autres organisations le font déjà.
3. **Des jetons non fongibles pour nos grands donateurs.** Offrons à nos 400 grands donateurs des jetons non fongibles illustrés par les plus belles photos de nos programmes : des enfants au point d'eau, des femmes au marché. Ce serait un souvenir unique, qu'ils pourraient revendre.

Enfin, avec la blockchain, tout sera inscrit pour toujours : elle rendra nos comptes incontestables. »

**B. Les faits recueillis par la direction des opérations**

- En 2026, les transferts monétaires ont été versés à 160 000 ménages, par téléphone mobile ou en espèces. Dans la mission du pays A, 70 % des ménages bénéficiaires n'ont qu'un téléphone simple, sans accès à internet, et les commerçants des marchés n'acceptent que la monnaie locale.
- Sur une chaîne de blocs publique, chaque paiement est visible de tous et reste inscrit sans limite de durée.
- En 2026, trois donateurs, sur 210 000, ont demandé à donner en cryptoactifs.
- Les photos des programmes montrent des bénéficiaires, souvent des enfants, que l'on peut reconnaître.

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes, limitées à ce qui est nécessaire à ces finalités (minimisation), conservées pendant une durée limitée et protégées contre la perte et l'accès non autorisé ; le délégué à la protection des données conseille l'organisation et contrôle le respect du règlement ; aucune analyse juridique n'est attendue |
| Crypto-actifs | règlement (UE) 2023/1114 sur les marchés de crypto-actifs (MiCA), applicable depuis le 30/12/2024 ; ses dispositions sur les jetons se référant à des actifs et sur les jetons de monnaie électronique s'appliquent depuis le 30/06/2024 | il encadre l'offre au public de crypto-actifs, l'émission de jetons qui visent une valeur stable, dont les jetons de monnaie électronique, qui se réfèrent à une seule monnaie officielle et dont l'émetteur doit être agréé, ainsi que l'agrément des prestataires de services sur crypto-actifs (conservation pour le compte de clients, échange contre des fonds…) ; depuis le 02/07/2026, seuls les prestataires agréés selon MiCA peuvent exercer en France ; les crypto-actifs uniques et non fongibles sont exclus de son champ |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués – Vocabulaire* (2e édition) | norme de vocabulaire : elle définit les termes du domaine (registre distribué, bloc, nœud, consensus, contrat intelligent, jeton…) ; ce n'est ni une norme d'exigences ni une solution |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité des données, les métadonnées, les données de référence) autour de la gouvernance des données |

### Travail à faire

Le plan « KALIVÈNE 2030 » demande à l'association de rendre compte des résultats de ses projets, de fidéliser ses donateurs réguliers et de mettre les savoir-faire d'un pays à la disposition des autres. Or les conventions ne sont pas reliées aux projets et un même indicateur se mesure de trois façons ; les arrêts de dons augmentent sans que personne ne sache bien pourquoi ; le fichier des donateurs suscite des propositions ; les savoir-faire restent dans les têtes, les disques partagés et les messageries ; et un administrateur propose de recourir à la chaîne de blocs. M. OLLIVRAC vous demande d'organiser les données des conventions et des indicateurs, d'analyser les arrêts de dons, d'éclairer la décision sur le fichier des donateurs, de proposer un dispositif de capitalisation des savoir-faire entre pays et de répondre à l'administrateur. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Les données des conventions, des projets et des indicateurs (3,5 points)**

a) À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des conventions, des projets et des indicateurs, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez. Aucune requête n'est attendue.

b) Après avoir défini le dictionnaire des données, proposez le contenu d'un dictionnaire commun des indicateurs de résultats : ses rubriques, puis l'exemple de l'indicateur « ménages ayant accès à l'eau potable » rempli à partir de l'annexe 2.1 A. Proposez ensuite deux règles de qualité des mesures, chacune rattachée à une dimension de la qualité des données et à un constat de l'annexe 2.1 A.

**2.2 – L'analyse des arrêts de dons (3 points)**

a) Décrivez la chaîne de traitement des données qui produit l'analyse des arrêts de dons, de la collecte à la restitution, en montrant à chaque étape une limite de l'annexe 2.2 qu'elle doit traiter.

b) Formulez trois constats argumentés tirés de l'annexe 2.2, puis appréciez l'affirmation de M. CAMBELIER. Indiquez enfin la représentation visuelle qui montrerait le mieux au comité de direction les arrêts selon l'ancienneté et le canal de recrutement, et justifiez-la. Aucun calcul statistique n'est attendu.

c) Après avoir distingué l'analyse descriptive et l'analyse prédictive, appréciez le projet de score de l'annexe 2.2 H : deux apports, deux biais possibles et deux conditions d'usage. Aucun développement d'algorithme n'est attendu.

**2.3 – La valeur du fichier des donateurs (1,5 point)**

a) Montrez, à partir de l'annexe 2.3, en quoi le fichier des donateurs est un actif immatériel de KALIVÈNE, et présentez trois risques qu'il porte.

b) Appréciez les propositions d'échange et de location du fichier au regard de sa valeur, de l'éthique et de la confiance des donateurs, en situant en principe le RGPD (annexe 2.6), puis concluez. Aucune analyse juridique et aucun calcul de valeur ne sont attendus.

**2.4 – La capitalisation des savoir-faire entre pays (3,5 points)**

a) Après avoir distingué connaissances tacites et connaissances explicites, proposez, à partir de l'annexe 2.4, l'architecture fonctionnelle d'un dispositif de capitalisation des savoir-faire entre pays, en vous appuyant sur le modèle SECI, et précisez qui pilote, anime et alimente ce dispositif.

b) Indiquez comment ce dispositif s'intègre aux outils existants (disques partagés, intranet, wikis, messagerie) et à la plateforme TRAMÈDE, en précisant le sort de chacun : conservé, transformé ou abandonné. Une gestion électronique des documents (GED) et des forums peuvent être proposés.

c) Proposez trois leviers d'appropriation du dispositif, adaptés à des équipes multilingues, mobiles et mal connectées. La gestion des compétences n'est pas à traiter.

**2.5 – Les registres distribués (1,5 point)**

Après avoir expliqué le fonctionnement d'un registre distribué (registre partagé, consensus, chaîne publique ou à permission), classez les trois propositions de M. LORANCHET (annexe 2.5) dans la typologie des applications (traçabilité, certification, finance décentralisée, jetons non fongibles) et donnez pour chacune un avis motivé. Corrigez enfin son affirmation sur les comptes de l'association. Aucun développement, aucun contrat intelligent et aucun traitement comptable ou fiscal des jetons ne sont attendus.
