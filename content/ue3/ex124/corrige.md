# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 124 — Dossier 3 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F08 gestion des risques (§ 1, typologie ; § 2, cartographie, criticité et traitement ; § 3.4, positionnement par rapport au contrôle de gestion), F06 processus support (§ 7), F12 performance globale (§ 1, § 2, § 3.2, § 5), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (sept indicateurs de 2026, écarts aux cibles et cibles atteintes ; ventilations et indicateurs proposés en amélioration ; cotation des risques et écarts traduits en volumes : calculs divers recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Identification et typologie des risques d'exploitation, cotation de la criticité, cartographie et hiérarchie | `2.5.a` Identifier les risques rencontrés par l'organisation ; `2.5.b` Analyser les risques rencontrés par l'organisation | 1,5 |
| 3.2 Traitement des quatre risques majeurs au regard des dispositifs existants, actions hiérarchisées et responsables du suivi | `2.5.c` Mettre en œuvre les outils de gestion des risques ; `2.5.d` Élaborer des préconisations permettant de gérer les risques | 1 |
| 3.3 Analyse du processus de maintenance et d'énergie et préconisations reliées aux risques | `2.3.a` Analyser la situation de gestion ; `2.3.f` Élaborer des préconisations afin de mieux piloter la performance des activités hors production | 1 |
| 3.4 Indicateurs de 2026 et écarts aux cibles, interprétation par objectif et par partie prenante, pertinence et améliorations du tableau de bord | `3.3.a` Concevoir et mettre en œuvre des outils de pilotage de la performance globale ; `3.3.b` Interpréter les résultats obtenus ; `3.3.c` Élaborer des préconisations | 1,5 |
| 3.5 Note au directeur des finances (20 lignes au maximum) | `2.5.e` Produire une synthèse rédigée et structurée sur la gestion des risques ; `2.3.g` Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support ; `3.3.e` Produire une synthèse rédigée et structurée analysant la performance globale de l'organisation | 1 |
| **Dossier 3 – Maîtriser les risques d'exploitation et piloter la performance du service : criticité et traitement des risques, processus de maintenance et d'énergie, indicateurs de performance globale** | | **6** |

---

## DOSSIER 3 – MAÎTRISER LES RISQUES D'EXPLOITATION ET PILOTER LA PERFORMANCE DU SERVICE : CRITICITÉ ET TRAITEMENT DES RISQUES, PROCESSUS DE MAINTENANCE ET D'ÉNERGIE, INDICATEURS DE PERFORMANCE GLOBALE (6 points)

### 3.1 Identifier, classer, coter et hiérarchiser les risques d'exploitation du réseau (1,5 pt)

**Compétences visées :**
- `2.5.a` — Identifier les risques rencontrés par l'organisation (risques formulés comme des événements à partir des incidents de 2024 à 2026, typologie)
- `2.5.b` — Analyser les risques rencontrés par l'organisation (probabilité, gravité, criticité, cartographie, hiérarchie)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Au moins sept risques formulés comme des **événements** (cause, conséquence, objectif menacé) et classés par type : R1 panne du traitement de l'eau, R2 panne du chauffage des piscines anciennes, R3 noyade ou accident grave d'un baigneur, R6 chutes et blessures légères (opérationnels) ; R4 pénurie de maîtres-nageurs et fermetures de bassins (humain) ; R5 hausse du prix de l'énergie (financier) ; R7 fuites d'eau du bassin d'Aubresson (environnemental) ; R8 dégradation de l'image du service auprès des usagers (image) | 0,5 |
| 3.1-02 | Cotation justifiée par les échelles de l'annexe 3.1 (nombre d'événements de 2024 à 2026, conséquence la plus grave constatée) : criticités R4 **16**, R1 **12**, R2 **12**, R5 **9**, R3 **8**, R7 **8**, R8 **8**, R6 **4** | 0,5 |
| 3.1-03 | Cartographie probabilité × gravité et classement selon l'annexe 3.5 : **quatre risques majeurs** (R4, R1, R2, et R3 par la règle de la gravité 4 malgré une criticité de 8), trois significatifs (R5, R7, R8), un mineur (R6) ; hiérarchie et commentaire : les risques majeurs se concentrent sur le personnel et sur les deux piscines anciennes ; la criticité seule ferait passer la noyade derrière la hausse du prix de l'énergie, ce que la règle de gravité corrige | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **cartographie des risques**, c'est-à-dire un registre des risques coté (probabilité, gravité, criticité = probabilité × gravité) puis représenté dans une **matrice probabilité × gravité**, avec les seuils de l'annexe 3.5. Elle convient parce que la question demande d'identifier des risques hétérogènes (techniques, humains, financiers, environnementaux, d'image), de les rendre comparables et de les hiérarchiser pour décider où agir d'abord.
- Alternatives acceptées : un tableau des risques classé par criticité, sans matrice dessinée, s'il fait apparaître les zones ; un regroupement de R6 avec R3 (« accidents de baigneurs ») ou de R8 avec les risques de fermeture, si la cotation reste conforme aux échelles et que le candidat le justifie. Non accepté : une liste de thèmes (« risque technique », « risque humain ») sans événement ni cotation.

**Conventions rappelées** (annexes 3.1 et 3.5)

Probabilité : 1 = aucun événement de 2024 à 2026 ; 2 = 1 ou 2 ; 3 = 3 à 9 ; 4 = 10 ou plus, ou situation présente sans interruption. Gravité : niveau le plus élevé atteint, sur l'un des quatre critères (personnes, continuité, pertes ou surcoûts, image et environnement), par la conséquence la plus grave constatée ; noyade : gravité 4 retenue par la direction générale, événements = transports à l'hôpital. Criticité = probabilité × gravité. Majeur si criticité ≥ 12 ou gravité 4 ; significatif de 6 à 11 ; mineur ≤ 5.

**Calculs détaillés**

| Risque (événement) | Type | Événements 2024-2026 | P | Conséquence la plus grave constatée | G | Criticité | Classement |
|---|---|---|---:|---|---:|---:|---|
| R4 Pénurie de maîtres-nageurs : postes vacants, bassins fermés, séances scolaires annulées | humain | situation permanente (2, 5 puis 8 postes vacants) | 4 | 190 séances scolaires annulées et 156 000 € de recettes perdues en 2026 | 4 | **16** | majeur |
| R1 Panne du traitement de l'eau : bassin fermé jusqu'au retour à la normale | opérationnel | 3 + 4 + 6 = 13 | 4 | fermeture d'un bassin jusqu'à 5 jours (3 à 14 jours) | 3 | **12** | majeur |
| R2 Panne du chauffage d'une piscine ancienne : piscine fermée | opérationnel | 1 + 2 + 3 = 6 | 3 | Aubresson fermée 19 jours (plus de 14 jours) | 4 | **12** | majeur |
| R5 Hausse du prix de l'énergie : surcoût sur le budget | financier | 3 hausses | 3 | surcoût de 109 000 € (50 000 à 150 000 €) | 3 | **9** | significatif |
| R3 Noyade ou accident grave d'un baigneur | opérationnel | 2 transports à l'hôpital | 2 | gravité 4 retenue par la direction générale | 4 | **8** | **majeur** (gravité 4) |
| R7 Fuites d'eau du bassin d'Aubresson : eau et chaleur perdues | environnemental | situation permanente | 4 | 6 000 m³, soit 24 000 € ; gaspillage sur un site | 2 | **8** | significatif |
| R8 Dégradation de l'image du service : réclamations des usagers | image | 140 + 185 + 262 = 587 | 4 | réclamations d'usagers, sans mise en cause publique | 2 | **8** | significatif |
| R6 Chutes et blessures légères de baigneurs | opérationnel | 31 + 28 + 35 = 94 | 4 | soins sur place | 1 | **4** | mineur |

Cartographie (probabilité en colonnes, gravité en lignes ; criticité entre parenthèses) :

| Gravité \ Probabilité | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **4** | | **R3 (8)** | **R2 (12)** | **R4 (16)** |
| **3** | | | R5 (9) | **R1 (12)** |
| **2** | | | | R7 (8), R8 (8) |
| **1** | | | | R6 (4) |

Les risques majeurs sont en gras. Hiérarchie par criticité décroissante : R4 (16) ; R1 et R2 (12) ; R5 (9) ; R3, R7 et R8 (8) ; R6 (4). Ordre de traitement des risques majeurs : R4, R1, R2, R3 ; somme des criticités : 77.

**Réponse attendue**

*Concepts.* Un risque est un événement incertain qui, s'il survient, empêche l'organisation d'atteindre un de ses objectifs ; il s'énonce par sa cause et sa conséquence, non par un thème. La **criticité**, produit de la probabilité et de la gravité, rend comparables des risques de nature différente ; la **cartographie** les place dans une matrice probabilité × gravité et fait apparaître ceux à traiter en priorité. Les échelles et les seuils sont ceux retenus par l'agglomération (annexes 3.1 et 3.5).

*Identification et typologie.* Les incidents de 2024 à 2026 font apparaître huit risques. Quatre sont **opérationnels** : les pannes du traitement de l'eau (R1) et du chauffage (R2), qui ferment des bassins ou des piscines entières ; la noyade ou l'accident grave d'un baigneur (R3), annoncé par 36 interventions de secours en trois ans, dont deux transports à l'hôpital un samedi d'affluence ; les chutes légères (R6). La pénurie de maîtres-nageurs (R4) est un risque **humain** qui se traduit par 1 040 heures de fermeture de bassins en 2026, quatre fois plus qu'en 2024. La hausse du prix de l'énergie (R5) est un risque **financier** pour un budget plafonné. Les fuites d'Aubresson (R7) sont un risque **environnemental** (6 000 m³ d'eau perdus, chauffés puis rejetés). Enfin, les réclamations, en hausse de 87,14 % en deux ans (140 à 262), traduisent un risque d'**image** : 104 portent sur des fermetures non annoncées.

*Cotation et hiérarchie.* Quatre risques sont majeurs. La pénurie de maîtres-nageurs (16) est le seul risque à la fois permanent et de gravité maximale : elle ferme des bassins, annule 190 séances scolaires et coûte 156 000 € de recettes. Les pannes du traitement de l'eau et du chauffage (12) se concentrent sur Sauldraye et Aubresson. La noyade n'a qu'une criticité de 8, inférieure à celle de la hausse du prix de l'énergie : la règle de la gravité 4 la classe pourtant parmi les risques majeurs, car une atteinte grave à une personne ne se compense pas par une faible fréquence. Les risques significatifs (énergie, fuites, image) sont pour l'essentiel des conséquences des risques majeurs : les réclamations portent sur les fermetures et l'eau froide, les fuites et la surconsommation viennent des mêmes piscines anciennes.

**Conclusion** : la carte des risques du réseau a deux foyers, le manque de maîtres-nageurs et l'état des deux piscines anciennes ; c'est sur eux, et sur la sécurité des baigneurs, que doit porter le traitement. Les risques ne sont pas indépendants : la pénurie de personnel accroît aussi la tentation d'ouvrir un bassin avec un surveillant de moins, donc le risque de noyade.

**Réponses tolérées**
- R3 coté avec une probabilité de 1 (aucun accident grave survenu) ou de 4 (36 baigneurs sortis de l'eau), si le choix est dit : le risque reste majeur par sa gravité ; la criticité (4 ou 16) change, pas le classement.
- R5 coté avec une probabilité de 4 (« une hausse chaque année ») malgré la règle de l'annexe 3.1 (un événement par année, donc 3 événements) : moitié de la cotation de R5 seulement ; si le candidat le traite alors comme majeur, le traitement attendu reste un transfert partiel (part du prix fixée à l'avance) et une baisse des consommations.
- Un risque supplémentaire tiré des annexes (accident d'un agent d'entretien lors de la manipulation des produits de traitement, évoqué par un représentant du personnel ; dépendance envers l'entreprise d'entretien des chaudières) est accepté s'il est formulé et coté ; il ne remplace pas un des quatre risques majeurs.
- Matrice dessinée avec la gravité en colonnes et la probabilité en lignes.

**Erreurs fréquentes**
- `JUR-T02` — Lister des risques génériques (« risque technique », « risque social ») sans les faits du cas ni la conséquence pour le service.
- `JUR-T10` — Additionner la probabilité et la gravité, ou coter la gravité sur la conséquence la plus fréquente au lieu de la plus grave constatée.
- `JUR-T03` — Recopier le tableau des incidents sans en tirer de hiérarchie : oublier que la noyade est majeure malgré une criticité de 8, ou ne pas voir que les risques significatifs découlent des risques majeurs.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.5 (« cartographie des risques : les différents types de risques » ; « notion de criticité des risques ») ; guide p. 123 (« des nouveautés apparaissent ici avec les notions de cartographie et de criticité des risques ») | typologie, cartographie, criticité | [V] | F08 § 0, § 1, § 2 |
| Criticité = probabilité × gravité : pratique usuelle, sans auteur à citer | formule | [S] | F08 § 2.1 ; F13 § 6 |

---

### 3.2 Proposer le traitement des risques majeurs (1 pt)

**Compétences visées :**
- `2.5.c` — Mettre en œuvre les outils de gestion des risques (plan de traitement : éviter, réduire, transférer, accepter)
- `2.5.d` — Élaborer des préconisations permettant de gérer les risques (actions hiérarchisées selon la criticité, responsables, indicateurs de suivi)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Pour chacun des quatre risques majeurs, un mode de traitement justifié par les **limites des dispositifs existants** (annexe 3.2) : R4 réduire, avec un risque résiduel accepté et organisé ; R1 réduire ; R2 réduire et transférer en partie, éviter à terme ; R3 réduire et éviter les situations dangereuses, l'assurance ne transférant que les conséquences financières | 0,5 |
| 3.2-02 | Actions concrètes **hiérarchisées** (criticité, urgence, coût), avec un **responsable du suivi** et un indicateur de risque pour chacune ; la règle « aucun bassin ouvert sans l'effectif de surveillance prévu » est jugée immédiate malgré la criticité de 8 | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **plan de traitement des risques**, qui associe à chaque risque majeur une réponse (éviter, réduire, transférer, accepter), des actions, un responsable et un indicateur de risque, dans l'ordre de la cartographie. La question demande de partir des dispositifs existants : le traitement corrige leurs limites plutôt que d'empiler des mesures nouvelles.
- Alternatives acceptées : un plan présenté par horizon (immédiat, 2027, au-delà) plutôt que par risque ; un rattachement des actions aux composantes du référentiel COSO (2013), en complément seulement : le dispositif existant n'est pas l'objet de la question, son évaluation détaillée n'est pas attendue.

**Réponse attendue**

*Concepts.* Traiter un risque, c'est choisir entre l'**éviter** (renoncer à l'activité ou à la situation qui l'engendre), le **réduire** (prévention, qui diminue la probabilité, ou protection, qui diminue la gravité), le **transférer** (assurance, contrat qui fait supporter les conséquences par un tiers) ou l'**accepter** (le risque résiduel est connu et suivi). Le choix tient à la criticité, au coût de l'action et à ce qui est transférable : une atteinte à une personne ne l'est pas.

| Risque majeur (criticité) | Limites du dispositif existant | Mode de traitement | Actions, dans l'ordre | Responsable du suivi | Indicateur de risque |
|---|---|---|---|---|---|
| R4 Pénurie de maîtres-nageurs (16) | chaque chef de bassin décide seul de fermer ; fermetures décidées le jour même ; recrutements insuffisants | **réduire** la cause, **accepter** un risque résiduel organisé | 1. règle commune de priorité des créneaux (séances scolaires d'abord) et fermetures planifiées, annoncées aux écoles et aux usagers ; 2. affectation des maîtres-nageurs là où les bassins sont ouverts, entre piscines ; 3. plan de recrutement, de formation et de fidélisation (deuxième axe du plan) | Mme LAFORCADE (recrutement) et M. RIBAUTIER (règles de priorité) | heures de fermeture faute de maître-nageur ; séances scolaires annulées ; postes vacants |
| R1 Panne du traitement de l'eau (12) | aucun stock de pièces : trois jours d'attente par panne ; relevés sur fiches non consolidés | **réduire** | 1. stock de pièces critiques (pompes, appareils de traitement) pour Sauldraye et Aubresson ; 2. révision préventive des installations de traitement, réservée dans le planning ; 3. relevés de l'eau consolidés et transmis au responsable technique dès qu'une valeur dérive, avant la fermeture | responsable technique, sous l'autorité de M. RIBAUTIER | jours de fermeture de bassins pour qualité de l'eau ; délai de remise en service |
| R2 Panne du chauffage d'une piscine ancienne (12) | contrat d'entretien à 72 heures ouvrées, sans week-end ni pénalité ; pertes de recettes non assurées ; chaudière de quarante ans | **réduire**, **transférer** en partie, **éviter** à terme | 1. révision des chaudières avant l'hiver ; 2. renégociation du contrat : intervention sous 24 heures, week-end compris, pénalités de retard ; 3. solution de chauffage de secours en cas de panne longue ; 4. extension « pertes de recettes » à étudier (prime certaine de 38 000 € par an, indemnisation seulement au-delà de sept jours de fermeture) ; 5. à terme, décision sur l'avenir des piscines anciennes (premier axe du plan) | M. RIBAUTIER (maintenance) et M. CAUSSANEL (contrat et assurance) | jours de fermeture pour panne de chauffage ; délai d'intervention de l'entreprise |
| R3 Noyade ou accident grave d'un baigneur (8, gravité 4) | consignes de deux piscines non revues depuis 2019 ; aucune règle commune quand il manque un maître-nageur ; interventions de secours non analysées ; l'assurance ne couvre que les conséquences financières | **réduire** et **éviter** les situations dangereuses ; jamais accepté | 1. règle immédiate : aucun bassin ouvert sans l'effectif de surveillance prévu, quitte à fermer ; 2. consignes de surveillance revues selon un modèle commun, renforcées aux heures d'affluence du samedi ; 3. analyse commune de chaque intervention de secours et exercices de sauvetage plus fréquents | M. RIBAUTIER, avec les chefs de bassin | interventions de secours pour 100 000 entrées (3,90 en 2026) ; heures d'ouverture sans l'effectif prévu (zéro visé) |

*Hiérarchie.* L'ordre suit la criticité (R4, R1, R2, R3), mais le calendrier tient aussi au coût et à l'urgence : la règle de surveillance de R3 et la règle de priorité des créneaux de R4 ne coûtent presque rien et s'appliquent dès mai 2027 ; le stock de pièces et la renégociation du contrat des chaudières relèvent du budget de 2027 ; le recrutement et le sort des piscines anciennes dépendent des deux premiers axes du plan. Les risques significatifs sont traités ensuite : une part du prix de l'énergie fixée à l'avance transfère une partie de R5 au fournisseur ; la réparation des fuites d'Aubresson (R7) dépend de la décision sur cette piscine ; l'annonce des fermetures réduit les réclamations (R8).

**Conclusion** : le traitement porte d'abord sur les causes communes (manque de personnel, maintenance des piscines anciennes) ; l'assurance n'est qu'un complément, car elle ne rend ni un bassin ouvert ni la sécurité d'un baigneur.

**Réponses tolérées**
- R4 traité par le seul renvoi au recrutement, si le candidat organise le risque résiduel (priorités, annonce des fermetures) : la moitié de l'item 3.2-01 au plus sans cette organisation.
- Extension d'assurance recommandée ou écartée : les deux sont acceptés si le candidat compare la prime certaine à des pertes qui ne jouent qu'au-delà de sept jours et relie la décision à l'avenir des piscines anciennes.
- Fermeture d'Aubresson présentée comme le moyen d'éviter R2 et R7 : acceptée comme option, à condition de dire qu'elle relève du choix de l'offre du réseau et non du seul traitement des risques.

**Erreurs fréquentes**
- `JUR-T05` — Proposer des mesures sans responsable, sans coût ni indicateur : le plan de traitement doit pouvoir être piloté.
- `JUR-T01` — Réciter les quatre modes de traitement sans les appliquer aux dispositifs du cas, ou proposer d'« assurer » le risque de noyade.
- `JUR-T03` — Reprendre les limites de l'annexe 3.2 sans en tirer d'action.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.5 ; guide p. 123 : cartographie, plan de traitement, lien avec les processus et les dysfonctionnements | modes de traitement, préconisations hiérarchisées | [V] programme et guide ; [S] pour la typologie des réponses | F08 § 2.1 |
| COSO (2013) : activités de contrôle et pilotage du dispositif (complément facultatif) | rattachement des actions | [V] composantes ; [S] définition | F08 § 3 ; F13 § 6 |

---

### 3.3 Analyser le processus de maintenance et d'énergie et formuler des préconisations (1 pt)

**Compétences visées :**
- `2.3.a` — Analyser la situation de gestion (processus support : déroulement, acteurs, délais, maintenance préventive, consommations)
- `2.3.f` — Élaborer des préconisations afin de mieux piloter la performance des activités hors production

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Analyse de la situation de gestion appuyée sur les données (chiffres donnés à titre d'exemple, non exigés en totalité) : processus **curatif** et non piloté (demandes traitées dans l'ordre d'arrivée, maintenance préventive faite « lorsque les dépannages en laissent le temps », suivi limité au budget et aux factures annuelles) ; concentration sur les piscines anciennes (**85,00 %** des demandes urgentes, **90,00 %** des jours de fermeture technique, **48,58 %** de l'énergie pour **26,50 %** des surfaces de bassin) ; délais de **18** et **22 heures** contre un repère de 4 heures (réseau : **18 heures**) ; préventif de **30 %** et **20 %** contre 60 % ; cercle vicieux pannes → dépannages → préventif reporté → pannes | 0,5 |
| 3.3-02 | Préconisations reliées aux risques : priorisation écrite des demandes (R1, R2, R3) ; maintenance préventive protégée et stock de pièces critiques (R1, R2) ; contrat d'entreprise avec délai et pénalités (R2) ; relevés mensuels des consommations d'énergie et d'eau par piscine, repère en kWh par m² (R5, R7) ; achats regroupés des produits et part du prix de l'énergie fixée à l'avance (R5) ; quelques indicateurs du processus | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **représentation du processus** (enchaînement des activités, de la demande d'intervention au suivi, avec ses acteurs internes et externes), complétée d'**indicateurs de processus** comparés aux repères de l'agglomération (délai d'intervention, part de la maintenance préventive, jours de fermeture, consommations par m² de bassin). Le processus de maintenance et d'énergie est une activité de soutien : sa performance se lit dans ce qu'il permet au service (des bassins ouverts, une eau chaude et sûre), non dans son seul budget.
- Alternatives acceptées : un diagramme causes-effets (Ishikawa) des fermetures techniques, ou un classement des demandes urgentes par piscine (Pareto), s'ils conduisent aux mêmes préconisations.

**Calculs utiles** (non exigés en totalité ; données de l'annexe 3.3)

| Piscine | Part des demandes urgentes | Délai urgent (h) | Préventif | kWh par m² | kWh par entrée | m³ d'eau par m² |
|---|---:|---:|---:|---:|---:|---:|
| Brénavic | 12,50 % | 4 | 70 % | 3 000 | 16,30 | 15 |
| Sauldraye | 25,42 % | 18 | 30 % | 4 950 | 29,12 | 23 |
| Aubresson | 26,76 % | 22 | 20 % | 5 240 | 36,39 | 35 |
| Quercelles | 16,67 % | 6 | 60 % | 450 | 7,26 | 8 |
| Marsalève | 14,29 % | 10 | 60 % | 500 | 7,41 | 8 |
| **Réseau** | **22,86 %** | **18** | | | 19,80 | |

Délai moyen du réseau = (8 × 4 + 30 × 18 + 38 × 22 + 2 × 6 + 2 × 10) / 80 = 1 440 / 80 = 18 heures. Sauldraye et Aubresson : 68 demandes urgentes sur 80 (85,00 %), 90 jours de fermeture technique sur 100 (90,00 %), 3 945 000 kWh sur 8 120 000 (48,58 %) pour 775 m² de bassin sur 2 925 (26,50 %). Piscines couvertes : 7 695 000 kWh pour 2 025 m², soit 3 800 kWh par m².

**Réponse attendue**

*Concepts.* Un processus est un enchaînement d'activités qui transforme une demande en un résultat pour un client interne ou externe. Selon Porter (1985), la chaîne de valeur distingue les activités principales des activités de soutien, qui créent de la valeur en permettant les premières. Ici, la maintenance et l'énergie sont des activités de soutien : leur « client » est le bassin ouvert, à la bonne température et à une eau conforme aux valeurs retenues. Piloter ce processus, c'est mesurer ses résultats (disponibilité, délais, consommations) et pas seulement ses charges.

*Analyse de la situation de gestion.*
- **Un processus subi, sans règle de priorité.** Les demandes sont traitées dans l'ordre d'arrivée « sauf appel pressant » : une panne qui ferme un bassin peut attendre derrière une demande mineure. Le délai sur une demande urgente atteint 18 heures en moyenne, 22 heures à Aubresson, quand le repère est de 4 heures.
- **La maintenance curative chasse la préventive.** Le plan préventif est exécuté « lorsque les dépannages en laissent le temps » : 20 % de préventif à Aubresson, 30 % à Sauldraye, contre 70 % à Brénavic et un repère de 60 %. Moins de préventif signifie plus de pannes, donc plus de dépannages et encore moins de préventif : c'est l'origine de R1 et de R2.
- **Une charge concentrée sur deux piscines.** Sauldraye et Aubresson concentrent 85 % des demandes urgentes et 90 % des jours de fermeture technique, pour 26,50 % des surfaces de bassin ; elles consomment 48,58 % de l'énergie du réseau. Quatre personnes pour cinq piscines et 350 demandes passent l'essentiel de leur temps sur ces deux équipements.
- **Des achats dispersés et réactifs.** Les pièces sont commandées panne par panne (trois jours d'attente), chaque piscine achète ses produits de traitement, l'énergie est achetée à prix entièrement indexé (R5).
- **Un suivi qui ne voit rien à temps.** Les consommations sont connues une fois par an : une fuite comme celle d'Aubresson (35 m³ d'eau par m² de bassin, plus du double de Brénavic) peut durer trois ans (R7). Seul le budget de 775 000 € est suivi ; aucun délai, aucune disponibilité des bassins n'est mesuré. Le coût réel du processus apparaît dans les fermetures et les séances annulées plutôt que dans son budget.

*Préconisations.*
1. **Prioriser les demandes** par une règle écrite à trois niveaux : urgent (bassin fermé ou sécurité en jeu) traité en 4 heures, important (risque de fermeture) en 48 heures, programmable ensuite ; un registre unique tenu par le responsable technique (R1, R2, R3).
2. **Protéger la maintenance préventive** : créneaux réservés dans le planning de l'équipe, révisions programmées hors des périodes scolaires, révision des chaudières avant l'hiver, objectif de 60 % ; stock de pièces critiques pour les piscines anciennes (R1, R2). L'effort sur les piscines anciennes doit rester proportionné à leur avenir, décidé dans le premier axe du plan.
3. **Mieux faire faire** : contrat d'entretien des chaudières et du traitement de l'air avec un délai d'intervention de 24 heures, week-end compris, et des pénalités de retard (R2).
4. **Suivre les consommations** : relevé mensuel des compteurs d'énergie et d'eau de chaque piscine, rapporté aux m² de bassin et comparé au même mois de l'année précédente, pour détecter une fuite ou une dérive (R7) et suivre la sobriété ; achat groupé des produits de traitement ; une part du prix de l'énergie fixée à l'avance (R5).
5. **Mesurer le processus** chaque mois : délai d'intervention sur les demandes urgentes, jours de fermeture technique, part de la maintenance préventive, kWh et m³ par m² de bassin, par piscine.

**Conclusion** : le processus de maintenance et d'énergie conditionne directement la continuité du service et trois des quatre risques majeurs ; il doit passer d'une logique de dépannage à une logique de prévention mesurée, concentrée sur les piscines anciennes tant qu'elles restent ouvertes.

**Réponses tolérées**
- Préconisation d'un renfort de l'équipe technique centrale, si elle est chiffrée ou présentée comme une hypothèse et reliée aux délais.
- Externalisation complète de la maintenance proposée et argumentée (coût, maîtrise des délais, dépendance) : acceptée si le candidat en voit les limites.
- Le choix d'un outil numérique de gestion de la maintenance n'est pas attendu ; le candidat qui se borne à recommander un registre unique et des relevés réguliers a la totalité des points.

**Erreurs fréquentes**
- `JUR-T03` — Décrire les cinq étapes du processus sans les dysfonctionnements chiffrés ni leur lien avec les fermetures.
- `JUR-T05` — Préconiser des actions techniques sans indicateur de suivi, ou un suivi budgétaire sans lien avec le service rendu.
- `JUR-T07` — Plaquer un outil (quantité économique de commande, planning d'approvisionnement) qui ne répond pas à la question posée.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 (« exploitation dans divers processus » ; « élaborer des préconisations afin de mieux piloter la performance des activités hors production ») ; guide p. 121 (la distinction production / support dépend de l'organisation) | analyse et pilotage d'un processus support | [V] | F06 § 0, § 7 |
| Porter (1985), *Competitive Advantage* : activités principales et de soutien | chaîne de valeur | [S] | F13 § 1 |

---

### 3.4 Calculer, interpréter et apprécier les indicateurs de performance du service (1,5 pt)

**Compétences visées :**
- `3.3.a` — Concevoir et mettre en œuvre des outils de pilotage de la performance globale (indicateurs reliés aux objectifs des élus, formule, cible, sens)
- `3.3.b` — Interpréter les résultats obtenus (écarts aux cibles, objectifs, parties prenantes)
- `3.3.c` — Élaborer des préconisations (améliorations du tableau de bord)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Valeurs et écarts : coût net par entrée **11,71 €** (écart **− 0,29 €**, atteint) ; taux de couverture **30,43 %** (**+ 0,43** point, atteint) ; test de natation **80,00 %** (**− 10,00** points) ; heures d'ouverture au public **130,00 h** par semaine (**− 20,00 h**) ; énergie **19,80 kWh** par entrée (**− 0,20 kWh**, atteint) ; fermetures faute de personnel **1 040 h** (**+ 520 h**) ; absentéisme des maîtres-nageurs **8,20 %** (**+ 2,20** points) : **trois cibles atteintes sur sept** | 0,5 |
| 3.4-02 | Interprétation par objectif et par partie prenante : les trois cibles atteintes sont financières ou énergétiques, les quatre manquées touchent les habitants (ouverture, fermetures), les élèves (**80 %**, **55,00 %** dans le secteur d'Aubresson) et les agents ; le coût net tenu (**4 800 000 €**, au plafond) coexiste avec 1 040 heures de fermeture et 156 000 € de recettes perdues ; l'allègement des charges de personnel dû aux postes vacants est accepté s'il est présenté comme une hypothèse ; relations de cause à effet (pénurie et pannes → fermetures → apprentissage et accès dégradés, réclamations) | 0,5 |
| 3.4-03 | Pertinence et améliorations : **taux de couverture** et **énergie par entrée** mal reliés aux objectifs ; coût net par entrée seulement partiel (l'objectif porte sur le coût net total) ; objectif **continuité et sécurité de l'exploitation sans indicateur** ; deux ou trois améliorations ciblées, définies avec formule, cible et sens (par exemple kWh par m² de bassin des piscines couvertes, **3 800** en 2026 pour une trajectoire de **3 040** en 2032 ; jours de fermeture technique ou délai d'intervention ; réussite au test par secteur) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : un **tableau de bord stratégique de la performance globale** adapté à un service public : chaque indicateur doit être rattaché à un objectif des élus, avoir une formule, une cible, un sens attendu, et être lu au regard des parties prenantes. Le Balanced Scorecard (Kaplan et Norton, 1992) fournit la grille : dans une organisation publique, la mission (élèves, habitants) passe en tête, l'axe financier devient une contrainte, les processus internes portent la continuité et l'énergie, l'apprentissage organisationnel porte les agents. Selon Freeman (1984), une partie prenante est un acteur qui peut affecter les objectifs de l'organisation ou être affecté par leur réalisation : habitants, élèves, élus et agents jugent chacun le service sur des indicateurs différents.
- Alternatives acceptées : une lecture par les trois dimensions de la performance globale (économique, sociale, environnementale) complétée de la dimension « service rendu » ; le navigateur de Skandia (Edvinsson, 1997), si l'humain est placé au centre et relié aux fermetures. Non accepté : une liste d'indicateurs nouveaux sans lien avec les objectifs des élus.

**Conventions rappelées** (annexe 3.5)

Valeur = numérateur / dénominateur (× 100 pour un taux ou une part) ; écart à la cible = valeur − cible ; cible atteinte si la valeur est au moins égale à la cible (sens à la hausse) ou au plus égale (sens à la baisse) ; coûts par entrée au centime, pourcentages, heures par semaine et kWh par entrée à deux décimales.

**Calculs détaillés**

| Indicateur (objectif visé) | Calcul | Valeur 2026 | Cible 2027 | Écart à la cible | Cible atteinte |
|---|---|---:|---:|---:|---|
| Coût net par entrée (maîtrise du coût net) | (6 900 000 − 2 100 000) / 410 000 | 11,71 € | ≤ 12,00 € | − 0,29 € | oui |
| Taux de couverture (maîtrise du coût net) | 2 100 000 / 6 900 000 × 100 | 30,43 % | ≥ 30 % | + 0,43 point | oui |
| Test de natation réussi (apprentissage) | 768 / 960 × 100 | 80,00 % | ≥ 90 % | − 10,00 points | non |
| Heures d'ouverture au public par semaine (accès de tous) | 5 980 / 46 | 130,00 h | ≥ 150 h | − 20,00 h | non |
| Énergie par entrée (sobriété énergétique) | 8 120 000 / 410 000 | 19,80 kWh | ≤ 20 kWh | − 0,20 kWh | oui |
| Fermetures de bassins faute de personnel (accès de tous) | donnée | 1 040 h | ≤ 520 h | + 520 h | non |
| Absentéisme des maîtres-nageurs (conditions de travail) | 738 / 9 000 × 100 | 8,20 % | ≤ 6 % | + 2,20 points | non |

Compléments utiles à l'interprétation (non exigés en totalité) : réussite au test par secteur : Brénavic **88,00 %**, Sauldraye **85,00 %**, Aubresson **55,00 %**, communes rurales du sud **73,00 %** (**83,57 %** hors secteur d'Aubresson) ; **96** élèves de plus auraient dû réussir le test pour atteindre 90 % ; **920** heures d'ouverture au public manquent sur l'année (20 × 46) ; énergie par entrée : **16,30 kWh** à Brénavic, **29,12** à Sauldraye, **36,39** à Aubresson, environ 7,3 à 7,4 dans les piscines d'été ; à consommation inchangée, 10 % d'entrées de plus feraient tomber l'indicateur à **18,00 kWh** ; coût net de **4 800 000 €**, égal au plafond ; **3,90** interventions de secours pour 100 000 entrées.

**Réponse attendue**

*Concepts.* La performance globale d'un service public ne se réduit pas à son coût : elle mesure aussi le service rendu aux usagers, les effets sur les agents et sur l'environnement. Un indicateur clé de performance n'a de sens que rattaché à un objectif, avec une formule, une cible et un sens attendu ; une liste d'indicateurs faciles à calculer ne fait pas un tableau de bord stratégique.

*Interprétation par objectif et par partie prenante.*
- **Élus (maîtrise du coût net)** : les deux indicateurs financiers atteignent leur cible (11,71 € par entrée, 30,43 % de couverture) et le coût net, 4 800 000 €, est exactement au plafond, sans aucune marge. Ce résultat ne dit rien du service rendu : il est atteint alors que huit postes vacants ferment des bassins et font perdre 156 000 € de recettes (annexe 3.1) ; le dossier ne chiffre pas les rémunérations non versées sur ces postes, si bien que l'effet net des postes vacants sur le coût net reste à établir.
- **Habitants (accès de tous)** : 130 heures d'ouverture au public par semaine au lieu de 150, et deux fois trop d'heures de fermeture faute de personnel (1 040 au lieu de 520). À la question de la vice-présidente, « la piscine est-elle ouverte quand ils viennent ? », la réponse est trop souvent non : les 262 réclamations portent d'abord sur des fermetures non annoncées.
- **Élèves et familles (apprentissage)** : 80 % des élèves réussissent le test, pour une cible de 90 % et un objectif de « chaque enfant ». La moyenne masque l'essentiel : 55 % seulement dans le secteur d'Aubresson, la piscine la plus souvent fermée, et 73 % dans les communes rurales du sud.
- **Agents (conditions de travail)** : 8,20 % d'absentéisme chez les maîtres-nageurs, 2,20 points au-dessus de la cible ; le sous-effectif alourdit les plannings, ce qui accroît les absences et les départs, donc le sous-effectif.
- **Sobriété** : la cible de 20 kWh par entrée est atteinte (19,80), mais cet indicateur est trompeur (ci-dessous).

*Relations de cause à effet.* Le manque de maîtres-nageurs et les pannes des piscines anciennes ferment des bassins ; les fermetures réduisent les heures ouvertes, les séances scolaires et la réussite au test, et nourrissent les réclamations ; les postes vacants allègent peut-être aussi les charges de personnel (hypothèse : le dossier ne chiffre pas les rémunérations non versées), ce qui pourrait flatter les indicateurs financiers. Les trois cibles atteintes sont celles des indicateurs les moins bien reliés aux objectifs.

*Pertinence des indicateurs.*
- **Bien reliés** : le test de natation (apprentissage), les heures d'ouverture au public et les fermetures faute de personnel (accès de tous), l'absentéisme (conditions de travail), sous réserve de l'étendre aux autres agents, notamment ceux de l'entretien, qui manipulent les produits de traitement.
- **Partiellement relié** : le coût net par entrée baisse dès que la fréquentation monte, même si le coût net total augmente ; or l'objectif des élus porte sur le coût net total (4 800 000 €).
- **Mal reliés** : le **taux de couverture** ne correspond à aucun objectif des élus et peut s'améliorer par une hausse des tarifs, contraire à l'accès de tous ; l'**énergie par entrée** dépend de la fréquentation et mêle des piscines d'été peu consommatrices à des piscines couvertes anciennes très consommatrices (36,39 kWh par entrée à Aubresson) : 10 % d'entrées de plus la feraient tomber à 18,00 kWh sans un seul kWh économisé, alors que l'objectif porte sur les kWh par m² des piscines couvertes.
- **Objectif sans indicateur** : la **continuité et la sécurité de l'exploitation**, cœur du troisième axe du plan, n'est suivie par aucun indicateur, alors que la cartographie (question 3.1) en fait la première source de risques majeurs.

*Améliorations ciblées du tableau de bord* (deux ou trois attendues) :
1. Remplacer l'énergie par entrée par l'**énergie par m² de bassin des piscines couvertes** = kWh des piscines couvertes / m² de bassin couverts : **3 800 kWh** en 2026 ; cible de 2032 : 3 040 kWh (− 20 %), avec un jalon annuel ; à suivre à la baisse, par piscine.
2. Ajouter un indicateur de **continuité et de sécurité** : jours de fermeture technique (100 en 2026, dont 90 à Sauldraye et à Aubresson) ou part des demandes urgentes traitées en 4 heures, à la baisse pour le premier, à la hausse pour le second ; et, comme indicateur de risque, les interventions de secours pour 100 000 entrées (3,90 en 2026), chacune analysée.
3. Remplacer le taux de couverture par le **coût net du réseau rapporté au plafond** (4 800 000 / 4 800 000 = 100 % en 2026, au plus 100 %) et **ventiler la réussite au test par secteur**, pour que l'objectif « chaque enfant » ne soit pas masqué par la moyenne.

**Conclusion** : tel qu'il est proposé, le tableau de bord donnerait aux élus une image favorable (coût tenu, énergie maîtrisée) d'un service qui manque ses objectifs envers les habitants, les élèves et les agents. Recentré sur les objectifs des élus, complété d'un indicateur de continuité et de sécurité et d'un indicateur d'énergie par m², il relierait la performance du service à la carte des risques.

**Réponses tolérées**
- Heures de fermeture faute de personnel rattachées aux conditions de travail ou au deuxième axe du plan plutôt qu'à l'accès de tous, si le lien avec le service rendu est dit.
- Taux de couverture conservé comme indicateur d'information, non piloté, si le candidat signale son conflit avec l'accès de tous.
- Taux de réalisation (valeur / cible) présenté en plus de l'écart : accepté.
- Toute autre amélioration définie par une formule, une cible et un sens, et reliée à un objectif (part des séances scolaires assurées, réclamations pour 10 000 entrées, absentéisme de tous les agents).

**Erreurs fréquentes**
- `JUR-T10` — Écart calculé dans le mauvais sens, ou cible déclarée « atteinte » pour un indicateur à la baisse dont la valeur dépasse la cible.
- `JUR-G02` — Constater les écarts sans les relier aux causes (pénurie, pannes) ni aux objectifs des élus.
- `JUR-T05` — Proposer une liste d'indicateurs nouveaux sans formule, sans cible ni lien avec les objectifs et les parties prenantes.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide p. 126 : KPI « étudiés en référence aux facteurs clés de succès » ; pas de « listes d'indicateurs à la Prévert » ; aspects non financiers rattachés aux parties prenantes | conception et critique des indicateurs | [V] | F12 § 0, § 2 |
| Kaplan et Norton (1992), « The Balanced Scorecard—Measures that Drive Performance », *HBR* | grille du tableau de bord, adaptation aux organisations publiques | [V] titre ; [S] adaptation | F12 § 3.2 ; F13 § 7 |
| Edvinsson (1997) : navigateur de Skandia | alternative acceptée | [S] | F12 § 3.3 ; F13 § 7 |
| Freeman (1984), *Strategic Management: A Stakeholder Approach* | parties prenantes | [S] | F12 § 5 ; F13 § 3 |

---

### 3.5 Note à M. Julien CAUSSANEL (20 lignes au maximum) (1 pt)

**Compétences visées :**
- `2.5.e` — Produire une synthèse rédigée et structurée sur la gestion des risques
- `2.3.g` — Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support
- `3.3.e` — Produire une synthèse rédigée et structurée analysant la performance globale de l'organisation

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Contenu : la note **relie** les trois volets avec les faits chiffrés (quatre risques majeurs, dont la pénurie à 16 et les pannes à 12 ; processus curatif, 18 heures de délai et 85 % des urgences sur les piscines anciennes ; trois cibles atteintes sur sept, toutes sur les indicateurs mal ou partiellement reliés, objectif de continuité sans indicateur) | 0,5 |
| 3.5-02 | Priorités de 2027 hiérarchisées et faisables (règle de surveillance et priorité des créneaux, maintenance préventive et contrat des chaudières, suivi mensuel des consommations, tableau de bord révisé) ; forme : destinataire et objet, structure visible, 20 lignes au maximum, conclusion qui prend position | 0,5 |

**Réponse attendue** (exemple de note, 20 lignes)

> **À** : M. Julien CAUSSANEL, directeur des finances — **Objet** : risques, maintenance et indicateurs du réseau ; priorités de 2027
>
> **1. Des risques concentrés.** Quatre risques sur huit sont majeurs : la pénurie de maîtres-nageurs (criticité 16 ; 1 040 heures de bassins fermés, 190 séances scolaires annulées en 2026), les pannes du traitement de l'eau et du chauffage des piscines anciennes (12), la noyade, majeure par sa gravité. Réclamations, fuites et surcoûts en découlent.
>
> **2. Une maintenance qui subit.** Les demandes ne sont pas priorisées et le préventif cède aux dépannages (20 % et 30 % à Aubresson et Sauldraye, 60 % visés) : une urgence attend 18 heures au lieu de 4. Les piscines anciennes font 85 % des urgences et 48,58 % de l'énergie, mesurée une fois par an.
>
> **3. Des indicateurs à recentrer.** Trois cibles sur sept sont atteintes, celles des indicateurs les moins bien reliés aux objectifs (coût par entrée, couverture, énergie par entrée) ; accès, apprentissage (80 %, 55 % à Aubresson) et agents manquent leur cible ; la continuité n'a pas d'indicateur. Le coût net est tenu, mais au prix de bassins fermés.
>
> **Priorités de 2027.** Dès mai, aucun bassin ne doit ouvrir sans l'effectif de surveillance prévu, et une priorité commune des créneaux s'applique. Le budget de 2027 finance un stock de pièces, un préventif protégé, un contrat des chaudières à 24 heures avec pénalités et des relevés mensuels des consommations. En juin, les élus reçoivent un tableau de bord révisé (kWh par m², jours de fermeture technique, test par secteur, coût net rapporté au plafond).
>
> Ces mesures coûtent peu au regard des fermetures évitées : je vous propose de les présenter aux élus avec la cartographie.

**Grille de notation** : la note qui énumère les trois volets sans les relier, ou sans chiffres, obtient au plus la moitié de 3.5-01 ; une note de plus de 20 lignes perd la moitié de 3.5-02.

**Réponses tolérées**
- Note organisée par priorité (immédiat, 2027, au-delà) plutôt que par volet, si les trois volets sont reliés.
- Priorités chiffrées autrement (prime d'assurance, coût du stock de pièces posé en hypothèse), si l'hypothèse est dite.

**Erreurs fréquentes**
- `JUR-T04` — Synthèse sans conclusion ni prise de position, qui juxtapose les résultats des questions précédentes.
- `JUR-T06` — Longueur dépassée, absence de structure, style télégraphique.
- `JUR-G04` — Oublier le fil rouge du sujet : le service accessible à tous et l'apprentissage de la natation sous un coût net plafonné.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, parties 2.3, 2.5 et 3.3 : synthèses rédigées et structurées ; guide p. 113 (synthèse bornée) | forme de la note | [V] | F06 § 0 ; F08 § 0 ; F12 § 0 |
