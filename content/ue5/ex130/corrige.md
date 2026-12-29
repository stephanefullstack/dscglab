# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 130 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et SAM ; § 4, organisation de la DSI et rôle du DSI ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel, solution ; § 2, gouvernance et management ; § 3, COBIT 2019 ; § 5, ITIL ; § 6, comitologie ; § 8, pièges), F03 architecture et cloud (§ 5.2, responsabilité partagée ; § 5.3, réversibilité et portabilité), F04 ESN et contrats (§ 3, SLA et OLA ; § 4, clauses critiques ; § 6, risques de la relation ; § 7, pièges), F05 projets et changement (§ 1, acteurs ; § 3, cahier des charges ; § 6, recette ; § 7, conduite du changement), F06 connaissances (§ 1, modèle SECI ; § 2.2, gouvernance ; § 2.3, appropriation ; § 6, pièges), F13 intelligence artificielle (§ 1, typologie ; § 2, effets métiers ; § 3, risques ; § 4, gouvernance ; § 5, AI Act), F15 RGPD opérationnel (§ 4, protection dès la conception ; § 5, contrat avec un prestataire ; § 7, transferts hors de l'Union européenne), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La stratégie du système d'information d'une société à mission | `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3,5 |
| 1.2 L'organisation de la fonction système d'information | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) | 3 |
| 1.3 Les impacts du nettoyage à la demande sur les métiers | `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 2 |
| 1.4 Le contrat de planification et de paie | `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD | 1,5 |
| 1.5 Le cahier des charges de l'application des agents | `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique | 2 |
| 1.6 La gouvernance des fiches sites | `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) | 2 |
| **Dossier 1 – Orienter, organiser et faire évoluer le système d'information** |  | **14** |

Répartition indicative : connaissances (alignement stratégique et son extension à l'ESG et à l'IA, modèles d'organisation de la fonction SI, SLA et OLA, structure d'un cahier des charges, gouvernance d'un dispositif de connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.4 a-1, 1.5 a-1 et 1.6 a-1, ainsi que la part de définition des autres items) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés n'est attendu : la société anonyme, la qualité de société à mission, le comité de mission, la famille fondatrice et l'actionnariat des salariés sont des faits donnés par l'énoncé. Aucun droit des contrats au-delà du principe, aucun droit du travail ni de la paie, aucune règle comptable, aucune analyse stratégique générale du secteur, aucun calcul de rentabilité, aucun chiffrage du projet, aucune procédure de choix d'un prestataire, aucune règle d'hygiène ou de sécurité des produits et aucune gestion des compétences ne sont demandés.

---

### 1.1 – La stratégie du système d'information d'une société à mission (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes » ; le guide y rattache l'alignement « défini puis contextualisé » et son « évolution vers ESG et IA ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (raison d'être et engagements, remarque du comité de mission, trois technologies, note de la présidente), 1.1 (plan « CLAIRVESSE 2032 », système d'information), 1.3 et 1.4 (pilote des capteurs hors du service des systèmes d'information, incidents), 1.7 (fiches sites périmées) et 1.8 (alignement, AI Act, RGPD).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (mise en cohérence permanente, dynamique, organisationnelle autant que technique) et extension montrée : dans une société à mission, les engagements ESG font partie de la stratégie que le SI doit servir et mesurer ; l'IA ouvre des opportunités et doit être gouvernée ; appliqué au cas (SI qui ne fournit aucune donnée sur les trois engagements, projets lancés par chaque direction) | 0,5 |
| a-2 | Trois technologies appréciées, chacune avec un apport relié à un objectif du plan et à un engagement de la mission, une condition de réussite et un risque tirés des annexes (0,5 par technologie) | 1,5 |
| a-3 | Trois orientations de la stratégie du SI, reliées au plan et à la mission, qui ne se réduisent pas à une liste d'outils (1 pt pour trois ; 0,5 pour deux) | 1 |
| a-4 | Ordre d'engagement des trois technologies justifié par leurs conditions préalables et leurs risques, et arbitrage confié à une instance commune | 0,5 |

**Réponse attendue**

*L'alignement stratégique et son extension à l'ESG et à l'IA* (0,5 pt)

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation (annexe 1.8 ; F01 § 1). Il est **dynamique** (il se refait quand la stratégie change), **bidirectionnel** (une technologie peut ouvrir une stratégie nouvelle : c'est la perspective du potentiel concurrentiel du modèle SAM de Henderson et Venkatraman, 1993) et **organisationnel** autant que technique.

Il s'**étend** aujourd'hui dans deux directions :
- **les dimensions ESG** : dans une société à mission, la raison d'être et les engagements font partie de la stratégie de l'organisation. Un SI aligné ne sert donc pas seulement la performance commerciale ; il doit aussi servir et **mesurer** les engagements environnementaux (eau, produits), sociaux (qualité de l'emploi des agents) et de gouvernance (rendre compte aux clients et au comité de mission) ;
- **l'IA** : elle rend possibles des stratégies nouvelles (le nettoyage à la demande suppose de prévoir l'usage des locaux), mais elle doit être gouvernée (décision humaine, maîtrise de l'IA du personnel, sobriété), et ses usages doivent eux-mêmes respecter la mission.

En l'espèce, le SI de CLAIRVESSE n'est pas aligné sur la mission : selon le comité de mission, il « ne fournit aujourd'hui aucune donnée sur nos trois engagements » ; et trois directions lancent chacune leur technologie, sans arbitrage (annexe 1.2 D).

*L'appréciation des trois technologies* (1,5 pt)

| Technologie | Apport (plan et mission) | Condition de réussite | Risque |
|---|---|---|---|
| **Autolaveuses autonomes connectées** | engagement 1 et objectif 4 : eau et produit dosés et mesurés ; engagement 3 : surfaces lavées et consommations transmises, base d'un compte rendu au client ; engagement 2 : moins de tâches pénibles de nuit sur les grandes surfaces | récupérer les données des machines (aujourd'hui sur le site internet du fabricant) et les rattacher au site et au contrat ; redéfinir avec eux le rôle des quatre agents de nuit de la gare (supervision des machines, finitions, zones inaccessibles), sans en traiter le droit ; décider après l'essai, mesures à l'appui | inquiétude des agents sur leurs heures, contraire à l'engagement 2 si elle n'est pas traitée ; dépendance au fabricant et à ses données ; panne la nuit sans personne pour la constater ; machines connectées sur les sites des clients (leur sécurité n'est pas l'objet de la question) |
| **IA de planification prédictive** (apprentissage automatique) | objectif 1, cœur du plan : ajuster le nettoyage à l'usage réel ; engagement 1 : moins de passages inutiles, donc moins d'eau et de produits (premiers résultats : − 10 % d'heures, − 15 % de produits) ; engagement 3 : une prestation justifiée par l'usage | des données fiables et suffisantes (six mois d'historique seulement, un capteur en panne trois jours) ; un dispositif réintégré dans le SI du groupe (données restées chez la jeune entreprise, deuxième application sur les téléphones) ; une proposition validée par le planificateur, qui garde la décision ; la maîtrise de l'IA des planificateurs (AI Act, en principe) | erreur de prévision : salle non nettoyée avant une réunion de direction ; plannings qui changent chaque jour (« je ne sais plus dans quel ordre passer »), contraires à l'engagement 2 ; IA tenue pour infaillible ; dépendance à une jeune entreprise ; résultats du pilote lus comme causaux alors qu'ils portent sur six mois |
| **Assistant d'IA générative** | objectif 2 et engagement 2 : comprendre les consignes et se former dans sa langue (un agent sur trois lit difficilement le français ; plus de vingt langues) ; qualité des prestations et prévention des erreurs de consigne (produit inadapté, zone réservée : annexe 1.7) | des consignes sources exactes et à jour : 35 % des fiches sites ne sont pas mises à jour depuis plus d'un an, et l'assistant traduirait des consignes périmées ; la gouvernance des fiches (question 1.6) est un **préalable** ; un outil sous contrat, et non un service grand public ; les consignes critiques (produits, zones réservées) traduites et validées à l'avance ; agents informés qu'ils échangent avec une IA (transparence, AI Act, en principe) | traduction ou réponse fausse mais plausible (hallucination) sur un produit ou une zone ; consignes des clients transmises à un service extérieur ; consommation d'énergie contraire à la sobriété voulue par la mission ; téléphones anciens ; dépendance à l'éditeur |

L'IA de planification et l'assistant ne relèvent pas de la même famille : la première **prédit** une fréquentation à partir de données (apprentissage automatique), la seconde **produit** des contenus (traductions, réponses) en langage naturel, avec un risque propre d'erreur plausible (F13 § 1 ; ET-09).

*Trois orientations de la stratégie du système d'information* (1 pt)

| Orientation | Objectifs et engagements servis | Contenu | Condition |
|---|---|---|---|
| **1. Un SI qui rend la mission mesurable et démontrable** | objectifs 1 et 4 ; engagements 1 et 3 | chaque prestation est rattachée à son site et à son contrat, avec sa réalisation et ses consommations ; les mêmes données servent la facturation à la prestation, le compte rendu aux clients et le comité de mission | données des capteurs, des machines et des prestataires maîtrisées par le groupe et garanties par les contrats ; le choix de l'architecture des données et la collecte des données de l'état de durabilité ne sont pas l'objet de la question |
| **2. Un SI au service des agents** | objectif 2 ; engagement 2 | un seul point d'entrée sur le téléphone de l'agent (application unique : question 1.5), des consignes lisibles dans sa langue, des plannings plus stables et prévenus à l'avance ; le numérique améliore la qualité de l'emploi au lieu de la dégrader | agents et chefs d'équipe associés aux choix ; prise en compte des téléphones anciens et des sites sans réseau |
| **3. Des technologies, dont l'IA, choisies et gouvernées en commun** | objectif 3 ; gouvernance de la mission | un portefeuille unique de projets arbitré par une instance commune selon la contribution au plan et à la mission ; essais limités et mesurés avant toute généralisation ; décision humaine sur ce que l'IA propose ; maîtrise de l'IA du personnel ; préférence pour la solution la plus sobre qui suffit ; sécurité et protection des données dès la conception | instance réunissant la direction générale, les directions et le service des systèmes d'information (question 1.2) ; règles d'achat numérique communes |

*L'ordre d'engagement des trois technologies* (0,5 pt)

1. **L'IA de planification prédictive d'abord**, parce qu'elle sert le premier objectif du plan et qu'elle est déjà en pilote ; mais elle est d'abord **reprise en main** : réintégration dans le SI du groupe, fiabilisation des capteurs, validation par les planificateurs, avant toute extension au-delà des quarante clients pilotes.
2. **L'assistant d'IA générative ensuite**, une fois les fiches sites fiabilisées (question 1.6), par un essai sur quelques sites aux consignes validées.
3. **Les autolaveuses en dernier** : l'essai de la gare se poursuit et la décision est prise sur ses mesures ; elles ne concernent que les grandes surfaces et supposent de récupérer les données et de redéfinir le travail de nuit.

Ces choix sont **arbitrés par l'instance commune** (orientation 3) et présentés au conseil d'administration de juin 2029 puis au comité de mission, et non laissés à chaque direction.

**Réponses tolérées**
- Lecture par le modèle SAM (potentiel concurrentiel pour les capteurs et l'IA de planification, exécution de la stratégie pour l'application des agents), valorisée si elle reste appliquée au cas.
- Autre ordre d'engagement (autolaveuses en premier, parce que l'essai est simple et mesurable), s'il est justifié par les conditions et les risques.
- Orientations formulées autrement (sobriété numérique, souveraineté sur les données des prestataires, SI « preuve de la mission »), si elles sont reliées au plan et à la mission et assorties d'une condition.
- Mention de COBIT 2019 (domaine « aligner, planifier, organiser ») en appui.

**Erreurs fréquentes**
- *Alignement réduit à l'adoption de technologies* (« il faut équiper les sites de capteurs et d'autolaveuses ») (ET-06 ; `JUR-G02`).
- *Stratégie réduite à une liste d'outils*, sans objectifs, engagements ni conditions (F01 § 8 ; `JUR-T01`).
- *IA générative confondue avec l'apprentissage automatique* (ET-09) ; *opportunités sans risques* (ET-19) ; *IA présentée comme infaillible*, alors que le SI aide la décision humaine (`JUR-D06`).
- *Résultats du pilote lus comme une preuve* (− 15 % de produits « grâce aux capteurs ») sans précaution sur la durée et les autres causes possibles (ET-26).
- *Analyse stratégique générale du secteur, calcul de rentabilité, obligations de la société à mission, architecture des données ou exigences de l'état de durabilité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique ; modèle SAM (Henderson et Venkatraman, 1993) | cohérence permanente, bidirectionnelle ; perspectives d'alignement, en appui | `henderson_venkatraman_1993` ; F01 § 1 | publié [V] |
| Apprentissage automatique et IA générative | typologie, risques, gouvernance | F13 § 1, § 3 et § 4 ; ET-09 ; ET-19 | notion de cours |
| AI Act (règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744) | maîtrise de l'IA depuis le 02/02/2025, transparence depuis le 02/08/2026, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée [V] |
| COBIT 2019 | domaine « aligner, planifier, organiser », en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |

---

### 1.2 – L'organisation de la fonction système d'information (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) » ; le guide y rattache le positionnement du DSI et l'analyse d'un organigramme de DSI.

**Annexes mobilisées** : annexes 1.3 (organigramme, constats, options du consultant), 1.1 (seize agences, quatre directions régionales, 22 personnes au siège, 9 correspondants) et 1.8 (organisation de la fonction SI, COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèles d'organisation rappelés et organisation actuelle caractérisée : service centralisé au siège pour le cœur administratif, informatique décentralisée de fait dans les régions, informatique parallèle de la direction commerciale, rattachement financier jusqu'en 2028, sans instance commune | 0,5 |
| a-2 | Deux limites tirées de l'annexe 1.3 | 0,5 |
| a-3 | Trois options comparées selon trois critères appliqués au cas (1 pt ; 0,5 si une option manque ou si les critères ne sont pas appliqués) | 1 |
| a-4 | Option recommandée et justifiée, avec ses conditions (modèle fédéral attendu, éventuellement enrichi d'un mode exploratoire au sein du service des systèmes d'information) | 0,5 |
| a-5 | Rattachement du directeur des systèmes d'information à la direction générale (et non à la direction financière) et rôle des correspondants régionaux (relais, rattachements, missions) | 0,5 |

**Réponse attendue**

*L'organisation actuelle* (0,5 pt)

Une fonction SI **centralisée** confie à une direction unique la décision et l'exploitation ; une fonction **décentralisée** laisse chaque entité gérer son informatique ; le modèle **fédéral** combine une direction centrale, qui fixe la gouvernance, l'architecture, la sécurité et le socle commun, et des relais qui servent les besoins locaux ; le modèle **bimodal** fait coexister, **au sein de la même direction des systèmes d'information**, un mode stable et un mode exploratoire (annexe 1.8 ; F01 § 4).

CLAIRVESSE juxtapose sans l'avoir choisi :
- un service **centralisé** de 22 personnes au siège, tourné jusqu'en 2028 vers les priorités de la direction administrative et financière (paie, facturation, comptabilité) ;
- une informatique **décentralisée de fait** dans les régions : neuf correspondants rattachés aux directeurs régionaux, deux outils de planification achetés sans le siège ;
- une **informatique parallèle** de la direction commerciale : le pilote des capteurs, conduit avec une jeune entreprise, hors du service des systèmes d'information.

Aucune instance ne réunit ces acteurs : la fonction SI n'a pas de **gouvernance** (qui évalue, oriente et surveille), seulement une **gestion** courante (COBIT 2019, en appui ; F02 § 2).

*Deux limites* (0,5 pt)

- **Fragmentation et ressaisies** : trois outils de planification, des heures recopiées chaque semaine dans le logiciel du groupe, une deuxième application sur les téléphones des agents, des données du pilote restées chez la jeune entreprise ; l'objectif 3 (fiabiliser le SI) est contredit.
- **Une stratégie sans porteur** : rattaché à la direction financière, le service n'a lancé aucun projet du plan ; les projets naissent dans les directions sans arbitrage, et le siège apprend les achats après coup.
- Autres limites admises : sécurité réduite à un mi-temps d'un ingénieur de production ; correspondants soumis aux seules priorités régionales, sans règles communes.

*La comparaison des trois options* (1 pt)

| Critère | 1. Centralisation complète | 2. Modèle fédéral | 3. Modèle bimodal proposé |
|---|---|---|---|
| **Cohérence et sécurité du SI** (objectif 3) | maximale : un seul décideur, outils régionaux abandonnés | forte, si les règles communes (architecture, sécurité, achats) s'imposent à tous | partielle : la cellule d'innovation a ses propres outils et prestataires, hors du service des systèmes d'information ; elle reproduit le pilote actuel |
| **Proximité des seize agences** | faible : certaines agences sont à plusieurs heures de route ; 22 personnes au siège pour tout le groupe | conservée : les correspondants restent en région comme relais | inchangée, mais la question régionale n'est pas traitée |
| **Capacité à innover vite** (objectif 1, capteurs, IA) | ralentie : tout passe par un siège déjà absorbé par la paie et la facturation | possible, si les projets passent par une instance d'arbitrage et un mode d'essai encadré | forte, mais au prix d'une informatique à deux vitesses : capteurs et IA, au cœur du plan, resteraient hors du SI qui doit les intégrer |

L'option 3 n'est d'ailleurs pas un modèle bimodal au sens strict : le mode exploratoire y est placé **hors** de la direction des systèmes d'information, ce qui institutionnalise l'informatique parallèle (F01 § 4).

*La recommandation* (0,5 pt)

Le **modèle fédéral**, auquel on emprunte le meilleur du bimodal : un **mode exploratoire au sein du service des systèmes d'information** (essais conduits avec les directions demandeuses, qui restent maîtrise d'ouvrage, sur une architecture, une sécurité et des règles de données fixées par le service). Conditions :
- une **charte des rôles** écrite (qui décide, qui achète, qui exploite) ;
- un **comité du numérique**, présidé par la direction générale, qui arbitre un portefeuille unique (F02 § 6) ;
- une **règle d'achat** : aucun outil numérique acheté sans l'avis du service des systèmes d'information ;
- la reprise du pilote des capteurs dans ce cadre, et la convergence progressive des deux outils régionaux de planification.

*Le rattachement du DSI et le rôle des correspondants* (0,5 pt)

- **Rattachement du DSI** : maintenir M. QUERVANIL à la **direction générale** (au directeur général adjoint chargé des fonctions support), et non revenir à la direction financière, dont les priorités étaient la paie, la facturation et la comptabilité, et qui n'a lancé aucun projet du plan (F01 § 4) ; il siège au comité de direction et présente le portefeuille au comité du numérique présidé par la présidente.
- **Correspondants régionaux** : ils deviennent des **relais** du service des systèmes d'information, rattachés **fonctionnellement** au DSI (règles, architecture, sécurité, outils communs) et **hiérarchiquement** au directeur régional (proximité). Leurs missions : recueillir et porter au portefeuille les besoins des agences ; assister les agences et les agents ; déployer et accompagner les outils communs (application des agents) ; faire respecter les règles communes et signaler tout achat ; remonter les incidents. Le DSI les anime en réseau (réunion régulière, priorités communes).

**Réponses tolérées**
- Rattachement hiérarchique des correspondants au DSI et fonctionnel au directeur régional, si la proximité est organisée.
- Rattachement du DSI directement à la présidente, s'il est justifié par le poids stratégique du SI dans le plan.
- Recommandation d'un bimodal **corrigé** (cellule d'innovation placée dans le service des systèmes d'information), combiné à des relais régionaux : équivalent à la recommandation attendue.
- Comparaison rédigée plutôt qu'en tableau, ou critères différents (coût, capacité du siège, adhésion des directions régionales), s'ils sont appliqués au cas.

**Erreurs fréquentes**
- *Fédéral confondu avec décentralisé* ; *bimodal confondu avec une cellule hors de la DSI ou avec un « hybride entre interne et externe »* (F01 § 8).
- *Gouvernance confondue avec la gestion courante du service* (« il suffit de mieux traiter les demandes ») (F02 § 8).
- *Recommandation sans les faits de l'annexe* (outils régionaux, pilote hors du service, rattachement financier) (`JUR-G05` ; `JUR-T03`).
- *Positionnement d'un responsable de la sécurité, gestion des compétences ou droit du travail* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles d'organisation de la DSI ; rôle et rattachement du DSI | centralisé, décentralisé, fédéral, bimodal ; rattachement à la direction générale | F01 § 4 et § 8 | notion de cours |
| Gouvernance et management ; comitologie | comité du numérique, portefeuille unique | F02 § 2 et § 6 | notion de cours |
| COBIT 2019 | distinction gouvernance et management, en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |

---

### 1.3 – Les impacts du nettoyage à la demande sur les métiers (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (dispositif, résultats, incidents, témoignages), 1.3 (pilote hors du service des systèmes d'information), 1.1 (capteurs chez quarante clients pilotes, PGI) et 1.8 (objets connectés et services en ligne, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Nouvelle architecture caractérisée (capteurs, plateforme en ligne de la jeune entreprise, planning calculé chaque nuit, application des agents, écran des chefs d'équipe, PGI) et impacts organisationnels sur les quatre acteurs, tirés de l'annexe 1.4 (1 pt pour les quatre ; 0,5 pour deux ou trois) | 1 |
| a-2 | Impacts juridiques, en principe : un prix fondé sur des mesures (définition, accès du client aux justificatifs, contestation), preuve de la prestation, responsabilité envers le client malgré la panne d'un capteur ou d'un outil tiers, données personnelles des agents | 0,5 |
| a-3 | Impacts comptables, en principe : chiffre d'affaires plus variable, calculé à partir de données produites hors du PGI, d'où une piste d'audit de la tâche à la facture, des contrôles et un suivi des avoirs | 0,5 |

**Réponse attendue**

*Une nouvelle architecture qui transforme les métiers* (1 pt)

Le nettoyage à la demande relie des **objets connectés** (capteurs de passages), une **plateforme en ligne** exploitée par une jeune entreprise, un **calcul de planning** chaque nuit, une **application** sur le téléphone des agents, un **écran** de contrôle pour les chefs d'équipe et la **facturation** dans le PGI : la donnée d'usage décide du travail du lendemain et du montant facturé. Le changement est d'abord organisationnel.

| Acteur | Avant | Avec le nettoyage à la demande | Points d'attention |
|---|---|---|---|
| **Agents** | un planning fixe, connu | des tâches qui changent chaque nuit, reçues sur le téléphone et marquées « faites » une à une ; une deuxième application à installer | perte de repères (« je ne sais plus dans quel ordre passer »), contraire à l'engagement 2 de la mission ; stabiliser une partie du planning, prévenir à l'avance, accompagner (F05 § 7) |
| **Chefs d'équipe** | contrôle de la qualité sur place, encadrement de proximité | contrôle sur écran des tâches déclarées faites | une tâche déclarée n'est pas une tâche faite ; perte du lien avec les agents et les sites (« je ne vois plus ni les agents ni les sites ») ; l'écran doit cibler les visites, pas les remplacer |
| **Planificateurs** | ils construisaient les plannings et géraient les remplacements | contournés : le planning arrive directement aux agents ; ils découvrent les changements le matin | rôle à redéfinir : valider la proposition de la nuit, fixer les règles, traiter les exceptions (absences, capteur en panne) ; supprimer les tableurs parallèles (« l'outil décide, et moi je répare ») |
| **Facturation** | un forfait, une facture par mois | un montant variable calculé chaque mois à partir des tâches faites, rapproché à la main des contrats et du PGI | charge manuelle et risque d'erreur ; interface à prévoir entre la plateforme et le PGI ; traitement des contestations (facture supérieure de 20 % contestée) |

*Impacts juridiques, en principe* (0,5 pt)

- **Un prix fondé sur des mesures** : le contrat proposé au client doit dire comment la prestation est mesurée (passages, tâches faites), comment il consulte les justificatifs (par exemple sur le portail) et comment il conteste ; leur analyse juridique n'est pas attendue.
- **Preuve de la prestation** : CLAIRVESSE doit pouvoir prouver chaque tâche facturée (données horodatées, conservées, non modifiables, rattachées au contrat) ; le client qui ne peut pas vérifier sa facture conteste.
- **Responsabilité** : envers le client, c'est CLAIRVESSE qui répond de la salle non nettoyée, même si la cause est un capteur en panne ou l'outil de la jeune entreprise ; son recours dépend de son contrat avec ce prestataire (F03 § 5.2 ; F04 § 7).
- **Données personnelles** : les capteurs comptent des passages sans identifier les personnes ; en revanche, les tâches marquées « faites », horodatées et rattachées à chaque agent, sont des données personnelles des agents, qui permettent de suivre leur activité : elles sont protégées et utilisées seulement pour les finalités annoncées (RGPD, en principe ; annexe 1.8).

*Impacts comptables, en principe* (0,5 pt)

Le chiffre d'affaires des clients pilotes devient **variable** et il est calculé à partir de **données produites hors du PGI**, sur la plateforme d'un prestataire. Il faut donc une **piste d'audit** de la tâche faite à la facture, des **contrôles** (rapprochement automatique des tâches, des contrats et des factures ; détection des capteurs muets et des tâches anormales) et un **suivi des avoirs** consécutifs aux contestations. Les prévisions de facturation deviennent moins stables. Aucune écriture ni aucune règle comptable n'est attendue.

**Réponses tolérées**
- Impacts sur d'autres acteurs (clients, qui deviennent acteurs de la mesure ; commerciaux, qui vendent une nouvelle offre), valorisés dans la limite de l'item.
- Remarque sur les premiers résultats (− 10 % d'heures, − 15 % de produits, − 30 % de réclamations) : six mois de comparaison ne suffisent pas à établir la cause.
- Impacts comptables présentés comme un enjeu de fiabilité de l'information financière et de contrôle interne, sans règle comptable.

**Erreurs fréquentes**
- *Impacts réduits à la technique* (capteurs, réseau, plateforme) sans les métiers (`JUR-T03` ; ET-20).
- *Mesure présentée comme infaillible*, sans contrôle ni contestation possible (`JUR-D06`).
- *« La panne vient du prestataire, la responsabilité aussi »* (F04 § 7).
- *Droit du travail (temps de travail, modification des horaires), écritures ou règles de reconnaissance du chiffre d'affaires* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Transformation des métiers par les données | effets sur les métiers, compétences, responsabilité, piste d'audit | F13 § 2 ; `JUR-D03` | notion de cours |
| Services en ligne et responsabilité partagée | le client reste responsable de ses données et de ses usages | F03 § 5.2 ; F04 § 7 | notion de cours |
| Conduite du changement | rôles redéfinis, accompagnement | F05 § 7 | notion de cours |
| RGPD | données des agents liées aux tâches, en principe | `rgpd` | en vigueur [V] |

---

### 1.4 – Le contrat de planification et de paie (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD » ; le guide y rattache « SLA et OLA, pénalités, confidentialité, réversibilité et portabilité, sous-traitant au sens de l'art. 28 RGPD, localisation des données ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du contrat, note du responsable de la paie), 1.1 (logiciel de planification et de paie en ligne, 11 000 salariés) et 1.8 (niveaux de service, contrat de services numériques, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | SLA et OLA distingués et appliqués à la chaîne de la paie : ce qui a manqué au SLA de l'éditeur (98 % mesurés par l'éditeur seul, sans période, rapport ni pénalité, rien sur les jours de paie : dix heures d'interruption restées dans l'engagement), à l'engagement du service des SI envers la paie (SLA interne : ni horaires d'assistance pendant la paie, ni délai de prise en charge, ni information de la direction) et à l'OLA entre l'assistance et l'équipe « études et projets » (ni transmission de l'incident, ni responsable du signalement à l'éditeur, ni escalade) | 0,5 |
| a-2 | Trois insuffisances (réversibilité et portabilité ; traitement des données des salariés pour le compte du groupe ; localisation), chacune avec le principe de la clause à obtenir (1 pt pour trois ; 0,5 pour deux) | 1 |

**Réponse attendue**

*SLA et OLA dans la chaîne de la paie* (0,5 pt)

Le **SLA** est l'engagement de niveaux de service **mesurables** pris par un fournisseur envers son client, avec une mesure contrôlable et des conséquences en cas de manquement ; un SLA peut être **interne**, quand le fournisseur est le service des systèmes d'information et le client un autre service du groupe ; l'**OLA** est l'**accord interne entre les équipes de support** d'une même organisation (délais, responsabilités, transmission des incidents) qui permet de tenir un SLA (annexe 1.8 ; ITIL, en principe ; F04 § 3 ; ET-22).

| | Ce qui a manqué en mars 2029 | Ce qu'il faut obtenir |
|---|---|---|
| **SLA de HORVELIA** | 98 % de disponibilité « mesurée par ses propres outils », sans période de mesure, sans rapport et sans pénalité : près de 15 heures d'interruption admises par mois, à n'importe quel moment ; l'interruption de dix heures du 27 mars, en plein calcul de la paie, reste « dans les 98 % » | une disponibilité renforcée et un délai de rétablissement garanti (quelques heures) pendant les cinq jours de calcul de la paie, du 25 au 29 ; une mesure contrôlable par CLAIRVESSE et un rapport mensuel ; des pénalités effectivement appliquées |
| **Engagement du service des systèmes d'information envers la paie (SLA interne)** | rien d'écrit : ni horaires d'assistance pendant la paie, ni délai de prise en charge, ni information de la direction ; l'appel a été traité le lendemain | des horaires d'assistance renforcés du 25 au 29 ; un délai de prise en charge court ; l'information de la direction et une conduite à tenir si l'interruption dure |
| **OLA entre l'assistance aux utilisateurs et l'équipe « études et projets »** | l'assistance a pris l'appel, mais l'équipe qui suit le contrat d'HORVELIA n'a pas été saisie à temps : personne ne savait qui devait signaler l'incident à l'éditeur ni dans quel délai | transmission immédiate de tout incident de la paie à l'équipe « études et projets » ; cette équipe désignée pour signaler l'incident à HORVELIA dans un délai fixé et suivre le rétablissement ; escalade au directeur des systèmes d'information |

Les trois se complètent : sans SLA adapté à la période de paie, l'éditeur ne s'engage à rien quand cela compte ; sans engagement interne ni OLA, le groupe ne sait ni servir la paie ni faire jouer l'engagement de l'éditeur.

*Trois insuffisances du contrat et le principe des clauses à obtenir* (1 pt)

Le service est fourni en ligne : CLAIRVESSE ne détient pas l'outil, ses garanties tiennent au contrat, et il reste responsable des données de ses salariés (F03 § 5.2 ; F04 § 7).

| Domaine | Insuffisance (annexe 1.5) | Principe de la clause à obtenir |
|---|---|---|
| **Réversibilité et portabilité** | article 14 : données restituées « au format de l'éditeur », sans format documenté, délai, assistance ni essai ; rien sur l'historique (toute la paie depuis 2025) | un plan de réversibilité : restitution de toutes les données et de leur historique dans un format ouvert et documenté, réutilisable par un autre logiciel ; délai fixé ; assistance de l'éditeur ; maintien du service pendant la transition ; essai de restitution avant l'échéance de décembre 2030 ; suppression attestée ensuite (F03 § 5.3 ; F04 § 4) |
| **Traitement des données des salariés pour le compte du groupe** | aucun article sur les données personnelles, alors que le service contient l'identité, les coordonnées bancaires, les plannings, les heures pointées et les éléments de paie de 11 000 salariés | un contrat qui encadre le traitement que l'éditeur fait des données pour le compte de CLAIRVESSE (RGPD, en principe ; annexe 1.8 ; F15 § 5) : traitement sur instructions du groupe, sécurité et confidentialité, recours à d'autres prestataires (dont l'hébergeur) soumis à l'accord préalable du groupe, aide et information sans délai en cas de violation, sort des données en fin de contrat, possibilité d'audit |
| **Localisation des données** | article 9 : hébergement par un sous-traitant non nommé, « dans ou hors de l'Union européenne » | un lieu d'hébergement déclaré, de préférence dans l'Union européenne, et un hébergeur nommé ; une information préalable de tout changement, avec la possibilité de s'y opposer ; un hébergement hors de l'Union seulement avec les garanties prévues par le RGPD, en principe (F15 § 7) |

Le contrat court jusqu'en décembre 2030 : ces clauses sont à obtenir par avenant dès que possible, et au plus tard pour tout renouvellement ; leur négociation n'est pas demandée.

**Réponses tolérées**
- Les deux engagements internes (envers la paie et entre les équipes du service) réunis sous le nom d'« accord interne », sans perte de point, s'ils sont distingués du SLA de l'éditeur.
- Valeurs cibles proposées librement (99,5 % ou plus pendant la paie, rétablissement en deux ou quatre heures), si elles sont justifiées par la paie.
- Mention d'une clause d'audit, d'un comité de suivi du contrat ou d'un plan de secours de la paie.

**Erreurs fréquentes**
- *SLA et OLA confondus* ; SLA sans mesure contrôlable ni conséquence (ET-22 ; F04 § 7).
- *Externalisation présentée comme un transfert de responsabilité* (« c'est HORVELIA qui répond des données ») (F04 § 7 ; `JUR-A05`).
- *Données présentées comme appartenant à l'éditeur* ; réversibilité oubliée (`JUR-G11`).
- *Analyse juridique des clauses, rôle juridique de chaque partie au regard du RGPD, négociation, calcul de paie* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| SLA, OLA, pénalités | engagement mesurable et accord interne | F04 § 3 ; ET-22 | notion de cours |
| ITIL | gestion des services et des niveaux de service, en principe | `itil` ; F02 § 5 | en vigueur [V] |
| Clauses critiques, réversibilité et portabilité | plan de réversibilité, sous-traitance, localisation | F04 § 4 ; F03 § 5.3 | notion de cours |
| RGPD | contrat avec un prestataire qui traite des données pour le compte d'un organisme ; transferts hors de l'Union, en principe | `rgpd` ; F15 § 5 et § 7 | en vigueur [V] |

---

### 1.5 – Le cahier des charges de l'application des agents (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique » ; le guide y rattache la structure du cahier des charges, l'expression des besoins et le rôle des utilisateurs. Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (projet, témoignages), 1.4 (application du pilote, tâches marquées « faites »), 1.1 (application de pointage sur les téléphones personnels, PGI) et 1.8 (cahier des charges, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Structure d'un cahier des charges fonctionnel (contexte, objectifs, périmètre, acteurs, processus, exigences fonctionnelles priorisées, règles de gestion, contraintes, critères d'acceptation) et technique (exigences non fonctionnelles et contraintes d'environnement) ; rédigé par la maîtrise d'ouvrage avec les utilisateurs | 0,5 |
| a-2 | Trois insuffisances du projet tirées de l'annexe 1.6 | 0,5 |
| a-3 | Deux besoins exprimés comme des solutions reformulés en besoins fonctionnels, chacun avec un critère d'acceptation vérifiable | 0,5 |
| a-4 | Rôle des agents et des chefs d'équipe dans l'expression (ateliers, observation sur site, panel représentatif) et la validation (relecture, maquettes, recette sur des sites réels) des besoins | 0,5 |

**Réponse attendue**

*La structure d'un cahier des charges fonctionnel et technique* (0,5 pt)

Le cahier des charges exprime le **besoin** (ce que la solution doit permettre, et pourquoi) et les **contraintes** de son environnement, sans imposer la solution ; chaque exigence est vérifiable (annexe 1.8 ; F05 § 3).
- **Partie fonctionnelle** : contexte et enjeux ; objectifs mesurables ; périmètre (inclus et exclus) ; acteurs et utilisateurs ; processus cibles ; exigences fonctionnelles priorisées ; règles de gestion ; volumes ; contraintes (protection des données, délais) ; critères d'acceptation.
- **Partie technique** : exigences non fonctionnelles et contraintes d'environnement : terminaux à supporter, fonctionnement sans réseau, performances, langues et lisibilité, sécurité, interfaces (PGI, logiciel de planification et de paie, portail), hébergement, réversibilité, exploitabilité.
- Il est rédigé par la **maîtrise d'ouvrage** avec les utilisateurs et validé par le sponsor ; la maîtrise d'œuvre en garantit la faisabilité (F05 § 1).

*Trois insuffisances du projet* (0,5 pt)

- **Des besoins rédigés comme des solutions** : code natif, position GPS, document PDF, bouton qui « envoie une requête », base du PGI ; le service des systèmes d'information, maîtrise d'œuvre, a écrit « ce qu'il savait faire » à la place de la maîtrise d'ouvrage.
- **Aucun objectif ni périmètre** : pourquoi une application unique, pour quels processus (pointage, tâches, consignes, planning), pour quels utilisateurs (remplaçants compris) ; seul un délai est fixé, pour tous les sites à la fois.
- **Aucune exigence non fonctionnelle** : fonctionnement sans réseau dans les sous-sols et les locaux techniques, langues, lisibilité pour un agent sur trois qui lit difficilement le français, téléphones anciens et peu de mémoire.
- Autres insuffisances admises : ni agent ni chef d'équipe consulté ; aucune priorisation ; aucun critère d'acceptation ; aucune contrainte de protection des données (position du téléphone personnel).

*Deux besoins reformulés* (0,5 pt)

| Besoin exprimé comme une solution | Besoin fonctionnel | Critère d'acceptation |
|---|---|---|
| B2 – Pointer par la position GPS du téléphone | Enregistrer l'heure d'arrivée et de départ de l'agent sur le site, y compris en l'absence de réseau, et la transmettre automatiquement dès le retour du réseau | en recette, sur un site en sous-sol sans réseau, tous les pointages effectués hors réseau sont enregistrés et transmis dans l'heure qui suit le retour du réseau |
| B3 – Afficher les consignes en PDF | Permettre à l'agent, avant et pendant son intervention, de consulter les consignes du site qui le concernent, dans sa langue, sous une forme compréhensible par une personne qui lit peu (pictogrammes, photos, message oral) | en recette, des agents du panel, dont des agents qui lisent difficilement le français, retrouvent sans aide la consigne d'une zone donnée en moins d'une minute, sur un téléphone de plus de six ans |

Autres reformulations admises : B4 (« signaler la réalisation de chaque tâche, ou l'impossibilité de la faire avec un motif, même sans réseau ») ; B1 (« fonctionner sur les téléphones des agents, y compris anciens ») ; B5 (« rendre disponibles les heures pointées et les tâches faites pour la paie et la facturation, sans ressaisie »). Le moyen de pointage (position, code du site, autre) se choisit ensuite, en ne recueillant que les données nécessaires (RGPD, en principe ; F15 § 4).

*Le rôle des agents et des chefs d'équipe* (0,5 pt)

- **Expression des besoins** : un panel représentatif (agents de sites différents, de nuit et de jour, remplaçants, agents qui lisent peu, plusieurs langues) participe à des ateliers courts en agence et à l'observation du travail sur place (sous-sols, locaux techniques) ; les chefs d'équipe, **utilisateurs clés**, décrivent leurs processus (répartition des tâches, contrôle, remplacements) ; les correspondants régionaux relaient les situations locales.
- **Validation** : les exigences reformulées leur sont présentées sous une forme accessible (oralement, avec des maquettes illustrées) ; ils testent les maquettes, puis réalisent la **recette fonctionnelle** sur des sites réels et avec des téléphones anciens ; les chefs d'équipe valident les parcours de leur métier. La direction des opérations, maîtrise d'ouvrage, valide le cahier des charges ; le service des systèmes d'information, maîtrise d'œuvre, en garantit la faisabilité (F05 § 1 et § 6).

**Réponses tolérées**
- Autres insuffisances ou autres reformulations, si elles s'appuient sur l'annexe 1.6 et si chaque critère d'acceptation est vérifiable.
- Mention d'une priorisation des exigences (par exemple selon la méthode MoSCoW), en complément.
- Rôle de la maîtrise d'ouvrage confié à une autre direction (ressources humaines, qualité), si les agents et les chefs d'équipe restent associés à l'expression et à la validation.

**Erreurs fréquentes**
- *Besoins confondus avec des solutions* ; exigences non vérifiables (« application simple et rapide ») (F05 § 3).
- *Utilisateurs consultés seulement à la recette* ; *maîtrise d'ouvrage et maîtrise d'œuvre inversées* (ET-32).
- *Risques des téléphones personnels, sécurité de l'application, chiffrage du projet, choix d'une méthode de projet ou plan qualité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cahier des charges | partie fonctionnelle et technique, exigences vérifiables | F05 § 3 | notion de cours |
| Acteurs du projet, recette | maîtrise d'ouvrage, maîtrise d'œuvre, utilisateurs clés, recette fonctionnelle | F05 § 1 et § 6 ; ET-32 | notion de cours |
| Protection des données dès la conception | minimisation des données de pointage, en principe | F15 § 4 ; `rgpd` | en vigueur [V] |

---

### 1.6 – La gouvernance des fiches sites (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. »

**Annexes mobilisées** : annexes 1.7 (fiches, tableau des rôles, constats), 1.6 (consultation depuis le téléphone, agents qui lisent peu), 1.1 (5 800 sites, portail des clients) et 1.8 (gouvernance d'un dispositif de connaissances, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance d'un dispositif de connaissances définie (rôles, règles, indicateurs ; démarche qui ne se réduit pas à un outil) et trois défaillances tirées de l'annexe 1.7 | 0,5 |
| a-2 | Rôles et responsabilités attribués à des acteurs du cas (sponsor, responsable du dispositif, propriétaire et validateur de chaque fiche, contributeurs, service des systèmes d'information) | 0,5 |
| a-3 | Mise à jour déclenchée par des événements nommés, avec le circuit qui suit (alerte, mise à jour, validation, information des agents, retrait de l'ancienne version) et une revue périodique en filet | 0,5 |
| a-4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), un d'usage et un de qualité, reliés aux constats (0,5 pour deux indicateurs complets ; 0 si un seul) | 0,5 |

**Réponse attendue**

*La gouvernance et trois défaillances* (0,5 pt)

**Gouverner** un dispositif de connaissances, c'est fixer qui en répond, qui produit, qui valide et qui anime, selon quelles règles de publication, de mise à jour et de retrait, et le piloter par des indicateurs d'usage et de qualité ; c'est une démarche qui associe outils, processus et culture, et non le choix d'un outil (annexe 1.8 ; F06 § 2.2 ; ET-21).

Trois défaillances (parmi celles-ci) :
- **Personne ne valide ni ne met à jour** : le tableau des rôles prévoit un auteur, mais ni validateur, ni responsable de la mise à jour (« en cas de besoin »), ni suivi de la qualité ; résultat : 35 % des fiches, soit environ 2 000, non mises à jour depuis plus d'un an, et deux incidents (produit inadapté sur un sol rénové, zone réservée absente de la fiche).
- **Des changements connus mais non reportés** : les clients signalent leurs changements au commercial ou dans le portail, et personne ne les reporte ; quand un chef d'équipe change de site, ses fiches n'ont plus d'auteur.
- **Une diffusion qui n'atteint pas ceux qui en ont le plus besoin** : les remplaçants ignorent la fiche ou ne la trouvent pas depuis leur téléphone.
- **Aucun pilotage** : aucun indicateur d'usage ni d'actualité.

*Rôles et responsabilités* (0,5 pt)

| Rôle | Titulaire proposé | Responsabilités |
|---|---|---|
| **Sponsor** | Mme Karine POLVENIÈRE, directrice des opérations | répond du dispositif devant la direction générale ; fixe les priorités (zones réservées et produits d'abord) ; arbitre les moyens |
| **Responsable du dispositif** | Mme Amandine CHAULVERT, responsable de la qualité | fixe le modèle de fiche et les règles ; organise le rattrapage des fiches périmées et les revues ; suit les indicateurs ; anime les chefs d'équipe |
| **Propriétaire de chaque fiche** | le chef d'équipe du site, avec un suppléant | met la fiche à jour à chaque événement ; transmet la propriété quand il change de site (aucune fiche sans propriétaire) |
| **Validateur** | le responsable de l'agence, avec confirmation par l'interlocuteur du client pour les consignes du client (zones réservées, surfaces) | valide toute création et toute modification avant publication |
| **Contributeurs** | agents, remplaçants, commerciaux, service clients du portail | signalent un écart ou un changement ; les commerciaux transmettent les changements annoncés par le client |
| **Service des systèmes d'information** | M. Olivier QUERVANIL et son équipe | accès à la fiche depuis l'application des agents, avec le planning ; historique des versions ; alertes de mise à jour ; statistiques de consultation |

*Une mise à jour déclenchée par des événements* (0,5 pt)

- **Événements déclencheurs** : travaux ou rénovation chez le client (nouveau revêtement) ; création ou modification d'une zone réservée ; changement des produits ou des matériels autorisés ; changement des horaires ou des accès ; changement de chef d'équipe ; réclamation ou incident lié à une consigne ; avenant au contrat ou passage au nettoyage à la demande.
- **Circuit** : l'événement, enregistré par le commercial, le portail ou l'agence, déclenche une alerte au propriétaire ; mise à jour dans un délai fixé (cinq jours ouvrés, immédiatement pour une zone réservée ou un produit) ; validation ; information des agents du site et des remplaçants prévus ; retrait et archivage de l'ancienne version.
- **Filet de sécurité** : une revue annuelle de chaque fiche, en commençant par les 2 000 fiches non mises à jour depuis plus d'un an.
- **Appropriation** : la fiche est présentée automatiquement au remplaçant avec son planning, avant sa première intervention, sous une forme lisible (F06 § 2.3).

*Deux indicateurs de pilotage* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Usage : part des premières interventions de remplaçants précédées de la consultation de la fiche** | premières interventions d'un remplaçant sur un site précédées de la consultation de la fiche du site / premières interventions de remplaçants du mois × 100 | journaux de consultation des fiches, rapprochés des remplacements du logiciel de planification | mensuelle | au moins 95 % fin 2029 (aujourd'hui non mesuré) | apprentissage |
| **Qualité : part des événements déclencheurs traités dans le délai** | événements déclencheurs suivis d'une mise à jour validée de la fiche dans les cinq jours ouvrés / événements déclencheurs enregistrés du mois × 100 | portail des clients (journal des événements, dates de validation des fiches) | mensuelle | au moins 95 %, et 100 % pour les zones réservées et les produits autorisés | processus |

Les journaux de consultation portent sur des salariés : ils sont agrégés et utilisés seulement pour piloter le dispositif (RGPD, en principe).

**Réponses tolérées**
- Autres titulaires (responsable d'agence comme propriétaire, directeur régional comme sponsor), si une seule personne répond de chaque fiche et si validation et mise à jour sont distinguées.
- Autres indicateurs complets : part des fiches validées depuis moins de douze mois (cible 100 % ; 65 % au plus mises à jour depuis moins d'un an aujourd'hui) ; nombre d'incidents liés à une fiche périmée (cible nulle) ; part des fiches sans propriétaire (cible nulle) ; axe client admis pour un indicateur relié aux réclamations.
- Mention du modèle SECI (externalisation du savoir des chefs d'équipe dans la fiche), en appui, si la réponse reste centrée sur la gouvernance.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à l'outil* (« il suffit de mettre les fiches dans l'application ») (ET-21 ; limite du programme).
- *Rôles sans responsabilités précises* ou un seul « administrateur » qui fait tout (`JUR-T01`).
- *Indicateurs incomplets ou génériques* (« nombre de fiches ») (ET-18 ; `JUR-A02`).
- *Règles d'hygiène ou de sécurité des produits, codes d'accès et d'alarme, choix d'un outil, gestion des compétences des agents* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance des dispositifs de connaissances | rôles, règles, indicateurs | F06 § 2.2 ; ET-21 | notion de cours |
| Appropriation | intégration au flux de travail | F06 § 2.3 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi, 1995) | externalisation des savoirs des chefs d'équipe, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
| RGPD | journaux de consultation des salariés, en principe | `rgpd` | en vigueur [V] |
