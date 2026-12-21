# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 32

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Orienter et gouverner le système d'information du groupe élargi | 14 | 1.1 à 1.6 | `exercices/ex94_schema_directeur_gouvernance_groupe_convergence_formules_savoirs` |
| 2 – Organiser, analyser et valoriser les données des produits et des clients | 13 | 2.1 à 2.5 | `exercices/ex95_referentiel_produits_echanges_avis_ruptures_fidelite_refacturation` |
| 3 – Auditer, sécuriser et rendre responsable le système d'information du groupe | 13 | 3.1 à 3.5 | `exercices/ex96_audit_petalune_tracabilite_fetes_fraude_securite_durabilite` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ORIENTER ET GOUVERNER LE SYSTÈME D'INFORMATION DU GROUPE ÉLARGI (14 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES DES PRODUITS ET DES CLIENTS (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données des produits | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 2,5 |
| 2.2 Les échanges avec les clients professionnels | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 2 |
| 2.3 Les avis des clients et les ruptures de stock | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model | 4,5 |
| 2.4 Les données du Cercle OLMIRÈNE | `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 2 |
| 2.5 Les coûts du système d'information et leur refacturation | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 2 |
| **Dossier 2 – Organiser, analyser et valoriser les données des produits et des clients** |  | **13** |

Répartition indicative : connaissances (référentiel de données maîtres, entrepôt et lac de données, interopérabilité et ses niveaux, API et formats ouverts et normalisés, méthodes d'analyse descriptive, exploratoire et prédictive, corrélation et causalité, monétisation directe et indirecte, principes du RGPD, pseudonymisation et anonymisation, centre de coûts et centre de services, refacturation interne, inducteurs, ratio de cadrage) environ 3,5 points (l'item 2.3 b-1 et la moitié des items 2.1-1, 2.1-2, 2.1-3, 2.2-2, 2.4-1, 2.4-2, 2.5-1, 2.5-3 et 2.5-4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit 73 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les données des produits (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », comparaison du référentiel de données maîtres, de l'entrepôt de données et du lac de données selon trois critères, puis choix justifié pour les données des produits de deux marques. Limites : aucun modèle de données (ni modèle conceptuel, ni modèle relationnel, ni schéma en étoile), aucun dictionnaire de données, aucune requête, aucun chiffrage ; aucune réglementation des produits cosmétiques : les listes d'ingrédients et les mentions de composition sont traitées comme des données à tenir justes, sans analyse de leur régime.

**Annexes mobilisées** : annexe 2.1 (60 tableurs, base produits du site remplie à la main, 15 000 visuels, références de PÉTALUNE absentes du PGI, jusqu'à quatre codes par produit, 35 fiches sur 100 avec une différence, 12 listes d'ingrédients périmées sur le site, extrait de la crème confort au calendula, places de marché et 30 fiches suspendues, 6 semaines par lancement ; trois propositions ; attente de M. FERRANDAC) ; annexe 1.1 (900 et 120 références, PGI de 2014, site de l'agence web CORALVIS, logiciels loués de PÉTALUNE, plan « OLMIRÈNE 2032 ») ; annexe 2.2 (codes propres aux grossistes et aux distributeurs) ; annexe 2.3 (sources de données aux codes différents).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Référentiel de données maîtres défini (données de référence partagées, gérées une fois et diffusées) et apprécié selon les trois critères : il corrige les incohérences à la source | 0,5 |
| 2 | Entrepôt de données défini (orienté sujet, intégré, historisé, non volatile, pour l'analyse) et apprécié : utile au pilotage des ventes, il ne corrige pas les fiches ; « il réglera tout » réfuté | 0,5 |
| 3 | Lac de données défini (données brutes, structure définie à la lecture, exploration) et apprécié : n'apporte ni fiche juste ni code unique ; risque de « marécage » sans gouvernance, dépendance à l'agence | 0,5 |
| 4 | Recommandation : référentiel de données maîtres des produits d'abord, entrepôt ensuite alimenté par lui ; lac écarté ou différé ; architectures complémentaires et non concurrentes | 0,5 |
| 5 | Trois conditions de réussite appliquées au cas (responsables des données produits et circuit de validation, reprise et nettoyage des fiches existantes, diffusion automatique à tous les canaux dont PÉTALUNE et les places de marché) | 0,5 |

**Réponse attendue**

**Le problème à résoudre** : il est opérationnel avant d'être analytique. Un même produit est décrit dans une soixantaine de tableurs et dans trois applications, sous quatre codes ; aucune source ne fait foi ; un tiers des fiches contrôlées (35 sur 100) présente une différence, et le site affiche sur 12 d'entre elles une liste d'ingrédients qui n'est plus celle de la formule. L'extrait de la crème confort au calendula le montre : quatre codes, trois versions de la liste des ingrédients, une contenance périmée en Espagne, trois mentions de composition différentes (97, 98 et 99 %). Le client, le distributeur et la place de marché reçoivent des informations contradictoires ; chaque lancement demande 6 semaines ; le groupe ne peut pas additionner ses ventes par produit.

**La comparaison** (0,5 pt par architecture) (F07 § 1 et 6.2) :

| Critère | Référentiel de données maîtres | Entrepôt de données | Lac de données |
|---|---|---|---|
| **Finalité** | gérer une seule fois les **données de référence** partagées par de nombreuses applications (ici les produits), dans un référentiel unique qui les diffuse aux applications qui les utilisent ; il sert les opérations (vendre, livrer, décrire) | base **orientée sujet, intégrée, historisée et non volatile**, structurée pour l'**analyse** et le pilotage : ventes par produit, par canal et par pays, dans la durée | stockage de **données brutes et hétérogènes** (fichiers, images, textes, journaux), dont la structure n'est définie qu'au moment de la lecture, pour l'**exploration** |
| **Effet sur les incohérences des fiches** | il les **corrige à la source** : une fiche validée, un code unique du groupe avec la correspondance des anciens codes, une diffusion automatique ; le site, le PGI, les filiales et les places de marché reçoivent la même description | **aucun** : il charge chaque nuit des fiches contradictoires et les reproduit dans les tableaux de bord ; pire, sans code commun, il ne peut pas rapprocher les ventes d'un même produit vendu sous quatre codes ; « il réglera tout » est faux : il réunit les données, il ne les met pas d'accord | **aucun** : il conserve les 60 tableurs et les 15 000 visuels tels quels, versions contradictoires comprises ; il déplace le désordre sans le résoudre |
| **Conditions de réussite** | des responsables métier qui définissent et valident les fiches, des règles de qualité, la reprise des fiches existantes, la diffusion à toutes les applications | des données de référence fiables (les codes produits), un processus de chargement documenté, des indicateurs définis : il dépend du référentiel | une gouvernance forte (catalogue, propriétaires, droits), sinon il devient un « marécage de données » ; ici, hébergé par l'agence web, il accroîtrait aussi la dépendance à CORALVIS |

**La recommandation** (0,5 pt) : un **référentiel de données maîtres des produits**, commun aux deux marques, est l'architecture adaptée au besoin exprimé (« qu'un produit soit décrit de la même façon partout »). Il sert directement « OLMIRÈNE 2032 » : intégrer PÉTALUNE (ses 120 références y reçoivent un code du groupe, quels que soient les logiciels qui les utilisent), vendre sur les places de marché et à l'export (fiches complètes par langue et par pays), lancer plus vite. Les trois architectures sont **complémentaires et non concurrentes** : l'**entrepôt de données** viendra ensuite, alimenté par le référentiel, pour répondre à la seconde attente de M. FERRANDAC (suivre les ventes du groupe par produit) ; le **lac de données** n'a pas de besoin identifié pour les fiches produits : il pourra être reconsidéré plus tard pour explorer des données non structurées (textes des avis, parcours sur le site), une fois la gouvernance en place, sans en confier la maîtrise à l'agence.

**Trois conditions de réussite** (0,5 pt) parmi :
1. **Des responsables et un circuit de validation** : un propriétaire des données produits (la direction du marketing pour la description, avec la direction de la recherche et de la formulation pour la liste des ingrédients et la direction de l'export pour les traductions) et un gestionnaire au quotidien (une petite équipe chargée des fiches) ; une fiche n'est publiée qu'après validation (F07 § 8.1). Sans eux, le référentiel serait un tableur de plus.
2. **La reprise et le nettoyage de l'existant** : choisir la version de référence de chaque fiche, attribuer le code unique et conserver la correspondance des anciens codes, supprimer les tableurs une fois repris ; mesurer la qualité (complétude, exactitude, unicité) avant et après (F07 § 8.3).
3. **La diffusion automatique à tous les canaux** : PGI, site marchand, plateforme de PÉTALUNE, filiales, distributeurs, places de marché ; aucune fiche n'est plus saisie ailleurs. C'est le lien avec les échanges de la question 2.2.
4. **Une progressivité** : commencer par les références vendues en ligne et à l'export, avant la fin d'année, puis étendre ; associer PÉTALUNE dès la définition des fiches pour préserver son agilité.

**Réponses tolérées**
- Entrepôt de données recommandé en même temps que le référentiel, s'il est explicitement alimenté par lui et s'il ne sert pas à corriger les fiches.
- Architecture hybride des données (*lakehouse*) évoquée pour plus tard, si le candidat la conditionne à une gouvernance.
- Gestion de l'information produit présentée comme une forme de référentiel de données maîtres consacrée aux produits, si elle est définie.
- Propriétaire des données produits placé à la direction générale ou dans une direction des données, si le choix est justifié.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`) — ou lac présenté comme « un entrepôt moderne ».
- *Sigle du référentiel de données maîtres non développé* (`ET-13`) — il se confond avec la gestion des terminaux mobiles.
- *Entrepôt présenté comme la solution aux incohérences* — il reproduit les fiches contradictoires : « il réglera tout » doit être réfuté.
- *Architecture réduite à un outil à acheter* (`JUR-S06`) — sans responsables, sans reprise de l'existant ni diffusion.
- *Modèle de données ou dictionnaire de données construit* (`JUR-T07`) — non demandés.
- *Réglementation des produits cosmétiques mobilisée* — non demandée : les écarts sont traités comme un problème de qualité des données.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données de référence, référentiel de données maîtres, entrepôt, lac | définitions et comparaison | F07 § 1 et 6.2 | notion de cours |
| Propriétaire et gestionnaire des données ; dimensions de la qualité | rôles et méthode | F07 § 8.1 et 8.3 | notion de cours |

---

### 2.2 – Les échanges avec les clients professionnels (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », rôle des interfaces de programmation, des formats ouverts et normalisés et des échanges de données informatisés, sur le plan technique et sur le plan organisationnel, appliqué aux commandes et aux catalogues des clients professionnels ; la facturation électronique déjà en place sert d'exemple. Limites : aucun détail technique des échanges, aucune analyse juridique de la facturation électronique, aucun choix d'un prestataire ; le rôle des plateformes agréées n'est pas à développer.

**Annexes mobilisées** : annexe 2.2 (tableau des commandes : 50 000 commandes, environ 9 sur 10 ressaisies, formats et codes propres à chaque grossiste et distributeur, EDI avec deux enseignes ; 10 personnes sur 18 à la ressaisie, 3 % d'erreurs, un à deux jours de délai ; tableur mensuel des distributeurs ; stocks des places de marché mis à jour à la main et 400 commandes sur produits épuisés ; factures structurées en France, PDF à l'export ; positions) ; annexe 2.6 (facturation électronique, formats Factur-X, UBL et CII) ; annexe 2.1 (codes multiples, fiches des places de marché) ; annexe 1.1 (canaux, export, PÉTALUNE).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Deux limites de l'organisation actuelle, tirées de l'annexe 2.2, avec leur conséquence (ressaisie massive et erreurs ; un format et des codes par client ; stocks non synchronisés ; distributeurs informés par tableur) | 0,5 |
| 2 | Rôle des API et des formats ouverts et normalisés présenté (ce qu'ils sont, à quoi ils servent) et relié au cas ; EDI et factures structurées déjà en place cités comme modèle ; la définition de l'interopérabilité et de ses niveaux est valorisée, non exigée | 0,5 |
| 3 | Organisation cible par catégorie de clients : grossistes répartiteurs et enseignes, pharmacies en direct, distributeurs et filiales, places de marché ; une plateforme d'échanges unique plutôt qu'une interface par client | 0,5 |
| 4 | Plan organisationnel : codes communs issus du référentiel produits, conventions d'échange (responsables, fréquence, qualité, incidents), catalogue des échanges, priorités selon les volumes, accompagnement des clients | 0,5 |

**Réponse attendue**

**Deux limites** (0,5 pt) parmi :
1. **Une ressaisie massive, source d'erreurs et de lenteur** : environ 9 des 50 000 commandes annuelles sur 10 sont ressaisies dans le PGI ; une dizaine des 18 personnes de l'administration des ventes y passent l'essentiel de leur temps ; 3 % des commandes ressaisies comportent une erreur, soit plus d'un millier par an, avec réclamations, avoirs et renvois ; une commande attend un à deux jours avant d'être enregistrée. *Conséquence* : un coût caché, des clients mécontents, et une organisation qui ne pourra pas absorber la croissance voulue par « OLMIRÈNE 2032 ».
2. **Un format et des codes par client** : chaque grossiste, chaque distributeur envoie son tableur, dans sa langue et avec ses propres codes produits ; chaque place de marché impose son interface et son format. *Conséquence* : chaque nouveau client ajoute un traitement manuel ; les données ne veulent pas dire la même chose d'un fichier à l'autre (interopérabilité sémantique absente).
3. **Des stocks et des catalogues non synchronisés** : les distributeurs reçoivent chaque mois un tableur dépassé ; les stocks des places de marché sont mis à jour à la main deux fois par jour, d'où 400 commandes acceptées sur des produits épuisés en décembre 2027. *Conséquence* : ventes manquées, annulations et avis négatifs (annexe 2.3).
4. **Une rupture entre la facture et la commande** : les factures françaises sont déjà structurées, mais les commandes qui les précèdent arrivent par courriel ; à l'export, factures en PDF ressaisies par les distributeurs.

**L'interopérabilité et ses outils** (0,5 pt) : l'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle se joue sur quatre niveaux : **technique** (moyens d'échange), **syntaxique** (formats), **sémantique** (même sens des données : mêmes codes produits, mêmes unités) et **organisationnel** (processus, responsabilités, engagements) (F07 § 7). Trois outils, à présenter dans leur rôle et non dans leur fonctionnement :
- une **interface de programmation (API)** est un point d'accès publié par une application, qui permet à une autre application d'interroger ou de transmettre des données de façon automatisée, selon un contrat stable (données échangées, versions, droits d'accès) : elle convient aux échanges fréquents ou en temps réel (stocks, commandes des places de marché, catalogue consulté par un distributeur) ;
- un **format ouvert** a une spécification publique, utilisable sans dépendre d'un éditeur (XML, JSON, CSV) ; un **format normalisé** est en outre fixé par une norme ou un standard partagé par toute une profession : c'est ce qui permet à deux entreprises de se comprendre sans accord au cas par cas ;
- l'**échange de données informatisé (EDI)** transmet des documents commerciaux structurés (commandes, avis d'expédition, factures) entre les systèmes de deux entreprises, selon des messages standardisés ; OLMIRÈNE le pratique déjà avec deux enseignes de parfumerie, avec des commandes enregistrées en quelques minutes.

**La facture électronique est l'exemple à suivre** : depuis le 1er septembre 2026, les factures d'OLMIRÈNE à ses clients français partent sous une forme structurée (formats Factur-X, UBL ou CII, annexe 2.6), lisible directement par le logiciel du client. Mme BRUSSIÈRE a raison : la même logique doit s'étendre en amont, aux commandes et aux catalogues.

**L'organisation cible** (0,5 pt) :
- **Une plateforme d'échanges unique**, reliée au PGI, qui reçoit et émet tous les échanges professionnels et convertit les formats : on raccorde chaque client à la plateforme, et non au PGI ; cela répond à Mme CARBOUNEL (« pas une interface différente pour chaque client »).
- **Grossistes répartiteurs et enseignes** (environ 18 000 commandes, 39 % du chiffre d'affaires) : commandes, avis d'expédition et factures par EDI, dans les messages standardisés de la profession ; c'est le gisement le plus rapide, avec peu de partenaires pour un gros volume.
- **Pharmacies en direct** (30 000 commandes, le plus gros volume) : les délégués commerciaux saisissent la commande une fois, dans une application de prise de commande reliée au PGI, ou les pharmacies commandent sur un portail destiné aux professionnels ; la ressaisie disparaît.
- **Filiales et distributeurs** : un portail ou des API qui donnent accès au catalogue à jour (fiches du référentiel produits, question 2.1), aux stocks disponibles et à l'état des commandes ; commandes reçues dans un format commun publié par OLMIRÈNE (ou par EDI pour les plus grands) ; factures structurées pour ceux qui le demandent.
- **Places de marché** : un connecteur unique, alimenté par le référentiel produits pour les fiches et par le stock réel du logiciel de gestion de l'entrepôt ou de PÉTALUNE, de façon automatique et fréquente : plus de vente de produits épuisés.

**Le plan organisationnel** (0,5 pt) :
- **Interopérabilité sémantique** : un code produit unique du groupe, avec la correspondance des codes des clients, tenue dans le référentiel produits ; des unités et des conditionnements définis une fois.
- **Des conventions d'échange** avec chaque partenaire et avec chaque équipe interne : qui émet, qui reçoit, quelles données, à quelle fréquence, quels contrôles de qualité, qui traite un rejet et dans quel délai ; un **catalogue des échanges** tenu par la DSI ; un responsable métier à l'administration des ventes.
- **Des priorités** fixées selon les volumes et les gains : grossistes et pharmacies d'abord (42 000 commandes), places de marché avant les fêtes, distributeurs ensuite, pays par pays.
- **L'accompagnement** : les clients migrent progressivement ; l'administration des ventes passe de la ressaisie au contrôle des rejets et au service des clients, ce qui se prépare.

**Réponses tolérées**
- Plateforme d'échanges louée en mode SaaS ou portée par le PGI, si elle reste unique et gouvernée.
- Portail d'échange de fichiers au format commun pour les petits distributeurs, à la place des API, si le format est publié et stable.
- Factures structurées proposées aux distributeurs étrangers, dans les formats qu'ils acceptent, sans affirmer d'obligation hors de France.
- Formats XML ou JSON cités comme exemples de formats ouverts, sans détail de leur structure.

**Erreurs fréquentes**
- *Interopérabilité seulement technique* (`ET-36`) — oublier les codes communs, les conventions d'échange et les responsabilités.
- *Détail technique des échanges* (`JUR-T07`) — description des messages, des protocoles ou de la sécurité des connexions : non demandée.
- *Analyse juridique de la facturation électronique* — obligations, sanctions, régime des plateformes : non demandées ; la réforme se cite d'après l'annexe 2.6 (`JUR-N02`).
- *Une interface par client* — elle multiplie les développements et la dépendance.
- *Format ouvert confondu avec format gratuit ou avec tableur* — un tableur à la mise en forme libre n'est pas un format normalisé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Généralisation de la facturation électronique (loi de finances pour 2024) | réception par toutes les entreprises et émission par les grandes entreprises et les ETI depuis le 01/09/2026, émission par les PME et micro-entreprises à compter du 01/09/2027 ; formats Factur-X, UBL, CII | `facturation_electronique_fr` ; annexe 2.6 | en vigueur ; émission PME et micro-entreprises applicable le 01/09/2027 |
| Plateformes agréées et portail public de facturation | transmission des factures ; annuaire et concentration des données | `facturation_electronique_pa` ; annexe 2.6 | en vigueur |
| Interopérabilité, niveaux, API, formats ouverts, EDI | définitions et rôle | F07 § 7 | notion de cours |

---

### 2.3 – Les avis des clients et les ruptures de stock (4,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », trois constats tirés du rapprochement de deux tableaux, appréciation critique d'une affirmation et conséquences pour la décision ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », choix de la méthode qui anticipe les ruptures de stock, données nécessaires et limites. Limites : aucun calcul statistique, aucun test, aucun développement d'apprentissage automatique, aucun choix d'outil ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.3 (tableau A : avis, notes, avis négatifs, retours et ruptures par gamme en 2026 et 2027 ; tableau B : motifs des avis négatifs en 2027 ; 35 % de motifs de livraison et d'indisponibilité en 2026 ; 60 % des avis négatifs en novembre et décembre ; retours pour pompe défectueuse ; prévisions au tableur à + 10 % ; plans de fabrication à 10 semaines ; données disponibles ; souhait de Mme MARQUENTIN ; positions de M. QUERBANE et de M. PALUSSIÈRE) ; annexe 1.1 (35 % des ventes en ligne en novembre et décembre, objectif de doubler les ventes en ligne) ; annexe 2.1 (codes produits différents) ; annexe 2.2 (400 commandes sur produits épuisés).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Premier constat tiré du rapprochement d'au moins deux informations, interprété | 0,5 |
| a-2 | Deuxième constat argumenté de même | 0,5 |
| a-3 | Troisième constat argumenté de même | 0,5 |
| a-4 | Affirmation de M. QUERBANE appréciée : vraie en partie pour la gamme visage, fausse comme explication de la hausse ; corrélation et causalité, biais de confirmation | 0,5 |
| a-5 | Conséquences pour les décisions de la fin d'année 2028 : ne pas revenir à l'ancien flacon dans l'urgence, traiter la pompe, sécuriser stocks et livraisons des références à risque | 0,5 |
| b-1 | Analyses descriptive, exploratoire et prédictive distinguées par leur objet | 0,5 |
| b-2 | Analyse prédictive recommandée et justifiée par la question (« que va-t-il se passer ? ») et par le délai de fabrication, adossée à la description et à l'exploration ; calendrier réaliste (2029, mesures simples pour 2028) | 0,5 |
| b-3 | Données nécessaires tirées de l'annexe (historique par référence et par jour, promotions et lancements, stocks et ruptures, délais, fréquentation), rapprochées par un code produit commun | 0,5 |
| b-4 | Deux limites de la méthode (ventes perdues non observées, nouveaux produits sans historique, changement de contexte, prévision incertaine, qualité et codes des données) | 0,5 |

**Réponse attendue**

La question est dense pour 4,5 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – Trois constats, l'affirmation de M. QUERBANE et les décisions de la fin d'année*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations rapprochées, leur interprétation, la conséquence) :

1. **La dégradation touche toutes les gammes et les deux marques, pas seulement la gamme visage.** La part des avis négatifs passe de 6 à 11 % pour le visage, mais aussi de 5 à 9 % pour le corps, de 7 à 11 % pour les cheveux et de 4 à 9 % pour PÉTALUNE ; la note moyenne recule partout de 0,2 à 0,3 point. Or seule la gamme visage a changé de flacon, et les produits de PÉTALUNE n'ont pas de flacon. *Conséquence* : la cause principale est commune à toutes les gammes ; elle n'est pas dans l'emballage d'une seule.
2. **Les avis négatifs portent surtout sur la livraison et l'indisponibilité, et se concentrent en fin d'année.** « Délai de livraison » et « produit indisponible » font 55 % des avis négatifs du visage et 65 à 70 % de ceux des autres gammes en 2027, contre environ 35 % en 2026 ; 60 % des avis négatifs sont publiés en novembre et décembre, qui ne font que 35 % des ventes en ligne. *Conséquence* : le mécontentement naît de la période de pointe, quand le service ne suit pas.
3. **Les ruptures de fin d'année ont presque triplé et durent deux fois plus longtemps.** Les références en rupture au moins un jour en novembre-décembre passent de 22 à 59, toutes gammes confondues (de 8 à 20 pour le visage, de 3 à 10 pour PÉTALUNE), et la durée moyenne d'une rupture passe de 3 ou 4 jours à 7 à 9 jours. Ces ruptures coïncident avec la montée des motifs « produit indisponible » et « délai de livraison ». *Conséquence* : la prévision et la fabrication des références de fin d'année sont en cause (prévision au tableur à + 10 %, sans promotions ni lancements, plans de fabrication à 10 semaines).
4. **Le flacon pose un vrai problème, mais limité à la gamme visage.** Le motif « flacon » fait 20 % des avis négatifs du visage, contre 5 % pour le corps et les cheveux ; le taux de retour du visage passe de 3 à 4 %, alors qu'il est stable pour le corps et les cheveux, et un retour du visage sur quatre concerne une pompe qui ne fonctionne pas. *Conséquence* : un défaut de la pompe à traiter, pas une remise en cause du flacon.

**L'affirmation de M. QUERBANE** (0,5 pt) est **vraie en partie, fausse comme explication d'ensemble** :
- elle est vraie pour une part du visage : le flacon est le seul motif propre à cette gamme, et la pompe provoque des retours ;
- elle n'explique pas la hausse : même en imputant au flacon tous les avis qui le citent, il pèse au plus 20 % des 11 % d'avis négatifs du visage, soit environ 2 points, moins de la moitié des 5 points de hausse ; et les gammes sans nouveau flacon, PÉTALUNE comprise, se dégradent autant ;
- le changement de flacon et la hausse des avis négatifs sont **simultanés**, ce qui ne prouve pas que l'un cause l'autre : la croissance des ventes en ligne et les ruptures de fin d'année touchent toutes les gammes en même temps (facteur commun) ; retenir le seul chiffre qui conforte son idée est un **biais de confirmation** (F08 § 5) ;
- **prudence** : les motifs sont ceux que déclarent les clients, un avis peut en citer un seul, les volumes d'avis varient d'une gamme à l'autre ; les écarts sont assez nets pour écarter le flacon comme cause principale, pas pour mesurer précisément la part de chaque cause.

**Les décisions de la fin d'année 2028** (0,5 pt) :
- **ne pas revenir à l'ancien flacon dès novembre** : la mesure coûterait trois mois et une ligne de conditionnement en pleine période des fêtes (M. PALUSSIÈRE), sans traiter la cause principale ; traiter plutôt le défaut de la **pompe** avec le fournisseur et contrôler les lots ;
- **sécuriser les références à risque** : repérer celles qui ont manqué en 2027 (59 références) et les meilleures ventes, relever leurs stocks de sécurité, avancer leur fabrication dans la limite des 10 semaines, revoir la prévision des promotions prévues ;
- **tenir la promesse de livraison** : capacité de préparation à l'entrepôt en novembre et décembre, délais affichés honnêtement, mise à jour automatique des stocks sur les places de marché (question 2.2) ;
- **suivre chaque semaine** les ruptures, les délais et les avis par motif pendant la période, pour réagir.

*2.3 b) – La méthode pour anticiper les ruptures*

**Trois méthodes** (0,5 pt) (F08 § 2) :
- l'**analyse descriptive** dit ce qui s'est passé : totaux, moyennes, répartitions, évolutions (les tableaux de l'annexe 2.3 en relèvent) ;
- l'**analyse exploratoire** cherche à comprendre pourquoi : elle croise les données selon plusieurs axes, compare des groupes, repère des motifs et des valeurs inattendues, et formule des explications à vérifier (c'est ce que fait la question a) ;
- l'**analyse prédictive** estime ce qui va se passer à partir des données passées : prévision des ventes d'une référence en tenant compte de la tendance, de la saisonnalité et des événements (promotions, lancements), score de risque de rupture ; on en interprète les résultats et la fiabilité, sans construire le modèle à l'examen.

**La recommandation** (0,5 pt) : anticiper les ruptures, c'est savoir **dès septembre** quelles références risquent de manquer en novembre et décembre, assez tôt pour que l'usine, qui arrête ses plans 10 semaines à l'avance, les fabrique : la question porte sur l'avenir, c'est donc une **analyse prédictive** : une prévision des ventes en ligne par référence et par semaine, comparée aux stocks et aux capacités, qui signale les références à risque. Elle s'appuie sur une **description** (ventes, ruptures passées) et sur une **exploration** (effet des promotions, des lancements, de la saisonnalité, profils des références qui manquent) qui en fixent les variables. Le calendrier doit être réaliste : pour la fin de 2028, il est trop tard pour construire la méthode, d'où les mesures simples de la question a) ; la prévision sera mise en place en 2029, testée sur les années passées, puis utilisée dès septembre 2029, et sa qualité suivie (écart entre ventes prévues et réalisées) pour l'améliorer. Elle aide la décision des équipes du marketing et de l'usine ; elle ne la remplace pas.

**Les données nécessaires** (0,5 pt) :
- l'**historique des ventes en ligne par référence et par jour** depuis 2021 pour le site et depuis 2023 pour PÉTALUNE, qui donne la tendance et la saisonnalité ;
- le **calendrier des promotions et des lancements**, aujourd'hui dans les tableurs du marketing, à structurer ;
- les **stocks de chaque jour** (logiciel de gestion de l'entrepôt), qui disent quand une référence était en rupture, et les **délais de fabrication et d'approvisionnement** (PGI), qui fixent l'horizon de la prévision ;
- la **fréquentation du site, les mises au panier et les paniers abandonnés**, qui signalent une demande non servie ;
- une **condition** : un **code produit commun** à toutes ces sources (référentiel de la question 2.1), sans lequel elles ne se rapprochent pas.

**Deux limites** (0,5 pt) parmi :
1. **Les ventes perdues ne sont pas observées** : pendant une rupture, l'historique enregistre zéro vente, pas la demande réelle ; une prévision tirée de ces données sous-estime les références qui ont manqué, celles-là mêmes qu'il faut protéger. Il faut corriger l'historique des périodes de rupture (paniers abandonnés, ventes des jours précédents).
2. **Les nouveautés et les changements de contexte** : une référence lancée dans l'année, les produits de PÉTALUNE (historique court, entrée dans le groupe), l'objectif de doubler les ventes en ligne ou la vente sur de nouvelles places de marché changent les comportements ; le passé ne s'extrapole pas sans précaution.
3. **Une prévision reste incertaine** : elle donne une fourchette, pas une certitude ; elle doit être confrontée au jugement du marketing et révisée chaque semaine.
4. **La qualité des données** : codes différents, calendrier des promotions incomplet, historique d'avant 2021 absent.

**Réponses tolérées**
- Autres constats (note moyenne encore élevée malgré la baisse, hausse des avis publiés, retours stables hors visage), s'ils rapprochent au moins deux informations et débouchent sur une conséquence.
- Appréciation formulée comme « affirmation non démontrée », si les chiffres sont mobilisés.
- Analyse prescriptive évoquée en prolongement (quantité à fabriquer recommandée), si la prédictive est bien le cœur de la réponse.
- Recommandation d'une analyse exploratoire préalable, puis prédictive, si l'anticipation est bien confiée à la prédictive.
- Apprentissage automatique cité comme une famille de méthodes possibles pour la prévision, sans développement.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — « le flacon a changé et les avis négatifs ont augmenté, donc le flacon est en cause ».
- *Lecture d'une seule gamme* (`JUR-T08`) — conclure sur le visage sans regarder les gammes sans nouveau flacon ni PÉTALUNE.
- *Extrapolation sans précaution* (`JUR-D06`) — prévoir 2028 en ajoutant un pourcentage à 2027, comme le tableur actuel.
- *Analyse descriptive ou exploratoire choisie pour anticiper* — elles expliquent le passé ; elles ne disent pas ce qui va manquer.
- *Science des données confondue avec la BI* (`ET-25`) — un tableau de bord des ruptures ne prévoit rien.
- *Développement d'un modèle ou calcul statistique* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive (et prescriptive en principe) | définitions | F08 § 2 | notion de cours |
| Biais de confirmation, facteur commun, corrélation et causalité, extrapolation | méthode | F08 § 5 et 7 | notion de cours |
| Qualité et rapprochement des sources | méthode | F08 § 4 ; F07 § 8.3 | notion de cours |

---

### 2.4 – Les données du Cercle OLMIRÈNE (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », monétisation des données d'un programme de fidélité analysée de façon critique (modèle économique, valeur, risques, éthique), au regard des principes du RGPD rappelés dans l'annexe 2.6 et du rôle du DPO et du registre. Limites : RGPD en principe, sans analyse juridique, sans qualification des fondements ni des rôles des parties, sans formalité ni sanction ; aucune valorisation financière des données ; aucun droit de la consommation ni des contrats.

**Annexes mobilisées** : annexe 2.4 (offre de TRAMÉLIS Médias : données détaillées mensuelles des 1,2 million de membres, profils pour des annonceurs tiers, adresses « transformées en codes », 900 k€ par an, exclusivité ; programme commun de VERLANDINE : adhésion distincte, totaux par gamme et par trimestre, référencement de PÉTALUNE ; note de la DPO : finalité de 2016, registre ; positions) ; annexe 2.6 (principes du RGPD, anonymisation et pseudonymisation, guide de l'autorité de contrôle sur la monétisation) ; annexe 1.1 (société à mission, comité de mission, 340 M€ de chiffre d'affaires, Cercle OLMIRÈNE).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Monétisation définie (directe, indirecte) ; offre de TRAMÉLIS Médias appréciée de façon critique : modèle économique (recette faible et exclusive), valeur périssable, risques de confiance et de réputation, contradiction avec la mission | 0,5 |
| 2 | Principes du RGPD appliqués à l'offre : finalité de 2016, réutilisation incompatible, loyauté et transparence, minimisation ; données codées pseudonymisées et non anonymes ; pas de cession de propriété ; DPO et registre | 0,5 |
| 3 | Programme commun de VERLANDINE apprécié : valorisation par partenariat, adhésion distincte et données limitées, cohérent avec la mission ; risques et points à encadrer | 0,5 |
| 4 | Recommandation argumentée : refus de l'offre de TRAMÉLIS Médias ; étude du programme commun sous conditions ; décision du comité de direction après avis de la DPO et du comité de mission ; valorisation interne à privilégier | 0,5 |

**Réponse attendue**

**L'offre de TRAMÉLIS Médias** (0,5 pt pour l'analyse économique et éthique, 0,5 pt pour les principes du RGPD) :

La **monétisation des données** consiste à tirer une valeur économique des données : **directement**, en les vendant ou en les louant à des tiers ; **indirectement**, en les utilisant pour mieux décider, mieux servir les clients ou créer des services, ou en les partageant avec des partenaires (F07 § 8.6). L'offre de TRAMÉLIS Médias est une monétisation directe ; elle doit être appréciée de façon critique :
- **un modèle économique faible** : 900 k€ par an représentent moins de 0,3 % du chiffre d'affaires d'OLMIRÈNE ; l'exclusivité de trois ans ferme toute autre option ; la recette n'est pas « sans aucun coût », comme le pense M. SAURVELLE : elle met en jeu la relation avec 1,2 million de clients ;
- **une valeur périssable et fragile** : la valeur des données tient à la confiance des membres qui les fournissent ; des membres qui recevraient des publicités de voyages « parce qu'ils ont acheté une crème » (M. QUERBANE) quitteraient le programme et n'en fourniraient plus ;
- **des risques** de réputation et de confiance pour une marque de soin, de perte de maîtrise (les données partent chaque mois vers un tiers, qui en fait des profils pour d'autres annonceurs, y compris des marques concurrentes), de dépendance à un acheteur unique ;
- **l'éthique et la mission** : la société à mission s'est engagée à « prendre soin des personnes » (Mme GIRVELLE) ; vendre ce que les membres lui ont confié contredirait ses engagements ; le comité de mission demande à être consulté.

Au regard des **principes du RGPD** (annexe 2.6, en principe) :
- **finalité** : les membres ont confié leurs données en 2016 « pour gérer leurs points et recevoir les offres d'OLMIRÈNE » ; leur transmission à une régie pour cibler les publicités d'annonceurs tiers est une finalité nouvelle, sans rapport avec celle qui leur a été annoncée : elle n'est pas compatible ;
- **loyauté et transparence** : aucune transmission à des tiers n'a été annoncée aux membres ;
- **minimisation** : l'offre porte sur l'historique complet des achats, chaque mois, de tous les membres ;
- **anonymat contesté** : une adresse électronique transformée en code reste une donnée personnelle : c'est une **pseudonymisation**, pas une anonymisation, puisqu'il suffit de disposer de la même adresse pour reconnaître la personne (annexe 2.6 ; note de la DPO) ; l'argument de TRAMÉLIS Médias ne tient pas ;
- **pas de vente de propriété** : selon l'autorité de contrôle, on ne cède pas la propriété de données personnelles et l'on ne renonce pas à ses droits sur elles ; les données des membres ne sont pas un stock à vendre ;
- **gouvernance** : la DPO doit être consultée avant toute décision (F15 § 1) ; le registre des traitements décrit le programme avec sa seule finalité de fidélité : toute nouvelle utilisation y serait inscrite après examen (F15 § 2). Aucune analyse juridique n'est attendue au-delà de ces principes.

**Le programme commun de VERLANDINE** (0,5 pt) : c'est une **valorisation par partenariat**, plus indirecte :
- *atouts* : la participation repose sur une **adhésion distincte** des membres, qui choisissent en connaissance de cause ; les données échangées sont **limitées** (totaux d'achats par gamme et par trimestre, pour les seuls membres volontaires), ce qui respecte la minimisation ; elles restent individuelles, donc des données personnelles ; la valeur est commerciale et durable (points communs, fidélisation, 150 magasins ouverts à PÉTALUNE, ce qui sert l'intégration de PÉTALUNE et l'objectif de développement d'« OLMIRÈNE 2032 ») ; il est compatible avec la mission ;
- *points à encadrer* : une information claire des membres sur ce qui est partagé et avec qui ; une convention écrite avec VERLANDINE sur les données échangées, leur usage, leur sécurité et la fin du partenariat ; l'interdiction de toute revente ou de tout usage publicitaire pour des tiers ; la dépendance commerciale à un distributeur.

**La recommandation** (0,5 pt) :
- **refuser l'offre de TRAMÉLIS Médias** : la recette est faible au regard des risques ; la finalité est incompatible avec celle annoncée aux membres ; les données codées ne sont pas anonymes ; l'offre contredit la mission ;
- **étudier le programme commun de VERLANDINE sous conditions** : adhésion distincte et révocable, information claire, données limitées aux totaux par gamme et par trimestre (qui restent des données personnelles des membres), convention écrite, avis préalable de la DPO et inscription au registre, présentation au comité de mission ; puis décision du comité de direction ;
- **privilégier la valorisation interne** des données du Cercle, dans la finalité annoncée aux membres : offres plus pertinentes, connaissance de la demande par gamme et par période (utile aussi pour anticiper les ruptures, question 2.3) ;
- **instaurer une règle** : toute nouvelle utilisation des données des clients est examinée par la DPO et décidée par le comité de direction, après avis du comité de mission quand elle touche ses engagements.

**Réponses tolérées**
- Refus des deux propositions, si le refus du programme commun est argumenté (dépendance, complexité) et la valorisation interne proposée.
- Contre-proposition à TRAMÉLIS Médias limitée à des statistiques agrégées sur les ventes, sans donnée individuelle, si le candidat en montre l'intérêt limité et l'avis préalable de la DPO.
- Rôle d'un administrateur des données (CDO) évoqué pour instruire les projets de valorisation, présenté comme un choix d'organisation.

**Erreurs fréquentes**
- *Monétisation présentée sans regard critique* — accepter 900 k€ comme « une recette sans coût ».
- *Pseudonymisation confondue avec l'anonymisation* — reprendre l'argument « les adresses sont codées, donc les données sont anonymes ».
- *« Les données appartiennent à l'entreprise »* — pour des données personnelles, c'est faux (F07 § 10).
- *Analyse juridique* — fondements des traitements, droits des membres, sanctions, droit des contrats : non demandés, exclus par l'énoncé et relevant de l'UE 1.
- *DPO présentée comme décisionnaire ou confondue avec le RSSI* (`ET-29`) — elle conseille et contrôle ; la décision appartient à la direction.
- *Valorisation financière des données* — chiffrer la « valeur » du fichier des membres : non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : finalités, compatibilité des réutilisations, loyauté et transparence, minimisation, registre, DPO, en principe | `rgpd` ; F15 § 1 et 2 ; annexe 2.6 | en vigueur |
| Autorité de contrôle française, « L'anonymisation de données personnelles » (19/05/2020) | anonymisation irréversible ; données pseudonymisées = données personnelles | `cnil_anonymisation_2020` ; F07 § 8.6 ; annexe 2.6 | publié |
| Autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? » (17/11/2025) | pas de cession de propriété ; refus d'environ un tiers des personnes de vendre leurs données | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.6 | publié |
| Monétisation directe et indirecte, valeur d'usage, limites économiques et éthiques | définitions et approche critique | F07 § 8.6 | notion de cours |

---

### 2.5 – Les coûts du système d'information et leur refacturation (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », centre de coûts et centre de services, refacturation interne et inducteurs présentés dans leur principe et appliqués à un groupe qui vient d'acquérir une entreprise, interprétation du ratio des dépenses du SI rapportées au chiffre d'affaires face à un repère fictif. Limites : aucun montant à calculer, aucune analyse d'écarts, aucun coût complet de produit ni de projet, aucun prix de cession interne, aucune règle comptable ni fiscale.

**Annexes mobilisées** : annexe 2.5 (dépenses du SI 2027 par nature, 85 % pour l'existant et 15 % pour les projets, abonnements hors SI de PÉTALUNE et de la filiale canadienne, ratio de 2,5 % et repère de 3,5 % ; répartition au prorata du chiffre d'affaires ; mesures de l'usage de janvier à septembre 2028 ; positions) ; annexe 1.1 (340 M€, 8,5 M€, DSI de 36 personnes, PGI de 2014, logiciel de gestion des formules de 2006, PÉTALUNE en logiciels loués) ; annexe 2.1 (projet de référentiel des produits).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Fondamentaux présentés : objet du contrôle de gestion du SI, centre de coûts et centre de services, refacturation interne, inducteurs, coûts directs et indirects | 0,5 |
| 2 | Répartition actuelle appréciée par les mesures de l'usage : simple mais sans lien avec la consommation (PÉTALUNE : aucun utilisateur du PGI, 6 % des coûts ; filiale canadienne), opaque, sans effet sur les comportements | 0,5 |
| 3 | Refacturation proposée : catalogue de services, trois inducteurs reliés aux services (utilisateurs du PGI, comptes gérés ou demandes d'assistance, commandes du site), coûts communs par une clé simple, tarifs connus à l'avance, revue annuelle | 0,5 |
| 4 | Ratio interprété : 2,5 % contre 3,5 % ; ratio de cadrage et non objectif ; périmètre incomplet, 85 % pour l'existant, applications anciennes, besoins d'« OLMIRÈNE 2032 » ; conclusion sur un possible sous-investissement | 0,5 |

**Réponse attendue**

**Les fondamentaux** (0,5 pt) (F09 § 2) : le **contrôle de gestion appliqué au système d'information** rend la dépense numérique lisible et la relie à la valeur qu'elle produit : combien coûte le SI, à qui il sert, ce qu'il apporte. La DSI peut être :
- un **centre de coûts** : elle reçoit un budget et ses dépenses ne sont pas refacturées ; c'est simple, mais les utilisateurs ne voient pas ce que coûtent leurs demandes ;
- un **centre de services** : elle **refacture** à ses clients internes les services qu'elle leur rend, à un coût fixé à l'avance ; c'est ce que demande Mme CARBOUNEL (« ce que nous fournissons, service par service »).
La **refacturation interne** impute les coûts du SI aux entités qui les consomment ; elle s'appuie sur des **inducteurs**, c'est-à-dire des grandeurs mesurables qui expliquent la consommation d'un service (nombre d'utilisateurs, de comptes, de demandes d'assistance, de commandes) ; les **coûts directs** se rattachent à un service, les **coûts indirects** (réseau, sécurité, gouvernance) sont communs et répartis par une clé simple.

**La répartition actuelle** (0,5 pt) :
- *ses atouts* : une clé simple, stable, facile à calculer, que M. SAURVELLE juge « incontestable » ;
- *ses limites* : elle est **sans lien avec la consommation**. PÉTALUNE, qui n'a aucun utilisateur du PGI et aucune commande sur le site d'OLMIRÈNE, supporte 6 % des coûts (510 k€) en plus de ses propres abonnements ; la filiale canadienne, avec 5 utilisateurs du PGI sur 675, une centaine de demandes d'assistance sur 8 300 et aucune commande sur le site, en supporte 4 % ; à l'inverse, OLMIRÈNE consomme près de neuf dixièmes de chaque service pour 80 % de la charge. La facture d'une entité augmente avec son chiffre d'affaires, même si son usage diminue (filiale canadienne) ;
- *ses effets* : elle est **contestée** (fondateurs de PÉTALUNE, filiales), **opaque** (personne ne comprend ce qu'il paie) et **sans effet sur les comportements** : une entité n'a aucun intérêt à consommer moins ou mieux ; elle nourrit l'idée que la DSI est une dépense, et pousse les entités à souscrire leurs propres logiciels (filiale canadienne, PÉTALUNE).

**La refacturation proposée** (0,5 pt) :
- un **catalogue de services** de la DSI, chacun avec son contenu, son niveau de service et son tarif annuel, fixé à l'avance à partir des coûts prévus (coût standard) et connu de chaque entité au moment de son budget ;
- **trois inducteurs**, reliés aux services qu'ils expliquent :
  - le **nombre d'utilisateurs du PGI** pour le service « PGI » (licences, maintenance, exploitation) : PÉTALUNE ne paie rien tant qu'elle ne l'utilise pas ;
  - le **nombre de comptes gérés** (postes et messageries) pour le service « poste de travail et messagerie », ou le **nombre de demandes d'assistance** pour l'assistance : PÉTALUNE paie ses 70 comptes et son assistance ;
  - le **nombre de commandes passées sur le site marchand** pour le service « commerce en ligne » : seules les filiales espagnole et italienne, dont les pays sont livrés par le site, le supportent ;
- les **coûts communs** (sécurité, réseau, gouvernance, projets du groupe comme le référentiel des produits) répartis par une clé simple et expliquée (chiffre d'affaires ou effectif), présentée à part ;
- une **revue annuelle** du catalogue et des tarifs avec les entités, et un compte rendu à chacune de ce qu'elle a consommé.
Le système reste simple : quelques services, peu d'inducteurs, faciles à mesurer ; une refacturation trop fine coûterait plus qu'elle ne rapporte. Aucun prix de cession interne n'est à fixer et la refacturation n'a pas d'objectif fiscal ni comptable ici.

**Le ratio des dépenses du SI rapportées au chiffre d'affaires** (0,5 pt) :
- c'est un **ratio de cadrage**, à lire avec prudence et non un objectif : 2,5 % pour OLMIRÈNE contre 3,5 % pour le repère sectoriel fictif ; dépenser moins que le secteur **n'est pas en soi une bonne nouvelle** ;
- son **périmètre est incomplet** : les abonnements de PÉTALUNE et de la filiale canadienne (environ 350 k€) n'y figurent pas, ni le temps des équipes passé à ressaisir (questions 2.1 et 2.2), qui est un coût caché du SI ;
- sa **structure** compte davantage que son niveau : 85 % des dépenses font fonctionner l'existant et 15 % seulement financent des projets, alors que le PGI date de 2014, le logiciel de gestion des formules de 2006, et qu'« OLMIRÈNE 2032 » demande d'intégrer PÉTALUNE, de doubler les ventes en ligne et de développer l'export ;
- *conclusion* : le niveau inférieur au repère signale plutôt un **risque de sous-investissement** qu'une performance ; il ne faut ni viser 3,5 % mécaniquement ni se féliciter de 2,5 %, mais relier les dépenses aux projets d'« OLMIRÈNE 2032 » et suivre la part consacrée aux projets.

**Réponses tolérées**
- Demandes d'assistance et comptes gérés retenus comme deux inducteurs distincts, à la place des commandes du site, si chacun est relié à un service.
- Maintien d'une clé de chiffre d'affaires pour les seuls coûts communs, si les services consommés sont refacturés par inducteurs.
- Méthode des coûts à base d'activités citée en principe pour fonder les tarifs, sans calcul.
- Centre de profit évoqué et écarté (la DSI ne vend pas à l'extérieur).

**Erreurs fréquentes**
- *Montants refacturés calculés* — non demandés ; le raisonnement porte sur le principe et les inducteurs.
- *Analyse d'écarts budgétaires ou prix de cession interne* — hors programme de l'UE 5 (UE 3).
- *Ratio lu comme un objectif* — « 2,5 % < 3,5 %, donc la DSI est performante » ; c'est un ratio de cadrage, à lire (F09 § 2).
- *Inducteur sans lien avec le service refacturé* — refacturer le PGI au nombre de commandes du site.
- *Indicateurs de coûts dans une logique fermée* (`JUR-A03`) — oublier les coûts cachés et les abonnements hors SI.
- *Règle comptable ou fiscale de la refacturation* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : centre de coûts, centre de services, refacturation interne, inducteurs, coûts directs, indirects et cachés | définitions et méthode | F09 § 2 | notion de cours |
| Ratio des dépenses du SI rapportées au chiffre d'affaires, repère sectoriel fictif | lecture et interprétation | F09 § 2 et 7 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION DU GROUPE (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les conditions de réussite de l'audit du système d'information de PÉTALUNE | `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| 3.2 La blockchain au service de l'origine des ingrédients et de l'authenticité des produits | `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT | 1,5 |
| 3.3 La panne des fêtes et la détection de la fraude | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3 |
| 3.4 La politique de sécurité du groupe élargi et les rôles de chacun | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3 |
| 3.5 Les données de durabilité et une IA générative responsable | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information du groupe** |  | **13** |

Répartition indicative : connaissances (audit du SI, catégories d'applications de la blockchain, analyse d'impact sur l'activité, apprentissage automatique et ses limites, politique de sécurité et résilience organisationnelle, rôles des acteurs de la sécurité, CSRD et ESRS, sobriété et transition numérique responsable) environ 2,5 points (la moitié des items 3.1-1, 3.2-1, 3.3 a-1, 3.3 b-1, 3.3 b-2, 3.4 a-1, 3.4 b-1, 3.5 a-1, 3.5 b-1 et 3.5 b-3, qui mêlent connaissance et application) ; analyse des annexes et recommandations environ 10,5 points, soit environ 81 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – Les conditions de réussite de l'audit du système d'information de PÉTALUNE (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI » (indépendance, accès aux données, compétences pluridisciplinaires, adhésion des audités, suites données aux recommandations). Limites : aucune démarche complète de mission (étapes, livrables, calendrier détaillé), aucun constat ni diagnostic d'audit ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun essai technique de sécurité.

**Annexes mobilisées** : annexe 3.1 (lettre de mission, note du responsable de l'audit interne), annexe 3.6 (ISO/IEC 27001:2022) et annexe 1.1 (rachat d'avril 2028, deux fondateurs restés à la tête de PÉTALUNE, 70 salariés, logiciels en ligne loués, saisonnalité des ventes en ligne).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, débouchant sur des recommandations) et premier facteur, par exemple l'indépendance : point de vigilance tiré de l'annexe (auditeur rattaché au directeur administratif et financier, qui utilise les chiffres de ventes et veut les voir « confirmés » ; ingénieurs de la DSI qui auditeraient les comptes qu'ils ont eux-mêmes créés) et mesure proposée | 0,5 |
| 2 | Deuxième facteur, par exemple les compétences pluridisciplinaires : vigilance (auditeur venu du contrôle de gestion, sans expérience des logiciels loués ni de la sécurité ; huit jours de cabinet) et mesure (huit jours ciblés sur la sécurité et la dépendance aux éditeurs, critères d'audit communs) | 0,5 |
| 3 | Troisième facteur, par exemple l'accès aux données et aux personnes : vigilance (données chez quatre éditeurs, comptes d'administrateur des seuls fondateurs, journaux conservés trente jours, éditeur qui refuse les visites, conditions d'abonnement non lues) et mesure (droits d'accès écrits dans la lettre de mission, accès de consultation, extraction immédiate des journaux, rapport de l'éditeur apprécié de façon critique) | 0,5 |
| 4 | Quatrième facteur, par exemple l'adhésion des audités ou les suites données : vigilance (« contrôle du siège », aucune heure disponible en novembre, salariés non informés, travaux en pleine saison ; ou deux recommandations sur douze appliquées en 2025, sans responsable ni échéance) et mesure (lancement avec les fondateurs, objectifs partagés, calendrier déplacé, restitution contradictoire ; ou plan d'action suivi par le comité de direction) | 0,5 |

Les items 1 à 4 rémunèrent chacun un facteur appliqué (point de vigilance tiré de l'annexe et mesure), choisi parmi les cinq du tableau de la réponse attendue, dans n'importe quel ordre ; la définition de l'audit du SI est attendue dans l'item 1.

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (référentiel, politique interne, contrat, exigences réglementaires), la gouvernance, la performance, la sécurité et la conformité d'un système d'information, et qui débouche sur des recommandations hiérarchisées (F10 § 1.1). L'audit demandé par M. FERRANDAC est un **audit interne** : il porte sur la sécurité du SI de PÉTALUNE, la fiabilité des données de ventes qu'il produit et la dépendance envers les éditeurs de ses logiciels loués. Ses résultats ne vaudront que si certaines conditions sont réunies ; l'annexe 3.1 montre que plusieurs manquent aujourd'hui.

| Facteur de succès | Point de vigilance révélé par l'annexe 3.1 | Mesure proposée |
|---|---|---|
| **Indépendance de l'auditeur** (item 1) | M. TESSALIER est rattaché au directeur administratif et financier, dont les équipes reprennent chaque mois les ventes de PÉTALUNE dans le reporting et qui souhaite que l'audit « confirme » ces chiffres : son supérieur est partie prenante d'un des objectifs. Les deux ingénieurs proposés par la DSI auditeraient les comptes et les messageries qu'ils ont eux-mêmes créés depuis avril 2028 : ils seraient juges et parties. | Mandat signé par le directeur général et rapport présenté directement au comité de direction, sans validation préalable par le directeur administratif et financier ; liberté de l'auditeur dans ses conclusions. Les ingénieurs de la DSI fournissent des informations mais ne mènent aucun travail sur les comptes qu'ils gèrent ; les travaux techniques sont confiés à VARENSIS Conseil. À plus long terme, rattacher l'audit interne au directeur général. |
| **Compétences pluridisciplinaires** (item 2) | Un auditeur seul, venu du contrôle de gestion, qui n'a jamais audité de logiciels en ligne ni la sécurité d'un SI ; huit jours de cabinet seulement pour quatre logiciels loués, la sécurité et la dépendance aux éditeurs. | Partage des rôles : M. TESSALIER traite la fiabilité des données de ventes (rapprochements entre les logiciels de PÉTALUNE et le reporting) et l'organisation ; les huit jours de VARENSIS Conseil sont concentrés sur les accès d'administration, les rapports de contrôle des éditeurs, la réversibilité et la localisation des données. Critères d'audit écrits dans la lettre de mission, par exemple les mesures de l'annexe A d'ISO/IEC 27001:2022 relatives au contrôle d'accès et aux fournisseurs, utilisées comme critères et non pour une démarche de reconnaissance formelle (annexe 3.6). |
| **Accès aux données et aux personnes** (item 3) | Les données sont hébergées par quatre éditeurs ; seuls les fondateurs détiennent les comptes d'administrateur ; deux éditeurs ne fournissent que des exports et des journaux conservés trente jours ; l'éditeur du logiciel de comptabilité refuse toute visite et ne remet qu'un rapport établi par un auditeur qu'il a choisi ; personne au siège n'a lu les conditions d'abonnement. | Écrire dans la lettre de mission les accès dus à l'auditeur (documents, données, personnes) ; obtenir des fondateurs, dès le lancement, des accès de consultation nominatifs plutôt que le partage de leurs comptes ; extraire immédiatement les journaux de connexion avant qu'ils ne s'effacent ; lire les conditions d'abonnement (accès aux données, audit, réversibilité, localisation) ; exploiter le rapport de l'éditeur de comptabilité en appréciant sa portée (période, périmètre, indépendance de l'auditeur qu'il a choisi) plutôt que de le tenir pour acquis. |
| **Adhésion des audités** (item 4) | Les fondateurs y voient « un contrôle du siège » qui chercherait à prouver que leurs outils « ne valent rien » ; M. COURBEYRE n'aura « pas une heure » en novembre ; les 70 salariés n'ont pas été informés ; les travaux sur place, du 6 au 24 novembre 2028, tombent en pleine saison des ventes en ligne. | Réunion de lancement avec Mme TRÉVISOL et M. COURBEYRE, présidée par le directeur général : présenter l'audit comme un moyen de protéger PÉTALUNE et son agilité, et non comme un jugement sur ses choix ; recueillir leurs propres questions ; informer les salariés. Avancer les entretiens en octobre et réserver novembre aux travaux sur les données, qui ne mobilisent pas les équipes, ou décaler la fin des travaux et la restitution en janvier 2029. Restitution contradictoire des constats aux fondateurs avant le comité de direction. |
| **Suites données aux recommandations** (item 4, au choix) | L'audit des accès au PGI de 2025 : douze recommandations, deux mises en œuvre ; aucun responsable, aucune échéance ; rapport jamais présenté au comité de direction. | Recommandations hiérarchisées, chacune assortie d'un responsable et d'une échéance, inscrites dans un plan d'action approuvé par le comité de direction du 14 décembre 2028 ; point d'avancement à six mois et audit de suivi ; reprise des dix recommandations de 2025 restées sans suite. |

Les quatre facteurs retenus ne sont acquis que si chacun est relié à un fait de l'annexe et assorti d'une mesure. Le calendrier serré (de la lettre du 2 octobre au comité de direction du 14 décembre 2028) traverse plusieurs facteurs : il réduit l'adhésion des audités et le temps disponible pour obtenir les données.

**Réponses tolérées**
- Quatre facteurs choisis parmi les cinq du tableau, dans n'importe quel ordre ; autre formulation équivalente (posture critique vis-à-vis de la gouvernance, appui d'un commanditaire de haut niveau, périmètre réaliste, référentiel partagé), si elle est appuyée sur un fait de l'annexe 3.1.
- Facteurs et points de vigilance présentés séparément, si chaque point de vigilance est rattaché à un facteur et suivi d'une mesure.
- Proposition de recourir davantage au cabinet ou de confier une partie des travaux à un auditeur externe, si elle est justifiée par l'indépendance ou les compétences.
- Maintien de l'échéance du 14 décembre 2028 avec un rapport d'étape, puis un rapport définitif en janvier 2029.

**Erreurs fréquentes**
- *Démarche complète de la mission* (étapes, livrables, diagramme de Gantt) ou *constats d'audit rédigés* à la place des conditions de réussite demandées (`JUR-T07`).
- *Facteurs récités sans application* à PÉTALUNE (« l'auditeur doit être indépendant ») (`JUR-T01`, `ET-39`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Essais d'attaque ou balayages techniques proposés comme travaux* : hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, conditions de réussite | F10 § 0 et § 1.1 | notion de cours |
| ISO/IEC 27001:2022 | mesures de l'annexe A comme critères d'audit | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – La blockchain au service de l'origine des ingrédients et de l'authenticité des produits (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT ». Limites : aucune explication du fonctionnement d'un registre et aucune comparaison détaillée avec une base de données centralisée ; aucun développement de chaîne de blocs ni de contrat autoexécutable ; aucune analyse juridique de la contrefaçon ; aucune réglementation des cryptoactifs.

**Annexes mobilisées** : annexe 3.2 (ingrédients importés, incidents, contrefaçons, positions, trois propositions de SCELLORA), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (troisième et quatrième objectifs d'« OLMIRÈNE 2032 », Cercle OLMIRÈNE de 1,2 million de membres, export par des distributeurs dans une trentaine de pays).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Catégories d'applications présentées (traçabilité, certification ou authentification, jetons non fongibles, tokenisation et finance décentralisée, contrats autoexécutables en principe) avec le critère de pertinence (plusieurs acteurs qui écrivent dans un même registre sans tiers de confiance) ; proposition 1 rattachée à la traçabilité, pertinence appréciée (apport face aux certificats photocopiés ; limites : qualité des données saisies, négociants réticents, coopératives peu équipées) | 0,5 |
| 2 | Proposition 2 rattachée à la certification de l'authenticité d'un produit, pertinence appréciée (réponse directe aux contrefaçons et à la demande des distributeurs ; code lu deux fois détecté ; limites : lecture par le client, copie du code, le registre prouve le code et non le contenu du flacon) | 0,5 |
| 3 | Proposition 3 rattachée aux jetons non fongibles, pertinence faible appréciée (ne prouve ni l'origine ni l'authenticité du produit physique ; objectif de marketing ; chaîne publique : énergie, sobriété, données des membres) et ordre de priorité justifié (2, puis 1, la 3 écartée ou reportée ; essais limités plutôt que lancement simultané) | 0,5 |

**Réponse attendue**

Une **chaîne de blocs** (blockchain) est un registre partagé entre plusieurs participants, horodaté et pratiquement inaltérable, qui permet à des acteurs qui ne se font pas pleinement confiance de partager une même information sans dépendre d'un tiers (F11 § 1 ; vocabulaire d'ISO 22739:2024, annexe 3.6). Ses **applications** se rangent en quelques catégories (F11 § 2.1) : la **traçabilité** d'une filière (chaque acteur inscrit les étapes d'un lot) ; la **certification** ou l'authentification (preuve qu'un document ou un objet existe, est intègre et provient bien de son émetteur, à une date donnée) ; les **jetons non fongibles** (NFT), certificats numériques uniques et transférables attachés à un actif, souvent numérique ; la **tokenisation** d'actifs et la **finance décentralisée** ; les **contrats autoexécutables**, qui appliquent automatiquement des règles « si… alors », cités en principe. Une chaîne de blocs n'est pertinente que si plusieurs acteurs écrivent dans le même registre, sans tiers de confiance accepté de tous, et ont besoin d'un horodatage infalsifiable ; elle garantit l'intégrité de ce qui est inscrit, non la vérité de la donnée saisie (F11 § 2.2 et § 2.3). Le troisième objectif d'« OLMIRÈNE 2032 » porte sur deux besoins distincts : garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons.

| Proposition | Catégorie | Pertinence au regard du troisième objectif |
|---|---|---|
| **1. Registre partagé de traçabilité des ingrédients** (item 1) | **Traçabilité** d'une filière, dans une chaîne de blocs de consortium réservée aux participants autorisés | **Pertinente sur le principe** : plusieurs acteurs indépendants (six négociants, coopératives, laboratoire, OLMIRÈNE) interviennent sur un même lot, et la confiance fait défaut (attestation photocopiée pour trois lots, vanille mélangée en 2027) ; chaque étape horodatée et l'empreinte des certificats rendent la falsification après coup visible. **Limites** : la chaîne ne garantit que ce qu'on y inscrit, comme le dit M. PALUSSIÈRE (une analyse en laboratoire reste nécessaire pour vérifier le contenu du sac) ; les négociants refusent de révéler leurs coopératives, ce qui oblige à définir qui voit quoi et qui gouverne le consortium ; les coopératives sont peu équipées ; le projet a un coût et suppose de relier le registre au suivi des lots. À essayer sur un ingrédient sensible, la vanille, avec les négociants volontaires. |
| **2. Certificat d'authenticité de chaque flacon** (item 2) | **Certification** de l'authenticité d'un produit, par un code unique inscrit dans le registre | **La plus pertinente face aux contrefaçons** : un client ou un distributeur vérifie un flacon « en dix secondes », comme le demande M. ORSELLAC ; un même code lu dans deux pays signale une copie ; la proposition ne dépend que d'OLMIRÈNE, qui inscrit les codes à la fabrication. **Limites** : la protection suppose que le client lise le code ; un contrefacteur peut recopier un code authentique (la double lecture le révèle, mais après coup) ; le registre atteste le code, non le contenu du flacon ; aucune donnée personnelle des clients qui lisent le code ne doit y être inscrite (RGPD, annexe 3.6). Le lien avec la proposition 1 permettrait d'afficher aussi l'origine des ingrédients. |
| **3. Jetons non fongibles pour le Cercle OLMIRÈNE** (item 3) | **Jetons non fongibles** | **Faible pertinence** : le jeton prouve la détention d'une illustration numérique, non l'origine des ingrédients ni l'authenticité du produit physique ; il relève d'un objectif de marketing (« ce qui fera parler de nous »). Il est émis sur une chaîne publique, dont la consommation d'énergie dépend du mécanisme de validation et qui heurte l'objectif d'un SI sobre (quatrième objectif) ; il impose aux membres un portefeuille numérique ; aucune donnée des membres du Cercle ne devrait être inscrite sur une chaîne publique, inaltérable. |

**Ordre retenu** (item 3) : d'abord la **proposition 2**, sur les deux produits copiés et les deux marchés d'Asie, parce qu'elle répond au risque le plus visible (atteinte à l'image et plaintes de clientes) et qu'OLMIRÈNE la maîtrise seule ; ensuite la **proposition 1**, par un essai sur la vanille avec les négociants volontaires, une fois la gouvernance du consortium définie ; la **proposition 3** est écartée ou renvoyée à une réflexion du marketing, hors de l'objectif de traçabilité. Le lancement simultané des trois « pour l'effet d'annonce » est à refuser : la technologie se juge sur un besoin, non sur l'effet de mode.

**Réponses tolérées**
- Proposition 2 rattachée à la traçabilité (traçabilité du produit fini) si l'authentification est bien identifiée comme son apport principal.
- Proposition 1 classée en premier, si le candidat justifie la priorité donnée à l'origine des ingrédients par la mission de l'entreprise et l'incident de la vanille.
- Proposition 3 retenue à titre secondaire, si elle est liée au code d'authenticité (jeton remis à la lecture d'un flacon authentique) et si ses limites (énergie, données) sont traitées.
- Mention d'une base de données centralisée auditée comme solution de repli pour la proposition 1 si les négociants refusent d'y participer, sans développement.

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données distribuée*, ou présentée comme garantissant la vérité des données saisies (`ET-08`).
- *Fonctionnement technique développé* (blocs, hachage, consensus) alors qu'il n'est pas demandé (`JUR-T07`).
- *Opportunités sans limites* : effet d'annonce, coût, énergie et gouvernance du consortium oubliés (`ET-19`).
- *Analyse juridique de la contrefaçon* ou *réglementation des cryptoactifs* développée — non attendues.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Applications de la blockchain | traçabilité, certification, jetons non fongibles, tokenisation, finance décentralisée ; critères de pertinence ; limites | F11 § 2.1 à § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | aucune donnée personnelle dans un registre inaltérable | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – La panne des fêtes et la détection de la fraude (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : aucun plan de continuité ni de reprise détaillé ; aucune écriture, aucune règle comptable, aucun audit légal, aucun calcul (la quantification des impacts sur les comptes relève de l'UE 4) ; aucun développement de modèle ; AI Act en principe, sans classement de l'outil.

**Annexes mobilisées** : annexe 3.3 (dépendances, panne de décembre 2027, fraude en ligne, offre de SOLDAVIA Paiements, positions, échelle d'impact), annexe 3.6 (ISO 22301:2019, RGPD, AI Act) et annexe 1.1 (vente en ligne directe : 17 % de 340 M€ ; 35 % des ventes en ligne en novembre et décembre ; 1,2 million de membres du Cercle ; PGI dans la salle informatique du siège ; objectif de doubler les ventes en ligne).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (conséquences d'une interruption sur plusieurs axes et dans le temps, avec une échelle, pour désigner les processus critiques et fonder les mesures de continuité) ; processus touchés identifiés à partir des dépendances (prise de commande et paiement en ligne, préparation et expédition, facturation, service clients, points de fidélité, commandes des clients professionnels) ; PGI point unique de défaillance ; PÉTALUNE épargnée | 0,5 |
| a-2 | Trois axes évalués et justifiés par les faits : processus et clients niveau 3 (plusieurs processus arrêtés, environ 25 000 clients, aucun écho dans la presse) ; continuité de service niveau 4 (36 heures en décembre) ; états financiers niveau 3 (environ 1,5 M€ de livraisons de décembre facturées en janvier, environ 2 000 commandes reconstituées à la main, exhaustivité établie avant l'arrêté des comptes), sans écriture ni règle comptable | 0,5 |
| a-3 | Conclusion : niveau 4, critique ; processus critiques désignés ; pour les fêtes de 2028, rien n'a changé et les ventes de fin d'année augmentent : impact au moins équivalent ; mesures de prévention, de continuité et de reprise à prévoir avant novembre, en principe | 0,5 |
| b-1 | Apports du module (apprentissage automatique, distinct de l'IA générative : note de risque fondée sur de nombreux signaux et sur les fraudes vues chez de nombreux marchands, traitement en temps réel des volumes de décembre, moins de refus à tort que des règles fixes, extension aux points, allègement de l'examen manuel) | 0,5 |
| b-2 | Limites appliquées (« 99 % » invérifiable et sans taux de refus à tort ; fraude rare, donc risque de refuser beaucoup plus de clientes de bonne foi que de fraudeurs ; refus automatique et inexpliqué, seuil fixé par le prestataire ; volet des points jamais éprouvé ; biais et évolution des fraudes ; dépendance ; données des membres transmises en continu ; IA non infaillible) | 0,5 |
| b-3 | Trois conditions de mise en œuvre (essai mesuré avant décision, avec taux de détection et taux de refus à tort ; contrôle humain : seuil fixé par OLMIRÈNE, zone d'examen manuel, motif et recours ; données limitées et déléguée à la protection des données consultée ; maîtrise de l'IA des équipes ; mesures complémentaires sur les points) | 0,5 |

**Réponse attendue**

*3.3 a) – L'analyse d'impact d'un arrêt du PGI et du site marchand pendant les fêtes*

L'**analyse d'impact sur l'activité** identifie les processus d'une organisation et apprécie, pour chacun, les conséquences de son interruption sur plusieurs axes (clients, continuité, finances, image) et selon sa durée, à l'aide d'une échelle partagée ; elle désigne les processus critiques et fonde les durées d'interruption et les pertes de données admissibles, puis les mesures de continuité et de reprise (F12 § 4 ; ISO 22301:2019, annexe 3.6, en principe). Elle se distingue de l'analyse des risques, qui croise vraisemblance et gravité : ici, seul l'impact est apprécié, à partir de la panne réellement survenue (a-1).

**Processus touchés, lus sur les dépendances** (a-1) : le PGI est au centre de tout. Son arrêt bloque la **prise de commande en ligne et le paiement** (le site lui transmet les commandes payées ; il a encaissé environ 2 000 paiements dont les commandes ont été perdues), la **préparation et l'expédition** (le logiciel de gestion de l'entrepôt ne reçoit ses commandes que du PGI), la **facturation**, le **service clients** (réclamations), le **calcul des points** du Cercle (transmis la nuit par le PGI) et les **commandes des clients professionnels** (pharmacies, parfumeries, filiales, distributeurs). Le PGI, installé dans une seule salle informatique, sans installation de secours, est un **point unique de défaillance**. PÉTALUNE, dont le site ne dépend pas du PGI, a continué de vendre : son indépendance a limité l'impact.

**Évaluation avec l'échelle de l'annexe 3.3 D** (a-2) :

| Axe | Faits de l'annexe 3.3 | Niveau |
|---|---|---|
| **Processus et clients** | plusieurs processus arrêtés (prise de commande, préparation, facturation, points) ; environ 25 000 clients touchés, entre 10 000 et 50 000 ; environ 6 000 réclamations en dix jours, contre 1 500 habituellement ; environ 2 000 colis livrés après Noël ; quelques centaines d'avis négatifs, mais aucun écho dans la presse : l'image n'est pas « durablement atteinte » au sens de l'échelle | **3 – grave** |
| **Continuité de service** | interruption de 36 heures en décembre, plus de 24 heures en novembre ou en décembre ; le site a même continué d'encaisser sans enregistrer les commandes pendant quatre heures (des données perdues, à reconstituer) ; entrepôt sans commande à préparer un samedi de décembre | **4 – critique** |
| **États financiers** | environ 1,5 M€ de livraisons de décembre 2027 facturées en janvier 2028, entre 0,5 et 2 M€ « facturés sur l'exercice suivant », avec un encaissement retardé ; environ 2 000 commandes payées reconstituées et rapprochées à la main, des « milliers d'opérations à reprendre avant l'arrêté des comptes » ; ventes perdues d'environ 0,2 M€ et bons d'achat d'environ 20 k€, qui seuls relèveraient du niveau 2 ; le dernier rapprochement, fait à la mi-février 2028 avant l'arrêté des comptes de 2027, a permis d'établir l'exhaustivité des ventes : le niveau 4 n'est pas atteint. Rubriques exposées : chiffre d'affaires et rattachement des ventes de décembre à l'exercice 2027, créances sur les clients professionnels, trésorerie (encaissements retardés, remboursements), charges des gestes commerciaux, calendrier d'arrêté des comptes ; aucune écriture n'est à exposer | **3 – grave** |

**Conclusion** (a-3) : le niveau d'impact du scénario est le plus élevé des trois axes, soit **4, critique**. La prise de commande en ligne et son paiement, la préparation des commandes et la facturation, qui dépendent toutes du PGI, sont des **processus critiques** au sens de l'échelle. Pour les **fêtes de 2028**, l'impact serait au moins le même : rien n'a changé depuis la panne (PGI dans une seule salle, sans installation de secours, sans procédure en cas d'arrêt), alors que les ventes en ligne de novembre et décembre devraient augmenter d'environ 20 % et que le plan vise à doubler les ventes en ligne directes. L'analyse appelle, avant novembre 2028 et dans leur principe :
- **prévention** : supprimer le point unique de défaillance du PGI (installation de secours ou hébergement redondant), et ne pas faire de changement risqué pendant les fêtes ;
- **continuité** : un mode dégradé du site qui cesse d'encaisser quand le PGI ne reçoit plus les commandes, ou qui les conserve sans les perdre ; une procédure de préparation de secours à l'entrepôt ; une cellule de crise prévenue dès la première heure ;
- **reprise** : une durée maximale d'interruption admissible fixée bien en deçà de 24 heures pour novembre et décembre, et aucune commande payée perdue ; un exercice de reprise avant les fêtes.

Le temps aggrave l'impact : une panne un vendredi soir de décembre touche le pic des commandes, puis la préparation du samedi, puis la facturation de fin d'exercice.

*3.3 b) – Le module d'IA de SOLDAVIA Paiements*

Le module repose sur l'**apprentissage automatique** (F13 § 1) : un modèle apprend, à partir d'exemples de paiements frauduleux et légitimes, à attribuer une note de risque ; ce n'est pas une **IA générative**, qui produit du contenu.

**Apports** (b-1) :
- une note fondée sur de nombreux signaux combinés (montant, pays, appareil, historique, rythme des créations de comptes) plutôt que sur deux règles fixes (montant de plus de 400 €, pays de la carte), qui ont bloqué à tort environ 2 000 commandes de bonne foi en décembre 2027 ;
- un apprentissage sur les fraudes vues chez de nombreux marchands, utile contre des fraudeurs qui passent d'un site à l'autre ;
- un traitement en temps réel d'environ un million de commandes par an, dont plus du tiers en novembre et décembre, que deux personnes ne peuvent plus examiner à la main ;
- une extension aux **points de fidélité** (créations de comptes en série, environ 4 000 comptes ; environ 300 comptes vidés), aujourd'hui sans aucun contrôle ;
- un levier contre une fraude en hausse (environ 1 200 commandes payées avec des cartes volées, 150 k€ de paiements contestés, + 50 % en un an).

**Limites** (b-2) :
- l'annonce de « **99 % de fraudes bloquées** » est invérifiable : ni période, ni marchands, ni surtout taux de commandes de bonne foi refusées. Or la fraude est rare (environ 0,1 % des commandes) : si le module refusait à tort une commande de bonne foi sur cent, il refuserait environ 10 000 commandes de bonne foi par an, environ huit fois plus que de commandes frauduleuses — exactement ce que redoute Mme MARQUENTIN en décembre ;
- le **refus est automatique et inexpliqué**, sur un seuil fixé par le prestataire : OLMIRÈNE ne maîtrise ni l'arbitrage entre fraude évitée et ventes perdues, ni la réponse à une cliente refusée ; M. DORMESSAC le refuse à juste titre ;
- le volet des **points de fidélité** n'a jamais été utilisé : le modèle n'a pas appris ce type de fraude ;
- **biais et dérive** : un modèle appris sur d'autres marchands et d'autres clientèles peut pénaliser certaines clientes (par exemple les achats depuis l'étranger, alors que l'export se développe) ; les fraudeurs s'adaptent et le modèle vieillit ;
- **dépendance** envers SOLDAVIA Paiements (modèle, seuil, coût à la commande analysée) ;
- **données personnelles** : l'historique d'achat, les adresses et les caractéristiques des appareils de 1,2 million de membres seraient transmis en continu ; leur usage doit rester limité à la finalité de lutte contre la fraude et au nécessaire (RGPD, annexe 3.6, en principe) ;
- une IA n'est **jamais infaillible** : elle réduit le risque, elle ne le supprime pas.

**Trois conditions pour le retenir** (b-3) :
1. **Mesurer avant de décider** : faire tourner le module en observation pendant plusieurs semaines, sans refus automatique, ou sur l'historique de décembre 2027, et comparer aux règles actuelles le taux de fraudes détectées et le taux de commandes de bonne foi qui auraient été refusées ; ne l'activer que si les deux s'améliorent.
2. **Garder la main** : seuil fixé et revu par OLMIRÈNE ; refus automatique réservé aux notes les plus élevées, examen par le service clients d'une zone intermédiaire ; motif du refus communiqué à OLMIRÈNE ; possibilité pour la cliente de faire réexaminer sa commande ; suivi mensuel des deux taux.
3. **Encadrer les données et former** : la déléguée à la protection des données consultée avant la décision ; données transmises limitées au nécessaire et réservées à la lutte contre la fraude chez OLMIRÈNE ; formation des équipes qui utiliseront l'outil (maîtrise de l'IA exigée par l'AI Act depuis le 2 février 2025, annexe 3.6, en principe).

Le module ne dispense pas de mesures simples sur les points, que l'IA ne remplace pas : plafond de points pour un compte nouveau, vérification de l'adresse électronique, authentification renforcée avant d'utiliser des points.

**Réponses tolérées**
- Niveau 4 pour l'axe des processus et des clients seulement si le candidat pose explicitement l'hypothèse d'une image de la marque durablement atteinte (quelques centaines d'avis négatifs) ; l'arrêt de plusieurs processus relève, lui, du niveau 3 ; le niveau du scénario reste 4.
- Analyse d'impact présentée dans le temps (premières heures, samedi, semaine de Noël, arrêté des comptes) ou par processus, si les trois axes de l'échelle sont évalués.
- Mention de la durée maximale d'interruption et de la perte de données admissibles (RTO et RPO), sans plan détaillé.
- Pour b), conditions formulées autrement (essai sur une période limitée, contrat précisant l'usage des données et la réversibilité, indicateur de refus à tort) si elles répondent aux limites relevées ; ordre de grandeur des refus à tort exprimé qualitativement (« même un faible taux d'erreur porte sur beaucoup plus de clientes que de fraudeurs »).

**Erreurs fréquentes**
- *Analyse d'impact confondue avec l'analyse des risques* (vraisemblance × gravité) ou niveaux affirmés sans faits de l'annexe ; niveaux des axes additionnés au lieu de retenir le plus élevé (`JUR-T01`, `JUR-T08`).
- *Écritures comptables, provisions ou règles de rattachement exposées* — non attendues (`ET-34`).
- *Plan de continuité et plan de reprise détaillés*, ou *confondus* (`ET-02`, `JUR-S02`) : seules les orientations sont attendues.
- *IA présentée comme infaillible*, chiffre de « 99 % » repris sans critique (`ET-19`).
- *Apprentissage automatique confondu avec l'IA générative* (`ET-09`).
- *Classement de l'outil au regard de l'AI Act* ou analyse juridique du RGPD — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité, continuité | processus critiques, durée d'interruption et perte de données admissibles | F12 § 4 | notion de cours |
| Impact des risques SI sur les états financiers | rubriques exposées, calendrier d'arrêté, sans calcul comptable | F10 § 0 et § 4 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |
| IA de détection | apprentissage automatique, détection de fraude, biais, explicabilité, dépendance | F13 § 1 à § 3 | notion de cours |
| RGPD | finalité et minimisation des données transmises, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| AI Act | maîtrise de l'IA du personnel depuis le 02/02/2025, sans classement | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |

---

### 3.4 – La politique de sécurité du groupe élargi et les rôles de chacun (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : aucun paramétrage d'équipement, aucune mise en œuvre technique ; aucune démarche de reconnaissance formelle d'une norme ; aucun essai technique de sécurité ; aucun assujettissement à un texte sur la cybersécurité ; ni architecture de confiance ni dispositif de gestion des identités détaillés ; aucun droit des contrats.

**Annexes mobilisées** : annexe 3.4 (note du responsable de la sécurité du SI, organisation de la sécurité), annexe 3.3 (panne de décembre 2027, fraude aux points), annexe 3.6 (ISO/IEC 27001:2022, EBIOS Risk Manager, ISO 22301:2019, RGPD) et annexe 1.1 (groupe, filiales, PÉTALUNE et ses logiciels loués, agence web CORALVIS, comité de direction, objectif d'un SI sûr).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction : objectifs, périmètre, principes, organisation, règles, contrôle ; déclinée en charte et en procédures) et résilience organisationnelle définie (capacité de l'organisation à anticiper, absorber une crise et reprendre son activité) ; principes appliqués au cas (approche par les risques, y compris ceux des prestataires ; disponibilité, intégrité, confidentialité et traçabilité appliquées ; moindre privilège et comptes nominatifs ; responsabilité partagée avec les éditeurs ; socle commun proportionné pour PÉTALUNE) | 0,5 |
| a-2 | Périmètre du groupe élargi (OLMIRÈNE et ses sites, trois filiales, PÉTALUNE et ses quatre logiciels loués, site marchand, application et outil de gestion de la relation client, prestataires, utilisateurs, données des clients et des membres) justifié par les lacunes de la politique de 2019 | 0,5 |
| a-3 | Dispositions de résilience organisationnelle (cellule de crise, escalade vers la direction, contacts d'urgence, procédures dégradées pour les fêtes, exercices, retours d'expérience, sensibilisation) et pilotage (approbation par le comité de direction avant fin mars 2029, comité de sécurité, revue annuelle, plan d'action, audit), avec un indicateur complet | 0,5 |
| b-1 | Rôles et responsabilités de la direction générale et du comité de direction, de la DSI et du responsable de la sécurité du SI, distingués et appliqués | 0,5 |
| b-2 | Rôles et responsabilités de la déléguée à la protection des données, des fondateurs de PÉTALUNE et des prestataires, appliqués | 0,5 |
| b-3 | Rattachement du responsable de la sécurité du SI hors de la DSI (directeur général ou responsable de la gouvernance du SI du groupe), justifié (conflit d'intérêts, temps consacré, périmètre du groupe, accès au comité de direction), avec un lien fonctionnel avec la DSI | 0,5 |

**Réponse attendue**

*3.4 a) – La politique de sécurité du SI du groupe élargi*

La **politique de sécurité du système d'information** est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité de l'organisation, son périmètre, ses principes, l'organisation et les responsabilités, les règles et le dispositif de contrôle ; elle se décline en une charte opposable aux utilisateurs et en procédures (F12 § 1). Elle vise la **disponibilité**, l'**intégrité**, la **confidentialité** et la **traçabilité** de l'information. La **résilience organisationnelle** est la capacité de l'organisation, et non du seul système technique, à anticiper une crise, à l'absorber en continuant ses activités essentielles, puis à reprendre et à en tirer des leçons : décisions, rôles, procédures et exercices. La politique de 2019 d'OLMIRÈNE ne remplit plus ce rôle : rédigée par la DSI, jamais mise à jour, elle ignore le commerce en ligne, les logiciels loués et PÉTALUNE (a-1).

**Principes** (a-1) :
- **approche par les risques**, conduite avec une méthode comme EBIOS Risk Manager (annexe 3.6), qui part des scénarios réels, y compris ceux qui passent par l'écosystème : agence web, éditeurs, prestataire de paiement ; ISO/IEC 27001:2022 sert de cadre de référence, sans démarche de reconnaissance formelle ;
- **engagement de la direction** : la sécurité n'est pas « l'affaire de l'informatique » ; la politique est approuvée et suivie par le comité de direction ;
- **les quatre critères appliqués au cas** : disponibilité du commerce en ligne et du PGI en novembre et décembre (panne de 36 heures) ; intégrité des commandes, des paiements et des chiffres de ventes ; confidentialité des données des 1,2 million de membres du Cercle ; traçabilité des actions des administrateurs et des prestataires ;
- **moindre privilège et comptes nominatifs** : aucun compte d'administration partagé (comptes uniques de PÉTALUNE, accès permanents de CORALVIS), accès retirés au départ ;
- **responsabilité partagée avec les éditeurs** : l'éditeur sécurise sa plateforme, le client reste responsable de ses comptes, de ses données et de leurs usages — contrairement à ce que pense Mme TRÉVISOL ;
- **proportionnalité** : un socle commun de règles simples pour tout le groupe, que PÉTALUNE applique avec ses propres outils, afin de préserver sa rapidité.

**Périmètre** (a-2) : tout le **groupe élargi** — OLMIRÈNE (siège, usine, laboratoire et entrepôt d'Ambrevent), les **trois filiales** de distribution, **PÉTALUNE** et ses quatre logiciels loués ; les applications, qu'elles soient installées au siège ou louées (PGI, logiciel de gestion de l'entrepôt, site marchand et application hébergés par CORALVIS, outil de gestion de la relation client, logiciels de PÉTALUNE) ; les **prestataires** qui y accèdent (CORALVIS, éditeurs, SOLDAVIA Paiements) ; les **utilisateurs** des deux sociétés ; les **informations** à protéger, au premier rang les données des clients et des membres du Cercle, les commandes et les paiements, les données de ventes. Ce périmètre comble les angles morts de 2019.

**Résilience organisationnelle** (a-3) : une **cellule de crise** (directeur général, DSI, responsable de la sécurité du SI, directrice du commerce en ligne, communication, déléguée à la protection des données, fondateurs de PÉTALUNE si elle est touchée), réunie dès la première heure d'un incident grave, quand la direction n'a été prévenue que le samedi matin en décembre 2027 ; une **liste des contacts d'urgence** de l'agence web, des éditeurs et du prestataire de paiement ; des **procédures dégradées** pour les fêtes, issues de l'analyse d'impact (question 3.3) ; un **exercice** chaque année avant novembre ; un **retour d'expérience** après chaque incident (la panne de 2027 et la fraude aux points n'ont donné lieu à aucun) ; une **sensibilisation** de tous, y compris chez PÉTALUNE (faux courriel de changement de coordonnées bancaires de mars 2028), et une charte signée dans tout le groupe.

**Pilotage** (a-3) : politique approuvée par le **comité de direction** avant la fin de mars 2029, comme le demande le directeur général ; un **comité de sécurité** trimestriel (responsable de la sécurité du SI, DSI, déléguée à la protection des données, un fondateur de PÉTALUNE, directions métiers concernées) qui suit les risques, le plan d'action et les incidents ; une **revue annuelle** de la politique, et après tout incident majeur ou tout rachat ; un contrôle par l'audit interne. Indicateur :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de comptes d'administration nominatifs et revus | nombre de comptes d'administration (OLMIRÈNE, PÉTALUNE, CORALVIS, éditeurs) nominatifs et revus au cours du trimestre / nombre total de comptes d'administration | inventaire des comptes d'administration tenu par le responsable de la sécurité du SI | trimestrielle | 100 % à la fin de 2029 | processus |

*3.4 b) – Les rôles et les responsabilités*

| Acteur | Rôles et responsabilités en matière de sécurité |
|---|---|
| **Direction générale et comité de direction** (b-1) | Responsables en dernier ressort : approuvent la politique, fixent le niveau de risque acceptable et arbitrent les moyens ; examinent chaque trimestre les risques, les incidents et les indicateurs ; le directeur général dirige la cellule de crise ; chaque directeur fait appliquer la politique dans sa direction. |
| **DSI** (b-1) | Met en œuvre les mesures dans les systèmes qu'elle exploite (sauvegardes, redondance du PGI, accès, mises à jour, continuité) et rend compte de leur application ; ne rédige plus seule les règles ni ne contrôle seule leur respect. |
| **Responsable de la sécurité du SI** (b-1) | Conduit l'analyse des risques, rédige et fait vivre la politique, conseille les directions et les projets, contrôle l'application des règles (dont la revue des accès des prestataires), pilote la gestion des incidents et la sensibilisation, assure la veille ; rend compte au comité de direction. |
| **Déléguée à la protection des données** (b-2) | Informe et conseille sur les données personnelles des clients, des membres du Cercle et des salariés ; tient le registre des traitements du groupe, élargi à PÉTALUNE ; est informée sans délai de tout incident touchant des données personnelles (comptes vidés de leurs points) pour apprécier avec la direction les suites à donner ; est consultée sur les projets (module de SOLDAVIA Paiements, conseiller beauté) ; dispose du temps et de l'indépendance nécessaires ; elle n'exploite pas la sécurité. |
| **Fondateurs de PÉTALUNE** (b-2) | Responsables de la sécurité de leur société dans le cadre de la politique du groupe : comptes nominatifs, retrait des accès au départ, désignation d'un correspondant sécurité, application du socle commun, signalement des incidents ; ils gardent le choix de leurs outils, dans le respect de ces règles. |
| **Prestataires : CORALVIS et éditeurs des logiciels loués** (b-2) | Accèdent par des comptes nominatifs, limités au besoin et tracés, revus au moins chaque trimestre ; signalent sans délai tout incident ; respectent les exigences de sécurité du groupe ; l'éditeur sécurise sa plateforme, OLMIRÈNE et PÉTALUNE restent responsables de leurs comptes et de leurs données. |

**Rattachement du responsable de la sécurité du SI** (b-3) : il doit quitter le service de l'exploitation de la DSI pour être rattaché au **directeur général**, ou au responsable de la gouvernance du SI du groupe, lui-même rattaché au directeur général. Aujourd'hui, il est juge et partie : il propose des mesures que son propre service met en œuvre et dont il fixe les priorités, et il consacre 60 % de son temps à administrer des serveurs, c'est-à-dire à faire ce qu'il devrait contrôler. Son périmètre dépasse la DSI (PÉTALUNE, prestataires, directions métiers), et il doit pouvoir porter les risques devant le comité de direction. Il garde un lien fonctionnel étroit avec la DSI, qui met en œuvre les mesures, et un poste à temps plein consacré à la sécurité.

**Réponses tolérées**
- Rattachement au directeur administratif et financier ou à une fonction de gestion des risques, s'il est justifié par l'indépendance vis-à-vis de la DSI ; rattachement maintenu à la DSI refusé s'il n'est pas assorti d'une garantie d'indépendance.
- Autre indicateur complet et pertinent (taux de salariés sensibilisés dans le groupe, réalisation de l'exercice annuel de crise, délai de retrait des accès au départ, part des mesures du plan d'action réalisées).
- Rôles présentés sous forme de matrice de responsabilités (qui décide, réalise, est consulté, est informé), si les six acteurs sont couverts.
- Mention d'ISO/IEC 27001:2022 comme cadre de la politique et d'ISO 22301:2019 pour la continuité, sans démarche de reconnaissance formelle.

**Erreurs fréquentes**
- *Politique réduite à des mesures techniques* (outils, paramétrages) ou *confondue avec la charte informatique* (`ET-27`, `JUR-T12`).
- *Résilience réduite aux sauvegardes*, sans dimension organisationnelle (décisions, crise, exercices) (`JUR-S08`).
- *Responsable de la sécurité présenté comme un technicien* ou maintenu sous la DSI sans discussion (`ET-15`).
- *Déléguée à la protection des données confondue avec le responsable de la sécurité* (`ET-29`).
- *Norme, référentiel et solution confondus* : « installer ISO 27001 », démarche de reconnaissance formelle décrite (`ET-01`, `JUR-S06`).
- *Assujettissement à un texte sur la cybersécurité discuté* — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité, CID et traçabilité, acteurs | contenu de la politique, rôle du responsable de la sécurité, de la direction et du délégué à la protection des données | F12 § 1 ; F15 § 1 | notion de cours |
| ISO/IEC 27001:2022 | cadre de management de la sécurité de l'information, engagement de la direction | `iso_27001_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | appréciation des risques, y compris par l'écosystème | `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | continuité, exercices | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | registre des traitements, rôle du délégué à la protection des données | `rgpd` ; F15 § 1 et § 2 | applicable depuis le 25/05/2018 |

---

### 3.5 – Les données de durabilité et une IA générative responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données ESG, rôle du SI et de la DSI) ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (tension entre IA et sobriété, choix d'hébergement, modèles frugaux, trajectoire). Limites : aucun assujettissement à déterminer, aucun code d'exigence ni point de données des ESRS ; aucune donnée ni aucune empreinte à calculer ; aucun chiffre d'étude nationale sur l'empreinte du numérique ; AI Act et RGPD en principe, sans analyse juridique.

**Annexes mobilisées** : annexe 3.5 (demandes des deux distributeurs, état des données, projet du marketing, positions), annexe 3.6 (CSRD, ESRS révisées, RGESN, AI Act, RGPD), annexe 3.2 (certificats papier des ingrédients) et annexe 1.1 (environ 900 références d'OLMIRÈNE et 120 de PÉTALUNE, parts des canaux, société à mission, comité de mission, quatrième objectif d'« OLMIRÈNE 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Exigences de la CSRD et des ESRS présentées en principe et appliquées : état de durabilité des distributeurs fondé sur la double matérialité et couvrant leur chaîne de valeur ; normes thématiques concernées (climat et émissions de la chaîne de valeur, ressources et économie circulaire pour les emballages, origine des ingrédients au regard de la biodiversité et des travailleurs de la chaîne de valeur) ; vérification par un tiers indépendant ; conséquence : les données d'OLMIRÈNE entrent dans le reporting de ses clients, avec un enjeu de référencement | 0,5 |
| a-2 | Implications pour la collecte : données par produit (environ 300 références pour la seule chaîne de parfumeries), récurrentes, issues de sources dispersées (achats, formules, PGI, fournisseurs d'emballages, transporteurs), PÉTALUNE comprise ; saisie manuelle intenable (trois semaines pour 50 références) | 0,5 |
| a-3 | Implications pour la traçabilité et la fiabilité : chaque donnée reliée à sa source et à son justificatif, méthode documentée et datée, contrôles de complétude et de cohérence, propriétaire de chaque donnée, mêmes données pour les deux distributeurs ; lacunes actuelles relevées (tableur non daté, un tiers des emballages sans source, pays inconnus, aucun lien entre lot d'ingrédient, certificats et produits) | 0,5 |
| a-4 | Rôle du SI et de la DSI : architecte de la collecte (données de durabilité rattachées aux codes des produits du PGI, lien entre lots d'ingrédients, certificats dématérialisés et lots de production, intégration des fiches d'emballages et des données des transporteurs, production des deux formats à partir des mêmes données) et garante de la qualité et de la traçabilité (contrôles, droits, historique), en lien avec la responsable RSE et les achats | 0,5 |
| b-1 | Sobriété d'abord (besoin questionné : visuels limités, questionnaire sans IA générative pour les questions simples) ; modèle frugal spécialisé plutôt qu'un grand modèle généraliste ; hébergement dans l'Union chez un hébergeur transparent sur son énergie, souveraineté distinguée de la seule localisation ; données des membres limitées et non transférées hors de l'Union hors des conditions du RGPD ; transparence de l'AI Act en principe | 0,5 |
| b-2 | Trajectoire en étapes (mesure et cadrage, essai, généralisation sous condition, revue annuelle avec le comité de mission) et indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |
| b-3 | Deux limites justifiées (effet rebond, mesure partielle de l'empreinte, qualité moindre d'un petit modèle, coût, dépendance, pression concurrentielle) | 0,5 |

**Réponse attendue**

*3.5 a) – Ce que la CSRD et les ESRS impliquent pour les données demandées*

La **CSRD** (annexe 3.6) impose aux entreprises qui y sont soumises de publier un **état de durabilité**, établi selon les **ESRS**, fondé sur la **double matérialité** : leurs impacts sur l'environnement et les personnes, y compris dans leur **chaîne de valeur**, et les effets des enjeux de durabilité sur leur activité ; cet état est vérifié par un **tiers indépendant**. Les ESRS comprennent deux normes transversales et des normes thématiques ; plusieurs touchent directement les produits d'OLMIRÈNE vendus par les deux distributeurs : le **climat**, dont les émissions de gaz à effet de serre comprennent celles de la chaîne de valeur (scope 3), dont celles des produits achetés ; les **ressources et l'économie circulaire**, pour les emballages ; la **biodiversité** et les **travailleurs de la chaîne de valeur**, auxquels se rattache l'origine des ingrédients naturels. L'assujettissement d'OLMIRÈNE n'est pas à déterminer ; ses données deviennent en tout cas une partie du reporting de ses clients, et elles doivent être assez fiables pour résister à la vérification du tiers indépendant. L'enjeu est aussi commercial : environ 11 % du chiffre d'affaires et le prochain référencement chez le groupe de parapharmacies (a-1). Il rejoint la mission de l'entreprise et le troisième objectif d'« OLMIRÈNE 2032 ».

**Collecte** (a-2) : les données sont demandées **par produit** (environ 300 références pour la seule chaîne de parfumeries, sur environ 900 pour OLMIRÈNE et 120 pour PÉTALUNE), **chaque année** ou chaque trimestre, sous deux formats différents (fichier, portail). Elles viennent de sources dispersées, internes (achats et certificats, logiciel de gestion des formules pour la composition, PGI pour les lots de production) et externes (fournisseurs d'emballages, transporteurs, cabinet du bilan de 2025). La saisie à la main par le service achats — trois semaines pour 50 références, sans justification possible — ne peut pas être généralisée : la collecte doit être organisée, répétable et couvrir PÉTALUNE, qui ne suit rien.

**Traçabilité et fiabilité** (a-3) : chaque chiffre transmis doit pouvoir être **relié à sa source et à son justificatif** (le certificat du lot, la fiche technique de l'emballage, le relevé du transporteur), à une **méthode documentée et datée** (pour l'empreinte carbone : périmètre, facteurs utilisés, date), à un **propriétaire** qui en répond, et passer des **contrôles** de complétude et de cohérence ; les deux distributeurs doivent recevoir les mêmes valeurs. Les données actuelles n'y satisfont pas : empreinte connue à l'échelle de l'entreprise seulement et non mise à jour depuis 2025 ; pays d'origine parfois inconnu ; aucun lien entre un lot d'ingrédient, ses certificats et les produits fabriqués ; tableur des emballages non daté, sans source pour un tiers d'entre eux ; données de transport jamais collectées.

**Rôle du SI et de la DSI** (a-4) : la DSI est l'**architecte de la collecte** et la **garante de la qualité et de la traçabilité** des données de durabilité (F14 § 2), la responsable RSE fixant les méthodes et les achats étant propriétaires des données des ingrédients et des emballages :
- rattacher les données de durabilité aux **codes des produits** déjà tenus dans le PGI, sans tableur parallèle ;
- **relier les lots d'ingrédients à leurs certificats dématérialisés et aux lots de production** du PGI, ce que pourrait prolonger le registre de traçabilité de la question 3.2 ;
- intégrer les fiches des fournisseurs d'emballages et collecter les données des transporteurs plutôt que de les ressaisir ;
- stocker les éléments de calcul de l'empreinte par produit (composition, emballages, transport) et la méthode utilisée, avec leur historique ;
- appliquer des contrôles automatiques, des droits d'accès et une piste d'audit (qui a saisi ou modifié quoi, quand) ;
- produire le fichier trimestriel et la saisie dans le portail à partir des **mêmes données**, et étendre la collecte à PÉTALUNE.
C'est une démarche d'« IT for green » : le numérique au service de la stratégie de durabilité.

*3.5 b) – Une transition numérique responsable pour l'IA générative du marketing*

La **sobriété numérique** consiste à questionner le besoin avant de chercher l'efficacité ; elle ne se réduit pas à économiser l'énergie (F14 § 3). L'IA générative consomme de l'énergie et des ressources à chaque usage ; le comité de mission rappelle que le plan veut un SI sobre.

**Hébergement et modèles frugaux** (b-1) :
- **questionner le besoin** : environ 20 000 visuels par an, chacun choisi parmi une dizaine d'essais, soit environ 200 000 générations : limiter la génération aux déclinaisons utiles, réutiliser les photos existantes, plafonner le nombre d'essais ; pour les questions simples des clientes, le **questionnaire de diagnostic sans IA générative** proposé par la DSI suffit ;
- **modèle frugal** : pour le conseiller, un **modèle plus petit, spécialisé** sur le catalogue et les conseils d'OLMIRÈNE, plutôt qu'un grand modèle généraliste facturé à la requête ; il consomme moins et répond sur ce qui est vendu ;
- **hébergement** : dans l'Union européenne, chez un hébergeur qui publie l'énergie consommée par ses centres de données et son origine ; la **souveraineté** ne tient pas seulement à la localisation des serveurs, mais aussi au droit applicable au fournisseur et à la possibilité d'en changer ;
- **données des clientes** : l'historique d'achat des membres du Cercle n'est utilisé que s'il est nécessaire, et il n'est pas transféré hors de l'Union hors des conditions prévues par le RGPD (annexe 3.6, en principe) ;
- **transparence** : les clientes sont informées qu'elles échangent avec une IA et les visuels générés sont marqués (AI Act, annexe 3.6, en principe) ; le RGESN sert de grille d'écoconception, notamment pour l'algorithmie et l'IA.

**Trajectoire** (b-2) :
1. **Premier semestre 2029 — mesurer et cadrer** : mesure de référence de l'empreinte des services numériques du marketing, critères de choix (utilité, énergie, hébergement, données) ; règle de sobriété pour les visuels.
2. **Second semestre 2029 — essayer** : essai du conseiller sur une gamme, avec le petit modèle hébergé dans l'Union, avant les fêtes de 2029 ; comparaison de la satisfaction des clientes et de l'énergie consommée avec le questionnaire.
3. **2030 à 2032 — généraliser sous condition** : extension à toutes les gammes et à PÉTALUNE si la valeur est prouvée ; revue annuelle avec le comité de mission, qui suit un indicateur :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Énergie consommée par conversation du conseiller beauté | énergie consommée par le modèle du conseiller sur le mois (kWh) / nombre de conversations du mois | relevés de consommation fournis par l'hébergeur ; journaux du conseiller | mensuelle | mesure de référence pendant l'essai de 2029, puis baisse d'au moins 30 % d'ici 2031 | environnement |

**Deux limites** (b-3) :
- l'**effet rebond** : un conseiller ouvert jour et nuit et des visuels faciles à produire peuvent multiplier les usages, si bien que la consommation totale augmente même si chaque conversation consomme moins ;
- une **mesure partielle** : l'hébergeur ne fournit que l'énergie de l'usage, sans la fabrication des serveurs ni l'énergie dépensée pour construire le modèle ; l'indicateur sous-estime l'empreinte réelle ;
- autres limites acceptées : un petit modèle peut répondre moins bien et pénaliser les ventes face à des concurrents qui « le font déjà » ; coût et compétences nécessaires pour spécialiser un modèle ; dépendance envers un hébergeur ; risque de réponses fausses sur des conseils de soin.

**Réponses tolérées**
- Exigences de la CSRD présentées par les trois qualités de données (exactitude, complétude, traçabilité) plutôt que par normes thématiques, si le lien avec la chaîne de valeur et la vérification est établi.
- Outil dédié aux données de durabilité, relié au PGI, proposé à la place d'un enrichissement du PGI, si la traçabilité jusqu'aux sources est assurée.
- Abandon pur et simple du conseiller conversationnel au profit du questionnaire, s'il est justifié par la sobriété et le besoin réel, avec une trajectoire pour les visuels.
- Autre indicateur complet (nombre de visuels générés par visuel publié, part des conversations traitées par le questionnaire sans IA générative, énergie mensuelle des services d'IA du marketing).

**Erreurs fréquentes**
- *Assujettissement d'OLMIRÈNE déterminé* — non demandé, l'annexe 3.6 l'exclut (`ET-41`).
- *CSRD réduite à un rapport annuel*, ou *rôle de la DSI confondu avec celui du vérificateur* (`ET-17`).
- *Sobriété confondue avec l'économie d'énergie*, sans questionner le besoin (`ET-12`).
- *Souveraineté réduite à la localisation des serveurs* (`ET-37`).
- *Empreinte limitée à l'électricité de l'usage* (`ET-38`).
- *Chiffres d'études nationales cités sans source* ou empreinte calculée — non attendus.
- *Analyse juridique de l'AI Act ou du RGPD* — non attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD, modifiée par Omnibus I | état de durabilité, double matérialité, chaîne de valeur, vérification ; assujettissement non déterminé | `csrd`, `csrd_omnibus` ; F14 § 2 ; fiche commune § 1 et § 5 | en vigueur ; Omnibus I non transposé en France |
| ESRS révisées | architecture : normes transversales et thématiques (climat, ressources et économie circulaire, biodiversité, travailleurs de la chaîne de valeur) | `esrs_2026` ; fiche commune § 2 | applicable aux exercices ouverts à compter du 01/01/2027 |
| GHG Protocol | émissions indirectes de la chaîne de valeur (scope 3), en principe | `ghg_protocol` ; F14 § 4 | en vigueur |
| RGESN | écoconception, utilité du service, algorithmie et IA | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| AI Act | transparence (information des personnes, marquage des contenus), maîtrise de l'IA, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |
| RGPD | minimisation, transferts hors de l'Union en principe | `rgpd` ; F15 § 7 | applicable depuis le 25/05/2018 |
| Sobriété, cloud, centres de données | sobriété distincte de l'efficacité, souveraineté, tension IA et sobriété | F14 § 3 et § 5 | notion de cours |
