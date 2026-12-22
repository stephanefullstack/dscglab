# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 115 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et SAM ; § 3, schéma directeur et portefeuille ; § 4, organisation de la DSI ; § 8, pièges), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 3, COBIT 2019 ; § 5, ITIL ; § 6, comitologie), F03 architecture et cloud (§ 0, technologies émergentes et effets métiers ; § 5.1 et § 5.2, mode SaaS et responsabilité partagée ; § 5.3, réversibilité), F04 ESN et contrats (§ 3, niveaux de service ; § 4, clauses critiques ; § 6, risques de la relation ; § 7, pièges), F05 projets et changement (§ 1, acteurs ; § 2.2, priorisation MoSCoW ; § 3, cahier des charges ; § 7, conduite du changement), F06 connaissances (§ 1, modèle SECI ; § 2.2, gouvernance), F07 données (§ 8.1, rôles de la gouvernance des données), F12 sécurité (§ 1, acteurs), F13 intelligence artificielle (§ 1, typologie ; § 5, AI Act), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 4, protection dès la conception ; § 5, contrat avec un prestataire), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 L'alignement du système d'information et le schéma directeur 2029-2031 | `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ; `1.1.c` Méthodologies de planification stratégique du SI | 3,5 |
| 1.2 L'organisation de la fonction système d'information | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) | 3 |
| 1.3 Les impacts de la location connectée sur les métiers des agences | `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 2 |
| 1.4 Le projet de contrat avec TRAMELYS | `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD | 2 |
| 1.5 Les besoins du futur portail | `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique | 1,5 |
| 1.6 La gouvernance d'une base de connaissances commune aux comptoirs | `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) | 2 |
| **Dossier 1 – Orienter, organiser et faire évoluer le système d'information** |  | **14** |

Répartition indicative : connaissances (alignement stratégique et schéma directeur, modèles d'organisation de la fonction SI, rôles du responsable de la sécurité et du responsable des données, méthode MoSCoW, gouvernance d'un dispositif de connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.5 a-1 et 1.6 a-1, ainsi que la part de définition des autres items) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés ni des marchés financiers n'est attendu : la cotation, la famille fondatrice, le conseil d'administration et les rachats sont des faits donnés par l'énoncé. Aucun droit des contrats au-delà du principe, aucun droit de la location, aucun droit du travail, aucune règle comptable, aucune analyse stratégique générale du secteur, aucun calcul de rentabilité, aucun chiffrage du projet, aucune procédure de choix d'un prestataire, aucune règle de sécurité des machines et aucune gestion des compétences ne sont demandés.

---

### 1.1 – L'alignement du système d'information et le schéma directeur 2029-2031 (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes » ; `1.1.c` « Méthodologies de planification stratégique du SI ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (trois réseaux, constats, projets, schéma directeur 2021-2024, demande du directeur des systèmes d'information), 1.1 (plan « ROVANDIS 2031 », système d'information, état de durabilité) et 1.8 (alignement et schéma directeur, AI Act).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (mise en cohérence permanente de la stratégie du SI avec celle de l'organisation ; dynamique, organisationnel autant que technique) et appliqué : un SI construit pour un seul réseau face à un plan qui veut un service unique pour trois | 0,5 |
| a-2 | Trois risques de désalignement, chacun relié à un objectif du plan et à un constat de l'annexe 1.2 (1 pt pour trois ; 0,5 pour deux) | 1 |
| a-3 | Trois orientations du SI, la première intégrant la télématique, la deuxième l'IA, la troisième la dimension ESG, chacune reliée au plan et assortie de sa condition (1 pt pour trois ; 0,5 pour deux) | 1 |
| a-4 | Axes et jalons d'un schéma directeur 2029-2031 cohérents avec l'adoption en décembre 2028 (0,5) ; distinction entre schéma directeur et plan de projet, appliquée au schéma de 2021 devenu une liste de projets (0,5) | 1 |

**Réponse attendue**

*L'alignement stratégique* (0,5 pt)

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation (annexe 1.8 ; F01 § 1). Il est **dynamique** : il se refait chaque fois que la stratégie change ; il est **organisationnel** autant que technique : processus, organisation et gouvernance comptent autant que les logiciels. Le modèle SAM de Henderson et Venkatraman (1993) le décrit comme l'ajustement entre choix externes et organisation interne, et l'intégration entre domaine métier et domaine des technologies.

En l'espèce, la stratégie a changé deux fois en deux ans (rachats de 2025 et 2026, plan « ROVANDIS 2031 » en décembre 2027), mais le système d'information est resté celui de trois entreprises distinctes : trois logiciels de gestion de la location, une télématique qui ne sert qu'un réseau, un schéma directeur de 2021 antérieur aux rachats. Il n'est plus aligné.

*Trois risques de désalignement* (1 pt)

| Risque | Objectif de « ROVANDIS 2031 » menacé | Constat de l'annexe 1.2 |
|---|---|---|
| **1. Le service unique est impossible** : le client reste celui d'un réseau, pas du groupe | objectif 1 (intégrer les filiales, service unique quel que soit le réseau) | trois logiciels qui ne partagent ni clients ni matériels ; un client national a trois comptes, trois tarifs, trois factures ; 40 grands comptes ont demandé en vain une facture unique ; environ 600 transferts de matériels ressaisis chaque mois |
| **2. La location connectée et l'utilisation du parc restent hors de portée** | objectif 2 (taux d'utilisation, location connectée) | les données des boîtiers n'alimentent que le logiciel du réseau historique ; SELMORAC Élévation ressaisit les heures, les ateliers et la direction de la durabilité ne reçoivent rien ; un outil de tarification par IA est acheté sans données communes à exploiter |
| **3. Le SI est piloté par l'offre et par la demande de chaque direction, sans priorités** | objectifs 3 et 4 (données de durabilité fiables, sécurité), et les ressources de tous les autres | quatre projets lancés séparément par les directions (maquette d'IA achetée sans la DSI, applications des filiales, outil de durabilité, portail hors DSI), alors que le logiciel commun voulu par la DSI n'est pas lancé, faute de temps ; schéma directeur 2021-2024 jamais révisé, devenu une liste de 45 projets dont 12 réalisés ; 70 % du temps des études et des projets absorbé par la maintenance et l'urgence ; projets hors DSI qui échappent à la sécurité |

*Trois orientations du système d'information* (1 pt)

| Orientation | Objectif servi | Contenu | Condition |
|---|---|---|---|
| **1. Télématique : un parc connecté exploité par tout le groupe** | objectifs 2 et 1 | les données des boîtiers (heures, position, consommation, alertes) alimentent, pour les trois réseaux, la gestion de la location, la facturation à l'usage, les ateliers et la mesure de l'empreinte du parc ; la location connectée devient une offre du groupe | des données de matériels communes aux trois réseaux, donc la convergence des logiciels de location ; un contrat avec le fournisseur de la plateforme qui protège ROVANDIS (question 1.4) |
| **2. IA : une intelligence artificielle utile et gouvernée** | objectif 2 | l'apprentissage automatique au service du taux d'utilisation : prévision de la demande par agence, tarification dynamique, maintenance anticipée à partir des alertes ; projets d'IA décidés dans le portefeuille du groupe, et non achetés par une direction | des données fiables et unifiées d'abord (le modèle n'apprend que sur les données qu'on lui donne) ; un essai limité avant toute généralisation ; une décision humaine sur les prix ; la maîtrise de l'IA du personnel concerné (AI Act, depuis le 2 février 2025, en principe) ; l'analyse détaillée des risques de la tarification n'est pas demandée ici |
| **3. ESG : un SI qui mesure et réduit l'empreinte du parc** | objectifs 3 et 4 | environnement : une collecte outillée et traçable des données de durabilité, alimentée par la consommation mesurée par les boîtiers, à la place des tableurs, et des matériels mieux utilisés, donc moins nombreux à acheter et moins de trajets à vide ; social : des consignes d'utilisation à jour pour les clients (question 1.6) ; gouvernance : des projets arbitrés et sécurisés pour tout le groupe | des responsables désignés pour les données de durabilité et les données télématiques (question 1.2) ; des choix numériques eux-mêmes sobres ; aucune exigence de reporting n'est à détailler ici |

*Les axes et les jalons du schéma directeur 2029-2031* (1 pt)

Le **schéma directeur** est le document de planification qui fixe, pour trois à cinq ans, les orientations du système d'information, sa cible (architecture, organisation), le portefeuille de projets priorisé et les moyens, à partir de la stratégie de l'organisation ; il est piloté et révisé chaque année (F01 § 3.1 ; annexe 1.8).

| Axe | Contenu pour ROVANDIS |
|---|---|
| **1. Applications : converger** | un logiciel commun de gestion de la location pour les trois réseaux, un portail client unique, une application mobile du groupe au lieu d'une par filiale |
| **2. Données : unifier et gouverner** | des données communes des clients et des matériels, des données télématiques et de durabilité dotées d'un responsable (leur architecture détaillée n'est pas l'objet de la question) |
| **3. Organisation et gouvernance : arbitrer ensemble** | une organisation fédérale de la fonction SI (question 1.2), un comité stratégique du SI qui arbitre un portefeuille unique, les projets lancés par les directions repris dans ce portefeuille |
| **4. Infrastructures et sécurité : un socle commun** | rationalisation des hébergements (serveurs de MORLEVANT Modulaire, hébergement choisi par l'équipe produit), sécurité étendue aux filiales, sobriété des infrastructures |

| Jalon | Contenu |
|---|---|
| **avril à juin 2028** | cadrage (commanditaire : Mme TARDAVEL ; comité de pilotage du schéma) ; diagnostic de l'existant : cartographie des applications des trois réseaux, inventaire et revue des quatre projets lancés par les directions, dont certains suspendus jusqu'à l'arbitrage, et de l'étude du logiciel commun |
| **septembre à novembre 2028** | orientations, cible et scénarios ; portefeuille priorisé selon la contribution à « ROVANDIS 2031 », les risques et les ressources de la DSI |
| **décembre 2028** | adoption du schéma directeur 2029-2031 par le comité exécutif |
| **2029** | fondations : instances de gouvernance et organisation cible en place ; contrat de télématique renouvelé pour les trois réseaux ; première version du portail ; choix du logiciel commun de gestion de la location ; location connectée au second semestre |
| **2030** | bascule des filiales sur le logiciel commun ; données télématiques et de durabilité disponibles pour les trois réseaux ; fin des tableurs de durabilité |
| **2031** | IA de prévision et de tarification généralisée si les essais sont concluants et les données fiables ; bilan et préparation du schéma suivant |
| **chaque année, en décembre** | revue du schéma par le comité exécutif : avancement, indicateurs, mise à jour du portefeuille |

**Ce qui le distingue d'un plan de projet** : le schéma directeur se situe au niveau du **portefeuille** et de la **stratégie** : il dit, pour trois ans, quoi faire, pourquoi, dans quel ordre et ce que l'on ne fait pas ; il est décidé par le comité exécutif et révisé chaque année. Un **plan de projet** organise **un seul projet** déjà décidé (tâches, ressources, délais, coûts, risques) et relève du chef de projet et de son comité de pilotage (F01 § 3 ; ET-07). Le schéma de 2021, devenu une liste de 45 projets sans lien avec la stratégie, illustre précisément la dérive à éviter : c'est à cela que répond la demande de M. GALVERDIN (« ce que nous faisons, dans quel ordre, et ce que nous ne faisons pas »).

**Réponses tolérées**
- Lecture par le modèle SAM : le plan relève d'une perspective d'**exécution de la stratégie** (la stratégie métier commande l'organisation, puis le SI) pour l'intégration des filiales, et d'une perspective de **transformation technologique** ou de **potentiel concurrentiel** pour la location connectée ; valorisée si elle reste appliquée au cas.
- Risques formulés autrement (dépendance à des solutions choisies par chaque direction, SI fantôme, dispersion des ressources de la DSI), s'ils sont reliés à un objectif et à un constat.
- Orientation ESG centrée sur l'environnement seul, si elle est reliée à l'objectif 3 et aux tableurs de durabilité.
- Axes présentés selon d'autres découpages (par objectif du plan, ou selon les jalons usuels d'une fusion : infrastructures, personnel, données, applications) ; jalons différents, s'ils respectent l'adoption en décembre 2028 et la période 2029-2031.
- Mention de COBIT 2019 (domaine « aligner, planifier, organiser ») ou d'un comité de gouvernance en appui.

**Erreurs fréquentes**
- *Alignement réduit à l'adoption d'un logiciel unique* (« il suffit d'imposer le logiciel du réseau historique aux filiales ») (ET-06 ; `JUR-G02`).
- *Stratégie réduite à une liste d'outils*, sans objectifs ni constats (« une IA, une application, un portail ») (F01 § 8 ; `JUR-T01`).
- *Schéma directeur confondu avec un plan de projet* : planning détaillé de tâches, horizon d'un an (ET-07).
- *IA présentée comme une solution sans condition* ou confondue avec l'IA générative (la tarification dynamique repose sur l'apprentissage automatique) (ET-09 ; ET-19).
- *Analyse stratégique générale du secteur, calcul de rentabilité des projets, analyse détaillée des risques de la tarification par IA ou exigences de reporting de durabilité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique ; modèle SAM (Henderson et Venkatraman, 1993) | cohérence permanente ; perspectives d'alignement, en appui | `henderson_venkatraman_1993` ; F01 § 1 | publié [V] |
| Schéma directeur et portefeuille | horizon de trois à cinq ans, portefeuille priorisé, révision annuelle ; distinction avec le plan de projet | F01 § 3 ; ET-07 ; `JUR-G08` | notion de cours |
| Apprentissage automatique et IA générative | typologie | F13 § 1 ; ET-09 | notion de cours |
| AI Act (règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744) | maîtrise de l'IA depuis le 02/02/2025, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée [V] |
| COBIT 2019 | gouvernance et management ; domaine « aligner, planifier, organiser », en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |

---

### 1.2 – L'organisation de la fonction système d'information (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) » ; le guide y rattache le positionnement du DSI, du responsable de la sécurité et du responsable des données, et l'analyse d'un organigramme de DSI.

**Annexes mobilisées** : annexes 1.3 (organigramme simplifié, constats), 1.1 (DSI de 65 personnes, 18 informaticiens dans les filiales, trois réseaux) et 1.8 (organisation de la fonction SI, COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèles d'organisation rappelés et modèle actuel caractérisé : centralisé pour le réseau historique, décentralisé pour les filiales, avec une informatique parallèle hors DSI ; au total, une juxtaposition sans gouvernance commune | 0,5 |
| a-2 | Deux limites tirées de l'annexe 1.3 (incohérence et redondances, sécurité inégale, informatique parallèle, arbitrage au cas par cas, données sans responsable) | 0,5 |
| a-3 | Modèle cible recommandé (fédéral) et comparé à une autre option (centralisation complète ou statu quo) selon des critères appliqués au cas (1 pt pour une comparaison argumentée ; 0,5 pour une recommandation sans comparaison) | 1 |
| a-4 | Positionnement de la responsable de la sécurité du SI : hors de la production, rattachée à la direction générale (ou indépendante au sein de la DSI avec accès au comité exécutif), périmètre étendu aux filiales | 0,5 |
| a-5 | Positionnement d'un responsable des données : fonction transverse aux trois réseaux, rattachée à la direction générale (ou à la DSI), qui désigne des propriétaires métier et travaille avec la DSI, la sécurité et le délégué à la protection des données | 0,5 |

**Réponse attendue**

*Le modèle actuel* (0,5 pt)

Une fonction SI **centralisée** confie à une DSI unique la décision et l'exploitation ; une fonction **décentralisée** laisse chaque entité gérer son informatique ; le modèle **fédéral** combine une DSI centrale, qui fixe la gouvernance, l'architecture, la sécurité et le socle commun, et des relais qui servent les besoins locaux ; le modèle **bimodal** sépare un mode stable et un mode exploratoire dans la même DSI (annexe 1.8 ; F01 § 4).

ROVANDIS juxtapose plusieurs modèles sans les avoir choisis : une DSI **centralisée** de 65 personnes pour le réseau historique ; une informatique **décentralisée** dans les filiales (12 informaticiens chez SELMORAC Élévation, 6 chez MORLEVANT Modulaire, rattachés à leur directeur, qui choisissent seuls logiciels, messagerie et hébergement) ; une **informatique parallèle** créée par la direction commerciale (équipe produit du portail, hors DSI, maquette d'IA). Au total, une organisation **décentralisée de fait**, sans gouvernance commune : aucune instance ne réunit la DSI, les métiers et les filiales.

*Deux limites* (0,5 pt)

- **Incohérence et redondances** : trois logiciels de gestion de la location, deux outils de relation client, des serveurs dans un local de MORLEVANT Modulaire, un hébergement choisi seul par l'équipe produit ; la DSI l'apprend après coup. Le service unique de l'objectif 1 est impossible et les coûts se multiplient.
- **Sécurité inégale et non pilotée** : la responsable de la sécurité du SI dépend du responsable de la production, dont elle contrôle les changements ; son périmètre ne couvre ni les filiales ni l'équipe produit ; ses moyens de sensibilisation ont été réaffectés aux serveurs. L'objectif 4 n'a pas de pilote.
- Autres limites admises : arbitrage des demandes au cas par cas par le seul directeur des systèmes d'information (140 en attente) ; données de durabilité et télématiques sans responsable.

*Le modèle cible recommandé : une organisation fédérale* (1 pt)

| Critère | Option recommandée : organisation fédérale | Autre option : centralisation complète (les 18 informaticiens et l'équipe produit rattachés à la DSI du groupe) |
|---|---|---|
| **Cohérence et service unique** | la DSI du groupe fixe pour tous l'architecture (logiciel commun, référentiels), les règles, la sécurité et les contrats ; les filiales appliquent | cohérence maximale et rapide |
| **Proximité des métiers** | les informaticiens des filiales restent auprès de métiers spécifiques (nacelles, bâtiments modulaires) comme relais de la DSI | éloignement des métiers des filiales, rachetées récemment : risque de rejet au moment où il faut les intégrer |
| **Capacité** | la DSI garde la décision et délègue l'exécution locale | une DSI déjà saturée (70 % du temps des études et projets absorbé par l'urgence) reçoit en plus les urgences des filiales |
| **Transition 2029-2031** | adaptée à une convergence progressive des logiciels | pertinente une fois le logiciel commun déployé |

**Recommandation** : l'organisation **fédérale** pendant la durée du schéma directeur.
- Les informaticiens des filiales sont rattachés **fonctionnellement** à la DSI du groupe (règles, architecture, sécurité, choix d'outils soumis à la DSI) et restent auprès des directeurs des filiales pour le service de proximité ; un responsable de chaque pôle siège dans les instances de la DSI.
- L'équipe produit du portail devient une équipe mixte : la direction commerciale garde la responsabilité du besoin, la DSI celle de l'architecture, de l'hébergement et de la sécurité.
- Les demandes passent par un **comité d'arbitrage du portefeuille** mensuel (DSI, métiers, filiales), sous un **comité stratégique du SI** issu du comité exécutif, qui adopte et revoit le schéma directeur (F02 § 6).

*Le positionnement de la responsable de la sécurité du système d'information* (0,5 pt)

Mme Agnès PELTRAND ne peut pas contrôler la production dont elle dépend : elle est **sortie de la production** et rattachée à la direction générale (la directrice générale déléguée), ou, à défaut, directement au directeur des systèmes d'information avec un accès direct au comité exécutif (F12 § 1 ; ET-15). Son **périmètre** devient le groupe entier, filiales et équipe produit comprises, avec un correspondant sécurité dans chaque filiale ; elle dispose de **moyens propres**, arbitrés dans un comité de sécurité, et rend compte au comité exécutif de l'objectif 4. Elle travaille avec le délégué à la protection des données, fonction distincte (ET-29).

*Le positionnement d'un responsable des données* (0,5 pt)

Un **responsable des données** (*Chief Data Officer*, à ne pas confondre avec le *Chief Digital Officer*) porte la stratégie et la gouvernance des données du groupe (F07 § 8.1). Parce que les données en jeu sont des données métier (clients, matériels, télématique, durabilité) partagées par les trois réseaux, il est rattaché à la **direction générale**, ou à la DSI avec un mandat du comité exécutif. Il désigne pour chaque domaine un **propriétaire métier** (par exemple la direction de la durabilité pour les données de durabilité, la direction des opérations pour les données télématiques), qui comble l'absence de responsable relevée dans l'annexe 1.3 ; il travaille avec la DSI (outils), la responsable de la sécurité (protection) et le délégué à la protection des données (données personnelles). Le détail de la gouvernance des données télématiques n'est pas attendu.

**Réponses tolérées**
- Recommandation de la centralisation, si elle organise la proximité (pôles de la DSI dans les filiales) et la progressivité ; organisation hybride où les informaticiens des filiales sont rattachés hiérarchiquement à la DSI du groupe tout en restant sur place.
- Responsable de la sécurité rattachée au directeur des systèmes d'information, si elle est indépendante de la production et a accès au comité exécutif.
- Comparaison rédigée plutôt qu'en tableau ; autre option comparée (statu quo décentralisé), si les critères sont appliqués au cas.

**Erreurs fréquentes**
- *Fédéral confondu avec décentralisé*, ou *bimodal confondu avec « hybride entre interne et externe »* (F01 § 8).
- *Recommandation sans les faits de l'annexe* (choix d'outils des filiales, équipe produit hors DSI, responsable de la sécurité dans la production, 140 demandes en attente) (`JUR-G05` ; `JUR-T03`).
- *Responsable de la sécurité présentée comme une technicienne* ou laissée sous la production (ET-15) ; *délégué à la protection des données confondu avec le responsable de la sécurité* (ET-29).
- *Responsable des données confondu avec un directeur du numérique* (F07 § 8.1).
- *Gestion des compétences, masse salariale ou droit du travail* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles d'organisation de la DSI | centralisé, décentralisé, fédéral, bimodal ; forces et limites | F01 § 4 et § 8 | notion de cours |
| Comitologie | comité stratégique du SI, comité d'arbitrage du portefeuille, comité de sécurité | F02 § 6 | notion de cours |
| Responsable de la sécurité du SI | rattachement à la direction, indépendance de la production | F12 § 1 ; ET-15 | notion de cours |
| Responsable des données, propriétaires de données | rôles de la gouvernance des données | F07 § 8.1 | notion de cours |
| Délégué à la protection des données | fonction distincte, indépendante | F15 § 1 ; ET-29 | notion de cours |
| COBIT 2019 | distinction gouvernance et management, en appui | `cobit_2019` ; F02 § 2 et § 3 | en vigueur [V] |

---

### 1.3 – Les impacts de la location connectée sur les métiers des agences (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (projet, travail actuel, réactions des agences), 1.5 (dépendance à la plateforme de TRAMELYS), 1.1 (boîtiers sur 55 % du parc, plateforme en mode SaaS) et 1.8 (objets connectés et plateforme en mode SaaS, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Nouvelle architecture caractérisée (boîtiers connectés, plateforme en mode SaaS, portail en libre-service, logiciel des ateliers reliés) et impacts organisationnels sur les trois métiers, tirés de l'annexe 1.4 (1 pt pour les trois métiers ; 0,5 pour deux) | 1 |
| a-2 | Impacts juridiques, en principe : la mesure du boîtier fonde la facture (preuve de l'usage, information et contestation du client), responsabilité en cas d'erreur de mesure envers le client et recours limité envers le fournisseur, données personnelles des conducteurs | 0,5 |
| a-3 | Impacts comptables, en principe : un chiffre d'affaires calculé à partir de données mesurées hors de la facturation, d'où une piste d'audit du boîtier à la facture et des contrôles de fiabilité ; revenus plus variables | 0,5 |

**Réponse attendue**

*Une nouvelle architecture qui transforme les métiers* (1 pt)

La location connectée relie des **objets connectés** (les boîtiers), une **plateforme en mode SaaS** exploitée par TRAMELYS, le **portail** en libre-service, le logiciel de gestion de la location et celui des ateliers : la donnée d'usage, mesurée et transmise sans intervention humaine, déclenche la facture et l'intervention. Le changement est d'abord organisationnel : le travail de saisie et de rapprochement disparaît, celui de contrôle, de conseil et de traitement des exceptions grandit.

| Métier | Aujourd'hui (annexe 1.4) | Demain | Points d'attention |
|---|---|---|---|
| **Agents de comptoir** | contrats préparés à la main (une quinzaine de minutes), vérification au départ et au retour, bon de retour papier | moins de saisie : le client réserve et déclare la restitution sur le portail ; l'agent devient conseiller (choix du matériel, consignes d'utilisation : question 1.6), accompagne les clients vers le libre-service et traite les exceptions (retours non déclarés, zones de retrait) | inquiétude exprimée (« à quoi servons-nous ? ») : rôle à redéfinir et à expliquer, conduite du changement (F05 § 7) |
| **Techniciens d'atelier** | intervention sur panne signalée, entretien planifié sur des relevés faits au retour | maintenance planifiée sur les seuils d'heures et les alertes reçues dans le logiciel des ateliers, avant la panne ; matériels plus disponibles (objectif 2) | règles de tri et de priorité des alertes, horaires de traitement à définir (« une alerte à trois heures du matin, qui la traite ? ») ; alertes à fiabiliser |
| **Service de facturation** | rapprochement des bons papier, des contrats et des relevés ; factures une dizaine de jours après la restitution | facture calculée automatiquement à partir des heures mesurées ; travail recentré sur le contrôle des anomalies (heures nulles ou incohérentes, boîtier silencieux) et le traitement des contestations | 4 % de factures contestées aujourd'hui : il faut une mesure partagée avec le client et une procédure de contestation |

*Impacts juridiques, en principe* (0,5 pt)

- **La mesure devient la base du prix** : le contrat de location proposé au client doit prévoir que la facture repose sur les heures mesurées par le boîtier, comment le client les consulte (sur le portail) et comment il les conteste ; leur analyse juridique n'est pas attendue.
- **Preuve** : ROVANDIS doit pouvoir prouver la mesure facturée : données horodatées, conservées, non modifiables et rattachées au contrat ; une mesure consultable par le client réduit les contestations.
- **Responsabilité en cas d'erreur de mesure** : envers le client, c'est ROVANDIS qui facture et répond de l'erreur ; son recours contre TRAMELYS dépend du contrat, aujourd'hui plafonné à un mois d'abonnement (annexe 1.5, question 1.4). Le passage par un service en mode SaaS ne transfère pas la responsabilité du client (F03 § 5.2).
- **Données personnelles** : la position d'un matériel, dès lors qu'elle peut être rattachée au conducteur identifié par son badge, et l'identité de ce conducteur sont des données personnelles ; elles sont protégées et utilisées seulement pour les finalités annoncées (RGPD, en principe ; annexe 1.8).

*Impacts comptables, en principe* (0,5 pt)

Le chiffre d'affaires des matériels équipés sera calculé à partir de **données produites hors du système de facturation**, par des boîtiers et une plateforme extérieure. Il faut donc une **piste d'audit** continue : chaque facture se rattache aux mesures qui la fondent, de la plateforme au logiciel de location puis au PGI ; et des **contrôles** de fiabilité des données de facturation (rapprochement automatique des heures mesurées et facturées, traitement des mesures aberrantes, suivi des avoirs consécutifs aux contestations). Les revenus deviennent plus **variables** (prix à l'heure au lieu du jour), ce qui modifie les prévisions de facturation. Aucune écriture ni aucune règle comptable n'est attendue.

**Réponses tolérées**
- Impacts sur d'autres métiers (commerciaux, qui vendent une nouvelle offre ; clients, qui deviennent acteurs du processus), valorisés dans la limite de l'item.
- Mention de la signature électronique des contrats et des déclarations de restitution comme élément de preuve, en principe.
- Impacts comptables présentés comme un enjeu de fiabilité de l'information financière et de contrôle interne, sans règle comptable.

**Erreurs fréquentes**
- *Impacts réduits à la technique* (boîtiers, réseau, plateforme) sans les métiers (`JUR-T03` ; ET-20).
- *Mesure du boîtier présentée comme infaillible* : sans contrôle ni contestation possible (`JUR-D06`).
- *« La plateforme est en mode SaaS, l'erreur est l'affaire de TRAMELYS »* (ET-30 ; F03 § 7).
- *Écritures, règles de reconnaissance du chiffre d'affaires, droit de la location ou analyse des conditions générales* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Objets connectés et effets métiers | technologies émergentes analysées dans leurs effets sur les métiers | F03 § 0 | notion de cours |
| Mode SaaS et responsabilité partagée | le client reste responsable de ses données et de ses usages | F03 § 5.1 et § 5.2 ; ET-30 | notion de cours |
| Conduite du changement | rôle redéfini, accompagnement | F05 § 7 | notion de cours |
| RGPD | position des matériels et identité des conducteurs, en principe | `rgpd` | en vigueur [V] |

---

### 1.4 – Le projet de contrat avec TRAMELYS (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du projet de contrat et commentaires de la DSI), 1.4 (facturation à l'usage), 1.1 (plateforme télématique en mode SaaS) et 1.8 (contrat de services numériques, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Niveaux de service et pénalités : « meilleurs efforts », ni valeur ni mesure ni pénalité, trois interruptions de plus d'une journée en 2027 ; principe : SLA chiffré, mesure contrôlable, délai de rétablissement, pénalités appliquées | 0,5 |
| a-2 | Responsabilité : plafond d'un mois d'abonnement, toutes causes confondues, face à des erreurs qui toucheraient des milliers de factures ; principe : plafond proportionné au risque, dommages graves hors plafond | 0,5 |
| a-3 | Confidentialité et sous-traitance des données personnelles : aucun article sur la position et l'identité des conducteurs, sous-traitants inconnus, usage libre des données agrégées ; principe : contrat qui encadre le traitement, sous-traitants autorisés et listés, données agrégées anonymisées et à usage limité | 0,5 |
| a-4 | Localisation et réversibilité : « dans le monde entier », restitution « dans le format du fournisseur » en trente jours ; principe : localisation déclarée, plan de réversibilité (format ouvert et documenté, assistance, essai) | 0,5 |

**Réponse attendue**

Avec un service en mode SaaS, ROVANDIS ne détient pas la plateforme : ses garanties tiennent au contrat, et elle reste responsable de ses données et de la facture envoyée à ses clients (F03 § 5.2 ; F04 § 7). La location connectée accroît la dépendance : demain, la facturation des matériels équipés repose sur les données de TRAMELYS. Quatre points sont à sécuriser.

| Domaine | Point du projet à sécuriser (annexe 1.5) | Principe de la clause à obtenir |
|---|---|---|
| **Niveaux de service et pénalités** (0,5 pt) | article 5 : TRAMELYS « met en œuvre ses meilleurs efforts », sans valeur de disponibilité, sans mesure et sans pénalité ; trois interruptions de plus d'une journée en 2027, sans compensation | une convention de niveaux de service (SLA) : disponibilité chiffrée par mois, délai de transmission des données et délai de rétablissement garantis, renforcés aux périodes de facturation ; mesure contrôlable par ROVANDIS et rapport mensuel ; pénalités effectivement appliquées en cas de manquement (ITIL, en principe) |
| **Responsabilité** (0,5 pt) | article 8 : responsabilité limitée à un mois d'abonnement (environ 90 000 €), « toutes causes confondues », alors qu'une erreur de mesure toucherait des milliers de factures | un plafond proportionné au risque réel (par exemple fondé sur l'abonnement annuel) ; les dommages les plus graves (manquement à la confidentialité, violation de données, erreur de mesure répétée) exclus du plafond ; un engagement sur l'exactitude et la complétude des données transmises ; une assurance du fournisseur qui couvre ces risques |
| **Confidentialité et sous-traitance des données personnelles** (0,5 pt) | aucun article sur les données personnelles (position des matériels, identité des conducteurs badgés) ; article 10 : sous-traitants jamais listés ; article 12 : usage et commercialisation libres des « données agrégées », non définies | un contrat qui encadre le traitement que TRAMELYS fait des données pour le compte de ROVANDIS (RGPD, en principe ; annexe 1.8) : instructions, sécurité, confidentialité imposée à toute la chaîne, sous-traitants listés et soumis à l'accord préalable de ROVANDIS, aide et information sans délai en cas de violation, sort des données en fin de contrat ; données agrégées définies, rendues anonymes et réservées à l'amélioration du service, toute autre utilisation soumise à l'accord de ROVANDIS |
| **Localisation des données et réversibilité** (0,5 pt) | article 10 : données hébergées « dans le monde entier » ; article 14 : restitution « dans le format du fournisseur », sur demande, dans les trente jours, puis suppression ; aucun format documenté, aucune assistance, aucun essai | une localisation déclarée des données (par exemple dans l'Union européenne) et la liste des sites ; un plan de réversibilité : restitution de toutes les données et de leur historique dans un format ouvert et documenté, assistance de TRAMELYS, maintien du service pendant la transition, essai de restitution avant la fin du contrat, suppression attestée ensuite |

Ces clauses sont à obtenir avant la signature du contrat 2029-2033, puisque la location connectée est prévue au second semestre 2029.

**Réponses tolérées**
- Usage des données agrégées traité comme un point de confidentialité des données de ROVANDIS plutôt que des données personnelles, si la réponse couvre aussi les données personnelles des conducteurs.
- Mention d'une clause d'audit, d'un comité de suivi du contrat ou d'une valeur cible de disponibilité proposée librement et justifiée par la facturation.
- Engagement de TRAMELYS sur un résultat mesurable (disponibilité, exactitude des données) plutôt que sur ses seuls efforts, présenté en principe.

**Erreurs fréquentes**
- *SLA sans mesure contrôlable ni conséquence* ; SLA confondu avec un accord interne entre équipes (OLA) (ET-22 ; F04 § 7).
- *Externalisation présentée comme un transfert de responsabilité* (« c'est TRAMELYS qui répond des erreurs ») (F04 § 7 ; `JUR-A05`).
- *Données présentées comme appartenant au fournisseur* ; réversibilité oubliée (F04 § 7 ; `JUR-G11`).
- *Analyse juridique des clauses, qualification des parties au regard du RGPD, négociation ou choix d'un autre fournisseur* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Niveaux de service et pénalités | SLA mesurables, conséquences du non-respect | F04 § 3 ; ET-22 | notion de cours |
| Clauses critiques | responsabilité et plafond, confidentialité, sous-traitance, réversibilité | F04 § 4 et § 6 | notion de cours |
| Réversibilité | reprise des données en fin de contrat, format, essai | F03 § 5.3 | notion de cours |
| ITIL | gestion des services et des niveaux de service, en principe | `itil` ; F02 § 5 | en vigueur [V] |
| RGPD | contrat avec un prestataire qui traite des données pour le compte d'un organisme, en principe | `rgpd` ; F15 § 5 | en vigueur [V] |

---

### 1.5 – Les besoins du futur portail (1,5 point)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique » ; le guide y rattache l'expression des besoins, la priorisation (MoSCoW) et le rôle des utilisateurs. Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (besoins exprimés, atelier de lancement, date de mise en service), 1.2 (trois logiciels, demande de facture unique), 1.4 (location connectée au second semestre 2029) et 1.8 (cahier des charges et priorisation).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Méthode MoSCoW présentée et huit besoins classés de façon cohérente avec la date de mise en service (début 2029), le plan « ROVANDIS 2031 » et les contraintes du cas | 0,5 |
| a-2 | Deux classements justifiés par des faits des annexes (objectif servi, dépendance à des données ou à un logiciel commun, date) | 0,5 |
| a-3 | Rôle des utilisateurs dans l'élaboration (expression des besoins, priorisation) et la validation (relecture des exigences et des critères d'acceptation, recette) du cahier des charges, avec les utilisateurs du cas, absents de l'atelier de lancement | 0,5 |

**Réponse attendue**

*La méthode MoSCoW et le classement* (0,5 pt)

Le cahier des charges exprime le besoin sous forme d'exigences **priorisées** (annexe 1.8 ; F05 § 3). La méthode **MoSCoW** classe chaque exigence en *Must have* (indispensable : sans elle, la version n'a pas de sens), *Should have* (importante, mais une solution d'attente existe), *Could have* (souhaitable si le temps le permet) et *Won't have this time* (écartée de cette version, pas forcément abandonnée) (F05 § 2.2). Elle s'applique d'autant mieux ici que la date est fixée (début 2029) : c'est le contenu qui s'ajuste. Le candidat classe huit besoins ; le tableau en propose dix.

| Besoin | Classement proposé | Raison |
|---|---|---|
| B1 Réserver avec un seul compte dans les trois réseaux | **Must** | cœur de l'objectif 1 (service unique quel que soit le réseau) et raison d'être du portail unique |
| B3 Signature électronique des contrats et des restitutions | **Must** | supprime la préparation des contrats à la main ; condition du libre-service prévu au second semestre 2029 |
| B8 Télécharger ses factures | **Must** pour le téléchargement ; **Should** pour la facture unique | chaque logiciel de location émet déjà ses propres factures : les rendre téléchargeables sur le portail ne dépend pas de la convergence ; la facture unique demandée par 40 grands comptes suppose la convergence des trois logiciels de facturation (annexe 1.2), pas acquise début 2029 |
| B7 Alerte avant la date de restitution | **Should** | réduit les retours en retard et améliore l'utilisation du parc (objectif 2), mais les agences peuvent relancer en attendant |
| B4 Devis instantané | **Should** | attendu par les commerciaux, mais les trois réseaux ont trois tarifs : il faut d'abord les harmoniser |
| B2 Heures et position en temps réel | **Should** (ou **Could**) | sert la location connectée (objectif 2), prévue au second semestre 2029 ; les données des filiales ne sont pas encore reçues ; la position des matériels touche aux données personnelles des conducteurs |
| B9 Tableau de bord carbone par chantier | **Could** | sert l'objectif 3, mais les données de durabilité sont encore dans des tableurs : à prévoir une fois fiabilisées |
| B5 Catalogue en trois langues | **Could** | demandé par un seul segment (événementiel) ; clientèle en France |
| B10 Messagerie instantanée | **Won't have this time** | charge nouvelle pour les comptoirs, sans lien direct avec le plan ; téléphone et courriel suffisent pour la première version |
| B6 Points de fidélité | **Won't have this time** | ne sert aucun objectif de « ROVANDIS 2031 » ; demandé par la seule direction commerciale |

*Deux classements justifiés* (0,5 pt)

Exemples attendus : **B1 en Must**, parce que le premier objectif du plan est un service unique quel que soit le réseau et qu'un client national a aujourd'hui trois comptes (annexe 1.2) ; **B9 en Could**, parce qu'un tableau de bord carbone affiché aux clients avec des données issues de tableurs exposerait ROVANDIS à publier des chiffres non fiables : il vient après la fiabilisation des données de durabilité (objectif 3). Toute justification appuyée sur un fait des annexes est acceptée.

*Le rôle des utilisateurs* (0,5 pt)

Les utilisateurs étaient **absents** de l'atelier de lancement : ni client, ni agent de comptoir, ni DSI. Or le cahier des charges est rédigé par la maîtrise d'ouvrage **avec les utilisateurs** et validé par le commanditaire (F05 § 1 et § 3).
- **Élaboration** : des utilisateurs clés des trois réseaux (agents de comptoir de chaque réseau, clients grands comptes et petites entreprises, service de facturation, techniciens pour les alertes) participent à des ateliers et à l'observation du travail aux comptoirs ; ils expriment leurs besoins, en décrivent les cas d'usage et participent au classement MoSCoW.
- **Validation** : ils relisent les exigences et leurs critères d'acceptation, valident les maquettes, puis réalisent la recette fonctionnelle sur des parcours réels avant la mise en service ; la direction commerciale, maîtrise d'ouvrage, valide le cahier des charges, et la DSI, maîtrise d'œuvre, en garantit la faisabilité ; le délégué à la protection des données est associé pour les données de position (F15 § 4).

**Réponses tolérées**
- Autres classements, s'ils sont justifiés par le cas (par exemple B3 en Should parce que le libre-service n'arrive qu'au second semestre 2029, B2 en Could, B10 en Could).
- B8 classé en un seul bloc (Must ou Should), si la justification traite de la facture unique.
- Mention de comptes rendus validés, d'un panel de clients ou d'utilisateurs clés désignés dans chaque réseau.

**Erreurs fréquentes**
- *Tout classé en Must*, ou classement sans lien avec la date et les objectifs (F05 § 3).
- *Won't have compris comme « jamais »* au lieu de « pas dans cette version ».
- *Utilisateurs consultés seulement à la recette* ; maîtrise d'ouvrage et maîtrise d'œuvre inversées (ET-32).
- *Chiffrage du projet, choix d'une méthode de projet, structure complète du cahier des charges ou plan qualité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Priorisation MoSCoW | Must, Should, Could, Won't have this time | F05 § 2.2 | notion de cours |
| Cahier des charges | exigences priorisées, rédaction avec les utilisateurs, validation | F05 § 3 | notion de cours |
| Acteurs du projet | maîtrise d'ouvrage, maîtrise d'œuvre, utilisateurs clés, commanditaire | F05 § 1 ; ET-32 | notion de cours |
| Protection des données dès la conception | données de position, en principe | F15 § 4 ; `rgpd` | en vigueur [V] |

---

### 1.6 – La gouvernance d'une base de connaissances commune aux comptoirs (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (trois bases, témoignages), 1.1 (trois réseaux, 290 agences) et 1.8 (gouvernance d'un dispositif de connaissances, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance d'un dispositif de connaissances définie (rôles, règles, indicateurs ; démarche qui ne se réduit pas à un outil) et diagnostic tiré de l'annexe 1.7 (2 700 fiches, un tiers non relues depuis plus de trois ans, aucun responsable ni validation, fiches contradictoires, consigne périmée, bases cloisonnées par réseau, aucune statistique) | 0,5 |
| a-2 | Rôles et responsabilités attribués à des acteurs du cas : sponsor, responsable de la base, référents par famille de matériels, contributeurs, DSI | 0,5 |
| a-3 | Politique de mise à jour et de validation des consignes de sécurité d'utilisation : propriétaire et date de validation par fiche, double validation, revue périodique et à chaque nouveau modèle, retrait et historique des versions, signalement par les comptoirs | 0,5 |
| a-4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), un d'usage et un de qualité, reliés aux constats (0,5 pour deux indicateurs complets ; 0 si un seul) | 0,5 |

**Réponse attendue**

*La gouvernance et le diagnostic* (0,5 pt)

**Gouverner** un dispositif de connaissances, c'est fixer qui en répond, qui produit, qui valide et qui anime, selon quelles règles de publication, de mise à jour et de retrait, et le piloter par des indicateurs d'usage et de qualité ; c'est une démarche qui associe outils, processus et culture, et non le choix d'un outil (annexe 1.8 ; F06 § 2.2 ; ET-21).

Les trois bases de ROVANDIS en sont dépourvues : **2 700 fiches**, dont **900, soit un tiers**, non relues depuis plus de trois ans ; aucune mise à jour depuis les rachats ; **aucun responsable** (l'ancien responsable technique de SELMORAC Élévation est parti en 2026) ; personne ne valide ni ne retire une fiche ; des fiches **contradictoires** sur le choix d'un groupe électrogène ; une **consigne d'utilisation périmée** depuis le changement de modèle de 2025, citée par un client après un incident sans blessé ; des bases **cloisonnées** par réseau alors que les agences louent désormais les matériels des trois réseaux ; **aucune statistique** de consultation ; et des savoirs restés tacites (« je demande au collègue qui sait »).

*Rôles et responsabilités* (0,5 pt)

| Rôle | Titulaire proposé | Responsabilités |
|---|---|---|
| **Sponsor** | Mme Isabelle VARNESSON, directrice des opérations du groupe | répond de la base devant le comité exécutif ; fixe les priorités (consignes de sécurité d'abord) ; arbitre les moyens et le temps des référents |
| **Responsable de la base** (gestionnaire des connaissances) | une personne désignée à la direction des opérations du groupe | conduit la fusion des trois bases, fixe les modèles de fiches, anime les contributeurs, organise les revues, suit les indicateurs |
| **Référents par famille de matériels** | un expert technique par famille (terrassement, chariots, outillage, nacelles, groupes électrogènes, bâtiments modulaires), issu des ateliers ou des services techniques des réseaux | propriétaires des fiches de leur famille ; rédigent ou valident chaque fiche ; tranchent entre fiches contradictoires ; revoient leurs fiches selon le calendrier |
| **Contributeurs** | agents de comptoir, techniciens, commerciaux des trois réseaux, et les « collègues qui savent » | proposent des fiches, signalent une fiche fausse ou périmée ; les plus expérimentés mettent par écrit leurs savoirs avec l'aide du responsable (externalisation des savoirs tacites, au sens du modèle SECI) |
| **DSI** | direction des systèmes d'information du groupe | ouvre la base aux comptoirs des trois réseaux, gère les droits (seuls les référents publient), conserve l'historique des versions, produit les statistiques de consultation |

*La politique de mise à jour et de validation des consignes de sécurité d'utilisation* (0,5 pt)

- **Une fiche, un propriétaire, une date de validation et une date de prochaine revue**, affichées sur la fiche et sur toute version remise au client ; une fiche sans référent n'est pas publiée.
- **Double validation des consignes de sécurité d'utilisation** avant publication : le référent de la famille, puis le responsable technique du réseau concerné ; leur contenu technique reste fondé sur la documentation du constructeur et n'est pas l'objet de la question.
- **Revue** : au moins une fois par an pour les consignes de sécurité, et obligatoirement avant la mise en location de tout nouveau modèle ; les 900 fiches non relues sont traitées en priorité, en commençant par les consignes des nacelles et des groupes électrogènes.
- **Retrait et historique** : une consigne remplacée est retirée immédiatement de la consultation et archivée avec sa date, pour savoir quelle version était en vigueur à une date donnée ; les agences sont prévenues de chaque changement de consigne.
- **Fusion** : une seule fiche par matériel et par situation dans la base commune ; les fiches contradictoires sont arbitrées par le référent.
- **Signalement** : depuis le comptoir, tout agent signale une fiche douteuse ; le référent la traite dans un délai fixé, plus court pour une consigne de sécurité.

*Deux indicateurs de pilotage* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Usage : part des agents de comptoir actifs sur la base commune** | agents de comptoir ayant consulté la base au moins une fois dans le mois / agents de comptoir des trois réseaux × 100 | journaux de consultation de la base, agrégés par agence et par réseau, rapprochés de la liste des agents de comptoir | mensuelle | au moins 80 % dans chacun des trois réseaux fin 2029 (aujourd'hui non mesuré) | apprentissage |
| **Qualité : part des consignes de sécurité d'utilisation validées depuis moins de douze mois** | consignes de sécurité d'utilisation validées par leur référent au cours des douze derniers mois / consignes de sécurité d'utilisation publiées × 100 | base commune (date de validation et type de chaque fiche) | mensuelle | 100 % à l'ouverture de la base commune, puis en permanence | processus |

Les journaux de consultation portent sur des salariés : ils sont agrégés et utilisés seulement pour piloter la base (RGPD, en principe).

**Réponses tolérées**
- Sponsor différent (directrice générale déléguée, directeur commercial), si une seule personne en répond et si validation et animation sont distinguées.
- Autres indicateurs complets : part des fiches non relues depuis plus de trois ans (un tiers aujourd'hui ; cible nulle) ; délai moyen de retrait d'une consigne périmée ; nombre de fiches contradictoires restantes ; part des fiches consultées au moins une fois dans le trimestre ; axe client accepté pour un indicateur d'usage relié au conseil donné aux clients.
- Mention de communautés de pratique entre réseaux ou du modèle SECI en appui, si la réponse reste centrée sur la gouvernance.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à l'outil* (« une nouvelle base suffit ») ou à la numérisation (ET-21 ; limite du programme).
- *Rôles sans responsabilités précises*, ou un seul « administrateur » qui fait tout (`JUR-T01`).
- *Indicateurs incomplets ou génériques* (« nombre de fiches »), sans formule, source, fréquence, cible et axe (ET-18 ; `JUR-A02`).
- *Contenu des règles de sécurité des machines, gestion des compétences des agents ou choix d'un outil* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance des dispositifs de connaissances | rôles, règles, indicateurs | F06 § 2.2 ; ET-21 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi, 1995) | externalisation des savoirs tacites, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
| RGPD | journaux de consultation des salariés, en principe | `rgpd` | en vigueur [V] |
