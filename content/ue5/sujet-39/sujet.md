# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 39

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |
| DOSSIER 2 | MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET REVOIR LE PILOTAGE | 12 points | 54 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 20 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation du groupe ROVANDIS et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Un système d'information en trois morceaux (note de M. Yannick GALVERDIN au comité exécutif, février 2028) |
|  | Annexe 1.3 | Qui fait quoi dans l'informatique du groupe ? (organigramme simplifié et constats de la DSI, février 2028) |
|  | Annexe 1.4 | La location connectée (note de Mme Isabelle VARNESSON, directrice des opérations du groupe, février 2028) |
|  | Annexe 1.5 | Le projet de contrat avec TRAMELYS (extraits commentés par la DSI, février 2028) |
|  | Annexe 1.6 | Ce que veulent les utilisateurs du futur portail (synthèse de l'équipe produit, février 2028) |
|  | Annexe 1.7 | Trois bases, aucune vérité (état des lieux de la DSI et témoignages recueillis dans les agences, février 2028) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les règles de gestion de la location (note de la DSI pour le futur logiciel commun de gestion de la location, février 2028) |
|  | Annexe 2.2 | Un client, trois fiches (note de M. Hugues TALBRIER, directeur commercial du groupe, février 2028) |
|  | Annexe 2.3 | Le taux d'utilisation du parc (tableau du contrôle de gestion, graphique présenté au comité exécutif et déclaration de Mme Isabelle VARNESSON, directrice des opérations du groupe, février 2028) |
|  | Annexe 2.4 | Qui veut nos données télématiques ? (trois demandes reçues et état des lieux de la DSI, février 2028) |
|  | Annexe 2.5 | Le reporting mensuel des agences (extrait et constats de Mme Nathalie CORBESSAN, contrôleuse de gestion du groupe, février 2028) |
|  | Annexe 2.6 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Le retour des matériels et la refacturation des dommages (constats de Mme Solène BRAVERNE, auditrice interne du groupe, février 2028) |
|  | Annexe 3.2 | Un registre des matériels volés ? (proposition du consortium CROZALIS et solution de l'association MATRÉVIA, janvier 2028) |
|  | Annexe 3.3 | Location connectée et tarification dynamique (note de Mme Agnès PELTRAND, responsable de la sécurité du système d'information, et échelle de cotation des risques du groupe, février 2028) |
|  | Annexe 3.4 | Les accès au système d'information (description de l'architecture actuelle par la DSI et incidents de 2027, février 2028) |
|  | Annexe 3.5 | Les données de durabilité du parc (observations du vérificateur de l'état de durabilité 2026 et constats de M. Thibault MANSERAC, directeur de la durabilité du groupe, février 2028) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)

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

---

## DOSSIER 2 – MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET REVOIR LE PILOTAGE (12 points)

### ANNEXE 2.1 – Les règles de gestion de la location (note de la DSI pour le futur logiciel commun de gestion de la location, février 2028)

**A. Pourquoi un modèle commun**

Aujourd'hui, chacun des trois logiciels de gestion de la location numérote à sa façon les agences, les clients, les matériels et les contrats : un même client ou un même matériel peut porter trois numéros différents. Avant tout choix de logiciel, la DSI veut faire valider par les trois réseaux un modèle des données de la location, commun au groupe, construit à partir des règles ci-dessous.

**B. Les règles de gestion**

- **RG1** – Une agence est identifiée par un code unique dans le groupe ; on connaît son nom, son réseau (ROVANDIS, SELMORAC Élévation ou MORLEVANT Modulaire) et sa commune.
- **RG2** – Un modèle de matériel est identifié par un code ; on connaît sa désignation, sa famille (par exemple engins de terrassement, nacelles, bâtiments modulaires), son constructeur et son prix de location de base par jour. Un modèle peut figurer au catalogue avant l'arrivée de son premier matériel.
- **RG3** – Un matériel est identifié par un numéro de parc unique dans le groupe ; on connaît son numéro de série, son année de mise en service et s'il est équipé d'un boîtier télématique (oui ou non). Un matériel appartient à un seul modèle. Il est rattaché à une seule agence, celle qui en a la charge à la date du jour ; une agence a la charge d'au moins un matériel. Lorsqu'un matériel change d'agence, seule la nouvelle agence de rattachement est conservée.
- **RG4** – Un client est identifié par un numéro unique dans le groupe ; on connaît sa raison sociale, son numéro SIREN, son adresse de facturation et son secteur (bâtiment, travaux publics, industrie ou événementiel). Un client dont le compte vient d'être ouvert n'a encore conclu aucun contrat.
- **RG5** – Un contrat de location est identifié par un numéro ; on connaît sa date et l'adresse du chantier. Un contrat est conclu par un seul client, auprès d'une seule agence ; une agence qui vient d'ouvrir peut n'avoir encore établi aucun contrat.
- **RG6** – Un contrat porte sur un ou plusieurs matériels. Pour chaque matériel loué dans un contrat, on enregistre la date de départ, la date de retour, les heures relevées au compteur au départ et au retour, et le prix de location convenu par jour, qui peut différer du prix de base du modèle. Un matériel figure au plus une fois dans un même contrat ; il peut figurer dans plusieurs contrats successifs, ou dans aucun s'il vient d'entrer dans le parc.

Les réseaux, les familles de matériels, les constructeurs et les secteurs des clients ne sont pas à modéliser en entités. Les durées de location, les heures de fonctionnement d'une location et les montants facturés se déduisent des données enregistrées : ils ne sont pas à stocker. Aucune requête, aucun modèle physique et aucune normalisation au-delà de la troisième forme normale ne sont attendus.

### ANNEXE 2.2 – Un client, trois fiches (note de M. Hugues TALBRIER, directeur commercial du groupe, février 2028)

**A. Un exemple : le groupe TRAVESSOL**

Le groupe TRAVESSOL, entreprise de bâtiment et de travaux publics présente dans toute la France, loue chaque mois environ 1 200 matériels dans les trois réseaux. Il a trois numéros de client, un par logiciel de gestion de la location, sous trois raisons sociales écrites différemment (« TRAVESSOL », « Groupe Travessol », « TRAVESSOL BTP ») et avec deux adresses de facturation. L'outil de gestion de la relation client lui attribue 14 contacts, dont 5 en double. Personne ne sait dire combien il a loué au groupe en 2027, ni quels matériels.

**B. Les constats**

- **Des clients en plusieurs exemplaires** : les 70 000 clients actifs correspondent à 79 000 fiches actives dans les trois logiciels de gestion de la location ; environ 7 000 clients, soit 10 %, louent dans au moins deux réseaux et ont une fiche dans chacun.
- **Une relation client peu fiable** : les commerciaux créent eux-mêmes les fiches dans l'outil de gestion de la relation client ; un contrôle de janvier 2028 y estime à 18 % la part des fiches en double. Les adresses et les contacts diffèrent souvent d'un logiciel à l'autre, et personne ne sait lequel est juste.
- **Un entrepôt de données incomplet** : l'entrepôt de données, créé en 2015, est alimenté chaque nuit par le seul logiciel du réseau historique ; les deux filiales envoient chaque mois des tableurs, repris à la main dans les rapports.
- **Des données télématiques inexploitées** : les 82 500 boîtiers envoient leur position et leurs relevés toutes les dix minutes, soit environ 12 millions de messages par jour (heures de fonctionnement, position, consommation, alertes). Ces données restent sur la plateforme de TRAMELYS, qui les conserve depuis 2022 ; seules les heures de fonctionnement sont reprises chaque nuit dans le logiciel du réseau historique. Personne ne les rapproche des contrats ni des interventions des ateliers.

**C. Les besoins**

- une vision unique de chaque client : une seule fiche de référence, partagée par les trois logiciels de gestion de la location, l'outil de gestion de la relation client et le portail ;
- des rapports par client sur les trois réseaux : chiffre d'affaires, matériels loués, agences utilisées ;
- l'exploitation des données télématiques pour suivre l'utilisation du parc et anticiper la maintenance.

**D. Trois idées entendues au comité exécutif de février 2028**

- « Branchons les deux filiales sur l'entrepôt de données et le sujet sera réglé. » (le directeur financier)
- « Versons toutes nos données, y compris celles des boîtiers, dans un lac de données ; nous verrons ensuite ce que nous en tirons. » (un consultant venu présenter son offre)
- « Il nous faut d'abord un référentiel unique des clients, sinon nous ne ferons que déplacer les doublons. » (M. Hugues TALBRIER)

Aucun nom de produit, aucun détail technique des échanges et aucun chiffrage du projet ne sont attendus.

### ANNEXE 2.3 – Le taux d'utilisation du parc (tableau du contrôle de gestion, graphique présenté au comité exécutif et déclaration de Mme Isabelle VARNESSON, directrice des opérations du groupe, février 2028)

**A. Le taux d'utilisation du parc de 2025 à 2027**

Taux d'utilisation = jours loués / jours disponibles × 100, calculé chaque année par le contrôle de gestion à partir des trois logiciels de gestion de la location et de la plateforme télématique (liste des matériels équipés). Les taux sont déjà calculés.

| Réseau | Famille de matériels | Matériels fin 2027 | Part équipée d'un boîtier | 2025 | 2026 | 2027 | 2027, matériels équipés | 2027, matériels non équipés |
|---|---|---|---|---|---|---|---|---|
| ROVANDIS (réseau historique) | Engins de terrassement | 30 000 | 90 % | 67 % | 68 % | 70 % | 70 % | 68 % |
| ROVANDIS (réseau historique) | Chariots et matériels de levage | 25 000 | 82 % | 63 % | 65 % | 65 % | 66 % | 63 % |
| ROVANDIS (réseau historique) | Outillage et petits matériels | 45 000 | 20 % | 48 % | 49 % | 49 % | 50 % | 49 % |
| SELMORAC Élévation | Nacelles | 20 000 | 90 % | 71 % | 73 % | 74 % | 74 % | 71 % |
| SELMORAC Élévation | Groupes électrogènes | 20 000 | 40 % | 59 % | 61 % | 61 % | 62 % | 60 % |
| MORLEVANT Modulaire | Bâtiments modulaires | 10 000 | 0 % | — | 61 % | 62 % | — | 62 % |
| **Ensemble** | | **150 000** | **55 %** | **60 %** | **61 %** | **62 %** | **67 %** | **55 %** |

MORLEVANT Modulaire a été rachetée en 2026 : son taux de 2025 n'est pas disponible. Les boîtiers ont été posés à partir de 2022, d'abord sur les matériels neufs des familles les plus demandées ; en 2027, l'âge moyen des matériels équipés est de 3 ans, celui des matériels non équipés de 7 ans.

**B. Ce que l'on sait des données (constats du contrôle de gestion)**

- **Des boîtiers muets** : au 31 décembre 2027, 5 000 boîtiers, soit environ 6 % des boîtiers, n'avaient rien transmis depuis plus de trente jours ; leurs matériels restent comptés parmi les matériels équipés.
- **Des matériels comptés deux fois** : en 2027, environ 7 000 matériels ont été prêtés d'un réseau à l'autre ; pendant le prêt, chacun figure dans le parc des deux réseaux, et ses jours disponibles sont comptés deux fois.
- **Des jours d'atelier comptés comme disponibles** : les logiciels des deux filiales comptent comme disponibles les jours où le matériel est en réparation ou en entretien à l'atelier ; celui du réseau historique les exclut. Les matériels anciens passent plus de jours à l'atelier que les matériels récents.
- **Des heures de fonctionnement aberrantes** : environ 2 % des relevés quotidiens transmis par les boîtiers sont aberrants (plus de 24 heures de fonctionnement en un jour, compteur qui recule après le remplacement d'un boîtier). Ces relevés seront repris dans l'entrepôt de données pour suivre l'usage réel des matériels loués.

**C. Le graphique présenté au comité exécutif de janvier 2028**

Le tableau de bord présenté au comité exécutif comporte deux graphiques, côte à côte :
- à gauche, une **jauge** en demi-cercle intitulée « Taux d'utilisation du parc 2027 : 62 % », graduée de 55 % à 65 % ; la zone de 55 % à 60 % est en rouge, celle de 60 % à 62 % en orange, celle au-delà de 62 % en vert ; l'aiguille est à la limite du vert ;
- à droite, deux **barres verticales**, « Matériels équipés : 67 % » et « Matériels non équipés : 55 % », dont l'axe vertical commence à 50 % : la barre des matériels équipés paraît plus de trois fois plus haute que l'autre.

Aucune définition, aucune source, aucune cible, aucune évolution ni aucun détail par réseau ou par famille n'y figurent.

**D. La déclaration de Mme Isabelle VARNESSON au comité exécutif**

« Les chiffres parlent d'eux-mêmes : les matériels équipés de boîtiers sont 12 points plus utilisés que les autres. Équipons tout le parc, dès 2028, y compris l'outillage et les bâtiments modulaires. »

Aucun calcul statistique n'est attendu ; le nettoyage des données est à décrire, non à exécuter.

### ANNEXE 2.4 – Qui veut nos données télématiques ? (trois demandes reçues et état des lieux de la DSI, février 2028)

**A. Trois demandes reçues en janvier 2028**

1. **DRAMBERG Machines**, constructeur d'engins de terrassement qui fournit environ un tiers des engins du réseau historique, demande à recevoir en continu les heures de fonctionnement et les alertes de ses machines louées par ROVANDIS, pour améliorer sa maintenance et ses futurs modèles. En échange, il propose une remise de 2 % sur les achats d'engins neufs. Depuis 2026, DRAMBERG Machines loue aussi ses engins directement aux entreprises de travaux publics, dans plusieurs pays européens.
2. **Le groupe TRAVESSOL**, client du bâtiment et des travaux publics, demande un accès en continu aux positions, aux heures de fonctionnement et aux consommations des matériels qu'il loue, pour suivre ses chantiers et la consommation de carburant de ses engins.
3. **MURVALIS Assurances**, assureur, propose de réduire de 10 % la prime d'assurance des matériels du groupe en échange de l'accès permanent aux positions et aux usages détaillés de tous les matériels équipés (horaires d'utilisation, lieux, alertes), pour fonder sa tarification sur les comportements des utilisateurs.

**B. État des lieux de la DSI**

- **Les données** : heures de fonctionnement, position, consommation et alertes de 82 500 matériels, transmises toutes les dix minutes à la plateforme de TRAMELYS, en mode SaaS.
- **Les responsabilités** : aucun propriétaire n'est désigné pour ces données. Chaque direction (opérations, ateliers, commerce, durabilité) extrait de la plateforme ce dont elle a besoin, dans des tableurs ; 57 comptes ont accès à la plateforme, dont 12 comptes partagés par plusieurs personnes et 6 comptes de salariés partis du groupe.
- **La conservation** : aucune durée de conservation n'est fixée ; rien n'a été supprimé depuis 2022.
- **Les personnes** : la position d'un matériel en service renseigne sur l'activité du conducteur qui l'utilise, salarié ou préposé du client ; sur les nacelles, le conducteur habilité s'identifie par un badge nominatif. Le registre des traitements ne mentionne ni la géolocalisation des matériels ni les badges.
- **La qualité** : aucun contrôle n'est fait sur les données reçues (voir les boîtiers muets et les heures aberrantes de l'annexe 2.3).
- **Les règles de partage** : aucune règle ne dit quelles données peuvent être partagées, avec qui, sous quelle forme et à quelles conditions.

Aucune analyse juridique, aucune clause contractuelle et aucune valorisation financière des données ne sont attendues.

### ANNEXE 2.5 – Le reporting mensuel des agences (extrait et constats de Mme Nathalie CORBESSAN, contrôleuse de gestion du groupe, février 2028)

**A. Extrait du tableau envoyé à l'agence n° 112 du réseau historique (8 des 60 indicateurs)**

| Indicateur | Janvier 2028 | Cible (fixée en 2022) |
|---|---|---|
| Chiffre d'affaires de location (k€) | 420 | 400 |
| Taux d'utilisation du parc de l'agence | 66 % | 60 % |
| Contrats ouverts | 540 | 500 |
| Part du parc de l'agence en atelier | 9 % | 10 % |
| Réclamations de clients | 14 | 10 |
| Devis émis | 310 | — |
| Part des contrats livrés sur un chantier | 38 % | 35 % |
| Ramettes de papier consommées | 45 | 50 |

**B. Constats de la contrôleuse de gestion**

- **Un tableau unique et chargé** : 60 indicateurs sur neuf pages, identiques pour les 290 agences, quels que soient leur réseau et leur taille.
- **Des cibles jamais revues** : les cibles ont été fixées en 2022, avant les deux rachats, pour le seul réseau historique. Depuis 2025, les 160 agences dont plus de la moitié du parc est équipée d'un boîtier dépassent chaque mois la cible de 60 % de taux d'utilisation. La cible de réclamations est de 10 par mois pour toutes les agences, quelle que soit leur activité.
- **Des filiales absentes** : les 70 agences de SELMORAC Élévation et de MORLEVANT Modulaire reçoivent le même tableau, aux colonnes presque toutes vides, car leurs données n'alimentent pas l'entrepôt de données.
- **Aucune suite** : aucun indicateur n'a de responsable ; le tableau ne comporte ni commentaire ni action décidée ; aucune réunion ne l'examine. Dans une enquête de janvier 2028, 7 responsables d'agence sur 10 déclarent piloter leur agence avec leur propre tableur.
- **Un envoi tardif** : le tableau part par courriel le 20 du mois suivant, après quatre jours de consolidation manuelle.
- **Des angles morts** : rien sur les boîtiers muets, la qualité des données ni la satisfaction des clients.

**C. La demande de Mme Sophie TARDAVEL**

« Je veux un tableau que les responsables d'agence utilisent pour décider, où les filiales ont leur place, et qui soit revu au lieu d'être reconduit. »

Aucune analyse d'écarts et aucun calcul de coût ne sont attendus.

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des conducteurs et préposés des clients (identité, habilitation, position des matériels qu'ils utilisent) et des salariés sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité |
| Données des produits connectés | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12 septembre 2025 | l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la transmission à un tiers de son choix ; les produits connectés mis sur le marché après le 12 septembre 2026 doivent être conçus pour que ces données soient, par défaut, accessibles à l'utilisateur |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les métadonnées, les données de référence et les données maîtres, les entrepôts de données et l'informatique décisionnelle) autour de la gouvernance des données ; il décrit notamment les rôles de propriétaire et d'intendant des données |
| Amélioration continue | roue de Deming (planifier, faire, vérifier, agir), notion de cours | un dispositif de pilotage se revoit en boucle : on fixe les objectifs et les indicateurs, on les met en œuvre, on mesure leur utilité et leurs résultats, puis on ajuste les indicateurs, les cibles et les actions |

Aucune analyse juridique n'est attendue.

### Travail à faire

Le plan « ROVANDIS 2031 » veut offrir à chaque client un service unique, quel que soit le réseau, et augmenter le taux d'utilisation du parc. Or chaque réseau numérote ses clients et ses matériels à sa façon, l'entrepôt de données ignore les deux filiales, le taux d'utilisation repose sur des données fragiles et sert un raisonnement hâtif, les données télématiques sont convoitées sans que personne en soit responsable, et le reporting des agences n'est plus lu. Mme TARDAVEL vous demande de modéliser, d'analyser et de gouverner les données et de revoir le pilotage. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Le modèle des données de la location (2,5 points)**

Construisez, à partir des règles de gestion de l'annexe 2.1, le modèle conceptuel des données de la location, puis traduisez-le en modèle logique (relationnel) en énonçant les règles de passage utilisées. Justifiez la place que vous donnez au prix de location convenu par jour. Aucune requête et aucun modèle physique ne sont attendus.

**2.2 – Une architecture orientée données pour les clients et la télématique (1,5 point)**

Comparez, à partir de l'annexe 2.2, l'entrepôt de données, le lac de données et le référentiel de données maîtres selon trois critères de votre choix appliqués au cas de ROVANDIS, puis recommandez une architecture cible et l'ordre de sa mise en place, en vous prononçant sur les trois idées entendues au comité exécutif. Aucun nom de produit, aucun détail technique des échanges et aucun chiffrage du projet ne sont attendus.

**2.3 – La chaîne de traitement et la lecture du taux d'utilisation du parc (4 points)**

a) Décrivez, à partir de l'annexe 2.3, la chaîne de traitement qui produira le taux d'utilisation du parc, de la collecte à la restitution, en précisant pour trois des défauts relevés leur effet sur le taux et leur traitement.

b) Critiquez le graphique présenté au comité exécutif en relevant trois défauts, appréciez la déclaration de la directrice des opérations, puis proposez une représentation adaptée du taux d'utilisation.

Aucun calcul statistique n'est attendu ; le nettoyage des données est à décrire, non à exécuter.

**2.4 – La gouvernance des données télématiques (2 points)**

Proposez, à partir des annexes 2.4 et 2.6, une gouvernance stratégique des données télématiques : les rôles à attribuer, une mesure pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation et le cycle de vie, puis la réponse de principe à donner à chacune des trois demandes reçues. Aucune analyse juridique et aucune clause contractuelle ne sont attendues.

**2.5 – La revue du reporting mensuel des agences (2 points)**

Relevez, à partir de l'annexe 2.5, trois faiblesses du reporting mensuel des agences, puis proposez une démarche de revue et d'amélioration continue fondée sur la roue de Deming (une action par étape), en précisant comment revoir les cibles, et deux indicateurs définis chacun par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – Le retour des matériels et la refacturation des dommages (constats de Mme Solène BRAVERNE, auditrice interne du groupe, février 2028)

**A. Le processus**

| Étape | Qui | Outil |
|---|---|---|
| État du matériel au départ | agent de comptoir, ou chauffeur-livreur sur le chantier | bon papier dans le réseau historique ; tablette du comptoir dans les deux filiales |
| Restitution et état de retour | agent de comptoir, ou chauffeur qui reprend le matériel sur le chantier | bon papier ou tablette, comme au départ ; photographies prises avec la tablette ou un téléphone |
| Contrôle à l'atelier et constat des dommages | technicien d'atelier | logiciel de gestion des ateliers |
| Refacturation du dommage au client | agence, puis service de facturation | logiciel de gestion de la location du réseau |
| Réduction ou annulation éventuelle de la refacturation | agence | logiciel de gestion de la location du réseau |

**B. Les constats de l'auditrice interne (année 2027)**

- **Un point fort** : chaque dommage constaté à l'atelier est enregistré dans le logiciel de gestion des ateliers, avec sa description, une photographie et le coût de la réparation, soit environ 40 000 dommages en 2027. Environ 14 M€ de dommages ont été refacturés aux clients.
- **Constat 1 – Des états de retour sur papier** : dans les 220 agences du réseau historique, l'état du matériel au départ et au retour est noté sur un bon papier, puis ressaisi par le service de facturation ; environ un bon sur dix est incomplet ou illisible. Environ 40 % des retours ont lieu sur un chantier ou en dehors des heures d'ouverture, en l'absence du client.
- **Constat 2 – Des photographies sans date fiable** : les agents photographient les matériels avec les tablettes partagées du comptoir ou avec leur téléphone personnel ; les photographies sont rangées dans un dossier partagé de l'agence, sans date ni heure fiables et sans lien avec le contrat.
- **Constat 3 – Des dommages jamais refacturés** : environ 30 % des dommages constatés à l'atelier, soit environ 12 000, n'ont donné lieu à aucune refacturation. Le chef d'atelier signale chaque dommage à l'agence par courriel ; le logiciel des ateliers et les trois logiciels de gestion de la location ne sont pas reliés. Sur la base du montant moyen d'une refacturation, environ 500 €, l'atelier estime à environ 6 M€ les réparations restées à la charge du groupe.
- **Constat 4 – Des refacturations contestées faute de preuve** : environ une refacturation sur cinq est contestée par le client ; environ deux contestations sur trois aboutissent à une annulation, faute de pouvoir prouver l'état du matériel au départ.
- **Constat 5 – Des réductions sans validation ni trace** : les responsables d'agence et les agents de comptoir peuvent réduire ou annuler une refacturation dans le logiciel de gestion de la location, sans plafond, sans validation par une autre personne et sans motif enregistré ; en 2027, environ 3 M€ de refacturations ont été réduits ou annulés ainsi. Dans une agence, un même client a obtenu l'annulation de toutes ses refacturations de l'année.
- **Constat 6 – Un délai moyen de deux mois** : la refacturation d'un dommage part en moyenne deux mois après la restitution du matériel, alors que la facture de location part une dizaine de jours après. « Deux mois après, le chantier est terminé et le client ne se souvient plus de rien », dit un responsable d'agence.

Aucune démarche d'audit n'est à décrire ; aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus ; aucun droit de la location n'est à analyser.

### ANNEXE 3.2 – Un registre des matériels volés ? (proposition du consortium CROZALIS et solution de l'association MATRÉVIA, janvier 2028)

**A. Le constat commun**

- Selon le consortium CROZALIS, environ 2 000 matériels de location sont volés chaque année en France (engins, nacelles, groupes électrogènes, outillage) ; environ un sur dix est retrouvé. Les matériels volés sont souvent revendus d'occasion, parfois après effacement de leur numéro de série.
- ROVANDIS a déclaré environ 250 vols de matériels en 2027, pour une valeur d'environ 5 M€. Ses trois logiciels de gestion de la location n'enregistrent pas le numéro de série de la même façon : champ libre dans l'un, numéro interne au réseau dans un autre.

**B. La proposition de CROZALIS : un registre distribué**

- **Le principe** : un registre distribué partagé entre loueurs, constructeurs et assureurs. Le constructeur inscrit le numéro de série de chaque matériel neuf ; le loueur inscrit le vol, puis la restitution éventuelle ; l'assureur inscrit l'indemnisation. Un acheteur de matériel d'occasion pourrait vérifier, par le numéro de série, qu'un matériel n'est pas déclaré volé.
- **Le fonctionnement** : chaque membre exploite un nœud ; chaque inscription est horodatée, chaînée aux précédentes et ne peut plus être modifiée ensuite ; elle est validée par les nœuds des membres, tous identifiés, sans calcul intensif. Un constructeur propose plutôt une chaîne de blocs publique validée par preuve de travail, « pour une transparence totale ».
- **Les participants** : CROZALIS a été créé en 2027 par quatre loueurs, dont deux concurrents directs de ROVANDIS ; il annonce douze loueurs, trois constructeurs et deux assureurs intéressés ; à ce jour, quatre loueurs et un constructeur sont engagés, aucun assureur.
- **Les coûts pour ROVANDIS** : 100 k€ d'adhésion, puis 40 k€ par an, exploitation du nœud comprise ; la DSI estime à environ 150 k€ le raccordement des trois logiciels de gestion de la location au registre.
- **La déclaration de vol** comporterait le numéro de série, la date et le lieu du vol, le nom du client locataire et celui de son chef de chantier.

**C. La solution de MATRÉVIA : une base centralisée**

- MATRÉVIA, association professionnelle de loueurs de matériel, tient depuis 2020 une base des matériels volés réservée à ses adhérents : environ 150 loueurs adhérents, dont une soixantaine l'alimentent. Elle propose de l'ouvrir aux constructeurs et aux assureurs.
- La base est administrée par l'association, qui peut corriger ou supprimer une inscription ; son conseil d'administration est présidé par le dirigeant d'un concurrent de ROVANDIS. La base a été indisponible deux semaines en 2026. Les deux assureurs contactés refusent de confier leurs données à une base tenue par des loueurs.
- **Les coûts pour ROVANDIS** : 10 k€ de cotisation par an ; la DSI estime à environ 50 k€ le raccordement des trois logiciels de gestion de la location à la base, par une interface unique.

Aucun développement de chaîne de blocs et aucune règle fiscale ne sont attendus.

### ANNEXE 3.3 – Location connectée et tarification dynamique (note de Mme Agnès PELTRAND, responsable de la sécurité du système d'information, et échelle de cotation des risques du groupe, février 2028)

**A. La coupure à distance du démarrage**

- Environ 82 500 matériels sont équipés d'un boîtier qui transmet à la plateforme de TRAMELYS, toutes les dix minutes, leurs heures de fonctionnement, leur position, leur consommation et leurs alertes. En 2027, la plateforme a connu trois interruptions de plus d'une journée.
- Les boîtiers permettent d'empêcher à distance le prochain démarrage d'un matériel ; un moteur en marche n'est pas arrêté. La direction financière veut utiliser cette fonction contre les clients en retard de paiement de plus de 60 jours, environ 1 200 aujourd'hui : la coupure serait déclenchée depuis la plateforme par le service de recouvrement, sans autre validation. Or, en 2027, environ un retard de paiement sur dix tenait à une erreur de facturation ou à une contestation en cours.
- En 2026, un loueur d'un autre pays européen a vu plusieurs centaines de ses matériels immobilisés pendant deux jours après une commande envoyée par erreur à tous les boîtiers d'une région.

**B. L'outil de tarification dynamique**

- Une jeune pousse propose un outil d'apprentissage automatique qui fixerait chaque jour le prix de location selon la demande, le client et le chantier. Il a été entraîné sur cinq ans d'historique : contrats, prix, réductions accordées par les agences (souvent sans motif enregistré), clients et adresses des chantiers. Ces données, dont les noms et les coordonnées des contacts des clients, ont été copiées chez la jeune pousse, qui se réserve le droit de les utiliser pour améliorer l'outil qu'elle vend à d'autres loueurs.
- **L'essai de janvier 2028 dans douze agences du réseau historique** : le chiffre d'affaires de location des agences a augmenté d'environ 5 % ; pour une même nacelle et une même durée, les artisans travaillant seuls ont payé en moyenne 20 % de plus que les grands comptes ; pendant la tempête du mardi 18 janvier 2028, le prix journalier des groupes électrogènes a triplé dans les agences touchées, ce qui a suscité un écho dans la presse régionale.
- Les agents de comptoir ne savent pas expliquer un prix au client ; aucun n'a été formé à l'outil ; les clients ne sont pas informés que le prix est fixé par un outil d'intelligence artificielle.

**C. L'outil d'IA de détection des vols**

- TRAMELYS propose un module d'apprentissage automatique qui repère les comportements inhabituels à partir des positions et des heures de fonctionnement : déplacement de nuit, sortie de la zone du chantier, boîtier devenu muet.
- **L'essai d'octobre à décembre 2027 sur 5 000 matériels équipés** : sur 12 vols, 8 ont été signalés moins de deux heures après le vol, et 2 de ces matériels ont été retrouvés ; les 4 autres vols n'ont pas été détectés, le boîtier ayant été arraché dans les premières minutes. Le module a émis environ 600 alertes, dont plus de neuf sur dix étaient fausses (travaux de nuit, matériel déplacé par le client d'un chantier à un autre) ; rapporté aux 82 500 matériels équipés, cela représenterait plus de 100 alertes par jour.
- Chaque alerte affiche la trace minute par minute du matériel et, pour les nacelles, le nom du conducteur, qui s'identifie par un badge nominatif. Personne n'est désigné pour traiter les alertes de nuit. Les 45 % de matériels sans boîtier ne sont pas couverts.

**D. L'échelle de cotation des risques du groupe**

| Niveau | Vraisemblance | Gravité |
|---|---|---|
| 1 | peu vraisemblable : jamais observé dans la profession | mineure : gêne interne, sans effet pour les clients |
| 2 | vraisemblable : déjà observé chez d'autres loueurs | significative : quelques clients touchés, perte inférieure à 100 k€ |
| 3 | très vraisemblable : déjà arrivé chez ROVANDIS ou constaté lors d'un essai | grave : nombreux clients touchés, perte de 100 k€ à 1 M€, atteinte aux données personnelles ou mise en cause dans la presse |
| 4 | quasi certain : se produira dès la mise en service ou plusieurs fois par an | critique : atteinte possible à la sécurité des personnes, perte supérieure à 1 M€, activité de nombreux clients arrêtée plusieurs jours ou mise en cause par une autorité |

Niveau de risque = vraisemblance × gravité : de 1 à 3, faible ; de 4 à 6, moyen ; 8 ou 9, élevé ; 12 ou 16, critique.

Aucun développement d'apprentissage automatique et aucune analyse juridique ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – Les accès au système d'information (description de l'architecture actuelle par la DSI et incidents de 2027, février 2028)

**A. L'architecture actuelle**

| Composant | Situation |
|---|---|
| Portail et application des clients | environ 25 000 comptes ; identifiant (adresse électronique) et mot de passe d'au moins six caractères, jamais renouvelé ; un même compte est souvent partagé par plusieurs salariés du client (chefs de chantier, comptable) ; le compte permet de réserver un matériel, d'en demander la livraison à une adresse de chantier saisie librement, et de consulter les contrats et les factures |
| Tablettes des comptoirs | environ 600 tablettes dans les 290 agences ; un compte unique par agence, dont la session reste ouverte toute la journée ; accès au logiciel de gestion de la location (contrats, coordonnées des clients), à la messagerie et aux photographies des matériels ; aucune gestion centralisée : ni verrouillage ni effacement à distance |
| Boîtiers télématiques | environ 82 500 boîtiers reliés à la plateforme de TRAMELYS par le réseau mobile ; la plateforme accepte toute connexion qui présente un numéro de boîtier connu, et le boîtier ne vérifie pas qu'il s'adresse bien à la plateforme : aucune authentification mutuelle ; les boîtiers installés avant 2022, environ 40 % du total, transmettent leurs données en clair ; la coupure à distance du démarrage passerait par ce canal |
| Réseau | un seul réseau pour le siège et les 290 agences : postes de travail, tablettes, serveurs du siège (logiciel de gestion de la location du réseau historique, PGI), bancs de diagnostic des ateliers ; depuis n'importe quel équipement d'une agence, on peut joindre les serveurs du siège |
| Contrats de location | signés sur papier au comptoir, ou sur le chantier à la livraison, puis numérisés le soir par l'agence ; environ 5 % des contrats numérisés sont manquants ou illisibles ; en 2027, environ 300 clients ont contesté l'identité du signataire d'un contrat |
| Administration des serveurs | seuls les administrateurs de la DSI utilisent une authentification à deux facteurs |

**B. Deux incidents de 2027**

- **Septembre 2027** : le compte d'une entreprise de travaux publics cliente, dont le mot de passe avait été dérobé sur un autre site, a servi à réserver six mini-pelles, livrées sur un faux chantier puis disparues, pour une valeur d'environ 240 k€. La fraude a été découverte dix jours plus tard, quand le client a contesté la facture.
- **Novembre 2027** : un chauffeur-livreur a oublié sur un chantier la tablette de son agence, session ouverte ; elle donnait accès aux contrats et aux coordonnées des quelque 900 clients de l'agence. Elle n'a jamais été retrouvée et n'a pas pu être effacée à distance.

**C. La demande de M. Yannick GALVERDIN**

« La location connectée, le libre-service et la facturation à l'usage, prévus pour le second semestre 2029, multiplieront les accès depuis l'extérieur. Je ne veux plus d'un système qui fait confiance à quiconque se trouve déjà dans le réseau. »

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus.

### ANNEXE 3.5 – Les données de durabilité du parc (observations du vérificateur de l'état de durabilité 2026 et constats de M. Thibault MANSERAC, directeur de la durabilité du groupe, février 2028)

**A. Les observations du vérificateur**

L'état de durabilité 2026, établi selon les ESRS de 2023 et publié en avril 2027 dans le rapport de gestion, a été vérifié par un vérificateur indépendant. Dans sa lettre à la direction générale de mai 2027, le vérificateur a formulé cinq observations.

1. **Les émissions liées au carburant des matériels**, premier poste des émissions de gaz à effet de serre publiées par le groupe, sont mesurées par les boîtiers pour les matériels équipés et estimées à partir des factures de carburant des agences pour les autres ; la méthode d'estimation n'est pas documentée, et certains matériels équipés ravitaillés par une agence ont été comptés deux fois.
2. **La consolidation dans des tableurs** : chaque filiale envoie un tableur, recopié à la main dans un tableur central d'une quarantaine d'onglets ; plusieurs versions circulaient ; une erreur de formule a été corrigée avant la publication.
3. **L'absence de piste d'audit** : pour les deux filiales, on ne peut pas remonter d'un chiffre publié aux factures et aux extractions de la plateforme télématique dont il provient ; les corrections ne sont pas tracées.
4. **Les retards** : les données de MORLEVANT Modulaire sont arrivées trois semaines après la date prévue ; celles de décembre ont été estimées.
5. **La part des matériels électriques**, publiée à 18 %, n'est pas traçable : la motorisation n'est enregistrée que dans un des trois logiciels de gestion de la location ; la part a été recomptée à la main à partir des listes d'achats.

**B. Les constats du directeur de la durabilité**

- L'état de durabilité 2027, le premier établi selon les ESRS révisées, doit être publié fin avril 2028 ; le vérificateur a annoncé qu'il examinerait les suites données à ses observations.
- Trois personnes de la direction de la durabilité consacrent chaque année une dizaine de semaines à la collecte, auprès de neuf sources : le PGI, la plateforme télématique, les trois logiciels de gestion de la location, le logiciel de gestion des ateliers, les tableurs des deux filiales et les factures d'énergie des agences.
- Le plan « ROVANDIS 2031 » vise une part de matériels électriques de 35 % en 2031 : « Comment piloter une trajectoire que nous ne savons pas mesurer ? »
- « Nous avons demandé seuls des devis pour un outil de reporting ; la DSI nous répond que les données de durabilité ne sont pas son sujet. »

Aucun calcul d'émissions, aucune analyse comptable et aucun assujettissement à déterminer ne sont attendus.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des conducteurs et préposés des clients (identité, habilitation, position des matériels qu'ils utilisent) et des salariés sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement ; le délégué à la protection des données conseille l'organisme et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) ; aucun système d'IA du cas n'est à classer dans une catégorie de risque |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Services de confiance | règlement (UE) n° 910/2014 (eIDAS), révisé par le règlement (UE) 2024/1183 du 11 avril 2024 (eIDAS 2), en vigueur | cadre européen de l'identification électronique et des services de confiance (signature électronique, cachet électronique, horodatage électronique) ; trois niveaux de signature électronique : simple ; avancée, liée au signataire de manière univoque, qui permet de l'identifier et de détecter toute modification ultérieure du document ; qualifiée, signature avancée reposant sur un certificat qualifié délivré par un prestataire de services de confiance qualifié, équivalente à une signature manuscrite ; aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, mesure de l'efficacité, amélioration continue ; ses mesures couvrent notamment le contrôle des accès, l'authentification, la cryptographie, la sécurité des réseaux et les relations avec les fournisseurs |
| Architecture de confiance | « Le modèle Zero Trust », avis de l'ANSSI (2021) | cadre d'architecture, et non produit : aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau ; chaque accès est authentifié, autorisé selon le besoin et contrôlé ; le réseau est découpé en zones dont les échanges sont limités ; ce modèle complète la défense en profondeur sans la remplacer |
| Information en matière de durabilité | directive (UE) 2022/2464 (CSRD), modifiée en 2025 et par la directive (UE) 2026/470 ; règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027 | les entreprises dans le champ de la CSRD, comme ROVANDIS, publient dans leur rapport de gestion un état de durabilité selon les normes ESRS, fondé sur la double matérialité (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise) et couvrant sa chaîne de valeur ; pour un groupe, il porte sur la société mère et ses filiales ; pour l'exercice 2026, une entreprise pouvait appliquer les ESRS de 2023 ou les ESRS révisées ; les ESRS comprennent des normes transversales et des normes thématiques (environnement : climat, pollution, eau, biodiversité, ressources et économie circulaire ; social ; gouvernance) ; les informations doivent être pertinentes, fidèles, comparables, compréhensibles et vérifiables ; une estimation est admise si ses hypothèses et ses limites sont expliquées ; l'état de durabilité est vérifié par un vérificateur indépendant, qui exprime une conclusion sur sa conformité |

### Travail à faire

Une partie des dommages constatés à l'atelier n'est jamais refacturée, un consortium de loueurs propose un registre distribué des matériels volés, la location connectée et la tarification dynamique font naître des risques nouveaux, les accès au système d'information reposent encore sur la confiance accordée à ce qui se trouve dans le réseau, et le vérificateur de l'état de durabilité juge peu traçables les données du parc. Mme TARDAVEL vous demande d'auditer, de sécuriser et de rendre durable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Le diagnostic d'audit du retour des matériels et de la refacturation des dommages (2 points)**

Après avoir indiqué en une phrase ce qu'est un diagnostic d'audit, rédigez, à partir de l'annexe 3.1, le diagnostic de trois constats du processus de retour des matériels et de refacturation des dommages, en précisant pour chacun le constat, le risque, la recommandation, la priorité et l'échéance. Concluez par une note de dix lignes au plus adressée à Mme TARDAVEL.

Aucune démarche d'audit n'est à décrire ; aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus.

**3.2 – Un registre distribué des matériels volés ? (1 point)**

Après avoir précisé en une phrase ce qui distingue un registre distribué d'une base de données centralisée, appréciez, à partir des annexes 3.2 et 3.6, la valeur ajoutée, les coûts et les limites du registre distribué proposé par CROZALIS, au regard de la base centralisée de MATRÉVIA, puis concluez.

Aucun développement de chaîne de blocs et aucune règle fiscale ne sont attendus.

**3.3 – Les risques de la location connectée et de la tarification dynamique (3,5 points)**

a) Après avoir défini un risque lié au système d'information et précisé ce qui le rend technologique, réglementaire ou éthique, identifiez, à partir des annexes 3.3 et 3.6, quatre risques de la location connectée et de la tarification dynamique, dont au moins un technologique, un réglementaire et un éthique. Évaluez chacun avec l'échelle de l'annexe 3.3, en justifiant sa vraisemblance et sa gravité, puis proposez un traitement. (2,5 points)

b) Appréciez l'apport de l'outil d'IA de détection des vols et deux de ses limites, puis indiquez à quelles conditions vous recommanderiez de le déployer. (1 point)

L'architecture des accès relève de la question 3.4. Aucun développement d'apprentissage automatique et aucune analyse juridique ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – Une architecture de confiance pour les clients, les comptoirs et les boîtiers (4 points)**

Après avoir défini le modèle Zero Trust, proposez, à partir des annexes 3.4 et 3.6, une architecture de confiance pour le portail des clients, les tablettes des comptoirs et les boîtiers télématiques, en cinq mesures : l'authentification forte et l'accès conditionnel au portail ; la sécurisation des tablettes des comptoirs ; l'authentification mutuelle et le chiffrement des échanges des boîtiers ; la segmentation du réseau ; la signature électronique des contrats. Pour chaque mesure, précisez le risque traité, en vous appuyant sur l'annexe 3.4, et un indicateur d'efficacité défini par sa formule, sa source, sa fréquence, sa cible et son axe. Indiquez enfin l'ordre dans lequel vous mettriez ces mesures en œuvre.

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus.

**3.5 – Des données de durabilité du parc fiables et traçables (3,5 points)**

a) Présentez, à partir des annexes 3.5 et 3.6, les exigences de la CSRD et des ESRS en matière de collecte, de traçabilité et de fiabilité des données de durabilité, en les appliquant aux données du parc de ROVANDIS. (1,5 point)

b) Proposez quatre mesures qui précisent le rôle du système d'information et celui de la DSI pour répondre aux observations du vérificateur, chacune rattachée à au moins une observation. (2 points)

Aucun calcul d'émissions, aucune analyse comptable et aucun assujettissement à déterminer ne sont attendus ; les indicateurs de gestion des agences ne sont pas à traiter.
