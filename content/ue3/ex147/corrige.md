# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 147 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F05 pilotage des projets (§ 0, compétences 2.2.a à 2.2.e ; § 1, conventions ; § 2, organisation projet, triptyque qualité, coût, délai et cycle de vie ; § 3, budget du projet ; § 4, réseau et diagramme de Gantt à partir d'un texte ; § 6, risques du projet ; § 7, tableau de bord et reporting ; § 8, pièges), F08 gestion des risques (§ 0, compétences 2.5.a à 2.5.e ; § 1, typologie des risques ; § 2, cartographie et criticité), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (budget initial par tâche et par trimestre, budget cumulé en k€ et en pourcentage ; réseau des tâches restantes : dates au plus tôt et au plus tard, marges totales et libres, chemin critique ; calendrier établi avant la revue ; budget par phase, coût à terminaison et écarts par phase, cotation des risques : calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Budget initial du projet par tâche, par phase et par trimestre, coût total prévu ; répartition des dépenses commentée | `2.2.a` Concevoir le plan de financement d'un projet | 1,5 |
| 2.2 Réseau des tâches restantes tiré du compte rendu : antériorités, dates au plus tôt, chemin critique, fin de la bascule et du projet, marges ; jalon promis aux enseignes et objectif de fin de 2029 | `2.2.b` Élaborer la planification du projet | 1 |
| 2.3 Coût à terminaison par phase et au total, écarts avec le budget initial ; dérives de coût, de délai et de qualité ; actions correctives | `2.2.c` Réaliser un suivi de l'avancement et des coûts du projet ; `2.2.d` Analyser les résultats obtenus | 2 |
| 2.4 Risques de la fin du projet : nature, cotation, criticité, hiérarchie, traitement des plus critiques | `2.5.a` Identifier les risques rencontrés par l'organisation ; `2.5.b` Analyser les risques rencontrés par l'organisation | 1 |
| 2.5 Note de reporting au comité de pilotage (20 lignes au maximum) : avancement, dérives, risques majeurs, décisions proposées | `2.2.e` Produire une synthèse rédigée et structurée concernant le pilotage du projet ; `2.5.e` Produire une synthèse rédigée et structurée sur la gestion des risques | 1,5 |
| **Dossier 2 – Piloter le projet « Sachet nature » : budget par phase, planification, revue d'avancement et risques du projet** | | **7** |

---

## DOSSIER 2 – PILOTER LE PROJET « SACHET NATURE » : BUDGET PAR PHASE, PLANIFICATION, REVUE D'AVANCEMENT ET RISQUES DU PROJET (7 points)

### 2.1 Établir le budget initial du projet par phase et par trimestre (1,5 pt)

**Compétence visée :**
- `2.2.a` — Concevoir le plan de financement d'un projet (budget du projet par tâche, par phase du cycle de vie et par période)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Coût de chaque tâche à partir de ses ressources (heures internes à 0,05 k€) : A **48** ; B **56** ; C **64** ; D **300** ; E **80** ; F **100** ; G **30** ; H **40** ; K **72** ; L **10** ; coût total prévu **800 k€** | 0,5 |
| 2.1-02 | Budget par phase et par trimestre (tableau ci-dessous) : phases **104 ; 64 ; 300 ; 80 ; 242 ; 10** ; trimestres **108 ; 210 ; 360 ; 20 ; 102** (B, C, D et H répartis à parts égales sur leurs deux trimestres) | 0,5 |
| 2.1-03 | Répartition commentée : adaptation des ensacheuses (**37,50 %**) et lancement (**30,25 %**) concentrent plus des deux tiers du budget ; **71,25 %** engagés au premier semestre 2029, **84,75 %** cumulés à la fin du T2 2029 ; usage du budget par phase pour les revues d'avancement (le cumul en k€ et en pourcentage, la part des heures internes, 291 k€ soit 36,38 %, et l'absence de réserve pour aléas sont valorisés, non exigés) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **budget du projet**, que le programme appelle « plan de financement (budget) du projet ». Chaque tâche est d'abord chiffrée à partir de ses ressources (quantité × coût unitaire), puis son coût est réparti sur les trimestres qu'elle occupe. Le budget est ensuite regroupé par **phase du cycle de vie** (conception, qualification, industrialisation, lancement, bilan), maille à laquelle le comité de pilotage suit le projet, et par **trimestre**, maille du suivi des dépenses. Le cumul trimestriel donne la référence datée des revues d'avancement.
- Alternatives acceptées : tableau par tâche et par trimestre, puis totaux par phase ; présentation des seuls totaux par phase et par trimestre si les coûts des tâches sont justes ; cumul tracé en courbe (courbe en S), non exigé.

**Conventions rappelées** (annexe 2.5)

- Coût horaire interne retenu : 50 € = 0,05 k€ ; coût d'une tâche réparti à parts égales entre ses trimestres ; trimestre 1 = T4 2028, trimestre 5 = T4 2029.
- Montants en k€ sans décimale, pourcentages à deux décimales.

**Calculs détaillés**

*Coûts des tâches (k€)*
- A = 600 × 0,05 + 18 = 30 + 18 = **48** ; B = 400 × 0,05 + 24 × 1,5 = 20 + 36 = **56** ; C = 800 × 0,05 + 24 = 40 + 24 = **64**.
- D = 4 × 45 + 16 × 4 + 1 120 × 0,05 = 180 + 64 + 56 = **300** ; E = 1 000 × 0,05 + 30 = 50 + 30 = **80**.
- F = 140 × 0,5 + 600 × 0,05 = 70 + 30 = **100** ; G = 300 × 0,05 + 15 = 15 + 15 = **30** ; H = 800 × 0,05 = **40** ; K = 450 000 × 0,16 € = 72 000 € = **72** ; L = 200 × 0,05 = **10**.
- Total : 48 + 56 + 64 + 300 + 80 + 100 + 30 + 40 + 72 + 10 = **800 k€**.

*Budget initial par phase et par trimestre (k€)*

| Phase (tâches) | T4 2028 | T1 2029 | T2 2029 | T3 2029 | T4 2029 | Total | Part |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1. Conception et essais de conservation (A 48 ; B 28 + 28) | 76 | 28 | | | | **104** | 13,00 % |
| 2. Qualification de deux fournisseurs (C 32 + 32) | 32 | 32 | | | | **64** | 8,00 % |
| 3. Adaptation des quatre ensacheuses (D 150 + 150) | | 150 | 150 | | | **300** | 37,50 % |
| 4. Essais industriels (E) | | | 80 | | | **80** | 10,00 % |
| 5. Lancement et renouvellement (F 100, G 30 ; H 20 + 20 ; K 72) | | | 130 | 20 | 92 | **242** | 30,25 % |
| 6. Bilan de fin de projet (L) | | | | | 10 | **10** | 1,25 % |
| **Budget du trimestre** | **108** | **210** | **360** | **20** | **102** | **800** | 100 % |
| Budget cumulé | 108 | 318 | 678 | 698 | 800 | | |
| Budget cumulé (%) | 13,50 | 39,75 | 84,75 | 87,25 | 100,00 | | |

*Répartition* : T1 et T2 2029 = 210 + 360 = 570 k€, soit **71,25 %** ; heures internes = 600 + 400 + 800 + 1 120 + 1 000 + 600 + 300 + 800 + 200 = 5 820 heures × 0,05 = **291 k€**, soit **36,38 %** du budget.

**Réponse attendue**

Le **budget du projet** chiffre chaque tâche à partir des ressources qu'elle consomme, puis répartit ce coût dans le temps selon le calendrier ; regroupé par **phase du cycle de vie**, il montre où se trouvent les enjeux, et par **trimestre**, quand les coûts seront engagés. C'est la référence à laquelle chaque revue d'avancement compare les coûts engagés et réestimés.

Le projet coûte **800 k€**. Deux phases en concentrent les deux tiers : l'adaptation des quatre ensacheuses (300 k€, 37,50 %), seule dépense d'équipement, et le lancement commercial avec le renouvellement des emballages (242 k€, 30,25 %), dont 72 k€ d'anciens emballages détruits, coût de la bascule elle-même. La conception, les essais et la qualification ne pèsent que 21 % du budget, mais conditionnent la qualité du produit, qui est l'objectif premier : c'est là qu'un défaut coûte le moins cher à corriger. Dans le temps, le projet est très concentré au premier semestre 2029 (71,25 %) : à la fin de juin, 84,75 % du budget doit être engagé, alors que la bascule, qui expose le groupe à ses clients, n'a pas commencé. Plus du tiers du budget (291 k€) est fait d'heures internes : ces coûts ne sont pas des décaissements supplémentaires, mais du temps des équipes de l'usine, déjà occupées par la production. Enfin, le budget ne comporte **aucune réserve pour aléas**, alors que le projet repose sur un matériau nouveau et sur des essais dont le résultat est incertain.

**Conclusion** : le budget initial de 800 k€, engagé à 71,25 % au premier semestre 2029 (84,75 % cumulés à la fin de juin), fournit la référence par phase des revues d'avancement ; son absence de réserve pour aléas le rend fragile face aux résultats des essais.

**Réponses tolérées**
- Budget présenté par tâche et par trimestre, avec les totaux par phase calculés à part.
- Coût de K compté en k€ directement (450 × 0,16 = 72).
- Commentaire qui distingue les coûts internes (heures) des coûts externes (509 k€), si les chiffres sont justes.

**Erreurs fréquentes**
- `JUR-P02` — Ne pas appliquer la règle de répartition (B, C, D ou H imputés en entier au premier trimestre) ou oublier de convertir les heures au coût horaire retenu.
- `JUR-T10` — Oublier une ressource (techniciens du constructeur de D, clichés de F) et trouver un total différent de 800 k€.
- `JUR-T03` — Présenter le tableau sans commenter la concentration des dépenses ni l'absence de réserve pour aléas.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-798 : plan de financement (budget) du projet, revues d'avancement, cycle de vie et phases) ; guide p. 121 | budget du projet par tâche, par phase et par trimestre | [V] | F05 § 0, § 2, § 3 |

---

### 2.2 Planifier les tâches restantes (1 pt)

**Compétence visée :**
- `2.2.b` — Élaborer la planification du projet (réseau construit à partir d'un texte, dates, marges, jalon, chemin critique)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Antériorités tirées du texte : B2, C2 et D2 sans antériorité ; **E après B2, C2 et D2** ; F après C2 ; **G après E et F** ; H après G ; K après H ; L après K ; outil choisi et justifié ; dates au plus tôt (tableau ci-dessous) ; chemin critique **B2-E-G-H-K-L** ; bascule achevée à la **fin de la semaine 40 (vendredi 9 novembre 2029)**, projet à la **fin de la semaine 44 (vendredi 7 décembre 2029)** | 0,5 |
| 2.2-02 | Marges des tâches non critiques : **C2 4** (marge libre nulle), **D2 5**, **F 4** ; jalon promis aux enseignes **manqué de 2 semaines** (38 − 40 = − 2) ; objectif de fin de 2029 **tenu**, avec 3 semaines d'avance sur la semaine 47 | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **réseau des antériorités** (tâches sur les nœuds), parcouru en avant pour les dates au plus tôt et en arrière, depuis la fin du projet, pour les dates au plus tard, complété par un **diagramme de Gantt** qui place les tâches sur les semaines. Le compte rendu de l'annexe 2.2 doit d'abord être traduit en tableau des antériorités : le programme attend des diagrammes construits « à partir de données brutes (textes) ». Le jalon traduit l'objectif de délai du triptyque qualité, coût, délai.
- Alternatives acceptées : réseau en tâches sur les flèches ; dates comptées à partir de 0 (bascule achevée à la date 40) si la fin est bien située à la fin de la semaine 40 ; Gantt seul s'il fait apparaître les marges ; raisonnement par les chemins, si leurs durées sont justes.

**Conventions rappelées** (annexe 2.5)

- Semaine 1 = du 5 au 9 février 2029 ; une tâche de durée *d* commencée en semaine *s* occupe les semaines *s* à *s* + *d* − 1 et commence la semaine qui suit la fin de ses prédécesseurs.
- Marge totale = début au plus tard − début au plus tôt ; chemin critique = tâches de marge totale nulle ; avance sur le jalon = 38 − semaine de fin de la bascule.

**Calculs détaillés**

*Planning des tâches restantes (semaines numérotées de 1)*

| Tâche | Durée | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale | Marge libre |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| B2 Essais de conservation restants | 14 | — | 1 | 14 | 1 | 14 | **0** | 0 |
| C2 Qualification du fournisseur d'étuis | 6 | — | 1 | 6 | 5 | 10 | 4 | 0 |
| D2 Adaptation des trois ensacheuses | 9 | — | 1 | 9 | 6 | 14 | 5 | 5 |
| E Essais industriels | 6 | B2, C2, D2 | 15 | 20 | 15 | 20 | **0** | 0 |
| F Visuels et clichés | 10 | C2 | 7 | 16 | 11 | 20 | 4 | 4 |
| G Présentation aux clients | 4 | E, F | 21 | 24 | 21 | 24 | **0** | 0 |
| H Bascule des 140 références | 16 | G | 25 | 40 | 25 | 40 | **0** | 0 |
| K Destruction des anciens emballages | 2 | H | 41 | 42 | 41 | 42 | **0** | 0 |
| L Bilan de fin de projet | 2 | K | 43 | 44 | 43 | 44 | **0** | 0 |

*Chemins* : B2-E-G-H-K-L = 14 + 6 + 4 + 16 + 2 + 2 = **44 semaines** (critique) ; D2-E-G-H-K-L = 39 ; C2-F-G-H-K-L = 6 + 10 + 4 + 16 + 2 + 2 = 40 ; C2-E-G-H-K-L = 36.

*Jalon et objectif* : bascule achevée en semaine 40 (vendredi 9 novembre 2029) ; 38 − 40 = **2 semaines de retard** sur le jalon promis aux enseignes ; projet achevé en semaine 44 (vendredi 7 décembre 2029) : 47 − 44 = **3 semaines d'avance** sur la fin de 2029.

**Réponse attendue**

Planifier, c'est dater chaque tâche compte tenu de ses antériorités. La **date au plus tôt** d'une tâche est la semaine qui suit la fin de son dernier prédécesseur ; la **date au plus tard** est la dernière semaine où elle peut commencer sans retarder la fin du projet ; leur différence est la **marge totale**. Le **chemin critique**, formé des tâches sans marge, fixe la durée du projet ; le **jalon** est une date promise, ici aux enseignes.

Le chemin critique passe désormais par les **nouveaux essais de conservation** (B2), puis par les essais industriels, la présentation aux clients, la bascule, la destruction des anciens emballages et le bilan. La bascule s'achèverait le 9 novembre 2029, **deux semaines après le jalon** du 26 octobre : à partir du 29 octobre, des tisanes seraient encore livrées aux enseignes dans les anciens emballages. Le projet resterait achevé en 2029. L'adaptation des ensacheuses dispose de 5 semaines de marge, les visuels de 4 ; la qualification du fournisseur d'étuis a 4 semaines de marge totale mais **aucune marge libre** : tout retard de C2 retarde aussitôt les visuels, qui absorbent ensuite jusqu'à 4 semaines.

**Conclusion** : le jalon promis aux enseignes n'est pas tenu (deux semaines de retard), l'objectif de fin de 2029 l'est ; le délai dépend désormais des essais de conservation, que le groupe ne peut pas accélérer sans risquer la qualité.

**Réponses tolérées**
- Dates comptées à partir de 0 (bascule achevée à la date 40, projet à la date 44), si l'écriture est cohérente.
- Marges libres non calculées : points accordés si les marges totales sont justes.
- Gantt dessiné sans tableau, s'il fait apparaître le chemin critique et les marges.

**Erreurs fréquentes**
- `JUR-T10` — Oublier une antériorité multiple (E après B2, C2 **et** D2 ; G après E **et** F) ou faire dépendre B2, C2 et D2 l'une de l'autre, alors que le texte les dit indépendantes ; donner un chemin critique qui ne relie pas le début à la fin.
- `JUR-P02` — Ne pas appliquer la convention des semaines (faire commencer E en semaine 14) ou comparer au jalon la fin du projet (semaine 44) au lieu de la fin de la bascule.
- `JUR-T02` — Donner une durée sans la traduire en date ni la comparer au jalon et à la fin de 2029.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-792 : diagrammes « à partir de données brutes (textes) » ; l. 795 : triptyque qualité, coûts, délais ; l. 799-801 : diagramme de Gantt, marges, jalons, chemin critique) ; guide p. 121 | réseau des tâches restantes | [V] | F05 § 1, § 4 |

---

### 2.3 Conduire la revue d'avancement du 31 janvier 2029 (2 pts)

**Compétences visées :**
- `2.2.c` — Réaliser un suivi de l'avancement et des coûts du projet (coût engagé, reste à faire réestimé, coût à terminaison par phase)
- `2.2.d` — Analyser les résultats obtenus (écarts, dérives de coût, de délai et de qualité, actions correctives)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Coût à terminaison = coût engagé + reste à faire réestimé, par phase : **126 ; 72 ; 276 ; 92 ; 254 ; 10** ; total **830 k€** (211 engagés + 619 de reste à faire) | 0,5 |
| 2.3-02 | Écarts avec le budget initial : phase 1 **+ 22 (+ 21,15 %)** ; phase 2 **+ 8 (+ 12,50 %)** ; phase 3 **− 24 (− 8,00 %)** ; phase 4 **+ 12 (+ 15,00 %)** ; phase 5 **+ 12 (+ 4,96 %)** ; phase 6 0 ; total **+ 30 k€ (+ 3,75 %)**, défavorable ; causes chiffrées (nouveaux essais 20, papier plus cher 12, qualification 8, anciens étuis 12, ensacheuses − 24) | 0,5 |
| 2.3-03 | Analyse : un écart total modéré qui masque **54 k€** de dépassements compensés par un gain ponctuel sur les ensacheuses ; dépassements liés à la **qualité** (conservation, papier) ; **délai** : le gain de 3 semaines sur les ensacheuses (tâche devenue non critique, 5 semaines de marge) ne sert à rien, les nouveaux essais (14 semaines) deviennent critiques : 2 semaines de retard sur le jalon, qui n'avait aucune marge ; **qualité** : choix justifié de refaire les essais (deux meilleures ventes), coût des sachets accru après le projet | 0,5 |
| 2.3-04 | Actions correctives proportionnées : dissocier les deux plantes (essais industriels et bascule des 138 autres références sans attendre B2 : bascule achevée vers la semaine 36) ; faire passer en tête de la bascule les références livrées aux enseignes ; ajuster les commandes d'anciens étuis ; négocier le prix du papier (volumes, durée) ; faire valider par le comité le coût à terminaison et une réserve pour aléas ; revues d'avancement plus fréquentes jusqu'à la bascule | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **suivi budgétaire par phase à terminaison**. À la revue, chaque responsable réestime le **reste à faire** de sa phase à partir des faits connus ; le **coût à terminaison** (coût engagé + reste à faire réestimé) se compare au budget initial. Cette méthode convient à un projet de conception, dont les phases sont de nature différente et où un fait nouveau (essais à refaire, prix d'un fournisseur) change le coût de ce qui reste à faire : extrapoler les dépenses passées serait trompeur. L'analyse croise les trois sommets du **triptyque qualité, coût, délai**.
- Alternatives acceptées : la méthode de la **valeur acquise** (coût budgété du travail prévu et effectué, coût réel, indices de performance), citée comme outil complémentaire, mais elle n'est pas demandée et les données de l'annexe ne donnent pas l'avancement physique ; présentation des écarts par cause plutôt que par phase, si le total est juste ; écarts exprimés en pourcentage du coût à terminaison, s'ils sont annoncés.

**Conventions rappelées** (annexe 2.5)

- Coût à terminaison = coût engagé + reste à faire réestimé ; écart = coût à terminaison − budget initial ; un écart positif est un dépassement (défavorable).
- k€ sans décimale ; pourcentages à deux décimales, rapportés au budget initial de la phase.

**Calculs détaillés**

*Coût à terminaison et écarts par phase (k€)*

| Phase | Budget initial | Coût engagé | Reste à faire réestimé | Coût à terminaison | Écart | Écart (%) |
|---|---:|---:|---:|---:|---:|---:|
| 1. Conception et essais de conservation | 104 | 90 | 36 | **126** | **+ 22** | + 21,15 |
| 2. Qualification de deux fournisseurs | 64 | 52 | 20 | **72** | **+ 8** | + 12,50 |
| 3. Adaptation des quatre ensacheuses | 300 | 69 | 207 | **276** | **− 24** | − 8,00 |
| 4. Essais industriels | 80 | 0 | 92 | **92** | **+ 12** | + 15,00 |
| 5. Lancement et renouvellement | 242 | 0 | 254 | **254** | **+ 12** | + 4,96 |
| 6. Bilan de fin de projet | 10 | 0 | 10 | **10** | 0 | 0,00 |
| **Total** | **800** | **211** | **619** | **830** | **+ 30** | **+ 3,75** |

*Causes des écarts (annexe 2.3)*

| Cause | Phase | Écart (k€) |
|---|---|---:|
| Conception plus chère que prévu (50 au lieu de 48) | 1 | + 2 |
| Nouveaux essais de la menthe poivrée et de la fleur d'oranger : 8 × 1,5 + 160 × 0,05 | 1 | + 20 |
| Échantillons et visite supplémentaires chez le fournisseur de papier | 2 | + 8 |
| Ensacheuses adaptées en 3 semaines : 4 × (75 − 69) ; par ensacheuse, techniciens 12 au lieu de 16, heures 12 au lieu de 14 | 3 | − 24 |
| Papier filtre plus cher : bobines des essais industriels | 4 | + 12 |
| Anciens étuis supplémentaires dus au nouveau calendrier | 5 | + 12 |
| **Total** | | **+ 30** |

Dépassements bruts : 22 + 8 + 12 + 12 = **54 k€**, compensés à hauteur de 24 k€ par les ensacheuses. Dépassements liés à la qualité du sachet (nouveaux essais, qualification, papier) : 20 + 8 + 12 = 40 k€.

*Effet sur le délai* : dans le calendrier établi avant la revue (essais restants 6 semaines, 4 semaines par ensacheuse, soit 12), le chemin critique passait par les ensacheuses (D2-E-G-H-K-L) et la bascule s'achevait **exactement** à la semaine 38, sans aucune marge sur le jalon. Les ensacheuses gagnent 3 semaines (9 au lieu de 12), mais les essais de conservation passent de 6 à 14 semaines : E ne commence qu'en semaine 15 au lieu de 13, d'où **2 semaines** de retard sur toute la suite.

*Piste chiffrée (valorisée)* : si les essais industriels des 138 autres références ne dépendaient plus de B2 (les deux plantes testées et basculées à part, après leurs essais), E pourrait se dérouler en semaines 10 à 15, G en semaines 17 à 20 (après F, achevé en semaine 16) et H en semaines 21 à 36 : la bascule s'achèverait en **semaine 36**, deux semaines avant le jalon, et F deviendrait critique.

**Réponse attendue**

Une revue d'avancement fait le point, à une date donnée, sur ce qui a été fait, ce qui a été dépensé et ce qui reste à faire. Le **coût engagé** mesure le passé ; le **reste à faire réestimé** intègre les faits nouveaux ; leur somme, le **coût à terminaison**, est la meilleure estimation du coût final, que l'on compare au budget initial, phase par phase.

*Coût.* Le projet coûterait 830 k€, soit 30 k€ (3,75 %) de plus que le budget. Ce chiffre global rassure à tort : il résulte de **54 k€ de dépassements** dans quatre phases, compensés en partie par un gain de 24 k€ sur les ensacheuses, qui ne se reproduira pas. Les dépassements les plus forts en proportion touchent les phases de mise au point du sachet (+ 21,15 % pour la conception et les essais, + 15 % pour les essais industriels) : ils naissent de la nouveauté du matériau, ce qui laisse penser que d'autres surprises sont possibles. Le budget ne comportant aucune réserve pour aléas, chaque dépassement doit être approuvé par le comité. Le coût du projet n'est pas le seul enjeu : le papier filtre plus cher renchérira durablement le coût des sachets, hors du budget du projet ; cette conséquence doit être mesurée et intégrée au prix de revient des tisanes.

*Délai.* Le calendrier initial n'avait aucune marge sur le jalon : le premier aléa sur le chemin critique devait le faire manquer. Le gain sur les ensacheuses ne sert à rien, parce que cette tâche n'est plus critique (5 semaines de marge) : seul compte le chemin critique, désormais porté par les essais de conservation. Le retard de deux semaines sur le jalon a un coût commercial, l'engagement pris envers les enseignes, et un coût direct, les anciens étuis supplémentaires.

*Qualité.* La dérive a une cause qualité : deux plantes, parmi les meilleures ventes, perdaient leur arôme dans le nouveau sachet. Refaire les essais était le bon choix au regard de l'objectif premier du projet, une conservation au moins égale à celle des sachets actuels ; valider avec un écart d'arôme aurait réduit le coût et le délai au prix de la satisfaction des clients et de l'image de la marque. Le triptyque qualité, coût, délai se lit ici comme un arbitrage assumé : la qualité a été préservée au prix de 20 k€ et de deux semaines pour les nouveaux essais, et de 20 k€ pour le seul papier qui tienne au pliage (qualification et bobines plus chères).

*Actions correctives.* (1) **Dissocier les deux plantes** : lancer les essais industriels et la bascule des 138 autres références dès l'adaptation des ensacheuses et la qualification du fournisseur d'étuis, et basculer la menthe poivrée et la fleur d'oranger en dernier, après leurs essais ; la bascule pourrait s'achever vers la semaine 36, à condition que les essais industriels puissent se faire sur deux temps. (2) **Faire passer en tête de la bascule les références livrées aux enseignes**, pour tenir la promesse là où elle compte. (3) Ajuster dès maintenant les commandes d'anciens étuis au nouveau calendrier. (4) Négocier le prix du papier filtre (engagement de volume, contrat de plusieurs années) ou rechercher un second fabricant après la bascule. (5) Faire valider par le comité le coût à terminaison de 830 k€ et constituer une réserve pour aléas sur la fin du projet. (6) Tenir une revue d'avancement mensuelle jusqu'à la fin de la bascule.

**Conclusion** : à fin janvier, le projet coûterait 830 k€ (+ 3,75 %) et la bascule finirait deux semaines après le jalon ; ces dérives viennent d'un choix de qualité justifié, mais le gain ponctuel sur les ensacheuses masque des dépassements de 54 k€. Dissocier les deux plantes et donner la priorité aux références des enseignes permettrait de tenir le jalon.

**Réponses tolérées**
- Écart exprimé en « budget − coût à terminaison » (négatif = dépassement), si le sens est annoncé et la lecture juste.
- Méthode de la valeur acquise évoquée en complément, sans calcul, ou présentée comme non applicable faute d'avancement physique.
- Autre action corrective qui agit sur le chemin critique (essais de conservation menés sur deux lieux, par exemple), si elle est justifiée et ne sacrifie pas la qualité.
- Proposition de demander aux enseignes un report du jalon, si elle est argumentée (transparence, qualité) et assortie d'une contrepartie.

**Erreurs fréquentes**
- `JUR-T10` — Comparer le coût engagé au budget total (211 contre 800) pour conclure que le projet est « sous le budget » ; additionner coût engagé et budget initial au lieu du reste à faire.
- `JUR-T03` — S'arrêter à l'écart global de 3,75 % sans voir les compensations entre phases, ni relier les écarts aux faits de la revue.
- `JUR-T05` — Analyse purement financière, qui oublie la qualité (conservation de l'arôme) et l'engagement commercial envers les enseignes.
- `JUR-T02` — Proposer d'accélérer l'adaptation des ensacheuses, tâche qui n'est plus critique.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 794-796 : revues d'avancement, triptyque qualité, coûts, délais, risques du projet ; l. 802-805 : suivi budgétaire, calcul et analyse des écarts) ; guide p. 121 | coût à terminaison, écarts par phase, dérives | [V] | F05 § 1, § 2, § 5, § 8 |

---

### 2.4 Identifier et hiérarchiser les risques du projet (1 pt)

**Compétences visées :**
- `2.5.a` — Identifier les risques rencontrés par l'organisation (risques d'un projet, typologie)
- `2.5.b` — Analyser les risques rencontrés par l'organisation (cotation, criticité, hiérarchie)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Cinq risques formulés comme des événements, typés (commercial et stratégique ; opérationnel de qualité ; opérationnel d'approvisionnement ; financier ; humain et opérationnel) et cotés selon les échelles : enseigne **3 × 4 = 12** ; humidité **3 × 3 = 9** ; fournisseur unique **2 × 4 = 8** ; anciens emballages **4 × 2 = 8** ; formation **3 × 2 = 6** | 0,5 |
| 2.4-02 | Hiérarchie (fournisseur unique avant anciens emballages, gravité plus forte) ; **deux risques critiques** (enseigne réticente, humidité), trois majeurs ; traitement des risques critiques (réduire : rencontrer l'enseigne et lui proposer un calendrier, essais en atmosphère humide et maîtrise de l'humidité de l'atelier) et des majeurs portés par le chemin critique ; propriétaire et suivi de chaque risque | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **cartographie des risques du projet** : identifier chaque risque comme un événement (cause, conséquence), le typer, coter sa **probabilité** et sa **gravité** sur les échelles données, calculer sa **criticité** (probabilité × gravité), le classer et proposer un traitement (éviter, réduire, transférer, accepter). La matrice probabilité × gravité visualise la hiérarchie.
- Alternatives acceptées : matrice dessinée à la place du tableau ; autre typologie justifiée (risque de réputation pour l'humidité, risque de conformité à l'engagement commercial pour l'enseigne) ; cotation différente d'un niveau si elle est argumentée par les faits de l'annexe, hiérarchie notée en cohérence.

**Conventions rappelées** (annexe 2.5)

- Échelles de 1 à 4 ; gravité au niveau le plus élevé des critères atteints ; criticité ≥ 9 critique, 6 à 8 majeure, ≤ 4 modérée ; à criticité égale, gravité la plus forte en premier.

**Calculs détaillés**

| Rang | Risque (événement) | Nature | Probabilité | Gravité | Criticité | Classe |
|---:|---|---|---|---|---:|---|
| 1 | Une enseigne refuse la bascule de ses références en octobre 2029 | commercial et stratégique (relation avec un client, marques propres des enseignes) | 50 % → **3** | perte possible d'un client (4,2 M€), et en tout cas bascule de ses références reportée d'octobre 2029 à janvier 2030 (plus de 6 semaines de retard) → **4** | **12** | critique |
| 2 | Des sachets s'ouvrent en production par temps humide | opérationnel (qualité du produit), image de la marque | 40 % → **3** | 120 k€ → **3** | **9** | critique |
| 3 | Le seul cartonnier qualifié fait défaut pendant la bascule | opérationnel (approvisionnement, dépendance) | 15 % → **2** | 8 semaines d'arrêt → **4** | **8** | majeure |
| 4 | Le stock d'anciens emballages à détruire dépasse encore la prévision | financier | 70 % → **4** | 30 k€ → **2** | **8** | majeure |
| 5 | La formation des huit conducteurs ne suffit pas | humain et opérationnel (compétences) | 40 % → **3** | 40 k€ et 1 semaine → **2** | **6** | majeure |

Les risques 3 et 4 ont la même criticité : le défaut du cartonnier passe en premier (gravité 4 contre 2).

**Réponse attendue**

Un **risque** est un événement incertain qui, s'il survient, compromet un objectif ; sa **criticité**, produit de sa probabilité et de sa gravité sur des échelles communes, permet de comparer des risques de nature différente et de concentrer l'effort de maîtrise sur les plus critiques. La cartographie relie chaque risque à l'objectif qu'il menace : ici la qualité, le coût, le délai et la relation avec les enseignes.

Les deux risques **critiques** menacent la raison d'être du projet. Le refus d'une enseigne (12) n'est pas un risque technique : c'est un risque **commercial et stratégique**, parce que les marques des enseignes représentent 27 % du chiffre d'affaires et qu'une enseigne en pèse 4,2 M€. Traitement : **réduire**, en rencontrant l'enseigne dès février, avec les échantillons, pour convenir d'un calendrier (bascule de ses références au renouvellement de janvier 2030, ou en dernier en 2029) et préparer la production en double emballage de ses seules références si elle maintient sa position ; l'**accepter** sans rien faire mettrait en péril la promesse faite aux deux autres. L'humidité (9) menace la qualité, objectif premier : **réduire**, en ajoutant aux essais industriels des essais en atmosphère humide, en maîtrisant l'humidité de l'atelier d'ensachage pendant l'été (déshumidification de la zone des ensacheuses) et en contrôlant la tenue des sachets à chaque série ; un plan de repli (retour provisoire à l'ancien sachet pour les lots touchés) limite la gravité.

Parmi les risques **majeurs**, deux touchent la bascule, tâche critique : le défaut du cartonnier arrêterait le projet 8 semaines (réduire par un stock de sécurité d'étuis et la qualification d'un second cartonnier dès la fin de la bascule) ; la formation insuffisante des conducteurs retarderait la bascule d'une semaine (réduire en formant les huit conducteurs dès l'adaptation de leur ensacheuse, grâce aux 5 semaines de marge de D2). Les anciens emballages (8) relèvent d'un pilotage des commandes au plus juste. Chaque risque a un propriétaire (service commercial, qualité, achats, méthodes) et un indicateur suivi à chaque revue.

**Conclusion** : deux risques critiques, l'un commercial, l'autre de qualité, doivent être traités avant l'été ; les risques majeurs qui pèsent sur la bascule menacent le délai, déjà en retard de deux semaines sur le jalon.

**Réponses tolérées**
- Cotation de la gravité de l'enseigne à 3, seulement si le candidat écarte explicitement le retard (bascule de ses seules références en janvier 2030, jugée compatible avec l'engagement envers les deux autres enseignes) et la perte du client : criticité 9, risque toujours critique.
- Risque de réputation retenu pour l'humidité ou pour l'enseigne, en plus de la nature principale.
- Traitement par transfert (clause de pénalité, assurance) mentionné en complément, s'il reste proportionné à un groupe de 386 salariés.

**Erreurs fréquentes**
- `JUR-P02` — Ne pas appliquer les échelles (coter à l'intuition) ou additionner probabilité et gravité.
- `JUR-T10` — Formuler des thèmes (« le fournisseur ») au lieu d'événements ; oublier la règle de départage des ex aequo.
- `JUR-T09` — Traitements disproportionnés ou hors du cas (changer de matériau, abandonner le projet, cellule de crise permanente).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.5 (l. 835-837 : cartographie des risques, types de risques, notion de criticité) ; partie 2.2 (l. 796 : risques du projet) ; guide p. 121 et p. 123 | typologie, cotation, hiérarchie, traitement | [V] | F08 § 0, § 1, § 2 ; F05 § 6 |

---

### 2.5 Rédiger la note de reporting au comité de pilotage (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.2.e` — Produire une synthèse rédigée et structurée concernant le pilotage du projet
- `2.5.e` — Produire une synthèse rédigée et structurée sur la gestion des risques

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Avancement et dérives : conception achevée, première ensacheuse adaptée, 211 k€ engagés ; coût à terminaison 830 k€ (+ 30 k€, + 3,75 %), dont 54 k€ de dépassements compensés par les ensacheuses ; bascule le 9 novembre, 2 semaines après le jalon ; projet achevé le 7 décembre 2029 ; cause : la qualité (deux plantes) | 0,5 |
| 2.5-02 | Risques majeurs : enseigne réticente (12) et humidité (9) critiques, cartonnier unique et formation des conducteurs qui pèsent sur la bascule ; traitements et responsables | 0,5 |
| 2.5-03 | Décisions demandées au comité, datées et proportionnées : valider 830 k€ et une réserve pour aléas ; dissocier les deux plantes et faire passer les références des enseignes en tête ; rencontrer l'enseigne réticente ; essais en atmosphère humide ; stock de sécurité d'étuis ; revue mensuelle ; note structurée, 20 lignes au maximum, qui prend position | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une **note de reporting de projet** (situation, dérives et causes, risques, décisions demandées), qui reprend les résultats des questions 2.1 à 2.4 sans les recalculer et propose des décisions au comité de pilotage, avec une **synthèse des risques** hiérarchisés et de leur traitement.
- Alternatives acceptées : présentation par feux (vert, orange, rouge) sur la qualité, le coût et le délai, si chaque feu est justifié par un chiffre ; plan différent (constats, options, recommandation), si les éléments demandés sont présents.

**Réponse attendue** (exemple de note, 20 lignes au maximum)

> **Note au comité de pilotage du 15 février 2029 — projet « Sachet nature » (contrôle de gestion)**
>
> **1. Avancement.** La conception est achevée, la première ensacheuse adaptée ; 211 k€ sont engagés sur un budget de 800 k€.
>
> **2. Coût.** Le coût à terminaison atteint 830 k€ (+ 30 k€, + 3,75 %). Ce chiffre masque 54 k€ de dépassements : nouveaux essais de la menthe et de la fleur d'oranger (+ 20 k€), papier filtre plus cher (+ 20 k€ avec la qualification), anciens étuis (+ 12 k€), conception (+ 2 k€), compensés par l'adaptation plus rapide des ensacheuses (− 24 k€). Le papier renchérira aussi le coût de nos sachets après le projet : à chiffrer.
>
> **3. Délai.** Les nouveaux essais, nécessaires pour garantir l'arôme de deux de nos meilleures ventes, sont devenus critiques : la bascule finirait le 9 novembre, deux semaines après la date promise aux enseignes. Le projet resterait achevé le 7 décembre 2029.
>
> **4. Risques.** Deux risques critiques : le refus d'une enseigne de changer ses emballages avant janvier (4,2 M€ de chiffre d'affaires) et l'ouverture des sachets par temps humide (120 k€). Le cartonnier unique et la formation des conducteurs menacent la bascule.
>
> **5. Décisions proposées.** (a) Valider 830 k€ et une réserve pour aléas d'environ 5 % (40 k€). (b) Basculer les 138 autres références sans attendre les deux plantes, et livrer d'abord les références des enseignes : jalon tenu. (c) Rencontrer l'enseigne réticente en février. (d) Essais en atmosphère humide avant l'été ; stock de sécurité d'étuis ; conducteurs formés dès l'adaptation de leur machine. (e) Revue d'avancement mensuelle jusqu'à la fin de la bascule.

**Grille** : critères 1 à 6 de la grille de notation (concept, mobilisation, faits du cas, analyse, préconisation, forme). La note doit rendre compte (coût, délai, qualité), hiérarchiser les risques et proposer au comité des décisions datées, sans sacrifier la qualité au calendrier, conformément à la demande de la présidente.

**Réponses tolérées**
- Montant de réserve pour aléas différent, s'il est justifié (par exemple par les coûts des risques critiques ou par un pourcentage du reste à faire).
- Recommandation de demander aux enseignes un décalage de deux semaines, si elle est argumentée et accompagnée de la priorité donnée à leurs références.

**Erreurs fréquentes**
- `JUR-T03` — Note qui résume les calculs sans proposer de décision ni de date.
- `JUR-T06` — Longueur dépassée, absence de structure.
- `JUR-T05` — Note réduite au coût, sans qualité, délai ni risques, ou sans lien avec la relation aux enseignes.
- `JUR-T09` — Préconisations disproportionnées pour un groupe de 386 salariés, ou fondées sur un outil numérique à choisir.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 806 : tableau de bord du projet et reporting) ; guide p. 113 et p. 121 | note de reporting au comité de pilotage | [V] | F05 § 7 |
| Programme UE 3, partie 2.5 (l. 843-844 : synthèse sur la gestion des risques) ; guide p. 123 | synthèse des risques et de leur traitement | [V] | F08 § 2 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck` sur le dossier : 0 erreur, 0 avertissement ; budget initial par tâche et par trimestre, budget cumulé, réseau des tâches restantes et calendrier établi avant la revue recalculés par l'outil ; budget par phase, coût à terminaison et écarts par phase, cotation des risques recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2250/donnees.py`).
- [x] Données partagées du sujet n° 50 respectées : présentation commune reprise mot pour mot ; projet « Sachet nature » de l'axe 2, achevé en 2029 ; 140 références ; quatre ensacheuses à l'usine de Brauvignac ; Mme Sophie CAVARNAC cheffe de projet ; début de février 2029 ; chiffre d'affaires d'une enseigne cohérent avec les 27 % des marques des enseignes (46,8 × 27 % / 3 = 4,2 M€).
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans les questions ; valeur acquise et courbe en S citées comme alternatives, non exigées ; aucune actualisation, aucun critère de choix d'investissement, aucun financement du projet ; aucune TVA, aucun impôt.
- [x] Conventions écrites dans les annexes : coût horaire, trimestres et répartition, semaines et planning, jalon, coût à terminaison et écart, échelles et classes de criticité, arrondis ; coûts engagés et restes à faire déclarés « à utiliser tels quels » et expliqués par les faits de la revue.
- [x] Entités et personnes fictives ; enseignes, fournisseurs, laboratoire, bureau d'études et constructeur non nommés ; aucun matériau de marque, aucune règle réelle sur les emballages, les déchets ou l'agriculture biologique ; propriétés des matériaux présentées comme faits du cas ; compte rendu et propos fictifs.
