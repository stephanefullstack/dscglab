# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 67 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 3, schéma directeur et portefeuille ; § 6, tableau de bord du SI), F02 gouvernance et référentiels (§ 6, comitologie), F03 architecture et urbanisation (§ 2, processus), F04 ESN et contrats (§ 3, niveaux de service et pénalités ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 6, risques de la relation), F05 projets et changement (§ 3, cahier des charges ; § 4, planification et chemin critique, avec la méthode de calcul de `ue3/fiches/F05_projets.md` § 1 et § 9 ; § 5, risques ; § 6, qualité, recette, mise en production, maintenance), F06 connaissances (§ 2, dispositif : architecture fonctionnelle, gouvernance, appropriation ; § 3, GED), glossaire, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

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
