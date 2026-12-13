# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 94 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 3.1, schéma directeur ; § 3.2, portefeuille de projets), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 3, COBIT 2019 ; § 6, comitologie), F03 architecture et urbanisation (§ 1, urbanisation ; § 3, interopérabilité et cohérence inter-organisationnelle ; § 4, PGI, spécifique et SaaS ; § 5.3, réversibilité), F04 ESN et contrats (§ 1, typologie des contrats ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 6, risques de la relation), F05 projets et changement (§ 1, acteurs ; § 2, méthodes ; § 4, Gantt à partir d'un texte), F06 connaissances (§ 1, connaissances tacites et explicites et modèle SECI ; § 2.1, cartographie des connaissances), F09 performance du SI (indicateurs à cinq champs), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Le bilan du schéma directeur 2024-2028 et la structure du schéma directeur 2029-2032 | `1.1.c` Méthodologies de planification stratégique du SI | 3 |
| 1.2 La gouvernance du système d'information du groupe | `1.2.a` Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité ; `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 3 |
| 1.3 La convergence des deux systèmes d'information | `1.3.c` Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle | 2 |
| 1.4 Le contrat du site marchand commun | `1.4.b` Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle | 2 |
| 1.5 La conduite du projet de remplacement du logiciel de gestion des formules | `1.5.b` Méthodologies de gestion de projet (cycle en V, agile, hybride) ; `1.5.d` Planification des ressources, délais, coûts et qualité | 3 |
| 1.6 Les savoirs des formulateurs | `1.6.b` Architecture fonctionnelle des systèmes de knowledge management | 1 |
| **Dossier 1 – Orienter et gouverner le système d'information du groupe élargi** |  | **14** |

Répartition indicative : connaissances (schéma directeur et plan de projet, gouvernance du système d'information, urbanisation et interopérabilité, types de contrats, méthodes de projet, connaissances tacites et explicites) environ 3,5 points (items 1.1 b-1, 1.2 a-1, 1.4 a-1, 1.5 a-1 et la part de définition des items 1.3 a-1 et 1.6 a-1) ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés n'est attendu : la qualité de société à mission, le comité de mission et les pouvoirs de la présidente sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Aucune évaluation ni aucun financement de l'acquisition de PÉTALUNE, aucune règle comptable, aucun chiffrage des projets et aucune réglementation des cosmétiques ne sont demandés.

---

### 1.1 – Le bilan du schéma directeur 2024-2028 et la structure du schéma directeur 2029-2032 (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (extraits du schéma directeur 2024-2028, note de la directrice des systèmes d'information), 1.1 (canaux de vente, systèmes d'information, plan « OLMIRÈNE 2032 ») et 1.8 (schéma directeur du système d'information).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois limites du schéma directeur 2024-2028, chacune appuyée sur des faits de l'annexe 1.2 et sur sa conséquence : plan de charge technique sans diagnostic, sans cible et sans lien avec la stratégie ; document de la DSI seule, sans les métiers ni arbitrage, débordé par les projets ajoutés ; ni indicateur, ni révision, ni capacité d'adaptation au rachat (1 pt pour trois limites, 0,5 pour deux) | 1 |
| b-1 | Schéma directeur distingué d'un plan de projet (horizon pluriannuel, stratégie, cible, portefeuille et trajectoire, contre organisation d'un seul projet), avec un exemple tiré du cas | 0,5 |
| b-2 | Diagnostic (existant des deux entreprises, bilan du précédent schéma, avis des métiers) et vision cible 2032 du système d'information du groupe, appliqués au cas | 0,5 |
| b-3 | Axes reliés chacun à un objectif d'« OLMIRÈNE 2032 » (au moins trois axes reliés pour 0,5) | 0,5 |
| b-4 | Feuille de route en vagues, avec les urgences du cas et une réserve pour les demandes nouvelles ; suivi (revue annuelle par la direction) illustré par un indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*1.1 a) – Le bilan du schéma directeur 2024-2028 : trois limites*

| Limite | Faits (annexe 1.2) | Conséquence |
|---|---|---|
| **1. Un plan de charge technique, pas une planification stratégique** | une liste de vingt projets, sans diagnostic, sans orientations, sans système d'information visé ; 10 des 12 projets réalisés sont des projets d'infrastructure ; rien sur le site marchand (17 % du chiffre d'affaires), l'export (28 %), l'origine des ingrédients ni la mission prise en 2022, c'est-à-dire avant sa rédaction ; la directrice des systèmes d'information le dit elle-même : « notre plan de charge, pas une stratégie » | le système d'information a été modernisé sans être aligné sur ce qui fait la valeur de l'entreprise ; les enjeux d'« OLMIRÈNE 2032 » n'y trouvent aucun appui |
| **2. Un document de la DSI seule, sans arbitrage par la direction** | rédigé en six semaines après des entretiens avec deux des six directeurs ; le comité de direction en a seulement « pris acte » ; 10 projets ajoutés en cours de route, à la demande d'un directeur ou du directeur général, soit la moitié du nombre de projets prévus, ont absorbé environ 40 % du temps des équipes de projet ; le remplacement du logiciel de gestion des formules a été abandonné « faute de ressources » | aucune priorité partagée : le portefeuille s'est fait au fil des demandes ; un projet critique, abandonné en 2025, devient en 2028 une urgence liée au départ de son unique développeur (annexe 1.6) |
| **3. Ni pilotage, ni révision, ni capacité d'adaptation** | aucun indicateur de suivi (« nous savons ce que nous avons livré, pas ce que cela a apporté ») ; jamais revu depuis 2023 ; aucun principe pour intégrer une entreprise rachetée, alors que PÉTALUNE l'a été en avril 2028 | la direction ne sait pas ce que le système d'information a apporté ; le schéma directeur est devenu caduc dès le premier changement de stratégie |

Les parts du bilan (60 % de projets réalisés, 25 % abandonnés, 15 % en cours) ne suffisent pas à juger le schéma directeur : elles mesurent l'exécution d'une liste, pas sa contribution à la stratégie.

*1.1 b) – La structure du schéma directeur 2029-2032*

**Schéma directeur et plan de projet** (0,5 pt). Le **schéma directeur du système d'information** est un document de planification qui fixe, pour trois à cinq ans et à partir de la stratégie de l'organisation, les orientations du système d'information, la cible visée, le portefeuille de projets priorisé et la trajectoire pour y parvenir ; il est piloté par la direction et révisé chaque année (annexe 1.8 ; F01 § 3.1). Un **plan de projet** organise la réalisation d'**un seul** projet : tâches, durées, ressources, jalons, livrables. Le remplacement du logiciel de gestion des formules est un projet de la feuille de route du schéma directeur ; son diagramme de Gantt (question 1.5) relève de son plan de projet, non du schéma directeur. Le schéma directeur 2024-2028 d'OLMIRÈNE était en réalité un plan de charge de projets, sans stratégie.

**La structure proposée** :

| Rubrique | Contenu pour OLMIRÈNE |
|---|---|
| **1. Diagnostic** (0,5 pt avec la vision cible) | inventaire et état des applications des deux entreprises (PGI de 2014 sur site, logiciel des formules de 2006 dépendant d'une seule personne, site en régie, nombreux tableurs, logiciels loués de PÉTALUNE sans lien avec ceux d'OLMIRÈNE) ; bilan du schéma 2024-2028 ; besoins et satisfaction des six directions, des trois filiales, de l'usine et de PÉTALUNE, recueillis par entretiens avec tous ; dépenses du système d'information (8,5 M€, 2,5 % du chiffre d'affaires) et charge de la DSI de 36 personnes |
| **2. Vision cible 2032** | un système d'information de **groupe**, cohérent mais pas uniforme : des référentiels et un socle communs (finance, suivi des ventes, données des produits et des clients), des échanges par interfaces plutôt que par ressaisies, des outils propres à chaque marque là où ils font sa différence ; des principes d'architecture et d'intégration valables pour toute entreprise rachetée ; un système d'information sûr, sobre et au service de la mission |
| **3. Axes stratégiques** (0,5 pt) | **axe 1** « Intégrer PÉTALUNE sans la ralentir » (objectif 1) : convergence progressive des deux systèmes d'information et règles communes ; **axe 2** « Vendre en ligne et à l'export » (objectif 2) : site marchand commun en plusieurs langues et devises, relié au PGI, à l'entrepôt et au programme de fidélité ; **axe 3** « Garantir l'origine des ingrédients et l'authenticité des produits » (objectif 3) : remplacement du logiciel de gestion des formules, traçabilité de l'ingrédient au produit ; **axe 4** « Un système d'information sûr, sobre et cohérent avec la mission » (objectif 4) : sécurité, sobriété des équipements et des applications, critères de mission dans les décisions |
| **4. Feuille de route** (0,5 pt avec le suivi) | portefeuille de projets classés par valeur, risque et charge, en deux vagues : **2029-2030** pour les urgences et les fondations (logiciel des formules avant la fin de 2029, gouvernance du système d'information, interfaces entre les deux systèmes, contrat et construction du site commun avant novembre 2030) ; **2031-2032** pour la suite (traçabilité, convergence de la comptabilité) ; jalons, dépendances, capacité de la DSI ; une **réserve de capacité** pour les demandes nouvelles, qui passent par l'instance d'arbitrage (question 1.2) au lieu de déborder la feuille de route |
| **5. Suivi et révision** | indicateurs par axe et indicateur de résultat des projets, revus chaque année par le comité stratégique du système d'information ; révision annuelle de la feuille de route ; compte rendu au comité de mission sur l'axe 4 |

**Indicateur de suivi (exemple)** : *part des projets du schéma directeur qui atteignent le résultat attendu un an après leur mise en service*. Formule : projets dont l'objectif de résultat fixé dans leur fiche est atteint un an après la mise en service / projets mis en service depuis au moins un an × 100. Source : fiches des projets et bilan annuel établi par la DSI avec les directions bénéficiaires. Fréquence : annuelle, lors de la revue du schéma directeur. Cible : au moins 75 %. Axe : financier, au sens de la contribution du système d'information à l'entreprise. Il répond au constat de la DSI (« pas ce que cela a apporté »).

Le schéma directeur répond ainsi à la demande du directeur général : il part des objectifs, la direction le pilote et il dit chaque année où en est l'entreprise.

**Réponses tolérées**
- Démarche d'élaboration présentée à la place de la structure (cadrage, diagnostic, orientations, cible, plan d'action, pilotage), si chaque étape produit la rubrique correspondante pour OLMIRÈNE.
- Axes formulés autrement (données, sécurité, expérience client) s'ils sont chacun reliés à un objectif d'« OLMIRÈNE 2032 » et à un constat des annexes ; un cinquième axe transversal (compétences de la DSI, données) accepté.
- Autre indicateur de suivi complet : taux d'atteinte des jalons de la feuille de route, ou indicateur de résultat d'un axe (part des ventes en ligne directes dans le chiffre d'affaires, délai de mise en ligne d'une offre). Pour l'indicateur proposé, axe processus ou client accepté s'il est justifié, le résultat attendu d'un projet n'étant pas toujours financier.
- Limites formulées autrement (ignorance du commerce en ligne et de l'export, absence de lien avec la mission, rachat non anticipé), si elles sont étayées par l'annexe 1.2.

**Erreurs fréquentes**
- *Schéma directeur confondu avec un plan de projet* : diagramme de tâches ou liste de projets présentés comme un schéma directeur (ET-07).
- *Alignement réduit à la modernisation technique* : axes « nouveaux serveurs », « montée de version du PGI » sans lien avec les objectifs (ET-06 ; `JUR-G02`).
- *Bilan réduit aux pourcentages de projets réalisés*, sans analyse de leur contribution (`JUR-T03` analyser, ne pas décrire).
- *Démarche d'un premier schéma directeur avec la liste de ses acteurs, modèle SAM, analyse stratégique générale d'OLMIRÈNE ou chiffrage des axes* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Schéma directeur du système d'information | horizon de trois à cinq ans, diagnostic, cible, portefeuille, pilotage et révision ; distinction avec le plan de projet | F01 § 3.1 et § 3.2 ; ET-07 | notion de cours |
| Indicateur à cinq champs | formule, source, fréquence, cible, axe | F09 ; 00_LISEZMOI | notion de cours |

---

### 1.2 – La gouvernance du système d'information du groupe (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.a` « Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité » ; `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (compte rendu du comité de direction, témoignages), 1.1 (organisation du groupe, comité de mission, PÉTALUNE, plan « OLMIRÈNE 2032 ») et 1.8 (gouvernance du système d'information).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du système d'information définie (la direction évalue, oriente et surveille ; distincte du management) et appliquée au cas : arbitrage par la DSI seule ou par le directeur général au cas par cas, entités sans voix, aucun indicateur | 0,5 |
| a-2 | Instances : composition, rôle et fréquence, avec la place de la marque OLMIRÈNE, de l'usine, des filiales, de PÉTALUNE (autonomie dans un cadre commun) et du comité de mission (1 pt si toutes les parties prenantes sont associées ; 0,5 si l'une manque) | 1 |
| a-3 | Trois règles d'arbitrage des demandes, précises et applicables (point d'entrée unique, critères publiés, délégation et escalade) | 0,5 |
| a-4 | Premier indicateur de pilotage complet (formule, source, fréquence, cible, axe), relié à un constat de l'annexe 1.3 | 0,5 |
| a-5 | Indicateur de durabilité complet, intégré à la gouvernance (et non isolé), relié à la demande du comité de mission | 0,5 |

**Réponse attendue**

*La gouvernance du système d'information et la situation d'OLMIRÈNE* (0,5 pt)

La **gouvernance du système d'information** est l'ensemble des instances, des rôles et des règles par lesquels la direction **évalue** les besoins et les options, **oriente** l'usage du système d'information par ses décisions et **surveille** ses résultats, au service de la stratégie ; le **management** (la DSI, les chefs de projet) planifie et exécute dans ce cadre. COBIT 2019, référentiel de l'ISACA, distingue ainsi gouvernance et management (annexe 1.8 ; F02 § 2 et § 3). Elle associe les parties prenantes clés et suit des indicateurs de performance et de durabilité.

À OLMIRÈNE, il n'existe qu'une gouvernance de fait : la DSI classe seule environ 200 des 240 demandes, « selon l'urgence qu'elle leur attribuait », alors qu'elles relèvent de « choix d'entreprise » (Mme CARBOUNEL) ; le directeur général tranche les 40 autres au cas par cas, au profit de celui qui insiste ; 130 demandes attendent sans date ; l'usine n'a obtenu que 5 de ses 35 demandes (une sur sept) ; les filiales n'ont pas d'interlocuteur et l'une d'elles a souscrit seule un logiciel ; PÉTALUNE choisit seule ses outils ; aucun indicateur n'est présenté au comité de direction ; le comité de mission ne sait pas ce que le système d'information fait pour la mission. La présidente demande un dispositif « lisible : qui décide de quoi, quand, et selon quels critères ».

*Les instances* (1 pt)

| Instance | Composition | Rôle | Fréquence |
|---|---|---|---|
| **Comité stratégique du système d'information du groupe** | le directeur général (président), les six directeurs, dont le directeur de l'export pour les filiales, la directrice des systèmes d'information, l'un des fondateurs de PÉTALUNE ; le responsable de la gouvernance du système d'information du groupe (vous) en assure le secrétariat ; la présidente du comité de mission est invitée une fois par an | valide le schéma directeur 2029-2032 et sa révision annuelle ; arbitre le portefeuille et les projets importants ; fixe les règles communes du groupe (sécurité, données des clients et des produits, interfaces, choix des logiciels loués) ; tranche les désaccords remontés ; suit les indicateurs | trimestrielle en 2029, puis semestrielle |
| **Comité d'arbitrage des demandes et des projets** | vous (animation), la DSI, un **correspondant du système d'information par entité** : marque OLMIRÈNE (marketing et commerce en ligne), usine et entrepôt, recherche et formulation, finance, filiales de distribution (un correspondant désigné par les trois filiales), PÉTALUNE | reçoit toutes les demandes, les classe selon les règles publiées, décide dans la limite de la capacité allouée, renvoie au comité stratégique les demandes importantes ou contestées, publie ses décisions | mensuelle |
| **Comité de mission** (instance existante, consultée) | — | reçoit chaque année un compte rendu de la contribution du système d'information à la mission, avec l'indicateur de durabilité ci-dessous, et donne son avis | annuelle |

**PÉTALUNE** conserve un **espace d'autonomie** : elle décide seule de ses outils locaux tant qu'ils respectent les règles communes fixées par le comité stratégique, où elle siège. Elle n'est ni absorbée par « la lourdeur du siège », ni laissée hors de la gouvernance (objectif 1 d'« OLMIRÈNE 2032 »).

*Trois règles d'arbitrage des demandes* (0,5 pt)
1. **Point d'entrée unique** : toute demande est déposée par le correspondant de l'entité dans une fiche (besoin, bénéfice attendu, objectif d'« OLMIRÈNE 2032 » servi, urgence, charge estimée en ordre de grandeur) ; plus aucune demande directe à un développeur, ni décision au cas par cas.
2. **Critères publiés** : les demandes sont classées selon des critères connus de tous et notés de la même façon : contribution aux objectifs d'« OLMIRÈNE 2032 » et à la mission, obligation (sécurité, continuité de l'usine), valeur pour l'entité, risque, sobriété, charge ; une part de la capacité de la DSI est réservée à chaque entité (usine, filiales, PÉTALUNE), pour que la priorité ne revienne plus à « celui qui insiste plus fort ».
3. **Délégation et escalade** : sous un seuil de charge fixé, la DSI traite les demandes dans une file visible par tous ; une demande propre au périmètre de PÉTALUNE ou d'une filiale, qui respecte les règles communes, est décidée par l'entité et déclarée au comité d'arbitrage ; au-delà du seuil, ou en cas de désaccord, le comité stratégique tranche.

*Deux indicateurs de pilotage* (0,5 pt chacun)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des demandes arbitrées dans le mois** | demandes ayant reçu une décision (acceptée, refusée ou reportée avec une date) dans les 30 jours suivant leur dépôt / demandes déposées × 100, avec une lecture par entité | outil de suivi des demandes (point d'entrée unique) | mensuelle, au comité d'arbitrage ; synthèse au comité stratégique | au moins 90 % en 2029 (aujourd'hui 130 demandes sur 240 attendent sans date) | processus |
| **Part des projets approuvés évalués sur la grille « mission et sobriété »** (critère de durabilité) | projets approuvés dont la fiche de décision comporte l'évaluation de leur contribution à la mission et de leur effet environnemental (équipements, données, énergie) / projets approuvés × 100 | relevés de décisions du comité d'arbitrage et du comité stratégique | semestrielle ; présentée chaque année au comité de mission | 100 % dès 2029 | environnement |

Le second indicateur est **intégré** à la décision : il ne s'ajoute pas en annexe du tableau de bord, il porte sur la façon dont le groupe décide, ce que demandait le comité de mission. Les deux indicateurs sont lus avec les indicateurs d'axe du schéma directeur (question 1.1).

**Réponses tolérées**
- Comitologie différente (un seul comité mensuel du système d'information avec une revue stratégique semestrielle ; comités par domaine) si toutes les parties prenantes y sont associées et si les rôles sont distincts.
- Présence de la présidente au comité stratégique, ou rapport annuel que lui remet le directeur général, si la direction garde la décision.
- Autres indicateurs complets : satisfaction des entités à l'égard des arbitrages, part de la capacité de projet consacrée aux axes d'« OLMIRÈNE 2032 » ; en durabilité, durée moyenne d'usage des postes de travail remplacés, part des équipements reconditionnés achetés, si l'indicateur est relié aux décisions de la gouvernance.
- Mention des domaines de COBIT 2019, si elle reste appliquée au cas.

**Erreurs fréquentes**
- *Gouvernance confondue avec le management de la DSI*, ou laissée à la DSI seule (`JUR-G06` vocabulaire précis).
- *PÉTALUNE soumise à toutes les procédures du siège, ou laissée hors du dispositif*, contrairement à l'objectif 1 (`JUR-T08` exploiter toutes les annexes).
- *Indicateurs génériques ou incomplets*, ou indicateur de durabilité isolé dans une liste à part (ET-18 ; limite du programme).
- *Analyse juridique du comité de mission, modèle d'organisation de la DSI (centralisée, fédérale), tensions entre la DSI et les métiers développées pour elles-mêmes* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| COBIT 2019 (ISACA) | gouvernance distincte du management ; évaluer, diriger, surveiller | `cobit_2019` ; F02 § 2 et § 3 | en vigueur [V] |
| Comitologie du système d'information | comité stratégique, comité d'arbitrage, rôles | F02 § 6 | notion de cours |
| Indicateurs intégrés | indicateurs à cinq champs, durabilité intégrée | F09 ; F01 § 6 | notion de cours |

---

### 1.3 – La convergence des deux systèmes d'information (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.c` « Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (applications par domaine, constats, deux scénarios), 1.1 (systèmes d'information des deux entreprises, plan « OLMIRÈNE 2032 ») et 1.8 (urbanisation, interopérabilité, données personnelles).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Urbanisation définie (zones, quartiers, îlots, échanges maîtrisés ; démarche stratégique) et applications des deux entreprises regroupées par zones | 0,5 |
| a-2 | Défauts de cohérence relevés au regard des règles d'urbanisme : fonctions en double, données de référence sans propriétaire, zone d'échange absente et ressaisies, pilotage impossible ; atouts pour converger (interfaces publiées, module d'échanges du PGI) | 0,5 |
| a-3 | Les deux scénarios appréciés au regard d'« OLMIRÈNE 2032 » et scénario recommandé, argumenté (convergence par zone, ou l'un des deux scénarios aménagé et justifié) | 0,5 |
| a-4 | Interopérabilité de la transition : échanges automatiques des commandes vers le PGI, correspondance des références et des clients, règles communes, étapes ; données personnelles des clients protégées par le RGPD, en principe | 0,5 |

**Réponse attendue**

*L'urbanisation et la cohérence des deux systèmes d'information*

**Urbaniser** le système d'information, c'est l'organiser, comme une ville, en grandes **zones**, subdivisées en **quartiers** et en **îlots**, faiblement dépendants les uns des autres et reliés par des échanges maîtrisés, pour qu'il évolue avec la stratégie sans tout reconstruire. Ses règles : une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire, les échanges passent par une zone d'échange plutôt que par des liens improvisés ou des ressaisies (annexe 1.8 ; F03 § 1). C'est une démarche stratégique : elle part ici de l'objectif d'intégrer PÉTALUNE en préservant son agilité.

Les applications des deux entreprises, regroupées par zones (0,5 pt avec la définition) :

| Zone | Quartiers | OLMIRÈNE | PÉTALUNE |
|---|---|---|---|
| **Opérations métier** | formulation ; achats et production ; ventes et commandes ; commerce en ligne ; relation client et fidélité ; stocks et logistique | logiciel des formules, PGI, site et application de CORALVIS, outil de relation client, logiciel de l'entrepôt | tableur partagé, gestion commerciale et des stocks louée, plateforme de commerce en ligne louée, fichier de clients de la plateforme |
| **Support** | finance et comptabilité | PGI | comptabilité louée |
| **Pilotage** | suivi des ventes du groupe | PGI, alimenté pour PÉTALUNE par une ressaisie hebdomadaire | — |
| **Référentiels** | produits, clients, ingrédients | tableurs (fiches des produits), outil de gestion de la relation client (Cercle OLMIRÈNE) | fichiers propres à chaque logiciel loué |
| **Échanges** | interfaces entre applications | module d'échanges du PGI, jamais utilisé | interfaces de programmation publiées, non utilisées |

Les défauts de cohérence (0,5 pt) :
- **Des fonctions en double** dans chaque quartier : deux sites marchands, deux fichiers de clients, deux comptabilités, deux gestions des stocks.
- **Des données de référence sans propriétaire unique** : les 120 références de PÉTALUNE n'existent pas dans le PGI ; personne ne connaît le nombre de clients communs.
- **Une zone d'échange vide** : aucune interface ; une journée de ressaisie par semaine, avec des écarts fréquents.
- **Un pilotage impossible** : le directeur administratif et financier ne peut pas suivre les ventes du groupe.
- **Des atouts** : les logiciels loués de PÉTALUNE offrent des interfaces publiées et documentées ; le PGI peut recevoir des commandes par son module d'échanges.

*Le scénario de convergence recommandé* (0,5 pt)

- Le **scénario 1** (« tout basculer dans le PGI ») donne une cohérence maximale, mais il impose en 18 mois un PGI installé sur site en 2014 à une entreprise née dans les logiciels en ligne, remplace des outils qui fonctionnent et que les équipes ont choisis, et retire à PÉTALUNE la réactivité qui fait sa force : il contredit l'objectif 1. C'est l'erreur qui confond alignement et standardisation logicielle.
- Le **scénario 2** (« laisser coexister ») préserve l'agilité, mais il garde les doublons, les ressaisies et l'absence de pilotage du groupe : il contredit l'objectif 4 et la demande du directeur général d'un système « cohérent ».
- **Recommandation : une convergence différenciée par zone**, en étapes :
  - **converger** ce qui ne différencie pas les marques et conditionne le pilotage du groupe : le **suivi des ventes** dès 2029, puis une **comptabilité unique** dans le PGI à moyen terme ; des **référentiels communs** des produits et des clients, chacun avec un propriétaire unique ;
  - **mutualiser** le **commerce en ligne** dans le site commun déjà décidé (annexe 1.5), et la **formulation** dans le futur logiciel de gestion des formules, qui accueillera les formules solides de PÉTALUNE (annexe 1.6) ;
  - **préserver** les outils de PÉTALUNE là où ils portent sa réactivité (gestion commerciale et des stocks de l'atelier, petites séries), reliés au reste du groupe par des interfaces.

Ce scénario combine la cohérence demandée par le directeur général et l'agilité promise aux fondateurs.

*L'interopérabilité nécessaire pendant la transition* (0,5 pt)

L'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les comprendre de la même façon ; elle n'est pas seulement technique, elle est aussi sémantique (mêmes définitions) et organisationnelle (qui est responsable de quoi) (annexe 1.8 ; F03 § 3).
- **Supprimer la ressaisie** : les commandes de PÉTALUNE sont transmises chaque jour au PGI, depuis les interfaces publiées de sa gestion commerciale vers le module d'échanges du PGI, sans détail technique des échanges à définir ici.
- **Faire correspondre les données** : créer les 120 références de PÉTALUNE dans le PGI et tenir une table de correspondance des codes des produits et des clients, avec des définitions communes (canal, produit, client), en attendant les référentiels communs.
- **Fixer les règles de chaque échange** : contenu, fréquence, propriétaire de la donnée, responsable du contrôle et de la correction des écarts ; les échanges passent par la zone d'échange, jamais par des liens improvisés.
- **Protéger les données personnelles** : le rapprochement des deux fichiers de clients porte sur des données protégées par le RGPD, en principe ; il se décide dans le respect du RGPD, sans analyse juridique attendue ici.
- **Avancer par étapes** : interface des ventes en 2029, site commun en 2030, comptabilité unique ensuite ; les interfaces de transition disparaissent quand la zone a convergé.

**Réponses tolérées**
- Autre découpage en zones (par exemple « relation client » en zone propre) s'il couvre toutes les applications de l'annexe 1.4 et sert l'analyse.
- Scénario 1 recommandé de façon progressive, si l'agilité de PÉTALUNE est explicitement préservée (outils de l'atelier conservés, calendrier par étapes) ; scénario 2 aménagé par des interfaces et des référentiels communs, s'il supprime les ressaisies et permet le pilotage du groupe.
- Comptabilité de PÉTALUNE conservée et reliée au PGI par une interface, si le choix est justifié.
- Couche d'intégration (bus d'échanges, plateforme d'interfaces) citée en principe.

**Erreurs fréquentes**
- *Urbanisation réduite à un inventaire technique* (serveurs, réseaux) ou à une simple cartographie, sans règles ni cible (ET-20 ; `JUR-G07`).
- *Convergence réduite au choix d'un logiciel unique* (ET-06 ; `JUR-G02`).
- *Interopérabilité seulement technique*, sans définitions communes ni responsables (ET-36).
- *Cartographie applicative détaillée, architecture technique cible, description des formats ou des interfaces, évaluation de l'acquisition* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Urbanisation | zones, quartiers, îlots ; règles d'urbanisme ; démarche | F03 § 1 ; ET-20 | notion de cours |
| Interopérabilité et cohérence inter-organisationnelle | interfaces, référentiels partagés, calendrier de bascule | F03 § 3 ; ET-36 | notion de cours |
| RGPD | données personnelles des clients des deux marques, en principe | `rgpd` | en vigueur [V] |

---

### 1.4 – Le contrat du site marchand commun (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.b` « Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (les deux sites, le projet de site commun, les trois formules, les positions), 1.1 (canaux de vente, saisonnalité, PÉTALUNE, plan « OLMIRÈNE 2032 ») et 1.8 (contrats de prestation informatique, réversibilité, données personnelles).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Régie, forfait, tierce maintenance applicative et SaaS caractérisés (engagement du prestataire, porteur du risque, cas d'usage) | 0,5 |
| a-2 | Les trois formules comparées sur les quatre critères, avec les faits de l'annexe 1.5 (1 pt si les trois formules sont comparées sur les quatre critères ; 0,5 si un critère ou une formule manque) | 1 |
| a-3 | Formule recommandée, justifiée par la stratégie du système d'information (« OLMIRÈNE 2032 », convergence) et assortie de conditions de gouvernance contractuelle (réversibilité, niveaux de service, responsable et comité de suivi) | 0,5 |

**Réponse attendue**

*Les types de contrats* (0,5 pt)
- La **régie** met à disposition des compétences facturées au temps passé, **sous la direction du client** : le prestataire s'engage sur les moyens, le client porte le risque de délai et de résultat ; elle convient à un besoin évolutif, à condition que le client sache piloter.
- Le **forfait** engage le prestataire sur un **résultat défini** (un livrable conforme à un cahier des charges) à **prix et délai fixés** : le prestataire porte le risque de dépassement ; il suppose un besoin stable et bien spécifié, sinon il multiplie les avenants.
- La **tierce maintenance applicative** (TMA) confie à un prestataire la maintenance corrective et évolutive d'une application, avec des niveaux de service.
- Le **SaaS** loue un logiciel en ligne standard, paramétré mais non développé : l'éditeur assure l'hébergement, les mises à jour et la montée en charge ; le client garde la responsabilité de ses données, de ses accès et de sa réversibilité (annexe 1.8 ; F04 § 1 ; F03 § 5).

*La comparaison des trois formules* (1 pt)

| Critère | 1. Forfait puis TMA par CORALVIS | 2. Plateforme SaaS paramétrée | 3. Régie maintenue |
|---|---|---|---|
| **Maîtrise du besoin** | exige un cahier des charges précis, que personne ne rédige aujourd'hui ; le cœur du besoin est stable (catalogue, commande, paiement), mais les offres du marketing changent sans cesse : risque d'avenants | les besoins exprimés (langues, devises, montée en charge, offres lancées par les équipes) sont des fonctions standard d'une plateforme ; le groupe adapte ses pratiques au standard, comme PÉTALUNE le fait déjà ; la reconnaissance des membres du Cercle OLMIRÈNE et les échanges avec le PGI et l'entrepôt demandent des connecteurs, à vérifier dans le paramétrage avant de choisir | aucune spécification nécessaire, mais c'est la situation actuelle : personne ne fixe les priorités ni ne contrôle le temps facturé |
| **Partage du risque** | risque de coût et de délai de la refonte porté par l'agence ; niveaux de service en maintenance | paramétrage au prix fixé par l'intégrateur ; hébergement, mises à jour et montée en charge portés par l'éditeur ; limites du paramétrage acceptées par le groupe | tout le risque reste au groupe : 600 k€ en 2025, 900 k€ en 2027 (+ 50 %) pour 40 puis 35 évolutions |
| **Dépendance et réversibilité** | la dépendance à CORALVIS demeure : trois développeurs connaissent le code, conservé chez l'agence, sans documentation ; l'offre ne dit rien de leur remise | dépendance envers l'éditeur, qui héberge les données ; mais une plateforme standard peut être paramétrée par plusieurs intégrateurs ; réversibilité à exiger (restitution des données des clients, des commandes et du catalogue) | dépendance maximale envers l'agence, qui « connaît le site mieux que personne » |
| **Réactivité avant les fêtes** | chaque évolution reste une demande à l'agence : les niveaux de service de la TMA encadrent surtout les délais de correction ; les évolutions, comme une offre de Noël, dépendent de la charge de l'agence, et les équipes du groupe ne peuvent pas lancer elles-mêmes une offre | les équipes lancent elles-mêmes une offre (deux jours chez PÉTALUNE) ; montée en charge de novembre et de décembre (35 % des ventes en ligne) assurée par l'éditeur | évolutions demandées en septembre livrées en janvier ; page des coffrets mise en ligne le 5 décembre 2027 |

*La recommandation* (0,5 pt)

**La formule 2, plateforme de commerce en ligne en SaaS paramétrée**, sert le mieux la stratégie du système d'information :
- elle prolonge l'**objectif 1** d'« OLMIRÈNE 2032 » en s'appuyant sur la pratique et le savoir-faire de PÉTALUNE, au lieu de les faire disparaître, et s'inscrit dans la convergence par zone (question 1.3) ;
- elle sert l'**objectif 2** : plusieurs langues et devises pour l'export, autonomie des équipes pour lancer les offres de fin d'année, montée en charge de novembre et de décembre ;
- elle réduit la dépendance envers un code spécifique détenu par une agence et met fin à une régie qui dérive.

Elle n'est acceptable qu'avec une **gouvernance contractuelle** explicite :
- un contrat d'abonnement assorti de **niveaux de service** renforcés en novembre et en décembre, et d'une **clause de réversibilité** : restitution des données des clients, des commandes et du catalogue dans un format exploitable, assistance au changement de plateforme ;
- les **données personnelles** des clients et des membres du Cercle OLMIRÈNE, hébergées chez l'éditeur, protégées par le RGPD, en principe : leur localisation et leur protection figurent au contrat ;
- les **échanges** avec le PGI et le logiciel de l'entrepôt passent par la zone d'échange, sous le contrôle de la DSI ;
- le paramétrage est réalisé au forfait par l'intégrateur, avec une recette avant la mise en ligne de novembre 2030 ;
- un **responsable du contrat** au sein du groupe (direction du commerce en ligne, avec la DSI) et un **comité de suivi** trimestriel (niveaux de service, commissions, évolutions de la plateforme) ;
- la régie de CORALVIS est limitée à la maintenance du site actuel jusqu'à la bascule, avec un plafond, des priorités fixées par le groupe et la remise de la documentation.

**Réponses tolérées**
- Formule 1 recommandée si elle est justifiée par un besoin de différenciation que le standard ne couvre pas, à condition d'exiger la remise du code et de la documentation, des niveaux de service en maintenance, un pilote interne et un cahier des charges rédigé par le groupe.
- Critères complétés (coût global en ordre de grandeur, sécurité, sobriété), si les quatre critères demandés sont traités.
- Toute autre condition pertinente de gouvernance contractuelle (clause d'audit, indicateurs de suivi), sans analyse juridique.

**Erreurs fréquentes**
- *Régie et forfait inversés* : « la régie transfère le risque au prestataire » (ET-31).
- *SaaS présenté comme déchargeant le groupe de toute responsabilité*, ou réversibilité oubliée (ET-30 ; `JUR-G11`).
- *Recommandation sans lien avec la stratégie du système d'information ni avec PÉTALUNE* (`JUR-T01`).
- *Analyse juridique des contrats, négociation, procédure de choix d'un prestataire ou chiffrage comparé des formules* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Types de contrats | régie, forfait, TMA, SaaS ; porteur du risque ; cas d'usage | F04 § 1 ; ET-31 | notion de cours |
| SaaS, responsabilité et réversibilité | données et accès restent au client ; réversibilité prévue dès la signature | F03 § 5 ; F04 § 4 et § 6 ; ET-30 | notion de cours |
| Gouvernance de la relation | responsable du contrat, comités, niveaux de service | F04 § 5 | notion de cours |
| RGPD | données personnelles des clients hébergées chez l'éditeur, en principe | `rgpd` | en vigueur [V] |

---

### 1.5 – La conduite du projet de remplacement du logiciel de gestion des formules (3 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.b` « Méthodologies de gestion de projet (cycle en V, agile, hybride) » ; `1.5.d` « Planification des ressources, délais, coûts et qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (note de la directrice de la recherche et de la formulation, liste des tâches, jalons), 1.1 (formulateurs, PÉTALUNE) et 1.8 (méthodes de conduite de projet, diagramme de Gantt).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cycle en V, méthodes agiles et approche hybride présentés (principe, conditions d'emploi) | 0,5 |
| a-2 | Approche hybride recommandée et justifiée par la nature des besoins (stables pour le socle, la reprise, l'interface et la bascule ; mouvants pour les écrans), par la date imposée et par la dépendance envers une seule personne ; rôles des acteurs du cas (sponsor, référents, équipe de réalisation, comité de pilotage) | 1 |
| b-1 | Diagramme de Gantt lisible : sept tâches placées sur l'axe des semaines et des mois, antériorités respectées, tâches B, C et D en parallèle, ressources, deux jalons | 1 |
| b-2 | Fin du projet à la fin de la semaine 34, mi-novembre 2029 (suite A, B, E, F, G : 8 + 16 + 4 + 4 + 2 = 34 semaines) ; jalon de mise en service tenu, avec six semaines d'avance sur la fin de décembre 2029, à condition de mener B, C et D en parallèle | 0,5 |

**Réponse attendue**

*1.5 a) – Une approche hybride*

Le **cycle en V** enchaîne l'expression du besoin, la spécification, la conception et la réalisation, puis remonte par les tests et la recette, chacun en miroir d'une étape de conception ; il convient à un besoin stable, à une forte exigence de contrôle et à une date ferme, mais il découvre tard les écarts (effet tunnel). Les **méthodes agiles**, comme Scrum (The Scrum Guide, version de novembre 2020), procèdent par cycles courts d'un mois au plus, chacun livrant un résultat essayé par les utilisateurs, avec un responsable du produit qui ordonne les besoins ; elles conviennent à un besoin qui se découvre en chemin, à condition que les utilisateurs soient disponibles. L'**approche hybride** combine les deux (annexe 1.8 ; F05 § 2) (0,5 pt).

Elle convient au projet (1 pt avec les rôles) :
- **en V pour le socle, la reprise, l'interface, la recette et la bascule** (tâches A, B, C, E, G) : les besoins sont **stables**, décrits depuis 2006 et appelés à ne pas changer (formules, ingrédients, fiches de sécurité, droits d'accès) ; la reprise de 1 200 formules actives, de 9 000 formules archivées et de 1 500 ingrédients exige spécifications, contrôles et une recette formelle ; la **date est imposée** par le départ de M. MALTERNE le 31 décembre 2029, seul à connaître l'ancien logiciel ;
- **en cycles courts pour les écrans des formulateurs** (tâche D, trois cycles de quatre semaines conclus par un essai) : les besoins sont **mouvants**, les formulateurs « ne savent pas encore comment ils veulent travailler » ; chaque cycle montre un résultat, recueille les remarques et ajuste la liste ordonnée des besoins ; l'adhésion des formulateurs se construit en chemin ;
- **les liens avec le futur référentiel des produits**, dont le contenu n'est pas arrêté, sont traités après la mise en service, par un nouvel incrément, pour ne pas mettre en péril la date.

**Les rôles** :

| Rôle | Titulaire | Responsabilités |
|---|---|---|
| Sponsor et maîtrise d'ouvrage | Mme Clotilde ARMANGEAT, directrice de la recherche et de la formulation | porte le projet, valide le socle (jalon 1) et prononce la recette |
| Utilisateurs référents, dont le responsable du produit pour les écrans | les deux formulateurs référents, dont celui de PÉTALUNE | expriment et ordonnent les besoins, essaient chaque cycle, préparent la recette, veillent à l'entrée des formules solides |
| Maîtrise d'œuvre | l'éditeur du progiciel, le chef de projet de la DSI, l'équipe des interfaces | paramètrent, relient au PGI, conduisent les tests |
| Expert de l'existant | M. Gilbert MALTERNE | reprise des données, bascule et transmission de sa connaissance de l'ancien logiciel avant son départ |
| Comité de pilotage | directrice de la recherche et de la formulation, DSI, chef de projet, éditeur ; vous, au titre du portefeuille | suit les délais et les jalons, décide, tous les mois |

*1.5 b) – Le diagramme de Gantt, la date de fin et le jalon*

Semaine 1 = première semaine de mars 2029 ; quatre semaines par mois ; une tâche commence dès que ses antériorités sont achevées.

| Tâche | Durée | Antériorités | Semaines | Mois | Ressources | Barre (une case = un mois, de mars à décembre 2029) |
|---|---|---|---|---|---|---|
| A – Cadrage et paramétrage du socle | 8 | — | 1 à 8 | mars et avril 2029 | éditeur, chef de projet de la DSI, formulateurs référents | ■■□□□□□□□□ |
| ◆ Jalon 1 : validation du socle | — | A | fin de la semaine 8 | fin avril 2029 | Mme ARMANGEAT | |
| B – Reprise des données | 16 | A | 9 à 24 | mai à août 2029 | M. MALTERNE, éditeur | □□■■■■□□□□ |
| C – Interface avec le PGI | 6 | A | 9 à 14 | mai à mi-juin 2029 | équipe des interfaces de la DSI, éditeur | □□■◧□□□□□□ |
| D – Écrans des formulateurs (trois cycles de quatre semaines) | 12 | A | 9 à 20 | mai à juillet 2029 | formulateurs référents, éditeur | □□■■■□□□□□ |
| E – Recette d'ensemble | 4 | B, C, D | 25 à 28 | septembre 2029 | formulateurs référents, chef de projet de la DSI | □□□□□□■□□□ |
| F – Formation des formulateurs | 4 | E | 29 à 32 | octobre 2029 | éditeur, formulateurs référents | □□□□□□□■□□ |
| G – Bascule, mise en service, arrêt de l'ancien logiciel | 2 | F | 33 à 34 | première moitié de novembre 2029 | chef de projet de la DSI, M. MALTERNE | □□□□□□□□◧□ |
| ◆ Jalon 2 : mise en service | — | G | fin de la semaine 34 | mi-novembre 2029 | — | |

(■ mois entier ; ◧ première moitié du mois ; ◆ jalon.) (1 pt)

Le projet s'achève à la **fin de la semaine 34, mi-novembre 2029** : la suite la plus longue est A, B, E, F, G, soit 8 + 16 + 4 + 4 + 2 = 34 semaines. Le **jalon de mise en service est tenu**, avec **six semaines d'avance** sur la fin de décembre 2029 (semaine 40), à condition de mener la reprise des données, l'interface et l'adaptation des écrans **en parallèle** : menées l'une après l'autre, les sept tâches demanderaient 52 semaines. La reprise des données, confiée à M. MALTERNE seul, fixe la date de la recette (0,5 pt).

**Réponses tolérées**
- Cycle en V seul, s'il prévoit des maquettes des écrans essayées par les formulateurs avant la recette ; méthode agile pour tout le projet, si la date ferme, la reprise et l'interface sont encadrées (jalons, recette formelle).
- Gantt dessiné à la main avec des barres par semaine, ou tableau des semaines de début et de fin, s'il est lisible et porte les jalons et les ressources.
- Fin du projet exprimée en semaine 34 ou en « novembre 2029 ».

**Erreurs fréquentes**
- *Agile présenté comme l'absence de méthode ou de cahier des charges*, rôles Scrum inventés (ET-32).
- *Méthodes récitées sans lien avec la nature des besoins du projet* (`JUR-P02` ; `JUR-T01`).
- *Tâches B, C et D enchaînées l'une après l'autre*, conduisant à conclure que le jalon n'est pas tenu (52 semaines) ; Gantt sans jalons ni ressources, ou chargé de commentaires non demandés (`JUR-P01`).
- *Calcul des marges, chiffrage du projet, registre des risques ou plan qualité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle en V, méthodes agiles, approche hybride | phases, critères de choix ; hybride socle en V, modules en cycles | F05 § 2 | notion de cours |
| The Scrum Guide (novembre 2020) | cycles d'un mois au plus, responsable du produit, liste ordonnée des besoins | `scrum_guide_2020` ; F05 § 2.2 | en vigueur [V] |
| Acteurs et Gantt à partir d'un texte | sponsor, maîtrise d'ouvrage, maîtrise d'œuvre, comité de pilotage ; tâches, antériorités, ressources, jalons | F05 § 1 et § 4 | notion de cours |

---

### 1.6 – Les savoirs des formulateurs (1 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.b` « Architecture fonctionnelle des systèmes de knowledge management ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (note de la directrice de la recherche et de la formulation, témoignages), 1.1 (formulateurs, PÉTALUNE) et 1.8 (gestion des connaissances, modèle SECI).

**Barème indicatif (1 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Savoirs tacites et explicites distingués et illustrés par les faits de l'annexe 1.7 (jugement sur les émulsions, substitutions, passage au solide, « pourquoi » des choix ; compositions, fiches de sécurité ; cahiers personnels) | 0,5 |
| a-2 | Cartographie de deux savoirs critiques (détenteurs, degré de formalisation, risque de perte) et, pour chacun, un mode de transmission selon le modèle SECI, justifié par le cas | 0,5 |

**Réponse attendue**

*Savoirs tacites et explicites* (0,5 pt)

Un savoir **tacite** est incorporé dans la personne, difficile à formuler, acquis par l'expérience ; un savoir **explicite** est formalisé et transmissible par un document ou une base (annexe 1.8 ; F06 § 1).
- **Tacites** : le jugement de Mme ESPARVIER sur la stabilité d'une émulsion, « à l'aspect et au toucher », qu'elle n'a « jamais écrit » ; le choix par M. VERDOULAC de l'ingrédient de remplacement en cas de rupture ; le passage d'une formule liquide à une formule solide, maîtrisé par Mme LANCRIVEL, qui « ne s'apprend pas dans une fiche » ; plus largement, le « pourquoi » des choix de formulation.
- **Explicites** : la composition des formules, la base des ingrédients et les fiches de sécurité du logiciel de gestion des formules.
- **Entre les deux** : les cahiers de laboratoire sont des écrits, mais personnels, sur papier et inaccessibles aux autres ; environ 40 % des essais n'existent que là. Chez PÉTALUNE, les essais sont notés dans un tableur partagé et les échanges passent par une messagerie instantanée.

*Cartographie de deux savoirs critiques et transmission selon le modèle SECI* (0,5 pt)

Selon le **modèle SECI** (Nonaka et Takeuchi, 1995), la connaissance se crée par quatre conversions : **socialisation** (de tacite à tacite), **externalisation** (de tacite à explicite), **combinaison** (d'explicite à explicite) et **internalisation** (d'explicite à tacite).

| Savoir critique | Détenteurs | Degré de formalisation | Risque de perte | Transmission selon le modèle SECI |
|---|---|---|---|---|
| **Substitution d'un ingrédient naturel en rupture** | M. Raymond VERDOULAC (12 des 15 reformulations de 2027) | faible : en partie dans son cahier personnel, absent du logiciel, qui ne garde pas le « pourquoi » | élevé : départ en 2031 ; ruptures fréquentes ; enjeu de l'origine des ingrédients (objectif 3) | **externalisation** : entretiens d'explicitation et retour d'expérience après chaque reformulation, consignés dans une fiche de substitution (ingrédient remplacé, équivalents, essais écartés, raisons) ; puis **combinaison** : fiches rattachées aux ingrédients dans le nouveau logiciel de gestion des formules, consultables par tous |
| **Passage d'une formule liquide à une formule solide** | Mme Zoé LANCRIVEL, chez PÉTALUNE | très faible : notes dans un tableur partagé de PÉTALUNE, échanges par messagerie | élevé : une seule détentrice, dans une autre entreprise du groupe, alors qu'OLMIRÈNE veut lancer une gamme de soins solides en 2030 | **socialisation** : travail en binôme à la paillasse entre Mme LANCRIVEL et des formulateurs d'Ambrevent sur les premiers produits solides, comme elle le propose ; puis **externalisation** en fiches de méthode, et **internalisation** par les formulateurs d'OLMIRÈNE qui les appliquent |

**Réponses tolérées**
- Le jugement sur la stabilité des émulsions de Mme ESPARVIER, départ en juin 2030, le plus proche, comme l'un des deux savoirs critiques, avec une **socialisation** (compagnonnage d'un formulateur plus jeune) puis une **externalisation** (fiches et courtes vidéos de ses gestes).
- Autre mode de conversion, s'il est justifié par la nature du savoir et par le cas.
- Mention des outils (champ « justification » dans le nouveau logiciel, cahier de laboratoire numérique partagé) en appui, sans réduire la gestion des connaissances à un outil.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la numérisation des cahiers ou à une GED* (ET-21 ; limite du programme).
- *Modes du modèle SECI inversés* (l'externalisation présentée comme le passage de l'explicite au tacite) ou attribués à un autre auteur (F06 § 6).
- *Gestion des compétences, stratégie et gouvernance de la capitalisation, choix d'outils développés pour eux-mêmes* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle SECI (Nonaka et Takeuchi, 1995) | quatre conversions entre savoirs tacites et explicites | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
| Cartographie des connaissances | domaine, détenteur, niveau de formalisation, risque | F06 § 2.1 | notion de cours |
