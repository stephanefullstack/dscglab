# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 79 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement ; § 2, chaîne de valeur et SI ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 2, gouvernance et management ; § 3, COBIT 2019 ; § 6, comitologie), F03 architecture (§ 1, urbanisation ; § 3, interopérabilité et cohérence inter-organisationnelle ; § 7, pièges), F04 relations avec les ESN (§ 3, niveaux de service et pénalités ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 6, risques et parades), F06 connaissances (§ 1, tacite et explicite ; § 2.1, architecture fonctionnelle ; § 2.3, appropriation ; § 3, GED), F09 performance du SI (§ 4, tableau de bord et indicateurs ESG intégrés), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La chaîne de valeur du réseau et les orientations du système d'information | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3,5 |
| 1.2 La gouvernance du système d'information du réseau et son tableau de bord | `1.2.a` Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité ; `1.2.e` Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) | 3 |
| 1.3 Le processus de commande des magasins | `1.3.f` Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ; `1.3.c` Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle | 2,5 |
| 1.4 La négociation avec SERVALDÈNE Numérique | `1.4.d` Méthodologie de négociation contractuelle et analyse des risques ; `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques | 3 |
| 1.5 Le partage des recettes et des savoir-faire | `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ; `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 2 |
| **Dossier 1 – Aligner le système d'information du réseau sur « Orbanelle 2031 » et préparer ses projets avec les franchisés** |  | **14** |

Répartition indicative : connaissances (chaîne de valeur, alignement, gouvernance du SI, tableau de bord intégrant l'ESG, processus métier, interopérabilité, démarche de négociation, gestion des connaissances) environ 4 points (items 1.1 a-1, b-1, 1.2 a-1, 1.3 a-1, b-1, 1.4 a-1, 1.5 a-1, pour la part de définition qu'ils contiennent) ; analyse des annexes et recommandations environ 10 points, soit un peu plus de 70 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit de la franchise, de la distribution ou de la concurrence n'est attendu : les « règles du réseau » qui permettent au franchiseur d'imposer certains outils aux nouveaux magasins, les redevances et l'inscription de magasins sur des plateformes de livraison sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Les invendus, les coûts du SI et la redevance informatique ne sont pas à analyser dans ce dossier.

---

### 1.1 – La chaîne de valeur du réseau et les orientations du système d'information (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (objectifs du plan, activités du franchiseur et des franchisés, attentes de trois franchisés, marché), 1.1 (modèle du franchiseur, réseau, système d'information), 1.3 (choix de la caisse, écrans, pour apprécier l'alignement) et 1.7 (chaîne de valeur, alignement stratégique).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de valeur présentée (activités principales et de soutien, valeur et marge) et adaptée à un réseau de franchise à deux niveaux | 0,5 |
| a-2 | Chaîne de valeur du réseau construite : activités des franchisés (principales, au contact du client) et du franchiseur (soutien du réseau), avec les liens entre les deux | 0,5 |
| a-3 | Valeur créée ou à créer par le SI sur trois activités, en distinguant automatiser, informer, relier ou transformer, avec la limite actuelle tirée de l'annexe | 0,5 |
| b-1 | Alignement stratégique défini (cohérence permanente, non technique) et alignement actuel apprécié par deux faits des annexes | 0,5 |
| b-2 | Trois orientations, chacune reliée à un objectif, à une technologie ou à un usage et à l'attente d'un franchisé (0,5 par orientation complète) | 1,5 |

**Réponse attendue**

*1.1 a) – La chaîne de valeur du réseau*

La **chaîne de valeur** décompose les activités d'une organisation en **activités principales**, qui produisent et délivrent l'offre au client, et en **activités de soutien**, qui les rendent possibles ; elle sert à repérer les activités qui créent de la valeur et les liens entre elles (annexe 1.7 ; F01 § 2). Dans un réseau de franchise, la valeur se crée **à deux niveaux** : le client achète au magasin, exploité par un franchisé indépendant ; le franchiseur n'a aucun magasin et « vend un concept qui marche » (annexe 1.2 B). La chaîne du réseau place donc les activités des franchisés en activités principales et celles du franchiseur en activités de soutien du réseau ; la marge du réseau est double : celle des magasins et, par les redevances, celle du franchiseur, qui dépend de la réussite des magasins (0,5 pt).

La chaîne de valeur du réseau (0,5 pt) :

| Niveau | Activités | Rôle dans la valeur |
|---|---|---|
| **Activités principales (franchisés, dans chaque magasin)** | approvisionnement → fabrication au fournil → vente au comptoir et commandes à retirer → fidélisation | elles produisent ce que le client achète : un pain frais, disponible à l'heure voulue, dans un magasin qui le reconnaît |
| **Activités de soutien du réseau (franchiseur)** | sélection et ouverture des franchisés ; formation ; recettes et produits ; référencement des fournisseurs ; marketing et communication ; animation du réseau ; système d'information du réseau | elles rendent chaque magasin performant et identique sous l'enseigne ; elles font la valeur du concept que le franchiseur vend aux futurs franchisés |
| **Liens** | recettes → fabrication ; référencement → approvisionnement ; marketing et application → fidélisation ; animation et formation → tous les maillons ; SI → tous les maillons | ce sont les liens que le SI doit porter : la valeur du réseau naît de leur qualité |

**Où le SI crée ou pourrait créer de la valeur** (0,5 pt pour trois activités, avec la limite actuelle) :

| Activité | Valeur créée aujourd'hui | Valeur à créer | Limite actuelle (annexes 1.2 et 1.4) |
|---|---|---|---|
| **Approvisionnement** (franchisés, avec le référencement du franchiseur) | l'extranet **automatise** une partie des commandes (55 %) | **relier** ventes, fournées et commandes pour commander juste ; relier les magasins aux deux meuniers | quatre circuits, trois codes par article, 6 % de livraisons erronées, 4 heures par semaine et par magasin |
| **Vente et fidélisation** (franchisés, avec le marketing) | la caisse commune et l'application **informent** le siège chaque jour pour 70 magasins | **transformer** l'offre : commande la veille et retrait à l'heure choisie, client fidèle reconnu dans tous les magasins (objectif 2) | commande en ligne dans 12 magasins seulement ; fidélité reliée à la seule caisse commune ; commandes des plateformes ressaisies |
| **Fabrication** (franchisés, avec les recettes du franchiseur) | les fours connectés enregistrent les fournées | **informer** le chef boulanger (ventes de la veille heure par heure, attente de M. GRESSOUD) ; diffuser la bonne version des recettes jusqu'au fournil | données des fours inutilisées ; fiches en PDF par courriel ; aucun ordinateur au fournil |

Admis aussi : la sélection et l'ouverture des franchisés (outils identiques dès l'ouverture, objectif 1), la formation et l'animation (repères des nouveaux franchisés, comptes rendus des animateurs).

Conclusion : le SI soutient surtout les activités du siège (redevances, ERP) et « s'arrête à la porte du magasin » ; or la valeur se joue au fournil et au comptoir. C'est là qu'il faut investir.

*1.1 b) – L'alignement et trois orientations du système d'information*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du SI avec celle de l'organisation ; il se refait à chaque changement de stratégie et ne se réduit pas à un choix technique (annexe 1.7 ; F01 § 1). L'adoption d'« Orbanelle 2031 » en novembre 2027 oblige à le refaire. **L'alignement actuel est faible** : le SI sert d'abord le siège ; la caisse commune a été choisie en 2023 sans les franchisés et n'équipe que 70 magasins sur 120, alors que l'objectif 1 veut un SI commun ; la commande en ligne, cœur de l'objectif 2, n'existe que dans 12 magasins ; les écrans ont été déployés à la demande du marketing et sont éteints dans un tiers des magasins équipés (0,5 pt). Généraliser la caisse n'est pas, en soi, un alignement : elle ne vaut que par ce qu'elle apporte aux magasins (attente de M. TRESSALVE).

Trois orientations (0,5 pt chacune, si l'objectif, la technologie ou l'usage, et l'attente d'un franchisé sont indiqués) :

| Orientation | Objectif d'« Orbanelle 2031 » | Technologie ou usage à saisir | Attente d'un franchisé |
|---|---|---|---|
| **1. Un socle commun à tous les magasins, prêt pour chaque ouverture** : caisse commune et commande en ligne dans les 120 magasins puis dans chaque nouveau magasin, articles et clients partagés, outils identiques dès l'ouverture | objectif 1 (160 boulangeries, SI commun) | logiciel de caisse en ligne sur abonnement, déployé par vagues ; application mobile du magasin (commandes, fiches, chiffres du jour) ; ouverture des données de la caisse par des interfaces de programmation (API), en principe ; référentiel commun des articles | M. TRESSALVE : changer de caisse seulement si elle apporte la commande en ligne, le client reconnu et des chiffres utiles |
| **2. Une relation client omnicanale** : commander la veille ou le matin depuis l'application ou le site, retirer à l'heure choisie, être reconnu et récompensé dans tous les magasins ; commandes des plateformes de livraison intégrées à la caisse plutôt que ressaisies | objectif 2 (15 % des ventes) | commande en ligne reliée à la caisse ; application de fidélité commune à tous les magasins | M. TRESSALVE (commande en ligne, client fidèle reconnu) ; demandes des clients (annexe 1.2 D) |
| **3. Le fournil piloté par les données** : ventes de la veille par produit et par heure et fournées des fours connectés restituées chaque soir au magasin, pour décider des fournées et des commandes du lendemain | objectif 3 (produire au plus près de la demande) | données de caisse et des fours connectés (objets connectés), restitution simple sur la tablette du fournil | M. GRESSOUD : savoir chaque soir ce que chaque magasin a vendu, produit par produit et heure par heure |

Admise à la place de l'une des trois : une orientation de **partage des savoir-faire** (bonne version des recettes jusqu'au fournil, repères des nouveaux franchisés), reliée à l'objectif 1 (dix ouvertures par an) et à l'attente de Mme BOUVRANDE ; ou une orientation de **sobriété** (réutiliser les terminaux, éteindre les écrans), reliée à l'objectif 4. Priorité : l'orientation 1 conditionne les deux autres, qui exigent des données communes.

**Réponses tolérées**
- Chaîne de valeur présentée sous la forme d'un schéma à deux étages (magasins et franchiseur), si les liens entre les étages sont montrés.
- Activités du franchiseur présentées comme des activités principales d'une chaîne propre au franchiseur (son « client » étant le franchisé), si la chaîne des magasins est aussi présentée et reliée.
- Référence au modèle d'alignement stratégique (Henderson et Venkatraman, 1993), en lisant le cas comme une perspective d'exécution de la stratégie ou de potentiel technologique, si elle sert l'analyse.
- Orientations formulées autrement si elles restent reliées à un objectif, à un usage et à l'attente d'un franchisé.

**Erreurs fréquentes**
- *Alignement réduit à la généralisation de la caisse commune* ou au remplacement de l'extranet (`JUR-G02` ; ET-06).
- *Chaîne de valeur récitée sans adaptation à la franchise* : le franchiseur présenté comme producteur et vendeur de pain (`JUR-T01` contextualiser chaque notion).
- *Analyse concurrentielle du réseau ou stratégie de croissance* à partir des terminaux de cuisson et des plateformes de livraison (`JUR-T07` répondre à la seule question posée) — relève de l'UE 3.
- *Développement sur le contrat de franchise, les redevances ou la rentabilité des magasins* — non demandé.
- *Orientations chiffrées, ou schéma directeur construit* (ET-07) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de valeur (Porter, 1985) | activités principales et de soutien ; le SI automatise, informe, transforme | F01 § 2 | notion de cours |
| Alignement stratégique | cohérence permanente et dynamique ; erreur de l'adéquation technique | F01 § 1 et § 8 ; ET-06 | notion de cours |

---

### 1.2 – La gouvernance du système d'information du réseau et son tableau de bord (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.a` « Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité » ; `1.2.e` « Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (note du responsable de la DSI, compte rendu du comité des franchisés, tableau de bord de la DSI), 1.1 (comité de direction, comité des franchisés, organigramme) et 1.7 (gouvernance du SI, COBIT 2019, tableau de bord du SI).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI définie (évaluer, orienter, surveiller ; parties prenantes ; distincte du management) ; instances associant le franchiseur et les franchisés, avec composition, fréquence et rôle | 0,5 |
| a-2 | Règles d'arbitrage des demandes : canal unique, grille de critères reliée à « Orbanelle 2031 », niveaux de décision, réponse motivée, test avant généralisation | 0,5 |
| a-3 | Place du comité des franchisés (avis préalable, représentation, pilotes, compte rendu) et critère de durabilité intégré à la grille | 0,5 |
| b-1 | Deux limites du tableau de bord actuel, tirées de l'annexe 1.3 C | 0,5 |
| b-2 | Quatre indicateurs complets (formule, source, fréquence, cible, axe), dont un environnemental, un social et un de gouvernance (1 pt pour quatre, 0,5 pour deux ou trois) | 1 |

**Réponse attendue**

*1.2 a) – Une gouvernance du SI partagée avec les franchisés*

La **gouvernance du système d'information** est l'ensemble des instances, des règles et des responsabilités par lesquelles la direction **évalue** les besoins, **oriente** les choix et **surveille** la performance et les risques du SI, en associant ses parties prenantes ; le **management** (la DSI) exécute ces choix (annexe 1.7 ; F02 § 2). COBIT 2019, référentiel de l'ISACA et non une norme, repose sur cette distinction (F02 § 1 et § 3). Chez ORBANELLE, les franchisés, qui utilisent les outils et paient la redevance informatique, n'ont aucune place dans les choix : 90 demandes reçues en 2027 par trois canaux sans grille, une caisse choisie sans eux, des écrans imposés par le marketing et éteints dans un tiers des magasins équipés, une redevance refusée par 12 franchisés. Le refus de la redevance est ici le **symptôme** d'une gouvernance qui ne rend pas compte de ses choix.

**Les instances** (0,5 pt ; F02 § 6) :

| Instance | Composition | Fréquence | Rôle |
|---|---|---|---|
| **Comité du numérique du réseau** (instance stratégique) | Mme VERNOUILLAC (présidente) ; vous-même (rapporteur) ; M. SALVARGUE, Mme MONTRIVEL, Mme ROUSTEAUX, M. CASTELMORE ; M. BERTHEVAL ; trois franchisés désignés par le comité des franchisés, dont M. GRESSOUD et un franchisé venu d'une autre enseigne | trimestrielle ; compte rendu au comité de direction et au comité des franchisés | relier le SI à « Orbanelle 2031 », valider les orientations et les projets qui touchent les magasins, arbitrer entre les demandes importantes, suivre le tableau de bord |
| **Comité des demandes** (instance d'arbitrage) | vous-même (président) ; M. BERTHEVAL ; un animateur de secteur ; un représentant du marketing ; un franchisé du comité des franchisés, à tour de rôle | mensuelle, à distance | examiner toutes les demandes enregistrées, appliquer la grille, accepter, reporter ou refuser, répondre à chaque demandeur |
| **Groupe des magasins pilotes** | franchisés volontaires (annexe 1.3 B), un par grand type de magasin (centre-ville, centre commercial, ancien et nouveau franchisé) | à chaque projet | tester un outil avant sa généralisation et en rendre compte au comité du numérique |

**Les règles d'arbitrage** (0,5 pt) :
1. **Un canal unique** : toute demande, qu'elle vienne d'un animateur, du marketing ou d'un franchisé, est enregistrée dans un registre ; les appels directs à la présidente ou au responsable de la DSI y sont renvoyés. Fin du traitement « selon la charge ».
2. **Une grille connue de tous** : contribution à un objectif d'« Orbanelle 2031 » ; bénéfice pour les magasins (temps gagné, ventes) ; nombre de magasins concernés ; risques (données, dépendance) ; charge de la DSI en ordre de grandeur ; critère de durabilité.
3. **Des niveaux de décision** : petites évolutions par la DSI ; demandes ordinaires par le comité des demandes ; projets qui touchent tous les magasins ou la redevance par le comité du numérique, après avis du comité des franchisés.
4. **Tester avant de généraliser** : tout nouvel outil des magasins passe par des magasins pilotes ; aucune généralisation sans leur retour.
5. **Une réponse motivée** à chaque demandeur et des décisions publiées aux franchisés, pour qu'ils sachent « qui décide, sur quels critères ».

**La place du comité des franchisés et le critère de durabilité** (0,5 pt) :
- Le comité des franchisés reste consultatif (il n'a aucun pouvoir de décision sur le SI) mais il est **entendu avant** : il rend un avis écrit sur chaque projet qui touche les magasins, désigne ses représentants au comité du numérique et au comité des demandes, propose les magasins pilotes et reçoit chaque trimestre le tableau de bord. C'est la réponse à M. GRESSOUD : « être entendus avant, pas après ».
- **Critère de durabilité**, intégré à la grille et non suivi à part : tout projet est évalué sur son impact environnemental, en privilégiant la réutilisation des équipements existants (terminaux, tablettes), la durée d'usage, l'extinction des équipements hors des heures d'ouverture et l'abandon des outils inutilisés (écrans éteints) ; il sert l'objectif 4 d'« Orbanelle 2031 ».

*1.2 b) – Le tableau de bord du SI du réseau*

**Deux limites du tableau de bord actuel** (0,5 pt ; F09 § 4.3) :
1. **Il est purement technique** (disponibilité, tickets, nombre de projets) : il dit si les outils fonctionnent, pas s'ils servent « Orbanelle 2031 » ni les magasins ; aucun indicateur environnemental, social ni de gouvernance (ET-18).
2. **Il ne s'adresse qu'au comité de direction** : il n'a jamais été présenté au comité des franchisés, alors que les franchisés utilisent les outils et les financent ; et la disponibilité de la caisse est mesurée par l'éditeur lui-même, non par ORBANELLE.

Admis aussi : aucune cible ni tendance (valeurs d'un seul mois) ; aucune mesure de la satisfaction des franchisés ni du traitement des demandes.

**Quatre indicateurs** (1 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des projets du SI touchant les magasins décidés après avis du comité des franchisés | projets touchant les magasins lancés après avis préalable du comité des franchisés / projets touchant les magasins lancés × 100 | registre des demandes et comptes rendus du comité du numérique du réseau | trimestrielle | 100 % dès le second semestre 2028 | gouvernance |
| Part des équipes des magasins formées aux outils communs | personnes des magasins formées à la caisse commune et à la commande en ligne / personnes des magasins qui utilisent ces outils × 100 | registre du centre de formation et listes des équipes transmises par les franchisés | trimestrielle | 90 % au moins à la fin du déploiement, puis pour chaque magasin ouvert | social |
| Part des terminaux de caisse réutilisés lors de la généralisation | terminaux existants conservés ou remis en état / terminaux recensés dans les magasins basculés × 100 | inventaire du déploiement tenu par la DSI et SERVALDÈNE Numérique | mensuelle pendant le déploiement, puis à chaque ouverture de magasin | au moins deux tiers (100 terminaux compatibles sur 150 recensés) | environnement |
| Taux de satisfaction des franchisés à l'égard des outils communs | franchisés satisfaits ou très satisfaits des outils communs / franchisés répondants × 100 | enquête auprès des 85 franchisés, présentée au comité des franchisés | semestrielle | 70 % au moins à la fin de 2029 | client |

Chaque indicateur répond à un constat : décisions prises sans les franchisés (gouvernance), équipes qui n'ont jamais utilisé la caisse commune (social), terminaux que la proposition de l'ESN remplacerait tous (environnement), outils « qu'on ne leur a pas demandés » (client). Le tableau de bord est présenté au comité du numérique et au comité des franchisés.

**Réponses tolérées**
- Deux instances au lieu de trois, si les franchisés siègent dans l'instance qui arbitre et si le comité des franchisés donne un avis préalable.
- Critère de durabilité social (outils utilisables au fournil, formation des équipes) à la place du critère environnemental, s'il est intégré à la grille.
- Indicateurs admis s'ils sont complets et reliés à un constat : délai moyen de décision sur les demandes (axe gouvernance) ; part des écrans d'affichage éteints hors des heures d'ouverture (axe environnement) ; part des magasins sur les outils communs (axe processus).
- Référence au modèle « évaluer, diriger, surveiller » de COBIT 2019 ou à une DSI « partenaire » des franchisés plutôt que « fournisseur », en principe.

**Erreurs fréquentes**
- *Gouvernance confondue avec l'organisation de la DSI* ou avec un modèle centralisé ou fédéral (F01 § 4 et § 8) ; *gouvernance confondue avec le management* (F02 § 8) — la question porte sur les instances et les règles.
- *Pouvoir de décision donné au comité des franchisés sans justification*, ou franchisés absents des instances (`JUR-G05` analyser les déséquilibres organisationnels et recommander de façon réaliste).
- *Indicateurs génériques, incomplets ou purement techniques* (ET-18 ; `JUR-A02` distinguer performance et qualité, justifier chaque choix) ; *indicateurs ESG isolés dans un axe sans lien avec les constats* (limite du programme 1.2).
- *Indicateurs de coût du SI ou de mesure de l'empreinte environnementale* — hors de la question.
- *Analyse juridique du contrat de franchise ou de la redevance* (`JUR-T07`) — non demandée.
- *COBIT 2019 présenté comme une norme ou un logiciel* (ET-01 ; `JUR-S06`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance et management du SI | évaluer, orienter, surveiller ; parties prenantes ; comitologie | F02 § 2 et § 6 | notion de cours |
| COBIT 2019 (ISACA) | référentiel de gouvernance et de management, en principe | `cobit_2019` / F02 § 3 | en vigueur [V] |
| Tableau de bord du SI intégrant l'ESG | cinq champs par indicateur ; indicateurs E, S, G intégrés | F09 § 4 ; F01 § 6 | notion de cours |

---

### 1.3 – Le processus de commande des magasins (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des SI : `1.3.f` « Analyse des processus métiers et rôle des architectures SI dans leur rationalisation » ; `1.3.c` « Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle ». Limites : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. » « En UE 8 du DCG : interopérabilité fonctionnelle et en UE 5 du DSCG : urbanisation stratégique et architecturale. »

**Annexes mobilisées** : annexes 1.4 (processus actuel, schéma des flux, chiffres de 2027), 1.1 (approvisionnement, système d'information) et 1.7 (processus métier, urbanisation et interopérabilité).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Processus métier défini ; trois dysfonctionnements du processus de commande, chacun avec son effet chiffré ou tiré de l'annexe (1 pt pour trois, 0,5 pour deux) | 1 |
| a-2 | Rôle de l'architecture dans la rationalisation : référentiel unique des articles, liens ventes-fournées-commande, échanges par une zone commune, suppression des ressaisies | 0,5 |
| b-1 | Interopérabilité définie (niveaux technique, sémantique, organisationnel) ; plateforme d'échange et référentiel commun des articles | 0,5 |
| b-2 | Règles de cohérence pour chaque partenaire (meuniers, cabinets comptables, magasins) et gouvernance des échanges | 0,5 |

**Réponse attendue**

*1.3 a) – Les dysfonctionnements du processus de commande*

Un **processus métier** est un enchaînement d'activités, réalisées par plusieurs acteurs, qui produit un résultat attendu par un client interne ou externe ; son analyse repère les ressaisies, les ruptures et les activités sans valeur (annexe 1.7). Le processus de commande va de l'estimation des besoins du magasin à la transmission des factures au cabinet comptable ; il fait intervenir le chef boulanger, le franchisé, le franchiseur (extranet), deux meuniers, 28 autres fournisseurs et 25 cabinets.

**Trois dysfonctionnements** (1 pt) :

| Dysfonctionnement | Constat (annexe 1.4) | Effet |
|---|---|---|
| **1. Une estimation des besoins coupée des ventes et de la production** | les besoins sont estimés de tête ou sur un tableur ; les ventes de la caisse et les fournées des fours ne sont pas utilisées ; 50 magasins ne remontent leurs ventes qu'une fois par mois | commandes approximatives : 900 ruptures signalées en 2027, surstocks possibles ; le magasin ne peut pas produire au plus près de la demande (objectif 3) |
| **2. Des circuits multiples et des codes différents** | farine commandée par l'extranet chez un meunier, par courriel ou téléphone chez l'autre ; 12 fournisseurs sur 30 dans l'extranet ; un même article porte trois codes ; les deux meuniers ne désignent pas les farines de la même façon | 1 800 livraisons erronées, soit 6 % des commandes ; 45 % des commandes hors de l'extranet, sans trace commune ; chaque nouveau fournisseur ou magasin demande du travail à la main |
| **3. Des ressaisies à chaque étape** | fichier rechargé par le meunier ; bon de livraison papier ressaisi dans le tableur des stocks ; bons de livraison rapprochés à la main des factures par chacun des 25 cabinets ; catalogue de l'extranet mis à jour à la main | environ 4 heures par semaine et par magasin, soit du temps pris à la fabrication et à la vente ; erreurs à chaque ressaisie ; aucun suivi de la commande à la facture |

**Le rôle de l'architecture du SI dans la rationalisation** (0,5 pt ; F03 § 1) : le processus ne se rationalise pas en remplaçant l'extranet par un outil plus récent, mais en organisant le SI pour que l'information soit saisie **une seule fois** et circule. Un **référentiel unique des articles** (un code et une désignation par article, rapprochés des codes de chaque fournisseur et de ceux des stocks des magasins) ; un lien entre la **caisse**, les **fours connectés** et la **commande**, pour proposer au magasin une commande calculée à partir de ses ventes et de ses fournées, qu'il valide ; des échanges qui passent par une **zone d'échange** commune plutôt que par des fichiers ou des courriels au cas par cas ; un seul outil de commande pour tous les fournisseurs référencés. L'architecture devient le moyen de supprimer les ressaisies et de relier les activités principales de la chaîne de valeur (question 1.1).

*1.3 b) – Une organisation interopérable des échanges*

L'**interopérabilité** est la capacité de systèmes et d'organisations différents à échanger des informations et à les utiliser : au niveau **technique** (les systèmes se connectent), **sémantique** (les données ont le même sens : la même farine porte le même code) et **organisationnel** (les acteurs s'accordent sur les règles, les délais et les responsabilités) (annexe 1.7 ; F03 § 3). Chez ORBANELLE, elle n'est assurée qu'au niveau technique, par fichiers, et pour un seul meunier : l'interopérabilité n'est pas seulement technique (ET-36).

**L'organisation proposée** (0,5 pt pour le principe, 0,5 pt pour les règles par partenaire) :

| Élément | Contenu | Organisations concernées |
|---|---|---|
| **Une plateforme d'échange du réseau**, à la place de l'extranet de 2012 | point de passage unique des commandes, des confirmations et des avis de livraison entre les magasins et tous les fournisseurs référencés ; elle reçoit les ventes de la caisse commune | magasins, franchiseur, fournisseurs |
| **Un référentiel commun des articles**, tenu par le franchiseur | un code et une désignation par article référencé, rapprochés une fois des codes de chaque fournisseur et de ceux des stocks des magasins ; mis à jour par le référencement, pas par chaque magasin | franchiseur, meuniers, magasins |
| **Les deux meuniers** | les Moulins de TERNAUVE et la Minoterie GERBAUDEL échangent avec la plateforme dans les mêmes conditions : même référentiel, confirmation de chaque commande, avis de livraison ; l'adhésion de la Minoterie GERBAUDEL est inscrite dans le référencement, avec un calendrier | meuniers |
| **Les cabinets comptables** | chaque franchisé autorise son cabinet à recevoir de la plateforme les réceptions validées de son magasin, rapprochables des factures sans ressaisie ; le franchiseur ne voit pas la comptabilité des franchisés | franchisés, 25 cabinets |
| **La gouvernance des échanges** | un responsable du référentiel au franchiseur ; des règles écrites (qui crée un article, délais de confirmation, traitement d'une erreur de livraison) ; un suivi des erreurs et des délais, revu avec les fournisseurs | franchiseur, fournisseurs, comité des franchisés |

La cohérence entre organisations repose ainsi sur un référentiel partagé, des règles communes et un point d'échange unique, et non sur l'achat d'un même logiciel par tous : chaque meunier et chaque cabinet garde son propre système.

**Réponses tolérées**
- Dysfonctionnements formulés autrement (absence de suivi de la commande à la livraison, dépendance à la mémoire du chef boulanger, catalogue tenu à la main) s'ils sont tirés de l'annexe et assortis d'un effet.
- Échanges entre la plateforme et les fournisseurs présentés comme des échanges de données informatisés (EDI) ou par des interfaces de programmation (API), en principe, sans détail technique.
- Cartographie simplifiée des flux cibles en schéma, si elle est lisible et commentée.

**Erreurs fréquentes**
- *Interopérabilité réduite à la connexion technique* ou au choix d'un logiciel commun imposé aux meuniers et aux cabinets (ET-36 ; ET-20).
- *Détail des formats, des normes d'échange ou des techniques de connexion* (`JUR-T07`) — hors programme.
- *Création d'une centrale d'achat ou d'un entrepôt*, ou analyse des relations commerciales avec les meuniers — non demandée et étrangère au cas.
- *Facturation électronique développée* — non demandée.
- *Analyse des invendus ou de la prévision des ventes* — relève d'un autre travail ; le lien ventes-commande suffit ici.
- *Dysfonctionnements sans effet ni appui sur l'annexe* (`JUR-T08` exploiter toutes les annexes).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Processus métier et cartographie des processus | ressaisies, ruptures, activités sans valeur | F03 § 2 | notion de cours |
| Urbanisation | référentiels uniques, zone d'échange, découplage | F03 § 1 ; ET-20 | notion de cours |
| Interopérabilité et cohérence inter-organisationnelle | niveaux technique, sémantique, organisationnel ; référentiels partagés | F03 § 3 ; ET-36 | notion de cours |

---

### 1.4 – La négociation avec SERVALDÈNE Numérique (3 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.d` « Méthodologie de négociation contractuelle et analyse des risques » ; `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ». Limites : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. » Les dimensions RSE des relations fournisseurs sont exclues.

**Annexes mobilisées** : annexes 1.5 (projet, prestataire, éditeur, proposition et points en suspens, notes de la DSI), 1.1 (système d'information, projet de généralisation) et 1.7 (négociation avec un prestataire, relation avec une ESN, RGPD).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Préparation : besoins et priorités hiérarchisés, rapport de forces lu dans l'annexe (dépendance mutuelle), équipe de négociation associant les franchisés, solution de repli | 0,5 |
| a-2 | Objectifs et marges : pour les points principaux, un objectif et une limite au-delà de laquelle ORBANELLE ne signe pas | 0,5 |
| a-3 | Concessions possibles sur trois points en suspens, justifiées et échangées contre une contrepartie | 0,5 |
| b-1 | Quatre risques opérationnels, financiers ou de dépendance, chacun appuyé sur un fait de l'annexe et assorti de sa sécurisation dans la relation (1,5 pt pour quatre, 1 pour trois, 0,5 pour deux) | 1,5 |

**Réponse attendue**

*1.4 a) – La démarche de négociation*

Négocier un contrat avec une ESN, c'est **préparer** (besoins, priorités, rapport de forces, solution de repli), **fixer pour chaque point un objectif et une limite**, **échanger des concessions** contre des contreparties, puis **rendre exigible par écrit** ce qui a été obtenu (annexe 1.7 ; F04 § 3 à § 5 pour les points négociés).

**La préparation** (0,5 pt) :
- **Hiérarchiser les besoins** : les franchisés jugeront le projet « sur la bascule de leur magasin et sur la caisse du dimanche matin » ; les points vitaux sont donc le niveau de service de la caisse et de l'assistance, la formation et le calendrier hors période des fêtes ; la reprise de l'historique, la réversibilité et le connecteur protègent l'avenir.
- **Lire le rapport de forces**, qui est équilibré : ORBANELLE représenterait 20 % de l'activité d'une ESN de 120 salariés, qui « a besoin de ce contrat » ; mais SERVALDÈNE Numérique est l'une des deux seules ESN partenaires d'OPALDIS Logiciels, et une ESN « étranglée » par des exigences excessives mettrait le projet en danger. L'objectif est un accord durable, pas une victoire.
- **Constituer l'équipe** : vous-même, M. BERTHEVAL, M. CASTELMORE pour les conditions financières, et un franchisé du comité des franchisés, pour faire entendre les contraintes des magasins et rendre l'accord crédible auprès d'eux.
- **Préparer une solution de repli** : la seconde ESN partenaire d'OPALDIS Logiciels, ou un déploiement plus lent conduit avec l'éditeur ; elle fixe le point au-delà duquel il vaut mieux ne pas signer.
- **Traiter l'éditeur à part** : la disponibilité de la caisse dépend d'OPALDIS Logiciels, qui ne s'engage pas envers l'ESN ; une partie de la négociation se joue avec l'éditeur, auprès duquel ORBANELLE est abonnée.

**Objectifs et marges** (0,5 pt) :

| Point | Objectif d'ORBANELLE | Limite (en deçà, pas de signature) |
|---|---|---|
| Niveau de service de la caisse (4) | 99,5 % de 6 h à 20 h, sept jours sur sept, mesurés par ORBANELLE | un engagement chiffré sur les heures d'ouverture, y compris le week-end, porté par l'ESN ou par l'éditeur ; jamais les seuls « meilleurs efforts » |
| Assistance (5) | de 6 h à 20 h, sept jours sur sept, par des techniciens qui connaissent les magasins | couverture de l'ouverture des magasins et du dimanche matin |
| Calendrier (1) | 12 mois | 18 mois au plus, aucune bascule de mi-novembre à mi-janvier, magasins ouverts en 2028 équipés dès leur ouverture |
| Réversibilité (7) et connecteur (8) | restitution des données et des paramétrages ; connecteur propriété d'ORBANELLE | données restituées dans un format exploitable ; droit d'utiliser et de faire maintenir le connecteur par un autre prestataire |
| Pénalités (6) | plafond de 10 % | plafond assez élevé pour inciter (au moins 5 %) et pénalités effectivement appliquées |

**Concessions possibles sur trois points** (0,5 pt ; chaque concession contre une contrepartie) :
1. **Calendrier** : accepter 15 à 18 mois et trois vagues, plutôt que 12, en échange d'une première vague dans des magasins pilotes volontaires, du respect de la période des fêtes et de l'équipement de chaque magasin ouvert en 2028 dès son ouverture. Justification : une première vague réussie convaincra M. TRESSALVE et les autres franchisés qui « attendent de voir » ; un calendrier trop serré pour une petite ESN augmente le risque d'échec.
2. **Formation** : accepter une demi-journée à distance pour les magasins déjà familiers de la caisse ou pour les compléments, en échange d'une journée sur place à la bascule dans chaque magasin qui découvre la caisse commune et de supports vidéo réutilisables par le centre de formation. Justification : la formation conditionne l'adoption, mais tous les magasins n'en ont pas le même besoin.
3. **Pénalités** : accepter un plafond intermédiaire (par exemple 5 %) en échange d'un engagement chiffré sur la disponibilité et l'assistance aux heures d'ouverture, mesuré par ORBANELLE, et de pénalités effectivement appliquées. Justification : un plafond de 10 % pèserait lourd sur une ESN de 120 salariés ; l'essentiel est un engagement mesurable.

Admises aussi : une concession sur la **reprise des données** (reprendre un an d'historique au lieu de deux, ou reprise par ORBANELLE à partir d'extractions fournies par l'ESN) ; une concession sur l'**assistance** (horaires étendus d'abord le week-end et à l'ouverture, centre d'appels toléré au premier niveau si les techniciens de l'ESN traitent le second niveau).

*1.4 b) – Quatre risques du futur contrat et leur sécurisation*

(1,5 pt ; F04 § 3 à § 6) :

| Risque | Nature | Fait de l'annexe 1.5 | Sécurisation dans la relation |
|---|---|---|---|
| **1. Une caisse indisponible aux heures de vente sans que personne ne s'engage** | opérationnel | « meilleurs efforts » ; caisse hébergée par l'éditeur, qui ne s'engage pas envers l'ESN ; 40 % des ventes le week-end | convention de niveau de service (SLA) sur les heures d'ouverture, sept jours sur sept, mesurée par ORBANELLE ; engagement obtenu de l'éditeur dans l'abonnement ou porté par l'ESN ; pénalités appliquées ; comité de pilotage mensuel avec l'ESN |
| **2. Un déploiement qui déraille** | opérationnel | 50 magasins en vagues ; formation minimale à distance ; reprise limitée aux articles ; équipes qui n'ont jamais utilisé la caisse | magasins pilotes et bilan avant chaque vague ; critères de bascule (formation faite, données reprises, terminaux testés) ; calendrier hors période des fêtes ; comité de projet hebdomadaire pendant les vagues |
| **3. Une dépendance à l'ESN et à l'éditeur** | dépendance | connecteur propriété de l'ESN ; réversibilité non prévue ; l'une des deux seules ESN partenaires d'OPALDIS Logiciels ; quatre versions imposées par an | connecteur propriété d'ORBANELLE ou cédé avec sa documentation ; plan de réversibilité testé ; garder à la DSI la compétence pour piloter le prestataire ; tests de non-régression du connecteur à chaque version d'OPALDIS Logiciels |
| **4. Des coûts qui dérivent** | financier | 150 terminaux à remplacer selon l'ESN, 100 réutilisables selon la DSI ; reprise de l'historique laissée « à la charge des franchisés » ; plafond de pénalités de 2 % | périmètre écrit (inventaire des terminaux, reprise incluse) ; prix des évolutions fixés à l'avance ; revue de la facturation au comité de pilotage ; réutilisation des terminaux compatibles |

Admis aussi : **la défaillance de l'ESN** (petite structure dont ORBANELLE ferait 20 % de l'activité : départ de compétences clés, difficulté passagère), sécurisée par la documentation, la réversibilité, la solution de repli auprès de l'autre partenaire et un suivi de la solidité de l'ESN ; **une assistance dégradée par la sous-traitance** (centre d'appels qui ne connaît pas les magasins), sécurisée par l'accord préalable d'ORBANELLE sur tout sous-traitant et des indicateurs de résolution au premier contact ; **la non-conformité dans le traitement des données des clients** de la commande en ligne et de la fidélité, protégées par le RGPD : l'ESN qui les traite pour le compte d'ORBANELLE agit sur ses instructions, ce que le contrat doit prévoir, en principe.

**Réponses tolérées**
- Démarche présentée en étapes (préparer, ouvrir, échanger, conclure, formaliser), si les objectifs, les limites et les concessions sont appliqués au cas.
- Limites exprimées autrement (« zone d'accord possible », « point de rupture »), si elles sont fixées pour les points principaux.
- Concessions portant sur d'autres points en suspens, si elles sont justifiées et échangées.
- Clause d'audit et gouvernance de la relation (comités stratégique, de pilotage et opérationnel) citées comme moyens de sécurisation.

**Erreurs fréquentes**
- *Négociation conduite comme un rapport de force à sens unique*, au risque de fragiliser une ESN dont ORBANELLE dépend (`JUR-T03` analyser et argumenter).
- *Analyse juridique du contrat* ou articles de loi (`JUR-T07`) — exclue du programme.
- *Organisation d'une consultation de prestataires* ou choix du type de contrat — non demandés.
- *SLA sans mesure ni pénalité, ou confondu avec un accord interne (OLA)* (ET-22).
- *Externalisation présentée comme un transfert de responsabilité* : ORBANELLE reste responsable de son SI et des données de ses clients (`JUR-A05`).
- *Chiffrage du projet ou analyse des coûts de la redevance* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Démarche de négociation | préparer, fixer un objectif et une limite, échanger des concessions, formaliser | notion de cours (annexe 1.7) | notion de cours |
| Risques de la relation avec une ESN | dépendance, dérive de qualité et de coûts, défaillance | F04 § 6 | notion de cours |
| SLA et pénalités | niveaux mesurables, mesure par le client, pénalités appliquées | F04 § 3 ; ET-22 | notion de cours |
| Réversibilité, propriété des développements, sous-traitance | clauses critiques, en principe | F04 § 4 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | données des clients protégées ; prestataire agissant sur instructions, en principe | `rgpd` | en vigueur depuis le 25/05/2018 [V] |

---

### 1.5 – Le partage des recettes et des savoir-faire (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du SI : `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums » ; `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.6 (constats de la directrice des produits et de la formation, témoignages), 1.2 (activités recettes et formation, attente de Mme BOUVRANDE) et 1.7 (gestion des connaissances).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des connaissances définie (connaissances tacites et explicites ; plus que la numérisation) ; premier outil intégré : la GED comme source unique des fiches techniques, avec ses liens | 0,5 |
| a-2 | Deux autres outils intégrés (vidéos, forum modéré, intranet ou wiki), chacun avec son contenu, ses utilisateurs, son accès depuis le magasin et ses liens | 0,5 |
| b-1 | Trois leviers d'appropriation, chacun en réponse à un constat ou à un témoignage (1 pt pour trois, 0,5 pour deux) | 1 |

**Réponse attendue**

*1.5 a) – Trois outils intégrés à l'environnement du SI*

La **gestion des connaissances** consiste à identifier, formaliser, organiser, diffuser, faire utiliser et tenir à jour les connaissances utiles à l'organisation : les **connaissances explicites** (les 350 fiches techniques, les vidéos) et les **connaissances tacites** (le savoir-faire du chef boulanger qui a « appris en regardant les anciens », les « trucs » des franchisés). Elle ne se réduit pas à la numérisation : des fiches en PDF existent déjà, mais 4 magasins sur 10 contrôlés utilisaient une version périmée du pain de tradition (annexe 1.7 ; F06 § 1 et § 2).

| Outil | Contenu | Utilisateurs | Accès depuis le magasin | Liens avec les autres applications |
|---|---|---|---|---|
| **1. La GED des recettes** (0,5 pt) | les 350 fiches techniques, une seule version en vigueur par fiche, avec son numéro de version, sa date et son valideur (le laboratoire) ; les anciennes versions retirées | laboratoire (rédaction, validation) ; franchisés et chefs boulangers (lecture) | consultation sur la tablette du fournil ou le téléphone, recherche par produit ; avis de mise à jour au lieu d'un fichier joint à un courriel | chaque article du référentiel commun (question 1.3) renvoie à sa fiche ; la fiche s'affiche depuis la caisse ou la tablette ; nouveaux produits publiés en même temps dans la GED, la caisse et l'application |
| **2. La vidéothèque du réseau** (0,5 pt avec l'outil 3) | les 120 vidéos de fabrication, rapatriées de la plateforme grand public dans un espace réservé au réseau, chacune rattachée à sa fiche technique ; courtes démonstrations filmées au fournil par des chefs boulangers | apprentis, nouveaux franchisés et boulangers ; centre de formation | accès réservé aux équipes du réseau, sur la tablette ou le téléphone, lancement par code ou recherche vocale pour des mains pleines de farine | liée à la fiche de la GED ; utilisée par le centre de formation dans la formation initiale de six semaines |
| **3. Le forum modéré des franchisés et des boulangers**, dans l'intranet refondu | questions et astuces par thème (viennoiserie, pains, organisation du fournil), réponses validées par le laboratoire ou un référent ; il remplace le groupe de messagerie non modéré pour les questions de métier | franchisés, chefs boulangers, animateurs de secteur, laboratoire | application mobile de l'intranet, avec un compte par personne et non un mot de passe partagé par magasin | une astuce validée devient une mise à jour de fiche dans la GED ; l'intranet devient le point d'entrée unique (GED, vidéos, forum, repères des nouveaux franchisés) |

Admis à la place de l'un des trois : un **wiki** des bonnes pratiques du magasin (organisation du fournil, mise en vitrine), alimenté par les franchisés et validé par les animateurs ; un **intranet refondu**, présenté comme outil à part entière (point d'entrée unique, repères des nouveaux franchisés : « où commander quoi, à qui poser une question »).

*1.5 b) – Trois leviers d'appropriation*

(1 pt ; F06 § 2.3) :

| Levier | Constat ou témoignage | Contenu |
|---|---|---|
| **1. Amener l'outil au fournil, sans le clavier** | boulangers sans ordinateur ; tablette dans 30 magasins seulement ; l'apprentie cherche la vidéo « les mains pleines de farine » ; intranet à 25 connexions par semaine | une tablette ou un écran au fournil dans chaque magasin, à l'occasion de la généralisation de la caisse, en réutilisant les équipements existants ; vidéos courtes et fiches lisibles en un coup d'œil ; tout accessible en deux gestes |
| **2. Faire capter le savoir-faire par d'autres que l'expert** | le chef boulanger veut « bien montrer » mais « écrire une fiche, ce n'est pas [son] métier » ; une bonne idée « reste dans son fournil » | le laboratoire ou l'animateur de secteur filme la démonstration et rédige la fiche ; l'auteur est cité ; binômes entre chefs expérimentés et apprentis ; les meilleures idées sont validées puis diffusées, avec le nom du magasin |
| **3. Partager sans déposséder** | franchisé qui ne veut pas mettre en ligne ses « trucs », qui le distinguent du magasin voisin ; trois réponses différentes dans le groupe de messagerie | distinguer ce qui est commun (les fiches validées, socle de l'enseigne) de ce qui reste au franchisé ; valoriser les contributions (reconnaissance au comité des franchisés, concours de la meilleure astuce de l'année) ; montrer d'abord des résultats rapides (une version unique de la fiche du pain de tradition) ; un réseau qui progresse sert la valeur de chaque magasin |

Admis aussi : l'**exemplarité** du siège et des animateurs de secteur, qui renvoient vers la GED et le forum plutôt que vers des fichiers joints ; l'**intégration au parcours des nouveaux franchisés et des apprentis** dès la formation initiale (attente de Mme BOUVRANDE) ; l'**animation** du forum par des référents reconnus.

**Réponses tolérées**
- Communauté de pratique des chefs boulangers, animée par le laboratoire, comme outil ou comme levier.
- Assistant de recherche dans les fiches, en principe, si les contenus restent validés par le laboratoire.
- Référence aux connaissances tacites et explicites pour justifier le rôle des vidéos et des binômes, sans développement d'un modèle.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la mise en ligne des PDF* dans une GED (ET-21 ; limite du programme).
- *Liste d'outils sans contenu, sans accès depuis le magasin ni lien avec les autres applications* (`JUR-T01` ; `JUR-T08`).
- *Leviers génériques* sans lien avec un boulanger sans ordinateur ou un franchisé réticent (`JUR-T03`).
- *Protection juridique des recettes ou du savoir-faire, ou clause du contrat de franchise* (`JUR-T07`) — non demandées ; *produits du marché nommés*.
- *Développement sur la formation des apprentis ou la gestion des compétences* — complémentaire mais distinct, non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Connaissances tacites et explicites | distinction appliquée au cas | F06 § 1 | notion de cours |
| Outils de gestion des connaissances | GED, intranet, wiki, forum, vidéos ; intégration au SI | F06 § 2.1 et § 3 ; ET-21 | notion de cours |
| Appropriation | intégration au travail, reconnaissance, temps, exemplarité, résultats rapides | F06 § 2.3 | notion de cours |
