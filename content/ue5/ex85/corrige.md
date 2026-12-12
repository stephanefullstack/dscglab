# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 85 — Dossier 1 (16 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 3.1, schéma directeur ; § 4, organisation de la DSI ; § 8, pièges), F02 gouvernance et référentiels (§ 6, comitologie), F03 architecture (§ 1, urbanisation ; § 2, cartographies ; § 5, informatique en nuage, responsabilité partagée et réversibilité ; § 7, pièges), F04 contrats (§ 3, niveaux de service ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 7, pièges), F05 projets (§ 3, cahier des charges), F06 connaissances (§ 1, tacite, explicite et SECI ; § 2.1, architecture fonctionnelle ; § 2.2, gouvernance ; § 6, pièges), F15 RGPD opérationnel (§ 5, sous-traitance), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La démarche du premier schéma directeur | `1.1.c` Méthodologies de planification stratégique du SI | 3 |
| 1.2 Le modèle organisationnel de la future DSI | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) | 3 |
| 1.3 La cartographie du système d'information et la plateforme de maquettes partagée | `1.3.b` Cartographie applicative et fonctionnelle des SI ; `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 3,5 |
| 1.4 La transmission des savoirs des ingénieurs seniors | `1.6.a` Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle ; `1.6.b` Architecture fonctionnelle des systèmes de knowledge management ; `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) | 3 |
| 1.5 Le cahier des charges de « Mémoire des ouvrages » et la relation avec BRÉMANTIS Services | `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique ; `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD ; `1.4.e` Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) | 3,5 |
| **Dossier 1 – Planifier le système d'information, l'organiser et préserver les savoirs de l'entreprise** |  | **16** |

Répartition indicative : connaissances (planification stratégique et schéma directeur, modèles organisationnels de la DSI, cartographies fonctionnelle et applicative, connaissances tacites et explicites, plan d'un cahier des charges) environ 3,5 points (items 1.1-1, 1.2-1, 1.3 a-1, 1.4 a-1 et 1.5 a-1, pour la part de définition qu'ils contiennent) ; analyse des annexes et recommandations environ 12,5 points, soit près de 80 %. Durée conseillée : 16 points × 4,5 minutes = 72 minutes, soit 1 h 12.

Aucun droit des sociétés ni des coopératives n'est attendu : les rôles de l'assemblée générale des associés, du conseil d'administration et de la présidente-directrice générale sont des faits donnés par l'énoncé et ne s'analysent pas juridiquement. Aucun droit du travail, aucun droit de la propriété des maquettes et des plans, aucune règle comptable et aucun chiffrage ne sont attendus.

---

### 1.1 – La démarche du premier schéma directeur (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (demande du conseil d'administration, note de la présidente-directrice générale, témoignages), 1.1 (instances, informatique, plan « ARCAVÈNE 2032 ») et 1.6 (planification stratégique du système d'information).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Planification stratégique du SI et schéma directeur définis (orientations, cible et projets prioritaires sur plusieurs années, à partir de la stratégie ; distinct d'un plan de projet et d'un catalogue d'achats) et reliés à la situation d'ARCAVÈNE | 0,5 |
| 2 | Étapes de la démarche, de cinq à sept, avec ce que chacune produit (cadrage, diagnostic, besoins et orientations, cible et scénarios, plan d'actions, validation, suivi et révision) | 1 |
| 3 | Acteurs associés à chaque étape : comité de direction (pilote et arbitre), conseil d'administration (choix structurants présentés avant décision, validation, revue annuelle), agences (directeurs, référents, informaticiens d'agence), associés (consultation et information) | 1 |
| 4 | Horizon 2029-2032 justifié (demande du conseil, échéance d'« ARCAVÈNE 2032 ») et révision annuelle (moment, contenu) ; révision anticipée sur événement valorisée | 0,5 |

**Réponse attendue**

La **planification stratégique du système d'information** est la démarche par laquelle une organisation fixe, pour plusieurs années, les orientations de son système d'information, la cible visée (applications, organisation, infrastructures) et ses projets prioritaires, à partir de sa propre stratégie. Le **schéma directeur** en est le document de référence : il planifie l'évolution du système d'information sur trois à cinq ans à partir d'un diagnostic, il est validé par la direction et révisé périodiquement (annexe 1.6 ; F01 § 3.1). Il ne se confond ni avec le plan d'un projet (ET-07), ni avec le « catalogue d'achats » que refuse l'administrateur élu. ARCAVÈNE n'en a jamais eu : les agences décident seules (environ 450 k€, soit 15 % des dépenses du système d'information en 2027), trois outils de suivi de chantier coexistent, les associés veulent être consultés. Ce premier schéma directeur doit donc aussi installer une **manière de décider** commune au siège et aux agences (0,5 pt).

**La démarche proposée** (étapes : 1 pt ; acteurs : 1 pt) :

| Étape (calendrier indicatif) | Ce qu'elle produit | Acteurs associés |
|---|---|---|
| **1. Cadrage** (mai-juin 2028) | lettre de mission (périmètre : siège et neuf agences ; horizon ; calendrier jusqu'à décembre 2028) ; comité de pilotage du schéma directeur ; règles de consultation des agences et des associés | la présidente-directrice générale, commanditaire ; le **comité de direction**, comité de pilotage, élargi à deux directeurs d'agence, dont l'un des deux opposés à une DSI centrale ; la DSI, qui conduit la démarche ; le **conseil d'administration**, informé du calendrier |
| **2. Diagnostic de l'existant** (juin-juillet) | cartographie du système d'information (question 1.3) ; inventaire des achats et des abonnements des agences et de leurs contrats ; dépenses (3 M€, dont près de la moitié en licences de calcul et de maquette) ; organisation de l'informatique (12 informaticiens, 9 référents) ; satisfaction des utilisateurs ; risques | la DSI ; les **agences** : entretiens avec les directeurs d'agence, inventaires menés avec les référents et les informaticiens d'agence ; la directrice administrative et financière (abonnements découverts « à la réception des factures ») |
| **3. Besoins et orientations** (septembre) | besoins du système d'information déduits des quatre objectifs d'« ARCAVÈNE 2032 », par métier (conception, inspection et diagnostic, bâtiments) et par agence ; orientations retenues | ateliers animés par la DSI avec la directrice technique, le directeur des agences et des ingénieurs des agences ; **associés** consultés (questionnaire ouvert à tous, réunions dans les agences) ; le comité de direction arbitre les orientations |
| **4. Cible et scénarios** (octobre) | organisation cible (question 1.2), architecture et hébergement cibles ; scénarios pour les choix qui engagent l'entreprise pour des années (abandon des serveurs des agences, passage au nuage, plateforme de maquettes), avec leurs avantages, leurs risques et un ordre de grandeur de coût | la DSI construit les scénarios ; le comité de direction propose ; ces choix structurants sont **présentés au conseil d'administration avant décision**, comme il le demande, et expliqués aux associés |
| **5. Plan d'actions** (novembre) | portefeuille de projets 2029-2032 priorisé selon leur contribution à « ARCAVÈNE 2032 », leur risque, leur coût en ordre de grandeur et leurs dépendances ; jalons ; moyens ; indicateurs de suivi | le comité de direction arbitre ; la directrice administrative et financière ; les directeurs d'agence pour le calendrier de déploiement dans les agences |
| **6. Validation et communication** (décembre) | schéma directeur 2029-2032 validé ; présentation aux salariés et aux associés | le **conseil d'administration** valide ; la présidente-directrice générale présente le plan aux associés, dans les agences ; les référents relaient |
| **7. Suivi et révision** (à partir de 2029) | revue semestrielle de l'avancement ; révision annuelle du portefeuille | le comité de direction suit ; le conseil d'administration reçoit chaque année la revue et valide la révision |

Associer les **agences** dès le diagnostic et les ateliers répond aux deux directeurs d'agence qui craignent un siège qui « ne connaît ni nos clients ni nos chantiers » ; associer les **associés** répond à leur demande d'être consultés sur les choix qui engagent l'entreprise ; le **conseil d'administration** reste l'instance qui valide le plan et reçoit les choix structurants avant décision.

**Horizon et révision** (0,5 pt) : l'horizon est **2029-2032**, soit quatre ans, comme le demande le conseil d'administration ; il coïncide avec l'échéance d'« ARCAVÈNE 2032 », ce qui relie chaque projet à un objectif du plan, et reste dans l'horizon usuel de trois à cinq ans. Le schéma directeur est **révisé chaque année**, à l'automne, avant les budgets de l'année suivante : bilan des projets, mise à jour du portefeuille, décision du conseil. Il est révisé sans attendre si un événement le justifie : révision d'« ARCAVÈNE 2032 », départs plus rapides que prévu, rupture technologique dans les outils de calcul, nouvelle attente des maîtres d'ouvrage. Le plan est ainsi « glissant » : « un plan sur quatre ans, que nous pourrons revoir chaque année ».

**Réponses tolérées**
- Démarche en cinq ou six étapes, si le diagnostic, les orientations, la cible, le plan d'actions, la validation et la révision y figurent.
- Comité de pilotage dédié au schéma directeur, distinct du comité de direction, s'il réunit la direction, des directeurs d'agence et la DSI.
- Référence au modèle d'alignement stratégique (Henderson et Venkatraman, 1993) pour relier les orientations aux objectifs du plan, si elle ne remplace pas la démarche.
- Présentation du schéma directeur à l'assemblée générale des associés suivante, comme fait d'information, sans analyse de ses pouvoirs.

**Erreurs fréquentes**
- *Schéma directeur confondu avec un plan de projet ou une liste d'achats* (ET-07 ; `JUR-G08`).
- *Démarche purement technique, sans acteurs ni consultation des agences et des associés* (`JUR-G02` ; `JUR-T08` : témoignages ignorés).
- *Contenu du schéma directeur développé (axes, projets, budget)* — non demandé (`JUR-T07`).
- *Analyse juridique des pouvoirs de l'assemblée générale ou du conseil d'administration, droit des coopératives* — non demandée.
- *Horizon d'un an, ou plan figé sans révision*.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Planification stratégique du SI, schéma directeur | démarche, horizon de trois à cinq ans, révision ; erreur du plan de projet | F01 § 3.1 et § 8 ; ET-07 | notion de cours |
| Comitologie | comité de pilotage, arbitrage du portefeuille | F02 § 6 | notion de cours |

---

### 1.2 – Le modèle organisationnel de la future DSI (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) ».

**Annexes mobilisées** : annexes 1.2 (note de la présidente-directrice générale, témoignages), 1.1 (agences, informatique, dépenses du système d'information) et 1.6 (modèles organisationnels de la DSI).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Quatre modèles présentés (principe, une force, une limite), sans les réduire à un organigramme | 1 |
| 2 | Comparaison appliquée à ARCAVÈNE selon des critères tirés de l'annexe 1.2 (cohérence et achats, réactivité des agences, essais d'outils de calcul, stabilité du socle) | 0,5 |
| 3 | Recommandation justifiée : modèle fédéral avec une part bimodale (ou réponse argumentée équivalente), qui répond à la crainte de perte de réactivité | 0,5 |
| 4 | Place des quatre informaticiens d'agence : rattachement à la DSI, proximité couvrant les neuf agences, lien avec les directeurs d'agence | 0,5 |
| 5 | Place des référents informatiques : mission définie, temps prévu et reconnu, rôle de relais métier distinct du dépannage | 0,5 |

**Réponse attendue**

Un **modèle organisationnel de la DSI** répartit les décisions (choix des outils, achats, architecture), les responsabilités et les ressources informatiques entre le centre et les entités ; il ne se réduit pas à un organigramme (annexe 1.6 ; F01 § 4).

**Les quatre modèles** (1 pt) :

| Modèle | Principe | Force | Limite | Chez ARCAVÈNE |
|---|---|---|---|---|
| **Centralisé** | une DSI unique, au siège, décide et opère pour toute l'entreprise | cohérence, économies d'échelle (licences négociées une fois), sécurité homogène | éloignement des métiers, lenteur | supprimerait les doublons et les achats hors cadre, mais confirmerait la crainte des agences n° 4 et n° 7 (« on perdra notre réactivité ») et ralentirait les essais d'outils de calcul |
| **Décentralisé** | chaque entité gère sa propre informatique | proximité, réactivité | doublons, hétérogénéité, sécurité inégale, coûts | c'est la situation de fait : trois outils de suivi de chantier, environ 450 k€ engagés sans avis du siège, des abonnements découverts à la facture, cinq agences sans informaticien |
| **Fédéral** | une DSI centrale porte la gouvernance, l'architecture, les infrastructures, les applications et les contrats communs ; des relais de proximité traitent les besoins des entités | équilibre entre cohérence et proximité | coordination à organiser, rôles à clarifier | répond à la demande de la présidente-directrice générale : une DSI commune qui garde la réactivité des agences |
| **Bimodal** | deux modes dans la même DSI : un mode stable et sûr pour le socle, un mode exploratoire, rapide et itératif, pour l'innovation | innover sans fragiliser le socle | DSI « à deux vitesses », tensions entre équipes | répond au besoin de la directrice technique : essayer un logiciel de calcul « en quelques semaines » sans « mettre en danger GESTARC ni la facturation » |

**La comparaison** (0,5 pt) :

| Critère tiré de l'annexe 1.2 | Centralisé | Décentralisé | Fédéral | Bimodal |
|---|---|---|---|---|
| Cohérence des choix et maîtrise des achats (doublons, 450 k€ hors cadre) | + | − | + | sans effet propre |
| Réactivité et proximité des neuf agences | − | + | + | sans effet propre |
| Essais rapides d'outils de calcul | − | + mais dispersés | à organiser | + |
| Stabilité de GESTARC, de la facturation, de la paie et de la messagerie | + | − | + | + |

Aucun modèle ne répond seul à la situation : le modèle fédéral concilie cohérence et proximité ; la logique bimodale répond au besoin d'innovation sur le calcul.

**La recommandation : une DSI fédérale, avec une part bimodale** (0,5 pt) :
- **Au centre**, la DSI, rattachée à la présidente-directrice générale, porte le schéma directeur, l'architecture et le choix des applications communes, les achats et les contrats informatiques (aucun abonnement sans son avis, un catalogue d'outils validés), les infrastructures, GESTARC, la sécurité et la négociation des licences de calcul et de maquette pour toute l'entreprise.
- **Le mode stable** couvre GESTARC, la facturation, la comptabilité, la paie, la messagerie et les serveurs : changements planifiés et testés, continuité.
- **Le mode exploratoire** est une cellule d'essais des outils de calcul, conduite par la DSI avec la directrice technique : un environnement d'essai séparé du socle, des ingénieurs volontaires, un essai sur quelques affaires pendant quelques semaines, puis une décision (généraliser l'outil, qui passe alors dans le mode stable, prolonger l'essai ou l'abandonner).
- **La réactivité des agences** est préservée : outils du catalogue obtenus en quelques jours, demandes locales traitées par l'informaticien de proximité, délai de réponse annoncé aux demandes nouvelles, directeurs d'agence représentés là où les demandes sont arbitrées. C'est la réponse à M. TRÉMOLAN et à Mme BERVANCHE.

**La place des quatre informaticiens d'agence** (0,5 pt) : ils sont rattachés à la **DSI**, et non plus aux directeurs d'agence, tout en restant en agence ; chacun devient l'informaticien de proximité d'un groupe de deux ou trois agences, de sorte que les neuf agences sont couvertes, y compris les cinq qui n'ont personne aujourd'hui. Ils gardent un lien fonctionnel avec les directeurs d'agence (priorités locales, point régulier), participent aux projets communs et aux déploiements, et connaissent la feuille de route du siège, que l'informaticien de l'agence n° 3 n'a « jamais vue ».

**La place des référents informatiques** (0,5 pt) : ils deviennent les **correspondants métier** de la DSI dans chaque agence, avec une mission écrite : faire remonter et préciser les besoins, aider leurs collègues sur les usages, participer aux essais d'outils et relayer les décisions. Le dépannage technique revient aux informaticiens de proximité et au support du siège. Leur temps (environ une demi-journée par semaine) est **prévu dans la charge de l'agence et reconnu**, par exemple sur une affaire interne de GESTARC, pour que les affaires de Mme MAZURAC ne paient plus ce travail invisible. La DSI anime leur réseau (réunion mensuelle à distance) et les associe à la démarche du schéma directeur.

**Réponses tolérées**
- Modèle fédéral sans part bimodale, si le besoin d'essais rapides est traité autrement (procédure accélérée d'essai, environnement d'essai).
- Regroupement des quatre informaticiens d'agence en deux pôles régionaux, s'il couvre les neuf agences.
- Mention de l'externalisation de certaines infrastructures comme complément, si elle ne remplace pas la recommandation.

**Erreurs fréquentes**
- *Modèle organisationnel réduit à un organigramme*, sans répartition des décisions (`JUR-G05`).
- *Fédéral confondu avec décentralisé ; bimodal confondu avec un mélange d'interne et d'externe* (F01 § 8).
- *Centralisation recommandée sans répondre à la crainte de perte de réactivité* (`JUR-T08` : témoignages ignorés).
- *Développement sur les recrutements, la formation ou la rémunération des référents, ou sur le droit du travail* — non demandé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles organisationnels de la DSI | centralisé, décentralisé, fédéral, bimodal : forces, limites | F01 § 4 et § 8 | notion de cours |
| Relations entre la DSI et les entités | correspondants métier, relais de proximité | F01 § 4 | notion de cours |

---

### 1.3 – La cartographie du système d'information et la plateforme de maquettes partagée (3,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des SI : `1.3.b` « Cartographie applicative et fonctionnelle des SI » ; `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.3 (processus, inventaire des applications, note sur MAQUÉLIS Partage), 1.1 (système d'information, plan « ARCAVÈNE 2032 ») et 1.6 (cartographies, application en nuage, RGPD).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cartographies fonctionnelle et applicative distinguées (fonctions regroupées en domaines indépendamment des logiciels ; applications et échanges), sans confusion avec un schéma de serveurs ou de réseau | 0,5 |
| a-2 | Cartographie construite : six à huit domaines, applications rattachées, doublons et ruptures signalés | 1 |
| a-3 | Trois constats tirés de la cartographie et reliés au cas | 0,5 |
| b-1 | Deux impacts organisationnels | 0,5 |
| b-2 | Deux impacts juridiques, au niveau des enjeux (confidentialité envers les clients, responsabilités et accès des tiers, contrat type, données personnelles des comptes) | 0,5 |
| b-3 | Deux impacts comptables, au niveau des enjeux (abonnement au lieu de licences acquises, licences récentes abandonnées, coût sur plusieurs années) | 0,5 |

**Réponse attendue**

*1.3 a) – La cartographie fonctionnelle et applicative*

La **cartographie fonctionnelle** regroupe les fonctions du système d'information en domaines et sous-domaines, indépendamment des logiciels : elle dit ce que le système d'information doit faire. La **cartographie applicative** représente les applications, les domaines qu'elles servent et leurs échanges (nature, sens) : elle dit ce qui le fait. Leur superposition fait apparaître les doublons, les ressaisies, les applications isolées et les fonctions non couvertes ; aucune des deux ne décrit les serveurs ni le réseau (annexe 1.6 ; F03 § 1 et § 2) (0,5 pt).

**La cartographie** (1 pt ; numéros de l'inventaire de l'annexe 1.3 entre parenthèses) :

| Domaine | Fonctions | Applications | Doublons et ruptures |
|---|---|---|---|
| **1. Relation client et offres** (répondre à un client) | fichier des clients ; chiffrage et rédaction des offres ; références | CLIENVÈLE (1), agences n° 1, 2 et 5 ; tableurs de chiffrage (2), un modèle par agence ; base des références (3) | neuf modèles de chiffrage ; fichier des clients limité à trois agences ; heures de l'offre ressaisies dans GESTARC |
| **2. Conception** (concevoir) | calcul des structures ; maquette ; plans ; notes de calcul ; détails types | STRATÈNE (4), OSSAVÈRE (5), TALUVIA (6) ; MAQUÉLIS (7) ; TRACÉVO (8) ; feuilles de calcul maison (9) ; bibliothèque de détails types (10) | environ 200 feuilles de calcul en versions différentes ; détails types réservés à trois agences ; échanges par fichiers |
| **3. Suivi des travaux** (concevoir) | comptes rendus, réserves, photos de chantier | PILOTRAVÉE (11), agences n° 1 et 3 ; CHANTÉLIA (12), agence n° 6 ; tableur (13), six agences | **doublon : trois outils pour une même fonction** |
| **4. Inspection et diagnostic** (inspecter et diagnostiquer) | visite et rapport d'inspection ; rapport de diagnostic ; photos ; mesures | OUVRASCOPE (14) ; RAPTÉO (15), quatre agences ; SYNTHÉRA (16), cinq agences ; photothèque (17) ; MESURÈVE (18) | **doublon : deux outils de rédaction des rapports de diagnostic** ; photos copiées à la main |
| **5. Gestion des affaires et facturation** (facturer) | temps, budgets d'heures, facturation | GESTARC (19) ; tableurs de suivi des heures (20) | **doublon partiel** : tableurs recopiés depuis GESTARC |
| **6. Gestion** (soutien) | comptabilité ; paie | logiciel de comptabilité (21) ; logiciel de paie (22) | seul flux automatique : GESTARC vers la comptabilité |
| **7. Documents et collaboration** (soutien) | conservation et partage des documents ; communication ; échanges avec les clients ; capitalisation | serveurs de fichiers (23) ; messagerie et bureautique (24) ; service gratuit d'envoi (25) ; intranet (26) ; wiki de l'agence n° 3 (27) | dix serveurs sans lien et sans gestion électronique des documents ; envoi de fichiers sans contrat ; wiki abandonné |
| **8. Pilotage** (soutien) | tableaux de bord des agences | tableaux de bord d'agence (28) | chiffres recopiés depuis GESTARC |

Échanges principaux : STRATÈNE vers MAQUÉLIS par fichier, puis MAQUÉLIS vers TRACÉVO ; MAQUÉLIS vers les clients par le service gratuit d'envoi ; tableurs de chiffrage vers GESTARC par ressaisie ; GESTARC vers la comptabilité ; GESTARC vers les tableurs d'heures et les tableaux de bord par recopie ; OUVRASCOPE vers les serveurs de fichiers. La plupart des autres applications n'échangent rien.

**Trois constats** (0,5 pt) :
1. **Une même fonction est couverte plusieurs fois.** Trois outils de suivi de chantier, deux outils de rédaction des rapports de diagnostic, neuf modèles de chiffrage, environ 200 feuilles de calcul en versions différentes, des tableurs d'heures parallèles à GESTARC : autant de contrats, de formations et de pratiques que l'on ne peut comparer (M. DORSANGE). C'est la trace de décisions prises agence par agence.
2. **Les applications sont isolées et reliées par des ressaisies.** Les échanges passent par des fichiers, des ressaisies ou des recopies (offres, heures, photos, tableaux de bord) : risque d'erreurs et temps perdu, comme le coffrage préparé sur une version périmée de la maquette.
3. **Les documents n'ont aucun socle commun.** Dix serveurs non reliés, aucune gestion électronique des documents, un wiki abandonné, un service d'envoi de fichiers utilisé sans contrat : personne ne voit l'histoire d'un ouvrage d'une agence à l'autre. Ce constat freine les objectifs 1 (transmettre les savoirs) et 3 (suivi numérique des ouvrages) d'« ARCAVÈNE 2032 » et justifie les projets « Mémoire des ouvrages » et MAQUÉLIS Partage.

*1.3 b) – Les impacts de MAQUÉLIS Partage*

**Impacts organisationnels** (0,5 pt) :
- **Un travail commun entre agences sur une même maquette** : il faut des règles de coordination (qui modifie quelle partie, un gestionnaire de la maquette par affaire, distinction entre version de travail et version publiée), au lieu des copies échangées entre agences.
- **Une relation transformée avec les maîtres d'ouvrage et les entreprises de travaux** : ils consultent et annotent la maquette ; une version de référence unique évite l'erreur du coffrage, mais des étapes de publication validées par ARCAVÈNE sont nécessaires (crainte du projeteur de l'agence n° 5) ; les revues de maquette deviennent partagées. La plateforme sert l'objectif 3 d'« ARCAVÈNE 2032 ».
- **Une activité nouvelle de gestion des accès des tiers** : création, droits par affaire et retrait des comptes des clients et des entreprises, à confier à la DSI et aux chefs de projet ; fin du service gratuit d'envoi de fichiers.
- **Une dépendance au réseau** sur les chantiers, où il est « souvent faible », et un accompagnement des projeteurs et des ingénieurs dans leurs nouvelles pratiques.

**Impacts juridiques, au niveau des enjeux** (0,5 pt) :
- **La confidentialité envers les clients** : les maquettes et les plans des ouvrages seraient hébergés par CIRRANTE, un tiers choisi par l'éditeur, alors que plusieurs gestionnaires de réseaux interdisent toute communication de leurs plans à un tiers sans leur accord : obtenir cet accord, ou exclure leurs affaires de la plateforme, et exiger des engagements de confidentialité.
- **Les responsabilités** : en nuage, ARCAVÈNE reste responsable de ses données, des accès qu'elle accorde et de leurs usages (F03 § 5.2) ; elle doit savoir qui répond d'une indisponibilité, d'une fuite ou de la modification d'une maquette par un tiers. Le contrat type limite la responsabilité de l'éditeur et ne dit rien du sort des maquettes en fin d'abonnement : niveaux de service et réversibilité sont à négocier (F03 § 5.3).
- **Les accès des tiers** : conditions d'utilisation acceptées par chaque client et chaque entreprise de travaux, traçabilité des consultations et des téléchargements.
- **Les comptes des utilisateurs**, salariés et tiers, sont des données personnelles : le RGPD s'applique, en principe ; l'éditeur et son hébergeur traitent ces données pour le compte d'ARCAVÈNE et sur ses instructions (annexe 1.6).

**Impacts comptables, au niveau des enjeux** (0,5 pt) :
- **Des licences acquises à un abonnement** : la dépense ponctuelle et importante d'achat de licences, utilisées plusieurs années, devient une charge annuelle récurrente, due tant que la plateforme est utilisée ; elle est plus régulière et prévisible, mais permanente, « même les années creuses » (Mme MONTRABEL).
- **Des licences récentes abandonnées** : les 90 licences achetées entre 2019 et 2024 cesseraient d'être utilisées, certaines bien avant la fin de leur durée d'usage prévue ; la conséquence est à examiner avec la directrice administrative et financière, sans règle comptable à ce stade.
- **Un coût à apprécier sur plusieurs années** : le coût annuel annoncé, « voisin » des dépenses actuelles, doit être comparé sur la durée, coûts indirects compris (formation, gestion des accès, sortie de la plateforme), avant décision ; le coût de la plateforme peut aussi être suivi par affaire, voire intégré à l'offre de suivi numérique faite aux maîtres d'ouvrage.

**Réponses tolérées**
- Cartographie sous forme de schéma (blocs par domaine, flèches légendées pour les échanges), si elle est lisible et légendée.
- Découpage en zones et quartiers au sens de l'urbanisation (F03 § 1), avec d'autres regroupements, s'ils couvrent les quatre processus et les activités de soutien.
- Constat sur l'hébergement hétérogène (abonnements souscrits par les agences, contrats inconnus) ou sur la concentration des dépenses dans les licences de calcul et de maquette, à la place de l'un des trois.
- Vocabulaire des dépenses d'investissement et de fonctionnement pour les impacts comptables, sans règle comptable.

**Erreurs fréquentes**
- *Cartographie applicative confondue avec un schéma de serveurs ou de réseau* ; urbanisation réduite à la technique (ET-20 ; `JUR-G07`).
- *Inventaire recopié sans regroupement par domaine ni repérage des doublons* (`JUR-T03` analyser, ne pas décrire).
- *Impacts seulement techniques, ou « en nuage, la responsabilité est celle de l'éditeur »* (`JUR-G11` ; F03 § 7).
- *Règle comptable, propriété des maquettes ou responsabilité des constructeurs développées* — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cartographies fonctionnelle et applicative | domaines, applications, échanges, doublons | F03 § 1 et § 2 ; ET-20 | notion de cours |
| Informatique en nuage | responsabilité partagée, réversibilité, dépendance | F03 § 5 | notion de cours |
| RGPD | données personnelles des comptes ; prestataire agissant sur instructions | `rgpd` ; F15 § 5 | en vigueur depuis le 25/05/2018 |

---

### 1.4 – La transmission des savoirs des ingénieurs seniors (3 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du SI : `1.6.a` « Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle » ; `1.6.b` « Architecture fonctionnelle des systèmes de knowledge management » ; `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.4 (départs par domaine, constats, témoignages), 1.5 (besoins exprimés, données techniques), 1.1 (effectif, ingénieurs seniors, système d'information) et 1.6 (gestion des connaissances).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Connaissances tacites et explicites distinguées et appliquées au cas ; savoirs prioritaires choisis et justifiés par le tableau des départs | 0,5 |
| a-2 | Modes de transmission adaptés (compagnonnage, explicitation, capitalisation, apprentissage par l'usage), reliés aux témoignages | 0,5 |
| b-1 | Fonctions de l'architecture (identifier, capter et formaliser, organiser, rechercher et diffuser, utiliser sur le terrain, mettre à jour) | 0,5 |
| b-2 | Outils servant chaque fonction (GED, wiki, moteur de recherche, forum, annuaire des expertises, accès sur tablette et hors connexion), dont l'IA générative de recherche, présentée comme une fonction d'accès sous validation | 0,5 |
| c-1 | Quatre rôles et leurs responsabilités, dont la validation et la mise à jour des contenus | 0,5 |
| c-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*1.4 a) – La stratégie de gestion des connaissances*

Une **connaissance tacite** est un savoir-faire incorporé dans une personne, difficile à formaliser : la « lecture des fissures » d'un pont en maçonnerie, le choix d'une réparation selon l'âge et l'état de l'ouvrage, les « quarante ans de ponts en maçonnerie » de M. VALCOMBE. Une **connaissance explicite** est formalisée et transmissible : notes de calcul, rapports, plans (annexe 1.6 ; F06 § 1). ARCAVÈNE cumule deux difficultés : le tacite n'est pas formalisé, et l'explicite est introuvable (1,2 million de fichiers sur dix serveurs ; le dossier de Mme TERNIVAL perdu, environ 300 heures pour refaire un diagnostic).

**Les savoirs à préserver en priorité** (0,5 pt avec la distinction) : la **réparation et le renforcement des ouvrages anciens** (14 seniors partent, 3 ingénieurs expérimentés restent) et les **pathologies du béton et des maçonneries** (12 partent, 4 restent). Dans ces deux domaines, le savoir risque de disparaître ; il est en grande partie tacite ; il soutient l'inspection et le diagnostic, 30 % du chiffre d'affaires. Viennent ensuite les **retours d'expérience des chantiers**, aujourd'hui seulement oraux. La conception de ponts neufs (18 départs, 40 ingénieurs expérimentés restants) et les structures de bâtiments (10 et 25) sont moins exposées : le travail courant suffit en grande partie à transmettre. Le calendrier des départs fixe l'ordre : M. VALCOMBE en 2029, Mme MARSANNE en 2030. Une cartographie des connaissances critiques (savoir, détenteur, date de départ, degré de formalisation, successeur) sert de point de départ.

**Les modes de transmission** (0,5 pt), lus avec le modèle SECI de Nonaka et Takeuchi (1995 ; F06 § 1) :
- **Socialisation** (du tacite au tacite) : binômes d'un senior et d'un jeune ingénieur en inspection et en diagnostic, comme le demande M. VALCOMBE ; un successeur désigné pour chaque expertise critique.
- **Externalisation** (du tacite à l'explicite) : entretiens d'explicitation conduits par un jeune ingénieur qui rédige, puisque les seniors ne veulent pas écrire des « classeurs » ; fiches de retour d'expérience qui disent « pourquoi on a choisi telle réparation et ce qu'elle est devenue » (Mme MARSANNE) ; courtes vidéos tournées sur l'ouvrage.
- **Combinaison** (de l'explicite à l'explicite) : rassembler les rapports et les notes dispersés dans « Mémoire des ouvrages », les classer par type d'ouvrage, matériau et désordre, en tirer des synthèses par pathologie.
- **Internalisation** (de l'explicite au tacite) : les jeunes ingénieurs appliquent ces contenus sur leurs affaires, relus par un senior ; une communauté de pratique « ouvrages anciens » entre agences remplace peu à peu les appels directs aux seniors.

*1.4 b) – L'architecture fonctionnelle de « Mémoire des ouvrages »* (F06 § 2.1)

| Fonction (0,5 pt) | Outils (0,5 pt) | Application au cas |
|---|---|---|
| **Identifier** les savoirs et les experts | cartographie des connaissances critiques ; annuaire des expertises (profils des ingénieurs) | « savoir qui connaît un type d'ouvrage ou de désordre » |
| **Capter et formaliser** | gabarits de fiches de retour d'expérience ; entretiens enregistrés ; vidéos courtes ; circuit de validation par un référent | fiche rédigée à la fin de chaque chantier et de chaque diagnostic |
| **Organiser et conserver** | GED (documents versionnés, métadonnées : affaire, ouvrage, type, matériau, désordre, année, agence ; droits par affaire) ; wiki pour les fiches de savoir-faire reliées entre elles | reprise des fichiers des dix serveurs et du wiki de l'agence n° 3 |
| **Rechercher et diffuser** | moteur de recherche multicritère et plein texte, y compris dans les anciens rapports numérisés ; forum de questions entre agences ; lettre des retours d'expérience ; IA générative de recherche en langage courant, en complément, qui cite ses sources | une recherche au lieu d'un appel au senior |
| **Utiliser sur le terrain** | accès sur tablette ; consultation hors connexion des documents préparés avant une visite | réseau « souvent faible » sur les chantiers |
| **Mettre à jour et retirer** | propriétaire et date de revue de chaque contenu ; statut (validé, à revoir, périmé) ; archivage | l'essai de l'agence n° 2 a cité des rapports dont les conclusions avaient été revues |

L'**IA générative de recherche** n'est qu'une fonction d'accès : elle ne s'appuie que sur des contenus validés, cite ses sources, et l'ingénieur vérifie la réponse ; elle ne remplace ni la formalisation des savoirs ni le compagnonnage. Un outil n'est pas une stratégie (ET-21).

*1.4 c) – La gouvernance de « Mémoire des ouvrages »* (F06 § 2.2)

**Quatre rôles et leurs responsabilités** (0,5 pt) :

| Rôle | Titulaire | Responsabilités |
|---|---|---|
| **Sponsor** | Mme CASTRAVEL, directrice technique, avec l'appui de la présidente-directrice générale | fixe les domaines prioritaires, dégage le temps des seniors et des jeunes ingénieurs, arbitre entre agences, rend compte au comité de direction |
| **Responsable de la gestion des connaissances** | un ingénieur expérimenté, nommé à temps partiel auprès de la directrice technique | anime le dispositif, tient la cartographie des connaissances critiques, organise les entretiens et les binômes, suit les indicateurs, anime la communauté de pratique |
| **Référents de domaine** | un ingénieur reconnu par domaine critique (réparation des ouvrages anciens, pathologies, chantiers), choisis dans des agences différentes | valident les fiches, revoient les contenus de leur domaine, retirent les contenus périmés, répondent au forum |
| **Contributeurs** | les ingénieurs seniors et tous les ingénieurs | les seniors transmettent et relisent ; chaque ingénieur rédige la fiche de retour d'expérience à la clôture de l'affaire |
| **DSI** (rôle de soutien) | vous-même | outil, droits d'accès, intégrations, contrat avec BRÉMANTIS Services |

La DSI, rôle de soutien, n'est pas comptée parmi les quatre rôles attendus.

Règles : chaque contenu a un propriétaire et une date de revue ; la fiche de retour d'expérience conditionne la clôture de l'affaire dans GESTARC ; les documents confidentiels des clients ne sont visibles que des salariés de l'affaire. Les directeurs d'agence font respecter ces règles.

**Deux indicateurs** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des savoirs critiques capitalisés | savoirs critiques formalisés et validés dans « Mémoire des ouvrages » / savoirs critiques recensés dans la cartographie × 100 | cartographie des connaissances critiques et statuts des contenus de « Mémoire des ouvrages » | semestrielle | 100 % pour chaque senior avant son départ ; 80 % de l'ensemble à la fin de 2030 | apprentissage |
| Taux de recherches abouties | recherches suivies de l'ouverture d'un document ou d'une fiche / recherches lancées × 100 | journal du moteur de recherche de « Mémoire des ouvrages » | mensuelle | 80 % au moins à la fin de 2029 | processus |

Le premier mesure la course contre les départs ; le second, l'utilité réelle du système pour les ingénieurs.

**Réponses tolérées**
- Stratégie présentée sans citer le modèle SECI, si les modes de transmission du tacite et de l'explicite y figurent.
- Communauté de pratique ou forum présentés comme pratique principale de diffusion.
- Liens avec GESTARC (numéro d'affaire), OUVRASCOPE et les comptes de messagerie : valorisés, sans être exigés.
- Indicateurs admis s'ils sont complets et reliés aux objectifs : fiches de retour d'expérience publiées rapportées aux affaires clôturées (axe processus) ; part des seniors partants dotés d'un successeur en binôme (axe apprentissage) ; part des contenus revus dans l'année (axe processus).

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil documentaire ou à la numérisation des serveurs* (ET-21 ; limite du programme).
- *IA générative présentée comme la solution, infaillible, ou confondue avec l'apprentissage automatique* (ET-09 ; ET-19).
- *Savoirs non hiérarchisés, tableau des départs ignoré* (`JUR-T08`).
- *Rôles sans responsabilités ni règle de mise à jour ; indicateurs incomplets* (ET-18 ; `JUR-A02`).
- *Développement sur la gestion des compétences, les recrutements ou les départs à la retraite* — non demandé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Connaissances tacites et explicites ; modèle SECI (Nonaka et Takeuchi, 1995) | distinction et modes de conversion appliqués au cas | F06 § 1 | modèle théorique |
| Architecture fonctionnelle d'un dispositif de gestion des connaissances | fonctions, GED, wiki, moteur de recherche, forum, annuaire | F06 § 2.1 ; ET-21 | notion de cours |
| Gouvernance du dispositif | rôles, règles de mise à jour, indicateurs | F06 § 2.2 | notion de cours |

---

### 1.5 – Le cahier des charges de « Mémoire des ouvrages » et la relation avec BRÉMANTIS Services (3,5 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de SI : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique ».
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD » ; `1.4.e` « Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (note de cadrage, proposition de BRÉMANTIS Services), 1.4 (constats), 1.1 (effectif, système d'information) et 1.6 (cahier des charges, contrat de prestation informatique, RGPD).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Plan du cahier des charges fonctionnel et technique (contexte, objectifs, périmètre, exigences fonctionnelles priorisées, exigences techniques, contraintes, critères de recette, livrables) adapté au cas | 0,5 |
| a-2 | Deux exigences fonctionnelles tirées de l'annexe 1.5, chacune vérifiable | 0,5 |
| a-3 | Deux exigences techniques tirées de l'annexe 1.5, chacune vérifiable | 0,5 |
| b-1 | Responsabilité et niveaux de service : faiblesse relevée et contenu attendu du contrat | 0,5 |
| b-2 | Confidentialité et données personnelles des ingénieurs : faiblesse relevée et contenu attendu du contrat, RGPD en principe | 0,5 |
| c-1 | Instances de la relation (composition, fréquence, rôle) et contenu d'une clause d'audit | 0,5 |
| c-2 | Deux indicateurs de suivi complets (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*1.5 a) – Le cahier des charges*

Le **cahier des charges fonctionnel et technique** exprime ce que la solution doit faire (besoins fonctionnels) et les conditions dans lesquelles elle doit fonctionner (exigences techniques), chaque exigence étant vérifiable par un critère de recette (annexe 1.6 ; F05 § 3). Il est rédigé par la maîtrise d'ouvrage, ici la directrice technique avec les agences, assistée de la DSI.

**Le plan** (0,5 pt) :
1. **Contexte et enjeux** : objectif 1 d'« ARCAVÈNE 2032 », 60 départs d'ici 2032, documents dispersés sur dix serveurs.
2. **Objectifs mesurables** : retrouver en une recherche les documents d'un ouvrage, quelle que soit l'agence ; avoir capté les savoirs critiques de chaque senior avant son départ.
3. **Périmètre et acteurs** : documents techniques des dix serveurs, fiches de retour d'expérience, annuaire des expertises, forum ; hors périmètre : documents de gestion et du personnel ; 480 utilisateurs, dont environ 60 simultanés.
4. **Exigences fonctionnelles**, classées par priorité (par exemple selon la méthode MoSCoW) : les besoins exprimés « sans ordre » par les agences y sont triés. Indispensables : recherche, fiches de retour d'expérience, droits par affaire. Souhaitables : annuaire, forum, vidéos. Ultérieures : questions en langage courant, une fois les contenus validés.
5. **Exigences techniques** : hébergement, accès mobile et hors connexion, volumes et performances, sécurité et droits d'accès, interfaces (GESTARC, annuaire des comptes de messagerie, OUVRASCOPE), reprise des données, réversibilité, exploitation.
6. **Contraintes** : confidentialité des documents des clients, données personnelles des ingénieurs, calendrier (premiers départs en 2029).
7. **Critères de recette** de chaque exigence.
8. **Livrables et calendrier** ; annexes (volumétrie, liste des domaines et des métadonnées).

**Deux exigences fonctionnelles** (0,5 pt) :
- **EF1 – Recherche commune aux agences** : l'utilisateur retrouve en une recherche tous les documents d'un même ouvrage, quelle que soit l'agence qui les a produits, et filtre par type d'ouvrage, matériau, désordre constaté, année de construction et agence. *Recette* : sur un jeu de vingt ouvrages traités par plusieurs agences, tous les documents sont retrouvés.
- **EF2 – Fiche de retour d'expérience validée** : à la clôture d'un chantier ou d'un diagnostic, l'auteur rédige une fiche selon un gabarit (contexte, désordre, solution retenue, résultat) ; elle n'est publiée qu'après validation par un référent ; l'auteur, le validateur, les dates et l'affaire de GESTARC sont enregistrés. *Recette* : une fiche non validée n'est pas visible ; l'historique est consultable.

**Deux exigences techniques** (0,5 pt) :
- **ET1 – Accès depuis les chantiers** : consultation sur tablette et consultation hors connexion des documents d'une affaire préparés avant la visite, avec synchronisation au retour du réseau. *Recette* : essai sur une tablette privée de réseau.
- **ET2 – Volumes et performances** : reprise d'environ 1,2 million de fichiers (environ 30 To) puis d'environ 60 000 fichiers par an ; réponse à une recherche en moins de trois secondes pour 95 % des recherches, avec 60 utilisateurs connectés en même temps. *Recette* : essai en charge après la reprise des données.

*1.5 b) – Les points de la proposition à sécuriser* (F04 § 3 et § 4 ; F15 § 5)

| Point | Ce que dit (ou ne dit pas) la proposition | Ce que le contrat devra prévoir |
|---|---|---|
| **Responsabilité** (0,5 pt avec les niveaux de service) | limitée à un mois d'abonnement ; perte de données exclue, alors que BRÉMANTIS Services conservera les 1,2 million de fichiers | engagement ferme sur la conservation et la restauration des données (sauvegardes et essais de restauration réguliers) ; plafond de responsabilité proportionné aux enjeux, sans exclusion de la perte de données ; assurance du prestataire |
| **Niveaux de service** | « disponibilité élevée », « meilleurs délais » : rien de mesurable | niveaux de service mesurables : disponibilité d'au moins 99,5 % aux heures ouvrées, délais de prise en charge et de rétablissement par priorité (par exemple, rétablissement d'un incident bloquant en quatre heures ouvrées), méthode de mesure, rapport mensuel, pénalités effectivement appliquées |
| **Confidentialité** (0,5 pt avec les données personnelles) | rien sur les documents des clients ; « nos équipes peuvent accéder aux contenus » ; sauvegardes confiées à un partenaire | engagement de confidentialité ; accès aux contenus limités au besoin du support, à la demande d'ARCAVÈNE, et tracés ; partenaire des sauvegardes autorisé au préalable et tenu aux mêmes obligations ; lieu d'hébergement indiqué ; notification sans délai de tout incident. C'est indispensable au regard des gestionnaires de réseaux qui interdisent la communication de leurs plans à un tiers |
| **Données personnelles des ingénieurs** | profils (domaines, ouvrages, photo) et données d'utilisation ; « nous servent à améliorer nos services » | en principe (RGPD) : ARCAVÈNE est responsable du traitement, BRÉMANTIS Services agit seulement sur ses instructions, dans un contrat écrit (objet, sécurité, confidentialité, sous-traitants autorisés, suppression ou restitution des données en fin de contrat) ; aucune réutilisation pour ses propres besoins ; seules les données utiles sont collectées (photo facultative) ; les ingénieurs sont informés |

La proposition omet aussi la **réversibilité** (« à l'échéance, les comptes sont fermés ») : un plan de réversibilité, avec restitution des documents et des métadonnées dans des formats ouverts, assistance et essai, est à exiger.

*1.5 c) – La gouvernance de la relation avec BRÉMANTIS Services* (F04 § 5 ; F02 § 6)

**Les instances** (0,5 pt avec la clause d'audit) :

| Instance | Composition | Fréquence | Rôle |
|---|---|---|---|
| **Comité stratégique** | la présidente-directrice générale ou vous-même, la directrice technique ; la direction de BRÉMANTIS Services | annuelle | orientations, évolutions du contrat, satisfaction, renouvellement, réversibilité |
| **Comité de pilotage** | vous-même, responsable du contrat, et le responsable de la gestion des connaissances ; le directeur de compte de BRÉMANTIS Services | trimestrielle, mensuelle pendant la reprise des données | niveaux de service, pénalités, incidents majeurs, plan d'amélioration, risques, avancement de la reprise |
| **Comité opérationnel** | l'équipe de la DSI, des référents ; le support de BRÉMANTIS Services | mensuelle | incidents, demandes, changements, calendrier |

Le responsable du contrat, à la DSI, garde la compétence de contrôler la prestation : le rapport mensuel du prestataire est rapproché de la propre supervision d'ARCAVÈNE.

**La clause d'audit** : ARCAVÈNE, ou un auditeur indépendant qu'elle mandate, peut auditer la prestation une fois par an et après tout incident grave, avec un préavis fixé (par exemple trente jours) ; l'audit porte sur la sécurité et la confidentialité des contenus, le lieu d'hébergement, les sauvegardes et les essais de restauration, le partenaire des sauvegardes, la mesure et le respect des niveaux de service, et le traitement des données personnelles conformément aux instructions ; le prestataire donne accès aux locaux, aux journaux et aux documents ; un plan d'actions correctives à délais fixés est suivi en comité de pilotage ; les frais sont à la charge du prestataire si un manquement grave est constaté.

**Deux indicateurs de suivi** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Disponibilité de « Mémoire des ouvrages » aux heures ouvrées | heures de disponibilité constatées / heures ouvrées de la période × 100 | outil de supervision d'ARCAVÈNE, rapproché du rapport mensuel de BRÉMANTIS Services | mensuelle | 99,5 % au moins | processus |
| Respect du délai de rétablissement des incidents bloquants | incidents bloquants rétablis en quatre heures ouvrées au plus / incidents bloquants de la période × 100 | outil de suivi des incidents partagé avec le prestataire | mensuelle | 95 % au moins | client |

**Réponses tolérées**
- Exigences fonctionnelles équivalentes tirées de l'annexe 1.5 : annuaire des expertises, forum entre agences, traçabilité de l'auteur et du validateur, rattachement à l'affaire de GESTARC.
- Exigences techniques équivalentes : droits d'accès limités aux salariés de l'affaire pour les documents confidentiels, connexion avec les comptes de la messagerie, recherche dans les documents numérisés en image, réversibilité.
- Réversibilité retenue comme l'un des quatre points de la question b), à la place des niveaux de service ou de la responsabilité, si les autres points sont traités.
- Indicateurs admis s'ils sont complets : délai moyen de prise en charge des demandes, essais de restauration réussis rapportés aux essais réalisés, satisfaction des utilisateurs.
- Les valeurs cibles du corrigé (99,5 %, quatre heures ouvrées, trois secondes) sont des exemples : toute cible mesurable et justifiée est acceptée.

**Erreurs fréquentes**
- *Exigences non vérifiables ou besoins recopiés sans tri ni priorité ; exigences fonctionnelles et techniques confondues* (F05 § 3 ; `JUR-T03`).
- *Niveaux de service sans mesure ni pénalité ; SLA confondu avec un accord interne entre équipes* (ET-22).
- *Analyse juridique approfondie du contrat ; bases légales, droits des personnes ou pouvoirs de l'autorité de contrôle développés* — hors du programme de l'UE 5 (limite du programme ; F15 § 9).
- *Externalisation présentée comme un transfert de responsabilité* (F04 § 7 ; `JUR-A05`).
- *Procédure de choix d'un prestataire ou grille de sélection* — non demandée (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cahier des charges fonctionnel et technique | plan, exigences vérifiables, priorités | F05 § 3 | notion de cours |
| Clauses d'un contrat de prestation | responsabilité, confidentialité, niveaux de service, réversibilité, audit | F04 § 3 et § 4 | notion de cours |
| Gouvernance de la relation avec le prestataire | trois niveaux d'instances, indicateurs, audit | F04 § 5 ; F02 § 6 | notion de cours |
| RGPD | responsable du traitement, prestataire agissant sur instructions, contrat écrit | `rgpd` ; F15 § 5 | en vigueur depuis le 25/05/2018 |
