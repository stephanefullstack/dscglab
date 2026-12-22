# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 115

**DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 39, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. ROVANDIS est un groupe de location de matériel aux professionnels du bâtiment, des travaux publics, de l'industrie et de l'événementiel, fondé en 1978 et dont le siège est à Orvaucelle, une ville du nord de la France. La société mère est une société anonyme dont les actions sont cotées sur un marché réglementé depuis 2012 ; la famille fondatrice détient 38 % du capital. Le groupe a racheté en 2025 un loueur spécialisé dans les nacelles et les groupes électrogènes, puis en 2026 un loueur de bâtiments modulaires, qui sont devenus deux filiales. Il loue un parc de 150 000 matériels à 70 000 clients actifs depuis 290 agences en France. En 2027, il a réalisé un chiffre d'affaires consolidé de 760 M€ et employé en moyenne 4 100 collaborateurs. Dans le champ de la directive européenne sur la publication d'informations en matière de durabilité, il publie un état de durabilité conforme aux ESRS depuis l'exercice 2024. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « ROVANDIS 2031 », adopté par le conseil d'administration en décembre 2027, fixe quatre objectifs. Le premier est d'intégrer les deux filiales et d'offrir à chaque client un service unique, quel que soit le réseau. Le deuxième est d'augmenter le taux d'utilisation du parc et de développer la location connectée. Le troisième est de réduire l'empreinte environnementale du parc et de fiabiliser les données de durabilité. Le quatrième est de sécuriser les données et les systèmes. Le système d'information comprend trois logiciels de gestion de la location (un par réseau : réservations, contrats, facturation), un progiciel de gestion intégré pour la comptabilité et les achats, un outil de gestion de la relation client, une plateforme télématique en mode SaaS qui reçoit les données des boîtiers installés sur 55 % des matériels, un logiciel de gestion des ateliers de maintenance, un portail et une application pour les clients, un entrepôt de données et des tableurs pour le reporting de durabilité. La direction des systèmes d'information du groupe compte 65 personnes au siège ; 18 informaticiens restent rattachés aux deux filiales ; les dépenses du système d'information se sont élevées à environ 24 M€ en 2027.

Vous êtes consultant(e) senior dans un cabinet de conseil en management des systèmes d'information. Le président-directeur général de ROVANDIS est M. Frédéric LANCERVAL ; la directrice générale déléguée, Mme Sophie TARDAVEL, a confié à votre cabinet une mission d'appui au directeur des systèmes d'information du groupe, M. Yannick GALVERDIN. Elle vous demande trois travaux : orienter, organiser et faire évoluer le système d'information (dossier 1) ; modéliser, analyser et gouverner les données et revoir le pilotage (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe ROVANDIS et chiffres clés

ROVANDIS est un groupe de location de matériel aux professionnels du bâtiment, des travaux publics, de l'industrie et de l'événementiel, fondé en 1978 ; son siège est à Orvaucelle, une ville du nord de la France. La société mère est une société anonyme dont les actions sont cotées sur un marché réglementé depuis 2012 ; la famille fondatrice détient 38 % du capital. Le groupe est dirigé par M. Frédéric LANCERVAL, président-directeur général, et par Mme Sophie TARDAVEL, directrice générale déléguée, entourés d'un comité exécutif. M. Yannick GALVERDIN est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les trois réseaux du groupe**

| Réseau | Activité | Entrée dans le groupe |
|---|---|---|
| ROVANDIS (réseau historique) | matériel généraliste : engins de terrassement, chariots, outillage | dès la fondation, en 1978 |
| SELMORAC Élévation | nacelles et groupes électrogènes | filiale rachetée en 2025 |
| MORLEVANT Modulaire | bâtiments modulaires | filiale rachetée en 2026 |

Les trois réseaux livrent les matériels sur les chantiers et les entretiennent dans des ateliers de maintenance.

**ROVANDIS en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Parc loué | 150 000 matériels, dont 55 % équipés d'un boîtier télématique |
| Clients actifs | 70 000 |
| Agences | 290, en France |
| Chiffre d'affaires consolidé | 760 M€ |
| Collaborateurs (effectif moyen) | 4 100 |
| Direction des systèmes d'information (DSI) du groupe | 65 personnes, au siège |
| Informaticiens rattachés aux deux filiales | 18 |
| Dépenses du système d'information | environ 24 M€ |

**Le système d'information en quelques lignes**

- trois logiciels de gestion de la location, un par réseau (réservations, contrats, facturation) ;
- un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ;
- un outil de gestion de la relation client ;
- une plateforme télématique en mode SaaS, fournie par TRAMELYS, qui reçoit les données des boîtiers installés sur les matériels (heures de fonctionnement, position, consommation, alertes) ;
- un logiciel de gestion des ateliers de maintenance ;
- un portail et une application pour les clients ;
- un entrepôt de données et des tableurs pour le reporting de durabilité.

**Le plan « ROVANDIS 2031 » (décembre 2027)**

1. Intégrer les deux filiales et offrir à chaque client un service unique, quel que soit le réseau.
2. Augmenter le taux d'utilisation du parc et développer la location connectée.
3. Réduire l'empreinte environnementale du parc et fiabiliser les données de durabilité.
4. Sécuriser les données et les systèmes.

**La durabilité**

Dans le champ de la directive européenne sur la publication d'informations en matière de durabilité, le groupe publie un état de durabilité conforme aux ESRS depuis l'exercice 2024.

### ANNEXE 1.2 – Un système d'information en trois morceaux (note de M. Yannick GALVERDIN au comité exécutif, février 2028)

**A. Les trois réseaux et leurs logiciels de gestion de la location**

| Réseau | Agences | Logiciel de gestion de la location | Données des boîtiers télématiques |
|---|---|---|---|
| ROVANDIS (réseau historique) | 220 | logiciel installé au siège en 2011, maintenu par son éditeur | reçues chaque nuit par le logiciel |
| SELMORAC Élévation | 50 | progiciel en mode SaaS d'un autre éditeur, choisi par la filiale en 2019 | consultées sur la plateforme de TRAMELYS ; heures de fonctionnement ressaisies au retour du matériel |
| MORLEVANT Modulaire | 20 | logiciel développé par les informaticiens de la filiale, installé dans un local de son siège | aucun matériel équipé |
| **Total** | **290** | | |

**B. Constats**

- **Des clients en triple** : les trois logiciels ne partagent ni les clients ni les matériels. Un client national qui loue dans les trois réseaux a trois comptes, trois tarifs et reçoit trois factures. En 2027, 40 grands comptes nationaux ont demandé une facture unique ; aucun réseau ne sait la leur fournir.
- **Des matériels ressaisis** : environ 600 matériels changent de réseau chaque mois (une nacelle de SELMORAC Élévation prêtée à une agence du réseau historique, par exemple) ; chaque transfert est ressaisi à la main dans deux logiciels.
- **Une télématique à moitié exploitée** : les données des boîtiers n'alimentent que le logiciel du réseau historique ; ni les filiales, ni les ateliers, ni la direction de la durabilité ne les reçoivent automatiquement.
- **Des projets sans priorités communes** : chacun lance le sien.

| Projet | Demandé par | Objet | Situation en février 2028 |
|---|---|---|---|
| Tarification dynamique par IA | direction commerciale | ajuster chaque jour les prix de location selon la demande et la disponibilité, par un outil d'apprentissage automatique | maquette achetée par la direction commerciale sans consulter la DSI |
| Applications mobiles des filiales | directeurs des deux filiales | une application propre à chaque filiale, en plus de celle du groupe | SELMORAC Élévation développe la sienne avec un prestataire |
| Outil de reporting de durabilité | direction de la durabilité | remplacer les tableurs | devis demandés directement par la direction de la durabilité |
| Portail client unique | direction commerciale | un seul portail pour les trois réseaux | équipe produit créée hors de la DSI (annexe 1.3) |
| Logiciel commun de gestion de la location | DSI | un seul logiciel pour les trois réseaux | étude non lancée, faute de temps |

- **Un schéma directeur périmé** : le dernier schéma directeur couvre 2021-2024 ; il a été établi avant les deux rachats et n'a jamais été révisé. Devenu une liste de 45 projets, dont 12 ont été réalisés, il ne dit rien de « ROVANDIS 2031 ».
- **Une DSI saturée** : en 2027, environ 70 % du temps des équipes études et projets a été consacré à la maintenance et aux demandes urgentes.
- **Ma demande** : « Je découvre les projets quand arrivent les factures. Le comité exécutif veut adopter en décembre 2028 un schéma directeur 2029-2031 : il doit dire ce que nous faisons, dans quel ordre, et ce que nous ne faisons pas. »

Aucun calcul de rentabilité ni aucune analyse stratégique générale du secteur de la location ne sont attendus.

### ANNEXE 1.3 – Qui fait quoi dans l'informatique du groupe ? (organigramme simplifié et constats de la DSI, février 2028)

**A. Organigramme simplifié**

| Équipe | Effectif | Rattachement | Missions |
|---|---|---|---|
| Direction des systèmes d'information du groupe | 65 | M. Yannick GALVERDIN, rattaché à la directrice générale déléguée | direction (3) ; études : logiciel du réseau historique, PGI, relation client, entrepôt de données (20) ; production : serveurs, réseau, postes de travail, sécurité (22, dont la responsable de la sécurité du SI) ; assistance aux utilisateurs (12) ; projets (8) |
| Informaticiens de SELMORAC Élévation | 12 | directeur de SELMORAC Élévation | logiciel de gestion de la location en mode SaaS, postes de travail, application mobile de la filiale |
| Informaticiens de MORLEVANT Modulaire | 6 | directeur de MORLEVANT Modulaire | logiciel développé par la filiale, serveurs de son siège, postes de travail |
| Équipe produit du portail client | 6 (2 salariés de la direction commerciale et 4 consultants d'un prestataire) | directeur commercial du groupe, depuis 2027 | conception et évolutions du futur portail client unique |

**B. Constats**

- Chaque filiale choisit seule ses outils : SELMORAC Élévation a souscrit en 2026 sa propre messagerie et son propre outil de relation client ; MORLEVANT Modulaire héberge ses serveurs dans un local de son siège. La DSI du groupe n'en est informée qu'après coup.
- La responsable de la sécurité du SI, Mme Agnès PELTRAND, est rattachée au responsable de la production, dont elle contrôle elle-même les changements. Son périmètre ne couvre pas les deux filiales. En 2027, elle a demandé des moyens pour sensibiliser les agences ; le responsable de la production les a affectés au renouvellement des serveurs.
- Personne n'est responsable des données de durabilité, collectées dans des tableurs par la direction de la durabilité, ni des données télématiques, que chaque direction extrait de la plateforme selon ses besoins.
- L'équipe produit du portail travaille sans la DSI : elle a choisi seule son hébergement et ses outils.
- Les demandes des métiers arrivent par courriel ou par téléphone et sont arbitrées au cas par cas par M. GALVERDIN ; 140 demandes sont en attente. Aucune instance commune à la DSI, aux métiers et aux filiales n'existe.

La gestion des compétences et le droit du travail ne sont pas à traiter.

### ANNEXE 1.4 – La location connectée (note de Mme Isabelle VARNESSON, directrice des opérations du groupe, février 2028)

**A. Le projet, prévu pour le second semestre 2029**

- **Facturation à l'usage réel** : pour les matériels équipés, le client paiera les heures de fonctionnement mesurées par le boîtier, au lieu d'un prix par jour de location.
- **Réservation et restitution en libre-service** : le client réservera sur le portail, retirera le matériel dans une zone dédiée de l'agence ou le recevra sur son chantier, sans passer au comptoir, et déclarera lui-même la restitution sur le portail.
- **Alertes de maintenance** : le boîtier signalera les seuils d'heures atteints et les défauts ; l'alerte sera transmise au logiciel de gestion des ateliers, qui planifiera l'intervention.

**B. Le travail aujourd'hui**

- **Agents de comptoir** : ils préparent chaque contrat à la main, en une quinzaine de minutes, vérifient le matériel au départ et au retour et remplissent un bon de retour papier.
- **Techniciens d'atelier** : ils interviennent quand un client signale une panne ; l'entretien périodique est planifié sur des relevés de compteur faits au retour.
- **Service de facturation** : il rapproche les bons de retour papier des contrats et des relevés de compteur ; les factures partent une dizaine de jours après la restitution.
- **Contestations** : en 2027, environ 4 % des factures de matériels équipés ont été contestées sur les heures facturées ; le client et l'agence n'ont pas de mesure commune à laquelle se référer.

**C. Ce que j'entends dans les agences**

- « Si le client réserve et rend seul, à quoi servons-nous ? » (un agent de comptoir)
- « Une alerte reçue à trois heures du matin, qui la traite ? » (un chef d'atelier)
- « Demain, la facture dépendra d'un chiffre envoyé par un boîtier. Si le chiffre est faux, qui paie ? » (la responsable de la facturation)

Aucune écriture, aucune règle comptable et aucun droit de la location ne sont attendus.

### ANNEXE 1.5 – Le projet de contrat avec TRAMELYS (extraits commentés par la DSI, février 2028)

TRAMELYS fournit la plateforme télématique en mode SaaS au réseau historique depuis 2022 ; les matériels équipés de SELMORAC Élévation y sont rattachés depuis 2025, dans le cadre de ce même contrat. Le projet de nouveau contrat couvre 2029-2033 et s'étend aux trois réseaux ; l'abonnement serait d'environ 90 000 € par mois. Avec la location connectée, la facturation des matériels équipés dépendra des données de la plateforme.

| Extrait du projet de contrat | Commentaire de la DSI |
|---|---|
| **Article 5 – Disponibilité** : « TRAMELYS met en œuvre ses meilleurs efforts pour assurer la disponibilité de la plateforme. » | aucune valeur, aucune mesure, aucune pénalité ; en 2027, trois interruptions de plus d'une journée, sans aucune compensation |
| **Article 8 – Responsabilité** : « La responsabilité de TRAMELYS, toutes causes confondues, est limitée au montant d'un mois d'abonnement. » | une erreur de mesure toucherait demain des milliers de factures |
| **Article 10 – Hébergement** : « Les données sont hébergées dans le monde entier par les sous-traitants de TRAMELYS. » | la liste des sous-traitants ne nous a jamais été communiquée |
| **Article 12 – Données agrégées** : « TRAMELYS peut utiliser librement les données agrégées des matériels de ses clients pour améliorer et commercialiser ses services. » | rien ne précise ce que recouvrent les données agrégées |
| **Article 14 – Fin du contrat** : « Les données sont restituées sur demande, dans le format du fournisseur, dans les trente jours qui suivent la fin du contrat, puis supprimées. » | aucun format documenté, aucune assistance, aucun essai de restitution |
| **Aucun article** ne traite des données personnelles. | les boîtiers transmettent la position des matériels et, sur les nacelles, l'identité du conducteur habilité, qui s'identifie par un badge nominatif |

Aucune analyse juridique au-delà du principe ni aucune négociation ne sont attendues ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.6 – Ce que veulent les utilisateurs du futur portail (synthèse de l'équipe produit, février 2028)

Le futur portail doit remplacer le portail actuel du réseau historique et servir les clients des trois réseaux ; la direction commerciale souhaite une première version en service début 2029. L'atelier de lancement du 15 janvier 2028 réunissait la direction commerciale, l'équipe produit et son prestataire ; aucun client, aucun agent de comptoir et aucun représentant de la DSI n'y participait. Les besoins ci-dessous ont été recueillis ensuite par des entretiens.

| N° | Besoin exprimé | Exprimé par |
|---|---|---|
| B1 | Réserver avec un seul compte un matériel de n'importe lequel des trois réseaux | clients nationaux, commerciaux |
| B2 | Suivre en temps réel les heures de fonctionnement et la position des matériels loués | clients du bâtiment et des travaux publics |
| B3 | Signer électroniquement les contrats et les déclarations de restitution | agents de comptoir, clients |
| B4 | Obtenir un devis instantané | commerciaux |
| B5 | Consulter le catalogue en français, en anglais et en allemand | commerciaux de l'événementiel |
| B6 | Cumuler des points de fidélité | direction commerciale |
| B7 | Recevoir une alerte avant la date de restitution prévue | agents de comptoir |
| B8 | Télécharger ses factures, y compris une facture unique pour les trois réseaux | grands comptes, service de facturation |
| B9 | Consulter un tableau de bord carbone par chantier | grands comptes du bâtiment et des travaux publics |
| B10 | Échanger avec l'agence par une messagerie instantanée | clients |

La facturation à l'usage réel et le libre-service sont prévus pour le second semestre 2029 (annexe 1.4). Aucun chiffrage du projet et aucun choix de méthode de projet ne sont attendus.

### ANNEXE 1.7 – Trois bases, aucune vérité (état des lieux de la DSI et témoignages recueillis dans les agences, février 2028)

**A. Les trois bases de connaissances des comptoirs**

| Base | Réseau | Contenu | Fiches | Fiches non relues depuis plus de trois ans | Responsable |
|---|---|---|---|---|---|
| Base de conseil | ROVANDIS (réseau historique) | conseil d'usage, choix du matériel selon le chantier | 1 800 | 600 | aucun ; créée en 2016 par la direction commerciale |
| Fiches techniques | SELMORAC Élévation | consignes de sécurité d'utilisation des nacelles et des groupes électrogènes, choix du matériel | 600 | 200 | l'ancien responsable technique, parti en 2026 |
| Classeur partagé | MORLEVANT Modulaire | choix et implantation des bâtiments modulaires | 300 | 100 | aucun |
| **Total** | | | **2 700** | **900, soit un tiers** | |

Aucune des trois bases n'a été mise à jour depuis les rachats ; les agents d'un réseau n'ont pas accès aux bases des deux autres. Aucune statistique de consultation n'existe. Personne ne valide une fiche avant sa publication ni ne retire une fiche périmée.

**B. Témoignages**

- **Mme Laetitia BOURSANGE, agente de comptoir dans une agence du réseau historique** : « Quand un client me demande une nacelle de SELMORAC Élévation, je n'ai pas accès à leurs fiches. Dans notre base, je trouve deux fiches qui se contredisent sur le choix d'un groupe électrogène. »
- **M. Romain DUVERSAN, responsable d'une agence de SELMORAC Élévation** : « En novembre 2027, après un incident sur son chantier, heureusement sans blessé, un client nous a montré une consigne d'utilisation d'un groupe électrogène tirée de nos fiches. Elle n'était plus valable depuis le changement de modèle de 2025. »
- **Un agent de comptoir de MORLEVANT Modulaire** : « Je n'ouvre jamais le classeur : je demande au collègue qui sait. »

Aucune règle de sécurité des machines n'est à exposer, aucun choix d'outil n'est attendu et la gestion des compétences n'est pas à traiter.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique et schéma directeur | notions de cours | l'alignement est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation ; le schéma directeur planifie l'évolution du système d'information sur trois à cinq ans |
| Organisation de la fonction SI | notion de cours | modèle centralisé (une DSI unique décide et opère), décentralisé (chaque entité gère son informatique), fédéral (une DSI centrale fixe la gouvernance, l'architecture, la sécurité et le socle commun ; des relais servent les besoins locaux), bimodal (un mode stable et un mode exploratoire dans la même DSI) |
| Gouvernance du système d'information | COBIT 2019, référentiel de gouvernance et de management de l'informatique publié par l'ISACA, en vigueur | la gouvernance évalue, oriente et surveille ; le management aligne, planifie, construit, exploite et contrôle |
| Objets connectés et plateforme en mode SaaS | notions de cours | un boîtier connecté mesure et transmet des données d'usage ; en mode SaaS, le fournisseur exploite le service, le client reste responsable de ses données, de ses accès et de ses usages |
| Contrat de services numériques | notions de cours (principes) ; ITIL, référentiel de gestion des services informatiques | niveaux de service (SLA) mesurables, mesure contrôlable et conséquences de leur non-respect ; responsabilité et plafond proportionnés au risque ; confidentialité ; encadrement des sous-traitants ; localisation des données ; réversibilité, c'est-à-dire capacité de reprendre ses données et ses services en fin de contrat |
| Cahier des charges et priorisation | notions de cours | le cahier des charges exprime le besoin (ce que la solution doit faire) et les contraintes de son environnement ; la méthode MoSCoW classe les exigences en *Must have* (indispensable), *Should have* (important), *Could have* (souhaitable si possible) et *Won't have this time* (écarté de cette version) |
| Gouvernance d'un dispositif de connaissances | notion de cours | rôles (sponsor, responsable, référents par domaine, contributeurs), règles de publication, de validation, de mise à jour et de retrait, indicateurs d'usage et de qualité |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des conducteurs et préposés des clients (identité, habilitation, position des matériels qu'ils utilisent) et des salariés sont protégées ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement (instructions, sécurité, recours à d'autres prestataires, aide en cas de violation, sort des données en fin de contrat) |

### Travail à faire

ROVANDIS a doublé son périmètre en deux rachats, mais son système d'information est resté en trois morceaux : trois logiciels de gestion de la location, des projets lancés par chaque direction, des informaticiens dispersés, une location connectée qui va changer le travail des agences, un contrat de télématique qui la protège mal, un portail dont les besoins ne sont pas hiérarchisés et des bases de connaissances que personne ne tient à jour. Mme TARDAVEL vous demande d'orienter, d'organiser et de faire évoluer le système d'information du groupe. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – L'alignement du système d'information et le schéma directeur 2029-2031 (3,5 points)**

Après avoir défini l'alignement stratégique du système d'information, relevez, à partir de l'annexe 1.2, trois risques de désalignement entre le système d'information de ROVANDIS et le plan « ROVANDIS 2031 », chacun relié à un objectif du plan. Proposez ensuite trois orientations du système d'information, qui intègrent respectivement la télématique, l'intelligence artificielle et la dimension environnementale, sociale et de gouvernance (ESG). Présentez enfin les axes et les jalons d'un schéma directeur 2029-2031, en précisant ce qui le distingue d'un plan de projet. Aucune analyse stratégique générale du secteur et aucun calcul de rentabilité ne sont attendus.

**1.2 – L'organisation de la fonction système d'information (3 points)**

Caractérisez, à partir de l'annexe 1.3, le modèle d'organisation actuel de la fonction système d'information du groupe et deux de ses limites. Recommandez un modèle cible en le comparant à une autre option, puis précisez le positionnement de la responsable de la sécurité du système d'information et celui d'un responsable des données. La gestion des compétences et le droit du travail ne sont pas à traiter.

**1.3 – Les impacts de la location connectée sur les métiers des agences (2 points)**

Analysez, à partir de l'annexe 1.4, les impacts organisationnels, juridiques et comptables de la location connectée sur les métiers des agences : agents de comptoir, techniciens d'atelier et service de facturation. Les impacts juridiques et comptables sont attendus en principe, sans analyse juridique, sans écriture et sans règle comptable.

**1.4 – Le projet de contrat avec TRAMELYS (2 points)**

Relevez, à partir de l'annexe 1.5, quatre points du projet de contrat à sécuriser, à raison d'un point pour chacun des domaines suivants : les niveaux de service et les pénalités ; la responsabilité ; la confidentialité et la sous-traitance des données personnelles ; la localisation des données et la réversibilité. Formulez pour chacun le principe de la clause à obtenir. Aucune analyse juridique au-delà du principe ni aucune négociation ne sont attendues.

**1.5 – Les besoins du futur portail (1,5 point)**

Classez, à partir de l'annexe 1.6, huit des dix besoins exprimés selon la méthode MoSCoW, en justifiant deux de vos classements, puis précisez le rôle des utilisateurs dans l'élaboration et la validation du cahier des charges du portail. Aucun chiffrage du projet et aucun choix de méthode de projet ne sont attendus.

**1.6 – La gouvernance d'une base de connaissances commune aux comptoirs (2 points)**

Proposez, à partir de l'annexe 1.7, la gouvernance d'une base de connaissances commune aux comptoirs des trois réseaux : les rôles et les responsabilités, la politique de mise à jour et de validation des consignes de sécurité d'utilisation, et deux indicateurs de pilotage, l'un d'usage et l'autre de qualité, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune règle de sécurité des machines n'est à exposer et aucun choix d'outil n'est attendu.
