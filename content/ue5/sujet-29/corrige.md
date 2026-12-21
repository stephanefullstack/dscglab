# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 29

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Planifier le système d'information, l'organiser et préserver les savoirs de l'entreprise | 16 | 1.1 à 1.5 | `exercices/ex85_planification_organisation_dsi_cartographie_savoirs_ingenieurs` |
| 2 – Organiser, analyser et gouverner les données des ouvrages et des affaires | 12 | 2.1 à 2.4 | `exercices/ex86_inspections_ouvrages_depassements_heures_gouvernance_donnees` |
| 3 – Auditer, sécuriser et rendre plus responsable le système d'information | 12 | 3.1 à 3.4 | `exercices/ex87_audit_temps_risques_ia_politique_securite_calcul_responsable` |
| **Total** | **40** | | |

---

## DOSSIER 1 – PLANIFIER LE SYSTÈME D'INFORMATION, L'ORGANISER ET PRÉSERVER LES SAVOIRS DE L'ENTREPRISE (16 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES OUVRAGES ET DES AFFAIRES (12 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les inspections d'ouvrages | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 3,5 |
| 2.2 Les dépassements d'heures | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.3 La gouvernance des données des ouvrages | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2,5 |
| 2.4 Le tableau de bord du système d'information | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| **Dossier 2 – Organiser, analyser et gouverner les données des ouvrages et des affaires** |  | **12** |

Répartition indicative : connaissances (modèle conceptuel, cardinalités et règles de passage, informatique décisionnelle comme démarche, gouvernance des données et ses rôles, DAMA-DMBOK, cycle de vie, principes du RGPD, tableau de bord et indicateur à cinq champs) environ 2,75 points (la moitié des items 2.1 a-1, a-2 et a-5, 2.2 b-2, 2.3 a-1, 2.3 b-1 et 2.3 b-2, et la moitié des quatre items de 2.4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,25 points, soit 77 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les inspections d'ouvrages (3,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (sept entités, huit associations, dont deux associations plusieurs à plusieurs, l'une porteuse de données, et deux associations distinctes entre les mêmes entités), puis usage du modèle pour répondre à deux besoins métier. Aucune requête ; modèle physique seulement nommé ; ni type, ni matériau, ni agence, ni qualification en entités.

**Annexes mobilisées** : annexe 2.1 (constats et besoins de M. SALANÇON ; règles de gestion RG1 à RG8) ; annexe 1.1 (1 800 ouvrages inspectés, OUVRASCOPE, GESTARC, troisième objectif d'« ARCAVÈNE 2032 ») ; annexe 2.3 A (9 600 fiches pour environ 7 000 ouvrages, catégories et échelles de gravité différentes avant 2027).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Sept entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; note globale et date de remise du rapport portées par l'inspection, et non par l'ouvrage ; rapport non érigé en entité (RG5) | 0,5 |
| a-2 | Associations hiérarchiques posséder, porter sur, rattacher, affecter et classer, avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles (ouvrage jamais inspecté, affaire de conception, catégorie sans désordre) | 0,5 |
| a-3 | Deux associations entre l'ingénieur et l'inspection : participer (plusieurs à plusieurs) et diriger (une inspection a un seul responsable) ; règle « le responsable fait partie des participants », à contrôler à la saisie | 0,5 |
| a-4 | Association constater entre l'inspection et le désordre, porteuse de la note de gravité et de l'observation, justifiée : la gravité dépend du couple (désordre, inspection) | 0,5 |
| a-5 | Règles de passage énoncées et appliquées : neuf tables, clés primaires, clés étrangères (#), tables Participation et Constat à clé composée | 0,5 |
| b-1 | Chemin du suivi de la gravité d'un désordre et chemin de la liste des ouvrages d'un maître d'ouvrage avec la dernière note et les désordres graves | 0,5 |
| b-2 | Une condition de fiabilité tirée des annexes (code d'ouvrage unique et dédoublonnage des 9 600 fiches, catégories et échelle communes, revue de chaque désordre à chaque inspection) | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour les deux associations entre l'ingénieur et l'inspection, 0,5 pt pour l'association constater) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (annexe 2.5 ; F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Maître d'ouvrage** (<u>code_mo</u>, nom_mo, type_mo, ville) (RG1) ;
- **Ouvrage** (<u>code_ouvrage</u>, nom_ouvrage, type_ouvrage, materiau, annee_construction, commune) (RG2) ;
- **Affaire** (<u>num_affaire</u>, intitule, agence, date_ouverture) (RG3) ;
- **Ingénieur** (<u>matricule</u>, nom, prenom, agence, niveau_qualification) (RG4) ;
- **Inspection** (<u>num_inspection</u>, date_inspection, type_inspection, note_globale, date_remise_rapport) (RG5) ;
- **Désordre** (<u>num_desordre</u>, partie_ouvrage, description) (RG7) ;
- **Catégorie** (<u>code_categorie</u>, libelle_categorie) (RG7).

Quatre choix font la qualité du modèle :
- la **note globale est un attribut de l'inspection**, et non de l'ouvrage : c'est la note attribuée à l'issue d'une inspection donnée ; la placer dans l'ouvrage reproduirait le défaut d'OUVRASCOPE, qui écrase la note précédente (annexe 2.1 A) ;
- le **rapport n'est pas une entité** : chaque inspection donne lieu à un seul rapport, qui n'existe pas sans elle (RG5) ; ses propriétés (date de remise) sont portées par l'inspection ;
- le **désordre est une entité distincte de son constat** : il existe d'une inspection à l'autre (une même fissure), alors que sa gravité change à chaque inspection ; c'est ce qui permet d'en suivre l'évolution ;
- les **agences, les types et les matériaux restent des attributs**, conformément à la consigne de l'annexe ; la date du premier constat d'un désordre n'est pas stockée : elle se déduit de la première inspection qui le constate.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| posséder | Ouvrage **1,1** — Maître d'ouvrage **1,n** | un ouvrage appartient à un seul maître d'ouvrage ; un maître d'ouvrage enregistré possède au moins un ouvrage (RG1, RG2) |
| porter_sur | Inspection **1,1** — Ouvrage **0,n** | une inspection porte sur un seul ouvrage ; un ouvrage peut être inspecté de nombreuses fois, ou jamais s'il vient d'être conçu par ARCAVÈNE (RG2, RG5) |
| rattacher | Inspection **1,1** — Affaire **0,n** | une inspection est rattachée à une seule affaire ; une affaire d'inspection en comprend de nombreuses, une affaire de conception aucune (RG3, RG5) |
| diriger | Inspection **1,1** — Ingénieur **0,n** | une inspection a un seul ingénieur responsable ; un ingénieur peut n'avoir jamais été responsable (RG6) |
| participer | Ingénieur **0,n** — Inspection **1,n** | une inspection est conduite par un ou plusieurs ingénieurs ; un ingénieur participe à de nombreuses inspections, ou à aucune (RG6) |
| affecter | Désordre **1,1** — Ouvrage **0,n** | un désordre affecte un seul ouvrage ; un ouvrage peut n'en présenter aucun (RG7) |
| classer | Désordre **1,1** — Catégorie **0,n** | un désordre relève d'une seule catégorie ; une catégorie peut n'être encore associée à aucun désordre (RG7) |
| constater (note_gravite, observation) | Inspection **0,n** — Désordre **1,n** | une inspection constate plusieurs désordres, ou aucun ; un désordre est constaté par au moins une inspection, puis revu à chaque inspection suivante, avec une note de gravité et une observation (RG8) |

Deux points demandent une justification :
- **participer et diriger** relient les mêmes entités, mais traduisent deux règles différentes : l'équipe de l'inspection (plusieurs à plusieurs) et son responsable unique, qui signe le rapport (un à plusieurs). Le responsable doit aussi figurer parmi les participants : cette règle ne se lit pas sur les cardinalités et se contrôle à la saisie ;
- **constater porte des données** : la note de gravité et l'observation ne dépendent ni du seul désordre (sa gravité change dans le temps), ni de la seule inspection (elle constate plusieurs désordres), mais du couple (désordre, inspection). C'est la règle RG8 qui impose cette association porteuse de données.

**Le modèle logique** (0,5 pt pour les règles de passage et les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (posséder, porter_sur, rattacher, diriger, affecter, classer), l'identifiant de l'entité de l'autre côté migre comme clé étrangère, obligatoire, dans la table de l'entité du côté 1,1 ;
3. une association dont les deux pattes ont une cardinalité maximale n (participer, constater) devient une table dont la clé primaire est composée des identifiants des deux entités, chacun étant aussi clé étrangère ; les attributs de l'association (note_gravite, observation) deviennent ses colonnes.

- MaitreOuvrage (<u>code_mo</u>, nom_mo, type_mo, ville)
- Ouvrage (<u>code_ouvrage</u>, nom_ouvrage, type_ouvrage, materiau, annee_construction, commune, #code_mo)
- Affaire (<u>num_affaire</u>, intitule, agence, date_ouverture)
- Ingenieur (<u>matricule</u>, nom, prenom, agence, niveau_qualification)
- Inspection (<u>num_inspection</u>, date_inspection, type_inspection, note_globale, date_remise_rapport, #code_ouvrage, #num_affaire, #matricule)
- Participation (<u>#matricule, #num_inspection</u>)
- Categorie (<u>code_categorie</u>, libelle_categorie)
- Desordre (<u>num_desordre</u>, partie_ouvrage, description, #code_ouvrage, #code_categorie)
- Constat (<u>#num_inspection, #num_desordre</u>, note_gravite, observation)

La clé étrangère #matricule de la table Inspection désigne le responsable ; les participants sont dans la table Participation. Les cardinalités minimales 1 (une inspection a au moins un participant, un désordre est constaté au moins une fois) ne se traduisent pas par une clé et se contrôlent à la saisie, comme deux règles de cohérence : le responsable figure parmi les participants, et un désordre n'est constaté que par une inspection du même ouvrage. Le numéro d'affaire est celui de GESTARC (RG3), ce qui relie enfin une inspection à son affaire et à ses heures. Le modèle physique (types, index sur #code_ouvrage et #num_desordre) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – La réponse aux besoins de M. SALANÇON*

**Les deux chemins** (0,5 pt) :
- **L'évolution de la gravité de chaque désordre** : pour un ouvrage, on retrouve ses désordres (Desordre, #code_ouvrage), puis, pour chacun, ses constats (Constat, #num_desordre), classés par date de l'inspection (Inspection, date_inspection). On lit ainsi la suite des notes de gravité et des observations : par exemple, la fissure relevée en 2021 que cite M. SALANÇON, notée 2 alors et 3 en 2027, s'aggrave ; un désordre constaté pour la première fois apparaît sans constat antérieur. La note globale de chaque inspection est conservée, ce qui donne aussi l'évolution de l'état de l'ouvrage.
- **La liste des ouvrages d'un maître d'ouvrage** : à partir du maître d'ouvrage, on retrouve ses ouvrages (Ouvrage, #code_mo), puis, pour chacun, sa dernière inspection (Inspection, #code_ouvrage, date la plus récente), qui donne la dernière note globale ; les constats de cette inspection dont la note de gravité est 3 ou 4 (Constat, puis Desordre et Categorie) donnent les désordres les plus graves, avec leur catégorie et leur emplacement. Un ouvrage jamais inspecté apparaît sans note, grâce à la cardinalité minimale nulle. C'est la base du suivi numérique promis par « ARCAVÈNE 2032 ».

**Une condition** de fiabilité parmi (0,5 pt) :
- un **code d'ouvrage unique pour toute l'entreprise** (RG2) et, avant de remplir le modèle, le **dédoublonnage des fiches existantes** : 9 600 fiches pour environ 7 000 ouvrages (annexe 2.3 A) ; sinon un maître d'ouvrage verrait un même viaduc trois fois, avec trois notes différentes ;
- des **catégories et une échelle de gravité communes**, appliquées par toutes les agences : les relevés antérieurs à 2027, notés de 1 à 3 ou de 1 à 4 avec des listes de catégories différentes, sont à convertir ou à signaler comme non comparables ;
- la **revue de chaque désordre déjà connu à chaque inspection** (RG8), avec une note, faute de quoi un désordre non revu paraîtrait stable ;
- la saisie sur tablette au moment de l'inspection, et non une ressaisie depuis le rapport.

**Réponses tolérées**
- Une seule association participer, porteuse d'un attribut « rôle » (responsable ou équipier), à la place de participer et diriger, si le candidat indique que l'unicité du responsable se contrôle à la saisie.
- Rapport traité comme une entité reliée à l'inspection par une association 1,1 — 1,1, si le candidat justifie ce choix (par exemple pour gérer des versions) ; une table de plus.
- Désordre relié au seul constat, sans association affecter avec l'ouvrage, si le candidat montre que l'ouvrage se retrouve par l'inspection.
- Cardinalité 0,n du côté du maître d'ouvrage, si le candidat pose l'hypothèse qu'un client est enregistré avant ses ouvrages.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle logique non dérivé du modèle conceptuel.
- *Note de gravité placée dans le désordre ou note globale placée dans l'ouvrage* — l'historique est perdu, ce qui est le défaut même d'OUVRASCOPE.
- *Table d'association oubliée* — participer ou constater traduite par une clé étrangère, qui ne permet qu'un ingénieur par inspection ou qu'un constat par désordre.
- *Responsable déduit de l'équipe sans règle* — le modèle ne dit plus qui signe le rapport.
- *Agence, type d'ouvrage ou matériau traités en entités* — contraire à la consigne de l'annexe 2.1.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, association porteuse de données, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 ; annexe 2.5 | notion de cours |
| Qualité des données : unicité, cohérence | méthode | F07 § 8.3 | notion de cours |

---

### 2.2 – Les dépassements d'heures (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », constats tirés du rapprochement des tableaux, appréciation critique d'une affirmation et conséquences pour la décision ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », rôle et limites des tableurs et d'un outil décisionnel, informatique décisionnelle comme démarche. Limites : aucun calcul statistique, aucun algorithme, aucune marque imposée, aucune manipulation d'outil ; aucune analyse d'écarts, aucun calcul de coût ; la fiabilité de la saisie des temps n'est pas à auditer ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.2 (définitions ; tableaux par activité, par taille, selon l'évolution de la mission, par agence et depuis 2024 ; tableurs d'agence ; positions de M. DORSANGE, de Mme BERVANCHE et de Mme ORTALIVE) ; annexe 1.1 (2 400 affaires, 620 000 heures, 30 % en dépassement, objectif de 15 %, GESTARC) ; annexe 2.5 (informatique décisionnelle).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Premier constat tiré du rapprochement d'au moins deux informations, interprété et assorti de sa conséquence | 0,5 |
| a-2 | Deuxième constat argumenté de même | 0,5 |
| a-3 | Troisième constat argumenté de même | 0,5 |
| a-4 | Affirmation de M. DORSANGE appréciée : vraie en fréquence pour les petites affaires, fausse en heures et pour l'inspection dans son ensemble ; deux dimensions non croisées par les tableaux ; prudence sur les données | 0,5 |
| a-5 | Conséquences pour la décision : agir sur les missions modifiées et les grandes affaires ; objectif compté en affaires à compléter par un indicateur en heures ; définition commune | 0,5 |
| b-1 | Tableurs d'agence appréciés : trois défauts au moins (consolidation manuelle et tardive, versions et définitions divergentes, erreurs de macros, aucune vue commune) | 0,5 |
| b-2 | Outil décisionnel recommandé comme démarche : source unique GESTARC, préparation et définitions communes, contenu par entreprise, agence et affaire avec seuils d'alerte, actualisation hebdomadaire, droits par profil | 0,5 |
| b-3 | Deux limites de l'outil, appliquées au cas | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.2 a) – Trois constats, l'affirmation de M. DORSANGE et les conséquences pour la décision*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations rapprochées, leur interprétation, la conséquence) :

1. **En heures, les dépassements se concentrent sur les grandes affaires et sur la conception.** Les affaires de plus de 500 h, soit un sixième des affaires (400 sur 2 400), font 60 % des heures de dépassement ; une affaire de cette taille en dépassement consomme en moyenne 350 h de trop, contre 15 h pour une affaire de moins de 100 h. La conception d'ouvrages neufs fait 25 % des affaires et 55 % des heures produites, mais 70 % des heures de dépassement, avec 40 % de ses affaires en dépassement. *Conséquence* : c'est sur les grandes affaires de conception que se jouent la plupart des quelque 47 000 heures perdues.
2. **Les missions modifiées sans révision du budget sont le premier foyer de dépassement, et il grandit.** Elles représentent 21 % des affaires en 2027, mais 72 % d'entre elles sont en dépassement et elles font 65 % des heures de dépassement ; quand la mission est modifiée et le budget revu avec l'accord du client, seules 15 % des affaires dépassent, moins que les missions inchangées (20 %). Depuis 2024, la part des missions modifiées sans révision est passée de 12 % à 21 %, pendant que la part des affaires en dépassement passait de 22 % à 30 %. *Conséquence* : le levier principal est la révision du budget (et de la mission facturée) dès que le client modifie sa demande ; le parallèle des deux courbes suggère un lien, sans le prouver.
3. **Les écarts entre agences existent, mais leurs tableaux de bord les masquent.** Selon GESTARC, la part des affaires en dépassement va de 24 % (agence n° 2) à 40 % (agences n° 4 et n° 6) ; or ce sont les agences les plus en dépassement dont le tableau de bord s'écarte le plus de GESTARC (agence n° 4 : 25 % contre 40 % ; n° 6 : 30 % contre 40 % ; n° 7 : 20 % contre 36 %), parce que les agences n'appliquent pas la même définition (affaires de l'année exclues à l'agence n° 1, budget revu sans accord du client, affaires terminées seules, seuil de 10 %), et deux agences ne calculent rien. *Conséquence* : aucune comparaison entre agences n'est possible sans une définition commune, appliquée à une source unique ; c'est la réponse à l'incompréhension de Mme BERVANCHE.
4. **Les petites affaires dépassent souvent, mais de peu.** Les affaires de moins de 100 h sont les plus souvent en dépassement (36 %), avec le plus fort dépassement en part du budget (30 %), mais ce dépassement représente 15 h par affaire et 10 % seulement des heures de dépassement.

**L'affirmation de M. DORSANGE** (0,5 pt) n'est que **partiellement fondée** :
- elle est **vraie en fréquence pour les petites affaires** : les affaires de moins de 100 h, aux trois quarts des affaires d'inspection, sont les plus souvent en dépassement (36 %) ;
- elle est **fausse en heures et pour l'inspection prise dans son ensemble** : l'inspection et le diagnostic sont dans la moyenne (30 % d'affaires en dépassement, contre 40 % en conception), avec un dépassement moyen de 30 h ; ils font 30 % des heures produites mais 25 % seulement des heures de dépassement ; les petites affaires ne pèsent que 10 % des heures perdues ;
- les tableaux **ne croisent pas la taille et l'activité** : on ne connaît pas le taux de dépassement des seules petites affaires d'inspection ; l'affirmation rapproche deux informations que les données ne relient pas. La retenir d'emblée serait un **biais de confirmation** (F08 § 5) ;
- **prudence** : le relevé des modifications de mission peut être incomplet ; GESTARC compare les heures au dernier budget enregistré, ce qui flatte les affaires dont le budget a été revu ; un lien entre deux chiffres n'est pas une preuve de cause.

**Ce que les constats changent pour la décision** (0,5 pt) :
- « serrer la vis sur les inspections » viserait le mauvais levier : il faut d'abord **organiser la révision du budget à chaque modification de mission** (avenant proposé au client, budget revu dans GESTARC par une personne habilitée, et non par l'agence seule comme à l'agence n° 4) et **suivre de près les grandes affaires de conception** (revue hebdomadaire des affaires de plus de 500 h) ;
- l'objectif d'« ARCAVÈNE 2032 » est compté **en nombre d'affaires** : supprimer les dépassements des seules petites affaires (360 affaires, soit 15 % des 2 400) suffirait à l'atteindre, alors qu'il resterait 90 % des heures perdues. Il faut donc le compléter par un indicateur **en heures** (heures de dépassement rapportées aux heures produites, près de 8 % aujourd'hui) ;
- une **définition commune** du dépassement (heures saisies dans GESTARC comparées au budget initial et au budget revu avec l'accord du client) est la condition de toute comparaison et de tout pilotage.

*2.2 b) – Les tableurs d'agence et l'outil décisionnel*

**L'appréciation des tableurs** (0,5 pt) : le tableur est un outil souple et maîtrisé par les agences, utile pour une analyse ponctuelle (F08 § 6), mais il ne convient pas à un suivi partagé :
- **une consolidation manuelle et tardive** : extraction mensuelle de GESTARC, copier-coller, macros, envoi au siège, quatre jours de consolidation ; les chiffres d'un mois sont connus vers le 20 du mois suivant, quand les heures sont déjà consommées ;
- **des versions et des définitions divergentes** : copies complétées à la main par les chefs de projet, neuf tableurs aux colonnes et aux définitions différentes (tableau E) ; personne ne regarde les mêmes chiffres ;
- **des erreurs non détectées** : une macro a compté deux fois les heures de l'agence n° 2, erreur découverte au comité de direction ; aucune traçabilité des calculs ;
- **aucune vue commune ni aucun croisement** : impossible de suivre une affaire chaque semaine ou de croiser la taille et l'activité, ce qui laisse sans réponse l'affirmation de M. DORSANGE.

**L'outil recommandé** (0,5 pt) : l'**informatique décisionnelle** est une démarche, et non un outil (annexe 2.5 ; F08 § 1) ; elle se traduit ici par un tableau de bord partagé des heures des affaires :
- *sources et préparation* : GESTARC, source unique des temps et des budgets, extrait automatiquement chaque semaine après la saisie des temps ; les données sont préparées dans une base de données de pilotage des affaires (un petit entrepôt), avec la **définition commune** du dépassement, inscrite dans un dictionnaire et validée par le comité de direction, et l'indication de la modification de la mission, saisie dans GESTARC et non plus dans les comptes rendus ;
- *contenu* : une page pour l'entreprise (part des affaires et part des heures en dépassement, évolution, comparaison des agences), une page par agence, une page par affaire (heures consommées et budget initial et revu) ; **alertes** dès qu'une affaire atteint un seuil (par exemple 80 % de son budget) ; filtres par activité, taille, client et modification de mission, qui permettent enfin les croisements ;
- *fréquence* : actualisation hebdomadaire, comme le demande Mme ORTALIVE ;
- *destinataires et droits* : la PDG et le comité de direction voient toutes les agences, chaque directeur d'agence et chaque chef de projet voient leurs affaires ; consultation en ligne, sans copie ;
- un outil de BI du marché ou le module décisionnel de GESTARC peut convenir : le choix se fait sur la connexion à GESTARC, l'autonomie des utilisateurs et la sécurité, aucune marque n'est attendue.

**Deux limites** parmi (0,5 pt) :
- **l'outil ne vaut que ce que valent les données** : il affiche les heures et les budgets saisis dans GESTARC ; si une modification de mission n'est pas enregistrée ou si un budget est revu sans accord du client, le tableau de bord sera faux, mais plus vite ; la qualité des données de GESTARC reste une condition, hors du champ de cette question ;
- **un outil ne fait pas une démarche** : sans définitions communes, sans propriétaire des indicateurs, sans formation des directeurs d'agence et sans revue hebdomadaire des alertes, il deviendra un tableau de plus (`JUR-D02`) ;
- **il montre des corrélations, pas des causes** : il dira quelles affaires dérapent, pas pourquoi ; l'explication reste une analyse à conduire avec les chefs de projet ;
- **des tableaux qui prolifèrent** : en libre-service, chaque agence risque de recréer ses propres pages et ses propres définitions ; une gouvernance de l'outil (qui publie, qui valide) est nécessaire ;
- **un coût et une dépendance** : abonnement ou licences, compétences à acquérir ; aucun calcul n'est attendu.

**Réponses tolérées**
- Autres constats (évolution du nombre d'affaires, structures de bâtiments les moins exposées, missions revues mieux tenues que les missions inchangées), s'ils rapprochent au moins deux informations et débouchent sur une conséquence.
- Affirmation jugée « non fondée » sans nuance, si l'argument en heures et en activité est donné.
- Tableur avancé partagé, alimenté automatiquement depuis GESTARC, retenu comme première étape, si le candidat traite la source unique, la définition commune et la fréquence hebdomadaire.
- Intégration directe des tableaux de bord dans GESTARC, si le candidat traite les mêmes conditions.

**Erreurs fréquentes**
- *Fréquence lue sans les heures* (F08 § 5, valeurs absolues et taux) — « 36 % des petites affaires dépassent, donc ce sont elles qui coûtent ».
- *Corrélation présentée comme causalité* (`ET-26`) — « les modifications de mission expliquent la hausse » sans réserve.
- *BI réduite à un outil* (`ET-05`, `JUR-D02`) — « acheter un logiciel de tableaux de bord » sans source unique, définitions ni gouvernance.
- *Analyse d'écarts budgétaires ou calcul du coût des heures perdues* — non demandés, hors programme de l'UE 5.
- *Audit de la saisie des temps* — hors de la question, qui analyse les dépassements.
- *Constat sans conséquence* (`JUR-T03`) — décrire le tableau sans dire ce qu'il implique pour la décision.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle (collecte, préparation, stockage, restitution), BI comme démarche | définitions | F08 § 1 ; annexe 2.5 | notion de cours |
| Fréquence et valeur absolue, biais de confirmation, corrélation et causalité | méthode | F08 § 5 et 7 | notion de cours |
| Tableur avancé et outils de BI : rôle, limites, critères de choix | méthode | F08 § 6 | notion de cours |

---

### 2.3 – La gouvernance des données des ouvrages (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée aux données des ouvrages confiées par les maîtres d'ouvrage ou produites par ARCAVÈNE ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) ». Limites : RGPD en principe d'après l'annexe 2.5 ; aucune analyse juridique, les contrats et les durées de conservation étant des faits donnés ; aucun droit de la propriété intellectuelle ; ni souveraineté, ni patrimoine, ni demande de valorisation par un tiers ; organisation de la gouvernance illustrative et non normative.

**Annexes mobilisées** : annexe 2.3 (données reçues et produites, doublons, qualité inégale, absence de responsable, accès, données personnelles, durées de conservation non appliquées, valorisation possible ; courriels de CORVALIÈRE Agglomération et de SORNAVIA) ; annexe 2.5 (gouvernance des données, DAMA-DMBOK, cycle de vie, RGPD) ; annexe 2.1 (code d'ouvrage unique, catégories et échelle communes) ; annexe 1.1 (comité de direction, OUVRASCOPE, troisième objectif d'« ARCAVÈNE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance stratégique définie ; principes de qualité (référentiel unique des ouvrages, catégories et échelle communes, correction à la source) et de cycle de vie (application des durées de l'annexe, restitution des documents confiés) appliqués aux faits | 0,5 |
| a-2 | Principes de conformité (règles des contrats, données personnelles en principe), de sécurité (accès par affaire) et de valorisation, appliqués aux faits | 0,5 |
| a-3 | Suite motivée aux courriels de CORVALIÈRE Agglomération (export complet en format ouvert, conservation annoncée) et de SORNAVIA (retrait, règle d'accord écrit avant toute réutilisation) | 0,5 |
| b-1 | DAMA-DMBOK présenté comme référentiel ; propriétaires et intendants des données définis et désignés chez ARCAVÈNE | 0,5 |
| b-2 | Comité de gouvernance des données (composition, fréquence, décisions) ; DSI dépositaire, place des directeurs d'agence | 0,5 |

**Réponse attendue**

La question est dense pour 2,5 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – Les principes de la gouvernance des données des ouvrages*

La **gouvernance des données** est l'ensemble des règles, des rôles et des instances par lesquels l'entreprise décide de ce que ses données doivent être (qualité), de ce qui peut en être fait (conformité, sécurité, valorisation) et de leur durée de vie (annexe 2.5 ; F07 § 8). Elle est **stratégique** chez ARCAVÈNE parce que les données des ouvrages sont, selon la directrice technique, « notre premier actif », qu'elles fondent le suivi numérique promis par « ARCAVÈNE 2032 » et que leur mauvais usage engage la confiance des maîtres d'ouvrage. Elle n'est ni un outil, ni l'affaire de la seule DSI.

**Qualité et cycle de vie** (0,5 pt) :
- un **référentiel unique des ouvrages**, avec un code commun à toute l'entreprise (question 2.1) ; les 9 600 fiches sont dédoublonnées (environ 7 000 ouvrages) avant la reprise, en fixant une fiche de référence par ouvrage ; les fiches incomplètes (année de construction absente sur 40 %) sont complétées à partir des plans reçus ;
- des **définitions communes** : liste des catégories de désordres et échelle de gravité de 2027 appliquées partout ; les relevés antérieurs sont convertis ou signalés comme non comparables ; les données sont corrigées à la source, par l'agence qui inspecte, selon des règles écrites, et non par la DSI ;
- le **cycle de vie** : appliquer les durées fixées par la direction technique (annexe 2.3), par une purge programmée et tracée : photos non retenues détruites cinq ans après le rapport, versions intermédiaires des maquettes deux ans après la fin de l'affaire ; **documents confiés par un maître d'ouvrage restitués ou détruits à la fin de l'affaire**, sauf accord écrit ; fiches, rapports et relevés archivés tant que l'ouvrage est suivi, puis trente ans. Les durées sont données ; aucune durée légale n'est à inventer.

**Conformité, sécurité et valorisation** (0,5 pt) :
- *conformité* : chaque donnée confiée porte les règles de son contrat (communication à un tiers interdite sans accord, remise des données en fin de contrat), enregistrées avec l'affaire et connues de ceux qui l'utilisent ; les **données personnelles** (noms et signatures des inspecteurs, contacts des maîtres d'ouvrage, passants et plaques lisibles sur les photos) sont traitées selon les principes du RGPD rappelés à l'annexe 2.5 : finalité déterminée, minimisation (flouter visages et plaques sur les photos qui sortent de l'entreprise), conservation limitée, sécurité ; un fichier unique des contacts remplace les fichiers d'agence ; aucune analyse juridique n'est attendue ;
- *sécurité* : accès accordés **selon l'affaire**, et non à tout salarié de l'agence ; plans protégés à la demande du gestionnaire (ouvrages ferroviaires) partagés dans un espace contrôlé, et non par la messagerie ; les mesures techniques relèvent de la politique de sécurité et ne sont pas à détailler ici ;
- *valorisation* : les relevés comparables de quarante ans d'inspections ont une valeur d'usage (connaissance du vieillissement des ouvrages, offre de suivi numérique) ; toute réutilisation hors de l'affaire (étude interne, communication commerciale) est **autorisée au préalable** par le propriétaire des données, dans le respect du contrat ; une réutilisation commerciale des données d'un client n'est jamais présumée.

**La suite à donner aux deux courriels** (0,5 pt) :
- **CORVALIÈRE Agglomération** : **accord**, puisque le contrat prévoit la remise des données. ARCAVÈNE prépare, avant décembre 2028, un export complet des fiches, des inspections, des relevés de désordres, des notes et des photos de ses 140 ponts dans un **format ouvert et documenté** (par exemple un format tabulaire décrit par un dictionnaire de données, avec les photos et les rapports liés par le code de l'ouvrage), testé avec son logiciel ; elle lui indique ce qu'elle conservera après le contrat, selon les durées de l'annexe 2.3 (fiches, rapports et relevés archivés ; documents confiés restitués). Cette demande montre l'intérêt du modèle de la question 2.1 : sans lui, seuls des PDF peuvent être remis.
- **SORNAVIA** : **retrait immédiat de la plaquette**, réponse écrite et excuses ; ARCAVÈNE lui communique les règles qu'elle applique désormais : aucune donnée, photo ou extrait de plan d'un client n'est réutilisé hors de son affaire sans l'accord écrit du client, enregistré avec l'affaire ; les photos utilisables pour la communication sont repérées dans la photothèque. La cause est un défaut de gouvernance : la directrice de l'agence n° 7 a puisé dans le serveur de l'agence « sans savoir à quel client elles se rapportaient ». La propriété des photos n'est pas à analyser.

*2.3 b) – Les rôles et les responsabilités*

**Le référentiel et les rôles de terrain** (0,5 pt) : le **DAMA-DMBOK** (DAMA International, 2e édition de 2017, révisée à partir de 2024) est un **référentiel de bonnes pratiques**, et non une norme ni un logiciel : il organise la gestion des données en onze domaines autour de la gouvernance (qualité, données de référence, sécurité, documents et contenus, métadonnées…) et en décrit les rôles (F07 § 8.2). Les rôles qui suivent sont illustratifs : leur organisation n'est pas imposée.
- **Propriétaires des données** (responsables métier d'un domaine : définitions, qualité attendue, règles d'accès, de conservation et de réutilisation) : la **directrice technique** pour le référentiel des ouvrages, les catégories de désordres et l'échelle de gravité, et pour les règles de réutilisation ; le **responsable de l'activité d'inspection** pour les inspections et les relevés de désordres ; le **directeur des agences** pour les données des affaires et des contacts des maîtres d'ouvrage.
- **Intendants des données** (ils font appliquer les règles au quotidien : contrôles de qualité, dédoublonnage, corrections, réponses aux questions) : un **référent des données d'inspection par agence**, inspecteur expérimenté, et un intendant au siège qui tient le référentiel des ouvrages et prépare les exports demandés par les maîtres d'ouvrage.
- **Directeurs d'agence et chefs de projet** : ils appliquent les règles des contrats à leurs affaires et demandent l'accord du propriétaire avant toute réutilisation.

**Le comité et la DSI** (0,5 pt) :
- *Comité de gouvernance des données* : présidé par la directrice technique ; il réunit le directeur des agences, le responsable de l'inspection, le directeur (la directrice) des systèmes d'information, la directrice administrative et financière (contrats) et, pour les données personnelles, la personne chargée de la protection des données ; il se réunit chaque trimestre, et à la demande pour une réutilisation ou une demande de maître d'ouvrage ; il adopte les définitions communes et les règles d'accès et de réutilisation, fait appliquer les durées de conservation, arbitre les doublons, valide les formats d'export, suit des indicateurs de qualité (part de fiches en double, fiches complètes) et rend compte au comité de direction.
- *DSI* : **dépositaire** technique ; elle exploite OUVRASCOPE et le futur référentiel, applique les droits décidés par les propriétaires, exécute les purges et les exports ; elle ne décide plus seule du sens ni de l'usage des données.

**Réponses tolérées**
- Délégué ou administrateur général des données (Chief Data Officer) proposé pour animer la gouvernance, s'il est présenté comme un choix d'organisation et non comme une obligation.
- Propriétaire unique (la directrice technique) pour toutes les données des ouvrages, si les intendants sont désignés par agence.
- Comité intégré au comité de direction, si ses décisions sont précisées.
- Accord sous conditions de SORNAVIA pour une réutilisation future, si le retrait et la règle d'accord écrit sont posés.

**Erreurs fréquentes**
- *Gouvernance confiée à la DSI* — la DSI est dépositaire, pas propriétaire des données des ouvrages.
- *DAMA-DMBOK présenté comme une norme ou un logiciel* (`ET-01`).
- *Analyse juridique* (propriété des photos et des plans, responsabilité contractuelle) — non demandée, exclue par l'énoncé.
- *Durée de conservation inventée ou présentée comme légale* — les durées sont données par l'annexe 2.3.
- *Stockage confondu avec archivage* — conserver tout sur les serveurs n'est pas archiver.
- *Liste de principes sans application aux faits* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : données personnelles, finalités, minimisation, conservation limitée, sécurité, en principe | `rgpd` ; F15 § 2 et 4 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de gestion des données, onze domaines, rôles | `dama_dmbok2` ; F07 § 8.2 | en vigueur |
| Propriétaire, intendant, comité, CDO | rôles illustratifs | F07 § 8.1 | notion de cours |
| Qualité, cycle de vie, valeur d'usage | définitions | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.4 – Le tableau de bord du système d'information (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », quatre indicateurs à cinq champs pour le conseil d'administration, reliés aux faits de l'annexe et aux objectifs d'« ARCAVÈNE 2032 ». Limites : pas de revue d'un tableau de bord existant ; aucun coût complet, aucune analyse d'écarts, aucun calcul actualisé.

**Annexes mobilisées** : annexe 2.4 (demande du conseil d'administration ; licences et relevé d'un éditeur ; demandes d'assistance non enregistrées ; interruptions des serveurs de calcul ; projets en retard ; aucun maître d'ouvrage en ligne ; enquête de satisfaction ; position d'un administrateur) ; annexe 1.1 (3 M€ de dépenses du SI, objectifs d'« ARCAVÈNE 2032 ») ; annexe 2.2 (projet de suivi partagé des heures).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Un indicateur de contribution aux objectifs (« ce que rapporte ») avec ses cinq champs, relié à un fait de l'annexe | 0,5 |
| 2 | Un indicateur de performance opérationnelle (disponibilité des serveurs de calcul ou équivalent) avec ses cinq champs | 0,5 |
| 3 | Un indicateur de risque (projets dans les délais ou équivalent) avec ses cinq champs | 0,5 |
| 4 | Un indicateur de coût (taux d'utilisation des licences ou équivalent) avec ses cinq champs, cible reliée au relevé de l'annexe | 0,5 |

**Réponse attendue**

Un **tableau de bord** réunit un petit nombre d'indicateurs reliés aux objectifs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe, pour décider et non pour décrire (F09 § 4 ; F08 § 3). Celui du conseil d'administration répond à sa demande (« voir en une page ce que rapporte, ce que coûte et ce que risque l'informatique ») en équilibrant **performance**, **risques** et **coûts**, sur les axes du tableau de bord prospectif. Quatre indicateurs (0,5 pt chacun) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des maîtres d'ouvrage clients qui suivent leurs ouvrages en ligne** (ce que rapporte l'informatique) | maîtres d'ouvrage ayant accès en ligne aux fiches, aux rapports et aux désordres de leurs ouvrages / maîtres d'ouvrage dont ARCAVÈNE a inspecté au moins un ouvrage dans les trois dernières années × 100 | référentiel des ouvrages et des inspections (OUVRASCOPE) ; comptes d'accès des maîtres d'ouvrage | trimestrielle | 0 % aujourd'hui ; au moins 30 % fin 2029, 100 % en 2032 (troisième objectif d'« ARCAVÈNE 2032 ») | client |
| **Taux de disponibilité des serveurs de calcul** (performance) | heures de fonctionnement des deux serveurs / heures de service prévues (24 h sur 24, 7 jours sur 7, hors maintenance programmée) × 100 | outil de supervision des serveurs, à installer ; journal des interruptions | mensuelle, présentée chaque trimestre | au moins 99,5 % chaque mois et aucune interruption de plus de 4 h (deux jours d'arrêt en novembre 2027, une offre décalée) | processus |
| **Part des projets du SI qui respectent leur calendrier** (risque) | projets du portefeuille dont le dernier jalon prévu a été tenu à moins d'un mois près / projets en cours × 100 | fiche mensuelle de suivi de chaque projet, consolidée par la DSI | mensuelle, présentée chaque trimestre | au moins 80 % fin 2028, contre quatre projets sur sept aujourd'hui ; chaque retard présenté avec ses conséquences et un plan d'action | processus |
| **Taux d'utilisation des licences de calcul et de maquette numérique** (coût) | licences ouvertes au moins une fois au cours des trois derniers mois / licences détenues × 100, par logiciel | journaux des serveurs de licences et relevés des éditeurs ; inventaire des licences tenu par la DSI | mensuelle, présentée chaque trimestre | au moins 90 % fin 2029, contre environ 70 % chez l'éditeur relevé en mars 2028 ; licences inutilisées depuis trois mois rendues ou réaffectées | financier |

Ces indicateurs se lisent ensemble, sur une page : pour chacun, la valeur, la cible, la tendance et un commentaire avec la décision proposée. Les licences pèsent près de la moitié des 3 M€ : leur taux d'utilisation dit si l'informatique « coûte ce qu'elle doit coûter », sans calcul de coût complet. Plusieurs indicateurs supposent d'abord de **mesurer** (supervision des serveurs, enregistrement des demandes d'assistance, fiche de suivi des projets) : la première présentation au conseil peut indiquer « mesure en cours » et la date de la première valeur. Chaque indicateur a un **responsable** (DSI, directrice technique pour le suivi en ligne) et une **action** prévue en cas d'écart à la cible.

**Réponses tolérées**
- Délai moyen de résolution des demandes d'assistance, ou nombre d'incidents bloquants, comme indicateur de performance ou de risque, s'il porte ses cinq champs et prévoit l'enregistrement des demandes (aujourd'hui 300 par mois non enregistrées).
- Taux de satisfaction des utilisateurs (52 % en 2027) comme indicateur de contribution, axe client, avec une cible.
- Part des affaires suivies chaque semaine dans le tableau de bord partagé des heures (question 2.2) comme indicateur de contribution au deuxième objectif.
- Coût des licences par ingénieur ou part des dépenses du SI dans le chiffre d'affaires comme indicateur de coût, s'il est assorti d'une cible et lu sans calcul de coût complet.
- Axe « apprentissage » pour les projets, s'il est justifié.

**Erreurs fréquentes**
- *Indicateurs génériques ou sans cible ni source* (`ET-18`, `JUR-A02`) — « qualité de l'informatique » sans formule.
- *Tableau de bord réduit aux coûts ou aux indicateurs techniques* — il doit équilibrer contribution, performance, risques et coûts (`ET-18`).
- *Coût complet, coûts cachés ou retour sur investissement chiffré* — non demandés.
- *Analyse d'écarts ou procédure budgétaire* — hors programme de l'UE 5.
- *Trop d'indicateurs pour une page* — le conseil a demandé une page.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord, indicateur à cinq champs, axes du tableau de bord prospectif | définitions et méthode | F09 § 4 ; F08 § 3 | notion de cours |
| Disponibilité, projets, coûts des licences | exemples d'indicateurs | F09 § 4.2 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION (12 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la saisie des temps et de la facturation | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2 |
| 3.2 Les risques du système d'information et l'outil d'IA de SENTIVÉA | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.3 La politique de sécurité du système d'information et son pilotage | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3,5 |
| 3.4 La stratégie du système d'information responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale | 3 |
| **Dossier 3 – Auditer, sécuriser et rendre plus responsable le système d'information** |  | **12** |

Répartition indicative : connaissances (audit du SI, apprentissage automatique et IA générative, politique de sécurité et résilience organisationnelle, sobriété numérique et durabilité du SI : items 3.1 a-1, 3.2 b-1, 3.3 a-1 et 3.4 a-1, chacun en partie appliqué au cas) environ 2 points ; analyse des annexes et recommandations environ 10 points, soit environ 83 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 3.1 – L'audit de la saisie des temps et de la facturation (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ». Limites : les étapes de la conduite de la mission, les critères d'audit et la note de synthèse ne sont pas demandés ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun essai technique de sécurité ; l'analyse des dépassements d'heures n'est pas l'objet de l'audit, qui porte sur la fiabilité des heures et des factures.

**Annexes mobilisées** : annexe 3.1 (demande du conseil d'administration, processus en six étapes, constats préalables, convention d'évaluation) et annexe 1.1 (GESTARC commun depuis 2016 pour les temps passés, les budgets d'heures, la facturation et la liaison avec la comptabilité ; logiciel de comptabilité ; tableurs d'agence ; 620 000 heures produites ; plan « ARCAVÈNE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations) et appliqué : audit interne demandé par le conseil d'administration, objectif (fiabilité des heures et des factures produites par GESTARC et ses prolongements) et périmètre (siège et neuf agences, GESTARC, tableurs des agences n° 6 et n° 9, liaison avec la comptabilité) | 0,5 |
| a-2 | Cartographie du processus en six étapes, avec les acteurs, les applications et le point de risque de chaque étape | 0,5 |
| a-3 | Évaluation des risques de chaque étape, qualifiés de forts, moyens ou faibles et justifiés par les constats de l'annexe, qui oriente les travaux | 0,5 |
| a-4 | Trois contrôles internes à tester, chacun rattaché à une étape, avec sa nature (préventif ou détectif, automatisé ou manuel) et la façon de le tester | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (règles internes, bonnes pratiques, référentiel), la gouvernance, la performance, la sécurité et la conformité d'une partie du SI, et qui formule des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne** demandé par le conseil d'administration et conduit par l'auditrice rattachée à la présidente-directrice générale. Son **objectif** est d'apprécier si les heures saisies et les factures produites par GESTARC sont fiables (exactes, complètes, imputées à la bonne affaire, autorisées et traçables) ; son **périmètre** couvre le siège et les neuf agences, GESTARC, les tableurs de facturation des agences n° 6 et n° 9 et la liaison avec le logiciel de comptabilité (a-1). L'enjeu est double : facturer justement les clients, et donner au plan « ARCAVÈNE 2032 » une mesure fiable des dépassements, qu'on ne peut pas réduire de moitié si on ne les mesure pas correctement. L'audit ne porte ni sur les comptes ni sur l'analyse des dépassements eux-mêmes.

**Cartographie du processus et évaluation des risques** (a-2, a-3) :

| Étape | Acteurs | Application | Risque principal (annexe 3.1 C) | Niveau |
|---|---|---|---|---|
| 1. Ouverture de l'affaire et budget d'heures | chef de projet ; en fait, environ 120 autres salariés peuvent modifier les budgets | GESTARC | budget modifié sans autorisation ni accord du client, sans trace : les heures sont comparées à un budget faux et les dépassements sont masqués | **fort** : droits très larges, aucune validation, seul le dernier budget est conservé |
| 2. Saisie des temps | chaque salarié | GESTARC | heures inexactes (saisies de mémoire en fin de mois) ou saisies sur une autre affaire que celle travaillée | **fort** : environ 40 % des heures de mars saisies dans les trois derniers jours ouvrés, un salarié sur deux en fin de mois ; 9 affaires sur 60 ont reçu des heures d'une autre affaire, soit environ une sur sept |
| 3. Validation des temps | chef de projet ; en fait, l'assistante dans deux agences | GESTARC | validation sans examen réel, ou faite par une autre personne sous le compte du chef de projet : le contrôle censé corriger l'étape 2 ne fonctionne pas, et il n'est pas imputable | **fort** dans les deux agences où le compte est partagé ; **moyen** ailleurs (un chef de projet sur trois valide en bloc la veille de la clôture) |
| 4. Clôture mensuelle | service comptable du siège | GESTARC | heures modifiées après coup | **faible** : la clôture verrouille le mois ; la faiblesse est en amont, puisque la saisie d'une semaine passée reste ouverte jusqu'à la clôture sans alerte |
| 5. Facturation à l'avancement | chef de projet, directeur d'agence | GESTARC ; tableur et ressaisie dans les agences n° 6 et n° 9 | facture erronée ou en double : avancement déclaratif non vérifié ; calcul hors de GESTARC puis ressaisie | **fort** dans les agences n° 6 et n° 9 (double facturation en 2027) ; **moyen** ailleurs (avancement validé par le directeur d'agence) |
| 6. Liaison avec la comptabilité | automatique, service comptable | GESTARC, logiciel de comptabilité | factures non transmises ou transmises deux fois, sans que personne le voie | **moyen** : 14 factures non transmises en janvier 2028, découvertes un mois plus tard ; transmission automatique, mais aucun rapprochement |

Cette évaluation **oriente les travaux** : l'auditrice concentre ses sondages sur la gestion des budgets d'heures (étape 1), la saisie et la validation (étapes 2 et 3) et la facturation des agences n° 6 et n° 9 (étape 5), puis vérifie la liaison avec la comptabilité ; la clôture est revue légèrement.

**Trois contrôles internes à tester** (a-4) :

| Contrôle attendu | Étape | Nature | Comment le tester |
|---|---|---|---|
| Droit de modifier un budget d'heures réservé au chef de projet de l'affaire, toute hausse étant validée par le directeur d'agence au vu de l'accord du client, et historique des budgets conservé (qui, quand, pourquoi) | 1 | préventif ; automatisé (droits et circuit de validation dans GESTARC) et manuel (validation) | rapprocher la liste des comptes autorisés à modifier les budgets de la liste des chefs de projet ; sur un échantillon d'affaires dont le budget a augmenté en 2027 et 2028, rechercher l'accord du client et la validation ; vérifier qu'un historique existe |
| Saisie hebdomadaire contrôlée et validation nominative : relance automatique des saisies manquantes le lundi midi, saisie d'une semaine passée limitée et signalée, validation chaque semaine par le chef de projet avec son propre compte | 2 et 3 | préventif et détectif ; semi-automatisé | analyser, dans les journaux de GESTARC, l'écart entre la semaine travaillée et la date de saisie, et la date des validations (validations en bloc la veille de la clôture) ; observer qui valide dans les deux agences concernées ; sur un échantillon d'affaires, rapprocher les heures saisies des livrables et des comptes rendus de réunion pour repérer les heures saisies sur une autre affaire |
| Rapprochement, avant chaque clôture, du nombre et du montant des factures validées dans GESTARC et de celles reçues par le logiciel de comptabilité, avec traitement des écarts ; factures établies uniquement dans GESTARC, qui refuse deux factures pour la même situation d'une affaire | 5 et 6 | détectif (rapprochement), manuel ou automatisé ; préventif (contrôle d'unicité) | refaire le rapprochement sur plusieurs mois, dont janvier 2028 ; dans les agences n° 6 et n° 9, comparer les factures du tableur et celles de GESTARC et rechercher les doublons ; vérifier la preuve des rapprochements (qui, quand, écarts traités) |

Aujourd'hui, ces contrôles n'existent pas ou ne fonctionnent pas : l'auditrice en constate d'abord l'absence ou la faiblesse de conception, puis mesure par sondage l'étendue des écarts. Elle recommande ; elle ne corrige pas elle-même les droits ni les factures.

**Réponses tolérées**
- Cartographie sous forme de schéma ou de diagramme de flux ; étapes 3 et 4 réunies, si le risque de la validation reste identifié.
- Autres qualifications justifiées par les constats : risque de l'étape 3 fort partout (le contrôle clé ne fonctionne pas), risque de l'étape 6 fort (factures perdues sans détection), risque de l'étape 5 moyen dans les agences n° 6 et n° 9 si la double facturation est vue comme un cas isolé.
- Autres contrôles justes : revue semestrielle des droits de GESTARC par les directeurs d'agence ; vérification de la vraisemblance de l'avancement par le directeur d'agence au vu des heures consommées et des livrables ; interdiction des comptes partagés et mot de passe personnel ; contrôle des heures saisies sur une affaire close ou épuisée.
- Un seul contrôle par ligne du tableau, avec sa nature et la façon de le tester, suffit pour l'item a-4.

**Erreurs fréquentes**
- *Conduite de la mission développée* (lettre de mission, calendrier, restitution) alors qu'elle n'est pas demandée, au détriment de la cartographie et des contrôles (`JUR-T07`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers les écritures et les règles comptables (`ET-34`).
- *Analyse des dépassements d'heures* (causes, activités, agences) au lieu de la fiabilité de la saisie — hors de la question.
- *Risques non qualifiés*, ou qualifiés sans s'appuyer sur les constats de l'annexe (`JUR-T08`).
- *Contrôles cités sans nature ni façon de les tester*, ou sans lien avec une étape du processus (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, objectif, périmètre, analyse des risques qui oriente le programme de travail | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles applicatifs (saisie, interfaces), préventifs et détectifs, manuels et automatisés | F10 § 2 | notion de cours |
| Habilitations et traçabilité | moindre privilège, revue des droits, séparation des tâches, piste d'audit | F10 § 3.1 et § 3.2 | notion de cours |

---

### 3.2 – Les risques du système d'information et l'outil d'IA de SENTIVÉA (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : RGPD et AI Act en principe, sans analyse juridique ni classement de l'outil ; aucun essai technique de sécurité, aucun paramétrage ; aucune analyse d'impact chiffrée ; aucun droit du travail ni de la propriété intellectuelle.

**Annexes mobilisées** : annexe 3.2 (quatre situations, proposition et essai de SENTIVÉA), annexe 3.3 (attaque de l'agence n° 4, pour le maître d'ouvrage et pour les limites de l'outil), annexe 3.5 (RGPD, AI Act) et annexe 1.1 (messagerie et bureautique en nuage, GESTARC, serveurs de fichiers des agences, logiciels achetés par les agences, 480 salariés).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Risque du SI défini (événement redouté, causes, conséquences) ; deux risques formulés comme des événements redoutés, appuyés sur l'annexe, avec leurs dimensions réglementaire, éthique et technologique | 0,5 |
| a-2 | Deux autres risques, formulés et analysés de la même façon | 0,5 |
| a-3 | Un traitement concret et proportionné pour chacun des quatre risques, relié à ses causes | 1 |
| b-1 | Outil relevant de l'apprentissage automatique (et non de l'IA générative) ; apports pour détecter et prévenir les risques, appuyés sur l'essai (compte compromis, copie massive, opérations sensibles liées à la fraude et aux budgets) | 0,5 |
| b-2 | Limites : faux positifs (environ 600 alertes en quatre semaines, une vingtaine utiles), rythmes de travail atypiques, moyens de traitement, explicabilité et dépendance, outil qui ne remplace pas les mesures de base ; IA non infaillible | 0,5 |
| b-3 | Dimension éthique au regard des données des salariés (score individuel affiché aux directeurs d'agence, blocage automatique, conservation de cinq ans et réutilisation par l'éditeur, information des salariés, RGPD et AI Act en principe) et conditions pour retenir l'outil | 0,5 |

**Réponse attendue**

*3.2 a) – Quatre risques et leur traitement*

Un **risque du SI** est un événement redouté, dont la survenue est incertaine, qui affecterait les objectifs de l'organisation ; on le décrit par ses causes, l'événement et ses conséquences, puis on l'évalue et on le traite (réduire, transférer, éviter, accepter). Le programme demande d'en intégrer trois **dimensions** : **réglementaire** (obligations légales et contractuelles), **éthique** (responsabilité envers les clients, les usagers des ouvrages et les salariés, au-delà de la règle), **technologique** (vulnérabilités, comportement des outils) (a-1).

| Événement redouté | Dimension réglementaire | Dimension éthique | Dimension technologique |
|---|---|---|---|
| **R1. Des données de clients collées dans un outil d'IA générative public sont réutilisées ou divulguées, ou une formule fausse produite par l'outil passe dans une note de calcul** (environ 150 utilisateurs en une semaine) | confidentialité des plans et des données confiés par les clients ; RGPD en principe si des noms ou des contacts sont saisis ; AI Act en principe : ARCAVÈNE doit assurer un niveau suffisant de maîtrise de l'IA de son personnel depuis le 2 février 2025, or personne n'est formé (annexe 3.5) | l'ingénieur qui signe une note de calcul répond de la sécurité d'un ouvrage public et de ses usagers ; utiliser les données d'un client à son insu manque de loyauté envers lui | l'IA générative produit un contenu plausible mais non garanti exact (la formule fausse « très bien présentée ») ; les textes saisis peuvent servir à améliorer le service ; outils hors du SI, sans contrat ni trace |
| **R2. Un logiciel installé sans validation ou non mis à jour sert de porte d'entrée à un attaquant, qui se propage sur le réseau** (environ 90 logiciels non validés, 25 sans mises à jour de sécurité) | obligation de protéger les données personnelles par des mesures de sécurité appropriées (RGPD en principe) et les données confiées par les clients | dimension plus faible : chacun engage l'entreprise et ses collègues par ses installations ; la réactivité des agences ne peut pas se payer de la sécurité de tous | droits d'administrateur pour tous les salariés ; logiciels sans mises à jour ; aucun inventaire tenu par le siège avant mars 2028 ; propagation possible d'un rançongiciel, comme à l'agence n° 4 |
| **R3. Une fraude à l'usurpation d'un fournisseur fait partir un virement vers un compte frauduleux** (trois tentatives, une réussie : 40 k€, la moitié perdue) | dimension plus faible : l'annexe ne donne aucune obligation particulière ; les coordonnées bancaires des fournisseurs sont des données dont l'intégrité doit être protégée ; ARCAVÈNE, victime d'une escroquerie, peut porter plainte dans le cadre de la gestion de l'incident | ne pas faire porter la faute à la seule comptable, que l'organisation laisse seule face au risque ; loyauté envers le vrai sous-traitant, qui attend son paiement | courriels qui imitent la signature et le ton, rendus plus crédibles par l'IA générative ; une seule personne modifie les coordonnées et prépare les virements, sans vérification par un autre canal |
| **R4. Un maître d'ouvrage cesse de confier ses ouvrages à ARCAVÈNE, faute de garanties sur la protection de ses données, ou ARCAVÈNE ne peut pas tenir l'engagement de le prévenir d'un incident dans les 24 heures** | engagements de confidentialité et, demain, questionnaire de sécurité et engagement de prévenir sous 24 heures dans les contrats ; contacts du client protégés par le RGPD en principe | transparence envers un client de vingt ans, qui a appris l'attaque par la presse locale alors que ses plans étaient sur le serveur attaqué | plans dispersés sur dix serveurs, accès larges, aucune détection ni procédure d'incident : ARCAVÈNE ne sait aujourd'hui répondre à aucune de ses questions |

(a-1 pour deux risques, a-2 pour les deux autres.)

**Traitements** (a-3) :
- *R1* — **réduire** : une charte d'usage de l'IA, courte, qui interdit de saisir des données de clients ou des données personnelles dans un outil public et rend obligatoire la vérification humaine de tout calcul ou texte produit par une IA (la note de calcul reste vérifiée et signée par un ingénieur) ; un outil d'IA générative sous contrat, dont les données ne sont pas réutilisées, pour les usages utiles (rédaction, traduction) ; une formation à la maîtrise de l'IA de tous les utilisateurs ; un suivi des usages.
- *R2* — **réduire** : retirer les droits d'administrateur des postes ; un catalogue de logiciels validés, installés par la DSI ou en libre-service, avec une procédure de demande rapide pour garder la réactivité des agences ; désinstaller ou remplacer les 25 logiciels sans mises à jour ; un inventaire tenu à jour.
- *R3* — **réduire** et **transférer en partie** : toute demande de changement de coordonnées bancaires vérifiée par un appel au numéro déjà connu du fournisseur, jamais à celui du courriel ; séparer la modification des coordonnées et la préparation des virements entre deux personnes ; sensibiliser le service comptable aux courriels d'usurpation ; une cyberassurance peut couvrir une partie de la perte, en principe, sans dispenser des mesures.
- *R4* — **réduire** : répondre sans attendre au maître d'ouvrage, avec transparence (ce qui s'est passé, les mesures prises, où sont ses données et qui y accède) ; recenser les données des clients et limiter leur accès aux salariés de l'affaire ; une procédure de gestion des incidents qui prévoit l'information des clients concernés ; ne prendre dans les contrats que des engagements qu'ARCAVÈNE peut tenir, appuyés sur la politique de sécurité (question 3.3).

*3.2 b) – L'outil d'IA de SENTIVÉA*

L'outil relève de l'**apprentissage automatique**, et non de l'IA générative : il apprend, à partir des journaux, le comportement habituel de chaque compte, puis attribue un degré d'anomalie aux nouvelles connexions et opérations ; il ne produit pas de contenu (F13 § 1).

**Apports** (b-1) :
- Il détecte ce que personne ne voyait : pendant l'essai, une connexion à la messagerie depuis l'étranger avec le compte d'une assistante dont le mot de passe avait été volé, et la copie de 15 000 fichiers de plans sur une clé USB la veille d'un départ.
- Il surveille les **opérations sensibles** liées aux autres risques : un changement de coordonnées bancaires (R3), une modification de budget d'heures (question 3.1), une copie massive de fichiers (R4).
- Il travaille en continu, sur tous les comptes, ce qu'un informaticien à mi-temps ne peut pas faire ; il aurait pu signaler la connexion nocturne avec le compte du stagiaire parti, avant le chiffrement du serveur de l'agence n° 4.

**Limites** (b-2) :
- *Trop d'alertes* : environ 600 en quatre semaines, soit environ 150 par semaine, pour une vingtaine d'utiles, environ une sur trente ; l'alerte utile se perd dans le bruit.
- *Un « habituel » mal adapté au métier* : les calculs lancés la nuit, les connexions des inspecteurs depuis les chantiers et le travail du service comptable les jours de clôture sont normaux chez ARCAVÈNE ; l'outil les signale.
- *Personne pour répondre* : M. ESCALDAS, seul, à mi-temps et aux heures de bureau ; l'attaque de l'agence n° 4 a commencé un vendredi à 22 h 40. Une détection sans réponse ne protège pas.
- *Un complément, pas un remède* : l'IA n'est pas infaillible ; elle ne remplace ni la fermeture des comptes des partants, ni la double authentification des accès à distance, ni les sauvegardes hors ligne ; ses alertes sont difficiles à expliquer, et ARCAVÈNE dépendrait de l'éditeur.

**Dimension éthique au regard des données des salariés** (b-3) :
- *Le score de risque de chaque salarié*, recalculé chaque jour et affiché aux directeurs d'agence, transforme un outil de sécurité en outil de surveillance et d'appréciation des personnes ; il stigmatiserait d'abord ceux dont le travail est atypique (ingénieurs qui calculent la nuit, inspecteurs), ce qui est un biais ; dans une SCOP dont les salariés sont associés, il ruinerait la confiance.
- *Le blocage automatique* d'un compte décide sans humain : un inspecteur bloqué sur un chantier ou le service comptable bloqué un jour de clôture ; toute mesure lourde doit rester une décision humaine.
- *Les données* : les journaux de connexion sont des données personnelles des salariés. En principe (RGPD, annexe 3.5), ils ne sont traités que pour la finalité de sécurité, limités au nécessaire, conservés pendant une durée limitée fixée par ARCAVÈNE, protégés, et les salariés sont informés ; une conservation de cinq ans et une réutilisation par l'éditeur pour ses propres besoins vont à l'encontre de ces principes.
- *L'AI Act*, en principe : ARCAVÈNE, qui utiliserait l'outil, doit assurer un niveau suffisant de maîtrise de l'IA des personnes qui l'exploitent ; aucun classement de l'outil n'est attendu.

**Conditions pour le retenir** (b-3) : d'abord les mesures de base (comptes fermés au départ, double authentification des accès à distance, sauvegardes hors ligne) ; un usage limité à la sécurité, sans score individuel affiché aux managers ; pas de blocage automatique, ou seulement une mesure légère et réversible (nouvelle authentification demandée) dans des cas sans ambiguïté, toute autre décision restant humaine ; une durée de conservation courte fixée par ARCAVÈNE et l'interdiction contractuelle de réutiliser les journaux ; l'information des salariés ; un traitement des alertes organisé, y compris la nuit et le week-end (astreinte ou prestataire de surveillance) ; un second essai qui intègre les rythmes du métier, avec un objectif de part d'alertes utiles ; la formation de ceux qui exploitent l'outil.

**Réponses tolérées**
- Autres risques justes tirés de l'annexe 3.2 A, si chacun est formulé comme un événement et analysé dans les trois dimensions : erreur dans un ouvrage due à un calcul vérifié par une IA (R1 scindé en deux), arrêt d'activité d'une agence par un rançongiciel entré par un logiciel non validé.
- Une dimension présentée comme faible ou sans objet pour un risque, si cela est justifié.
- Refus argumenté de l'outil à ce stade (aucun moyen de traiter les alertes), si les apports sont reconnus et les conditions d'une adoption ultérieure indiquées.
- Mention d'une analyse comportementale des utilisateurs ou d'une surveillance des événements de sécurité, citées en principe.
- Remarque que le score individuel affiché aux managers rapprocherait l'outil des usages d'évaluation des salariés, soumis à des obligations plus fortes puisque les obligations dépendent du niveau de risque (annexe 3.5), à condition que l'outil ne soit pas classé.

**Erreurs fréquentes**
- *Risque formulé comme un manque* (« pas de charte ») et non comme un événement redouté ; *dimensions juxtaposées sans faits de l'annexe* (`JUR-T01`).
- *Traitements techniques détaillés* (paramétrage, outils nommés) — non attendus (`JUR-T12`).
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`) ; *IA présentée comme infaillible*, ou *apports sans limites*, ou l'inverse (`ET-19`).
- *Analyse juridique* (bases légales, droits des personnes, sanctions) ou *classement de l'outil au regard de l'AI Act* — non attendus.
- *Surveillance des salariés acceptée sans discussion*, au motif de la sécurité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques du SI et traitements | événement redouté, dimensions, réduire, transférer, éviter, accepter ; shadow IT ; usurpation et changement de coordonnées bancaires | F12 § 0, § 3 et § 5 | notion de cours |
| IA de détection et IA générative | apprentissage automatique, hallucination, confidentialité, faux positifs, biais, explicabilité, charte d'usage | F13 § 1 à § 4 | notion de cours |
| AI Act | approche par les risques, maîtrise de l'IA du personnel | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | en vigueur ; application générale depuis le 02/08/2026 |
| RGPD | finalité, minimisation, durée de conservation limitée, sécurité, information des personnes | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – La politique de sécurité du système d'information et son pilotage (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ». Limites : aucun paramétrage d'équipement, aucune démarche de reconnaissance formelle d'une norme ; l'organisation de la DSI n'est pas à traiter ; aucune analyse juridique ; NIS 2 n'est pas un thème.

**Annexes mobilisées** : annexe 3.3 (chronologie du rançongiciel, note de la présidente-directrice générale), annexe 3.2 (pour les risques à couvrir), annexe 3.5 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (siège et neuf agences, conseil d'administration de 12 membres, comité de direction, douze informaticiens dont quatre en agence, référents informatiques, SI).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction : objectifs, périmètre, principes, organisation, règles, contrôle ; distincte de la charte) et résilience organisationnelle définie, appliquées à ARCAVÈNE | 0,5 |
| a-2 | Principes (CID et traçabilité appliqués, socle commun à tous les sites, approche par les risques, moindre privilège, règles courtes) et périmètre (siège, neuf agences, toutes les applications, les données des clients et des salariés, les personnes), justifiés par l'annexe | 0,5 |
| a-3 | Engagements du siège (sauvegardes avec copie hors ligne et restauration éprouvée, comptes, accès à distance, logiciels validés, incidents, sensibilisation), chacun relié à un fait | 0,5 |
| a-4 | Engagements des agences (application du socle sous la responsabilité du directeur d'agence, départs signalés, achats et installations validés, référent relais, signalement des incidents, exercices) | 0,5 |
| a-5 | Résilience organisationnelle : objectifs de deux jours ouvrés et d'une journée de travail traduits en exigences, chaîne de décision et cellule de crise, fonctionnement dégradé, exercices, signalement de la violation de données en principe | 0,5 |
| b-1 | Instances et leur rôle (conseil d'administration, comité de direction, comité de sécurité, responsable de la sécurité, référents) et revue annuelle de la politique, présentée au conseil d'administration | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux faiblesses de l'annexe | 0,5 |

**Réponse attendue**

*3.3 a) – La politique de sécurité du système d'information d'ARCAVÈNE*

La **politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité de l'organisation, son périmètre, ses principes, l'organisation des responsabilités, les règles à respecter et le dispositif de contrôle ; elle est déclinée en une charte opposable aux utilisateurs et en procédures. Elle ne se confond pas avec la charte informatique, qui n'en est qu'une déclinaison (F12 § 1). La **résilience organisationnelle** est la capacité de l'organisation à anticiper une crise, à l'absorber en maintenant ses activités essentielles, puis à revenir à la normale et à en tirer les leçons ; elle tient autant aux décisions, aux rôles et aux procédures qu'à la technique (a-1). Chez ARCAVÈNE, qui n'a jamais écrit de PSSI et dont la charte de 2014 ignore le nuage et l'IA, la politique doit être soumise au conseil d'administration de septembre 2028.

**Principes** (a-2) :
1. **Confidentialité, intégrité, disponibilité et traçabilité**, appliquées au métier : confidentialité des plans confiés par les clients (maître d'ouvrage de l'annexe 3.2) ; intégrité des notes de calcul et des heures ; disponibilité des plans et des notes de calcul, sans lesquels une agence s'arrête (deux semaines à l'agence n° 4) ; traçabilité de chaque action par un compte nominatif (compte du stagiaire, comptes partagés).
2. **Un socle commun obligatoire** pour le siège et les neuf agences, que chaque agence peut renforcer mais jamais alléger : il remplace les règles propres à chaque agence (sauvegardes faites « quand il y pense », accès à distance par simple mot de passe dans trois agences).
3. **Une approche par les risques et proportionnée** : les priorités découlent de l'analyse des risques (question 3.2) et sont revues chaque année ; ISO/IEC 27001:2022 sert de cadre de référence, en principe, sans démarche de reconnaissance formelle.
4. **Le moindre privilège** : chacun n'a que les droits utiles à son travail (droits d'administrateur généralisés, accès de tous à tout le serveur de l'agence).
5. **Des règles courtes, connues et appliquées** par tous, salariés, stagiaires et prestataires, comme le demandent les associés (« pas de classeur que personne ne lit »).

**Périmètre** (a-2) : le siège et les neuf agences ; toutes les applications, communes ou achetées par les agences (GESTARC, logiciels de calcul et de maquette, application d'inspection et tablettes, serveurs de fichiers et de calcul, messagerie et bureautique en nuage, tableurs, outils d'IA) ; les données des clients (plans, notes de calcul, rapports) et les données personnelles des salariés et des contacts ; toutes les personnes qui accèdent au SI, y compris à distance et depuis les chantiers.

**Engagements du siège** (a-3), portés par la DSI :
- sauvegarder chaque jour tous les serveurs, avec une copie déconnectée du réseau, et tester la restauration de chaque serveur au moins une fois par an (disque relié au serveur chiffré lui aussi, dernière copie hors ligne de trois mois) ;
- gérer les comptes de façon centralisée : création et fermeture liées aux arrivées et aux départs, y compris des stagiaires, signalés par la direction des ressources humaines (compte du stagiaire parti en septembre 2027) ;
- protéger tout accès à distance et la messagerie par une double authentification, en principe et sans paramétrage détaillé ;
- tenir le catalogue des logiciels validés et leurs mises à jour ;
- organiser la détection et la gestion des incidents, avec un numéro unique et une astreinte (le directeur de l'agence n° 4 ne savait pas qui prévenir) ;
- refondre la charte, intégrant le nuage et l'IA, et sensibiliser chaque année tous les salariés.

**Engagements des agences** (a-4), sous la responsabilité de chaque directeur d'agence :
- appliquer le socle commun et en rendre compte lors de la revue annuelle ;
- signaler sans délai les arrivées et les départs, stagiaires compris ;
- ne plus acheter ni installer de logiciel sans validation, par une procédure rapide qui garde leur réactivité ;
- désigner le référent informatique comme relais de la sécurité, avec un temps prévu ;
- faire signer la charte et suivre la sensibilisation à tous leurs salariés ;
- signaler immédiatement tout incident et participer aux exercices ;
- limiter l'accès aux données des clients aux salariés de l'affaire.

**Résilience organisationnelle** (a-5) :
- *Des objectifs fixés par le métier* : une agence ne doit pas rester plus de deux jours ouvrés sans ses plans et ses notes de calcul (durée maximale d'interruption) ni perdre plus d'une journée de travail (perte de données maximale admissible) ; d'où une sauvegarde au moins quotidienne, une copie hors ligne et une restauration éprouvée en moins de deux jours, contre deux semaines d'arrêt et trois mois de travail perdus en février 2028.
- *Une chaîne de décision écrite et une cellule de crise* (présidente-directrice générale, DSI, responsable de la sécurité, directeur d'agence concerné, directrice technique, direction administrative et financière) : qui isole le serveur (le référent ou l'informaticien, immédiatement), qui prévient les clients, qui décide face à une rançon (la présidente-directrice générale ; le principe est de ne pas payer), qui signale l'incident.
- *Le signalement* : la copie des comptes rendus d'entretien des salariés et du fichier des contacts des clients est une violation de données ; en principe, elle est consignée dans le registre des violations et notifiée à l'autorité de contrôle dans les 72 heures si elle présente un risque pour les personnes (annexe 3.5) ; les clients concernés sont informés selon leurs contrats.
- *Un fonctionnement dégradé préparé* : comment poursuivre les affaires urgentes sans le serveur de l'agence (copie de secours consultable depuis une autre agence, priorités entre affaires).
- *Des exercices annuels* : perte simulée du serveur d'une agence, restauration réelle, retour d'expérience. ISO 22301:2019 peut servir de cadre de référence, en principe.

*3.3 b) – Le pilotage de la politique*

**Instances et rôles** (b-1) :

| Instance ou acteur | Rôle dans la politique |
|---|---|
| Conseil d'administration | approuve la PSSI en septembre 2028, reçoit chaque année le bilan de la sécurité et les indicateurs ; en rend compte aux associés |
| Comité de direction | porte la politique, arbitre les moyens et les dérogations importantes, suit les indicateurs chaque trimestre |
| Comité de sécurité du SI (DSI, responsable de la sécurité, directeur des agences, directrice technique, directrice administrative et financière, directeur des ressources humaines, un représentant des référents) | chaque mois au début, puis chaque trimestre : suit les incidents, le plan d'action et l'application du socle dans les agences, prépare la revue annuelle |
| Responsable de la sécurité du SI | pilote la politique au quotidien, conduit l'analyse des risques, la gestion des incidents, la sensibilisation et les exercices ; son temps à mi-temps est à revoir |
| Directeurs d'agence et référents | appliquent le socle dans leur agence et font remonter les incidents et les difficultés |

**Revue** (b-1) : une revue annuelle, conduite par le responsable de la sécurité à partir des indicateurs, des incidents, des exercices et, le cas échéant, d'un audit interne ; présentée au comité de direction, puis au conseil d'administration ; une revue anticipée après tout incident grave ou tout changement important (passage au nuage, nouvel outil d'IA) ; la politique est versionnée et améliorée à chaque cycle, dans l'esprit de l'amélioration continue d'ISO/IEC 27001:2022.

**Deux indicateurs** (b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de restaurations réussies dans les délais | restaurations de serveurs réussies en moins de deux jours ouvrés avec moins d'une journée de données perdues / restaurations testées | registre des tests de restauration tenu par la DSI | trimestrielle | 100 %, chacun des dix serveurs de fichiers étant testé au moins une fois par an | processus |
| Taux de sites conformes au socle commun | sites (siège et agences) dont la revue annuelle constate le respect de toutes les règles du socle / 10 sites | revue annuelle de sécurité (auto-évaluation des agences vérifiée par le responsable de la sécurité) | annuelle | 10 sur 10 fin 2029 | gouvernance |

**Réponses tolérées**
- Autres indicateurs complets et reliés à l'annexe : part des salariés sensibilisés dans l'année (axe apprentissage) ; délai moyen de fermeture du compte d'un salarié ou d'un stagiaire parti (cible : le jour du départ) ; part des accès à distance protégés par une double authentification (cible 100 %) ; part des logiciels installés figurant au catalogue.
- Responsable de la sécurité rattaché à la présidente-directrice générale ou à la DSI, si son rôle et ses moyens sont précisés.
- Politique présentée en axes ou en chapitres, si les principes, le périmètre, les engagements du siège et des agences et la résilience y figurent.
- Mention des notions de plan de continuité et de plan de reprise pour présenter la résilience, si elles ne sont pas confondues.
- Recommandation de consigner dès maintenant l'incident de février dans le registre des violations et d'apprécier, en principe, s'il faut encore le notifier, sans analyse juridique.
- Effacement sécurisé des données des clients avant toute sortie d'une station ou d'un disque (reprise, don, mise au rebut), présenté comme un engagement du siège.

**Erreurs fréquentes**
- *PSSI confondue avec la charte informatique* (`ET-27`) ; *politique réduite à des mesures techniques* (`JUR-T12`).
- *Engagements génériques*, sans lien avec le rançongiciel de l'agence n° 4, les sauvegardes et le compte du stagiaire (`JUR-T08`).
- *Indicateurs incomplets* (sans source, fréquence ou cible) ou *génériques* (`ET-18`).
- *Plan de continuité et plan de reprise confondus*, ou objectifs de reprise inversés (`ET-02`, `ET-03`).
- *Démarche de reconnaissance formelle d'une norme* ou *organisation de la DSI* développées — non attendues.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| PSSI | objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle ; charte ; acteurs | F12 § 1 | notion de cours |
| Continuité et résilience | durée maximale d'interruption, perte de données maximale, sauvegardes hors ligne, exercices, gestion de crise | F12 § 4 et § 5 | notion de cours |
| ISO/IEC 27001:2022 | norme d'exigences d'un système de management de la sécurité de l'information, approche par les risques, amélioration continue | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | norme d'exigences d'un système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | violation de données, registre, notification en 72 heures | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – La stratégie du système d'information responsable (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun chiffrage ; aucun cadre de durabilité appliqué à ARCAVÈNE ; normes environnementales techniques seulement illustratives.

**Annexes mobilisées** : annexe 3.4 (serveurs de calcul, stations graphiques, maquettes, absence de mesure, attentes des associés et des clients publics), annexe 3.5 (loi REEN, RGESN) et annexe 1.1 (deux serveurs de calcul au siège, stations graphiques, serveurs de fichiers dans chaque agence, objectifs 3 et 4 d'« ARCAVÈNE 2032 », 310 associés, clients pour moitié des collectivités).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Sobriété numérique (questionner le besoin avant l'efficacité, pas seulement l'énergie) et durabilité du SI (impact réduit sur tout le cycle de vie, fabrication comprise, et effets sociaux) définies ; stratégie reliée au quatrième objectif d'« ARCAVÈNE 2032 » et intégrée à la gouvernance du SI | 0,5 |
| a-2 | Principe appliqué au calcul (capacité existante mieux utilisée, variantes au juste besoin avant tout troisième serveur), justifié par l'annexe | 0,5 |
| a-3 | Principe appliqué aux stations graphiques (durée de vie allongée, équipement adapté à l'usage, réemploi tracé), justifié par l'annexe | 0,5 |
| a-4 | Principe appliqué aux maquettes (ne conserver que l'utile : versions, doublons, règle de deux ans appliquée), justifié par l'annexe | 0,5 |
| b-1 | Réponse aux associés (charte des valeurs, association aux décisions, conditions de travail des projeteurs, réemploi solidaire) et aux clients publics (politique écrite, engagements et indicateurs mesurés, sans affichage non vérifié) | 0,5 |
| b-2 | Exigences mobilisables en principe : loi REEN (sensibilisation, limitation du renouvellement, écoconception, centres de données) et stratégie des collectivités de plus de 50 000 habitants, RGESN pour le futur suivi numérique des ouvrages ; RSE intégrée à la gouvernance | 0,5 |

**Réponse attendue**

*3.4 a) – Trois principes de durabilité et de sobriété*

La **sobriété numérique** consiste à questionner le besoin avant de chercher l'efficacité : renoncer à un usage, à un équipement ou à une donnée inutiles, dimensionner au juste besoin ; elle ne se réduit pas aux économies d'énergie. La **durabilité du SI** vise à réduire son impact environnemental sur tout son cycle de vie, de la fabrication des équipements, souvent le premier poste, à leur fin de vie, en passant par l'usage, et à en assumer les effets sociaux (F14 § 1 et § 3) (a-1). La stratégie répond au quatrième objectif d'« ARCAVÈNE 2032 » ; elle est intégrée aux décisions du SI (achats, projets, règles de conservation), et non ajoutée à côté. Elle commence par mesurer : ARCAVÈNE ne dispose aujourd'hui d'aucun chiffre.

**Trois principes** :

| Principe | Domaine | Faits de l'annexe 3.4 | Application |
|---|---|---|---|
| **Calculer au juste besoin avant d'ajouter de la capacité** (sobriété) (a-2) | calcul | serveurs occupés à environ 90 % la nuit et à environ 10 % le jour ; une dizaine de variantes complètes pour en retenir une ; calcul complet relancé à chaque petite modification ; troisième serveur demandé pour 2029 | utiliser la capacité libre le jour (calculs planifiés et étalés), dégrossir les variantes par des modèles simplifiés avant le calcul complet, recalculer seulement ce qui change ; le troisième serveur n'est décidé qu'après ces mesures, si le besoin demeure |
| **Allonger la durée de vie et adapter l'équipement à l'usage** (durabilité) (a-3) | stations graphiques | 240 stations renouvelées tous les trois ans, soit environ 80 par an, quel que soit leur état ; 90 ne servent qu'à la bureautique et à la consultation ; logiciels compatibles avec des stations de cinq ans ; reprise opaque | renouveler selon l'état et le besoin, avec une durée cible de cinq ans, soit environ 50 achats par an au lieu de 80, environ 40 % de moins ; à leur renouvellement, remplacer les 90 stations peu sollicitées par des postes ordinaires ; mettre à niveau plutôt que remplacer ; donner une seconde vie tracée aux stations réformées (réemploi après effacement sécurisé des données des clients, puis recyclage contrôlé) |
| **Ne conserver que ce qui est utile** (sobriété des données) (a-4) | maquettes | environ 20 To de maquettes sur 30 To ; 25 versions complètes par ouvrage, sur la station et sur le serveur ; règle de destruction à deux ans jamais appliquée ; copies complètes chaque semaine ; disques achetés par six agences | une version de référence par étape clé au lieu d'une copie complète à chaque enregistrement, sans double copie station et serveur ; appliquer la règle de deux ans déjà fixée ; ne copier chaque semaine que ce qui a changé ; arrêter les achats de disques |

*3.4 b) – Les attentes des associés et des clients, et les exigences mobilisables*

**Les associés** (b-1) : la stratégie traduit leur charte des valeurs (« ouvrages durables et sobres en matériaux ») dans leur propre outil de travail : « des ponts pour cent ans » appellent des stations gardées plus longtemps. Elle est présentée en réunions d'associés et approuvée par le conseil d'administration, avec un bilan annuel, et des associés volontaires participent à un groupe du numérique responsable. Son volet social répond au projeteur : allonger la durée de vie ne doit pas ralentir le travail ; les stations les plus récentes vont aux usages de calcul et de maquette les plus lourds. Le don des stations réformées à des lycées professionnels de la métropole, proposé par deux associés, donne une seconde vie aux équipements et une dimension solidaire à la stratégie.

**Les clients publics** (b-1) : ARCAVÈNE rédige une politique de numérique responsable courte, qu'elle joint à ses offres : ses engagements (durée de vie des stations, sobriété du calcul et des données, réemploi), ses premières actions et des indicateurs qu'elle mesure réellement (durée de vie moyenne des stations, volume de données stocké, part des équipements réemployés). Elle n'affiche aucun chiffre d'empreinte qu'elle n'a pas mesuré : un engagement non vérifiable affaiblirait sa crédibilité auprès de la métropole.

**Les exigences mobilisables, en principe** (b-2) :
- *La loi REEN* : ses axes donnent la trame de la stratégie : sensibiliser les salariés au numérique responsable ; limiter le renouvellement des terminaux, ici les stations ; écoconcevoir les services numériques ; rendre les centres de données moins énergivores, ici les serveurs de calcul et la salle du siège. Elle impose aussi aux communes et à leurs groupements de plus de 50 000 habitants une stratégie numérique responsable depuis le 1er janvier 2025, ce qui explique la demande de la métropole de Brécéval et des deux autres collectivités ; cette obligation vise ces collectivités, non ARCAVÈNE.
- *Le RGESN, version 2 (2024)* : il s'applique au futur service de suivi numérique promis aux maîtres d'ouvrage par le troisième objectif d'« ARCAVÈNE 2032 », à écoconcevoir dès sa conception, notamment pour qu'il reste utilisable sur des équipements anciens.
- *La RSE* : la stratégie relève de la responsabilité sociétale de la SCOP ; elle est intégrée à la gouvernance du SI (décisions d'achat, projets, indicateurs suivis par le comité de direction), sans qu'un cadre de durabilité soit à appliquer.

**Réponses tolérées**
- Autres principes justes, si les trois domaines sont couverts et chaque principe justifié : mutualiser les serveurs de calcul entre agences et projets ; acheter selon des critères de durabilité, de réparabilité et de reprise ; mesurer avant d'agir.
- Durée de vie cible de quatre ans, ou renouvellement seulement selon l'état, si l'effet sur les achats est expliqué.
- Distinction du Green IT et de l'IT for green présentée en complément, si la sobriété reste définie comme le questionnement du besoin.
- Mention de l'EcoIndex pour apprécier plus tard la sobriété du futur service de suivi numérique, sans indicateur détaillé.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* (éteindre les serveurs la nuit, alors qu'ils y sont pleinement utilisés) (`ET-12`).
- *Empreinte du SI réduite à l'électricité*, sans la fabrication et la durée de vie des stations (`ET-38`).
- *Chiffres de l'empreinte du numérique cités de mémoire*, ou *calcul d'empreinte* — non attendus.
- *Stockage et archivage confondus* : déplacer les maquettes sur un autre support ne remplace pas la suppression des versions inutiles.
- *Durabilité traitée comme un ajout marginal*, hors des achats, des projets et de la gouvernance du SI (`JUR-T11`) ; *principes génériques*, sans les faits de l'annexe (`JUR-T01`).
- *Cadre de durabilité appliqué à ARCAVÈNE* — non attendu.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Sobriété numérique et durabilité | questionner le besoin, cycle de vie, actions par domaine (matériel, hébergement, logiciels, usages) | F14 § 1 et § 3 | notion de cours |
| Loi REEN | sensibilisation, limitation du renouvellement des terminaux, écoconception, centres de données, stratégie des collectivités de plus de 50 000 habitants | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | écoconception des services numériques, usage sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
