# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 39

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Orienter, organiser et faire évoluer le système d'information | 14 | 1.1 à 1.6 | `exercices/ex115_alignement_rachats_organisation_dsi_location_connectee_contrat_telematique_portail_comptoirs` |
| 2 – Modéliser, analyser et gouverner les données et revoir le pilotage | 12 | 2.1 à 2.5 | `exercices/ex116_mcd_locations_clients_uniques_utilisation_parc_donnees_telematiques_reporting_agences` |
| 3 – Auditer, sécuriser et rendre durable le système d'information | 14 | 3.1 à 3.5 | `exercices/ex117_audit_retours_dommages_registre_vols_risques_tarification_confiance_csrd_parc` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)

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

---

## DOSSIER 2 – MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET REVOIR LE PILOTAGE (12 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des données de la location | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 Une architecture orientée données pour les clients et la télématique | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 1,5 |
| 2.3 La chaîne de traitement et la lecture du taux d'utilisation du parc | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.4 La gouvernance des données télématiques | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2 |
| 2.5 La revue du reporting mensuel des agences | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2 |
| **Dossier 2 – Modéliser, analyser et gouverner les données et revoir le pilotage** |  | **12** |

Répartition indicative : connaissances (modèle conceptuel, cardinalités, règles de passage, modèle relationnel ; entrepôt, lac et référentiel de données maîtres ; chaîne de traitement et nettoyage ; biais de lecture d'un graphique, corrélation et causalité ; gouvernance des données, propriétaire et intendant, cycle de vie ; roue de Deming, indicateur à cinq champs) environ 3 points (la moitié des items 2.1-1, 2.1-2, 2.1-4, 2.2-1, 2.3-1, 2.4-1 et 2.5-2, le tiers des items 2.3-3 et 2.3-4) ; analyse des annexes et recommandations environ 9 points, soit 75 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Le modèle des données de la location (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle relationnel faits à la main à partir de six règles de gestion écrites (cinq entités, quatre associations hiérarchiques, une association plusieurs à plusieurs porteuse de cinq données). Limites : aucune requête ; modèle physique seulement nommé ; aucune normalisation au-delà de la troisième forme normale ; ni réseau, ni famille, ni constructeur, ni secteur en entités ; le choix du futur logiciel commun et son cahier des charges ne sont pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (trois logiciels qui numérotent chacun agences, clients, matériels et contrats ; règles de gestion RG1 à RG6 ; consignes) ; annexe 1.1 (trois réseaux, 150 000 matériels, 70 000 clients, 290 agences, objectif 1 de « ROVANDIS 2031 » : un service unique quel que soit le réseau).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Cinq entités avec leur identifiant et des attributs élémentaires tirés de RG1 à RG6, sans attribut calculé ; réseau, famille, constructeur et secteur en attributs | 0,5 |
| 2 | Quatre associations hiérarchiques (appartenir, rattacher, conclure, établir) avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles et le 1,n de l'agence pour les matériels | 0,5 |
| 3 | Association porter sur (contrat 1,n, matériel 0,n) porteuse des dates de départ et de retour, des heures relevées et du prix convenu ; place du prix convenu justifiée (il dépend du couple contrat – matériel, le prix de base reste dans le modèle) | 0,5 |
| 4 | Règles de passage énoncées ; modèle relationnel de six tables : clés primaires, clés étrangères (#), table Location à clé composée portant les cinq attributs de l'association | 1 |

**Réponse attendue**

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour l'association porter sur) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique et de tout logiciel (F07 § 1 et 2). C'est le bon niveau pour faire valider par les trois réseaux un modèle commun, avant tout choix de logiciel. Les identifiants sont soulignés.

Entités et attributs :
- **Agence** (<u>code_agence</u>, nom_agence, reseau, commune) (RG1) ;
- **Modèle** (<u>code_modele</u>, designation, famille, constructeur, prix_jour_base) (RG2) ;
- **Matériel** (<u>num_parc</u>, num_serie, annee_mise_service, equipe_boitier) (RG3) ;
- **Client** (<u>num_client</u>, raison_sociale, siren, adresse_facturation, secteur) (RG4) ;
- **Contrat** (<u>num_contrat</u>, date_contrat, adresse_chantier) (RG5).

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| appartenir | Matériel **1,1** — Modèle **0,n** | un matériel appartient à un seul modèle ; un modèle peut figurer au catalogue avant l'arrivée de son premier matériel (RG2, RG3) |
| rattacher | Matériel **1,1** — Agence **1,n** | un matériel est rattaché à une seule agence, celle qui en a la charge ; une agence a la charge d'au moins un matériel (RG3) |
| conclure | Contrat **1,1** — Client **0,n** | un contrat est conclu par un seul client ; un client qui vient d'ouvrir son compte n'en a conclu aucun (RG4, RG5) |
| établir | Contrat **1,1** — Agence **0,n** | un contrat est établi auprès d'une seule agence ; une agence qui vient d'ouvrir peut n'en avoir établi aucun (RG5) |
| porter sur (date_depart, date_retour, heures_depart, heures_retour, prix_jour_convenu) | Contrat **1,n** — Matériel **0,n** | un contrat porte sur au moins un matériel ; un matériel figure dans plusieurs contrats successifs, ou dans aucun s'il vient d'entrer dans le parc (RG6) |

Trois choix font la qualité du modèle :
- **les données de chaque matériel loué sont portées par l'association** porter sur : les dates de départ et de retour et les heures relevées n'existent que pour un couple (contrat, matériel). Placées dans le contrat, elles ne pourraient pas différer d'un matériel à l'autre d'un même contrat ; placées dans le matériel, elles seraient écrasées à chaque nouvelle location ;
- **le prix convenu par jour est un attribut de l'association**, car il se négocie pour un matériel dans un contrat (un grand compte comme le groupe TRAVESSOL obtient un prix propre) ; le **prix de base reste un attribut du modèle**, car il vaut pour tous les matériels du modèle (RG2). Le placer dans le matériel le répéterait sur chaque matériel du même modèle ;
- **aucune donnée calculée n'est stockée** : la durée d'une location (date de retour moins date de départ), les heures de fonctionnement d'une location (heures au retour moins heures au départ) et les montants facturés se déduisent des données enregistrées (consigne de l'annexe 2.1).

**Le modèle relationnel** (1 pt) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1, l'identifiant de l'entité de l'autre côté migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est obligatoire si la cardinalité est 1,1 : #code_modele et #code_agence dans Matériel, #num_client et #code_agence dans Contrat ;
3. pour une association dont les deux pattes ont une cardinalité maximale n, une table est créée ; sa clé primaire est composée des identifiants des deux entités, qui sont aussi des clés étrangères, et elle porte les attributs de l'association : c'est la table Location, dont la clé interdit d'enregistrer deux fois le même matériel dans le même contrat (RG6).

- Agence (<u>code_agence</u>, nom_agence, reseau, commune)
- Modele (<u>code_modele</u>, designation, famille, constructeur, prix_jour_base)
- Materiel (<u>num_parc</u>, num_serie, annee_mise_service, equipe_boitier, #code_modele, #code_agence)
- Client (<u>num_client</u>, raison_sociale, siren, adresse_facturation, secteur)
- Contrat (<u>num_contrat</u>, date_contrat, adresse_chantier, #num_client, #code_agence)
- Location (<u>#num_contrat, #num_parc</u>, date_depart, date_retour, heures_depart, heures_retour, prix_jour_convenu)

La table Materiel comporte deux clés étrangères distinctes vers deux tables différentes, et la table Contrat aussi : #code_agence désigne, dans Materiel, l'agence de rattachement, et, dans Contrat, l'agence qui a établi le contrat ; les deux peuvent différer quand un matériel est prêté à une autre agence. Le modèle physique (types des colonnes, index sur les clés étrangères de Location, date de retour vide tant que le matériel n'est pas rendu) se déduirait du modèle relationnel ; il n'est pas demandé.

Le modèle ne garantit pas à lui seul certaines règles, qui se contrôlent à l'enregistrement (valorisé dans l'item 4 s'il est signalé, sans être exigé) : un même matériel ne peut pas être loué dans deux contrats sur des périodes qui se chevauchent ; la date de retour suit la date de départ ; les heures au retour sont au moins égales aux heures au départ ; l'historique des rattachements n'est pas conservé (RG3), ce qui empêche de savoir quelle agence avait un matériel à une date passée.

**Réponses tolérées**
- Association rattacher notée 0,n du côté de l'agence, si le candidat le justifie (agence qui vient d'ouvrir) ; contraire à RG3 (pénalité légère).
- Entité « Ligne de location » identifiée par un numéro propre, reliée au contrat (1,1 – 1,n) et au matériel (1,1 – 0,n), si ses attributs sont les cinq données de RG6 et si le candidat signale qu'il faut alors une contrainte d'unicité sur le couple (contrat, matériel) ; le modèle compte alors six entités, au-delà des cinq de l'annexe (pénalité légère).
- Agence de rattachement et agence du contrat confondues en une seule association, si le candidat pose l'hypothèse qu'un matériel n'est loué que par son agence ; contraire à la réalité des prêts entre agences (pénalité légère).
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle relationnel confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle relationnel non dérivé du modèle conceptuel.
- *Dates, heures ou prix convenu placés dans le contrat ou dans le matériel* — ils dépendent du couple contrat – matériel (RG6).
- *Prix de base placé dans le matériel ou dans la location* — il dépend du seul modèle (RG2) ; le répéter crée des incohérences.
- *Réseau, famille, constructeur ou secteur modélisés en entités* — contraire à la consigne de l'annexe 2.1.
- *Durées, heures de fonctionnement d'une location ou montants stockés* — contraire à la consigne ; risque d'incohérence avec les données enregistrées.
- *Table Location oubliée* — l'association plusieurs à plusieurs ne se traduit pas par une clé étrangère.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle relationnel | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Association porteuse de données ; attributs calculés non stockés | méthode | F07 § 2 et 4 | notion de cours |

---

### 2.2 – Une architecture orientée données pour les clients et la télématique (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », comparaison de l'entrepôt de données, du lac de données et du référentiel de données maîtres pour unifier les clients de trois réseaux et exploiter des données télématiques volumineuses et continues, puis choix argumenté d'une architecture complémentaire. Limites : aucun nom de produit, aucun dimensionnement technique, aucun détail technique des échanges, aucun chiffrage du projet ; ni logiciel commun de gestion de la location, ni portail, ni contrat avec TRAMELYS (dossier 1).

**Annexes mobilisées** : annexe 2.2 (groupe TRAVESSOL : trois numéros, trois raisons sociales, deux adresses, 14 contacts dont 5 en double ; 79 000 fiches pour 70 000 clients, 7 000 clients dans au moins deux réseaux ; 18 % de doublons dans l'outil de relation client ; entrepôt alimenté par le seul réseau historique depuis 2015 ; 82 500 boîtiers, environ 12 millions de messages par jour, conservés sur la plateforme ; besoins ; trois idées entendues au comité exécutif) ; annexe 1.1 (SI en trois logiciels, entrepôt de données, plateforme télématique de TRAMELYS, objectifs 1 et 2 de « ROVANDIS 2031 »).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Entrepôt de données, lac de données et référentiel de données maîtres définis et comparés selon trois critères appliqués au cas (finalité, nature et volume des données, traitement des doublons, gouvernance requise, délai de valeur) | 1 |
| 2 | Architecture cible complémentaire et ordre de mise en place (référentiel des clients, puis entrepôt étendu aux filiales, lac gouverné pour la télématique) ; avis argumenté sur chacune des trois idées du comité | 0,5 |

**Réponse attendue**

**Trois architectures** (F07 § 1 et 6.2) :
- l'**entrepôt de données** est une base orientée sujet, intégrée, historisée et non volatile, structurée pour l'analyse (faits et dimensions) : il sert le pilotage par des indicateurs stables ;
- le **lac de données** stocke des données brutes et hétérogènes, dont la structure n'est définie qu'au moment de leur lecture : il sert l'exploration de gros volumes et de flux continus, mais devient un « marécage » sans gouvernance ;
- le **référentiel de données maîtres** (*Master Data Management*, gestion des données de référence, à ne pas confondre avec la gestion des terminaux mobiles) tient une version unique et contrôlée des données partagées et stables (clients, matériels, modèles, agences), avec des règles de rapprochement et des propriétaires, et la diffuse aux applications.

**Comparaison selon trois critères appliqués au cas** (1 pt avec les définitions), par exemple :

| Critère | Entrepôt de données | Lac de données | Référentiel de données maîtres |
|---|---|---|---|
| Finalité au regard des besoins | rapports par client sur les trois réseaux, taux d'utilisation : c'est son rôle, mais il ne reçoit aujourd'hui que le réseau historique | exploiter les 12 millions de messages quotidiens des boîtiers (positions, alertes) pour la maintenance et l'utilisation | une seule fiche de référence par client, partagée par les trois logiciels, l'outil de relation client et le portail |
| Nature et volume des données | données structurées, intégrées et nettoyées, au grain choisi | données brutes, variées, continues et volumineuses, comme celles de la télématique | données peu volumineuses mais critiques : 79 000 fiches pour 70 000 clients |
| Traitement des doublons | aucun par lui-même : sans identifiant commun, le groupe TRAVESSOL y resterait trois clients | aucun : il stocke tout, doublons compris | c'est sa raison d'être : rapprocher les fiches, désigner la fiche de référence, attribuer un identifiant groupe |
| Gouvernance requise | forte : règles de chargement, dictionnaire | indispensable : catalogue, finalités, accès, durées | propriétaire des données clients, règles de rapprochement, intendants |

**Recommandation** (0,5 pt) : ces architectures se **complètent** plus qu'elles ne s'opposent. Ordre de mise en place :
1. **d'abord le référentiel des clients** (puis celui des matériels) : rapprocher les 79 000 fiches en 70 000 clients, attribuer un identifiant groupe, désigner le directeur commercial comme propriétaire des données clients ; c'est la condition de la vision unique et du service unique de l'objectif 1 ;
2. **ensuite l'entrepôt de données étendu aux deux filiales**, alimenté chaque nuit par les trois logiciels et rapproché par les identifiants du référentiel : il produit les rapports par client sur les trois réseaux et le taux d'utilisation (question 2.3) ;
3. **enfin un lac de données gouverné pour la télématique** : les messages bruts y sont conservés pour l'exploration (maintenance, usages), et seules les données utiles et agrégées (heures par matériel et par jour, alertes) alimentent l'entrepôt ; catalogue, accès et durées de conservation sont fixés par la gouvernance (question 2.4).

Avis sur les trois idées :
- **« Branchons les filiales sur l'entrepôt »** (directeur financier) : nécessaire mais insuffisant ; sans référentiel, l'entrepôt additionnerait les doublons et le groupe TRAVESSOL y figurerait trois fois ;
- **« Versons tout dans un lac »** (consultant) : un lac sans finalité ni gouvernance devient un marécage et ne résout pas les doublons ; il ne convient qu'aux données télématiques, avec des usages définis ;
- **« D'abord un référentiel unique des clients »** (M. TALBRIER) : juste comme préalable, mais le référentiel ne produit ni historique ni analyse : il doit être suivi de l'extension de l'entrepôt.

**Réponses tolérées**
- Architecture en couches (sources, intégration, référentiel, entrepôt, restitution) présentée sous forme de schéma lisible (`JUR-T10`).
- Lac et entrepôt réunis dans une architecture hybride (*lakehouse*), si le référentiel des clients reste le préalable.
- Référentiel des matériels proposé en même temps que celui des clients (matériels prêtés d'un réseau à l'autre), si l'ordre est justifié.
- Autres critères (délai de valeur, compétences, coût relatif), s'ils sont appliqués aux données de l'annexe.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`) ou *présentés comme des substituts* — ils servent des besoins différents.
- *Référentiel de données maîtres confondu avec la gestion des terminaux mobiles* (`ET-13`) — le sigle doit être écrit en toutes lettres.
- *Recommandation d'un outil ou d'un produit* au lieu d'une architecture (`ET-05`, `JUR-D02`).
- *Critères génériques* sans les chiffres de l'annexe (79 000 fiches, 12 millions de messages) (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt de données, lac de données, référentiel de données maîtres | définitions et critères de choix | F07 § 1 et 6.2 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines « données de référence et données maîtres » et « entrepôts de données et informatique décisionnelle » | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.6 | en vigueur |

---

### 2.3 – La chaîne de traitement et la lecture du taux d'utilisation du parc (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », appliquée au taux d'utilisation d'un parc de 150 000 matériels suivis par trois logiciels de location, un logiciel des ateliers et une plateforme télématique, avec le traitement de défauts de données décrit et non exécuté ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », critique d'une jauge et de barres à l'axe tronqué, lecture critique d'une corrélation (effet de structure, biais de sélection, qualité des données) et représentation adaptée. Limites : aucun calcul statistique, aucun développement, aucune manipulation d'outil ; aucun calcul de rentabilité de l'équipement du parc ; la location connectée et la facturation à l'usage (dossier 1), les vols et la détection des vols (dossier 3) ne sont pas en cause.

**Annexes mobilisées** : annexe 2.3 (taux d'utilisation de 2025 à 2027 par réseau et par famille, de 49 % à 74 % en 2027 ; ensemble 60 %, 61 %, 62 % ; 67 % pour les matériels équipés et 55 % pour les autres, mais de 1 à 3 points d'écart à famille égale ; boîtiers posés d'abord sur les matériels neufs des familles demandées, âge moyen 3 ans contre 7 ans ; 5 000 boîtiers muets ; 7 000 matériels prêtés comptés deux fois ; jours d'atelier comptés comme disponibles dans les filiales ; 2 % de relevés d'heures aberrants ; jauge graduée de 55 % à 65 % et barres dont l'axe commence à 50 % ; déclaration de Mme VARNESSON) ; annexe 2.2 (entrepôt alimenté par le seul réseau historique) ; annexe 1.1 (55 % des matériels équipés, objectif 2 de « ROVANDIS 2031 » : augmenter le taux d'utilisation du parc).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | a) Chaîne de traitement définie (collecte, nettoyage, structuration, analyse, restitution) et appliquée : sources, entrepôt au grain du matériel et du jour, définition commune du taux, rôles et fréquence | 1 |
| 2 | a) Trois défauts traités, chacun avec son effet sur le taux et son traitement (matériels comptés deux fois, jours d'atelier, boîtiers muets, heures aberrantes) | 1 |
| 3 | b) Trois défauts du graphique (barres à l'axe tronqué, jauge à l'échelle étroite et aux seuils arbitraires, chiffre unique sans évolution ni détail, ni définition, source ou qualité) | 0,5 |
| 4 | b) Déclaration appréciée : corrélation et causalité, effet de structure (1 à 3 points à famille égale), biais de sélection (matériels récents et demandés équipés d'abord), qualité des données ; vérification proposée et conclusion nuancée | 1 |
| 5 | b) Représentation adaptée : taux par famille et par année, équipés et non équipés comparés à famille égale, axe depuis zéro, cible, définition, source et avertissement sur la qualité | 0,5 |

**Réponse attendue**

*2.3 a) – La chaîne de traitement du taux d'utilisation*

**La chaîne** (1 pt) : une chaîne de traitement transforme des données dispersées en information utile à la décision, en cinq étapes : collecte, nettoyage, structuration, analyse et restitution (F08 § 1 ; `JUR-D01`). Appliquée au taux d'utilisation (jours loués / jours disponibles) :
1. **collecte**, chaque nuit : les contrats des trois logiciels de gestion de la location (dates de départ et de retour de chaque matériel loué : les jours loués) ; les entrées et sorties d'atelier du logiciel de gestion des ateliers ; la liste des matériels et de leur agence de rattachement ; l'état et les relevés des boîtiers transmis par la plateforme de TRAMELYS ;
2. **nettoyage**, dans une couche d'intégration : règles écrites dans un dictionnaire de données, rapprochement des matériels par un identifiant unique, rejets consignés dans un journal plutôt que supprimés en silence ;
3. **structuration** dans l'entrepôt de données étendu aux trois réseaux (question 2.2) : une table de faits au grain « un matériel, un jour », qui porte le statut du jour (loué, disponible, à l'atelier) et les heures de fonctionnement, et des dimensions date, matériel (modèle, famille, âge, équipé ou non, boîtier actif ou muet) et agence (réseau) ;
4. **analyse** : taux par famille, réseau, agence, âge et équipement, évolution sur trois ans (analyse descriptive), puis recherche des causes des écarts (analyse exploratoire) ;
5. **restitution** : un tableau de bord mensuel pour le comité exécutif et un tableau par agence, qui affichent la définition, la source, la date de mise à jour et les réserves sur la qualité.

Rôles : le contrôle de gestion fixe la définition commune du taux, la directrice des opérations est propriétaire des données du parc, la DSI construit et exploite la chaîne. Aujourd'hui, le taux est calculé une fois par an par le contrôle de gestion, à partir de sources qui ne suivent pas les mêmes règles.

**Trois défauts traités** (1 pt), parmi :
- **les matériels comptés deux fois après un prêt** : leurs jours disponibles sont comptés dans les deux réseaux, mais leurs jours loués une seule fois ; le taux de ces matériels est sous-estimé, et le parc paraît plus grand qu'il n'est. Traitement : un identifiant unique du matériel dans le groupe (le numéro de parc de l'annexe 2.1, rapproché par le numéro de série) ; chaque matériel n'est compté qu'une fois par jour, dans l'agence qui en a la charge ce jour-là ;
- **les jours d'atelier comptés comme disponibles** dans les deux filiales, et non dans le réseau historique : le taux des filiales est sous-estimé et les réseaux ne sont pas comparables ; comme les matériels anciens passent plus de temps à l'atelier, et qu'ils sont surtout non équipés, l'écart entre équipés et non équipés en est gonflé. Traitement : une règle commune écrite dans le dictionnaire (les jours d'atelier sont exclus des jours disponibles), alimentée par le logiciel des ateliers, et un indicateur distinct des jours d'immobilisation ;
- **les boîtiers muets** : 5 000 matériels, environ 6 % des boîtiers, sont classés « équipés » alors qu'ils ne transmettent rien ; la comparaison entre équipés et non équipés repose donc sur un classement faux, et leurs heures de fonctionnement sont nulles. Traitement : distinguer le matériel équipé du matériel dont le boîtier est actif (au moins une transmission dans les sept derniers jours, seuil plus exigeant que les trente jours de l'annexe 2.3), signaler chaque boîtier muet aux ateliers pour réparation, et suivre leur part ;
- **les heures aberrantes** (2 % des relevés : plus de 24 heures en un jour, compteur qui recule) : elles faussent l'usage réel des matériels loués repris dans l'entrepôt. Traitement : règles de validité (entre 0 et 24 heures par jour, compteur croissant), relevés invalides mis à l'écart dans le journal des rejets et vérifiés, recalage du compteur après un remplacement de boîtier ; une valeur aberrante se vérifie avant d'être écartée (F08 § 4).

*2.3 b) – Le graphique, la déclaration et une représentation adaptée*

**Trois défauts du graphique** (0,5 pt) : une représentation doit montrer le message sans le déformer, avec sa référence (cible, évolution) (F08 § 5). Parmi :
- les **barres à l'axe tronqué** : l'axe commence à 50 %, si bien que 67 % et 55 % donnent des barres de 17 et 5 graduations ; un écart de 12 points paraît plus que tripler ;
- la **jauge à l'échelle étroite et aux seuils arbitraires** : graduée de 55 % à 65 %, elle grossit chaque point ; ses couleurs ne renvoient à aucune cible validée, et l'aiguille « à la limite du vert » suggère une réussite sans fondement ;
- un **chiffre unique sans évolution ni détail** : 62 % masque la progression (60 %, 61 %, 62 %) et la dispersion entre familles (de 49 % pour l'outillage à 74 % pour les nacelles) et entre réseaux ;
- ni **définition**, ni **source**, ni **réserve sur la qualité** : le comité exécutif ignore que les filiales comptent les jours d'atelier comme disponibles, que 7 000 matériels sont comptés deux fois et que 5 000 boîtiers sont muets.

**La déclaration de la directrice des opérations** (1 pt) : une corrélation n'est pas une causalité (F08 § 5 ; `ET-26`). Les matériels équipés sont plus utilisés, mais rien ne montre que le boîtier en soit la cause :
- **un effet de structure** : les boîtiers équipent surtout les familles les plus demandées (90 % des engins de terrassement, utilisés à 70 %, et des nacelles, à 74 %), alors que les matériels non équipés sont surtout de l'outillage (équipé à 20 %, utilisé à 49 %) et des bâtiments modulaires. À famille égale, l'écart n'est que de 1 à 3 points : les 12 points viennent surtout de la composition des deux groupes ;
- **un biais de sélection** : les boîtiers ont été posés d'abord sur les matériels neufs des familles les plus demandées ; les matériels équipés ont 3 ans en moyenne, les autres 7 ans. Un matériel récent est plus demandé et moins souvent à l'atelier, boîtier ou non : le sens de la relation peut même être inverse (on a équipé ce qui se louait le mieux) ;
- **des données fragiles** : les 5 000 boîtiers muets faussent le classement, et les jours d'atelier comptés comme disponibles dans les filiales pénalisent les matériels anciens, donc non équipés ;
- **un mécanisme possible, mais à démontrer** : le boîtier peut aider à localiser plus vite un matériel rendu ou à anticiper son entretien, donc à le relouer plus tôt ; c'est une hypothèse à vérifier.

Vérification, sans calcul statistique : comparer des matériels de même famille et de même âge, équipés et non équipés ; suivre le taux des mêmes matériels avant et après la pose d'un boîtier ; ou équiper, dans quelques agences, une partie des matériels d'une famille et les comparer pendant six mois à des matériels semblables non équipés. Conclusion : la décision d'équiper tout le parc, y compris l'outillage et les bâtiments modulaires, ne peut pas reposer sur ce graphique ; l'équipement se décide famille par famille, selon le service qu'il rend (localisation, entretien, location connectée), après vérification (`JUR-D06`).

**Une représentation adaptée** (0,5 pt), par exemple :
- des **barres groupées par famille** (équipés et non équipés côte à côte, axe de 0 à 100 %), qui montrent que l'écart est faible à famille égale ;
- des **courbes de 2025 à 2027 par famille ou par réseau**, avec la cible de chaque famille en pointillés, pour l'évolution ;
- au besoin une jauge par famille, graduée de 0 à 100 %, dont les seuils sont des cibles validées ;
- sur chaque page : la définition du taux, la source, la date de mise à jour et un avertissement sur la qualité (part des boîtiers muets, matériels comptés deux fois corrigés ou non).

**Réponses tolérées**
- Chaîne présentée sous forme de schéma (sources, intégration, entrepôt, restitution), si les cinq étapes y figurent (`JUR-T10`).
- Quatre défauts traités au lieu de trois, ou défaut supplémentaire pertinent (agences n'appliquant pas la même règle de comptage des jours de livraison), s'il est relié à l'annexe.
- Effet de structure présenté comme un effet de composition, s'il est expliqué par les familles. La mention du paradoxe de Simpson n'est pas pénalisée si le candidat précise qu'ici l'écart ne s'inverse pas à famille égale (il passe de 12 points à 1 à 3 points) ; présentée comme une inversion, c'est une erreur.
- Boîte à moustaches ou nuage de points par agence (taux d'utilisation et part du parc équipée), si le candidat en tire la même prudence.
- Recommandation d'équiper certaines familles sans attendre (engins de terrassement et nacelles déjà presque entièrement équipés, groupes électrogènes), si elle ne repose pas sur la seule corrélation.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`), *conclusion tirée d'un graphique sans examen critique* (`JUR-D06`).
- *Écart de 12 points présenté comme un paradoxe de Simpson* — l'écart garde le même sens à famille égale : il se réduit sans s'inverser (F08 § 5).
- *Valeurs aberrantes supprimées d'office* — elles se vérifient et se tracent (F08 § 4).
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`), *étape oubliée* (nettoyage ou structuration) (`JUR-D01`).
- *Calcul statistique développé* (corrélation, test) — exclu par l'énoncé : la démarche se décrit.
- *Défauts cités sans leur effet sur le taux* (sous-estimation, classement faussé) (`JUR-T03`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle : collecte, intégration et nettoyage, entrepôt, restitution | étapes, grain, dictionnaire, journal des rejets | F08 § 1 et 4 ; F07 § 6 | notion de cours |
| Choix et critique d'un graphique ; axe tronqué ; biais de sélection ; corrélation et causalité ; effet de structure (voisin du paradoxe de Simpson, sans inversion ici) | lecture critique | F08 § 5 | notion de cours |

---

### 2.4 – La gouvernance des données télématiques (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée aux données de 82 500 boîtiers télématiques convoitées par un constructeur, un client et un assureur ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) », rôles de propriétaire, d'intendant, de délégué à la protection des données et comité des données, d'après le DAMA-DMBOK. Limites : RGPD et Data Act en principe d'après l'annexe 2.6, sans fondement des traitements, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucune analyse juridique ; aucune clause contractuelle (le contrat avec TRAMELYS relève du dossier 1) ; aucune valorisation financière ; aucune architecture de sécurité ni risque éthique de la géolocalisation développé (dossier 3) ; organisation de la DSI non traitée (dossier 1).

**Annexes mobilisées** : annexe 2.4 (trois demandes : DRAMBERG Machines, constructeur devenu aussi loueur, contre 2 % de remise ; le groupe TRAVESSOL, client ; MURVALIS Assurances contre 10 % de prime ; aucun propriétaire, extractions en tableurs, 57 comptes dont 12 partagés et 6 de salariés partis ; aucune durée de conservation depuis 2022 ; positions qui renseignent sur les conducteurs, badges nominatifs sur les nacelles, registre incomplet ; aucun contrôle de qualité ; aucune règle de partage) ; annexe 2.6 (RGPD, Data Act, DAMA-DMBOK) ; annexe 2.3 (boîtiers muets, heures aberrantes) ; annexe 1.1 (plateforme télématique de TRAMELYS, objectifs 2 et 4 de « ROVANDIS 2031 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance des données définie (responsabilités, règles et décisions sur les données, au service de la stratégie) ; rôles appliqués au cas : propriétaire, intendant, délégué à la protection des données, DSI et responsable de la sécurité du SI, comité des données | 0,5 |
| 2 | Qualité, sécurité et cycle de vie : une mesure appliquée pour chacun (contrôles des boîtiers muets et des heures aberrantes ; comptes nominatifs et revue des accès ; durées de conservation par catégorie et purge) | 0,5 |
| 3 | Conformité et valorisation : registre complété, finalités et minimisation des positions, information des conducteurs ; politique de partage et approche critique de la monétisation | 0,5 |
| 4 | Réponse de principe à chacune des trois demandes : oui sous conditions (constructeur, sans position ni donnée commerciale) ; oui, limité à ses matériels et à ses locations (client) ; non en l'état, alternative agrégée (assureur) | 0,5 |

**Réponse attendue**

**La gouvernance des données et les rôles** (0,5 pt) : la gouvernance des données est l'organisation des **responsabilités, des règles et des décisions** qui font des données un actif maîtrisé au service de la stratégie : qui décide de leur définition, de leur qualité, de leurs usages, de leur partage, de leur protection et de leur durée de vie (F07 § 8 ; le DAMA-DMBOK la place au centre de ses onze domaines, annexe 2.6). Elle est stratégique ici : les données des boîtiers servent l'objectif 2 du plan (utilisation du parc, location connectée) et attirent des tiers, alors qu'« aucun propriétaire n'est désigné ». Rôles à attribuer (illustratifs, F07 § 8.1) :
- un **propriétaire des données télématiques** : la directrice des opérations, Mme VARNESSON, qui fixe leurs définitions, leurs usages autorisés et la qualité attendue ;
- un **intendant des données**, à la DSI (par exemple l'administrateur de la plateforme), qui tient le catalogue et le dictionnaire, les contrôles de qualité et les droits d'accès au quotidien ;
- le **délégué à la protection des données**, qui conseille sur les positions et les badges, et tient le registre avec les métiers (F15 § 1 et 2) ;
- la **DSI et le (la) responsable de la sécurité du SI**, qui mettent en œuvre les accès, la journalisation et les purges ;
- un **comité des données** réuni chaque trimestre (propriétaires, DSI, délégué, direction commerciale), qui adopte la politique de partage et arbitre les demandes comme celles de l'annexe 2.4.

**Une mesure par enjeu** :
- **Qualité** (0,5 pt avec la sécurité et le cycle de vie) : des **contrôles automatiques à la réception** des données (boîtier muet depuis plus de sept jours signalé aux ateliers, heures hors de 0 à 24 par jour ou compteur qui recule mis à l'écart), et la part des boîtiers actifs suivie chaque mois comme contrôle de qualité (environ 94 % fin 2027 au seuil de trente jours de l'annexe 2.3 ; le seuil de sept jours la fera baisser au départ) (F07 § 8.3).
- **Sécurité** : **comptes nominatifs** pour les 57 accès, suppression des 12 comptes partagés et des 6 comptes de salariés partis, droits limités au besoin de chaque fonction (positions détaillées réservées à quelques personnes), revue des droits chaque trimestre et journalisation des extractions ; les tableurs extraits par chaque direction sont remplacés par des accès contrôlés à l'entrepôt.
- **Cycle de vie** : les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4). Une **durée par catégorie**, fixée avec le délégué et le propriétaire, par exemple : positions détaillées conservées le temps de la location et du traitement des réclamations, puis agrégées ou supprimées ; heures et alertes historisées pendant la durée de vie du matériel, pour l'entretien ; **purges programmées** et tracées, sur la plateforme comme dans l'entrepôt, au lieu de tout garder depuis 2022.
- **Conformité** (0,5 pt avec la valorisation) : les positions d'un matériel en service et les badges nominatifs des nacelles renseignent sur des personnes, les conducteurs : ce sont des données personnelles protégées par le RGPD (annexe 2.6). Mesures : **compléter le registre** (géolocalisation, badges), fixer les **finalités** (entretien, suivi du parc, assistance aux clients), **limiter** les positions à ce qui est nécessaire (fréquence et précision utiles, aucun usage pour surveiller les conducteurs), informer les clients et, par eux, leurs conducteurs, et associer le délégué à tout nouvel usage dès sa conception (F15 § 4). Le Data Act prévoit, en principe, l'accès de l'utilisateur d'un produit connecté aux données de son utilisation (annexe 2.6) : la gouvernance doit l'organiser.
- **Valorisation** : un **catalogue** des données télématiques et une **politique de partage** (quelle donnée, à qui, sous quelle forme : brute, agrégée ou anonymisée, pour quelle finalité, avec quelle contrepartie). La valeur des données tient d'abord à leur usage interne (utilisation du parc, entretien) ; leur monétisation s'apprécie de façon critique : les taux d'utilisation sont une information concurrentielle, les données de position concernent des personnes, et la confiance des clients est un actif (F07 § 8.6).

**Les réponses aux trois demandes** (0,5 pt) :
1. **DRAMBERG Machines** : **oui, sous conditions** : les heures de fonctionnement et les alertes de ses seules machines, sans position ni identité des clients et des chantiers, et sans donnée qui permette de reconstituer l'utilisation par agence ou par client, car DRAMBERG Machines loue aussi ses engins à des entreprises de travaux publics et devient un concurrent ; finalité limitée à l'entretien et à la conception, sans revente ni réutilisation commerciale ; accès réciproque à ses diagnostics, durée limitée et décision du comité. La remise de 2 % n'est pas le seul critère.
2. **Le groupe TRAVESSOL** : **oui**, pour les seuls matériels qu'il loue et pendant ses seules locations, sans aucune donnée d'un autre client ni d'avant ou d'après la location, dans un format lisible ; c'est l'esprit du Data Act, qui ouvre en principe à l'utilisateur d'un produit connecté l'accès aux données de son utilisation (annexe 2.6), sans analyse juridique. Les positions renseignant sur ses conducteurs, l'accès se limite au suivi de ses chantiers et le client informe ses conducteurs. Cette réponse sert aussi le service unique de l'objectif 1.
3. **MURVALIS Assurances** : **non en l'état** : l'accès permanent aux positions et aux horaires détaillés de tous les matériels permettrait de suivre les conducteurs des clients, au-delà de ce que demande l'assurance des matériels ; les clients et leurs conducteurs n'en ont pas été informés et n'en tireraient aucun service, et la confiance du groupe est en jeu ; 10 % de prime ne le justifient pas. Alternative : des indicateurs agrégés et anonymisés par famille (heures moyennes, fréquence des alertes, sinistres), ou des données détaillées transmises seulement pour un sinistre déclaré.

**Réponses tolérées**
- Propriétaire des données télématiques confié au directeur des systèmes d'information ou à un responsable des données de l'entreprise (*Chief Data Officer*), présenté comme illustratif, si les usages restent décidés par les métiers.
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Demande de DRAMBERG Machines refusée, si le candidat la justifie par le risque concurrentiel et propose une alternative.
- Demande de MURVALIS Assurances acceptée sous une forme agrégée et anonymisée dès le départ, si les positions détaillées sont exclues.

**Erreurs fréquentes**
- *Gouvernance réduite à la conformité au RGPD*, ou *à un outil* — elle couvre aussi la qualité, la valeur et la durée de vie, et elle repose sur des rôles.
- *Délégué à la protection des données présenté comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Vente des données acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions, clauses) — hors du champ de l'UE 5 et exclue par l'énoncé.
- *Données télématiques présentées comme purement techniques* — les positions et les badges renseignent sur des personnes.
- *Mesures sans lien avec les chiffres de l'annexe* (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, exactitude, conservation limitée, sécurité, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.6 | en vigueur |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès de l'utilisateur d'un produit connecté aux données de son utilisation, en principe | `data_act` ; F07 § 8.5 ; annexe 2.6 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.6 | en vigueur |
| Qualité, cycle de vie ; valeur et monétisation critique | dimensions de la qualité ; création, stockage, usage, archivage, suppression | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.5 – La revue du reporting mensuel des agences (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », appliquée à la critique du reporting mensuel envoyé aux 290 agences, à sa revue selon la roue de Deming et à la revue des cibles, avec deux indicateurs à cinq champs. Limites : aucune analyse d'écarts, aucun calcul de coût ; pas de construction d'un tableau de bord complet ; ni tableau de bord du SI, ni données de durabilité (dossier 3).

**Annexes mobilisées** : annexe 2.5 (extrait de l'agence n° 112 : 8 des 60 indicateurs, cibles de 2022 ; 60 indicateurs sur neuf pages identiques pour 290 agences ; cible de 60 % dépassée chaque mois depuis 2025 par 160 agences ; cible de 10 réclamations pour toutes les agences ; 70 agences des filiales aux colonnes presque vides ; aucun responsable, commentaire, action ni réunion ; 7 responsables sur 10 pilotent avec leur tableur ; envoi le 20 du mois suivant après quatre jours de consolidation ; angles morts ; demande de Mme TARDAVEL) ; annexe 2.6 (roue de Deming) ; annexe 2.3 (taux d'utilisation par famille de 49 % à 74 % en 2027, boîtiers muets) ; annexe 1.1 (290 agences, trois réseaux, objectifs 1 et 2 de « ROVANDIS 2031 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois faiblesses tirées de l'annexe 2.5 (tableau chargé et uniforme ; cibles de 2022 qui ne discriminent plus ; filiales absentes ; aucune suite ; envoi tardif ; angles morts) | 0,5 |
| 2 | Roue de Deming définie et appliquée, une action par étape (planifier, faire, vérifier, agir) | 0,5 |
| 3 | Revue des cibles : annuelle, par réseau et par famille, fondée sur le réalisé et sur le plan, rapportée à la taille de l'agence, validée et assortie de seuils d'alerte et de responsables | 0,5 |
| 4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats | 0,5 |

**Réponse attendue**

**Trois faiblesses** (0,5 pt) parmi :
1. **Un tableau chargé et uniforme** : 60 indicateurs sur neuf pages, identiques pour les 290 agences des trois réseaux, mêlant l'essentiel et l'anecdotique (ramettes de papier) ; un tableau de bord est un ensemble restreint d'indicateurs choisis pour décider (F08 § 3).
2. **Des cibles qui ne servent plus** : fixées en 2022, avant les rachats, pour le seul réseau historique ; la cible de 60 % est dépassée chaque mois par les 160 agences les plus équipées depuis 2025 (66 % pour l'agence n° 112) : elle ne distingue plus rien ; la cible de 10 réclamations ignore la taille des agences.
3. **Des filiales absentes** : les 70 agences de SELMORAC Élévation et de MORLEVANT Modulaire reçoivent des colonnes presque vides, faute de données dans l'entrepôt, alors que le plan veut un service unique quel que soit le réseau.
4. **Un reporting sans suite** : ni responsable, ni commentaire, ni action, ni réunion ; 7 responsables sur 10 pilotent avec leur propre tableur.
5. **Un envoi tardif** : le 20 du mois suivant, après quatre jours de consolidation manuelle : trop tard pour agir sur le mois.
6. **Des angles morts** : rien sur les boîtiers muets, la qualité des données ni la satisfaction des clients.

**Une démarche de revue fondée sur la roue de Deming** (0,5 pt) : la roue de Deming est une boucle d'amélioration continue en quatre étapes : planifier, faire, vérifier, agir (annexe 2.6) ; appliquée à un dispositif de pilotage, elle revoit régulièrement ses indicateurs, ses cibles et son usage (F09 § 4.3). Une action par étape :
- **planifier** : avec des responsables d'agence des trois réseaux et la contrôleuse de gestion, partir des objectifs de « ROVANDIS 2031 » et des décisions prises en agence ; retenir une douzaine d'indicateurs au plus, communs aux trois réseaux, complétés de quelques indicateurs propres à chaque réseau, chacun avec sa définition, son responsable et sa cible ;
- **faire** : produire le tableau automatiquement à partir de l'entrepôt étendu aux filiales, le publier vers le 5 du mois, l'examiner dans une réunion mensuelle de chaque agence, qui note un commentaire et une action pour chaque indicateur hors cible ;
- **vérifier** : chaque trimestre, mesurer l'usage du tableau (indicateurs commentés, actions décidées et menées, consultations) et interroger les responsables d'agence ;
- **agir** : supprimer les indicateurs inutiles, en ajouter si un besoin apparaît (boîtiers muets, satisfaction des clients), revoir les définitions et les cibles ; une revue complète chaque année, en janvier, relance la boucle.

**La revue des cibles** (0,5 pt) : une cible se revoit **chaque année**, et non une fois pour toutes ; elle est fixée **par réseau et par famille de matériels**, car les taux vont de 49 % pour l'outillage à 74 % pour les nacelles en 2027 ; elle part du **réalisé de l'année précédente** et de la trajectoire du plan (augmenter le taux d'utilisation) ; elle est **rapportée à l'activité** de l'agence (réclamations pour 100 contrats plutôt qu'un nombre fixe) ; elle est **proposée par le directeur de réseau, consolidée par la contrôleuse de gestion et validée par la direction générale**, avec un seuil d'alerte et un responsable ; une cible atteinte par toutes les agences pendant un an est relevée ou remplacée.

**Deux indicateurs** (0,5 pt), chacun avec ses cinq champs :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| processus | Taux d'utilisation du parc de l'agence, hors jours d'atelier, par famille de matériels | jours loués / (jours de présence dans le parc de l'agence − jours à l'atelier) × 100, chaque matériel compté une seule fois par jour | entrepôt de données alimenté par les trois logiciels de gestion de la location et le logiciel de gestion des ateliers | mensuelle, publiée le 5 du mois suivant | cible annuelle par famille, fixée en janvier à partir du taux de l'année précédente recalculé selon cette définition, par exemple au moins 71 % pour les engins de terrassement du réseau historique en 2028 (70 % en 2027) | cible de 60 % dépassée par 160 agences ; définitions différentes selon les réseaux |
| client | Réclamations de clients pour 100 contrats | réclamations de clients reçues dans le mois / contrats ouverts dans le mois × 100 | outil de gestion de la relation client et logiciel de gestion de la location | mensuelle | au plus 2 réclamations pour 100 contrats en 2028 (environ 2,6 pour l'agence n° 112 en janvier 2028) | cible fixe de 10 réclamations, quelle que soit la taille de l'agence ; satisfaction des clients absente |

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : part des boîtiers actifs du parc de l'agence (processus), délai de publication du tableau (processus), part du parc en atelier (processus), chiffre d'affaires de location par matériel (financier).
- Axe « client » pour le taux d'utilisation, si le choix est justifié (disponibilité des matériels pour les clients).
- Revue complète semestrielle au lieu d'annuelle, si elle reste liée à une mesure de l'usage.
- Cycle d'amélioration continue présenté sous son sigle anglais, s'il comporte les quatre étapes appliquées.

**Erreurs fréquentes**
- *Indicateurs génériques* (`ET-18`), *sans les cinq champs* (`JUR-A02`).
- *Cibles conservées ou simplement relevées partout du même nombre de points*, sans distinction par réseau ni par famille.
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts budgétaires* — exclue par l'énoncé.
- *Faiblesses citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Roue de Deming : planifier, faire, vérifier, agir | amélioration continue d'un dispositif de pilotage | F09 § 4.3 ; annexe 2.6 | notion de cours |
| Tableau de bord, indicateurs à cinq champs, critique d'un reporting et plan de revue | structure, revue des cibles | F08 § 3 ; F09 § 4.2 et 4.3 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Le diagnostic d'audit du retour des matériels et de la refacturation des dommages | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 Un registre distribué des matériels volés ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques de la location connectée et de la tarification dynamique | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.4 Une architecture de confiance pour les clients, les comptoirs et les boîtiers | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) ; `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques | 4 |
| 3.5 Des données de durabilité du parc fiables et traçables | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (diagnostic d'audit, registre distribué et base centralisée, risque lié au SI et ses trois dimensions, modèle Zero Trust, CSRD et ESRS) environ 2 points (la moitié des items 3.1-1 et 3.2-1, les items 3.3 a-1, 3.4-1 et 3.5 a-1) ; analyse des annexes et recommandations environ 12 points, soit environ 86 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Le diagnostic d'audit du retour des matériels et de la refacturation des dommages (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'audit, ni facteurs de succès ; aucun droit de la location ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit.

**Annexes mobilisées** : annexe 3.1 (processus, point fort et six constats de Mme BRAVERNE, auditrice interne) et annexe 1.1 (trois réseaux, 220 agences du réseau historique, logiciel de gestion des ateliers, trois logiciels de gestion de la location, premier objectif de « ROVANDIS 2031 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Diagnostic d'audit défini (constats établis sur des faits vérifiables, dont l'auditeur tire le risque, une recommandation qui traite la cause, une priorité et une échéance) ; trois constats choisis, établis par les chiffres de l'annexe et assortis de leur risque (chiffre d'affaires perdu, litiges, fraude ou complaisance, relation client) | 0,5 |
| 2 | Recommandations précises qui traitent la cause et non le symptôme (liaison du logiciel des ateliers et des logiciels de gestion de la location ; état de départ et de retour électronique, photographies horodatées rattachées au contrat ; plafond, validation par une autre personne, motif obligatoire et revue des réductions) | 0,5 |
| 3 | Priorité et échéance justifiées et cohérentes avec le calendrier du groupe (priorité 1 aux réductions sans contrôle et aux dommages non refacturés, priorité 2 à l'état de retour électronique, à achever avant la location connectée du second semestre 2029) ; la désignation d'un responsable est appréciée, sans être exigée | 0,5 |
| 4 | Note de dix lignes au plus adressée à Mme TARDAVEL : appréciation d'ensemble qui reconnaît le point fort, enjeu chiffré, trois priorités avec leur échéance, suite donnée (plan d'action, suivi) | 0,5 |

Les items 1 à 3 sont acquis pour trois constats quelconques de l'annexe, isolés ou regroupés, dès lors que chacun porte ses cinq rubriques. Un constat sans risque ou sans échéance vaut au plus la moitié de sa part d'item.

**Réponse attendue**

*Le diagnostic d'audit* (item 1). Un **diagnostic d'audit** présente, pour chaque faiblesse relevée, le **constat** établi sur des faits vérifiables, le **risque** qu'il fait courir à l'organisation, la **recommandation** qui en traite la cause, la **priorité** qui hiérarchise l'action et l'**échéance** à laquelle elle doit être réalisée, avec un responsable (F10 § 1.2 : feuilles de constats ; F10 § 5).

| | Constat (annexe 3.1) | Risque | Recommandation | Priorité, responsable et échéance |
|---|---|---|---|---|
| **D1 – Des dommages jamais refacturés, ou trop tard** (constats 3 et 6) | environ **30 %** des quelque 40 000 dommages constatés à l'atelier, soit environ **12 000**, ne sont jamais refacturés ; au montant moyen d'environ 500 €, environ **6 M€** de réparations restent à la charge du groupe ; le chef d'atelier signale le dommage par courriel, car le logiciel des ateliers et les trois logiciels de gestion de la location **ne sont pas reliés** ; la refacturation part en moyenne **deux mois** après la restitution, contre une dizaine de jours pour la facture de location | perte de chiffre d'affaires récurrente d'environ 6 M€ par an ; refacturations tardives plus souvent contestées, le chantier étant terminé ; dommages répétés d'un même client non détectés | **relier le logiciel des ateliers aux logiciels de gestion de la location** : chaque dommage constaté crée une proposition de refacturation rattachée au contrat, que l'agence valide ou justifie ; refacturation émise avec la facture de location ou au plus tard quinze jours après la restitution ; en attendant, **rapprochement chaque semaine** de la liste des dommages du logiciel des ateliers et des refacturations émises | **priorité 1** (enjeu financier le plus élevé) ; directeur des opérations et DSI ; rapprochement hebdomadaire dès avril 2028 ; liaison pour le réseau historique fin 2028, pour les filiales au premier semestre 2029 |
| **D2 – Un état du matériel impossible à prouver** (constats 1, 2 et 4) | dans les **220 agences** du réseau historique, état de départ et de retour sur **bon papier**, ressaisi, incomplet ou illisible **une fois sur dix** ; environ **40 %** des retours sans le client ; photographies **sans date ni heure fiables**, prises parfois avec un téléphone personnel, sans lien avec le contrat ; **une refacturation sur cinq** contestée, **deux contestations sur trois** annulées faute de preuve de l'état au départ | refacturations perdues et litiges ; relation client dégradée ; photographies des matériels et des chantiers hors du contrôle du groupe ; processus inadapté au libre-service prévu au second semestre 2029, où le client rendra seul le matériel | **état de départ et de retour électronique** sur la tablette du comptoir ou du chauffeur, déjà utilisée dans les filiales : photographies prises dans l'application, **horodatées** et rattachées au contrat, état signé électroniquement par le client ou, en son absence, établi par le chauffeur et confirmé par l'atelier, puis envoyé aussitôt au client ; téléphones personnels proscrits | **priorité 2** (déploiement plus long, dans 220 agences) ; directeur des opérations et DSI ; généralisation au réseau historique avant le second semestre 2029 |
| **D3 – Des réductions accordées sans validation ni trace** (constat 5) | toute personne d'agence peut réduire ou annuler une refacturation **sans plafond, sans validation par une autre personne et sans motif** ; environ **3 M€** réduits ou annulés en 2027 ; dans une agence, un client a obtenu l'annulation de **toutes** ses refacturations de l'année | fraude interne ou complaisance commerciale indétectable ; séparation des tâches absente (celui qui accorde la réduction n'est contrôlé par personne) ; pratiques différentes d'une agence à l'autre | **plafond** de réduction par niveau (aucune réduction par l'agent seul, plafond pour le responsable d'agence, au-delà validation par le directeur du réseau) ; **motif obligatoire** choisi dans une liste ; **journal** des réductions et des annulations (qui, quand, quel montant, quel motif) ; **revue mensuelle** des réductions par agence et par client ; examen immédiat du cas de l'agence signalée (F10 § 3.1 et § 3.2) | **priorité 1** (risque de fraude, correction rapide) ; directeur des réseaux, contrôle de gestion et DSI pour les droits dans les logiciels ; examen du cas signalé dès mars 2028, plafonds et motifs en juin 2028 |

<!-- note -->
À Mme TARDAVEL – Retour des matériels et refacturation des dommages (mars 2028)
Les ateliers enregistrent bien les 40 000 dommages de l'année, mais leur refacturation
fuit : 30 % jamais refacturés (environ 6 M€), 3 M€ réduits ou annulés sans motif, deux
mois de délai et une contestation sur cinq, souvent perdue faute de preuve.
1. Priorité 1, juin 2028 : plafond, validation, motif et revue mensuelle des réductions.
2. Priorité 1, fin 2028 : relier ateliers et location pour refacturer sous quinze jours ;
d'ici là, rapprochement chaque semaine.
3. Priorité 2, avant le libre-service de 2029 : état de retour électronique et photos
horodatées. Suite : plan d'action en comité exécutif, suivi trimestriel par l'audit.
<!-- /note -->

Points d'appui de la correction :
- la note **hiérarchise** et ne recopie pas les six constats ; elle commence par l'appréciation d'ensemble et reconnaît le point fort (l'atelier sait ce qui est abîmé : le problème est la chaîne qui va du constat à la facture) ;
- la priorité se justifie par l'enjeu et par la facilité de correction : la réduction sans contrôle est un risque de fraude qui se corrige en quelques semaines ; la liaison entre logiciels demande un projet ; l'état électronique suppose de changer le travail de 220 agences ;
- D2 prépare la location connectée : sans état de retour fiable, le libre-service de 2029 multipliera les litiges.

**Réponses tolérées**
- Tout autre choix ou regroupement de trois constats (par exemple les photographies traitées seules), si chaque diagnostic porte ses cinq rubriques et s'appuie sur les chiffres de l'annexe.
- Diagnostic présenté en paragraphes plutôt qu'en tableau, si les cinq rubriques sont identifiables.
- Priorités différentes, si elles sont justifiées (par exemple l'état de retour électronique en priorité 1 dans les agences où les contestations sont les plus nombreuses).
- Note rédigée en phrases, dans la limite de dix lignes.

**Erreurs fréquentes**
- *Constats recopiés sans risque ni hiérarchie*, ou note qui dépasse dix lignes (`JUR-T03`, `JUR-S07`).
- *Recommandations qui traitent le symptôme* (« relancer les agences », « sensibiliser ») sans traiter la cause, ou sans responsable ni échéance (`JUR-T01`).
- *Démarche d'audit décrite* à la place du diagnostic demandé (`JUR-T07`) ; *audit du SI confondu avec l'audit légal* ou analyse comptable des refacturations (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Diagnostic d'audit et note de synthèse | constat, risque, recommandation, priorité, responsable, échéance ; note bornée et hiérarchisée | F10 § 1.2 et § 5 | notion de cours |
| Séparation des tâches et piste d'audit | validation par une autre personne, journal des modifications, revue périodique | F10 § 3.1 et § 3.2 | notion de cours |

---

### 3.2 – Un registre distribué des matériels volés ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, solution centralisée, intégration au SI existant, consommation d'énergie selon le mécanisme de consensus). Limites : ni cryptoactifs ni jetons, ni typologie des applications ; aucun développement de chaîne de blocs ; aucune règle fiscale.

**Annexes mobilisées** : annexe 3.2 (constat commun, proposition de CROZALIS, solution de MATRÉVIA), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (trois logiciels de gestion de la location, quatrième objectif de « ROVANDIS 2031 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Registre distribué distingué d'une base centralisée (registre répliqué entre les nœuds de plusieurs participants, mis à jour par consensus, inscriptions horodatées, chaînées et pratiquement inaltérables, sans administrateur unique ; une base centralisée a un administrateur qui peut modifier les données) ; valeur ajoutée appréciée au regard du besoin réel (acteurs multiples qui ne se font pas confiance : loueurs concurrents, assureurs qui refusent une base tenue par des loueurs ; vérification par les acheteurs d'occasion) et de la solution centralisée existante | 0,5 |
| 2 | Coûts comparés sur une même durée (sur trois ans, environ 370 k€ contre environ 80 k€, face à environ 5 M€ de vols par an) et limites (adhésion encore faible, aucun assureur engagé ; données saisies non garanties ; données personnelles dans un registre inaltérable ; énergie selon le consensus ; raccordement des trois logiciels) ; conclusion motivée | 0,5 |

**Réponse attendue**

*Registre distribué et valeur ajoutée* (item 1). Un **registre distribué** est répliqué entre les **nœuds** de plusieurs participants et mis à jour selon une règle de **consensus**, sans administrateur unique : chaque inscription est horodatée et chaînée aux précédentes, donc pratiquement inaltérable ; une **base de données centralisée** est tenue par un administrateur, qui peut la corriger, et suppose que tous les utilisateurs lui fassent confiance (F11 § 1). La norme ISO 22739:2024 en fixe le vocabulaire, sans exigence (annexe 3.6). La valeur ajoutée se juge au **besoin réel** (F11 § 2.2) :
- **plusieurs acteurs écrivent** dans le registre (constructeurs, loueurs, assureurs) et **ne se font pas confiance** : les loueurs sont concurrents, la base de MATRÉVIA est administrée par une association présidée par un concurrent de ROVANDIS et peut être corrigée par elle, et les deux assureurs contactés refusent de lui confier leurs données ; c'est précisément le cas où un registre distribué apporte quelque chose ;
- l'enjeu existe : environ 2 000 vols par an dans la profession, dont un sur dix seulement retrouvé, et environ 250 vols et 5 M€ pour ROVANDIS ; un acheteur d'occasion pourrait vérifier un numéro de série ;
- mais une **base centralisée existe déjà**, alimentée par une soixantaine de loueurs, et pourrait répondre à l'essentiel du besoin si sa gouvernance était encadrée.

*Coûts, limites et conclusion* (item 2).
- **Coûts sur trois ans** : registre de CROZALIS, 100 + 3 × 40 + 150 = **370 k€** environ ; base de MATRÉVIA, 3 × 10 + 50 = **80 k€** environ, soit plus de quatre fois moins. Les deux restent faibles au regard des 5 M€ de vols annuels : le critère décisif n'est pas le coût mais l'**efficacité**, qui dépend du nombre de participants.
- **Adhésion** : un registre ne vaut que par ceux qui l'alimentent ; quatre loueurs et un constructeur engagés, **aucun assureur** : le registre ne couvre aujourd'hui qu'une petite partie du marché, alors que la base de MATRÉVIA est déjà alimentée par une soixantaine de loueurs.
- **Données saisies** : la chaîne garantit l'**intégrité de l'inscription, non sa justesse** ; les numéros de série sont saisis différemment dans les trois logiciels de ROVANDIS et parfois effacés par les voleurs : une erreur inscrite devient inaltérable (F11 § 2.3).
- **Données personnelles** : le nom du chef de chantier, donnée personnelle, n'a rien à faire dans un registre inaltérable partagé (minimisation, durée limitée : annexe 3.6) ; celui du client exposerait en outre la clientèle de ROVANDIS à des concurrents ; seul le numéro de série et la date du vol sont utiles.
- **Énergie** : une validation entre membres identifiés est sobre ; la chaîne publique par **preuve de travail** proposée par un constructeur serait très consommatrice, à rebours du troisième objectif de « ROVANDIS 2031 » (F11 § 1).
- **Intégration** : raccordement des trois logiciels (150 k€ contre 50 k€) et nœud à exploiter ; gouvernance du consortium à préciser (admission, règles, sortie).

**Conclusion** : je recommande de **ne pas adhérer à CROZALIS en l'état** et de **raccorder ROVANDIS à la base de MATRÉVIA**, moins chère et déjà utilisée, en exigeant une trace de toute correction et l'ouverture aux constructeurs et aux assureurs ; dans les deux cas, le préalable est d'**harmoniser le numéro de série** dans les logiciels du groupe. Le registre distribué serait à réexaminer si les assureurs et les principaux constructeurs s'engageaient, avec une validation entre membres identifiés et sans aucune donnée personnelle inscrite.

**Réponses tolérées**
- Participation à un essai de CROZALIS, si le candidat la conditionne à l'engagement des assureurs, au refus de la preuve de travail et à l'absence de données personnelles, et compare avec la base centralisée.
- Coûts comparés sur une autre durée, si le calcul est juste et la durée identique pour les deux solutions.
- Mention, en une phrase, de la gouvernance du consortium ou de la dépendance envers ses fondateurs concurrents.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la vérité des données saisies (`ET-08`).
- *Avantages sans limites*, ou énergie oubliée alors que l'annexe oppose deux mécanismes de consensus (`ET-19`).
- *ISO 22739 présentée comme une norme d'exigences* ; *développement technique* ou règle fiscale — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué, grille d'opportunité, limites | nœuds, consensus, inaltérabilité ; acteurs qui ne se font pas confiance ; base centralisée ; données saisies, énergie, données personnelles, intégration | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques de la location connectée et de la tarification dynamique (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (identification, évaluation par vraisemblance et gravité, traitement : réduire, éviter, transférer, accepter) ; `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » (cotation sur une échelle fournie et traitement) ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (apport, fausses alertes, contournement, contrôle humain d'un outil de détection des vols). Limites : aucune classification d'un système d'IA dans une catégorie de risque ; aucun développement d'apprentissage automatique ; aucune analyse juridique ; ni impacts de la location connectée sur les métiers, ni gouvernance des données télématiques ; l'architecture des accès relève de la question 3.4.

**Annexes mobilisées** : annexe 3.3 (coupure à distance, outil de tarification dynamique, outil de détection des vols, échelle de cotation), annexe 3.6 (RGPD, AI Act) et annexe 1.1 (plateforme télématique de TRAMELYS en mode SaaS, 55 % des matériels équipés, deuxième et quatrième objectifs de « ROVANDIS 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Risque lié au SI défini (événement redouté, décrit par sa cause et sa conséquence, apprécié par sa vraisemblance et sa gravité) et dimensions précisées (technologique : défaillance, erreur, intrusion ou dépendance d'un système ; réglementaire : manquement à une règle applicable, ici le RGPD et l'AI Act ; éthique : atteinte à l'équité, à l'autonomie ou à la confiance des personnes, au-delà de ce que la règle impose) ; échelle appliquée (niveau = vraisemblance × gravité) ; les trois dimensions couvertes par les quatre risques | 0,5 |
| a-2 | Premier risque : cause, événement, conséquence, dimension, cotation justifiée par l'annexe et traitement (par exemple la coupure d'un client qui ne doit rien : éthique, 4 × 3 = 12, critique) | 0,5 |
| a-3 | Deuxième risque, même exigence (par exemple les données des clients copiées et réutilisées, sans information ni formation : réglementaire, 4 × 3 = 12, critique) | 0,5 |
| a-4 | Troisième risque, même exigence (par exemple une tarification discriminatoire et opportuniste : éthique, 3 × 3 = 9, élevé) | 0,5 |
| a-5 | Quatrième risque, même exigence (par exemple une commande de coupure erronée ou malveillante à grande échelle : technologique, 2 × 4 = 8, élevé) | 0,5 |
| b-1 | Apport de l'outil de détection apprécié avec les chiffres de l'essai (8 vols sur 12 signalés en moins de deux heures, 2 matériels retrouvés ; surveillance continue de 82 500 matériels impossible à la main), en le situant comme apprentissage automatique de détection d'écarts, non comme une IA générative | 0,5 |
| b-2 | Deux limites justifiées (fausses alertes : plus de neuf sur dix, plus de 100 par jour à l'échelle du parc, personne pour les traiter la nuit ; contournement : boîtier arraché pour 4 vols sur 12, 45 % du parc non équipé ; surveillance des conducteurs) et conditions de déploiement (traitement des alertes organisé, réduction des fausses alertes, contrôle humain avant toute action, protection des conducteurs, formation, essai prolongé) | 0,5 |

Les items a-2 à a-5 rémunèrent quatre risques, dans n'importe quel ordre, parmi ceux du tableau ou d'autres tirés de l'annexe. Une cotation différente d'un niveau est acceptée si elle est justifiée ; un risque sans traitement ou sans cotation vaut au plus la moitié de l'item.

**Réponse attendue**

*a) Le risque et ses trois dimensions* (item a-1). Un **risque lié au SI** est un événement redouté, défini par sa **cause** et sa **conséquence**, que l'on apprécie par sa **vraisemblance** et sa **gravité** pour le traiter : le réduire, l'éviter, le transférer ou l'accepter. Il est **technologique** quand il naît d'une défaillance, d'une erreur, d'une intrusion ou d'une dépendance d'un système ; **réglementaire** quand il naît d'un manquement à une règle applicable (le RGPD, l'AI Act : annexe 3.6) ; **éthique** quand il porte atteinte à l'équité, à l'autonomie ou à la confiance des personnes, même sans violer une règle. Un même risque a souvent plusieurs dimensions : on retient la principale. L'échelle de l'annexe 3.3 multiplie la vraisemblance par la gravité.

| Risque (cause → événement → conséquence) | Dimension | Vraisemblance | Gravité | Niveau | Traitement |
|---|---|---|---|---|---|
| **R1 – Coupure d'un client qui ne doit rien** : coupure déclenchée par le recouvrement sans autre validation, alors qu'un retard sur dix tient à une erreur de facturation ou à une contestation → matériel immobilisé chez un client de bonne foi → équipes et chantier du client bloqués, pression jugée disproportionnée, relation et image atteintes | éthique (et juridique en principe, sans analyse) | 4 : environ 1 200 clients concernés, dont environ un sur dix à tort : l'erreur se produira dès la mise en service | 3 : nombreux clients touchés, mise en cause probable dans la presse | **12, critique** | **réduire, voire éviter** : coupure réservée aux impayés certains, après relances et information préalable du client, validée par une seconde personne (directeur financier) et vérifiée contre les contestations en cours ; règle écrite et connue des clients ; possibilité de rétablir aussitôt ; à défaut, renoncer à la coupure et garder les voies de recouvrement habituelles |
| **R2 – Données des clients copiées et réutilisées, sans information ni formation** : noms et coordonnées des contacts des clients copiés chez la jeune pousse, qui se réserve le droit de les réutiliser pour d'autres loueurs ; clients non informés que le prix est fixé par une IA ; agents non formés → manquement aux principes du RGPD (finalité, minimisation, contrat avec le prestataire) et à l'obligation de maîtrise de l'IA de l'AI Act (agents non formés) → mise en cause par les clients ou par l'autorité de contrôle, fuite d'informations commerciales vers des concurrents | réglementaire | 4 : la situation existe déjà et se poursuivra dès la mise en service | 3 : atteinte aux données personnelles | **12, critique** | **réduire** : contrat qui encadre le traitement par la jeune pousse (instructions, réutilisation interdite, sécurité, suppression des copies) ; données limitées au nécessaire, les noms des contacts étant inutiles pour fixer un prix ; avis du délégué à la protection des données ; information des clients sur la tarification par IA, par loyauté et pour leur confiance ; formation des agents de comptoir à l'outil et à ses limites (annexe 3.6 ; F15 § 4 et § 5 ; F13 § 4) |
| **R3 – Tarification discriminatoire et opportuniste** : outil qui ajuste le prix au client et à la demande, appris sur des réductions souvent sans motif → artisans travaillant seuls facturés 20 % de plus que les grands comptes, prix des groupes électrogènes triplé pendant la tempête du 18 janvier 2028 → défiance des petits clients, accusation de profiter d'une situation d'urgence | éthique | 3 : constaté lors de l'essai | 3 : écho dans la presse régionale, nombreux clients concernés à la généralisation | **9, élevé** | **réduire** : règles fixées par la direction et imposées à l'outil (variation plafonnée, prix gelés en cas d'événement climatique, profil du client exclu des critères qui augmentent le prix) ; contrôle humain des prix hors fourchette ; revue mensuelle des écarts par type de client par un comité qui associe le commerce, la DSI et le délégué à la protection des données |
| **R4 – Commande de coupure erronée ou malveillante à grande échelle** : commande envoyée par erreur ou par un tiers à tout un ensemble de boîtiers, depuis une plateforme qui a connu trois interruptions de plus d'une journée en 2027 → plusieurs centaines ou milliers de matériels immobilisés → activité de nombreux clients arrêtée, pertes et pénalités | technologique | 2 : déjà observé chez un loueur d'un autre pays en 2026 | 4 : activité de nombreux clients arrêtée plusieurs jours, perte supérieure à 1 M€ | **8, élevé** | **réduire** : coupure possible matériel par matériel seulement, jamais par lot ; double validation, journal des commandes et alerte immédiate à la responsable de la sécurité ; procédure de rétablissement testée avec TRAMELYS ; sécurisation du canal (renvoi à la question 3.4) |
| **R5 – Surveillance des conducteurs** : trace minute par minute et nom du conducteur affichés à chaque alerte de vol → suivi permanent des préposés des clients, sans information ni limitation → atteinte à la vie privée et à la confiance des clients | réglementaire ou éthique | 3 : constaté lors de l'essai | 3 : atteinte aux données personnelles de nombreux conducteurs | **9, élevé** | **réduire** : nom et trace consultables seulement en cas d'alerte confirmée, par des personnes habilitées ; durée de conservation limitée ; information des clients et de leurs conducteurs ; avis du délégué |
| **R6 – Prix inexplicables et erronés** : modèle opaque, appris sur des réductions accordées sans motif → prix que l'agent ne sait pas justifier, parfois faux → perte de clients ou de marge | technologique | 3 : constaté lors de l'essai | 2 : quelques clients touchés | **6, moyen** | **réduire** : données d'apprentissage nettoyées des réductions non motivées ; raison principale du prix affichée à l'agent ; droit de l'agent de corriger un prix, avec motif ; suivi des corrections |

R1 et R2, critiques, sont à traiter avant toute généralisation : R1 conditionne la décision d'utiliser la coupure à distance, R2 la poursuite de l'outil de tarification. L'outil de tarification relève de l'**apprentissage automatique** (prédiction à partir de données historiques), non de l'IA générative (F13 § 1).

*b) L'outil d'IA de détection des vols.*
- **Apport** (item b-1) : l'outil apprend le comportement habituel des matériels et signale les écarts (déplacement de nuit, sortie de chantier, boîtier muet) ; lors de l'essai, **8 vols sur 12** ont été signalés en moins de deux heures et **2 matériels retrouvés**, alors qu'un vol est aujourd'hui découvert au retour prévu du matériel ; aucune équipe ne pourrait surveiller à la main 82 500 matériels jour et nuit. Rapporté aux 250 vols annuels du groupe, environ 5 M€, même une petite hausse du taux de matériels retrouvés aurait un effet sensible.
- **Limites** (item b-2) :
  - **fausses alertes** : plus de neuf alertes sur dix étaient fausses ; à l'échelle du parc équipé, plus de 100 alertes par jour, que personne n'est désigné pour traiter la nuit : les vraies alertes risquent d'être noyées et ignorées ;
  - **contournement et couverture** : 4 vols sur 12 n'ont pas été détectés, le boîtier ayant été arraché dès les premières minutes ; les 45 % de matériels sans boîtier ne sont pas couverts : l'outil réduit le risque, il ne le supprime pas ;
  - **surveillance des personnes** : la trace minute par minute et le nom du conducteur exposent les préposés des clients (R5) ;
  - l'outil détecte une **corrélation** avec un comportement inhabituel, non un vol : une alerte n'est pas une preuve.
- **Conditions de déploiement** : organiser le traitement des alertes (astreinte, procédure d'appel du client avant toute démarche) ; réduire les fausses alertes en tenant compte des chantiers de nuit et des transferts déclarés par les clients ; contrôle humain avant toute action ; nom du conducteur masqué hors alerte confirmée, information des clients et avis du délégué ; formation des agents d'astreinte (maîtrise de l'IA, annexe 3.6) ; prolonger l'essai et mesurer les vols détectés et les fausses alertes avant de généraliser ; alerte spécifique sur le boîtier devenu muet.

**Réponses tolérées**
- Autres risques tirés de l'annexe et justifiés : dépendance envers la plateforme de TRAMELYS, interrompue trois fois plus d'une journée en 2027 (technologique) ; absence de maîtrise de l'IA par les agents présentée comme un risque distinct (réglementaire).
- Dimension différente, si elle est argumentée (R1 présenté comme réglementaire, R3 comme réglementaire en principe).
- Traitements présentés selon les quatre options (réduire, éviter, transférer, accepter), si chacun est appliqué au risque.
- Mention d'une analyse d'impact relative à la protection des données pour la tarification ou la détection, en principe, sans la conduire.

**Erreurs fréquentes**
- *Typologie récitée sans cotation ni traitement*, ou risques formulés comme des thèmes (« la sécurité ») plutôt que comme des événements (`JUR-T01`, `JUR-T03`).
- *IA présentée comme infaillible* ou opportunités sans risques (`ET-19`) ; *apprentissage automatique confondu avec l'IA générative* (`ET-09`).
- *Obligation de transparence de l'AI Act appliquée à l'outil de tarification* : elle vise les systèmes qui interagissent directement avec des personnes ; informer les clients relève ici de l'éthique et de la confiance (R3, R6).
- *Système d'IA classé dans une catégorie de risque de l'AI Act*, analyse juridique de la coupure ou développement d'un modèle — non attendus (`JUR-T07`).
- *Impacts sur les métiers des agences* ou *gouvernance des données télématiques* traités à la place des risques demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques du SI, cotation et traitement | événement redouté, vraisemblance, gravité, options de traitement | F12 § 0 et § 2 ; F10 § 1.2 (étape 3) | notion de cours |
| Intelligence artificielle | apprentissage automatique et IA générative ; biais, dépendance, confidentialité ; contrôle humain ; gouvernance | F13 § 1, § 3 et § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025, transparence depuis le 02/08/2026, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | finalité, minimisation, durée limitée, information, contrat avec le prestataire, délégué | `rgpd` ; F15 § 1, § 4 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.4 – Une architecture de confiance pour les clients, les comptoirs et les boîtiers (4 points)

**Référence au programme**
- §4.2 – Définir et piloter une politique de sécurité du SI : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre d'architecture, authentification multifacteur, accès conditionnel, segmentation et micro-segmentation, chiffrement, signature électronique au sens du règlement eIDAS) ; `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » (mesures de sécurité choisies à partir des incidents et assorties d'un indicateur d'efficacité). Limites : aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de reconnaissance formelle d'une norme ; ni politique de sécurité complète, ni rattachement de la responsable de la sécurité.

**Annexes mobilisées** : annexe 3.4 (architecture actuelle, deux incidents de 2027, demande du DSI), annexe 3.6 (Zero Trust, ISO/IEC 27001:2022, eIDAS, RGPD) et annexe 1.1 (portail et application pour les clients, 290 agences, plateforme télématique de TRAMELYS, quatrième objectif de « ROVANDIS 2031 »).

**Barème indicatif (4 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Modèle Zero Trust défini comme un cadre d'architecture, et non un produit (aucune confiance accordée du seul fait de la place dans le réseau ; chaque accès authentifié, autorisé selon le besoin et en contexte, contrôlé ; moindre privilège ; zones séparées ; surveillance continue ; complète la défense en profondeur) et appliqué à la demande du DSI | 0,5 |
| 2 | Authentification forte et accès conditionnel au portail (comptes nominatifs par salarié du client, deuxième facteur, vérification renforcée d'une adresse de livraison nouvelle ou d'une réservation inhabituelle) ; risque : compte usurpé de septembre 2027 (six mini-pelles, environ 240 k€, fraude découverte dix jours plus tard) | 0,5 |
| 3 | Sécurisation des tablettes (identification nominative de l'agent, verrouillage automatique, gestion de flotte mobile, chiffrement du stockage, effacement à distance, accès réservé aux tablettes conformes) ; risque : tablette perdue en novembre 2027, session ouverte, contrats et coordonnées de quelque 900 clients | 0,5 |
| 4 | Authentification mutuelle et chiffrement des échanges des boîtiers (identité propre à chaque boîtier, plateforme authentifiée par le boîtier, échanges et commandes chiffrés, boîtiers d'avant 2022 traités en priorité) ; risque : faux boîtier ou fausse plateforme, données d'usage falsifiées, positions interceptées, commande de coupure usurpée | 0,5 |
| 5 | Segmentation du réseau (zones pour les postes, les tablettes, les bancs de diagnostic des ateliers, les serveurs du siège et l'administration ; flux limités au nécessaire ; micro-segmentation des applications critiques) ; risque : réseau à plat, propagation d'une agence aux serveurs du siège | 0,5 |
| 6 | Signature électronique des contrats et des états de départ et de retour (signature avancée au sens du règlement eIDAS, signataire identifié, horodatage, document rattaché au contrat) ; risque : environ 300 contestations du signataire, environ 5 % de contrats numérisés manquants ou illisibles | 0,5 |
| 7 | Un indicateur d'efficacité par mesure, défini par sa formule, sa source, sa fréquence, sa cible et son axe, et relié au risque traité | 0,5 |
| 8 | Ordre de mise en œuvre justifié (incidents de 2027 d'abord, boîtiers avant la facturation à l'usage du second semestre 2029, segmentation progressive) et conditions (démarche progressive pilotée par la responsable de la sécurité, acceptation par les clients, engagement de TRAMELYS) | 0,5 |

**Réponse attendue**

*Le modèle Zero Trust* (item 1). Le **modèle Zero Trust** est un **cadre d'architecture**, et non un produit qu'on achète : il n'accorde **aucune confiance par défaut** à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau ; **chaque accès** est authentifié, autorisé selon le besoin et selon le contexte (identité, état de l'équipement, sensibilité de la ressource) et contrôlé ; il applique le **moindre privilège**, découpe le réseau en **zones** aux échanges limités et surveille en continu ; il complète la défense en profondeur sans la remplacer (annexe 3.6 ; F12 § 3). Il répond exactement à la demande de M. GALVERDIN : aujourd'hui, être « dans le réseau » (une tablette d'agence, un boîtier qui présente un numéro connu, un compte client valide) suffit pour être cru.

| Mesure | Contenu appliqué au cas | Risque traité (annexe 3.4) | Indicateur d'efficacité |
|---|---|---|---|
| **M1 – Authentification forte et accès conditionnel au portail** (item 2) | un **compte nominatif** par salarié du client, avec des droits selon son rôle (consulter, réserver), gérés par un administrateur désigné chez le client ; **deuxième facteur** (code à usage unique ou application) pour toute connexion qui permet de réserver ; **accès conditionnel** : un nouvel appareil, une adresse de livraison jamais utilisée ou une réservation inhabituelle (plusieurs engins, chantier inconnu) déclenchent une nouvelle authentification et une vérification par l'agence auprès d'un contact connu du client ; mots de passe plus longs | usurpation d'un compte par un mot de passe dérobé ailleurs : en septembre 2027, six mini-pelles livrées sur un faux chantier, environ 240 k€, fraude découverte dix jours plus tard ; comptes partagés qui empêchent de savoir qui a réservé | **taux de comptes clients autorisés à réserver protégés par un deuxième facteur** = nombre de comptes actifs autorisés à réserver et protégés par un deuxième facteur / nombre de comptes actifs autorisés à réserver ; source : annuaire des comptes du portail ; mensuelle ; cible 100 % fin 2028 ; axe client |
| **M2 – Sécurisation des tablettes des comptoirs** (item 3) | **identification nominative** de chaque agent sur la tablette partagée (code ou badge), **verrouillage automatique** après quelques minutes ; **gestion de flotte mobile** (*Mobile Device Management*) : inventaire, **chiffrement du stockage**, verrouillage et **effacement à distance**, applications autorisées seulement ; **accès conditionnel** : seules les tablettes inscrites et conformes atteignent le logiciel de gestion de la location ; aucune donnée des clients conservée sur la tablette | tablette perdue en novembre 2027, session ouverte, donnant accès aux contrats et aux coordonnées de quelque 900 clients, sans effacement possible : atteinte aux données personnelles des contacts des clients ; compte unique par agence qui empêche toute traçabilité | **taux de tablettes gérées et conformes** = nombre de tablettes inscrites dans la gestion de flotte, chiffrées et à jour / nombre de tablettes en service ; source : console de gestion de flotte et inventaire de la DSI ; mensuelle ; cible 100 % fin 2028 ; axe processus |
| **M3 – Authentification mutuelle et chiffrement des échanges des boîtiers** (item 4) | **identité propre à chaque boîtier** (certificat) vérifiée par la plateforme, et **plateforme authentifiée par le boîtier** ; **échanges et commandes chiffrés** ; commande de coupure signée et limitée à un matériel à la fois ; remplacement ou mise à jour des boîtiers d'avant 2022, environ 40 %, au fil de la maintenance, en commençant par les matériels qui passeront à la facturation à l'usage ; engagement correspondant demandé à TRAMELYS | aujourd'hui, la plateforme accepte tout boîtier qui présente un numéro connu et le boîtier ne vérifie pas la plateforme : un faux boîtier peut envoyer des heures fausses (demain des factures fausses), une fausse plateforme peut envoyer une commande de coupure ; les positions transmises en clair révèlent l'activité des conducteurs | **part des boîtiers des matériels facturés à l'usage authentifiés et chiffrés** = nombre de boîtiers des matériels facturés à l'usage qui communiquent avec authentification mutuelle et chiffrement / nombre de boîtiers des matériels facturés à l'usage ; source : rapport de la plateforme de TRAMELYS ; trimestrielle ; cible 100 % des matériels facturés à l'usage au second semestre 2029 ; axe processus |
| **M4 – Segmentation du réseau** (item 5) | découpage en **zones** : postes des agences, tablettes, bancs de diagnostic des ateliers, serveurs du siège, administration ; **flux entre zones limités au strict nécessaire** et contrôlés ; **micro-segmentation** autour des applications critiques (logiciel de gestion de la location, PGI) ; accès aux applications fondé sur l'identité de l'utilisateur et l'état de son équipement, non sur sa présence dans le réseau | réseau à plat : depuis n'importe quel équipement d'une agence, on joint les serveurs du siège ; une tablette perdue, un poste infecté ou un banc de diagnostic compromis peut servir de point d'entrée vers le PGI et le logiciel de location (mouvement latéral) | **part des agences raccordées en zones séparées** = nombre d'agences dont les équipements sont répartis en zones aux flux contrôlés / nombre total d'agences (290) ; source : inventaire du réseau tenu par la DSI ; trimestrielle ; cible 100 % fin 2029 ; axe processus |
| **M5 – Signature électronique des contrats** (item 6) | contrats et états de départ et de retour **signés électroniquement** sur la tablette ou sur le portail ; **signature avancée** au sens du règlement eIDAS : signataire identifié (code reçu sur son téléphone ou compte protégé par M1), toute modification ultérieure détectable ; **horodatage** ; document rattaché au contrat et conservé ; la signature qualifiée, équivalente à la signature manuscrite, peut être réservée aux contrats-cadres des grands comptes | environ 300 contestations de l'identité du signataire en 2027 ; environ 5 % de contrats numérisés manquants ou illisibles ; absence de preuve de l'état du matériel (même chaîne que les litiges sur les dommages) | **taux de contrats signés électroniquement** = nombre de contrats signés électroniquement / nombre de contrats conclus ; source : logiciels de gestion de la location ; mensuelle ; cible 90 % fin 2029 ; axe client |

*Ordre de mise en œuvre et conditions* (item 8).
1. **En 2028, M1 et M2**, qui répondent aux deux incidents de 2027 et se déploient vite : deuxième facteur et vérification des adresses de livraison nouvelles d'abord pour les comptes qui réservent ; gestion de flotte des 600 tablettes.
2. **Avant le second semestre 2029, M3**, préalable à la facturation à l'usage et à toute coupure à distance : la facture ne peut pas dépendre d'un boîtier qu'on ne sait pas authentifier.
3. **De 2028 à 2029, M4**, par étapes : serveurs critiques et bancs de diagnostic d'abord, puis agences.
4. **En 2029, M5**, avec l'état de départ et de retour électronique, avant le libre-service.

La démarche est **progressive** : Zero Trust ne s'achète pas, il se construit mesure après mesure, sous le pilotage de la responsable de la sécurité du SI. Elle suppose l'**acceptation par les clients** (deuxième facteur proposé dans l'application, sans alourdir la réservation courante), l'**engagement de TRAMELYS** pour les boîtiers, et s'inscrit dans une démarche de management de la sécurité conforme en principe à ISO/IEC 27001:2022, dont les mesures couvrent le contrôle des accès, l'authentification, la cryptographie et la sécurité des réseaux (annexe 3.6).

**Réponses tolérées**
- Authentification par lien ou application sans mot de passe pour le portail, si l'accès conditionnel est maintenu pour les réservations à risque.
- Indicateurs différents, s'ils sont complets et mesurent l'efficacité de la mesure (par exemple, pour M2, délai entre la déclaration de perte d'une tablette et son effacement, cible moins d'une heure ; pour M1, nombre de réservations frauduleuses, cible 0).
- Signature électronique simple acceptée pour les états de retour courants, si le candidat explique sa force probante plus faible.
- Ordre différent, s'il est justifié par les risques et le calendrier de la location connectée.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit* à acheter ou comme une réponse à tous les risques (`JUR-S03`, `ET-04`).
- *Mesures sans risque ni indicateur*, ou indicateurs génériques et incomplets (`JUR-S05`, `ET-18`).
- *Authentification forte confondue avec un mot de passe complexe* (`ET-28`) ; *MDM mobile confondu avec la gestion des données de référence* (`ET-13`) ; *micro-segmentation confondue avec la segmentation applicative* (`ET-14`).
- *Paramétrage d'équipements, test technique de sécurité ou démarche de reconnaissance formelle d'une norme* — non attendus (`JUR-T07`) ; *norme, référentiel et solution confondus* (`JUR-S06`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle Zero Trust | cadre d'architecture, aucune confiance implicite, accès authentifié et autorisé, zones, défense en profondeur | `zero_trust_anssi` ; F12 § 3 | avis de 2021 |
| Architecture de confiance | authentification multifacteur, accès conditionnel, gestion de flotte mobile, micro-segmentation, chiffrement, indicateurs d'efficacité | F12 § 3 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; mesures sur les accès, l'authentification, la cryptographie, les réseaux | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Règlement eIDAS | services de confiance ; signature simple, avancée, qualifiée ; horodatage | `eidas_910_2014`, `eidas2` ; F06 § 5 | en vigueur |
| RGPD | sécurité des données des contacts des clients et des conducteurs | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Des données de durabilité du parc fiables et traçables (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de responsabilité dans le SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données ESG ; rôle du SI et de la DSI ; champ et calendrier fournis par l'énoncé, jamais calculés). Limites : aucun assujettissement à déterminer ; aucun code d'exigence ni point de données des ESRS ; aucun calcul d'émissions ; aucune analyse comptable ; ni indicateurs de gestion des agences, ni gouvernance des données télématiques.

**Annexes mobilisées** : annexe 3.5 (observations du vérificateur, constats de M. MANSERAC, directeur de la durabilité), annexe 3.6 (CSRD, ESRS révisées) et annexe 1.1 (tableurs pour le reporting de durabilité, entrepôt de données, deux filiales, troisième objectif de « ROVANDIS 2031 », état de durabilité publié depuis l'exercice 2024).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | CSRD et ESRS présentées en principe : directive qui impose aux entreprises dans le champ, comme ROVANDIS (fait donné), un état de durabilité dans le rapport de gestion, vérifié par un vérificateur indépendant ; ESRS, normes de publication (transversales et thématiques ; climat pour les émissions liées au carburant, ressources et économie circulaire pour le parc) ; double matérialité ; ESRS révisées pour l'exercice 2027 | 0,5 |
| a-2 | Collecte et traçabilité appliquées au parc : périmètre du groupe, filiales comprises (données de MORLEVANT Modulaire en retard et estimées) ; sources identifiées et collecte reproductible (neuf sources, tableurs recopiés à la main) ; piste d'audit du chiffre publié jusqu'à la facture ou à l'extraction de la plateforme, corrections tracées | 0,5 |
| a-3 | Fiabilité appliquée : exactitude et exhaustivité (double comptage des matériels équipés ravitaillés par une agence, erreur de formule), estimations documentées et expliquées (matériels non équipés), part des matériels électriques vérifiable (motorisation absente de deux logiciels), calendrier compatible avec une publication fin avril 2028 ; informations vérifiables pour le vérificateur | 0,5 |
| b-1 | Première mesure, rattachée à une observation et précisant le rôle du SI et de la DSI (par exemple un référentiel commun des données du parc, dont la motorisation et l'équipement en boîtier, obligatoire dans les logiciels de gestion de la location : observation 5 et, pour l'équipement en boîtier, observation 1) | 0,5 |
| b-2 | Deuxième mesure, même exigence (par exemple une collecte automatisée vers l'entrepôt de données en remplacement des tableurs, avec une règle unique de calcul du carburant : observations 1, 2 et 4) | 0,5 |
| b-3 | Troisième mesure, même exigence (par exemple une piste d'audit et des contrôles automatiques de complétude, de cohérence et de double comptage, avec méthodes d'estimation documentées : observations 1 et 3) | 0,5 |
| b-4 | Quatrième mesure, même exigence (par exemple une gouvernance des données de durabilité et un calendrier de collecte : la direction de la durabilité propriétaire des indicateurs et des méthodes, la DSI architecte de la collecte et garante de la traçabilité, des correspondants dans les filiales, un outil de reporting choisi avec la DSI : observation 4 et toutes les autres) | 0,5 |

**Réponse attendue**

*a) Les exigences de la CSRD et des ESRS appliquées au parc.*

**Le cadre** (item a-1). La **CSRD** est une **directive** européenne (directive (UE) 2022/2464, modifiée en 2025 et par la directive (UE) 2026/470) : les entreprises dans son champ, ce qui est le cas de ROVANDIS (fait donné, aucun assujettissement à déterminer), publient dans leur rapport de gestion un **état de durabilité** établi selon les **ESRS**, et le font vérifier par un **vérificateur indépendant**. Les **ESRS** sont des **normes de publication** : des normes transversales (exigences générales, informations générales) et des normes thématiques ; pour le parc, la norme sur le **climat** (émissions liées au carburant des matériels, premier poste des émissions publiées) et celle sur les **ressources et l'économie circulaire** (durée de vie et fin de vie des matériels) sont les plus concernées. L'état repose sur la **double matérialité** : les impacts du parc sur l'environnement et les effets des enjeux de durabilité sur le groupe (annexe 3.6 ; fiche commune § 1, § 2 et § 5). L'état de 2026 a été établi selon les ESRS de 2023 ; celui de 2027, en préparation, le sera selon les **ESRS révisées**, applicables aux exercices ouverts à compter du 1er janvier 2027.

**Collecte et traçabilité** (item a-2).
- **Périmètre** : l'état porte sur la société mère **et ses filiales** : les données de SELMORAC Élévation et de MORLEVANT Modulaire doivent être collectées comme celles du réseau historique ; arrivées trois semaines en retard et estimées pour décembre, celles de MORLEVANT Modulaire fragilisent tout le périmètre (observation 4).
- **Collecte reproductible** : chaque donnée a une **source identifiée** et une **méthode** stable d'une année à l'autre ; or la collecte repose sur neuf sources, trois personnes et une dizaine de semaines de travail chaque année, et les tableurs des filiales sont recopiés à la main dans un tableur central d'une quarantaine d'onglets, en plusieurs versions (observation 2).
- **Traçabilité** : on doit pouvoir **remonter de chaque chiffre publié à ses données sources** (factures de carburant, extractions de la plateforme télématique) et retrouver **qui a corrigé quoi** ; ce n'est pas le cas pour les deux filiales (observation 3) : c'est la **piste d'audit** des données de durabilité.

**Fiabilité** (item a-3).
- **Exactitude et exhaustivité** : certains matériels équipés ravitaillés par une agence sont **comptés deux fois** (boîtier et facture) ; une **erreur de formule** a été trouvée par le vérificateur (observations 1 et 2).
- **Estimations** : l'estimation des émissions des matériels non équipés à partir des factures est admise si ses **hypothèses et ses limites sont expliquées** ; sa méthode n'est pas documentée (observation 1, annexe 3.6).
- **Vérifiabilité** : la part de **18 %** de matériels électriques, recomptée à la main faute de champ « motorisation » dans deux logiciels sur trois, n'est pas vérifiable ; or le plan « ROVANDIS 2031 » vise **35 %** en 2031 : une trajectoire qu'on ne sait pas mesurer ne se pilote pas (observation 5).
- **Délais** : la publication de fin avril 2028 exige une collecte terminée tôt dans l'année, ce que la collecte manuelle ne permet pas ; le vérificateur examinera les suites données à ses observations.

*b) Quatre mesures qui précisent le rôle du SI et de la DSI.*

| Mesure | Contenu | Observations traitées | Rôle du SI et de la DSI |
|---|---|---|---|
| **M1 – Un référentiel commun des données du parc** (item b-1) | dictionnaire commun des données de chaque matériel (numéro de série, motorisation thermique, hybride ou électrique, carburant, équipé ou non d'un boîtier, réseau), défini avec la direction de la durabilité ; champs **obligatoires** dans les trois logiciels de gestion de la location, puis dans le futur logiciel commun ; reprise des listes d'achats pour compléter l'existant | 5 ; 1 (savoir quels matériels sont équipés évite le double comptage) | la DSI rend les champs obligatoires et contrôle leur qualité ; la direction de la durabilité fixe les définitions |
| **M2 – Une collecte automatisée vers l'entrepôt de données** (item b-2) | flux réguliers depuis la plateforme de TRAMELYS (consommations mesurées), le PGI (factures de carburant et d'énergie), les logiciels de gestion de la location et les systèmes des filiales vers l'**entrepôt de données**, à la place des tableurs ; **règle unique** : un matériel équipé est compté par son boîtier, les factures de carburant ne servent qu'aux matériels non équipés ; outil de reporting choisi **avec** la DSI, alimenté par l'entrepôt | 1, 2, 4 | la DSI conçoit et exploite la chaîne de collecte, de la source à la restitution ; le SI remplace la recopie manuelle |
| **M3 – Une piste d'audit et des contrôles automatiques** (item b-3) | **journal** des chargements et des corrections (qui, quand, quoi, pourquoi) ; versions datées des règles de calcul ; **contrôles** de complétude (toutes les agences et les deux filiales chargées), de cohérence (consommation par heure de fonctionnement dans une fourchette plausible) et de double comptage ; méthodes d'estimation documentées et conservées avec les données | 1, 3 | la DSI garantit l'intégrité, la sécurité et la traçabilité des données ; le vérificateur peut remonter de chaque chiffre à sa source |
| **M4 – Une gouvernance et un calendrier de collecte** (item b-4) | rôles écrits : la direction de la durabilité **propriétaire** des indicateurs et des méthodes, la DSI **architecte de la collecte et garante de la qualité et de la traçabilité**, un correspondant dans chaque filiale qui valide ses données ; **calendrier** de collecte mensuelle et de clôture annuelle partagé avec les filiales, compatible avec la publication de fin avril ; revue des observations avec le vérificateur ; projets de durabilité arbitrés avec la DSI | 4 et toutes | la DSI cesse de considérer que les données de durabilité « ne sont pas son sujet » : elle en est l'architecte et la garante, la direction de la durabilité restant responsable du contenu (F14 § 2) |

Ces mesures font de la durabilité une composante du SI, et non un ajout de fin d'année : elles servent le troisième objectif de « ROVANDIS 2031 » (fiabiliser les données de durabilité) et le pilotage de la trajectoire de 35 % de matériels électriques.

**Réponses tolérées**
- Mention des informations de la taxonomie européenne incluses dans l'état de durabilité, ou de la chaîne de valeur (carburant acheté par les clients), en principe, sans calcul.
- Autres mesures pertinentes rattachées à une observation : formation des correspondants des filiales ; contrôle interne des données de durabilité confié à une fonction indépendante de leur production.
- Vocabulaire des ESRS de 2023 (« double importance », « déclaration relative à la durabilité ») accepté.

**Erreurs fréquentes**
- *CSRD réduite à un rapport annuel*, ou rôle de la DSI confondu avec celui du vérificateur (`ET-17`).
- *Calcul d'émissions, codes d'exigences ou points de données des ESRS, détermination de l'assujettissement* — non attendus (`JUR-T07`) ; statut réglementaire affirmé sans renvoi à l'annexe datée (`ET-41`).
- *Mesures limitées à l'achat d'un outil de reporting*, sans données de référence, contrôles ni gouvernance (`JUR-T01`) ; *indicateurs de gestion des agences* traités à la place des données de durabilité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | état de durabilité des entreprises dans le champ, dans le rapport de gestion, vérifié ; champ donné par l'énoncé | `csrd`, `csrd_omnibus` ; fiche commune § 3 et § 5 | en vigueur ; directive (UE) 2026/470 non transposée en France |
| ESRS révisées | normes transversales et thématiques ; double matérialité ; exercices ouverts à compter du 01/01/2027, choix pour 2026 | `esrs_2026` ; fiche commune § 2 ; `ue4/fiches/F12` § 7, § 13 et § 17 | applicable aux exercices ouverts à compter du 01/01/2027 |
| Rôle de la DSI dans les données de durabilité | architecte de la collecte, garante de la qualité et de la traçabilité | F14 § 2 | notion de cours |
| Piste d'audit | remonter du chiffre publié à la source, corrections tracées | F10 § 3.2 | notion de cours |
