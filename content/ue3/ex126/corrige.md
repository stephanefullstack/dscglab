# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 126 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F04 pilotage des processus de production, F05 pilotage des projets, F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (planning sans contrainte, trois ordres de l'équipe de maçons fumistes et planning retenu ; budget hebdomadaire et courbe en S ; replanification à la fin de la semaine 8, avec et sans le retard de livraison ; programme du four n° 1 sous la contrainte de la capacité de fusion, avec et sans la demande complète du client n° 2 ; suivi des coûts, coût à terminaison et lecture du budget : calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Planning tiré du compte rendu sans la contrainte (dates, marges, chemin critique, reprise en semaine 19) ; ordre de l'équipe unique justifié, planning retenu, reprise en semaine 21, nouveau chemin critique | `2.2.b` Élaborer la planification du projet | 1,5 |
| 2.2 Budget par tâche et par semaine selon le planning retenu, budget cumulé en k€ et en pourcentage ; profil de la courbe en S | `2.2.a` Concevoir le plan de financement d'un projet | 1 |
| 2.3 Coûts réels et budget à date par tâche ; coût à terminaison par le reste à faire réestimé et écart ; nouvelle semaine de reprise ; causes, conséquences, risques et actions correctives | `2.2.c` Réaliser un suivi de l'avancement et des coûts du projet ; `2.2.d` Analyser les résultats obtenus | 1,5 |
| 2.4 Programme du four n° 1 sous la contrainte de la capacité de fusion (marge par tonne, minimums contractuels), comparaison avec le classement par marge par millier ; conséquences pour les clients et ajustements | `2.1.b` Sélectionner des outils de gestion adaptés au contexte ; `2.1.d` Évaluer les résultats obtenus | 1,5 |
| 2.5 Note au directeur industriel (20 lignes au maximum) | `2.2.e` Produire une synthèse rédigée et structurée concernant le pilotage du projet ; `2.1.f` Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production | 1,5 |
| **Dossier 2 – Réussir la réfection du four n° 2 : planification sous contrainte d'équipe, budget et suivi des coûts, programme de production pendant l'arrêt** | | **7** |

---

## DOSSIER 2 – RÉUSSIR LA RÉFECTION DU FOUR N° 2 : PLANIFICATION SOUS CONTRAINTE D'ÉQUIPE, BUDGET ET SUIVI DES COÛTS, PROGRAMME DE PRODUCTION PENDANT L'ARRÊT (7 points)

### 2.1 Établir le planning du chantier, puis intégrer la contrainte de l'équipe de maçons fumistes (1,5 pt)

**Compétence visée :**
- `2.2.b` — Élaborer la planification du projet (diagramme construit à partir d'un texte, tâches, durées, marges, ressources, chemin critique)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Concepts présentés (antériorité, dates au plus tôt et au plus tard, marge totale, chemin critique, ressource partagée) ; antériorités tirées du texte : B après A ; C et D après B ; **E après C** ; F après C ; G après D ; **H après E, F et G** ; I après H ; **J après A** ; **K après I et J** ; réseau ou diagramme de Gantt cohérent | 0,5 |
| 2.1-02 | Sans la contrainte : semaines de début et de fin au plus tôt et au plus tard (tableau ci-dessous), marges totales D 3, E 1, G 3, J 8, les autres nulles ; chemin critique **A-B-C-F-H-I-K**, fin en semaine 18, **reprise le lundi de la semaine 19 (8 mai 2028)** | 0,5 |
| 2.1-03 | Contrainte : les trois ordres possibles (E après C) comparés ou ordre justifié par les successeurs : **C, D, E** (reprise semaine 21) préféré à D, C, E (semaine 22) et à C, E, D (semaine 23) ; planning retenu, **reprise le lundi de la semaine 21 (22 mai 2028)**, deux semaines de plus ; nouveau chemin critique **A-B-C-D-E-H-I-K**, marges F 2, G 1, J 10 | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **réseau des antériorités**, parcouru en avant pour les dates au plus tôt et en arrière, depuis la fin du chantier, pour les dates au plus tard, puis le **diagramme de Gantt**, qui place les tâches sur les semaines et fait voir l'occupation de l'équipe de maçons fumistes. Le compte rendu doit d'abord être transformé en tableau des antériorités : le programme attend des diagrammes construits « à partir de données brutes (textes) ».
- La contrainte de l'équipe unique se traite en **ajoutant des antériorités** entre les trois ouvrages qu'elle réalise : choisir un ordre revient à rendre chaque ouvrage prédécesseur du suivant, puis à recalculer le réseau. Comme E suit forcément C, seuls trois ordres sont possibles.
- Alternatives acceptées : réseau en tâches sur les nœuds ou sur les flèches (tâches fictives correctement placées) ; dates comptées à partir de 0 (A de 0 à 2) au lieu des numéros de semaine, si l'écriture est cohérente ; Gantt seul s'il porte les dates au plus tard et les marges ; ordre justifié par un raisonnement sur les successeurs sans calculer les trois plannings.

**Réponse attendue**

*Concepts (2.1-01).* Planifier le chantier, c'est fixer la semaine de chaque tâche compte tenu de ses antériorités et des ressources disponibles. La **date au plus tôt** d'une tâche est la semaine qui suit la fin de son dernier prédécesseur ; sa **date au plus tard** est la dernière semaine où elle peut commencer sans retarder la reprise. La **marge totale** mesure le retard qu'une tâche peut prendre sans retarder la fin du chantier ; le **chemin critique**, formé des tâches sans marge, fixe la durée de l'arrêt. Une **ressource unique** (ici l'équipe de maçons fumistes) interdit à plusieurs tâches de se dérouler en même temps : elle impose un ordre, donc des antériorités supplémentaires, et peut allonger le projet.

*Application sans la contrainte (2.1-02).* Semaines numérotées de 1 ; une tâche commencée en semaine *s* et de durée *d* occupe les semaines *s* à *s* + *d* − 1.

| Tâche | Durée | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale |
|---|---:|---|---:|---:|---:|---:|---:|
| A Vidange et refroidissement | 2 | — | 1 | 2 | 1 | 2 | **0** |
| B Démolition | 2 | A | 3 | 4 | 3 | 4 | **0** |
| C Cuve | 4 | B | 5 | 8 | 5 | 8 | **0** |
| D Régénérateurs | 3 | B | 5 | 7 | 8 | 10 | 3 |
| E Voûte | 3 | C | 9 | 11 | 10 | 12 | 1 |
| F Chauffage électrique d'appoint | 4 | C | 9 | 12 | 9 | 12 | **0** |
| G Brûleurs et raccordement | 2 | D | 8 | 9 | 11 | 12 | 3 |
| H Contrôles | 1 | E, F, G | 13 | 13 | 13 | 13 | **0** |
| I Montée en température | 3 | H | 14 | 16 | 14 | 16 | **0** |
| J Révision des machines de formage | 6 | A | 3 | 8 | 11 | 16 | 8 |
| K Remise en verre et réglage | 2 | I, J | 17 | 18 | 17 | 18 | **0** |

Chemins : A-B-C-F-H-I-K = 18 semaines (critique) ; A-B-C-E-H-I-K = 17 ; A-B-D-G-H-I-K = 15 ; A-J-K = 10. Le chantier dure **18 semaines** : la production reprendrait le **lundi 8 mai 2028 (semaine 19)**. Mais ce planning fait travailler l'équipe de maçons fumistes sur la cuve et les régénérateurs en même temps (semaines 5 à 7) : il est **irréalisable** avec une seule équipe.

*Application avec la contrainte (2.1-03).* E ne peut venir qu'après C ; trois ordres sont possibles :

| Ordre de l'équipe | Semaines des trois ouvrages | Début des contrôles (H) | Reprise |
|---|---|---:|---:|
| **C, D, E** | C 5-8, D 9-11, E 12-14 ; F 9-12, G 12-13 | 15 | **semaine 21** |
| D, C, E | D 5-7, C 8-11, E 12-14 ; F 12-15, G 8-9 | 16 | semaine 22 |
| C, E, D | C 5-8, E 9-11, D 12-14 ; F 9-12, G 15-16 | 17 | semaine 23 |

Justification : la cuve doit passer **en premier** car deux tâches l'attendent, dont le chauffage électrique d'appoint (4 semaines), la plus longue des tâches qui suivent un ouvrage ; la voûte doit passer **en dernier** car seuls les contrôles la suivent ; les régénérateurs se placent entre les deux, et la pose des brûleurs (2 semaines) se fait pendant la voûte (3 semaines).

| Tâche (planning retenu) | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale |
|---|---:|---:|---:|---:|---:|
| A | 1 | 2 | 1 | 2 | **0** |
| B | 3 | 4 | 3 | 4 | **0** |
| C | 5 | 8 | 5 | 8 | **0** |
| D | 9 | 11 | 9 | 11 | **0** |
| E | 12 | 14 | 12 | 14 | **0** |
| F | 9 | 12 | 11 | 14 | 2 |
| G | 12 | 13 | 13 | 14 | 1 |
| H | 15 | 15 | 15 | 15 | **0** |
| I | 16 | 18 | 16 | 18 | **0** |
| J | 3 | 8 | 13 | 18 | 10 |
| K | 19 | 20 | 19 | 20 | **0** |

Diagramme de Gantt du planning retenu (■ = semaine occupée au plus tôt) :

| Tâche | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | ■ | ■ | | | | | | | | | | | | | | | | | | |
| B | | | ■ | ■ | | | | | | | | | | | | | | | | |
| C (équipe) | | | | | ■ | ■ | ■ | ■ | | | | | | | | | | | | |
| D (équipe) | | | | | | | | | ■ | ■ | ■ | | | | | | | | | |
| E (équipe) | | | | | | | | | | | | ■ | ■ | ■ | | | | | | |
| F | | | | | | | | | ■ | ■ | ■ | ■ | | | | | | | | |
| G | | | | | | | | | | | | ■ | ■ | | | | | | | |
| H | | | | | | | | | | | | | | | ■ | | | | | |
| I | | | | | | | | | | | | | | | | ■ | ■ | ■ | | |
| J | | | ■ | ■ | ■ | ■ | ■ | ■ | | | | | | | | | | | | |
| K | | | | | | | | | | | | | | | | | | | ■ | ■ |

Le chantier dure **20 semaines** : la production du four n° 2 reprend le **lundi 22 mai 2028 (semaine 21)**, deux semaines plus tard que sans la contrainte. Le nouveau chemin critique **A-B-C-D-E-H-I-K** passe par les trois ouvrages de l'équipe : c'est la ressource rare du chantier, et tout retard sur l'un d'eux décale la reprise. Le chauffage électrique (2 semaines de marge) et les brûleurs (1 semaine) sont presque critiques ; la révision des machines (10 semaines) a une large marge. L'ordre observé sur le chantier (annexe 2.3) confirme ce choix ; la note est attribuée à la justification. Conclusion : l'ordre cuve, régénérateurs, voûte est le seul qui limite l'allongement à deux semaines ; le pilotage du chantier se concentre sur l'équipe de maçons fumistes.

**Réponses tolérées**
- Dates comptées à partir de 0 (fin du chantier à la date 18, puis 20), si la reprise est bien située le 8 mai, puis le 22 mai 2028.
- Ordre C, D, E justifié par le raisonnement sur les successeurs, sans le calcul des deux autres ordres.
- Marges libres calculées en plus, si elles sont justes (sans le planning retenu : E 1, G 3, J 8 ; avec : F 2, G 1, J 10).

**Erreurs fréquentes**
- `JUR-T10` — Oublier une antériorité multiple (H après E, F **et** G ; K après I **et** J) ou faire suivre J de B au lieu de A ; calculer les dates au plus tard sans repartir de la fin du chantier.
- `JUR-T07` — Dessiner un Gantt où l'équipe de maçons fumistes travaille sur deux ouvrages à la fois, sans voir qu'il est irréalisable ; ordonner les trois ouvrages sans justification.
- `JUR-T02` — Donner une durée sans la traduire en date de reprise (8 mai, puis 22 mai 2028), dont dépend le service des maisons clientes.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-801 : diagrammes « à partir de données brutes (textes) » ; Gantt, marges, ressources, chemin critique) | planning | [V] | F05 § 0, § 4 |
| `ue3/00_LISEZMOI.md`, conventions d'ordonnancement et de budget (périodes numérotées de 1) | dates, marges | [V] | F05 § 1 |
| Diagramme de Gantt (Henry L. Gantt, années 1910) | lecture calendaire | [V] programme ; [S] origine | F13 § 8 |

---

### 2.2 Établir le budget du chantier par semaine et la courbe en S (1 pt)

**Compétence visée :**
- `2.2.a` — Concevoir le plan de financement d'un projet (budget du projet : coûts par tâche et par période)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Coût par tâche (A 60 ; B 240 ; C 1 680 dont réfractaires 1 200 ; D 1 080 dont 720 ; E 1 200 dont 840 ; F 320 ; G 160 ; H 40 ; I 270 ; J 180 ; K 120 ; total **5 350 k€**) ; répartition par semaine selon le planning retenu, réfractaires en semaines 5, 9 et 12 (tableau ci-dessous) | 0,5 |
| 2.2-02 | Budget cumulé en k€ et en pourcentage (40,37 % à la fin de la semaine 8, 91,96 % à la fin de la semaine 14) ; lecture : courbe en marches d'escalier aux trois livraisons de réfractaires (51,59 % du budget, 63,36 % du budget en trois semaines), puis queue de chantier peu coûteuse ; conséquences pour le suivi (comparer à date, à la bonne semaine) et pour la trésorerie | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **budget du projet par période** (coût de chaque tâche réparti sur ses semaines selon la règle de l'annexe 2.2) et la **courbe en S** du budget cumulé, qui servira de référence au suivi des coûts.
- Alternatives acceptées : tableau par tâche et par semaine ou tableau des seuls totaux hebdomadaires, s'il est justifié ; courbe tracée ou décrite.

**Réponse attendue**

*Concepts.* Le budget d'un projet affecte à chaque période les coûts des tâches qui s'y déroulent ; son cumul, la **courbe en S**, représente les coûts prévus à chaque date. Il sert à prévoir les décaissements et à mesurer, en cours de chantier, les écarts entre coûts réels et coûts prévus à la même date.

*Application (k€).*

| Semaine | Tâches imputées | Budget de la semaine | Budget cumulé | Cumul en % |
|---:|---|---:|---:|---:|
| 1 | A 30 | 30 | 30 | 0,56 |
| 2 | A 30 | 30 | 60 | 1,12 |
| 3 | B 120, J 30 | 150 | 210 | 3,93 |
| 4 | B 120, J 30 | 150 | 360 | 6,73 |
| 5 | C 120 + réfractaires 1 200, J 30 | 1 350 | 1 710 | 31,96 |
| 6 | C 120, J 30 | 150 | 1 860 | 34,77 |
| 7 | C 120, J 30 | 150 | 2 010 | 37,57 |
| 8 | C 120, J 30 | 150 | 2 160 | 40,37 |
| 9 | D 120 + réfractaires 720, F 80 | 920 | 3 080 | 57,57 |
| 10 | D 120, F 80 | 200 | 3 280 | 61,31 |
| 11 | D 120, F 80 | 200 | 3 480 | 65,05 |
| 12 | E 120 + réfractaires 840, F 80, G 80 | 1 120 | 4 600 | 85,98 |
| 13 | E 120, G 80 | 200 | 4 800 | 89,72 |
| 14 | E 120 | 120 | 4 920 | 91,96 |
| 15 | H 40 | 40 | 4 960 | 92,71 |
| 16 | I 90 | 90 | 5 050 | 94,39 |
| 17 | I 90 | 90 | 5 140 | 96,07 |
| 18 | I 90 | 90 | 5 230 | 97,76 |
| 19 | K 60 | 60 | 5 290 | 98,88 |
| 20 | K 60 | 60 | 5 350 | 100,00 |

*Lecture (2.2-02).* La courbe n'a pas la forme régulière d'un S : elle monte **par marches** aux semaines 5, 9 et 12, où sont facturés les réfractaires (2 760 k€, **51,59 %** du budget) ; ces trois semaines concentrent 3 390 k€, soit **63,36 %** du budget. À la fin de la semaine 14, quand l'équipe de maçons fumistes quitte le chantier, 91,96 % du budget est engagé ; les six dernières semaines (contrôles, chauffe, remise en verre) ne coûtent que 430 k€ mais portent les risques techniques. Conséquences : le suivi doit comparer les coûts réels au budget **de la même semaine**, sans quoi une livraison avancée ou retardée de réfractaires fausse la lecture ; la direction administrative et financière doit prévoir les trois décaissements des réfractaires ; enfin, le budget ne mesure pas le coût principal de l'arrêt, la marge perdue faute de verre, qui en est exclu.

**Réponses tolérées**
- Réfractaires répartis uniformément sur la tâche si le candidat le justifie par une hypothèse explicite, avec une pénalité limitée à l'item 2.2-02 (la règle était donnée).
- Budget établi avec un planning faux, noté en cohérence avec la question 2.1.

**Erreurs fréquentes**
- `JUR-P02` — Ne pas appliquer la règle de facturation des réfractaires donnée en annexe, ou les imputer en fin de tâche.
- `JUR-T03` — Recopier le tableau sans lire la courbe (marches, concentration des réfractaires, queue de chantier risquée).
- `JUR-T10` — Établir le budget aux dates du planning sans contrainte, irréalisable.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-798 : plan de financement (budget) du projet ; l. 802-805 : courbe en S) | budget par période | [V] | F05 § 0, § 3, § 5 |
| `ue3/00_LISEZMOI.md`, convention « budget d'un projet » (coût réparti uniformément, au début ou à la fin, à dire) | règle de répartition | [V] | F05 § 1 |

---

### 2.3 Suivre les coûts à la fin de la semaine 8, estimer le coût à terminaison et la nouvelle reprise (1,5 pt)

**Compétences visées :**
- `2.2.c` — Réaliser un suivi de l'avancement et des coûts du projet
- `2.2.d` — Analyser les résultats obtenus (causes, conséquences, risques, actions correctives)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Coûts réels et budget à date par tâche : A + 4 ; B + 90 ; C − 120 ; J + 6 ; total 2 140 contre 2 160, **écart apparent de − 20 k€** ; lecture : écart trompeur, la cuve n'étant achevée qu'à 75 % alors que son budget à date est complet, et la démolition ayant dépassé de 90 k€ | 0,5 |
| 2.3-02 | Coût à terminaison par tâche = réel + reste à faire réestimé ; total **5 885 k€**, écart **+ 535 k€ (+ 10,00 %)**, dont régénérateurs (démolition et reconstruction) 450 k€ (84,11 %) et attente de la voûte 75 k€ ; replanification : cuve achevée en semaine 9, régénérateurs 10-13, voûte 15-17 après la livraison, contrôles 18, chauffe 19-21, remise en verre 22-23 : **reprise le lundi 12 juin 2028 (semaine 24)**, **3 semaines de retard** ; nouveau chemin critique livraison-voûte-contrôles-chauffe-remise en verre | 0,5 |
| 2.3-03 | Analyse : causes (aléa technique révélé par la démolition, défaillance d'un fournisseur, ressource unique qui propage les retards) ; conséquences (coût + 10 %, délai + 3 semaines, qualité : refuser de raccourcir la chauffe) ; risques restants (date de livraison non confirmée, départ de l'équipe en semaine 18 sans marge, contrôles du chauffage électrique) ; actions correctives réalistes et chiffrées quand c'est possible | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **suivi des coûts par tâche**, en deux temps. D'abord la comparaison des coûts réels engagés avec le budget à la même date (le budget cumulé de la question 2.2 à la fin de la semaine 8) ; puis la **réestimation du coût à terminaison** de chaque tâche (coûts réels + reste à faire réestimé par le chef de chantier), comparée au budget initial, et la **replanification** des tâches restantes. Le reste à faire réestimé tient compte de ce que la démolition a révélé, ce qu'aucune extrapolation des dépenses passées ne permettrait.
- Alternatives acceptées : présentation par lot (fumisterie, réfractaires, équipes de la verrerie, énergie) si les totaux sont justes ; replanification par un Gantt des semaines 9 à 24.

**Réponse attendue**

*Concepts.* Le **budget à date** est le coût prévu des travaux qui devaient être faits à une date donnée ; l'écart entre coûts réels et budget à date mélange un effet de coût (les travaux coûtent plus ou moins que prévu) et un effet de calendrier (les travaux sont en avance ou en retard). Le **coût à terminaison** (coûts réels + reste à faire réestimé) mesure ce que coûtera finalement le chantier ; son écart avec le budget initial est la dérive à expliquer et à piloter.

*Comparaison à date (2.3-01), k€.*

| Tâche | Budget à date (fin semaine 8) | Coûts réels | Écart à date |
|---|---:|---:|---:|
| A Vidange | 60 | 64 | + 4 |
| B Démolition | 240 | 330 | + 90 |
| C Cuve | 1 680 | 1 560 | − 120 |
| J Révision des machines | 180 | 186 | + 6 |
| Autres tâches | 0 | 0 | 0 |
| **Total** | **2 160** | **2 140** | **− 20** |

L'écart total de − 20 k€ semble favorable ; il est **trompeur**. La cuve devait être achevée à la fin de la semaine 8 ; elle ne l'est qu'à 75 %, et il lui reste 120 k€ de travaux : son « économie » de 120 k€ n'est qu'un décalage de calendrier. En revanche, la démolition a coûté 90 k€ de plus et duré une semaine de plus. Une comparaison au budget à date ne suffit donc pas : il faut réestimer le coût à terminaison.

*Coût à terminaison (2.3-02), k€.*

| Tâche | Budget initial | Coûts réels | Reste à faire réestimé | Coût à terminaison | Écart à terminaison |
|---|---:|---:|---:|---:|---:|
| A Vidange | 60 | 64 | 0 | 64 | + 4 |
| B Démolition | 240 | 330 | 0 | 330 | + 90 |
| C Cuve | 1 680 | 1 560 | 120 | 1 680 | 0 |
| D Régénérateurs | 1 080 | 0 | 1 440 | 1 440 | + 360 |
| E Voûte | 1 200 | 0 | 1 275 | 1 275 | + 75 |
| F Chauffage électrique | 320 | 0 | 320 | 320 | 0 |
| G Brûleurs | 160 | 0 | 160 | 160 | 0 |
| H Contrôles | 40 | 0 | 40 | 40 | 0 |
| I Montée en température | 270 | 0 | 270 | 270 | 0 |
| J Révision des machines | 180 | 186 | 0 | 186 | + 6 |
| K Remise en verre | 120 | 0 | 120 | 120 | 0 |
| **Total** | **5 350** | **2 140** | **3 745** | **5 885** | **+ 535 (+ 10,00 %)** |

Le dépassement de **535 k€** vient pour l'essentiel des régénérateurs : 90 k€ de démolition supplémentaire et 360 k€ de reconstruction (une semaine d'équipe et 240 k€ de briques), soit **450 k€ (84,11 % de l'écart)** ; l'attente de l'équipe avant la voûte coûte 75 k€ ; 10 k€ d'écarts mineurs (vidange, révision des machines). 100 k€ sont déjà dépensés, 435 k€ restent à venir et peuvent encore être pilotés.

*Nouvelle semaine de reprise (2.3-02).*

| Tâche restante | Durée | Antériorités | Semaines au plus tôt | Marge totale |
|---|---:|---|---|---:|
| Fin de la cuve (C) | 1 | — | 9 | 1 |
| Attente des réfractaires de la voûte | 6 | — | 9-14 (livraison au début de la semaine 15) | **0** |
| D Régénérateurs | 4 | C | 10-13 | 1 |
| E Voûte | 3 | D, livraison | 15-17 | **0** |
| F Chauffage électrique | 4 | C | 10-13 | 4 |
| G Brûleurs | 2 | D | 14-15 | 2 |
| H Contrôles | 1 | E, F, G | 18 | **0** |
| I Montée en température | 3 | H | 19-21 | **0** |
| K Remise en verre | 2 | I (J terminée) | 22-23 | **0** |

La production reprendrait le **lundi 12 juin 2028 (semaine 24)** au lieu du 22 mai : **3 semaines de retard**. Décomposition : la démolition (+ 1 semaine) et les régénérateurs (+ 1 semaine) repoussent la voûte de la semaine 12 à la semaine 14 ; la livraison tardive des briques la repousse encore à la semaine 15. Sans le problème de livraison, la reprise aurait eu lieu en semaine 23. Le chemin critique passe désormais par la **livraison des réfractaires de la voûte**, puis la voûte, les contrôles, la chauffe et la remise en verre ; les régénérateurs ont une semaine de marge (celle où l'équipe attendrait).

*Analyse (2.3-03).*
- **Causes.** Un aléa technique propre à la réfection à froid : l'état réel des régénérateurs n'était visible qu'après démolition ; le budget, sans réserve pour aléas, ne le prévoyait pas. Une défaillance d'un fournisseur sur un approvisionnement critique. La ressource unique (l'équipe de maçons fumistes) propage chaque retard aux ouvrages suivants.
- **Conséquences.** Coût : + 535 k€ (+ 10 %). Délai : trois semaines de plus sans le four n° 2, donc de verre en moins pour les maisons clientes (la marge perdue, exclue du budget, dépasse sans doute le surcoût : voir 2.4 et 2.5). Qualité : la tentation de rattraper le retard sur la montée en température doit être écartée, comme le demande M. VARENNAC ; un four reconstruit trop vite se fissure, et une réfection est un investissement de longue durée.
- **Risques restants.** La nouvelle date de livraison n'est pas confirmée par écrit : chaque semaine de retard supplémentaire décale la reprise d'autant. L'équipe de maçons fumistes est attendue ailleurs à partir de la semaine 18 et finirait la voûte en semaine 17 : **aucune marge** ; un retard de livraison d'une semaine de plus l'obligerait à partir avant la fin. Les contrôles d'un four équipé d'un chauffage électrique nouveau peuvent révéler un défaut à corriger avant la chauffe.
- **Actions correctives.** Obtenir du fournisseur une confirmation écrite et, si possible, une livraison au début de la semaine 14 : la reprise reviendrait en semaine 23 et l'indemnité d'attente (75 k€) serait évitée ; obtenir de BRÉCHAMBEAU l'engagement de garder son équipe jusqu'à la fin de la voûte, au besoin en négociant l'indemnité ; occuper la semaine d'attente par des travaux préparatoires de la voûte (cintres, échafaudages) ; préparer les contrôles du chauffage électrique dès sa fin en semaine 13 (4 semaines de marge avant les contrôles) ; présenter le coût à terminaison à la gérante et constituer, pour les prochaines réfections, une réserve pour aléas et une inspection plus poussée des régénérateurs avant l'arrêt ; informer sans attendre la direction commerciale de la nouvelle date de reprise. Conclusion : le chantier coûtera 10 % de plus et finira trois semaines plus tard ; l'enjeu est désormais de tenir la date du 12 juin en sécurisant la livraison et l'équipe, sans toucher à la chauffe.

**Calculs détaillés**

- Reste à faire de D : 4 × 120 + 720 + 240 = 1 440 k€ ; de E : 3 × 120 + 840 + 75 = 1 275 k€.
- Écart à terminaison : 5 885 − 5 350 = 535 k€ ; 535 / 5 350 = 10,00 %. Régénérateurs : 90 + 360 = 450 k€ ; 450 / 535 = 84,11 %.
- Reprise : voûte en semaines 15 à 17, contrôles en semaine 18, chauffe en semaines 19 à 21, remise en verre en semaines 22 et 23 ; reprise en semaine 24, soit 24 − 21 = 3 semaines de retard.

**Réponses tolérées**
- Écart à date calculé sur les seules tâches commencées ou terminées, si la conclusion sur son caractère trompeur est juste.
- Toute action corrective cohérente avec le cas (deuxième équipe de maçons fumistes demandée à BRÉCHAMBEAU, pénalités de retard demandées au fournisseur, recherche d'un autre fournisseur de briques), si son effet sur le délai, le coût ou le risque est apprécié.
- Indicateurs de suivi complémentaires (avancement physique par ouvrage, consommation des réfractaires), s'ils ne remplacent pas le coût à terminaison par le reste à faire réestimé demandé.

**Erreurs fréquentes**
- `JUR-T03` — Conclure à une économie de 20 k€ à partir de la seule comparaison au budget à date.
- `JUR-T10` — Additionner les coûts réels et le budget initial des tâches restantes au lieu du reste à faire réestimé ; oublier l'indemnité d'attente ou les briques supplémentaires.
- `JUR-T02` — Ne pas traduire le retard en date de reprise (12 juin 2028) ni en conséquences pour les maisons clientes ; proposer de raccourcir la montée en température malgré la mise en garde du chef de chantier.
- `JUR-T05` — Traiter le dépassement comme un simple écart technique, sans le relier au deuxième axe du plan (servir les clients les plus importants pendant l'arrêt).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 802-806 : suivi budgétaire, calcul et analyse des écarts ; tableau de bord du projet et reporting) | suivi à date, coût à terminaison | [V] | F05 § 0, § 5 |
| Coût à terminaison = coûts réels + reste à faire réestimé (convention de l'annexe 2.5 ; F05 § 1 donne la variante au budget) ; risques du projet et actions correctives | estimation finale, risques | [S] | F05 § 1, § 6 |

---

### 2.4 Établir le programme de production du four n° 1 pendant l'arrêt (1,5 pt)

**Compétences visées :**
- `2.1.b` — Sélectionner des outils de gestion adaptés au contexte (raisonnement marginal sur la ressource rare)
- `2.1.d` — Évaluer les résultats obtenus (optimisation des capacités, goulot d'étranglement)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Outil justifié : la capacité de fusion (2 800 t) est inférieure au besoin (3 580 t, pénurie 780 t) : **facteur rare** ; les frais fixes répartis ne varient pas avec le programme ; marges par millier (F1 200, F2 480, F3 160, F4 1 000, F5 90) et **marges par tonne de verre** (F1 1 000, F2 1 200, F3 640, F4 800, F5 1 500 €) ; ordre F5, F2, F1, F4, F3 | 0,5 |
| 2.4-02 | Programme : minimums d'abord (F1 4 500, F3 2 000 milliers), puis F5 3 000, F2 1 000, F1 jusqu'à 6 000, F4 **416 milliers** (520 t), F3 rien de plus ; marge **2 686 000 €** ; classement par marge par millier : F4 800, F2 1 000, F1 4 500, F3 2 000, F5 0, marge 2 500 000 €, **manque à gagner 186 000 €** ; valeur marginale de la tonne : **800 €** | 0,5 |
| 2.4-03 | Conséquences : carafes servies à 52 % et pots à 62,5 % ; client n° 2 réduit à son minimum (2 000 sur 2 400), autres maisons de cosmétique non servies, client n° 5 menacé ; coût du minimum du client n° 2 (76 800 €) ; ajustements : servir d'abord le client n° 5 avec les 416 milliers de carafes, servir toute la demande du client n° 2 pour 16 000 € de marge (carafes ramenées à 336 milliers) ou négocier un report, informer les maisons ; lien avec le deuxième axe du plan | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **raisonnement marginal sous une ressource rare** (facteur rare). Pendant l'arrêt, la capacité de fusion du four n° 1 est le goulot d'étranglement : chaque tonne de verre attribuée à une famille est retirée aux autres. Il faut donc classer les familles selon la **marge sur coûts variables par tonne de verre**, et non par millier de flacons, après avoir servi les quantités imposées par contrat. Les frais fixes de la période sont engagés quel que soit le programme : ils ne sont pas pertinents pour ce choix, et un classement sur la marge après frais fixes répartis conduirait à de mauvaises décisions.
- Alternatives acceptées : présentation en tableau ou par étapes ; raisonnement sur la marge par kilogramme de verre. La programmation linéaire n'est pas attendue avec une seule contrainte.

**Réponse attendue**

*Concepts (2.4-01).* Quand une ressource ne permet pas de servir toute la demande, la marge totale est la plus forte si l'on sert d'abord les produits qui rapportent le plus **par unité de cette ressource**. Seuls comptent les coûts qui varient avec le programme (coûts variables) ; les quantités imposées par contrat sont servies d'abord. La **valeur marginale** de la ressource est la marge par unité de ressource du premier produit non servi en entier : ce que rapporterait une tonne de plus, ou ce que coûte une tonne de moins.

*Application.* Besoin : 1 200 + 400 + 800 + 1 000 + 180 = 3 580 t pour 2 800 t disponibles (52 × 56 − 112) : **780 t de pénurie**, la fusion est bien le facteur rare.

| Famille | Marge par millier (€) | Verre par millier (t) | Marge par tonne (€) | Rang par tonne | Rang par millier |
|---|---:|---:|---:|---:|---:|
| F1 Parfum grande série | 200 | 0,20 | 1 000 | 3 | 3 |
| F2 Parfum prestige | 480 | 0,40 | 1 200 | 2 | 2 |
| F3 Pots de cosmétique | 160 | 0,25 | 640 | 5 | 4 |
| F4 Carafes de spiritueux | 1 000 | 1,25 | 800 | 4 | 1 |
| F5 Miniatures | 90 | 0,06 | 1 500 | 1 | 5 |

*Programme (2.4-02).*

| Étape | Quantité (milliers) | Verre (t) | Capacité restante (t) |
|---|---:|---:|---:|
| Minimum F1 (client n° 1) | 4 500 | 900 | 1 900 |
| Minimum F3 (client n° 2) | 2 000 | 500 | 1 400 |
| F5 (1 500 €/t), toute la demande | 3 000 | 180 | 1 220 |
| F2 (1 200 €/t), toute la demande | 1 000 | 400 | 820 |
| F1 (1 000 €/t), reste de la demande | 1 500 | 300 | 520 |
| F4 (800 €/t), partiellement | 416 | 520 | 0 |
| F3 (640 €/t) au-delà du minimum | 0 | 0 | 0 |

| Famille | Quantité produite (milliers) | Part de la demande servie | Marge (€) |
|---|---:|---:|---:|
| F1 | 6 000 | 100,00 % | 1 200 000 |
| F2 | 1 000 | 100,00 % | 480 000 |
| F3 | 2 000 | 62,50 % | 320 000 |
| F4 | 416 | 52,00 % | 416 000 |
| F5 | 3 000 | 100,00 % | 270 000 |
| **Total** | | | **2 686 000** |

Le classement par marge par millier servirait, après les minimums, les carafes (800 milliers, 1 000 t), puis les flacons de prestige (400 t) : capacité épuisée, sans F1 au-delà du minimum ni miniatures. Marge : 900 000 + 480 000 + 320 000 + 800 000 = **2 500 000 €**, soit **186 000 € de moins**. Les carafes rapportent le plus par pièce, mais une carafe consomme autant de verre que six flacons de parfum de grande série. Valeur marginale : **800 € par tonne** (les carafes) ; chaque tonne de capacité perdue coûte 800 € de marge.

*Conséquences et ajustements (2.4-03).*
- **Clients non servis.** 384 milliers de carafes (48 % de la demande) et 1 200 milliers de pots (37,5 %) ne seront pas livrés. Le client n° 2 ne reçoit que son minimum (2 000 sur 2 400 milliers demandés) ; les autres maisons de cosmétique ne reçoivent rien ; le client n° 5, s'il n'est pas servi en priorité, peut lancer son coffret avec un autre verrier.
- **Coût des engagements.** Le minimum du client n° 1 ne coûte rien (les F1 seraient produits de toute façon). Celui du client n° 2 coûte **76 800 €** de marge : sans lui, 480 des 500 t libérées iraient aux 384 milliers de carafes non servies, soit 480 × (800 − 640) ; les 20 t restantes resteraient aux pots (la marge serait de 2 762 800 € au lieu de 2 686 000 €). C'est le prix de la fidélité d'un client qui pèse 13 % du chiffre d'affaires et qui a qualifié une autre verrerie.
- **Ajustements proposés.** Réserver d'abord les 416 milliers de carafes au client n° 5 (400 demandés), pour tenir le deuxième axe du plan (servir en priorité les clients les plus importants) ; servir toute la demande du client n° 2 ne coûte que **16 000 €** de marge (400 milliers de pots de plus pour 100 t, prises sur les carafes, ramenées à 336 milliers : 2 670 000 € au lieu de 2 686 000 €), mais priverait alors le client n° 5 de 64 milliers de carafes : à arbitrer avec Mme SERVOLIN, par exemple en obtenant du client n° 2 le report de 400 milliers de pots en mai ou en juin ; informer tôt les maisons non servies et leur proposer des dates fermes après la reprise, plutôt que de les laisser se tourner vers un concurrent. Le programme financier optimal n'est donc qu'un point de départ : il doit être corrigé par la valeur des relations clients à long terme.
- **Lien avec la réfection.** Chaque semaine de retard du four n° 2 prive la verrerie de 64 × 7 = 448 t de verre ; à la valeur marginale de 800 € (ou de 640 € si la demande non servie est celle des pots), c'est de l'ordre de 290 000 à 360 000 € de marge par semaine, si la demande des semaines concernées ressemble à celle de mars-avril.

Conclusion : le programme qui maximise la marge sert d'abord les miniatures, les flacons de prestige et les flacons de parfum de grande série, et coupe les carafes et les pots ; il rapporte 186 000 € de plus que le classement par pièce, mais doit être ajusté pour protéger les clients n° 2 et n° 5.

**Réponses tolérées**
- Toute répartition des carafes et des pots entre maisons justifiée par le deuxième axe du plan ; tout ajustement chiffré cohérent (par exemple servir le client n° 2 en entier et accepter 336 milliers de carafes).
- Coût du minimum du client n° 2 évalué à 80 000 € (500 × (800 − 640)) si le raisonnement par la valeur marginale est juste, même sans voir que la demande de carafes est saturée.
- Valeur marginale non calculée si le raisonnement sur le coût d'une tonne perdue est présent.
- Ordre de grandeur de la marge perdue par semaine de retard présenté en 2.3 ou en 2.5 plutôt qu'ici.

**Erreurs fréquentes**
- `JUR-V02` — Ne pas reconnaître le facteur rare (la capacité de fusion) et classer les familles par marge par millier de flacons.
- `JUR-T10` — Déduire les frais fixes répartis des marges ; oublier de servir d'abord les minimums contractuels ; exprimer la consommation en flacons au lieu de tonnes de verre.
- `JUR-T05` — Appliquer le programme optimal sans discuter ses effets sur les clients importants ni le deuxième axe du plan.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.1 (l. 782-787 : optimisation des capacités, goulots d'étranglement ; approche marginale, coûts pertinents) | facteur rare, coûts pertinents | [V] | F04 § 0, § 5, § 8 |
| Classement par marge par unité de ressource rare, minimums servis d'abord ; rapport du jury 2024 (facteur rare non reconnu) | méthode | [S] ; [V] jury 2024 | F04 § 5 |

---

### 2.5 Note à M. Yanis TOURVELLE (1,5 pt)

**Compétences visées :**
- `2.2.e` — Produire une synthèse rédigée et structurée concernant le pilotage du projet
- `2.1.f` — Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Forme : note datée, destinataire, objet, plan apparent, 20 lignes au maximum, ton de reporting et de décision | 0,5 |
| 2.5-02 | Fond, réfection : planning de référence (ordre cuve, régénérateurs, voûte imposé par l'équipe unique, reprise prévue le 22 mai) ; situation à la fin de la semaine 8 (écart apparent trompeur, coût à terminaison 5 885 k€, + 535 k€, + 10 %, reprise le 12 juin) ; risques (livraison, départ de l'équipe en semaine 18, contrôles) | 0,5 |
| 2.5-03 | Fond, programme et décisions : programme de mars-avril (marge par tonne, 2 686 000 €, carafes et pots coupés), ajustements pour les clients n° 2 et n° 5 ; décisions demandées (livraison confirmée, équipe maintenue, chauffe non raccourcie, information des maisons, réserve pour aléas, coût d'une semaine de retard) | 0,5 |

**Réponse attendue** (exemple de note, 20 lignes)

> **Note à l'attention de M. Yanis TOURVELLE, directeur industriel** — Sainte-Orvelle, le 6 mars 2028
> **Objet** : réfection du four n° 2 et production pendant l'arrêt
>
> **1. Le planning de référence.** L'équipe unique de maçons fumistes impose l'ordre cuve, régénérateurs, voûte : budget de 5 350 k€, reprise prévue le lundi 22 mai.
> **2. La situation à la fin de la semaine 8.** Les coûts réels (2 140 k€) semblent inférieurs au budget à date (2 160 k€), mais la cuve n'est achevée qu'à 75 %. Le coût à terminaison atteint 5 885 k€ : + 535 k€ (+ 10 %), dont 450 k€ pour les régénérateurs et 75 k€ d'attente de l'équipe. Avec la livraison tardive des briques de la voûte, la reprise glisse au **lundi 12 juin** : trois semaines de retard.
> **3. Les risques.** La nouvelle date de livraison n'est pas confirmée ; l'équipe, attendue ailleurs en semaine 18, finirait la voûte en semaine 17 sans aucune marge ; les contrôles du chauffage électrique sont une première.
> **4. La production de mars et d'avril.** Le four n° 1 ne fond que 2 800 t pour 3 580 t demandées. Classer les familles par marge par tonne de verre rapporte 2 686 000 €, 186 000 € de plus qu'un classement par pièce ; 48 % des carafes et 37,5 % des pots ne seront pas livrés.
> **5. Décisions proposées.** Exiger une date de livraison écrite et viser la semaine 14 (reprise en semaine 23) : une semaine de retard coûte de 290 000 à 360 000 € de marge ; obtenir le maintien de l'équipe jusqu'à la fin de la voûte ; ne pas raccourcir la chauffe ; réserver les carafes au client n° 5 et arbitrer avec Mme SERVOLIN entre la demande complète du client n° 2 (16 000 €) et un report ; informer les maisons ; présenter le surcoût à la gérante et prévoir une réserve pour aléas.

**Réponses tolérées**
- Toute structure claire (situation, analyse, décisions) respectant la limite de 20 lignes et reprenant les chiffres justes du candidat.
- Ordre de grandeur de la marge perdue par semaine absent, si les décisions sur la livraison et l'équipe sont justifiées par l'enjeu commercial.

**Erreurs fréquentes**
- `JUR-T06` — Note sans destinataire, objet ni plan, ou dépassant 20 lignes.
- `JUR-T03` — Recopier les calculs sans en tirer de décision.
- `JUR-T05` — Séparer la réfection et le programme de production, sans relier le retard du chantier à la marge perdue et au service des clients les plus importants.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 806 : tableau de bord du projet et reporting) ; partie 2.1 (synthèse sur les décisions de production) | note de reporting et de décision | [V] | F05 § 7 ; F04 § 0 |
