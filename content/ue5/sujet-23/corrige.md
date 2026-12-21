# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 23

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Construire le schéma directeur et conduire le projet de plateforme de réservation et d'embarquement | 14 | 1.1 à 1.7 | `exercices/ex67_schema_directeur_embarquement_planning_savoirs` |
| 2 – Organiser et exploiter les données des traversées, du fret et des navires | 13 | 2.1 à 2.6 | `exercices/ex68_traversees_retards_fret_carburant` |
| 3 – Piloter, auditer et sécuriser le système d'information, à terre comme à bord | 13 | 3.1 à 3.6 | `exercices/ex69_couts_recettes_navires_terminaux` |
| **Total** | **40** | | |

---

## DOSSIER 1 – CONSTRUIRE LE SCHÉMA DIRECTEUR ET CONDUIRE LE PROJET DE PLATEFORME DE RÉSERVATION ET D'EMBARQUEMENT (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Le schéma directeur et le portefeuille de projets | `1.1.c` Méthodologies de planification stratégique du SI ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3 |
| 1.2 La gouvernance du schéma directeur et son tableau de bord | `1.2.a` Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité ; `1.2.e` Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) | 2 |
| 1.3 Le processus d'embarquement et les exigences de la plateforme | `1.3.f` Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ; `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique | 1,5 |
| 1.4 Le réseau des tâches du projet ÉTRAVE | `1.5.d` Planification des ressources, délais, coûts et qualité | 2 |
| 1.5 Les risques et le plan qualité du projet ÉTRAVE | `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) ; `1.5.f` Mise en œuvre et contrôle du plan qualité | 1,5 |
| 1.6 Le contrat de maintenance de la plateforme et la relation avec QUINTRELLE Intégration | `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD ; `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ; `1.4.e` Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) | 2 |
| 1.7 Les savoir-faire des équipages | `1.6.b` Architecture fonctionnelle des systèmes de knowledge management ; `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ; `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 2 |
| **Dossier 1 – Construire le schéma directeur et conduire le projet de plateforme de réservation et d'embarquement** |  | **14** |

Répartition indicative : connaissances (démarche de schéma directeur, comitologie, processus métier, exigence vérifiable, dates au plus tôt et au plus tard, marges et chemin critique, typologie des risques, plan qualité, niveaux de service, sous-traitance des données, architecture fonctionnelle d'un dispositif de gestion des connaissances) environ 3,5 points (item 1.1 a-1, et les définitions incluses dans les autres items) ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 1.1 – Le schéma directeur et le portefeuille de projets (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (constat, six projets, grille, capacité de la DSI), 1.1 (système d'information, organigramme, plan « Cap 2031 » dans la présentation), 1.4 (calendrier d'ÉTRAVE) et 1.7 (schéma directeur et portefeuille).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Schéma directeur défini (plan à trois à cinq ans tiré de la stratégie, distinct d'un plan de projet) ; étapes de la démarche dans l'ordre : cadrage et gouvernance, diagnostic, orientations et besoins des métiers, cible, plan d'actions et portefeuille, pilotage et révision | 0,5 |
| a-2 | Production de chaque étape chez ALCYRANE Traversées : horizon 2028-2031 calé sur le renouvellement de la délégation, diagnostic du SI construit par couches, objectifs du plan traduits en orientations, directions associées dont l'armement | 0,5 |
| b-1 | Classement lu sur la grille (P1 11 ; P2 10 ; P3 et P5 9 ; P4 et P6 7), ex aequo départagés par l'urgence, les dépendances ou le risque ; la note seule ne suffit pas | 0,5 |
| b-2 | Vague 2028-2029 : P1, P2 et P3, chacun justifié (plateforme décidée et objectif 2 ; fin du support de la GMAO en 2029 et départs à la retraite ; mesure de la consommation à engager tôt pour l'objectif de − 15 %) ; règle de capacité respectée (deux grands projets et un seul autre de moins de 200 jours) et charge raisonnée par semestre (GMAO limitée à un cadrage avant la bascule d'ÉTRAVE) | 0,5 |
| b-3 | Vague 2030-2031 : P5 (dépend d'ÉTRAVE stabilisée, 350 jours), P6 et P4 (contribution indirecte et urgence faible : « peut attendre 2030 »), chacun justifié | 0,5 |
| b-4 | Place de l'outil d'IA de prévision appréciée : apprentissage automatique qui apprend des données passées, aujourd'hui non fiables ; risque élevé ; deux saisons de données d'ÉTRAVE nécessaires, d'où la vague 2 ; préparation des données dès 2028 ; réponse argumentée au directeur commercial | 0,5 |

**Réponse attendue**

*1.1 a) – La démarche de schéma directeur*

Le **schéma directeur du système d'information** est le document de planification qui fixe, pour trois à cinq ans, les orientations du système d'information, sa cible et le portefeuille de projets priorisé, à partir de la stratégie de l'organisation (annexe 1.7). Ce n'est ni un plan de projet ni une liste d'achats : il dit ce que le système d'information doit permettre à la compagnie de faire, puis dans quel ordre. Chez ALCYRANE Traversées, l'horizon naturel est **2028-2031**, celui de « Cap 2031 » et du renouvellement de la délégation.

| Étape | Ce qu'elle produirait chez ALCYRANE Traversées |
|---|---|
| **1. Cadrage et gouvernance** | lettre de mission de la présidente-directrice générale ; périmètre (siège, ports, navires, y compris les liens avec les systèmes de bord gérés par l'armement) ; comité de pilotage du schéma directeur (question 1.2) ; calendrier de quelques mois, pour une présentation au conseil d'administration |
| **2. Diagnostic de l'existant** | cartographie des applications et des flux : progiciel de 2009 maintenu par une seule ESN, site relié par un transfert de nuit, terminaux sans connexion, caisses à bord ressaisies, GMAO ancienne et tableurs, rapports au Département en tableurs ; dépenses (2,3 M€) ; risques (fin du support de la GMAO en 2029) ; constat : un SI construit par couches, sans arbitrage ni indicateur (annexes 1.1 et 1.2) |
| **3. Orientations et besoins des métiers** | traduction des quatre objectifs de « Cap 2031 » en orientations du SI, avec chaque direction : une donnée de réservation unique et fiable (objectifs 1 et 2), la mesure de la consommation des navires (objectif 3), la sécurité des données et la capitalisation des savoir-faire (objectif 4) |
| **4. Cible et scénarios** | architecture cible : plateforme unique de réservation et d'embarquement, GMAO reliée aux savoir-faire, données des navires transmises à terre ; organisation de la DSI et compétences ; scénarios de séquencement |
| **5. Plan d'actions et portefeuille** | projets priorisés et répartis en vagues (question b), jalons, ordres de grandeur des coûts et de la charge de la DSI (800 jours de travail par an pour les projets), risques |
| **6. Pilotage et révision** | comité et tableau de bord (question 1.2) ; révision annuelle du schéma directeur, en particulier avant la préparation du renouvellement de la délégation |

(0,5 pt pour la définition et les étapes ; 0,5 pt pour leur application au cas.)

*1.1 b) – Le classement, les deux vagues et la place de l'outil d'IA*

**Le classement** (0,5 pt) : la somme des quatre notes de la grille (annexe 1.2 C) donne :

| Rang | Projet | Contribution | Valeur | Risque | Urgence | Total |
|---|---|---|---|---|---|---|
| 1 | P1 – Plateforme ÉTRAVE | 3 | 3 | 2 | 3 | 11 |
| 2 | P2 – Remplacement de la GMAO | 3 | 2 | 2 | 3 | 10 |
| 3 ex aequo | P3 – Capteurs de consommation | 3 | 1 | 2 | 3 | 9 |
| 3 ex aequo | P5 – Application mobile | 2 | 3 | 2 | 2 | 9 |
| 5 ex aequo | P6 – Outil d'IA de prévision | 2 | 2 | 1 | 2 | 7 |
| 5 ex aequo | P4 – Wifi des vedettes | 1 | 2 | 3 | 1 | 7 |

La grille ne suffit pas à décider : P3 passe devant P5 par l'urgence (3 contre 2) et parce que P5 dépend de la plateforme ; P6 l'emporte sur P4 par sa contribution au plan, mais il porte le risque le plus élevé. Le calendrier dépend ensuite des **dépendances** et de la **capacité** de la DSI : deux grands projets (400 jours ou plus) à la fois, avec un seul autre projet de moins de 200 jours.

**Les deux vagues** :

| Vague | Projet | Justification |
|---|---|---|
| **2028-2029** (0,5 pt) | **P1 – ÉTRAVE**, de janvier à juin 2028, puis stabilisation | décidée ; condition des objectifs 1 (fiabilité des réservations) et 2 (embarquement fluide en été) ; elle conditionne P5 et P6 |
| | **P2 – GMAO**, cadrage léger dès avril 2028, montée en charge après la bascule d'ÉTRAVE | second grand projet admis ; le support de la GMAO actuelle s'arrête à la fin de 2029 : 18 mois à partir d'avril 2028 mènent à septembre 2029, alors qu'un départ en juillet finirait à la limite ; au premier semestre, la DSI n'a de place que pour un cadrage, ÉTRAVE prenant 350 jours avant la bascule ; elle doit aussi accueillir les savoir-faire des mécaniciens avant les départs à la retraite (objectif 4, question 1.7) |
| | **P3 – Capteurs de consommation**, posés pendant les arrêts techniques de l'hiver 2028-2029 | 150 jours, le seul projet de moins de 200 jours admis à côté des deux grands ; objectif 3 : sans mesure dès 2029, aucun point de départ pour suivre la baisse de 15 % d'ici 2031 ; conduit avec l'armement et les constructeurs des systèmes de bord |
| **2030-2031** (0,5 pt) | **P5 – Application mobile** | 350 jours : impossible à côté de P1 et P2 ; elle utilise les réservations et les billets d'ÉTRAVE, qui doit d'abord être stabilisée (une saison au moins) ; objectif 2 (remplissage, information des voyageurs) |
| | **P6 – Outil d'IA de prévision** | voir ci-dessous |
| | **P4 – Wifi des vedettes** | contribution indirecte (note 1) et urgence faible (note 1 : « peut attendre 2030 ») ; sur des traversées de 20 à 35 minutes avec une connexion intermittente, sa valeur est à réexaminer, voire à abandonner (sobriété) |

La charge se raisonne par période, pour environ 800 jours par an, soit environ 400 par semestre. Au premier semestre 2028, ÉTRAVE prend 350 jours avant la bascule : il ne reste de place que pour le cadrage de la GMAO (une cinquantaine de jours). Au second semestre, la stabilisation d'ÉTRAVE (150 jours), la montée en charge de la GMAO et le début de la pose des capteurs tiennent dans environ 400 jours ; 2029 est moins chargé. Sur l'ensemble, la vague 1 demande 1 050 jours (500 + 400 + 150) et la vague 2, 640 (350 + 250 + 40), alors que les six projets lancés en même temps demanderaient 1 690 jours sur deux ans.

**La place de l'outil d'IA de prévision** (0,5 pt) : c'est un outil d'**apprentissage automatique**, qui apprend des données passées (réservations, embarquements) pour prévoir l'affluence ; ce n'est pas une IA générative. Sa valeur dépend entièrement de la qualité de ces données. Or, aujourd'hui, les passagers sans réservation sont ajoutés au crayon, les ventes à bord sont ressaisies le lendemain et les comptages sont faits à la main (annexe 1.3) : l'outil apprendrait des erreurs. D'où sa note de risque de 1 et la dépendance écrite par la DSI : deux saisons de données fiables, que seule ÉTRAVE fournira (été 2028 partiel, saison 2029 complète). Il est donc placé en **2030**, pour servir le remplissage hors saison de 2030-2031. La demande du directeur commercial n'est pas écartée mais préparée : dès 2028, ÉTRAVE conserve l'historique des réservations et des embarquements, et la direction commerciale définit ce qu'elle veut prévoir ; la décision de tarif ou d'offre reste humaine.

**Réponses tolérées**
- Démarche présentée en quatre ou cinq étapes (par exemple diagnostic, orientations, cible, plan, suivi), si le cadrage et le pilotage apparaissent dans la réponse.
- P4 placé en vague 1 comme projet rapide, à la place de P3, si le candidat voit qu'il retarde la mesure de la consommation, ou P4 abandonné, s'il est justifié.
- P2 (GMAO) lancée en juillet 2028, après la bascule d'ÉTRAVE, si le candidat voit qu'elle finit à la fin de 2029, à la limite de la fin du support, sans marge.
- P4 placé à la fin de 2029, après la pose des capteurs, si la règle de capacité (projets menés en même temps) est respectée et sa faible valeur discutée.
- P5 commencé à la fin de 2029, après la saison, si la capacité est respectée (P1 terminé) et la stabilité d'ÉTRAVE vérifiée.
- Pondération des critères proposée (par exemple contribution comptée double), si elle est justifiée par « Cap 2031 » et si le classement qui en résulte est exploité.
- Référence au portefeuille applicatif (conserver, faire évoluer, remplacer, retirer) pour justifier le remplacement du progiciel de 2009 et de la GMAO.

**Erreurs fréquentes**
- *Schéma directeur confondu avec un plan de projet ou avec le projet ÉTRAVE* (ET-07 ; F01 § 8) — le schéma directeur porte sur tout le SI, pour quatre ans.
- *Étapes récitées sans application au cas* (`JUR-T01` contextualiser).
- *Classement par la seule somme des notes, sans dépendances ni capacité* (`JUR-T03` analyser, ne pas décrire) — l'application mobile ne peut pas précéder la plateforme, et la DSI ne peut pas mener trois grands projets.
- *Outil d'IA retenu en 2028 parce qu'il est innovant, ou rejeté par principe* (`JUR-T03`) — sa place dépend de la fiabilité des données.
- *IA de prévision présentée comme une IA générative* (ET-09).
- *Chiffrage du projet ou calcul de rentabilité* (`JUR-T07` répondre à la seule question posée) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Schéma directeur du SI ; portefeuille de projets | démarche en six étapes, horizon de trois à cinq ans, arbitrage valeur / risque / coût | F01 § 3 | notion de cours |
| Apprentissage automatique et IA générative | distinction des deux familles | F13 ; `erreurs_types.md` ET-09 | notion de cours |

---

### 1.2 – La gouvernance du schéma directeur et son tableau de bord (2 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.a` « Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité » ; `1.2.e` « Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.2 (constat, projets), 1.1 (gouvernance, organigramme), 1.3 (attentes des directions) et 1.7 (comités).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Comité stratégique du SI présidé par la présidente-directrice générale : composition (directions métiers, dont l'armement, vous-même, responsable de la DSI), fréquence (trimestrielle, révision annuelle présentée au conseil d'administration) ; comité d'arbitrage mensuel qui l'alimente | 0,5 |
| a-2 | Rôle : valider le schéma directeur, arbitrer toutes les demandes avec la grille, décider aux jalons, suivre le tableau de bord ; association de l'armement (sponsor de P2 et P3, lien avec les systèmes de bord) et des autres directions (un sponsor métier par projet) ; fin des demandes directes à la présidente-directrice générale | 0,5 |
| b-1 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés au schéma directeur et à « Cap 2031 » | 0,5 |
| b-2 | Indicateur de durabilité complet, intégré à un objectif du plan (et non isolé) | 0,5 |

**Réponse attendue**

*1.2 a) – Le comité qui pilote le schéma directeur*

Aujourd'hui, aucune instance n'arbitre : chaque direction présente ses projets à la présidente-directrice générale, la DSI traite les demandes « dans l'ordre de l'insistance », et la direction de l'armement ne participe à aucune réunion sur le SI (annexe 1.2). La gouvernance proposée :

| Instance | Composition | Fréquence | Rôle |
|---|---|---|---|
| **Comité stratégique du SI** (comité du schéma directeur) | présidé par Mme Clémence LANDREVIC ; les directeurs de l'armement, de l'exploitation, commercial et marketing, administratif et financier, des ressources humaines ; vous-même, qui en assurez le secrétariat ; le responsable de la DSI ; selon l'ordre du jour, un chef mécanicien ou un capitaine, une cheffe d'escale | trimestrielle ; une séance annuelle de révision du schéma directeur, dont le bilan est présenté au conseil d'administration, qui a adopté « Cap 2031 » | valide le schéma directeur et ses révisions ; arbitre le portefeuille : toute demande de projet lui est soumise, avec la grille de l'annexe 1.2 ; décide le lancement, le report ou l'arrêt d'un projet à ses jalons ; suit le tableau de bord ; fixe les priorités entre les directions |
| **Comité d'arbitrage du portefeuille** | vous-même, le responsable de la DSI, un référent par direction métier, dont un officier de l'armement | mensuelle | instruit les demandes, les note avec la grille, suit l'avancement et la charge de la DSI (800 jours par an), prépare les arbitrages |

(0,5 pt pour la composition et la fréquence.)

**L'association des directions métiers** (0,5 pt avec le rôle) :
- chaque projet a un **sponsor métier** qui en porte les objectifs et le présente au comité : l'exploitation pour ÉTRAVE, l'armement pour la GMAO et les capteurs, la direction commerciale pour l'application et l'outil de prévision ;
- la **direction de l'armement** entre dans la gouvernance du SI : elle gère avec les constructeurs les systèmes de bord, dont la DSI n'a pas la charge, alors que les capteurs, la GMAO, les navires connectés et les savoir-faire des équipages relèvent de trois objectifs de « Cap 2031 » ; ses projets sont arbitrés au même titre que ceux des autres directions ;
- les **demandes du Département** (catégories tarifaires, statistiques mensuelles) sont présentées au comité par la directrice de l'exploitation, comme les autres demandes ;
- la présidente-directrice générale renvoie au comité toute demande qui lui est présentée directement.

*1.2 b) – Trois indicateurs du tableau de bord du schéma directeur*

Le tableau de bord suit à la fois l'avancement du schéma directeur et sa contribution aux objectifs de « Cap 2031 » ; l'indicateur de durabilité est **intégré** à l'objectif 3, et non ajouté à part.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de jalons du schéma directeur tenus | jalons des projets du portefeuille atteints à la date prévue / jalons prévus sur la période × 100 | registre du portefeuille tenu par la DSI et validé en comité d'arbitrage | trimestrielle | au moins 80 % | processus |
| Part des passagers contrôlés à l'embarquement par lecture électronique | passagers embarqués dont le titre a été lu par un terminal / passagers embarqués × 100 | comptages de chaque départ dans la plateforme ÉTRAVE | mensuelle, présentée au comité chaque trimestre | au moins 98 % à l'été 2029 | client |
| Part des navires dont la consommation de carburant est mesurée et transmise à terre | navires équipés de capteurs dont les données arrivent à terre à chaque escale / 9 navires × 100 | inventaire des équipements de l'armement et réception des données par la DSI | semestrielle | 100 % à la fin de 2029 | environnement |

(0,5 pt pour les deux premiers ; 0,5 pt pour l'indicateur de durabilité.)

**Réponses tolérées**
- Comité stratégique semestriel, si le comité d'arbitrage mensuel existe ; ou un seul comité mensuel présidé par la présidente-directrice générale, si son rôle d'arbitrage est clair.
- Administrateur indépendant ou représentant du conseil d'administration associé à la révision annuelle.
- Consommation moyenne de carburant par traversée (litres consommés / traversées), cible − 15 % d'ici 2031, axe environnement, si la source est discutée : aujourd'hui les seuls pleins de chaque navire, ensuite les capteurs du projet P3.
- Autres indicateurs complets : satisfaction des directions métiers à l'égard du SI (client) ; part des dépenses du SI consacrées aux projets de « Cap 2031 » (financier) ; part des savoir-faire critiques des équipages formalisés dans le dispositif de la question 1.7 (social) ; part des demandes de projet passées par le comité (gouvernance).
- Indicateur de durabilité portant sur le SI lui-même (par exemple part des équipements remplacés réemployés ou reconditionnés), s'il est complet et relié à un objectif ou à une décision du schéma directeur.

**Erreurs fréquentes**
- *Comité composé de la seule DSI, ou sans pouvoir d'arbitrage* (`JUR-G05` recommander de façon réaliste) — la gouvernance réunit la direction générale et les métiers.
- *Armement oublié, au motif que les systèmes de bord ne relèvent pas de la DSI* (`JUR-T08` exploiter toutes les annexes).
- *Indicateurs génériques ou incomplets, indicateur de durabilité isolé* (ET-18 ; `JUR-A02` justifier chaque choix ; limite du programme 1.2).
- *Obligations du délégataire envers le Département analysées* (`JUR-T07`) — les demandes du Département sont des faits ; aucune analyse juridique n'est attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Comitologie du SI | comité stratégique, comité d'arbitrage du portefeuille | F02 § 6 | notion de cours |
| Tableau de bord du SI intégrant l'ESG | axes adaptés du tableau de bord prospectif, indicateurs intégrés | F01 § 6 ; F09 | notion de cours |

---

### 1.3 – Le processus d'embarquement et les exigences de la plateforme (1,5 point)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.f` « Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ».
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique ».

**Annexes mobilisées** : annexes 1.3 (récit de la cheffe d'escale, attentes des directions), 1.1 (système d'information, connexion des navires), 1.4 (objet d'ÉTRAVE, données des résidents) et 1.7 (processus métier, cahier des charges).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Processus métier défini (événement déclencheur, acteurs, résultat) ; trois faiblesses du processus d'embarquement, chacune avec son effet appuyé sur un fait de l'annexe 1.3 | 0,5 |
| a-2 | Rationalisation par la plateforme : référentiel unique des réservations en temps réel, terminaux synchronisés et capables de travailler sans connexion, vente et contrôle sans ressaisie, carte de résident lue, comptage automatique ; étapes supprimées et rôles revus | 0,5 |
| b-1 | Quatre exigences, deux fonctionnelles et deux techniques, chacune avec un critère mesurable vérifiable en recette | 0,5 |

**Réponse attendue**

*1.3 a) – Trois faiblesses et la rationalisation*

Un **processus métier** est un enchaînement d'activités, réalisées par plusieurs acteurs, déclenché par un événement et qui produit un résultat pour un client (annexe 1.7). Ici, il part de la réservation d'un passager et aboutit à un navire qui appareille à l'heure, avec un comptage exact transmis au capitaine. Acteurs : passager, site, guichet, agents de quai et de passerelle, cheffe d'escale, capitaine, guichet du lendemain.

**Trois faiblesses** (0,5 pt ; trois parmi les suivantes) :

| Faiblesse | Effet |
|---|---|
| **Des données toujours en retard sur la réalité** : le site n'envoie ses réservations que la nuit ; les terminaux sont chargés à 6 h puis travaillent sans connexion | les billets vendus la veille au soir ou après 6 h sont « inconnus » et vérifiés à la main, sur la foi d'un courriel ; files plus longues ; places de véhicules vendues deux fois (direction commerciale) |
| **Des rapprochements et des ressaisies à la main** : liste imprimée rapprochée ligne par ligne, passagers ajoutés au crayon, ventes à bord ressaisies le lendemain | quinze minutes par départ à la pointe, quand 1 200 passagers et 180 véhicules doivent embarquer en 40 minutes ; erreurs ; environ 300 billets par jour connus avec un jour de retard : la fréquentation et les recettes ne sont exactes que le lendemain |
| **Un contrôle des résidents à vue** | tarif appliqué à la main, sans savoir si la carte est valable ; fichier non tenu (9 400 cartes actives pour 7 100 habitants, annexe 1.4) : tarifs accordés à tort, contrôles lents, et un accueil des habitants des îles difficile à mesurer, alors qu'il est un critère du renouvellement de la délégation |
| **Un comptage final manuel transmis par radio** | le capitaine attend le chiffre pour appareiller ; erreur possible sur le nombre de personnes et de véhicules à bord |

**La rationalisation par la plateforme ÉTRAVE** (0,5 pt) :
- **un référentiel unique des réservations, à jour en temps réel** pour tous les canaux (site, guichets, ventes à bord) : le transfert de nuit disparaît, et une place vendue n'est plus vendue ailleurs ;
- **des terminaux reliés à la plateforme** : la liste de chaque départ est chargée juste avant l'embarquement et mise à jour dès que le réseau passe ; sans connexion, le terminal continue de contrôler puis synchronise ses lectures au retour du réseau ;
- **une vente au dernier moment et à bord enregistrée directement** dans la plateforme : plus d'ajout au crayon, plus de ressaisie le lendemain ;
- **une carte de résident lue** par le terminal et contrôlée par rapport au fichier des résidents, nettoyé lors de la reprise des données ;
- **un comptage automatique** des passagers et des véhicules, à partir des titres lus, affiché à la cheffe d'escale et transmis au capitaine avant l'appareillage.

Le processus lui-même change : l'étape de rapprochement de la liste et la ressaisie du lendemain sont supprimées ; la cheffe d'escale ne compte plus, elle traite les exceptions ; l'appel radio devient une confirmation. Informatiser les listes sans revoir les étapes ne ferait que déplacer les ressaisies.

*1.3 b) – Quatre exigences mesurables*

Une **exigence** est **vérifiable** si l'on peut dire, à la recette, si elle est satisfaite : elle porte un critère mesurable. Les exigences **fonctionnelles** disent ce que la plateforme doit faire ; les exigences **techniques** fixent ses conditions de fonctionnement (disponibilité, performance, fonctionnement sans connexion, sécurité).

| Type | Exigence | Critère de recette |
|---|---|---|
| Fonctionnelle | **Vente visible sur tous les canaux** : toute vente, quel que soit le canal (site, guichet, à bord), est visible sur les autres canaux et sur les terminaux connectés en moins d'une minute ; une place de véhicule ne peut être vendue qu'une fois | 100 ventes simultanées sur deux canaux : aucune vente double, chacune visible partout en moins d'une minute |
| Fonctionnelle | **Comptage automatique** : à la fermeture de l'embarquement, la plateforme produit le nombre de passagers et de véhicules à bord à partir des titres lus, et l'affiche à la cheffe d'escale et au capitaine | écart nul avec un comptage de contrôle sur chaque départ de l'essai entre les îles |
| Technique | **Fonctionnement sans connexion** : chaque terminal contrôle les titres d'un départ pendant au moins quatre heures sans connexion, puis synchronise ses lectures au retour du réseau | essai à Quérel : 100 % des lectures retrouvées dans la plateforme, chacune une seule fois |
| Technique | **Capacité à la pointe** : lecture et validation d'un titre en moins de deux secondes ; 1 200 passagers et 180 véhicules contrôlés en 40 minutes au plus sur les deux départs rapprochés de la pointe du matin, avec les terminaux de la passerelle et du terre-plein | essai reproduisant la pointe d'un samedi d'août, à Port-Salvert, avant la mise en service |

(0,5 pt pour les quatre exigences mesurables, deux de chaque type.)

**Réponses tolérées**
- Processus représenté sous forme de schéma ou de tableau par acteur, s'il fait apparaître les faiblesses.
- Autres exigences mesurables : contrôle du droit au tarif résident par lecture de la carte, avec refus des cartes non valides (fonctionnelle) ; vente à bord enregistrée dans la plateforme avec un reçu, sans ressaisie (fonctionnelle) ; disponibilité de la plateforme d'au moins 99,5 % de 6 h à 22 h en saison (technique) ; accès nominatif de chaque agent, avec des droits selon sa fonction (technique).
- Durée de fonctionnement sans connexion différente (une journée), si elle est justifiée par les escales à Quérel et par le temps des traversées.

**Erreurs fréquentes**
- *Faiblesses décrites sans effet ni chiffre* (`JUR-T03` analyser, ne pas décrire ; `JUR-T08`).
- *Rationalisation réduite à l'achat de la plateforme* (`JUR-T03`) — le processus et les rôles changent.
- *Exigences vagues (« simple », « rapide », « ergonomique »), ou techniques détaillées (réseau, échanges, matériel)* (`JUR-T07`) — une exigence porte son critère de recette ; aucune architecture technique n'est demandée.
- *Fonctionnement sans connexion oublié, alors que Quérel et le large sont mal couverts* (`JUR-T08`).
- *Listes de passagers analysées au regard de la réglementation maritime* (`JUR-T07`) — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Processus métier, rationalisation par l'architecture | étapes, acteurs, ruptures, saisie unique | F03 § 2 | notion de cours |
| Cahier des charges fonctionnel et technique | exigences fonctionnelles et techniques, critères d'acceptation | F05 § 3 | notion de cours |

---

### 1.4 – Le réseau des tâches du projet ÉTRAVE (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.d` « Planification des ressources, délais, coûts et qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.4 (cadrage, tâches, conventions, gel, équipe de recette, pistes) et 1.7 (réseau des tâches).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Dates au plus tôt de début et de fin des neuf tâches ; durée du projet : 25 semaines (4 + 11 + 4 + 3 + 3), et non la somme des durées | 0,5 |
| 2 | Dates au plus tard, marges totales (B 2, C 5, E 9, H 1, les autres 0) et chemin critique A-D-F-G-I défini (suite de tâches sans marge) | 0,5 |
| 3 | Date de bascule appréciée : fin de la semaine 25 (vendredi 23 juin 2028), deux semaines après la limite de la semaine 23 et dans le gel ; sans mesure, mise en service reportée après le 15 septembre (octobre 2028) et un été de plus avec le progiciel de 2009 | 0,5 |
| 4 | Moyen de tenir la date : la piste 1 seule ne fait rien gagner (B n'est pas critique) ; la piste 2 ramène la fin à la semaine 23, sans marge, et rend B critique ; les deux ensemble donnent la semaine 21, deux semaines de marge ; conséquences (interface comptable en octobre, fichier quotidien contrôlé par la direction administrative et financière tout l'été, supplément de prix, décision en comité) | 0,5 |

**Réponse attendue**

*Le réseau, les dates et le chemin critique*

Date 0 = lundi 3 janvier 2028 ; dates en semaines écoulées ; une tâche commence dès que toutes ses antériorités sont achevées. **Date au plus tôt** de début = la plus grande des fins au plus tôt des antériorités ; **date au plus tard** de fin = la plus petite des dates de début au plus tard des successeurs, la dernière tâche finissant à la durée du projet ; **marge totale** = date de début au plus tard − date de début au plus tôt ; **chemin critique** = suite des tâches sans marge, dont tout retard retarde la fin du projet (annexe 1.7).

| Tâche | Durée | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale |
|---|---|---|---|---|---|---|---|
| A – Cadrage et conception | 4 | — | 0 | 4 | 0 | 4 | 0 |
| B – Paramétrage | 9 | A | 4 | 13 | 6 | 15 | 2 |
| C – Reprise des données | 6 | A | 4 | 10 | 9 | 15 | 5 |
| D – Interfaces | 11 | A | 4 | 15 | 4 | 15 | 0 |
| E – Équipement des ports | 6 | A | 4 | 10 | 13 | 19 | 9 |
| F – Recette | 4 | B, C, D | 15 | 19 | 15 | 19 | 0 |
| G – Essai entre les îles | 3 | E, F | 19 | 22 | 19 | 22 | 0 |
| H – Formation des agents | 2 | F | 19 | 21 | 20 | 22 | 1 |
| I – Bascule | 3 | G, H | 22 | 25 | 22 | 25 | 0 |

Le projet dure **25 semaines** : la suite la plus longue est **A-D-F-G-I** (4 + 11 + 4 + 3 + 3), c'est le **chemin critique**. Ce sont les **interfaces** (11 semaines), et non le paramétrage, qui commandent la date de la recette. Le paramétrage a deux semaines de marge, la reprise des données cinq, l'équipement des ports neuf, la formation une (0,5 pt pour les dates au plus tôt et la durée ; 0,5 pt pour les dates au plus tard, les marges et le chemin critique).

*La bascule avant le gel ?*

La bascule s'achève à la date 25, c'est-à-dire à la **fin de la semaine 25 (vendredi 23 juin 2028)**, alors qu'elle devait être achevée à la fin de la semaine 23 (vendredi 9 juin) : **deux semaines de retard**, et la mise en service tomberait **dans le gel**, qui commence le 15 juin. Elle n'est pas autorisée : sans mesure, la bascule est reportée après le 15 septembre (semaines 38 à 40, fin au début d'octobre 2028). La compagnie passerait l'été 2028 avec le progiciel de 2009, les listes imprimées et les comptages à la main, et l'objectif d'un embarquement fluide en été serait reporté d'une saison (0,5 pt).

*Le moyen de tenir la date et ses conséquences* (0,5 pt)

| Piste | Effet sur le réseau | Fin de la bascule |
|---|---|---|
| Piste 1 seule : paramétrage de 9 à 7 semaines | **aucun gain** : B n'est pas sur le chemin critique ; la recette attend toujours les interfaces (date 15) | semaine 25 : supplément de prix pour rien |
| Piste 2 seule : interface avec le site seule avant le gel, D de 11 à 7 semaines | la recette commence à la fin du paramétrage (date 13) ; le chemin critique devient **A-B-F-G-I** (4 + 9 + 4 + 3 + 3 = 23) ; D garde deux semaines de marge | **semaine 23** (vendredi 9 juin) : date tenue, **sans aucune marge** |
| Pistes 1 et 2 ensemble | la recette commence à la date 11 ; A, B, D, F, G et I sont critiques | **semaine 21** (vendredi 26 mai) : **deux semaines de marge** avant le gel |

**Recommandation** : la **piste 2 est nécessaire** ; elle tient la date à elle seule, mais sans aucune marge, juste avant la plus forte période de l'année. Le renfort de la piste 1, inutile seul, devient utile une fois la piste 2 adoptée, car le paramétrage est alors critique : les deux ensemble donnent deux semaines de marge, qui servent à corriger les anomalies de la recette ou de l'essai sans entrer dans le gel.

**Conséquences** :
- l'**interface avec la comptabilité** est réalisée après le gel (semaines 38 à 41, jusqu'à la mi-octobre 2028) et donnera lieu à une seconde mise en service, à recetter ;
- pendant tout l'été 2028, les ventes sont transmises à la comptabilité par un **fichier quotidien**, que la direction administrative et financière contrôle : charge de travail supplémentaire en pleine saison, risque d'écart sur les recettes, à rapprocher chaque jour ;
- le renfort de QUINTRELLE Intégration entraîne un **supplément de prix**, que le comité de pilotage décide (aucun chiffrage n'est demandé) ;
- une **décision de mise en service** est prise en comité à la fin de la recette (date 15) : si les critères ne sont pas atteints, la bascule est reportée après le 15 septembre plutôt que faite à la hâte dans le gel.

**Réponses tolérées**
- Réseau présenté sous forme de graphe (méthode des potentiels ou réseau PERT) ou de diagramme de Gantt portant les marges, s'il donne les dates et le chemin critique.
- Dates exprimées en semaines de 1 à 25 (début en semaine 1, fin en semaine 4 pour A…), si la convention est appliquée de façon cohérente, ou en dates calendaires.
- Marges libres calculées en plus des marges totales (ici égales aux marges totales).
- Piste 2 seule recommandée, si le candidat voit qu'elle ne laisse aucune marge et prévoit la décision de report en cas de glissement.
- Report délibéré de la bascule en octobre 2028, en basse saison, recommandé **après** avoir montré l'effet des pistes, si le candidat en mesure les conséquences (un été de plus avec le progiciel de 2009, objectif 2 reporté) et le justifie par le risque d'une bascule à la veille de la pointe.

**Erreurs fréquentes**
- *Durées de toutes les tâches additionnées* (48 semaines) au lieu de la suite la plus longue (`JUR-P01` planification lisible et pertinente).
- *Chemin critique supposé passer par le paramétrage, d'où la piste 1 recommandée* (`JUR-T03` analyser et argumenter) — accélérer une tâche qui a une marge ne fait rien gagner.
- *Effet de la piste 2 surestimé* (fin en semaine 21 avec la seule piste 2) — le paramétrage devient critique.
- *Gel ignoré, ou bascule placée pendant le gel* (`JUR-T08` exploiter toutes les annexes).
- *Recette et essai menés en même temps pour gagner du temps* (`JUR-T08`) — une seule équipe de recette.
- *Chiffrage du projet ou calcul de valeur acquise* (`JUR-T07`) — non demandés, hors programme de l'UE.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Planification : dates au plus tôt et au plus tard, marges, chemin critique | méthode à l'examen | F05 § 4 ; `ue3/fiches/F05_projets.md` § 1 et § 9 (renvoi) | notion de cours |

---

### 1.5 – Les risques et le plan qualité du projet ÉTRAVE (1,5 point)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) » ; `1.5.f` « Mise en œuvre et contrôle du plan qualité ».

**Annexes mobilisées** : annexes 1.4 (cadrage, recette proposée par l'ESN, points de vigilance, gel), 1.3 (pointe, connexion à Quérel) et 1.7 (risques et plan qualité).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Risque de maintenance (progiciel de 2009 connu de la seule ESN régionale ; dépendance envers l'intégrateur) et risque d'évolutivité (nouvelles catégories du Département pour 2029, statistiques mensuelles, versions de l'éditeur), chacun appuyé sur un fait et assorti d'une mesure | 0,5 |
| a-2 | Risque de sécurité (identifiants partagés, saisonniers qui gardent l'accès, données de 400 000 clients en ligne), avec une mesure (comptes nominatifs, droits par fonction, comptes des saisonniers fermés à leur départ, données de recette anonymisées) | 0,5 |
| b-1 | Plan qualité défini ; trois dispositions adaptées à une mise en service avant la saison (recette par la maîtrise d'ouvrage sur des cas réels, avec essai de pointe et essai sans connexion ; reprise des données contrôlée ; décision de mise en service, ventes basculées en une fois et embarquement mis en service progressivement, retour arrière et support renforcé) ; contrôle de leur application (responsable qualité de la maîtrise d'ouvrage, revues aux jalons, procès-verbal, indicateurs en comité de pilotage) | 0,5 |

**Réponse attendue**

*1.5 a) – Trois risques et leurs mesures*

Un **risque** de projet est un événement incertain qui, s'il survient, compromet les délais, la qualité ou le coût du projet ; il se traite par une mesure qui en réduit la probabilité ou l'effet (annexe 1.7).

| Type | Risque (fait de l'annexe 1.4) | Mesure |
|---|---|---|
| **Maintenance** (0,5 pt avec l'évolutivité) | le progiciel de 2009 n'évolue plus, et seule l'ESN régionale qui le maintient en régie en connaît les traitements : la reprise des données (tâche C) et un éventuel retour arrière dépendent d'elle ; après la bascule, ÉTRAVE dépendra à son tour de QUINTRELLE Intégration pour son paramétrage et ses interfaces | obtenir dès le cadrage de l'ESN régionale la description des données et une extraction complète ; prolonger sa régie jusqu'à quelques mois après la bascule ; exiger de QUINTRELLE Intégration la documentation du paramétrage et des interfaces, remise à la compagnie |
| **Évolutivité** | le Département a annoncé de nouvelles catégories tarifaires pour 2029 et veut des statistiques mensuelles par ligne ; un paramétrage figé ou des développements spécifiques obligeraient à de nouveaux travaux à chaque changement, et chaque version de l'éditeur pourrait les remettre en cause | exiger que les tarifs et les catégories soient paramétrables par la compagnie, sans développement ; inclure les statistiques mensuelles dans les états standard ; geler les demandes d'évolution jusqu'en octobre 2028, puis les faire arbitrer en comité ; tests de non-régression à chaque version de l'éditeur |
| **Sécurité** (0,5 pt) | les agents des guichets partagent un identifiant par port, et les saisonniers le gardent après leur départ ; la plateforme en ligne contiendra les données de 400 000 clients, dont les habitants des îles | comptes nominatifs pour chaque agent ; droits selon la fonction (guichet, quai, cheffe d'escale, à bord) ; comptes des saisonniers ouverts à leur arrivée et fermés à leur départ, à partir des informations des ressources humaines ; authentification renforcée pour les administrateurs et les accès à distance ; recette sur des données anonymisées ou fictives |

*1.5 b) – Trois dispositions du plan qualité et leur contrôle*

Le **plan qualité** fixe, pour un projet, les exigences de qualité, l'organisation et les responsabilités, les règles de travail, les contrôles (revues, tests, recette) et les critères d'acceptation des livrables (annexe 1.7). Ici, il doit garantir qu'une plateforme mise en service début juin tiendra la pointe d'août, alors que l'ESN propose une recette « sur ses propres jeux d'essai, dans ses locaux », puis une bascule des quatre ports le même jour.

**Trois dispositions** (trois parmi les suivantes) :
1. **Une recette conduite par la maîtrise d'ouvrage, sur des cas réels** : cas de test reliés aux exigences de la question 1.3 b, préparés par les agents d'escale référents ; un **essai de pointe** reproduisant 1 200 passagers et 180 véhicules en 40 minutes, et un **essai sans connexion à Quérel** ; anomalies classées (bloquante, majeure, mineure) ; critères d'acceptation : aucune anomalie bloquante, un petit nombre de majeures, chacune datée ; **procès-verbal** signé par la directrice de l'exploitation.
2. **Une reprise des données contrôlée** : fichier des résidents nettoyé avant la reprise (9 400 cartes pour 7 100 habitants), reprise à blanc, contrôle de toutes les réservations déjà vendues pour l'été 2028 : aucune ne doit manquer.
3. **Une mise en service maîtrisée avant la saison** : décision de mise en service prise en comité de pilotage à la fin de la recette, au vu des critères ; **ventes et réservations basculées en une fois** sur ÉTRAVE, après une reprise contrôlée des réservations de l'été (une réservation aller-retour concerne deux ports : elle ne peut pas dépendre de deux systèmes) ; **contrôle à l'embarquement mis en service progressivement**, d'abord sur la ligne entre les îles déjà essayée, puis port par port, avec les listes imprimées de secours, plutôt que les quatre ports le même jour ; **retour arrière** prévu (progiciel de 2009 mis hors service mais conservé en état de redémarrer, avec ses données, pendant quelques semaines ; listes imprimées de secours) ; **support renforcé** sur les quais les premiers week-ends ; demandes d'évolution gelées jusqu'en octobre.

**Contrôle de leur application** : un **responsable qualité** côté maîtrise d'ouvrage (à l'exploitation), indépendant de l'ESN ; une **revue qualité** à chaque jalon (fin du paramétrage, de la reprise, de la recette, de l'essai) ; des indicateurs présentés au comité de pilotage (part des cas de test réussis, anomalies ouvertes par gravité, réservations de l'été reprises) ; le procès-verbal de recette et la décision de mise en service consignés ; un **bilan après la saison**.

(0,5 pt pour la définition, les trois dispositions et leur contrôle.)

**Réponses tolérées**
- Risque lié à la qualité des données des résidents présenté comme risque de maintenance ou de reprise, s'il est assorti d'une mesure.
- Risque d'évolutivité tiré des versions de l'éditeur de la plateforme en ligne, si le candidat le relie au paramétrage d'ÉTRAVE.
- Risque de sécurité lié au remplacement des 40 terminaux (terminaux perdus ou non protégés), s'il est assorti d'une mesure ; aucun cycle de vie des terminaux n'est attendu.
- Bascule en parallèle de l'embarquement dans un port (lecture par ÉTRAVE et listes de secours) plutôt que mise en service progressive, si son coût en charge pour les agents est vu.
- Référence à ISO 9001 comme cadre de principe du plan qualité.

**Erreurs fréquentes**
- *Risques génériques (« risque technique », « risque humain ») sans fait du cas* (`JUR-T08` exploiter toutes les annexes).
- *Registre coté des risques, chiffrage ou réserve pour aléas* (`JUR-T07` répondre à la seule question posée) — non demandés.
- *Recette laissée à l'ESN* (ET-32 maîtrise d'ouvrage et maîtrise d'œuvre inversées) — la recette fonctionnelle revient à la maîtrise d'ouvrage.
- *Plan qualité réduit à la recette, sans contrôle de son application* (`JUR-T03`).
- *Tests techniques de sécurité proposés* (`JUR-T07`) — hors sujet et hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques du projet | maintenance, évolutivité, sécurité ; mesures | F05 § 5 | notion de cours |
| Plan qualité, recette, mise en production | critères d'acceptation, procès-verbal, mise en service progressive, retour arrière, support renforcé | F05 § 6 | notion de cours |

---

### 1.6 – Le contrat de maintenance de la plateforme et la relation avec QUINTRELLE Intégration (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD » ; `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques » ; `1.4.e` « Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (projet de contrat, positions des directions), 1.3 (départs, pointe), 1.4 (données de 400 000 clients, demandes du Département) et 1.7 (niveaux de service et clauses, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Niveaux de service : engagement mesurable défini ; inadaptation des jours ouvrés de 9 h à 18 h aux départs de 6 h à 22 h, sept jours sur sept ; modification : niveaux modulés par saison et par gravité (bloquante couverte de 6 h à 22 h tous les jours d'avril à septembre), délai de rétablissement, mesure par les outils de la compagnie ; positions des deux directions conciliées ; responsabilité et pénalités (plafonds sans rapport avec l'enjeu ; pénalités automatiques, plus fortes en saison, plafond relevé, résiliation en cas de manquements répétés) | 0,5 |
| a-2 | Confidentialité (clause générale : obligations de sécurité précises, personnel et partenaires engagés, notification des incidents) ; données des passagers et des résidents : la compagnie reste responsable du traitement, l'ESN traite pour son compte ; contrat de sous-traitance des données exigé par le RGPD (instructions, confidentialité, sécurité, partenaires autorisés, sort des données en fin de contrat) | 0,5 |
| b-1 | Instances de suivi (stratégique, pilotage, opérationnel, avec fréquence adaptée à la saison) et clause d'audit (qui, quoi, quand, accès, suites, extension aux partenaires) | 0,5 |
| b-2 | Trois indicateurs complets (formule, source, fréquence, cible, axe), mesurés par la compagnie | 0,5 |

**Réponse attendue**

*1.6 a) – Le projet de contrat au regard des besoins de la compagnie*

Le contrat couvre trois ans de **maintenance applicative** d'une plateforme qui porte toute la vente et l'embarquement. Rédigé par l'ESN, il la protège, mais il ne garantit à la compagnie ni un service aux heures où elle en a besoin, ni la protection des données de ses clients, ni un moyen de contrôle. L'externalisation ne transfère pas la responsabilité : la compagnie reste responsable de son système d'information et des données de ses clients.

| Point | Appréciation (annexe 1.5) | Modification à obtenir |
|---|---|---|
| **Niveaux de service** (0,5 pt avec la responsabilité et les pénalités) | un **niveau de service** est un engagement contractuel mesurable du prestataire (horaires, délais de prise en charge et de rétablissement), avec sa mesure et ses conséquences ; ici, les jours ouvrés de 9 h à 18 h ne couvrent ni les départs de 6 h à 22 h, ni les week-ends, alors que le samedi est le jour de pointe ; aucun délai de rétablissement ; mesure par le seul rapport de l'ESN | niveaux **modulés par saison et par gravité**, ce qui concilie l'exploitation et la direction administrative et financière : d'avril à septembre, anomalies bloquantes couvertes de 6 h à 22 h, sept jours sur sept, avec une prise en charge en 30 minutes et un rétablissement, au moins par contournement, en 2 heures ; d'octobre à mars, astreinte sur les mêmes plages pour les seules anomalies bloquantes, les départs étant moins nombreux mais quotidiens ; autres anomalies en jours ouvrés ; mesure à partir de l'outil de suivi des incidents de la compagnie |
| **Responsabilité et pénalités** | responsabilité limitée à un mois de redevance et pertes de recettes exclues, alors qu'une panne un samedi d'août bloque 1 200 passagers ; pénalités plafonnées à 2 % de la redevance annuelle, qui n'incitent « personne à se presser » | plafond de responsabilité relevé à un niveau en rapport avec le préjudice possible ; pénalités automatiques à chaque manquement mesuré, majorées en saison, sous un plafond nettement plus haut ; droit de résiliation en cas de manquements répétés |
| **Confidentialité** | clause générale, sans obligation de sécurité ni règle sur les personnes qui accèdent aux données | obligations de sécurité précises : accès nominatifs et journalisés, aucune extraction des données hors des besoins de la maintenance, engagement des personnels et des partenaires de l'ESN, notification sans délai de tout incident de sécurité, durée de l'obligation au-delà du contrat |
| **Données des passagers et des résidents** (0,5 pt avec la confidentialité) | l'ESN accède, depuis son centre de services ou celui de ses **partenaires**, aux noms, adresses, courriels, réservations, numéros de carte de résident et immatriculations ; aucune clause ne porte sur ces données personnelles. Au sens du RGPD (règlement (UE) 2016/679, applicable depuis le 25 mai 2018, annexe 1.7), la compagnie est **responsable du traitement** et l'ESN, qui traite pour son compte, est son **sous-traitant** : un contrat doit fixer ses obligations | **accord de sous-traitance des données** : traitement sur les seules instructions documentées de la compagnie et pour la seule maintenance ; confidentialité des personnes autorisées ; mesures de sécurité ; recours à des partenaires seulement avec l'autorisation préalable de la compagnie, liste et lieux d'accès connus, mêmes obligations imposées aux partenaires ; assistance de l'ESN et notification des violations de données ; restitution ou suppression des données en fin de contrat |

*1.6 b) – La gouvernance de la relation avec QUINTRELLE Intégration*

La compagnie désigne un **responsable du contrat** (le responsable de la DSI, M. Arnaud TESSELIN), qui garde la compétence pour contrôler l'ESN. Les instances suivent le rythme de la saison :

| Instance | Participants | Fréquence | Objet |
|---|---|---|---|
| Comité stratégique | vous-même, la directrice de l'exploitation ; la direction de QUINTRELLE Intégration | annuel, en novembre, après la saison | bilan de la saison, évolution du contrat et de la plateforme, résultats de l'audit |
| Comité de pilotage du contrat | responsable du contrat, cheffe d'escale référente, directeur de compte de l'ESN | mensuel d'avril à septembre, trimestriel ensuite | niveaux de service mesurés, pénalités appliquées, plan d'amélioration, évolutions demandées (dont celles du Département) et leurs priorités ; revue de préparation avant la saison, en mars |
| Comité opérationnel | équipe de la DSI, agents référents, équipe de maintenance de l'ESN | hebdomadaire en saison | anomalies en cours, corrections, mises en production hors des jours de pointe |

**Trois indicateurs de suivi**, mesurés par la compagnie :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de rétablissement dans le délai des anomalies bloquantes en saison | anomalies bloquantes signalées d'avril à septembre rétablies en moins de 2 heures / anomalies bloquantes signalées d'avril à septembre × 100 | outil de suivi des incidents de la compagnie (heure du signalement par l'escale, heure du rétablissement constaté) | mensuelle | au moins 95 % | processus |
| Taux de prise en charge dans le délai des demandes d'assistance des agents | demandes d'assistance prises en charge dans le délai de leur priorité / demandes d'assistance reçues × 100 | outil de suivi des incidents de la compagnie | mensuelle | au moins 95 % | client |
| Taux d'anomalies rouvertes après correction | anomalies rouvertes dans les 30 jours suivant leur clôture / anomalies clôturées × 100 | outil de suivi des incidents de la compagnie | mensuelle | au plus 5 % | processus |

**La clause d'audit** : la compagnie, ou un tiers qu'elle mandate, peut auditer la prestation : respect des niveaux de service, sécurité des accès aux données des clients, respect des obligations de sous-traitance des données, liste et pratiques des partenaires de l'ESN ; une fois par an et après tout incident grave, avec un préavis fixé ; l'ESN donne accès aux documents, aux journaux d'accès et aux locaux de son centre de services ; la clause s'étend aux partenaires ; les constats donnent lieu à un plan d'action suivi en comité de pilotage du contrat.

(0,5 pt pour les instances et la clause d'audit ; 0,5 pt pour les trois indicateurs complets.)

**Réponses tolérées**
- Autres délais (prise en charge en 15 minutes, rétablissement en 4 heures), s'ils restent compatibles avec un départ de 7 h un samedi d'août.
- Niveaux de service identiques toute l'année sur les plages de départ, si le candidat discute l'objection de coût de la directrice administrative et financière.
- Clause de réversibilité ajoutée (restitution du paramétrage et des données à la fin du contrat), en plus des quatre points demandés.
- Autres indicateurs complets : part des pénalités dues effectivement appliquées (gouvernance) ; part des évolutions livrées à la date convenue, dont les catégories tarifaires de 2029 (processus) ; satisfaction des chefs d'escale à l'égard de l'assistance (client).
- Référence aux accords de niveau de service d'ITIL 4, si elle est appliquée au cas.

**Erreurs fréquentes**
- *Analyse juridique des clauses* (régime de responsabilité, validité des plafonds) (`JUR-T07` ; limite du programme 1.4) — on attend les modifications à obtenir, en principe.
- *Externalisation vue comme un transfert de responsabilité* (`JUR-A05` externalisation, sécurité, confidentialité, contractualisation) — la compagnie reste responsable du traitement.
- *Niveau de service confondu avec un accord interne* (ET-22 SLA et OLA confondus).
- *Analyse approfondie du RGPD (droits des personnes, bases légales, pouvoirs de l'autorité de contrôle)* (`JUR-T07`) — seul le principe de la sous-traitance est attendu ; le reste relève de l'UE 1.
- *Indicateurs mesurés par le seul rapport de l'ESN, ou incomplets* (ET-18).
- *Choix d'un autre prestataire ou procédure de choix* (`JUR-T07`) — aucune n'est à organiser.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | responsable du traitement et sous-traitant ; contrat de sous-traitance (art. 28) | `rgpd` ; F04 § 4 | en vigueur |
| Niveaux de service, pénalités | engagements mesurables, mesure par le client, pénalités incitatives | F04 § 3 | notion de cours |
| Clauses critiques ; gouvernance de la relation | responsabilité, confidentialité, audit ; trois niveaux de comités | F04 § 4 et § 5 ; F02 § 6 | notion de cours |

---

### 1.7 – Les savoir-faire des équipages (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.b` « Architecture fonctionnelle des systèmes de knowledge management » ; `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums » ; `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.6 (note du directeur de l'armement, témoignages), 1.1 (navires, effectif, connexion des navires, GMAO), 1.2 (remplacement de la GMAO) et 1.7 (gestion des connaissances).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Architecture fonctionnelle : identifier les savoir-faire critiques (équipements, détenteurs, départs), les capter, les valider, les stocker, les diffuser, les mettre à jour ; rôles (sponsor, référents techniques, contributeurs) ; priorité aux savoirs des futurs retraités | 0,5 |
| a-2 | Intégration : GED pour les documents de référence validés et versionnés, wiki pour les fiches de pannes, forum entre navires dont les réponses utiles deviennent des fiches, GMAO comme point d'entrée par équipement, identifiant d'équipement commun ; exigence à inscrire dans le remplacement de la GMAO | 0,5 |
| a-3 | Consultation à bord sans connexion : copie embarquée par navire, synchronisée à quai, contributions enregistrées hors connexion puis envoyées, date de mise à jour visible, copie papier maîtrisée des procédures critiques | 0,5 |
| b-1 | Trois leviers d'appropriation adaptés à des marins (oral et vidéo, intégration au travail et à la relève, reconnaissance des anciens, temps dédié aux arrêts techniques, conception avec les mécaniciens), chacun relié à un fait de l'annexe 1.6 | 0,5 |

**Réponse attendue**

*1.7 a) – L'architecture fonctionnelle du dispositif*

Les savoir-faire des mécaniciens sont surtout **tacites** : ils tiennent à l'expérience d'un moteur (« le bruit, l'odeur, la température »), à des carnets écrits pour leur auteur et à des appels téléphoniques. La GMAO enregistre ce qui a été fait, pas comment la panne a été comprise. Avec 8 officiers mécaniciens sur 24 qui partent d'ici 2031, dont M. FAVERGEAT en 2029, ce savoir doit être capté avant les départs. Un dispositif de gestion des connaissances n'est pas un outil : c'est un ensemble de fonctions, de rôles et d'outils (annexe 1.7).

**Les fonctions et les rôles** (0,5 pt) :

| Fonction | Contenu chez ALCYRANE Traversées |
|---|---|
| **Identifier** | cartographie des savoir-faire critiques par navire et par équipement (moteurs, groupes électrogènes, installations), avec leurs détenteurs et la date de leur départ ; priorité aux deux plus anciens transbordeurs et aux 8 futurs retraités |
| **Capter** | entretiens et courtes vidéos en salle des machines avec les anciens, avant 2029 ; reprise des carnets de M. FAVERGEAT avec lui, pour les rendre lisibles par d'autres ; courte fiche « retour de panne » à la clôture d'une intervention |
| **Valider et structurer** | un **référent technique** par type de navire (un chef mécanicien) valide les fiches ; l'atelier à terre vérifie celles qui touchent la maintenance ; classement par navire, système et équipement |
| **Stocker et diffuser** | outils ci-dessous, accessibles à bord, à l'atelier et entre les deux équipages de chaque navire |
| **Utiliser et mettre à jour** | consultation au moment de l'intervention ; revue annuelle pendant les arrêts techniques d'hiver ; retrait des procédures périmées |

Le directeur de l'armement est le **sponsor** ; un officier mécanicien proche de la retraite peut en être l'animateur ; tous les mécaniciens sont contributeurs ; la DSI fournit et maintient les outils.

**L'intégration aux outils** (0,5 pt) :
- **GED** : référentiel des documents **officiels** : procédures des moteurs et des installations validées, manuels des constructeurs, versionnés, avec une seule version en vigueur ; elle remplace les classeurs papier en partie périmés ;
- **wiki** : fiches d'expérience, rédigées et enrichies par les mécaniciens (symptômes, diagnostic, réparation, photos), chacune reliée aux documents de la GED et aux équipements de la GMAO ;
- **forum entre navires** : questions et réponses entre bords, à la place du téléphone ; une réponse utile est transformée en fiche du wiki par le référent, pour que le savoir ne reste pas dans une conversation ;
- **GMAO** : **point d'entrée** par équipement : un ordre de travail sur un groupe électrogène affiche les fiches et les procédures de cet équipement ; la clôture d'une intervention propose de compléter une fiche ; l'**identifiant de l'équipement** sert de clé commune aux quatre outils. Cette exigence est à inscrire dans le cahier des charges du remplacement de la GMAO (projet P2), qui tombe au bon moment.

**La consultation à bord sans connexion** (0,5 pt) :
- une **copie embarquée** sur chaque navire (tablette ou poste de la salle des machines) contient les documents de la GED en vigueur et les fiches du wiki utiles à ce navire et à ses navires semblables ;
- elle est **synchronisée à chaque escale à Port-Salvert**, par le wifi du port ou le réseau mobile, et dès que le réseau passe près des côtes ;
- les contributions faites en mer (fiche, photo, note vocale, question au forum) sont **enregistrées sur place** puis envoyées à la reconnexion ;
- la date de la dernière mise à jour est affichée ; les procédures critiques restent aussi disponibles sur **papier**, imprimées depuis la GED dans leur version en vigueur.

*1.7 b) – Trois leviers d'appropriation* (0,5 pt ; trois parmi les suivants)

| Levier | Fait de l'annexe 1.6 | Mise en œuvre |
|---|---|---|
| **Partir de l'oral** | « les marins se parlent, ils n'écrivent pas » | notes vocales et vidéos courtes, entretiens enregistrés, mis en forme par le référent ; pas de long formulaire |
| **Intégrer le dispositif au travail, au lieu d'ajouter « un logiciel de plus »** | méfiance envers les outils « du bureau » ; pas le temps de remplir des écrans en mer | fiches accessibles depuis l'intervention dans la GMAO et consultables sans réseau, à côté du moteur ; fiche complétée en quelques minutes ; usage du wiki lors de la relève entre les deux équipages d'un navire |
| **Reconnaître les détenteurs du savoir** | carnets « écrits pour moi » ; on appelle Roland chez lui | anciens chefs mécaniciens nommés référents, auteurs cités sur leurs fiches, temps reconnu pour transmettre avant leur départ |
| **Du temps dédié** | arrêts techniques d'hiver préparés par l'atelier | séances de capitalisation pendant les arrêts techniques, avec l'atelier |
| **Concevoir avec les marins et montrer des résultats** | « si on nous impose un logiciel de plus, il restera vide » | outil conçu avec des mécaniciens des deux équipages, essayé d'abord sur un navire ; premières fiches sur les pannes récurrentes (le groupe électrogène qui a fait perdre une demi-journée), pour montrer l'utilité |

**Réponses tolérées**
- Base de connaissances distincte du wiki, ou fiches de pannes rangées dans la GED avec un circuit de validation, si le partage et l'enrichissement restent possibles.
- Communauté de pratique des mécaniciens (réunion annuelle pendant les arrêts techniques), en plus du forum.
- IA générative de recherche dans les documents évoquée comme perspective, sous gouvernance et avec validation humaine, si elle ne remplace pas la capitalisation.
- Indicateurs du dispositif (fiches validées par équipement critique, consultations), non demandés, s'ils sont complets.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la GED ou à l'achat d'un outil* (ET-21 ; limite du programme 1.6) — le dispositif comprend des fonctions, des rôles et des leviers.
- *Connexion intermittente oubliée* (`JUR-T08` exploiter toutes les annexes) — l'outil serait inutilisable au large.
- *GMAO ignorée, ou outils juxtaposés sans lien* (`JUR-T03`) — l'équipement est la clé commune.
- *Plan de formation, tutorat contractuel ou gestion des compétences développés* (`JUR-T07` ; limite du programme 1.6) — complémentaires mais non demandés ; aucun droit du travail n'est attendu.
- *Leviers génériques (« communiquer », « former ») sans lien avec la culture des marins* (`JUR-T01` contextualiser).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Dispositif de gestion des connaissances | architecture fonctionnelle, rôles, appropriation | F06 § 2 | notion de cours |
| GED et plan de classement | documents versionnés, classement, droits | F06 § 3 | notion de cours |

---

## DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DES TRAVERSÉES, DU FRET ET DES NAVIRES (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données des traversées et des réservations | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 Les données transmises au Département | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) ; `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes | 1,5 |
| 2.3 L'analyse des retards au départ | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 3 |
| 2.4 Les données des passagers | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 1,5 |
| 2.5 Un registre partagé pour le fret des îles | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) ; `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT ; `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 2 |
| 2.6 Les données de consommation des navires | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 2,5 |
| **Dossier 2 – Organiser et exploiter les données des traversées, du fret et des navires** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, interopérabilité, API et format ouvert, chaîne de traitement, analyses descriptive et prédictive, choix d'une représentation, cycle de vie des données, principes du RGPD, registre distribué à permission et typologie des applications, IT for green, effet rebond et sobriété) environ 3,5 points (les items 2.1-1 et 2.1-4, et la moitié des items 2.2 a-1, 2.3 a-1, 2.3 c, 2.4 a, 2.5 a-1, 2.5 a-2, 2.6 b-1, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit plus de 70 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les données des traversées et des réservations (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (sept entités, quatre associations hiérarchiques, deux associations plusieurs à plusieurs dont une porteuse d'un attribut, des cardinalités minimales nulles à lire dans le texte). Aucune requête ; modèle physique seulement nommé ; ni tarif, ni paiement, ni embarquement dans le modèle.

**Annexes mobilisées** : annexe 2.1 (constats de la DSI ; règles de gestion RG1 à RG7) ; annexe 1.1 (quatre lignes, neuf navires de trois types, quatre ports, carte de résident, plateforme ÉTRAVE).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Sept entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7, sans attribut répété ; heure réelle portée par la traversée, capacités par le navire, carte de résident en attributs du client, ports en attributs de la ligne (ou entité justifiée) | 0,5 |
| 2 | Associations desservir, assurer, effectuer et porter sur, avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles de RG3 et RG5 | 0,5 |
| 3 | Associations plusieurs à plusieurs comprendre (nombre de passagers, attribut d'association) et transporter, avec leurs cardinalités | 0,5 |
| 4 | Règles de passage énoncées | 0,5 |
| 5 | Modèle logique de neuf tables : clés primaires, clés étrangères (#), tables Composition et Transport à clé composée | 0,5 |

**Réponse attendue**

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour les associations plusieurs à plusieurs) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Ligne** (<u>code_ligne</u>, port_depart, port_arrivee, duree_prevue, regime) (RG1) ;
- **Navire** (<u>code_navire</u>, nom_navire, type_navire, capacite_passagers, capacite_vehicules) (RG2) ;
- **Traversée** (<u>num_traversee</u>, date_traversee, heure_prevue, heure_reelle) (RG3) ;
- **Client** (<u>num_client</u>, nom_client, prenom_client, adresse, commune, courriel, telephone, num_carte_resident, fin_validite_carte) (RG4) ;
- **Réservation** (<u>num_reservation</u>, date_reservation, canal) (RG5) ;
- **Catégorie** (<u>code_categorie</u>, libelle_categorie, justificatif) (RG6) ;
- **Véhicule** (<u>immatriculation</u>, type_vehicule, longueur) (RG7).

Quatre choix font la qualité du modèle :
- l'**heure réelle de départ** appartient à la traversée, et non à la ligne : c'est elle qui permettra de mesurer la ponctualité de chaque départ ; les **capacités** appartiennent au navire, et non à la traversée ;
- les **ports** restent des attributs de la ligne, puisque RG1 ne leur donne que leur nom ; port_depart et port_arrivee ont des noms distincts ;
- la **carte de résident** est portée par le client, par deux attributs facultatifs : c'est ce qui permettra au guichet de vérifier qu'une réservation au tarif des résidents est faite par un titulaire d'une carte valable, ce que la table à part du progiciel ne permet pas (annexe 2.1 A) ;
- le **véhicule** est identifié par son immatriculation : il existe indépendamment des réservations et peut revenir d'une réservation à l'autre.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| desservir | Traversée **1,1** — Ligne **0,n** | une traversée se fait sur une seule ligne ; une ligne saisonnière peut n'avoir encore aucune traversée (RG3) |
| assurer | Traversée **1,1** — Navire **0,n** | une traversée est assurée par un seul navire ; un caboteur de fret ou un navire en arrêt technique peut n'en assurer aucune (RG3) |
| effectuer | Réservation **1,1** — Client **1,n** | une réservation est faite par un seul client ; un client a fait au moins une réservation (RG5) |
| porter_sur | Réservation **1,1** — Traversée **0,n** | une réservation porte sur une seule traversée (un aller-retour fait deux réservations) ; une traversée peut n'avoir encore aucune réservation (RG5) |
| comprendre (nb_passagers) | Réservation **1,n** — Catégorie **0,n** | une réservation comprend des passagers d'au moins une catégorie ; une catégorie nouvelle peut n'avoir encore aucune réservation ; le nombre de passagers dépend du couple réservation-catégorie (RG6) |
| transporter | Réservation **0,n** — Véhicule **1,n** | une réservation comprend zéro, un ou plusieurs véhicules ; un véhicule figure dans au moins une réservation, et peut-être dans plusieurs (RG7) |

L'association **comprendre** répond au premier défaut du progiciel (une seule catégorie par réservation) : une famille de deux adultes et deux enfants fait une seule réservation, avec deux lignes de composition. L'association **transporter** répond au second (un seul véhicule par réservation) : une voiture et sa caravane tiennent dans la même réservation.

**Le modèle logique** (0,5 pt pour les règles, 0,5 pt pour les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (desservir, assurer, effectuer, porter_sur), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée, la cardinalité étant 1,1 ;
3. une association dont toutes les pattes ont une cardinalité maximale n (comprendre, transporter) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; ses attributs deviennent des colonnes de cette table.

- Ligne (<u>code_ligne</u>, port_depart, port_arrivee, duree_prevue, regime)
- Navire (<u>code_navire</u>, nom_navire, type_navire, capacite_passagers, capacite_vehicules)
- Traversee (<u>num_traversee</u>, date_traversee, heure_prevue, heure_reelle, #code_ligne, #code_navire)
- Client (<u>num_client</u>, nom_client, prenom_client, adresse, commune, courriel, telephone, num_carte_resident, fin_validite_carte)
- Reservation (<u>num_reservation</u>, date_reservation, canal, #num_client, #num_traversee)
- Categorie (<u>code_categorie</u>, libelle_categorie, justificatif)
- Vehicule (<u>immatriculation</u>, type_vehicule, longueur)
- Composition (<u>#num_reservation, #code_categorie</u>, nb_passagers)
- Transport (<u>#num_reservation, #immatriculation</u>)

Les cardinalités minimales 1 (un client a au moins une réservation, une réservation comprend au moins une catégorie) ne se traduisent pas par une clé : elles se contrôlent à la saisie. Les colonnes de la carte de résident restent vides pour les clients qui n'en ont pas. Le modèle physique (types, index sur les clés étrangères, contrôle que le total des passagers et des véhicules d'une traversée ne dépasse pas les capacités du navire) se déduirait du modèle logique ; il n'est pas demandé.

**Réponses tolérées**
- Port traité en entité (Port, avec son code et son nom), reliée deux fois à la ligne (partir de, arriver à : Ligne 1,1 — Port 0,n ou 1,n), si les deux clés étrangères de la ligne portent des noms distincts ; huit entités et dix tables.
- Carte de résident traitée en entité (CarteResident, reliée au client par une association Client 0,1 — Carte 1,1), avec une justification (historique des cartes, île de résidence) ; huit entités.
- Cardinalité 1,n pour la ligne dans desservir, ou pour le navire dans assurer, si le candidat la justifie par une hypothèse explicite.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou table d'association oubliée pour comprendre ou transporter.
- *Nombre de passagers placé dans la réservation ou dans la catégorie* — il ne peut alors prendre qu'une valeur, alors qu'il dépend du couple réservation-catégorie : c'est reproduire le défaut du progiciel.
- *Heure réelle ou capacité mal placée* — heure réelle dans la ligne, capacité dans la traversée.
- *Véhicule relié à la réservation par une association un à plusieurs* — un même véhicule ne pourrait figurer que dans une seule réservation, ce qui contredit RG7.
- *Tarifs, paiements ou embarquement modélisés* (`JUR-T07`) — exclus par l'annexe 2.1 ; requêtes écrites : aucune n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |

---

### 2.2 – Les données transmises au Département (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », rôle d'une API et d'un format ouvert sans détail des échanges techniques ; `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ». Limites : interopérabilité traitée sur les plans technique et organisationnel ; aucune analyse juridique de la délégation de service public ; les demandes du Département sont des faits donnés par l'annexe.

**Annexes mobilisées** : annexe 2.2 (tableurs mensuels, trois sources et trois chiffres, trois définitions du retard, courrier du Département) ; annexe 2.3 (définition du retard changée en mai 2026, heures notées à la main) ; annexe 2.7 (interopérabilité, API, format ouvert) ; annexe 1.1 (tableurs pour les rapports au Département, caisses à bord, plateforme ÉTRAVE).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Interopérabilité définie avec ses niveaux ; apports de l'API appliqués à la demande du Département | 0,5 |
| a-2 | Apports du format ouvert ; ce que ni l'API ni le format ne règlent (sens des données, qualité, responsabilités), illustré par les trois chiffres et les trois définitions | 0,5 |
| b | Deux mesures de cohérence, dont une définition commune du retard écrite précisément (événement, heure de référence, seuil, annulations, source, propriétaire, version) | 0,5 |

**Réponse attendue**

*2.2 a) – API et format ouvert*

**L'interopérabilité** (0,5 pt avec les apports de l'API) est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle. Elle se joue à plusieurs niveaux : technique (accès), syntaxique (format), sémantique (même sens des données) et organisationnel (responsabilités, règles d'échange) (F07 § 7 ; annexe 2.7). Aujourd'hui, l'échange avec le Département n'est interopérable à aucun niveau : quatre tableurs préparés à la main en deux jours, dont la présentation a changé trois fois.

**Une interface de programmation (API)** donne au système du Département un accès programmé et documenté aux données de la compagnie. Elle lui apporterait :
- des données **au jour le jour**, interrogées à tout moment, sans ressaisie ni courriel, ce que le Département demande ;
- un **contrat d'interface** stable et versionné : chaque donnée a un nom, un type et une description, et une évolution ne casse pas l'usage du Département ;
- des **droits d'accès** limités à ce qui est prévu (des nombres par île et par mois, aucune donnée nominative) et la trace des consultations ;
- pour la compagnie, la fin des deux jours de préparation à la main et des erreurs de copie.

**Un format ouvert** (0,5 pt avec ce qu'ils ne règlent pas) a une spécification publique, utilisable sans dépendre d'un éditeur (par exemple CSV ou JSON, cités sans détail) : le fichier mensuel serait réutilisable par le portail de données ouvertes du Département et par tout lecteur, durable et indépendant des outils de la compagnie, d'ÉTRAVE comme de ses successeurs.

**Ce qu'ils ne règlent pas** : l'API et le format ouvert transportent les données, ils ne leur donnent pas un sens commun. Transmis par une API, les trois chiffres de juillet 2026 (110 000, 118 000 et 125 000 passagers) resteraient trois chiffres, et la ponctualité resterait de 75 %, 82 % ou 85 % selon la définition. Il faut aussi :
- l'interopérabilité **sémantique** : une définition écrite de chaque donnée, que le Département demande lui-même ;
- la **qualité** à la source : une API qui diffuse des heures notées à la main diffuse leurs erreurs plus vite ;
- l'interopérabilité **organisationnelle** : qui publie, qui valide avant diffusion, comment une donnée corrigée est signalée, qui répond au Département ;
- une vérification : « ÉTRAVE dispose d'API » ne veut pas dire qu'elle expose ces données-là, agrégées et sans nom ; l'API attendue par le Département est à spécifier.

*2.2 b) – Deux mesures de cohérence*

**1. Une définition commune du retard** (0,5 pt avec la seconde mesure), écrite, validée par les directions de l'exploitation et de l'armement, datée et transmise au Département :

> Un départ est en retard lorsque l'heure de largage des amarres, enregistrée automatiquement par un système, et non notée à la main, est postérieure de plus de 10 minutes à l'heure de départ publiée dans l'horaire en vigueur. Les départs annulés ne sont ni à l'heure ni en retard : ils sont comptés à part, avec leur cause. Le taux de ponctualité rapporte les départs à l'heure aux départs programmés non annulés. Toute modification de la définition donne une nouvelle version, et les séries passées sont recalculées.

Elle tranche les trois points qui divisent aujourd'hui les directions : l'événement (largage des amarres, et non fermeture de la rampe), le seuil (10 minutes, celui de l'exploitation depuis mai 2026) et la source (heure enregistrée, et non recopiée). Elle traite aussi les annulations, absentes de tout calcul.

**2. Une source de référence par donnée, et un rapprochement des sources**, parmi les formulations possibles :
- la fréquentation est celle des **passagers embarqués, à la date du voyage**, un aller-retour comptant pour deux passages ; le progiciel reste la source des ventes, et non de la fréquentation ; les billets vendus à bord sont intégrés le jour même, et non ressaisis le lendemain ;
- un **rapprochement mensuel** automatique des ventes, des embarquements et des ventes à bord, avec un seuil d'écart au-delà duquel la direction de l'exploitation, propriétaire de la donnée, explique l'écart avant diffusion ;
- une **fiche de définition** pour chaque donnée transmise (ce qui est compté, unité, période, source, propriétaire), que le Département a demandée.

Un indicateur peut suivre la ponctualité ainsi définie (valorisé, non exigé) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de ponctualité au départ par ligne | départs partis au plus 10 minutes après l'heure prévue publiée (heure de largage des amarres enregistrée automatiquement) / départs programmés non annulés × 100, les départs annulés étant suivis à part | heures de départ enregistrées par la plateforme ou par le navire, horaires publiés | quotidienne pour l'API du Département, mensuelle pour le comité de direction | au moins 90 % sur chaque ligne en 2029, contre 75 % sur Port-Salvert – Quérel en juillet 2026 | client |

**Réponses tolérées**
- Autre seuil ou autre événement de référence (fermeture de la rampe), si la définition est unique, écrite, partagée par les directions et transmise au Département, et si elle traite les annulations.
- Seconde mesure différente (propriétaire de chaque donnée transmise, contrôles de cohérence avant diffusion, catalogue des données échangées), si elle est reliée aux écarts de l'annexe 2.2.
- XML cité comme format ouvert ; données ouvertes évoquées comme une réutilisation par des tiers.

**Erreurs fréquentes**
- *Interopérabilité seulement technique* (`ET-36`) — « il suffit d'une API » : les trois chiffres resteraient trois chiffres.
- *Détail technique des échanges* (`JUR-T07`) — méthodes d'appel, authentification, structure des messages : non demandés.
- *Définition du retard vague* — « un départ en retard est un départ qui ne part pas à l'heure » : sans événement, seuil, source ni traitement des annulations, elle ne règle rien.
- *Obligation légale prêtée à la demande du Département* — l'annexe décrit une demande ; aucune analyse de la délégation de service public n'est attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité (niveaux technique, syntaxique, sémantique, organisationnel), API, format ouvert | définitions | F07 § 7 ; annexe 2.7 | notion de cours |
| Indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.3 – L'analyse des retards au départ (3 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model » ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun développement d'algorithme, aucun outil décisionnel à choisir ; lecture critique des biais, reliée au plan « Cap 2031 ».

**Annexes mobilisées** : annexe 2.3 (départs et retards par ligne, par période et par cause ; durée d'embarquement ; samedis ; production des chiffres et limites ; affirmation de M. LOUVERGNE et proposition de Mme FOURCAILLE) ; annexe 2.6 (retard rattrapé en mer) ; annexe 2.7 (chaîne de traitement, analyses) ; annexe 1.1 (16 000 départs, objectifs du plan).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement définie ; collecte et nettoyage, chacun avec une limite de l'annexe 2.3 E (heure notée à la main, heures manquantes comptées à l'heure) | 0,5 |
| a-2 | Structuration, analyse et restitution, chacune avec une limite (définition changée en mai 2026, annulations absentes, affluence à quai non mesurée, présentation annuelle sans commentaire) | 0,5 |
| b-1 | Trois constats argumentés, appuyés sur des parts lues dans l'annexe, avec leur portée | 0,5 |
| b-2 | Affirmation appréciée : vraie l'hiver, fausse sur l'année ; causes maîtrisables ; biais de la mesure | 0,5 |
| c | Analyses descriptive et prédictive distinguées ; apports de la prévision des samedis d'été et conditions | 0,5 |
| d | Représentation choisie et justifiée ; diagnostic en cinq lignes au plus | 0,5 |

**Réponse attendue**

La question est dense pour 3 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – La chaîne de traitement des retards*

**La chaîne de traitement des données** (0,5 pt avec la collecte et le nettoyage) est la suite des étapes par lesquelles des données brutes deviennent une information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Une donnée mal collectée ou mal définie ne se rattrape pas à l'analyse. Pour les retards :

| Étape | Ce que fera la chaîne | Limite traitée |
|---|---|---|
| **Collecte** | heure de largage des amarres enregistrée automatiquement (par un système à bord ou par l'équipage sur un terminal, au moment même), cause choisie dans une liste à la passerelle, nombre de véhicules embarqués relié au départ | heure notée à la main dans le journal de bord, recopiée chaque semaine, arrondie aux cinq minutes |
| **Nettoyage** | contrôles à l'entrée : heure manquante signalée comme « inconnue », et non comptée à l'heure ; heure réelle incohérente (avant l'heure prévue de plus d'une minute, ou très tardive) vérifiée ; cause obligatoire ; journal des corrections | environ 5 % des départs sans heure réelle, comptés à l'heure ; 10 % de causes non renseignées |
| **Structuration** | définition écrite et datée du retard (question 2.2) ; recalcul de janvier à avril 2026 au seuil de 10 minutes ; départs annulés enregistrés comme des événements, avec leur cause ; chaque départ rattaché à sa ligne, sa date, son jour, sa période et son nombre de véhicules | définition changée en mai 2026 sans recalcul ; environ 300 départs annulés absents des tableaux |
| **Analyse** | taux de retard par ligne, période, jour, cause et tranche de véhicules ; mesure de l'affluence à quai (heure d'arrivée et nombre de véhicules à l'entrée du terre-plein) pour relier retards et affluence | l'affluence à quai n'est pas mesurée : on ne sait pas si l'embarquement est lent ou si les véhicules arrivent tard |
| **Restitution et décision** | tableau de bord mensuel de la ponctualité, saisonnier, commenté, annoté des ruptures de définition, présenté au comité de direction et transmis au Département | tableaux présentés une fois par an, sans commentaire : ils laissent place aux affirmations |

**Conclusion** (0,5 pt avec la structuration, l'analyse et la restitution) : les tableaux de 2026 sous-estiment les retards (heures manquantes comptées à l'heure, seuil de 15 minutes jusqu'en avril) et ignorent les annulations, qui dégradent le service sans entrer dans le taux ; ils ne permettent pas d'en expliquer la première cause. La chaîne doit être corrigée à la source, une fois pour toutes, plutôt que dans le tableur de l'assistante ; la direction de l'exploitation en est propriétaire, avec l'armement pour les heures et les causes.

*2.3 b) – Trois constats et l'affirmation de M. LOUVERGNE*

**Trois constats** parmi les suivants (0,5 pt : le fait chiffré, son interprétation et sa portée) :
1. **Les retards se concentrent sur une ligne et une saison.** 15 % des départs sont partis en retard en 2026, mais 25 % sur Port-Salvert – Quérel, qui fait près des deux tiers des retards (1 500 sur 2 400), contre 5 % entre Quérel et Sablonne, ligne des seules vedettes. L'été, 22,5 % des départs partent en retard : trois retards sur quatre (1 800 sur 2 400). La ponctualité, que le plan veut mesurer pour le renouvellement de 2031, se joue sur la ligne principale en été.
2. **La première cause est l'embarquement des véhicules, et elle est prévisible.** Elle explique environ 45 % des retards de l'année et 55 % des retards de l'été. Au-delà de 120 véhicules, l'embarquement dure 55 minutes pour 40 prévues : un départ très chargé part presque mécaniquement en retard d'un quart d'heure. Les samedis font 40 % des retards de l'été pour 15 % de ses départs : les jours de grande affluence sont connus à l'avance. La ligne sans véhicules (Quérel – Sablonne) est la plus ponctuelle.
3. **Les chiffres sous-estiment les retards et leur lecture est fragile.** Les départs sans heure réelle (environ 5 %) sont comptés à l'heure ; janvier à avril sont comptés au seuil de 15 minutes ; 10 % des causes ne sont pas renseignées, et la cause est choisie par le seul capitaine. Les vrais taux de retard sont plus élevés, surtout de janvier à avril ; et les 300 annulations, dont 240 l'hiver pour la météo, échappent à toute mesure de la qualité du service.
4. **Les retards ont un coût caché** : un départ en retard de 15 minutes, rattrapé en partie en mer, consomme environ 20 % de carburant de plus (annexe 2.6) ; la ponctualité et l'objectif de − 15 % de carburant sont liés.

**L'affirmation de M. LOUVERGNE** (0,5 pt) n'est vraie qu'en partie :
- elle est fondée **l'hiver** : la météo et la marée expliquent 60 % des retards d'hiver, et 240 des 300 annulations, absentes du tableau, sont dues à la météo l'hiver ; avec le seuil de 15 minutes de janvier à avril, le poids de l'hiver est même sous-estimé ;
- elle est fausse **sur l'année** : la météo n'explique qu'environ 20 % des retards (environ 500 sur 2 400), et seulement 10 % l'été, quand se produisent les trois quarts des retards ; l'embarquement des véhicules pèse plus du double ;
- « on n'y peut rien » est faux : l'embarquement, les correspondances (environ 15 %) et une partie des avaries relèvent de l'organisation de la compagnie (équipes à quai, ouverture plus tôt de l'embarquement, horaires coordonnés avec les trains et les cars, maintenance) ; même la météo s'anticipe en partie (horaires adaptés aux marées, information des passagers) ;
- la mesure elle-même porte un **biais** : la cause est choisie par le capitaine, qui relève de l'armement, dans une liste où une seule cause est possible ; un retard dû à un embarquement lent un jour de vent peut être classé en météo. C'est un biais de confirmation possible, que la saisie de plusieurs causes et le croisement avec le nombre de véhicules permettraient de contrôler (`ET-26`).

Conclusion : la météo explique l'hiver et les annulations ; l'été, les retards viennent surtout de l'embarquement des véhicules les jours de forte affluence, sur lequel la compagnie peut agir.

*2.3 c) – Analyse descriptive et prévision de l'affluence*

**L'analyse descriptive** dit ce qui s'est passé : nombres, parts, évolutions ; les tableaux de l'annexe 2.3 en relèvent. **L'analyse prédictive** estime ce qui se passera, à partir de l'historique et de facteurs explicatifs, avec une marge d'erreur (F08 § 2 ; annexe 2.7) : ici, le nombre de véhicules et de passagers attendus à chaque départ d'un samedi d'été, quelques jours à l'avance, à partir des réservations déjà enregistrées, du calendrier des vacances et des prévisions météo. L'une s'appuie sur l'autre : la prévision apprend sur l'historique, et en hérite les défauts.

**Apports** (0,5 pt avec les conditions), parmi : passer d'un renfort « au jugé » à un renfort décidé à l'avance, départ par départ (agents à quai, ouverture plus tôt de l'embarquement au-delà de 120 véhicules attendus) ; prévenir les passagers d'arriver plus tôt ; répartir les véhicules entre deux départs rapprochés ; vérifier ensuite l'effet des renforts sur les retards des samedis.

**Conditions**, parmi :
- des **données fiables** : heures de départ enregistrées automatiquement, définition stable du retard (l'historique comparable ne commence qu'en mai 2026), annulations enregistrées ;
- **mesurer l'affluence à quai**, qui manque aujourd'hui : sans les arrivées de véhicules, on ne peut ni apprendre ni vérifier la prévision ;
- des **réservations à jour** : avec le transfert de nuit du site, les réservations de la veille au soir manquent ; les réservations de dernière minute et les passagers sans réservation doivent être estimés ;
- un **historique suffisant**, sur plusieurs saisons, et des données externes datées (calendrier des vacances, prévisions météo) ;
- **mesurer l'erreur** de prévision chaque samedi, en comparant prévu et réel, et garder une décision humaine : la directrice de l'exploitation et les chefs d'escale décident du renfort ;
- s'en tenir à des **données agrégées** (nombres de véhicules et de passagers par départ) : aucune donnée personnelle n'est nécessaire (minimisation, annexe 2.7).

Une méthode simple (moyenne des samedis comparables, corrigée des réservations) peut suffire au départ ; le choix d'un outil n'est pas demandé.

*2.3 d) – La représentation et le diagnostic*

**La représentation** (0,5 pt avec le diagnostic) : des **barres empilées à 100 %**, une barre par période (hiver, intersaison, été), découpée par cause, avec des couleurs distinctes et une légende, et le nombre de retards de chaque période écrit au-dessus de la barre (400, 200, 1 800). Elles montrent d'un coup d'œil que la météo domine l'hiver et l'embarquement l'été, et l'étiquette rappelle que l'été pèse quatre fois plus que l'hiver. À éviter : un secteur par période, de la 3D, des parts sans le volume.

**Le diagnostic** (cinq lignes au plus) :

<!-- note -->
En 2026, 15 % des départs sont partis en retard, 25 % sur Port-Salvert – Quérel, trois retards sur quatre en été. La météo explique l'hiver, mais environ 20 % des retards de l'année ; la première cause, environ 45 %, est l'embarquement des véhicules : 55 minutes pour 40 prévues au-delà de 120 véhicules. Les samedis font 40 % des retards de l'été. Ces retards sont prévisibles : mieux mesurer et renforcer le quai ces jours-là.
<!-- /note -->

**Réponses tolérées**
- Autres étapes (stockage distinct de la structuration, décision en étape propre), si chacune porte une limite de l'annexe.
- Constats différents (correspondances, avaries, part des causes non renseignées), s'ils sont chiffrés et interprétés ; ordres de grandeur arrondis (« un quart », « deux tiers »).
- Appréciation plus ou moins sévère de l'affirmation, si elle distingue l'hiver et l'été et s'appuie sur les parts de l'annexe.
- Barres empilées en nombre de retards par période, ou barres groupées par cause et par période, si le choix est justifié.
- Analyse exploratoire évoquée (recherche des départs les plus exposés), si elle reste distinguée de la prévision.

**Erreurs fréquentes**
- *Chiffres lus sans leurs limites* (`JUR-D06`) — taux de 2026 pris tels quels, sans les heures manquantes comptées à l'heure ni le seuil de 15 minutes jusqu'en avril.
- *Corrélation présentée comme causalité, ou affirmation acceptée sans examen* (`ET-26`) — « la météo est la cause » sans regarder la saison ni le biais de déclaration.
- *Parts d'une période additionnées comme des parts de l'année* — les 60 % de météo de l'hiver ne valent pas pour l'année.
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'un logiciel de tableaux de bord ».
- *Calcul statistique ou algorithme* (`JUR-T07`) — modèle à construire, variables à programmer : hors attente.
- *Processus d'embarquement redessiné en détail* (`JUR-T07`) — la question demande un diagnostic, non la refonte de l'embarquement.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement et chaîne décisionnelle (collecte, nettoyage, structuration, analyse, restitution) | définitions et méthode | F08 § 1 | notion de cours |
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 | notion de cours |
| Choix d'une représentation, corrélation et causalité, biais de confirmation | méthode | F08 § 5 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : minimisation, en principe | principe donné en annexe 2.7 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.4 – Les données des passagers (1,5 point)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression » ; `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », le délégué à la protection des données et la monétisation abordée de façon critique. Limites : RGPD en principe, sans bases légales, droits des personnes ni qualification des parties (UE 1) ; aucun calcul de valeur ; aucun droit maritime.

**Annexes mobilisées** : annexe 2.4 (données collectées, durées, copies, usages, demandes de l'office de tourisme et de VENDRALIS Audiences, comité de direction) ; annexe 2.7 (cycle de vie, principes du RGPD) ; annexe 1.1 (recettes passagers de 46 M€, habitants des îles, carte de résident, plan « Cap 2031 »).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a | Cycle de vie décrit étape par étape avec les faits de l'annexe 2.4 ; deux défaillances relevées et expliquées | 0,5 |
| b-1 | Demande de l'office de tourisme appréciée (finalité, minimisation, intérêt du partenariat) ; réponse : statistiques agrégées, pas de fichier nominatif | 0,5 |
| b-2 | Offre de VENDRALIS Audiences appréciée (finalité incompatible, confiance des clients et des habitants, valeur d'usage contre 80 k€) ; refus motivé | 0,5 |

**Réponse attendue**

*2.4 a) – Le cycle de vie des données des passagers*

**Le cycle de vie des données** (0,5 pt avec les défaillances) va de leur création à leur suppression : création, stockage, usage, archivage, suppression ; à chaque donnée correspondent une durée d'utilité, une durée de conservation et un sort final (F07 § 8.4 ; annexe 2.7). Pour les passagers :

| Étape | Chez ALCYRANE Traversées |
|---|---|
| Création | à la réservation (identité, coordonnées, commune, catégories, immatriculations), à la demande de carte de résident (justificatif de domicile), à l'embarquement (liste des passagers à bord) |
| Stockage | progiciel, copie du site de réservation, tableurs des quatre ports copiés sur des clés USB, justificatifs papier dans les guichets et numérisés depuis 2019, listes imprimées dans des cartons au siège |
| Usage | vente, embarquement, rapports au Département (sans nom), lettre d'information de la direction commerciale depuis 2024 |
| Archivage | aucun : les listes de 2009 ne sont pas archivées, elles sont seulement gardées |
| Suppression | aucune, depuis 2009 |

**Deux défaillances** parmi :
- **aucune durée de conservation, aucune suppression** : environ 400 000 clients depuis 2009, dont des clients qui ne voyagent plus depuis dix ans et des habitants partis des îles ; c'est contraire à la conservation limitée (annexe 2.7), cela accroît le volume exposé en cas de perte, et cela fausse les données utiles (cartes de résident d'habitants partis, coordonnées périmées) ;
- **des copies non maîtrisées** : tableurs des ports, clés USB, copie du site ; aucune suppression ne peut être garantie partout, les versions divergent, et une clé perdue expose les données ;
- **des données conservées au-delà du besoin** : justificatifs de domicile gardés après la délivrance de la carte, listes de passagers gardées depuis 2009 sans usage défini ;
- **un usage nouveau sans examen** : la lettre d'information envoyée à tous les clients depuis 2024 utilise les coordonnées pour une finalité autre que le voyage.

Le remède tient en une règle de gestion des données : pour chaque catégorie de données, une finalité, une durée de conservation fixée par la compagnie avec la déléguée à la protection des données, un propriétaire et une purge programmée ; un seul lieu de stockage, sans copies locales. La reprise des données dans ÉTRAVE est l'occasion de ne pas reprendre ce qui n'a plus d'utilité.

*2.4 b) – Les deux demandes*

**La demande de l'office de tourisme** (0,5 pt) a un intérêt réel : un partenaire de l'île, qui peut aider à remplir les navires hors saison (deuxième objectif du plan). Mais les clients ont donné leurs coordonnées pour voyager, non pour recevoir des courriels d'un tiers ; transmettre noms, adresses, courriels et dates de séjour irait au-delà de la finalité de la collecte et au-delà de ce qui est nécessaire au besoin exprimé (minimisation, annexe 2.7). Ce besoin, « mieux connaître nos visiteurs », se satisfait de **statistiques agrégées** : nombre de visiteurs par commune ou par département d'origine, par mois, sans aucun nom. Réponse : accepter de fournir ces statistiques ; pour le questionnaire, le diffuser à ses propres clients, en leur proposant de le remplir s'ils le souhaitent, ou ne transmettre que les coordonnées des clients qui l'auraient expressément accepté, après avis de la déléguée à la protection des données.

**L'offre de VENDRALIS Audiences** (0,5 pt) doit être refusée :
- la **finalité** est sans rapport avec le voyage : revendre à des loueurs, des concessionnaires et des assureurs l'historique des voyages et les véhicules des clients est un usage incompatible avec ce que les clients pouvaient attendre ; la déléguée à la protection des données le rappelle ;
- la **confiance** : beaucoup d'habitants des îles, qui n'ont pas d'autre moyen de rejoindre le continent, sont dans ce fichier ; un délégataire du service public qui vend leurs données s'exposerait à un écho dans la presse et à une perte de confiance du Département avant le renouvellement de 2031 ;
- la **valeur** : 80 k€, c'est moins de deux millièmes des 46 M€ de recettes passagers ; la valeur de ces données est dans leur usage par la compagnie (connaître ses clients, remplir les navires hors saison, mesurer la qualité du service), et une fois vendues, elles échappent à tout contrôle et sont revendues par segments ; un fichier de dix-huit ans, jamais nettoyé, vaut d'ailleurs moins qu'il n'y paraît (F07 § 8.6) ;
- l'argument de M. SAMBREVAL (« de l'argent facile ») ignore ces risques : la monétisation doit s'apprécier de façon critique (programme).

Conclusion : refuser la vente ; valoriser les données en interne, après les avoir nettoyées et dotées de durées de conservation.

**Réponses tolérées**
- Cycle de vie présenté en sept étapes (collecte, stockage, traitement, partage, archivage, destruction…), s'il est appliqué aux faits.
- Défaillances différentes (justificatifs papier dans les guichets, absence de propriétaire des données), si elles sont tirées de l'annexe.
- Refus pur et simple de la demande de l'office de tourisme, s'il est motivé et s'il propose une autre forme d'aide.
- Mention du registre des traitements ou de la protection des données dès la conception, en principe.

**Erreurs fréquentes**
- *Stockage et archivage confondus* — les cartons de listes de 2009 ne sont pas un archivage : rien ne fixe leur durée ni leur sort final.
- *Analyse juridique du RGPD* (`JUR-T07`) — bases légales, droits des personnes, sanctions : non attendus ; la question porte sur les principes et sur la décision.
- *Monétisation acceptée sans regard critique* — « 80 k€ sont toujours bons à prendre ».
- *Valeur des données calculée* — aucun calcul de valeur n'est demandé.
- *Délégué à la protection des données présenté comme responsable du traitement* (`ET-29`) — il conseille et contrôle ; la compagnie décide.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données, durées de conservation, purge | définitions | F07 § 8.4 | notion de cours |
| Valeur et monétisation des données (approche critique) | méthode | F07 § 8.6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : finalités déterminées, traitement ultérieur compatible, minimisation, conservation limitée, sécurité, délégué à la protection des données, en principe | principe donné en annexe 2.7 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.5 – Un registre partagé pour le fret des îles (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » ; `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT » ; `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain », avec l'alternative centralisée et les effets énergétiques. Limites : ni développement ni contrat intelligent ; aucun jeton ni cryptoactif ; aucun traitement comptable ou fiscal.

**Annexes mobilisées** : annexe 2.5 (fret, litiges, proposition du port, coûts, adhésion des acteurs) ; annexe 2.7 (ISO 22739) ; annexe 1.1 (140 000 tonnes de fret, deux caboteurs, chiffre d'affaires du fret de 9 M€).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Registre distribué à permission expliqué (registre répliqué entre nœuds identifiés, signatures, consensus, blocs chaînés, droits de lecture), distingué d'une base de données partagée | 0,5 |
| a-2 | Proposition située dans la typologie : traçabilité des envois et certification de la livraison, horodatée ; ni finance décentralisée ni jeton non fongible | 0,5 |
| b-1 | Valeur ajoutée, coûts et limites appréciés à partir de l'annexe 2.5 (litiges, 280 k€ contre 120 k€, adhésion, concurrence, données saisies, gouvernance, énergie), face à la base partagée | 0,5 |
| b-2 | Recommandation motivée, assortie de conditions | 0,5 |

**Réponse attendue**

*2.5 a) – Fonctionnement et typologie*

**Un registre distribué** (0,5 pt) est un registre d'opérations répliqué entre plusieurs participants (nœuds), mis à jour selon une règle de **consensus**, sans administrateur central unique ; dans une chaîne de blocs, les opérations sont regroupées en blocs chaînés par des empreintes, si bien que toute modification d'une inscription passée se voit (inaltérabilité pratique, et non absolue). Chaque participant signe ses inscriptions avec sa clé privée. Un registre **à permission** n'admet que des participants identifiés, ici les membres du groupement : seuls le port, la compagnie et deux transporteurs tiendraient un nœud et valideraient les inscriptions, les autres acteurs inscrivant ou consultant selon leurs droits. Le consensus entre quelques nœuds identifiés est économe en énergie, à la différence de la preuve de travail des chaînes publiques (F11 § 1 ; vocabulaire de l'ISO 22739:2024, annexe 2.7). Ce n'est pas une base de données partagée : dans la base hébergée par le port, le port administre les données et peut techniquement les modifier, même si un journal en garde la trace (`ET-08`).

**Dans la typologie** (0,5 pt), la proposition relève :
- de la **traçabilité** : suivre chaque envoi, de la prise en charge à la livraison, entre quatre types d'acteurs qui tiennent aujourd'hui chacun leurs documents ;
- et de la **certification** : une preuve horodatée, signée et non modifiable de chaque étape, en particulier de la livraison, au cœur des 450 livraisons contestées.

Elle ne relève ni de la finance décentralisée ni des jetons non fongibles : aucun actif numérique n'est créé ni échangé.

*2.5 b) – Valeur ajoutée, coûts, limites et recommandation*

**Valeur ajoutée, coûts et limites** (0,5 pt) :

| Critère | Registre distribué à permission | Base partagée hébergée par le port |
|---|---|---|
| Valeur ajoutée | une version unique et partagée de chaque envoi ; bordereaux papier supprimés ; preuve de livraison qu'aucun acteur seul ne peut modifier, utile contre les 900 litiges (1,5 % des envois), les 200 k€ de dédommagements et les deux heures de recherche par litige | les mêmes apports de suivi et de dématérialisation ; la preuve repose sur la confiance dans le port et sur son journal des modifications |
| Coûts pour la compagnie | 280 k€ sur cinq ans | 120 k€ sur cinq ans |
| Coûts pour les autres | 3 k€ par an et par transporteur : un frein pour les petits | 1 k€ par an et par transporteur |
| Confiance entre acteurs | utile si les acteurs ne se font pas confiance et refusent un tiers | le port est déjà l'arbitre accepté des litiges sur le terre-plein (« nous lui faisons confiance ») |
| Adhésion | 8 transporteurs favorables sur 25 ; les trois plus grands (environ 60 % des tonnes) hésitent ; un registre partiel ne trace qu'une partie des envois | même enjeu, mais coût d'entrée plus faible et droits par profil plus simples à expliquer |
| Confidentialité | les nœuds voient les inscriptions ; cloisonner les volumes et les clients de chaque transporteur complique le dispositif | droits par profil : chaque transporteur ne voit que ses envois |

Limites communes, que le registre ne lève pas :
- **la donnée saisie n'est pas garantie** (problème de l'« oracle ») : le registre prouve qu'une étape a été inscrite, non que la palette était là ou intacte ; les dépôts de nuit, sans agent du port, restent invérifiables ; c'est la photo, le scan et la confirmation du commerçant qui feront la preuve ;
- **la gouvernance du groupement** : qui admet un participant, qui paie, qui fait évoluer les règles, qui arbitre ;
- **les données personnelles** (chauffeurs, commerçants) ne doivent pas être inscrites en clair dans un registre inaltérable, puisqu'elles ont une durée de conservation limitée ;
- **l'intégration** avec les outils de chaque acteur et l'appropriation par des commerçants équipés d'un téléphone.

**Recommandation** (0,5 pt) : retenir la **base de données partagée hébergée par le port**. Les critères qui justifieraient un registre distribué ne sont pas réunis : les acteurs reconnaissent un tiers de confiance, le port ; l'adhésion est incertaine ; le registre coûte plus du double sur cinq ans et pèse sur les petits transporteurs. Conditions :
- une convention entre les participants : droits par profil (chaque transporteur ne voit que ses envois), journal des modifications non modifiable et consultable par les parties, horodatage de chaque étape, export des données et réversibilité si la compagnie en sort ;
- à chaque étape, un scan et une photo ; à la livraison, une confirmation du commerçant sur son téléphone ; pour les dépôts de nuit, une zone de dépôt équipée d'un scan ;
- un démarrage avec les transporteurs volontaires et les commerçants, puis un suivi des litiges (900 en 2026) pour vérifier le gain ;
- réexaminer le registre distribué si la confiance dans le port faiblissait ou si d'autres ports, sans tiers commun, rejoignaient le dispositif.

**Réponses tolérées**
- Recommandation d'un essai limité du registre (une ligne, les transporteurs volontaires), si le candidat traite l'adhésion, le coût et l'existence d'un tiers de confiance, et fixe un critère de décision.
- Proposition classée en traçabilité seulement, si la preuve de livraison est expliquée.
- Consensus nommé (tolérance aux pannes byzantines, preuve d'autorité) ou non, si son économie d'énergie est expliquée.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (`ET-08`) — ou présentée comme garante de la vérité des données saisies.
- *Opportunités sans risques* (`ET-19`) — « transparence et confiance » sans l'adhésion des transporteurs, la concurrence entre eux ni le coût.
- *Développement, contrat intelligent ou jeton décrit* (`JUR-T07`) — hors attente.
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* (`ET-01`) — c'est un vocabulaire.
- *Énergie oubliée ou exagérée* — un registre à permission n'utilise pas la preuve de travail.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués : fonctionnement, typologie, grille d'opportunité, limites (oracle, gouvernance, énergie, données personnelles) | définitions et méthode | F11 § 1 et 2 | notion de cours |
| ISO 22739:2024, vocabulaire des chaînes de blocs et des registres distribués | termes du domaine | `iso_22739_2024` / F11 § 3.4 | en vigueur (2e édition, 2024) |
| Règlement (UE) 2016/679 (RGPD) : conservation limitée, en principe | principe donné en annexe 2.7 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.6 – Les données de consommation des navires (2,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ».
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude ADEME-Arcep, aucun cadre de durabilité appliqué à la compagnie ; la sécurité des capteurs et des navires connectés n'est pas l'objet de la question.

**Annexes mobilisées** : annexe 2.6 (capteurs, consommations, écarts entre capitaines, idée de tableau de bord, données envoyées et stockées, crainte d'effet rebond) ; annexe 2.3 (retards au départ) ; annexe 2.7 (numérique responsable, effet rebond, sobriété) ; annexe 1.1 (carburant de 15 M€, objectif de − 15 % par traversée d'ici 2031, connexion intermittente au large).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux usages des données de consommation (passerelle, armement), chacun relié à un fait de l'annexe 2.6 | 0,5 |
| a-2 | Troisième usage (comité de direction) ; lien avec la chaîne de valeur des données et avec les retards | 0,5 |
| a-3 | Restitution visuelle destinée aux capitaines, simple, comparée à une référence, non punitive | 0,5 |
| b-1 | Dispositif situé comme « IT for green » : gains attendus ; effet rebond possible, appliqué au cas | 0,5 |
| b-2 | Empreinte propre des données (fréquence, volume, réseau, stockage sans durée) et deux mesures pour la limiter, sobriété distinguée de la seule économie d'énergie | 0,5 |

**Réponse attendue**

*2.6 a) – Trois usages et la restitution pour les capitaines*

Les données des capteurs n'ont de valeur que si elles passent par toute la chaîne : collecte, mise en qualité, analyse, restitution, puis décision et action (F08 § 1). Pendant l'essai, la chaîne s'est arrêtée à la collecte : personne n'a consulté les mesures, et aucun capitaine ne connaît sa consommation. Les annexes montrent pourtant des leviers à la hauteur de l'objectif de − 15 % : − 25 % en passant de 14 à 12 nœuds, pour environ 8 minutes de traversée en plus ; un écart d'un tiers entre capitaines (de 300 à 400 litres) ; + 20 % quand un retard est rattrapé en partie en mer.

**Trois usages**, de la passerelle au comité de direction (0,5 pt pour deux usages, 0,5 pt pour le troisième et les liens) :

| Niveau | Usage | Décision éclairée |
|---|---|---|
| **Passerelle** (capitaine, en direct) | consommation instantanée et vitesse la plus économe compatible avec l'horaire | adapter la vitesse pendant la traversée, éviter les accélérations inutiles |
| **Armement** (après chaque traversée, chaque semaine) | consommation par traversée, comparée à une référence de la ligne et corrigée de la charge et de la météo ; comparaison des pratiques entre équipages ; dérive de consommation d'un navire dans le temps | partage des bonnes pratiques entre capitaines, formation à l'éco-navigation, alerte de maintenance quand un navire consomme plus à conditions égales |
| **Comité de direction** (chaque mois) | trajectoire de la consommation par traversée vers l'objectif de − 15 %, par ligne et par navire ; part de la surconsommation due aux retards rattrapés | horaires et vitesses commerciales qui laissent une marge à la vitesse économe ; lien avec la ponctualité : réduire les retards d'embarquement (question 2.3) réduit aussi la consommation |

Ces usages relient deux objectifs du plan, la ponctualité et le carburant, qui sont aujourd'hui suivis par deux directions différentes : c'est l'intérêt d'une exploitation transversale des données.

**La restitution pour les capitaines** (0,5 pt) doit être lisible d'un coup d'œil, en mer, et utile à la conduite du navire :
- à la passerelle, une **jauge** de la consommation instantanée, avec une zone verte autour de la vitesse économe et l'heure d'arrivée prévue à cette vitesse : le capitaine voit s'il peut ralentir sans retard ;
- après chaque traversée, une **barre** de la consommation de la traversée face à la référence de la ligne, corrigée de la charge et de la mer ; chaque semaine, une courbe de ses traversées ;
- une comparaison entre équipages présentée pour progresser ensemble, sans classement nominatif affiché, pour éviter le rejet par les marins ; peu d'informations, sans saisie demandée à l'équipage.

Deux indicateurs peuvent suivre le dispositif (valorisé, non exigé) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Consommation moyenne par traversée, par ligne et par navire | litres de carburant mesurés par les capteurs / traversées assurées, comparés à la consommation de référence de la ligne (mer calme, charge moyenne) | capteurs de débit de carburant, moyennes calculées à bord par traversée | après chaque traversée pour le capitaine ; mensuelle pour l'armement et le comité de direction | − 15 % par traversée d'ici 2031 par rapport à 2027 (par exemple de 400 à 340 litres sur Port-Salvert – Quérel) | environnement |
| Part des traversées conduites à la vitesse économe | traversées dont la vitesse moyenne n'a pas dépassé la vitesse économe compatible avec l'horaire / traversées assurées × 100 | capteurs (vitesse, débit) et horaires publiés | hebdomadaire, par équipage | au moins 80 % des traversées en 2029 | processus |

*2.6 b) – Un levier de transition numérique responsable*

**Les gains attendus** (0,5 pt avec l'effet rebond) : le dispositif relève de l'« IT for green », l'usage du numérique pour réduire l'empreinte d'une activité, à distinguer du « Green IT », qui réduit l'empreinte du numérique lui-même (F14 § 3 ; annexe 2.7). Le carburant est le premier poste d'impact de la compagnie (15 M€ en 2026) ; quelques pour cent de consommation en moins pèsent bien plus que l'empreinte des capteurs et des serveurs. Les leviers mis en évidence (vitesse, conduite, retards) peuvent contribuer à une part importante de l'objectif de − 15 %.

**L'effet rebond** : un gain d'efficacité peut accroître l'usage total (annexe 2.7). Ici, la crainte de la cheffe mécanicienne est fondée : le carburant économisé pourrait servir à ajouter des départs ou à aller plus vite pour rattraper les retards, ce qui annulerait le gain. Le comité de direction doit donc suivre la consommation totale et non seulement la consommation par traversée, et décider explicitement de l'usage des économies.

**L'empreinte propre des données** (0,5 pt avec les mesures) : le réglage proposé pour les capteurs définitifs, celui de l'essai, prévoit une cinquantaine de mesures par seconde et par navire, soit environ 2 Go par navire et par jour, envoyées par le réseau mobile et répétées quand la connexion tombe au large ; les données de l'essai sont encore stockées sans durée de conservation sur des disques achetés pour l'occasion, alors que personne n'a utilisé les mesures à la seconde. À l'échelle de neuf navires et de plusieurs années, ce volume, les envois répétés et le stockage (fabrication des disques, énergie des serveurs) deviennent une empreinte sans utilité.

**Deux mesures** parmi :
- **calculer à bord et envoyer moins** : agréger les mesures à bord (par minute pour la passerelle, par traversée pour l'armement) et ne transmettre que les agrégats, à quai ou près des côtes, quand la connexion est bonne, plutôt que chaque seconde au large par le réseau mobile ;
- **fixer une durée de conservation** : le détail quelques semaines, pour analyser un incident ou une dérive, puis les seuls agrégats par traversée jusqu'en 2031, pour mesurer l'objectif ; purge programmée (cycle de vie, F07 § 8.4) ;
- **ne mesurer que ce qui sert une décision** : revoir avec l'armement la cinquantaine de mesures et leur fréquence, avant toute extension aux autres navires ; c'est la sobriété, qui interroge le besoin avant l'efficacité (`ET-12`) ;
- **réutiliser les équipements existants** (écrans de passerelle, serveurs du siège) plutôt qu'en acheter, et allonger leur durée de vie.

Conclusion : le dispositif est un bon levier de transition numérique responsable s'il reste au service de la décision, s'il est sobre dans ses données et si le comité de direction se protège de l'effet rebond.

**Réponses tolérées**
- Usages différents (horaires construits à partir de la vitesse économe, choix du navire selon la charge, maintenance des carènes), s'ils sont reliés à l'annexe et à un niveau de décision.
- Restitution sous une autre forme lisible (indicateur coloré, puce avec ligne cible), si elle est justifiée pour des capitaines en mer.
- Autres effets rebond (multiplication des capteurs et des écrans, données envoyées en continu parce qu'elles « ne coûtent rien »), s'ils sont expliqués.
- Mesures sur l'hébergement (serveurs mutualisés, énergie bas carbone), si elles s'ajoutent à une mesure sur le volume des données.

**Erreurs fréquentes**
- *Sobriété confondue avec la seule économie d'énergie* (`ET-12`) — « des serveurs plus efficaces » sans interroger le volume et la fréquence des mesures.
- *Empreinte du numérique limitée à l'électricité* (`ET-38`) — la fabrication des disques et des capteurs compte aussi.
- *Effet rebond ignoré* (`ET-19`) — gains annoncés sans dire ce que deviendront les économies.
- *Tableau de bord punitif ou surchargé* — classement nominatif des capitaines, dizaines de mesures à la passerelle : le dispositif serait rejeté.
- *Calcul d'empreinte ou chiffre non sourcé* (`JUR-T07`) — aucun calcul ni chiffre de l'étude ADEME-Arcep n'est attendu.
- *Sécurité des capteurs analysée* — hors du champ de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de valeur des données, restitution, indicateur à cinq champs, choix d'une représentation | définitions et méthode | F08 § 1, 3 et 5 | notion de cours |
| Green IT, IT for green, sobriété, effet rebond, empreinte des données | définitions | F14 § 1 et 3 ; annexe 2.7 | notion de cours |
| Cycle de vie des données, durée de conservation, purge | méthode | F07 § 8.4 | notion de cours |

---

## DOSSIER 3 – PILOTER, AUDITER ET SÉCURISER LE SYSTÈME D'INFORMATION, À TERRE COMME À BORD (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les coûts et le retour sur investissement de la plateforme ÉTRAVE | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI ; `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 2 |
| 3.2 La synthèse de l'audit de la chaîne des recettes | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ; `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance | 2 |
| 3.3 La fiabilisation du système d'information des recettes | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 1,5 |
| 3.4 Les risques des navires connectés | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA | 2,5 |
| 3.5 L'architecture de confiance d'un transbordeur et les rôles dans la sécurité des navires | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3 |
| 3.6 Les terminaux et l'accès des habitants des îles au service | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété | 2 |
| **Dossier 3 – Piloter, auditer et sécuriser le système d'information, à terre comme à bord** |  | **13** |

Répartition indicative : connaissances (coûts directs, indirects et cachés, piste d'audit, options de traitement d'un risque, Zero Trust comme principe, gouvernance du SI orientée vers la RSE : items 3.1 a-1, 3.3-1, 3.4 b-1, 3.5 a-1 et 3.6 b-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – Les coûts et le retour sur investissement de la plateforme ÉTRAVE (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI » ; `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI ». Limites : calculs de tête en sommes rondes seulement ; aucun calcul actualisé, aucune analyse d'écarts ; ni coût total de possession à établir, ni refacturation interne, ni ratio du budget du SI à commenter.

**Annexes mobilisées** : annexe 3.1 (argumentaire de QUINTRELLE Intégration, note de M. VIGNARDON, suivi actuel des dépenses du SI), annexe 3.4 (renouvellement des terminaux tous les trois ans, fermeture envisagée de deux guichets) et annexe 1.1 (dépenses du SI de 2,3 M€, DSI de 12 personnes, organigramme).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Coûts directs, indirects et cachés définis ; coûts de l'annexe 3.1 classés, y compris ceux que l'argumentaire omet | 0,5 |
| a-2 | Deux gains surestimés, justifiés par l'annexe (agents de guichet, ventes hors saison) ; coûts oubliés relevés et leur effet en sommes rondes (coût de départ d'environ 1 000 k€ au lieu de 500 k€, récupération en quatre ans au mieux) ; conclusion sur la justification du projet | 0,5 |
| b-1 | Centre de responsabilité proposé et suivi par projet justifié par la situation actuelle (budget par nature, temps de la DSI non relevé, aucun responsable) | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe), destinés à la direction générale ; la totalité des points est accordée si la formule et la cible sont justes, même si la source ou la fréquence est moins précise | 0,5 |

**Réponse attendue**

*3.1 a) – Le classement des coûts et le retour sur investissement annoncé*

**Les trois catégories de coûts** (a-1) : un **coût direct** est engagé pour le seul projet et lui est imputé sans clé de répartition (abonnement, prestation d'intégration, matériel acheté pour lui) ; un **coût indirect** porte sur des ressources partagées entre plusieurs projets ou services, et n'est imputé au projet que par une mesure ou une clé (temps de la DSI, support, réseau) ; un **coût caché** n'apparaît ni dans le budget du projet ni dans la proposition du prestataire, parce qu'il est supporté par les métiers ou par l'organisation : temps des utilisateurs en formation, baisse de productivité pendant la bascule, double fonctionnement de l'ancien et du nouveau système, ressaisies (F09 § 2).

| Coût (annexe 3.1) | Montant (k€) | Classement | Dans l'argumentaire de l'ESN ? |
|---|---|---|---|
| Abonnement à ÉTRAVE | 300 par an | direct, récurrent | oui |
| Intégration au forfait | 400 | direct, ponctuel | oui |
| 40 terminaux et 10 bornes | 100 | direct, ponctuel, mais à renouveler tous les trois ans | oui, une seule fois |
| Abonnement de janvier à juin 2028, avant la mise en service | 150 | direct, mais engagé sans contrepartie : coût de la bascule | non |
| Reprise et nettoyage des données, hors forfait | 50 | direct | non |
| Temps de la DSI (500 jours de travail) | 200 | indirect : ressource partagée, qui n'est pas relevée | non |
| Maintenance du progiciel de 2009 jusqu'à la bascule | 50 | caché : double fonctionnement | non |
| Formation de 120 agents (deux jours, remplacements) | 60 | caché : temps des agents | non |
| Temps perdu par les agents et les passagers au démarrage | non chiffré | caché | non |

**Le retour sur investissement « en deux ans »** (a-2) : l'ESN rapporte un investissement de 500 k€ à un gain net de 250 k€ par an ; ce qu'elle appelle retour sur investissement est en fait un **délai de récupération** (coût / gain net annuel), sans actualisation. Les deux termes du calcul sont fragiles.

- **Deux gains surestimés** :
  - **les cinq agents de guichet (250 k€ par an)** : ils sont aussi agents d'embarquement l'été, aucun départ n'est prévu, et l'économie supposerait de fermer des guichets, ce que l'annexe 3.4 montre contesté (habitants des îles qui achètent au guichet, demande du Département). Ce gain est au mieux une capacité redéployée, pas une dépense en moins ;
  - **les ventes hors saison (200 k€ par an)** : ce sont des recettes, pas une marge ; les deux tiers des billets hors saison sont vendus au tarif des habitants des îles, fixé par le Département, sur lequel la compagnie ne peut pas jouer ; le chiffre n'est pas justifié et suppose une offre commerciale qui n'existe pas. L'effet de la plateforme sera difficile à isoler.
  - La fin de la maintenance du progiciel (100 k€ par an) est un gain certain, mais à partir de la bascule seulement : 50 k€ en 2028.
- **Les coûts oubliés** : l'abonnement payé au moins six mois avant la mise en service (150 k€), le temps de la DSI (200 k€), la formation (60 k€), la reprise des données (50 k€), le double fonctionnement (50 k€), le renouvellement des terminaux dans trois ans (100 k€), à part, puisqu'il ne pèse pas sur le coût de départ.
- **Ce qu'ils changent, en sommes rondes** : les coûts oubliés représentent 510 k€, et le coût de départ est d'environ **1 000 k€, le double des 500 k€ annoncés**. Même avec le gain net annoncé de 250 k€ par an, il faut **environ quatre ans** pour le récupérer. Sans le gain des guichets, les gains annuels (300 k€) ne couvrent plus que l'abonnement (300 k€) : le gain net tombe à zéro et le projet ne se rembourse pas par ses économies.
- **Conclusion** : le retour en deux ans n'est pas crédible. Le projet ne doit pas être présenté au conseil d'administration comme une source d'économies ; il se justifie par des gains non financiers qu'il faut expliciter et mesurer : fiabilité des réservations et des recettes (annexe 3.2), embarquement de l'été, qualité de service attendue pour le renouvellement de 2031, remplacement d'un progiciel de 2009.

*3.1 b) – Le suivi du projet par le contrôle de gestion du système d'information*

**Le centre de responsabilité** (b-1) : aujourd'hui, la DSI n'est responsable de rien de mesurable : le budget est tenu par nature par la direction administrative et financière, ses salaires sont noyés dans ceux du siège, elle découvre son budget en mars. Je propose d'en faire un **centre de coûts** : un budget annuel connu avant l'exercice, présenté par projet et par service, dont le responsable de la DSI répond sous l'autorité du directeur (de la directrice) de l'organisation et des systèmes d'information. Une refacturation aux directions n'est pas nécessaire pour suivre ce projet.

**Le suivi par projet plutôt que par nature** (b-1) : un suivi par nature dit combien la compagnie dépense en abonnements ou en prestations, pas ce que coûte ÉTRAVE. Un **code projet** reçoit tous les coûts du projet : directs (abonnement, intégration, équipements, reprise), indirects (temps de la DSI, relevé chaque semaine et valorisé à un coût journalier), et les coûts cachés qui peuvent être relevés (heures de formation, maintenance du progiciel pendant le double fonctionnement). Le **coût** a un responsable, le responsable de la DSI ; les **gains** en ont un autre, la directrice de l'exploitation, maître d'ouvrage, qui seule peut redéployer les agents. Chaque gain annoncé devient une hypothèse suivie, et le coût complet est présenté au conseil d'administration avec le budget de 2028.

**Deux indicateurs pour la direction générale** (b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Coût complet cumulé du projet ÉTRAVE** | somme des coûts directs + temps de la DSI valorisé + coûts cachés relevés (formation, double fonctionnement), imputés au code projet depuis janvier 2028 | comptabilité tenue par projet ; relevé des temps de la DSI ; plannings de formation | mensuelle | au plus environ 1 000 k€ à la mise en service (juin 2028), enveloppe réestimée présentée au conseil d'administration | financier |
| **Gain net annuel constaté d'ÉTRAVE** | (maintenance du progiciel arrêtée + temps des agents de guichet effectivement redéployé, valorisé + marge des ventes hors saison supplémentaires, c'est-à-dire les recettes moins les coûts qu'elles entraînent) − abonnement annuel | factures de maintenance ; plannings des agents ; ventes par ligne et par saison tirées de la plateforme | trimestrielle, en cumul sur douze mois | au moins zéro dès 2029 : les gains constatés couvrent l'abonnement (hypothèse réestimée de la question 3.1 a) | financier |

Les deux indicateurs ensemble donnent le délai de récupération réellement constaté, et répondent à la demande de Mme BALMONTE : un chiffre que le conseil d'administration peut croire, et un responsable pour chaque terme.

**Réponses tolérées**
- Temps de la DSI classé en coût direct, si le candidat prévoit qu'il soit relevé par projet (c'est alors une charge interne directement imputée) ; formation classée en coût direct pour sa part de prestation.
- Abonnement d'avant la mise en service classé en coût caché (il n'apparaît pas dans l'argumentaire) ; le classement importe moins que le repérage du coût et de son effet.
- Autres coûts oubliés justes : support des agents par la DSI après la bascule, sécurité de la plateforme, sortie et réversibilité en fin de contrat, si le candidat ne les chiffre pas au-delà de l'annexe.
- Délai de récupération chiffré à « plus de quatre ans » ou présenté comme « incalculable » sans le gain des guichets, si le raisonnement est donné.
- DSI présentée comme centre de services, si le candidat explique qu'elle répond de la qualité et du coût de ses services sans développer de refacturation.
- Autres indicateurs complets : part des ventes faites en ligne et aux bornes (axe processus) ; délai de récupération réestimé chaque trimestre ; jours de la DSI consommés par le projet.

**Erreurs fréquentes**
- *Coûts classés sans définition, ou définitions sans classement des coûts du cas* (`JUR-T01`, `ET-39`).
- *Chiffres de l'ESN repris sans critique, ou critique sans somme ronde* (`JUR-T08`) — juste : 1 000 k€ au lieu de 500 k€, quatre ans au lieu de deux.
- *Coût total de possession, calcul actualisé ou analyse d'écarts développés* — non demandés (`JUR-T07`) ; *TCO et ROI confondus* (`ET-33`).
- *Recettes supplémentaires présentées comme un gain net*, ou *gain de productivité présenté comme une économie* sans départ ni redéploiement.
- *Indicateurs sans cible ni source*, ou *tableau de bord générique* (`ET-18`, `JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Coûts directs, indirects et cachés | structure du budget du SI, coûts cachés d'un projet | F09 § 2 | notion de cours |
| ROI et délai de récupération | indicateurs simples, sans actualisation ; gains non financiers à expliciter | F09 § 3.3 | notion de cours |
| Contrôle de gestion du SI | centre de coûts, centre de services, coût par projet, indicateurs à cinq champs | F09 § 2 et § 4 | notion de cours |

---

### 3.2 – La synthèse de l'audit de la chaîne des recettes (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » ; `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ». Limites : la mission est terminée, sa démarche n'est pas demandée ; aucune règle comptable, aucun audit légal ; les obligations envers le Département ne sont que des faits de l'énoncé.

**Annexes mobilisées** : annexe 3.2 (mission de Mme PRADELIOT, sept notes, réactions de Mme BALMONTE et de Mme LANDREVIC) et annexe 1.1 (recettes par nature, organigramme, ventes à bord des vedettes, rapports au Département dans des tableurs).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Synthèse adressée au conseil d'administration, bornée à 20 lignes, tournée vers la décision ; appréciation d'ensemble nette | 0,5 |
| 2 | Trois constats regroupés à partir des sept notes, hiérarchisés de façon justifiée, chacun avec son risque | 0,5 |
| 3 | Trois recommandations concrètes, chacune avec un responsable de l'organigramme et une échéance réaliste | 0,5 |
| 4 | Réponse argumentée à l'objection de Mme BALMONTE ; regard sur la gouvernance de la chaîne et suivi des recommandations | 0,5 |

**Réponse attendue**

La synthèse d'audit s'adresse à un décideur, ici des administrateurs qui ne sont pas des spécialistes : elle donne une appréciation d'ensemble, ne retient que ce qui appelle une décision, **regroupe** les notes au lieu de les recopier, les **hiérarchise**, et assortit chaque constat de son risque, de la recommandation, de son responsable et de son échéance (F10 § 1.2 et § 5). Elle juge aussi la **gouvernance** : ici, la chaîne des recettes traverse l'exploitation, la direction administrative et financière et la DSI, et personne n'en répond de bout en bout.

Regroupement attendu des sept notes de l'annexe 3.2 B :
- **des annulations sans trace** (note 7) : 40 comptes peuvent annuler et rembourser, dont quatre identifiants partagés et 14 comptes de saisonniers partis ; aucun motif, aucune revue ; annulations remboursées doublées en deux ans (1 200 à 2 400) ;
- **des ventes et des encaissements non contrôlés** (notes 1 à 4) : ventes à bord ressaisies le lendemain, sans identifiant du vendeur ; 50 k€ d'écarts non expliqués en deux mois ; paiements par carte rapprochés une fois par mois ; tarif des habitants des îles accordé sans carte vérifiée (42 billets sur 200, environ un sur cinq) ;
- **un chiffre reconstruit à la main jusqu'au Département** (notes 5 et 6) : tableur de quatorze onglets corrigé à la main, transfert vers la comptabilité sans total de contrôle ni trace des corrections, 0,4 M€ de différence non expliquée pour 2026.

Hiérarchie : les deux premiers constats sont de **priorité 1**, parce que de l'argent peut sortir sans que personne puisse le voir ni le prouver, et que les signaux sont déjà là (écarts de 50 k€, annulations doublées, comptes de partants actifs). Le troisième est de **priorité 2** pour la perte d'argent, mais il touche la crédibilité de la compagnie devant le Département avant 2031 : son échéance est fixée avant la première déclaration produite par ÉTRAVE.

Note modèle (environ 20 lignes, à la borne) :

<!-- note -->
**Au conseil d'administration du 20/01/2028 – Audit de la chaîne des recettes (sept.-nov. 2027)**
**Appréciation** : chaîne non maîtrisée ; ni les recettes ni le chiffre déclaré au Département ne sont garantis.
**1. Annulations sans trace (priorité 1).** 40 comptes peuvent rembourser, dont 4 partagés et 14 de saisonniers partis ; aucun motif, aucune revue ; annulations doublées en deux ans. Risque : détournement invisible.
**2. Encaissements non rapprochés (priorité 1).** Ventes à bord ressaisies le lendemain : 50 k€ inexpliqués en deux mois ; cartes rapprochées une fois par mois ; tarif résident sans carte vérifiée. Risque : recettes perdues.
**3. Chiffre du Département refait à la main (priorité 2).** Tableur et fichier comptable corrigés sans trace ; 0,4 M€ inexpliqués en 2026. Risque : chiffre contestable en 2031.
**R1.** Comptes nominatifs, comptes des partants fermés, motif et visa du chef d'escale pour tout remboursement, revue hebdomadaire : M. TESSELIN, Mme FOURCAILLE, 31/01/2028.
**R2.** Rapprochement quotidien des ventes et des encaissements par caisse, carte de résident exigée, caisses à bord reliées à ÉTRAVE : Mmes FOURCAILLE et BALMONTE, 31/03/2028, puis été 2028.
**R3.** Chiffre déclaré tiré d'une source unique, rapproché chaque mois de la comptabilité ; transfert avec totaux de contrôle : Mme BALMONTE, 30/06/2028.
**Objection** : une erreur de saisie se prouve ; ici, rien ne permet de trancher, et le chiffre comptable vient lui aussi d'un fichier corrigé à la main.
**Gouvernance et suivi** : un propriétaire unique de la chaîne (la DAF) ; point au conseil en juin 2028, audit de suivi à l'automne.
<!-- /note -->

**Réponse à l'objection de Mme BALMONTE** (item 4) : l'audit ne conclut pas au vol, il constate que personne ne peut distinguer une erreur d'un détournement : les caisses n'identifient pas le vendeur, les annulations sont faites sous des identifiants partagés, sans motif, et les encaissements ne sont rapprochés qu'après coup. Une erreur de saisie se retrouve et se corrige ; 50 k€ restent inexpliqués. Quant à la justesse des comptes, elle n'est pas démontrée par le système d'information : les ventes y arrivent par un fichier corrigé à la main, sans total de contrôle, et la différence de 0,4 M€ avec le chiffre déclaré n'est expliquée ni d'un côté ni de l'autre. L'enjeu n'est pas de désigner un fautif entre l'exploitation et la direction administrative et financière, mais de donner un propriétaire à la chaîne entière.

**Réponses tolérées**
- Synthèse présentée en tableau (constat, risque, recommandation, responsable, priorité, échéance), si elle tient dans les 20 lignes et commence par une appréciation d'ensemble.
- Chiffre déclaré au Département placé en priorité 1, si la raison (renouvellement de 2031, question d'un administrateur) est donnée ; tarif des habitants des îles traité comme un constat distinct, si les trois constats retenus regroupent bien plusieurs notes.
- Autres responsables plausibles : la présidente-directrice générale pour la désignation d'un propriétaire de la chaîne ; le directeur (la directrice) de l'organisation et des systèmes d'information pour les droits et les interfaces ; QUINTRELLE Intégration pour les contrôles intégrés à ÉTRAVE ; échéances différentes si elles sont datées et cohérentes avec la priorité.
- Recommandation de fermer sans attendre les 14 comptes des saisonniers partis et de supprimer les identifiants partagés, présentée comme mesure immédiate distincte de la solution durable dans ÉTRAVE.

**Erreurs fréquentes**
- *Synthèse qui dépasse 20 lignes, recopie les sept notes dans leur ordre, ou omet le responsable et l'échéance* (`JUR-T07`, `JUR-T04`).
- *Constats sans risque, ou risques génériques* (`JUR-T03`) — juste : détournement invisible, recettes perdues, chiffre contestable devant le Département.
- *Conclusion au vol, ou au contraire reprise de l'explication par l'erreur de saisie* — l'audit ne peut trancher, et c'est précisément le constat.
- *Démarche de l'audit exposée* — non demandée, la mission est terminée ; *audit du SI confondu avec l'audit légal des comptes, ou opinion sur les comptes* (`ET-34`).
- *Règles comptables, écritures ou obligations légales envers le Département développées* — hors du sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Note de synthèse d'audit | appréciation d'ensemble, constats hiérarchisés, risque, recommandation, responsable, échéance, suivi | F10 § 1.2 et § 5 | notion de cours |
| Audit du SI et gouvernance | posture critique sur la gouvernance, propriétaire de processus | F10 § 1.1 | notion de cours |

---

### 3.3 – La fiabilisation du système d'information des recettes (1,5 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels ». Limites : contrôles du système d'information seulement ; aucune écriture, aucune norme comptable, aucun audit légal, aucune conformité comptable.

**Annexes mobilisées** : annexe 3.2 (notes 1 à 7) et annexe 1.1 (progiciel de 2009, caisses à bord, progiciel comptable, tableurs des rapports au Département, plateforme ÉTRAVE).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Piste d'audit définie et appliquée à la chaîne des recettes ; contrôle automatique à la saisie relié à un constat, avec sa nature et qui l'exerce | 0,5 |
| 2 | Rapprochement relié à un constat, avec sa nature et qui l'exerce, de la caisse jusqu'au chiffre déclaré au Département | 0,5 |
| 3 | Piste d'audit des annulations reliée au constat 7, avec séparation des tâches, sa nature et qui l'exerce | 0,5 |

**Réponse attendue**

**La piste d'audit** (item 1) est la capacité de reconstituer le chemin d'une donnée, de son origine à son résultat et inversement : ici, d'un billet vendu (sur le site, au guichet ou à bord) jusqu'à la recette enregistrée en comptabilité et déclarée au Département. Elle suppose que chaque opération soit horodatée, rattachée à son auteur, conservée, et que toute modification laisse une trace. Fiabiliser un système d'information comptable et décisionnel, c'est combiner cette traçabilité avec des contrôles applicatifs (à la saisie, au traitement, aux interfaces) et la séparation des tâches, pour que le chiffre produit soit exact, complet et vérifiable (F10 § 2 et § 3).

| Contrôle | Constat de l'annexe 3.2 | Préventif ou détectif | Qui l'exerce |
|---|---|---|---|
| **Contrôle automatique à la saisie** (item 1) : le tarif des habitants des îles n'est accordé que si un numéro de carte valide est saisi ou lu et reconnu par le fichier des cartes ; une carte expirée ou inconnue est refusée, et toute exception est visée par le chef d'escale. À bord, la caisse identifie le vendeur et enregistre directement la vente, sans ressaisie | note 4 (42 billets sur 200 sans carte valide, tarif sur déclaration à bord) et note 1 (ressaisie le lendemain, vendeur non identifié) | préventif, automatique | le système, paramétré dans ÉTRAVE à la demande de la direction de l'exploitation ; les exceptions par le chef d'escale |
| **Rapprochement** (item 2) : chaque jour, par caisse et par canal, ventes enregistrées et encaissements (espèces comptées, paiements par carte) ; toute différence au-delà d'un seuil est justifiée sous 48 heures. Chaque mois, le total des ventes de la plateforme est rapproché du total chargé en comptabilité (totaux de contrôle de l'interface, rejets tracés) et du chiffre déclaré au Département, produit par la même source et non plus par un tableur corrigé | notes 2 et 3 (50 k€ inexpliqués, rapprochement mensuel à la main, petites différences ignorées), notes 5 et 6 (tableur corrigé, transfert sans total, 0,4 M€) | détectif (le rapprochement) ; préventif pour l'interface, qui bloque un transfert incomplet | le chef d'escale pour la caisse du jour, qui n'est pas celui qui vend ; la direction administrative et financière pour la comptabilité et la déclaration |
| **Piste d'audit des annulations** (item 3) : chaque annulation est enregistrée sous un compte nominatif, avec la date, l'heure, le billet d'origine, un motif obligatoire et le mode de remboursement ; tout remboursement en espèces ou au-delà d'un seuil est validé par une deuxième personne ; le journal ne peut pas être modifié et il est revu chaque semaine (annulations par agent, remboursements en espèces) ; les identifiants partagés sont supprimés et les comptes des partants fermés à leur départ | note 7 (40 comptes, identifiants partagés, 14 saisonniers partis, aucun motif, annulations doublées) | préventif (droits limités, double validation) et détectif (revue du journal) | la DSI pour les comptes et le journal ; le chef d'escale pour la validation ; la direction administrative et financière pour la revue |

Chacun de ces contrôles doit être exigé dans ÉTRAVE avant la bascule : le nouveau système ne fiabilisera rien si les droits, les rapprochements et la traçabilité ne sont pas demandés dès le paramétrage.

**Réponses tolérées**
- Contrôle automatique à la saisie portant sur la caisse à bord (vendeur identifié, synchronisation à chaque escale) plutôt que sur le tarif des habitants des îles, s'il est relié au constat correspondant.
- Rapprochement limité à un seul niveau (caisse ou interface ou déclaration au Département), s'il est complet et relié à son constat ; totaux de contrôle de l'interface présentés comme un contrôle automatique.
- Revue périodique des habilitations présentée comme un quatrième élément, ou rattachée à la piste d'audit.
- Seuils et délais différents, s'ils sont justifiés.

**Erreurs fréquentes**
- *Contrôles génériques, sans lien avec un constat de l'annexe* (`JUR-T08`, `JUR-T01`).
- *Piste d'audit réduite à une sauvegarde ou à un historique technique* — elle permet de remonter d'un chiffre à ses opérations et de savoir qui a fait quoi.
- *Contrôle confié à la personne qui fait l'opération* — pas de séparation des tâches.
- *Écritures comptables, normes comptables ou diligences d'un audit légal développées* — hors sujet (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôles applicatifs et contrôles généraux | contrôles à la saisie, au traitement, aux interfaces ; préventifs et détectifs | F10 § 2 | notion de cours |
| Séparation des tâches, habilitations, piste d'audit | revue des droits, comptes nominatifs, traçabilité | F10 § 3.1 et § 3.2 | notion de cours |
| SI décisionnels | source unique, rapprochement avec la comptabilité | F10 § 3.5 | notion de cours |

---

### 3.4 – Les risques des navires connectés (2,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » ; `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ». Limites : aucun essai technique, aucun paramétrage d'équipement ; aucune analyse juridique ; aucun droit maritime ; ni méthode d'appréciation des risques complète, ni analyse d'impact chiffrée.

**Annexes mobilisées** : annexe 3.3 (inventaire, constats, incident de mars 2027, échelle), annexe 3.5 (RGPD et ISO/IEC 27001:2022 en principe) et annexe 1.1 (quatre transbordeurs, systèmes de bord des constructeurs dont la DSI n'a pas la charge, desserte des îles).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cybermenace et défaillance opérationnelle formulées comme des événements redoutés, appuyées sur un fait de l'annexe | 0,5 |
| a-2 | Risque réglementaire et risque métier formulés comme des événements redoutés, appuyés sur un fait de l'annexe | 0,5 |
| a-3 | Évaluation cohérente avec l'échelle de l'annexe 3.3 C (probabilité, gravité, criticité, niveau) et hiérarchie qui en découle | 0,5 |
| b-1 | Options de traitement présentées (réduire, transférer, éviter, accepter) | 0,5 |
| b-2 | Une option justifiée et une mesure pour chacun des quatre risques | 0,5 |

**Réponse attendue**

*3.4 a) – La cartographie des risques*

Un risque se formule comme un **événement redouté**, avec sa cause et sa conséquence, puis s'évalue par sa probabilité et sa gravité ; la cartographie les rassemble pour décider des priorités.

| Nature | Risque (événement redouté) | Fait de l'annexe 3.3 | Probabilité | Gravité | Criticité et niveau |
|---|---|---|---|---|---|
| **Cybermenace** (a-1) | un logiciel malveillant, introduit par une clé USB de mise à jour, se propage par le réseau unique du bord jusqu'aux systèmes de navigation ou de surveillance des moteurs | incident de mars 2027 ; clés préparées sur des ordinateurs personnels ; prises USB utilisées pour recharger les téléphones ; réseau unique, compte « passerelle » commun | 3 : déjà survenu dans l'année, pratiques inchangées | 3 : sécurité du navire en jeu, navire immobilisé | **9, prioritaire** |
| **Défaillance opérationnelle** (a-1) | la saturation ou la panne du réseau unique, ou de son seul boîtier de connexion, bloque à la fois les caisses, les terminaux et l'ordinateur du capitaine | août 2027 : wifi des passagers saturé, caisses du bar bloquées une heure ; listes des passagers reçues par courriel avant chaque départ | 3 : déjà survenu dans l'année | 2 : ventes perdues, départs retardés possibles | **6, prioritaire** |
| **Risque réglementaire** (a-2) | des données personnelles des passagers sont exposées (liste du jour sur un terminal perdu sans code, ordinateur du capitaine visible depuis le wifi des passagers, listes envoyées par courriel sans chiffrement), ce qui peut obliger à notifier la violation à l'autorité de contrôle si elle présente un risque pour les personnes, et entame la confiance des passagers | deux terminaux perdus en 2027 avec la liste du jour ; constat du technicien de l'ESN en 2026 | 3 : déjà survenu dans l'année | 2 : données personnelles exposées | **6, prioritaire** |
| **Risque métier** (a-2) | un incident ou une mise à jour défaillante d'un système de bord immobilise un transbordeur plusieurs jours, faute d'engagement d'intervention des constructeurs : desserte d'une île réduite, qualité de service mise en cause devant le Département avant 2031 | trois jours pour réinstaller l'ordinateur de passerelle ; contrats muets sur les mises à jour de sécurité ; équipements « pas conçus pour un réseau partagé » ; personne responsable | 2 : au moins une fois en cinq ans | 3 : navire immobilisé, desserte interrompue | **6, prioritaire** |

Hiérarchie : la cybermenace d'abord (9), parce qu'elle touche la sécurité du navire ; puis trois risques à 6, le risque réglementaire, le risque métier et la défaillance du réseau. Tous ont une cause commune, l'absence de responsable et de règles, et la défaillance du réseau en partage une autre avec la cybermenace : le réseau unique du bord.

*3.4 b) – Le traitement des risques*

**Les options de traitement** (b-1) : **réduire** le risque par des mesures qui en diminuent la probabilité ou la gravité ; le **transférer**, en tout ou en partie, à un tiers (contrat, assurance), ce qui ne transfère pas la responsabilité vis-à-vis des passagers et du Département ; l'**éviter**, en renonçant à l'activité ou à la pratique qui le crée ; l'**accepter** en connaissance de cause, quand la criticité est faible ou le coût du traitement disproportionné, par une décision de la direction et sous surveillance. Le choix découle de la cartographie : c'est la logique d'appréciation et de traitement des risques d'ISO/IEC 27001:2022 (annexe 3.5).

| Risque | Option retenue et justification | Mesure (b-2) |
|---|---|---|
| Cybermenace par clé USB (9) | **réduire**, et **éviter** la pratique la plus dangereuse : la sécurité du navire interdit d'accepter ce risque, et les mises à jour restent indispensables | station de décontamination des clés à Port-Salvert ; clés dédiées fournies par la compagnie ; fin des clés préparées sur des ordinateurs personnels ; prises USB des ordinateurs de bord condamnées hors procédure ; systèmes de conduite isolés du reste du bord (3.5) |
| Données des passagers exposées (6) | **réduire**, et **éviter** la conservation inutile : la donnée la plus sûre est celle qu'on ne garde pas | terminaux et tablettes protégés par un code, chiffrés et effaçables à distance ; listes consultées par la plateforme au lieu d'être envoyées par courriel et gardées sur l'ordinateur du capitaine, effacées après la traversée |
| Navire immobilisé, dépendance aux constructeurs (6) | **transférer** en partie, par contrat, et **réduire** : la compagnie ne répare pas elle-même les systèmes de bord, mais elle peut obtenir des engagements et se préparer | clauses dans les contrats des constructeurs : mises à jour de sécurité fournies et documentées, délai d'intervention, signalement de leurs vulnérabilités ; mode dégradé écrit pour le capitaine ; ordinateur de passerelle de rechange préparé à terre |
| Défaillance du réseau unique (6) | **réduire** : c'est le traitement le moins coûteux des quatre, et la mesure sert aussi la cybermenace | wifi des passagers sur sa propre connexion, séparé du réseau du bord ; caisses et terminaux capables de fonctionner hors connexion ; le reste (coupures au large) est accepté |

**Réponses tolérées**
- Gravité 1 pour la défaillance du réseau (criticité 3, risque à traiter), si le candidat limite l'événement à une gêne, sans vente perdue ni retard ; probabilité 2 pour le risque réglementaire, si le candidat ne compte que les violations qui touchent plusieurs listes ; toute évaluation cohérente avec l'échelle et justifiée par un fait.
- Autres risques justes, s'ils sont de la bonne nature : compte « passerelle » commun utilisé par un équipier parti (cybermenace) ; panne de l'ordinateur du capitaine (défaillance) ; produits des constructeurs achetés sans exigence de sécurité alors que le Cyber Resilience Act s'applique à partir du 11/12/2027 (réglementaire, en principe) ; atteinte à l'image de la compagnie auprès des habitants des îles (métier).
- Cyberassurance citée comme moyen de transfert d'une partie des conséquences financières, si elle n'est pas présentée comme un substitut aux mesures.
- Acceptation du risque de défaillance au large (connexion intermittente), si elle est décidée par la direction et assortie du fonctionnement hors connexion.

**Erreurs fréquentes**
- *Quatre risques de même nature, ou risques sans fait de l'annexe* (`JUR-T08`) ; *risque formulé comme une cause ou comme un manque* (« pas de RSSI ») et non comme un événement redouté.
- *Évaluation qui ne suit pas l'échelle fournie*, ou criticité sans conséquence sur la hiérarchie.
- *Option « transférer » présentée comme un transfert de la responsabilité*, ou *acceptation d'un risque qui touche la sécurité du navire*.
- *Mesures techniques détaillées (paramétrage, essais techniques)* — non attendues (`JUR-T12`) ; *analyse juridique du RGPD ou droit maritime* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI | cybermenaces, défaillances, risques réglementaires et métiers, formulation en événements | F12 § 0 et § 5 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| RGPD | sécurité des données personnelles, notification d'une violation à l'autorité de contrôle sous 72 heures, en principe | `rgpd` ; F12 § 5 ; F15 | applicable depuis le 25/05/2018 |
| Cyberassurance | transfert du risque résiduel, jamais substitut aux mesures | F12 § 7 | notion de cours |

---

### 3.5 – L'architecture de confiance d'un transbordeur et les rôles dans la sécurité des navires (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : aucune mise en œuvre technique, aucun paramétrage, aucune démarche de conformité à une norme ; aucun droit maritime ; NIS 2 n'est pas un thème du cas ; aucune procédure de choix d'un prestataire n'est à organiser.

**Annexes mobilisées** : annexe 3.3 (inventaire, réseau unique, compte commun, clés USB, incident, liaisons avec la terre, positions de M. TESSELIN et de M. LOUVERGNE, offre du partenaire), annexe 3.5 (doctrine Zero Trust de l'ANSSI, Cyber Resilience Act, ISO/IEC 27001:2022) et annexe 1.1 (organigramme, DSI de 12 personnes, systèmes de bord des constructeurs, connexion intermittente au large).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Zero Trust présenté comme un principe d'architecture et non comme un produit ; offre du partenaire appréciée en conséquence | 0,5 |
| a-2 | Cloisonnement des réseaux du transbordeur en zones, flux entre zones limités, wifi des passagers et systèmes de conduite isolés | 0,5 |
| a-3 | Authentification des équipages et des intervenants : comptes nominatifs, double facteur utilisable sans connexion, moindre privilège, comptes temporaires | 0,5 |
| a-4 | Chiffrement des terminaux et des liaisons avec la terre, adapté à une connexion intermittente ; traitement des clés USB | 0,5 |
| b-1 | Rôles de la direction générale, du RSSI, de la DSI, du capitaine et de l'officier référent, sans lacune ni recouvrement entre la DSI et l'armement | 0,5 |
| b-2 | Rôles de QUINTRELLE Intégration et des constructeurs (Cyber Resilience Act en principe) ; avis motivé sur le rattachement du RSSI | 0,5 |

**Réponse attendue**

*3.5 a) – L'architecture de confiance d'un transbordeur*

**Le Zero Trust, principe et non produit** (a-1) : le Zero Trust est un **modèle d'architecture** fondé sur un principe : aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un réseau, même s'il est « à l'intérieur » ; chaque accès est vérifié selon l'identité, le rôle, l'état de l'équipement et la sensibilité de la ressource, avec le moindre privilège, le cloisonnement et la surveillance. L'ANSSI le présente comme une démarche progressive, qui complète la défense en profondeur sans la remplacer (annexe 3.5 ; F12 § 3). Ce n'est pas un produit : il suppose des identités, des rôles, des règles et des responsables, que nul équipement n'apporte. À bord, c'est exactement ce qui manque : tout ce qui est relié au réseau du bord est traité en confiance, wifi des passagers compris, et un compte commun ouvre les deux ordinateurs de la passerelle.

**L'offre du partenaire** : un boîtier peut être un composant de l'architecture (par exemple pour filtrer les flux entre zones), mais il ne « rend pas le navire sûr » : il ne crée ni comptes nominatifs, ni règle pour les clés USB, ni responsable, et il donnerait une fausse impression de sécurité. Il ne peut être envisagé qu'une fois l'architecture et les règles définies, comme un moyen parmi d'autres.

**L'architecture proposée** :

| Élément | Proposition pour un transbordeur et ses liaisons avec la terre | Constat de l'annexe 3.3 |
|---|---|---|
| **Cloisonnement** (a-2) | quatre zones séparées : **conduite du navire** (navigation, surveillance des moteurs, ordinateur de passerelle), isolée, sans accès à internet ni aux autres zones ; **exploitation du bord** (ordinateur du capitaine, caisses, terminaux d'embarquement, réception des données des futurs capteurs, qui ne font qu'envoyer leurs mesures) ; **passagers** (wifi, sur sa propre connexion, sans aucun accès aux autres zones) ; **équipage** (téléphones personnels, accès à internet seulement). Entre les zones, seuls les flux décrits et nécessaires sont autorisés, et ils sont tracés | réseau unique ; ordinateur du capitaine visible depuis le wifi des passagers ; caisses bloquées par la saturation du wifi ; équipements des constructeurs « pas conçus pour un réseau partagé » |
| **Authentification des équipages** (a-3) | comptes nominatifs à la place du compte « passerelle » ; double facteur adapté à la mer (badge ou carte et code), vérifié **sur place** quand la connexion manque, les identités étant mises à jour à chaque escale ; droits selon le rôle (capitaine, officiers, agents de bord) ; comptes des saisonniers limités à la saison ; techniciens des constructeurs avec un compte temporaire ouvert pour l'intervention, accompagnés et tracés | compte commun connu des 18 équipages, inchangé depuis 2022, saisonniers compris |
| **Chiffrement des terminaux** (a-4) | terminaux et tablettes protégés par un code, chiffrés, inscrits dans un outil de gestion de la flotte qui permet de les verrouiller et de les effacer à distance ; données stockées à bord chiffrées et limitées au nécessaire | deux terminaux perdus avec la liste du jour, sans code |
| **Chiffrement des liaisons avec la terre** (a-4) | liaison chiffrée et authentifiée entre chaque navire et la terre sur le réseau mobile ; listes des passagers mises à disposition par la plateforme et non plus envoyées par courriel ; synchronisation des terminaux et des caisses à chaque escale par cette liaison ; journaux de sécurité du bord remontés à terre à l'escale, pour la surveillance | courriels sans chiffrement ; connexion intermittente au large ; synchronisation d'ÉTRAVE prévue à chaque escale |
| **Supports amovibles** (a-4) | mises à jour reçues des constructeurs par un circuit défini, vérifiées sur la station de décontamination de Port-Salvert, appliquées avec l'accord du capitaine ; prises USB des ordinateurs de bord condamnées hors de cette procédure | incident de mars 2027 ; clés préparées sur des ordinateurs personnels ; recharge des téléphones |

L'adaptation au navire est le point clé : la vérification de chaque accès ne peut pas dépendre d'un serveur à terre que l'on ne joint pas au large. Les règles et les identités sont donc tenues à bord et mises à jour à chaque escale.

*3.5 b) – Les rôles et les responsabilités dans la sécurité des navires*

| Acteur | Rôle et responsabilité (b-1, b-2) |
|---|---|
| **Direction générale** (présidente-directrice générale, comité de direction) | porte la sécurité des navires comme un risque de la compagnie : approuve une politique de sécurité qui couvre la terre et le bord, désigne les responsables et met fin au renvoi entre la DSI et l'armement, accorde les moyens, accepte formellement les risques résiduels et en rend compte au conseil d'administration |
| **RSSI** (à créer) | définit et pilote la politique de sécurité, à terre et à bord ; tient la cartographie des risques (3.4) ; fixe les règles (supports amovibles, comptes, chiffrement, cloisonnement) ; contrôle leur application, y compris à bord ; organise la gestion des incidents avec le capitaine et la DSI ; sensibilise les équipages ; suit les engagements de QUINTRELLE Intégration et des constructeurs ; rend compte à la direction générale |
| **DSI** | met en œuvre et exploite ce qui relève du système d'information de la compagnie : zones d'exploitation et des passagers, comptes et identités, chiffrement des terminaux, liaisons avec la terre, station de décontamination ; assiste les bords ; n'est plus seule à décider des règles qu'elle applique |
| **Capitaine** | autorité à bord : fait appliquer les règles par l'équipage, autorise toute intervention et toute mise à jour sur les systèmes de conduite, décide du mode dégradé en cas d'incident (isoler une zone, naviguer avec les moyens de secours), signale l'incident au RSSI |
| **Officier référent** (un par équipage, par exemple le second ou le chef mécanicien) | relais du RSSI à bord : applique la procédure des clés USB, ouvre et ferme les comptes temporaires (saisonniers, techniciens), vérifie les terminaux, premier signalement des anomalies, sensibilise les nouveaux équipiers |
| **QUINTRELLE Intégration** | sécurise l'intégration d'ÉTRAVE à bord (comptes nominatifs, synchronisation chiffrée des terminaux et des caisses), respecte les règles de la compagnie quand elle intervient, signale ses incidents et ses vulnérabilités ; engagements écrits dans ses contrats |
| **Constructeurs** | fournissent des mises à jour de sécurité vérifiables et documentées, interviennent selon la procédure de la compagnie, signalent les vulnérabilités de leurs équipements. Le Cyber Resilience Act met à la charge des fabricants la sécurité dès la conception, la gestion des vulnérabilités et les mises à jour de sécurité, avec une application générale à partir du 11/12/2027 (annexe 3.5) : la compagnie en fait un critère d'achat de ses futurs équipements (capteurs de consommation, renouvellements), sans analyse juridique des équipements déjà en service |

La direction de l'armement reste propriétaire des systèmes de conduite et des contrats avec les constructeurs : elle décide avec le RSSI de ce qui s'y applique.

**Le rattachement du RSSI** (b-2) : je ne suis pas favorable à la proposition de M. LOUVERGNE. Placé sous l'autorité du responsable de la DSI, le RSSI contrôlerait la mise en œuvre de celui qui le dirige et arbitrerait ses priorités contre la sienne : il perdrait son indépendance. Il serait en outre perçu à bord comme un informaticien de plus, ce que l'armement refuse déjà. Je propose de le rattacher à la présidente-directrice générale, avec un lien fonctionnel avec la DSI et la direction de l'armement, et un compte rendu régulier au comité de direction.

**Réponses tolérées**
- Trois zones au lieu de quatre (équipage et passagers ensemble, à condition d'être séparés de l'exploitation et de la conduite) ; sens unique des données des capteurs vers la zone d'exploitation présenté autrement, si l'isolement des systèmes de conduite est assuré.
- Autres moyens d'authentification hors connexion justes (code à usage unique généré sur place, carte à puce) ; outil de gestion de la flotte (MDM, au sens de la gestion des terminaux mobiles) nommé.
- Officier référent choisi autrement (officier de quart, lieutenant), s'il a autorité à bord et un temps prévu pour ce rôle ; un référent par navire plutôt que par équipage, si la relève est organisée.
- RSSI rattaché au directeur (à la directrice) de l'organisation et des systèmes d'information, si son indépendance vis-à-vis du responsable de la DSI et son accès direct à la présidente-directrice générale sont garantis.
- Comité de sécurité réunissant la direction générale, l'armement, la DSI et le RSSI, présenté comme instance de pilotage.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit à installer*, ou offre du partenaire acceptée sans critique (`JUR-S03`, `ET-04`).
- *Architecture générique, qui oublie la connexion intermittente ou les systèmes des constructeurs* (`JUR-T01`).
- *Paramétrage d'équipements, détails des réseaux* — non attendus (`JUR-T12`) ; *norme, référentiel et solution confondus* (`JUR-S06`, `ET-01`).
- *RSSI décrit comme un technicien, ou placé sous la DSI sans discussion* (`ET-15`) ; *rôles listés sans responsabilité précise*, ou *lacune entre la DSI et l'armement maintenue*.
- *Obligations de NIS 2 ou analyse juridique du Cyber Resilience Act développées* — hors du cas.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Le modèle Zero Trust (ANSSI) | aucune confiance par défaut, vérification de chaque accès, démarche progressive | `zero_trust_anssi` ; F12 § 3 | publié en 2021 |
| Cyber Resilience Act | obligations des fabricants de produits comportant des éléments numériques, en principe | `cra` ; F12 § 7 | application générale le 11/12/2027 ; art. 14 depuis le 11/09/2026 |
| ISO/IEC 27001:2022 | mesures organisationnelles, liées aux personnes, physiques et technologiques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Acteurs de la sécurité | direction, RSSI indépendant de la production informatique, DSI, utilisateurs, prestataires | F12 § 1 | notion de cours |

---

### 3.6 – Les terminaux et l'accès des habitants des îles au service (2 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep ; aucune analyse juridique de la délégation de service public ; la demande du Département est un fait de l'énoncé ; aucun cadre de durabilité ni assujettissement à déterminer.

**Annexes mobilisées** : annexe 3.4 (parc, renouvellement, batteries, pièces de rechange, appareils stockés, habitants des îles, fermeture envisagée des guichets, courriers de l'association et du Département), annexe 3.1 (gain des guichets, 40 terminaux remplacés), annexe 3.5 (RGESN, loi REEN, RGPD) et annexe 1.1 (habitants, plan « Cap 2031 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux bonnes pratiques du cycle de vie appuyées sur un constat (par exemple allonger la durée de vie et entretenir, standardiser et mutualiser) | 0,5 |
| a-2 | Troisième bonne pratique (par exemple fin de vie maîtrisée : inventaire, effacement des données, réemploi, filière de recyclage) ; ensemble cohérent de l'achat à la fin de vie | 0,5 |
| b-1 | Gouvernance du SI orientée vers la RSE définie ; inclusion intégrée à cette gouvernance (instance, règle de décision, parties prenantes), avec un indicateur complet | 0,5 |
| b-2 | Deux mesures qui garantissent l'accès des habitants des îles, reliées à l'annexe et à leur conséquence sur le gain des guichets | 0,5 |

**Réponse attendue**

*3.6 a) – Trois bonnes pratiques de gestion du cycle de vie*

Une part importante de l'empreinte environnementale du numérique tient à la **fabrication** des équipements : la bonne pratique la plus efficace est d'en acheter moins, en les faisant durer, plutôt que d'économiser de l'énergie à l'usage (F14 § 1 et § 3).

| Bonne pratique | Application à ALCYRANE Traversées | Constat de l'annexe 3.4 |
|---|---|---|
| **Allonger la durée de vie et entretenir** (a-1) | renouveler selon l'état et non à date fixe, avec un objectif de cinq ans au lieu de trois : environ 24 achats par an au lieu de 40 pour 120 appareils, soit 40 % d'achats en moins ; batteries changées à titre préventif ; réparation prévue au contrat d'achat ; exiger de la plateforme ÉTRAVE qu'elle reste utilisable sur les appareils en service, comme le prévoit le RGESN (annexe 3.5). La loi REEN fait de la limitation du renouvellement des terminaux un axe de la réduction de l'empreinte du numérique | renouvellement par lots tous les trois ans, quel que soit l'état ; batteries jamais changées ; aucune donnée sur la durée de vie réelle |
| **Standardiser et mutualiser** (a-1) | ramener cinq modèles à deux aux prochains achats ; stock unique d'appareils, de batteries et de chargeurs de rechange, partagé entre les quatre ports ; critères d'achat responsables : durée de vie, réparabilité, disponibilité des pièces, reprise par le fournisseur | cinq modèles de trois fournisseurs ; rechanges propres à chaque port, qui ne servent pas d'un modèle à l'autre ; aucun critère dans les achats |
| **Maîtriser la fin de vie** (a-2) | inventaire tenu de chaque appareil, de son achat à sa sortie ; effacement des données vérifié avant toute sortie ; réemploi en interne quand c'est possible, reconditionnement ou don, sinon filière de recyclage tracée ; plus de stockage sans fin au siège | 70 appareils stockés sans effacement des listes et des identifiants ; 8 introuvables ; 40 terminaux de plus en 2028 |

La fin de vie est aussi une question de sécurité : un appareil stocké ou perdu avec la liste des passagers expose des données personnelles (annexe 3.5).

*3.6 b) – L'accès des habitants des îles et la gouvernance du SI orientée vers la RSE*

**La gouvernance du SI orientée vers la RSE** (b-1) intègre les effets sociaux, environnementaux et éthiques du numérique dans les décisions mêmes du système d'information — schéma directeur, choix des projets, achats, fermeture ou ouverture d'un canal, tableau de bord — au lieu de les traiter à la marge, après coup. Elle s'appuie sur une instance qui en a le mandat, des règles écrites, l'écoute des parties prenantes et des indicateurs suivis par la direction (F14 § 0 et § 8). L'**inclusion** en est une dimension : un service essentiel ne doit exclure personne par sa numérisation. Ici, l'enjeu est direct : l'hiver, le bateau est la seule route des habitants de Quérel et de Sablonne, et la qualité de leur accueil est un critère du plan « Cap 2031 ».

**Deux mesures qui garantissent l'accès des habitants des îles** (b-2) :
1. **Garder un canal humain hors saison** : maintenir les guichets de Quérel et de Sablonne d'octobre à mars, au moins dans l'heure qui précède chaque départ, avec un agent qui vend, conseille et accepte les espèces ; à défaut, une vente par téléphone avec retrait du billet à l'embarquement. Les bornes complètent le guichet sans le remplacer : « une borne ne répond pas aux questions » (M. CALMARÈDE). Conséquence assumée : le gain des cinq agents annoncé par l'ESN (annexe 3.1) est réduit d'autant, ce qui confirme la réestimation de la question 3.1.
2. **Faire de la carte de résident un titre de voyage** : la carte, lue par les terminaux d'embarquement, permet de voyager sans téléphone ni carte bancaire, avec un paiement au guichet ou un compte réglé chaque mois ; le billet papier reste possible ; les parcours d'achat d'ÉTRAVE sont conçus pour des utilisateurs peu familiers du numérique et testés avec eux.

**L'intégration de l'inclusion à la gouvernance du SI** (b-1) : le comité qui pilote le système d'information (ou un comité du numérique responsable rattaché à la direction générale) se voit confier l'inclusion, la sobriété et l'éthique ; toute fermeture d'un canal ou tout nouveau service fait l'objet d'une analyse préalable de ses effets sur les habitants des îles ; l'association des habitants est consultée avant ces décisions ; les mesures sont présentées au Département, comme il le demande ; et un indicateur entre au tableau de bord du système d'information :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des départs hors saison de Quérel et de Sablonne précédés d'une vente assistée** | départs d'octobre à mars avec un guichet ouvert ou un agent présent dans l'heure qui précède / départs d'octobre à mars de ces deux ports × 100 | plannings des guichets et horaires des départs de la plateforme ÉTRAVE | mensuelle, d'octobre à mars | 100 % | social |

Les mêmes instances portent les bonnes pratiques du cycle de vie de la question 3.6 a : l'inclusion et la sobriété relèvent de la même gouvernance.

**Réponses tolérées**
- Autres bonnes pratiques justes : écoconception d'ÉTRAVE (parcours légers, service utilisable sur des équipements anciens, RGESN), mutualisation des tablettes entre les agents d'un même port, achat d'appareils reconditionnés, si elles s'appuient sur un constat ; la sobriété (renoncer aux bornes supplémentaires si les guichets restent ouverts) présentée comme une bonne pratique.
- Autres mesures d'accès justes : vente de billets dans un commerce ou à la mairie de chaque île, accompagnement des habitants à l'usage des bornes, ligne téléphonique dédiée aux habitants des îles ; deux mesures suffisent.
- Autres indicateurs complets : nombre de réclamations des habitants des îles liées à l'achat des billets (axe social) ; part des habitants des îles qui ont acheté un billet sans internet ; satisfaction des habitants des îles mesurée chaque année.
- Instance différente (comité de direction élargi, référent du numérique responsable), si elle a un mandat explicite et une place dans les décisions du SI.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou bonnes pratiques limitées aux gestes des utilisateurs (`ET-12`).
- *Inclusion traitée comme une action de communication, à côté de la gouvernance* — la durabilité doit être intégrée dans la gouvernance globale du SI, non ajoutée à la marge (`JUR-T11`).
- *Fermeture des guichets maintenue au nom du gain annoncé*, sans voir la contradiction avec la demande du Département et les constats de l'annexe 3.4 (`JUR-T08`).
- *Calcul d'empreinte ou chiffres de l'étude de l'ADEME et de l'Arcep cités* — non attendus ; *analyse juridique de la délégation de service public* — hors sujet.
- *Effacement des données oublié* dans la fin de vie des appareils.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Loi REEN | limitation du renouvellement des terminaux | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | service utilisable sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| Green IT et cycle de vie | durée de vie, mutualisation, réemploi, fin de vie, achats responsables | F14 § 3 et § 5 | notion de cours |
| Gouvernance du SI orientée vers la RSE | instance, inclusion, indicateurs intégrés au tableau de bord | F14 § 0 et § 8 ; F09 § 4 | notion de cours |
| RGPD | sécurité des données personnelles, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
