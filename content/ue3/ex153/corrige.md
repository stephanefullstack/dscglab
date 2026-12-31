# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 153 — Dossier 2 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F05 pilotage des projets (§ 0, compétences 2.2.a à 2.2.e ; § 1, conventions ; § 2, triptyque qualité, coût, délai et revues d'avancement ; § 3, budget du projet ; § 4, réseau et diagramme de Gantt à partir d'un texte ; § 5, courbe en S et valeur acquise ; § 6, risques du projet ; § 7, tableau de bord et reporting ; § 8, pièges), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (planification de référence : dates, marges totales et libres, chemin critique ; budget du projet par tâche, ressources comprises, et par mois, budget cumulé ; valeur acquise du projet et des tâches A à E : écarts, indices, coût final estimé ; replanification à la fin de janvier 2029 sans mesure, avec chaque mesure et avec les deux : durées, marges, chemins critiques ; tableau de bord du projet : valeurs, écarts aux cibles ; surcoût des mesures, coûts finaux, solde de la réserve pour aléas et lecture horizontale de la courbe en S recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Planification de référence tirée de la description du projet (antériorités, dates au plus tôt et au plus tard, marges, chemin critique) ; mise en service en octobre 2029 vérifiée et commentée | `2.2.b` Élaborer la planification du projet | 1 |
| 2.2 Budget du projet : coût des tâches (ressources et coûts unitaires), budget mensuel et budget cumulé en k€ et en %, courbe en S et profil commenté | `2.2.a` Concevoir le plan de financement d'un projet | 1,5 |
| 2.3 Valeur acquise à la fin de janvier 2029 par tâche et pour le projet : CBTP, CBTE, CRTE, écarts de coût et de délai, IPC, IPD ; interprétation ; propos du chef de projet discuté | `2.2.c` Réaliser un suivi de l'avancement et des coûts du projet | 1,5 |
| 2.4 Coût final estimé ; replanification (novembre 2029, le trieur devient critique) ; dates et coûts finaux avec chaque mesure et avec les deux ; appréciation des mesures (coûts, délais, qualité, risques) | `2.2.d` Analyser les résultats obtenus | 1 |
| 2.5 Note au comité de pilotage du projet (20 lignes au maximum) : avancement et dérives, décisions, tableau de bord du projet, lien avec le deuxième axe du plan et les débouchés des associés | `2.2.e` Produire une synthèse rédigée et structurée concernant le pilotage du projet | 1 |
| **Dossier 2 – Piloter le chantier de l'unité de Clairsoult : budget du projet, valeur acquise et replanification** | | **6** |

---

## DOSSIER 2 – PILOTER LE CHANTIER DE L'UNITÉ DE CLAIRSOULT : BUDGET DU PROJET, VALEUR ACQUISE ET REPLANIFICATION (6 points)

### 2.1 Établir la planification de référence du projet (1 pt)

**Compétence visée :**
- `2.2.b` — Élaborer la planification du projet (diagramme construit à partir d'un texte, durées, marges, chemin critique)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Concepts présentés (antériorité, dates au plus tôt et au plus tard, marge totale, chemin critique) ; antériorités tirées du texte : B après A ; C après B ; **D et E après A** (commande à la fin des études) ; **F après C, D et E** ; **G après C** ; **I après C, D et E** (lancé avec l'installation) ; **H après F et G** ; **J après H et I** ; K après J ; réseau ou diagramme de Gantt cohérent | 0,5 |
| 2.1-02 | Dates au plus tôt et au plus tard (tableau ci-dessous) ; marges totales **D 2, E 1, G 1, I 2**, les autres nulles ; chemin critique **A-B-C-F-H-J-K** (19 mois) ; mise en service à la **fin du mois 19 (octobre 2029)**, conforme au plan ; commentaire : aucune marge sur le projet, chemin critique tenu par le génie civil, trieur optique à un mois du chemin critique | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **réseau des antériorités**, parcouru en avant pour les dates au plus tôt et en arrière, depuis la mise en service, pour les dates au plus tard, et le **diagramme de Gantt**, qui place les tâches sur les mois et fait voir les chevauchements. La description du projet doit d'abord être transformée en tableau des antériorités : le programme attend des diagrammes construits « à partir de données brutes (textes) ».
- Alternatives acceptées : réseau en tâches sur les nœuds ou sur les flèches ; dates comptées à partir de 0 (A de 0 à 3, mise en service à la date 19) si la fin est bien située à la fin d'octobre 2029 ; Gantt seul s'il porte les dates au plus tard et les marges.

**Conventions rappelées** (annexe 2.4)

- Mois 1 = avril 2028, mois 10 = janvier 2029, mois 19 = octobre 2029 ; une tâche de durée *d* commencée au mois *m* occupe les mois *m* à *m* + *d* − 1 ; marge totale = début au plus tard − début au plus tôt.

**Calculs détaillés**

*Planification de référence (mois numérotés de 1)*

| Tâche | Durée | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale |
|---|---:|---|---:|---:|---:|---:|---:|
| A Études d'exécution | 3 | — | 1 | 3 | 1 | 3 | **0** |
| B Terrassement et fondations | 2 | A | 4 | 5 | 4 | 5 | **0** |
| C Bâtiment | 6 | B | 6 | 11 | 6 | 11 | **0** |
| D Lignes (nettoyage, décorticage, conditionnement) | 6 | A | 4 | 9 | 6 | 11 | 2 |
| E Trieur optique | 7 | A | 4 | 10 | 5 | 11 | 1 |
| F Installation | 3 | C, D, E | 12 | 14 | 12 | 14 | **0** |
| G Raccordements | 2 | C | 12 | 13 | 13 | 14 | 1 |
| I Recrutement de l'équipe | 3 | C, D, E | 12 | 14 | 14 | 16 | 2 |
| H Essais | 2 | F, G | 15 | 16 | 15 | 16 | **0** |
| J Formation de l'équipe | 2 | H, I | 17 | 18 | 17 | 18 | **0** |
| K Démarrage | 1 | J | 19 | 19 | 19 | 19 | **0** |

Chemins : A-B-C-F-H-J-K = 3 + 2 + 6 + 3 + 2 + 2 + 1 = **19 mois** (critique) ; A-E-F-H-J-K = 3 + 7 + 3 + 2 + 2 + 1 = 18 ; A-B-C-G-H-J-K = 18 ; A-D-F-H-J-K = 17 ; A-B-C-I-J-K = 17. La mise en service intervient à la **fin d'octobre 2029** (mois 19), comme le prévoit le plan. Marges libres (non exigées) : égales aux marges totales.

*Diagramme de Gantt du planning de référence* (■ = mois occupé au plus tôt ; □ = marge)

| Tâche | 1 avr. | 2 mai | 3 juin | 4 juil. | 5 août | 6 sept. | 7 oct. | 8 nov. | 9 déc. | 10 janv. | 11 févr. | 12 mars | 13 avr. | 14 mai | 15 juin | 16 juil. | 17 août | 18 sept. | 19 oct. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | ■ | ■ | ■ | | | | | | | | | | | | | | | | |
| B | | | | ■ | ■ | | | | | | | | | | | | | | |
| C | | | | | | ■ | ■ | ■ | ■ | ■ | ■ | | | | | | | | |
| D | | | | ■ | ■ | ■ | ■ | ■ | ■ | □ | □ | | | | | | | | |
| E | | | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | □ | | | | | | | | |
| F | | | | | | | | | | | | ■ | ■ | ■ | | | | | |
| G | | | | | | | | | | | | ■ | ■ | □ | | | | | |
| I | | | | | | | | | | | | ■ | ■ | ■ | □ | □ | | | |
| H | | | | | | | | | | | | | | | ■ | ■ | | | |
| J | | | | | | | | | | | | | | | | | ■ | ■ | |
| K | | | | | | | | | | | | | | | | | | | ■ |

**Réponse attendue**

Planifier le projet, c'est fixer le mois de chaque tâche compte tenu de ses antériorités. La **date au plus tôt** d'une tâche est le mois qui suit la fin de son dernier prédécesseur ; sa **date au plus tard** est le dernier mois où elle peut commencer sans retarder la mise en service. La **marge totale** mesure le retard qu'une tâche peut prendre sans retarder la fin du projet ; le **chemin critique**, formé des tâches sans marge, fixe sa durée.

Le chemin critique est celui du génie civil puis de la mise en route : études, fondations, bâtiment, installation, essais, formation, démarrage. Les équipements ont de la marge, mais peu : le trieur optique n'a qu'**un mois** de marge, les lignes deux mois. Le plan tient la mise en service d'octobre 2029, mais le projet n'a **aucune marge globale** : tout retard sur une tâche critique, ou de plus d'un mois sur le trieur, décale la mise en service, alors que les premières livraisons aux industriels sont prévues en novembre 2029. Les jalons à suivre en revue d'avancement sont la fin des fondations, la fin du bâtiment, la livraison du trieur et la fin des essais.

**Conclusion** : la planification de référence conduit bien à une mise en service en octobre 2029, sans aucune marge, sur un chemin critique tenu par le génie civil ; le trieur optique est la tâche la plus proche du chemin critique.

**Réponses tolérées**
- Dates comptées à partir de 0 si l'écriture est cohérente.
- Recrutement placé après le bâtiment seul (I après C) : mêmes dates au plus tôt, marge de 2 mois inchangée.
- Recrutement lié au début de l'installation (même début que F) : marge de I égale à celle de F si la lecture est expliquée ; chemin critique et mise en service inchangés.
- Marges libres calculées en plus, si elles sont justes.

**Erreurs fréquentes**
- `JUR-T10` — Oublier une antériorité multiple (F après C, D **et** E ; J après H **et** I) ou faire commencer les équipements après les fondations alors qu'ils sont commandés à la fin des études ; calculer les dates au plus tard sans repartir de la mise en service.
- `JUR-P02` — Ne pas appliquer la convention des mois (tâche de 6 mois commencée au mois 6 achevée au mois 11, non au mois 12).
- `JUR-T02` — Donner une durée sans la traduire en date (octobre 2029) ni la rapprocher des livraisons prévues aux industriels.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-801 : diagrammes « à partir de données brutes (textes) » ; Gantt, marges, chemin critique, jalons) ; guide p. 121 | planification du projet | [V] | F05 § 0, § 4 |
| `ue3/00_LISEZMOI.md`, conventions d'ordonnancement (périodes numérotées de 1) | dates, marges | [V] | F05 § 1 |
| Diagramme de Gantt (Henry L. Gantt, années 1910) | lecture calendaire | [V] programme ; [S] origine | F13 § 8 |

---

### 2.2 Établir le budget du projet et sa courbe en S (1,5 pt)

**Compétence visée :**
- `2.2.a` — Concevoir le plan de financement d'un projet (budget du projet par tâche et par période)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Concept présenté (budget du projet = coûts par tâche et par période, plan de financement au sens du programme) ; coûts calculés à partir des ressources : **A = 2 700 h × 100 € + 90 k€ = 360 k€** ; **F = 6 000 h × 120 € + 3 × 60 k€ = 900 k€** ; **J = 30 × 2 × 5 000 € + 60 k€ = 360 k€** ; budget total **15 000 k€** ; coûts mensuels des tâches (A 120 ; B 600 ; C 700 ; D 800 ; E 300 ; F 300 ; G 300 ; I 30 ; H 120 ; J 180 ; K 150) | 0,5 |
| 2.2-02 | Budget mensuel **120 ; 120 ; 120 ; 1 700 ; 1 700 ; 1 800 ; 1 800 ; 1 800 ; 1 800 ; 1 000 ; 700 ; 630 ; 630 ; 330 ; 120 ; 120 ; 180 ; 180 ; 150** ; cumul (CBTP) **120 ; 240 ; 360 ; 2 060 ; 3 760 ; 5 560 ; 7 360 ; 9 160 ; 10 960 ; 11 960 ; 12 660 ; 13 290 ; 13 920 ; 14 250 ; 14 370 ; 14 490 ; 14 670 ; 14 850 ; 15 000** et en % (dont **79,73 %** à la fin de janvier 2029) ; courbe tracée ou décrite | 0,5 |
| 2.2-03 | Profil commenté : départ lent (études, **2,40 %**), pente très forte de juillet 2028 à janvier 2029 (**11 600 k€, 77,33 %** : fondations, bâtiment, acomptes des équipements), longue queue de février à octobre 2029 (**3 040 k€, 20,27 %**) ; conséquences : l'essentiel de l'argent est engagé avant les phases les plus délicates (installation, essais), le suivi doit porter sur l'avancement physique et les délais plus que sur les dépenses ; la courbe est la référence datée des revues d'avancement | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **budget du projet par tâche et par période** (le « plan de financement » du programme), qui chiffre chaque tâche (coût donné, ou quantités de ressources × coûts unitaires), le répartit sur ses mois selon la planification au plus tôt de la question 2.1, puis le cumule. Le cumul forme la **courbe en S** du coût budgété du travail prévu (CBTP), référence de chaque revue d'avancement.
- Alternatives acceptées : budget présenté par tâche et par mois ou par seuls totaux mensuels ; courbe tracée ou décrite par ses paliers ; cumul en k€ et en % sur la même ligne.

**Conventions rappelées** (annexe 2.4)

- Coût d'une tâche réparti à parts égales sur ses mois, tâches à leur date au plus tôt ; budget cumulé = CBTP cumulé ; k€ sans décimale, pourcentages à deux décimales.

**Calculs détaillés**

*Coût des tâches* : A = 2 700 × 100 € = 270 k€ + 90 k€ = **360 k€** (120 par mois, mois 1 à 3) ; B 1 200 / 2 = 600 (mois 4-5) ; C 4 200 / 6 = 700 (6-11) ; D 4 800 / 6 = 800 (4-9) ; E 2 100 / 7 = 300 (4-10) ; F = 6 000 × 120 € = 720 k€ + 3 × 60 = 180 k€, soit **900 k€** (300 par mois, 12-14) ; G 600 / 2 = 300 (12-13) ; I 90 / 3 = 30 (12-14) ; H 240 / 2 = 120 (15-16) ; J = 30 × 2 × 5 000 € = 300 k€ + 60 k€ = **360 k€** (180 par mois, 17-18) ; K 150 (19). Total : 360 + 1 200 + 4 200 + 4 800 + 2 100 + 900 + 600 + 90 + 240 + 360 + 150 = **15 000 k€**.

*Budget du projet par mois et budget cumulé (k€)*

| Mois | Tâches imputées | Budget du mois | Cumul (CBTP) | Cumul (%) |
|---|---|---:|---:|---:|
| 1 avril 2028 | A 120 | 120 | 120 | 0,80 |
| 2 mai 2028 | A 120 | 120 | 240 | 1,60 |
| 3 juin 2028 | A 120 | 120 | 360 | 2,40 |
| 4 juillet 2028 | B 600 ; D 800 ; E 300 | 1 700 | 2 060 | 13,73 |
| 5 août 2028 | B 600 ; D 800 ; E 300 | 1 700 | 3 760 | 25,07 |
| 6 septembre 2028 | C 700 ; D 800 ; E 300 | 1 800 | 5 560 | 37,07 |
| 7 octobre 2028 | C 700 ; D 800 ; E 300 | 1 800 | 7 360 | 49,07 |
| 8 novembre 2028 | C 700 ; D 800 ; E 300 | 1 800 | 9 160 | 61,07 |
| 9 décembre 2028 | C 700 ; D 800 ; E 300 | 1 800 | 10 960 | 73,07 |
| 10 janvier 2029 | C 700 ; E 300 | 1 000 | **11 960** | **79,73** |
| 11 février 2029 | C 700 | 700 | 12 660 | 84,40 |
| 12 mars 2029 | F 300 ; G 300 ; I 30 | 630 | 13 290 | 88,60 |
| 13 avril 2029 | F 300 ; G 300 ; I 30 | 630 | 13 920 | 92,80 |
| 14 mai 2029 | F 300 ; I 30 | 330 | 14 250 | 95,00 |
| 15 juin 2029 | H 120 | 120 | 14 370 | 95,80 |
| 16 juillet 2029 | H 120 | 120 | 14 490 | 96,60 |
| 17 août 2029 | J 180 | 180 | 14 670 | 97,80 |
| 18 septembre 2029 | J 180 | 180 | 14 850 | 99,00 |
| 19 octobre 2029 | K 150 | 150 | 15 000 | 100,00 |
| **Total** | | **15 000** | | |

*Profil* : avril à juin 2028, 360 k€ (2,40 %) ; juillet 2028 à janvier 2029, 1 700 × 2 + 1 800 × 4 + 1 000 = **11 600 k€ (77,33 %)** ; février à octobre 2029, **3 040 k€ (20,27 %)**. Les deux fabrications d'équipements (6 900 k€, 46 % du budget) sont payées par acomptes pendant la construction du bâtiment.

**Réponse attendue**

Le **budget du projet** affecte à chaque mois les coûts des tâches qui s'y déroulent, selon la planification retenue ; son cumul forme la **courbe en S** du coût budgété du travail prévu, qui dit, à chaque date, combien de travail (valorisé au budget) devrait être fait. C'est la référence à laquelle la valeur acquise et les coûts réels seront comparés.

La courbe de Clairsoult est une **S très dissymétrique** : un départ lent (études), une pente très forte pendant sept mois, où le génie civil et la fabrication des équipements se superposent, puis une longue queue de neuf mois où il ne reste que 20 % du budget (fin du bâtiment, installation, raccordements, essais, recrutement, formation, démarrage). Trois conséquences pour le pilotage :
- à la fin de janvier 2029, le travail prévu représentait près de **80 %** du budget : les dépenses à venir sont faibles, et un dérapage de coût sur la fin du projet pèsera peu sur le budget total ;
- mais les tâches de la queue sont toutes sur le chemin critique (sauf G et I) et sont les plus délicates (réglage des lignes, essais, formation d'une équipe nouvelle) : **leur risque porte sur le délai et la qualité** bien plus que sur le coût ;
- le suivi par les seules dépenses serait trompeur pendant la pente (les acomptes des fabricants gonflent les dépenses sans dire où en est le chantier) : il faut mesurer l'avancement physique (question 2.3).

**Conclusion** : le budget de 15 000 k€ prévoit que les quatre cinquièmes du travail, valorisé au budget, soient réalisés avant février 2029 ; la courbe en S fixe la référence de la revue d'avancement de la fin de janvier (11 960 k€) et montre que la suite du projet se jouera surtout sur le calendrier.

**Réponses tolérées**
- Courbe dessinée sans le tableau, si les cumuls de la fin de janvier 2029 et de la fin d'octobre 2029 sont lisibles ; cumul en k€ seulement : moitié des points de l'item 2.2-02.
- Budget établi avec les dates au plus tard en complément (pour montrer l'effet des marges sur le calendrier des dépenses), si le budget au plus tôt est d'abord établi.

**Erreurs fréquentes**
- `JUR-P02` — Ne pas appliquer la convention de répartition (coût d'une tâche placé sur son premier mois) ou oublier les ressources de A, F ou J (coût de l'engin de levage compté une seule fois, salaires de la formation comptés pour un seul mois).
- `JUR-T10` — Confondre budget du projet et financement du projet (emprunts, apports) : le dossier ne porte que sur les coûts par tâche et par période.
- `JUR-T03` — Tracer la courbe sans en commenter le profil ni les conséquences pour le suivi.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-794 : plan de financement (budget) du projet, revues d'avancement) ; guide p. 121 | budget du projet par tâche et par période | [V] | F05 § 0, § 3 |
| `ue3/00_LISEZMOI.md`, conventions du budget d'un projet (répartition uniforme, dates au plus tôt, cumul = CBTP) | budget et courbe en S | [V] | F05 § 1, § 5 |

---

### 2.3 Mesurer l'avancement et la performance du projet à la fin de janvier 2029 (1,5 pt)

**Compétence visée :**
- `2.2.c` — Réaliser un suivi de l'avancement et des coûts du projet (coût budgété du travail prévu, coût réel du travail effectué, coût budgété du travail effectué, écarts, indices)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Concepts présentés (CBTP, CBTE sur l'avancement physique, CRTE) ; par tâche, CBTP **A 360 ; B 1 200 ; C 3 500 ; D 4 800 ; E 2 100** (total **11 960**) et CBTE **A 360 ; B 1 200 ; C 2 730 ; D 4 800 ; E 1 470** (total **10 560**) ; CRTE **11 000** | 0,5 |
| 2.3-02 | Écarts et indices par tâche (tableau ci-dessous) et pour le projet : écart de coût **− 440** et écart de délai **− 1 400**, tous deux défavorables ; IPC **0,9600** ; IPD **0,8829** ; avancement réalisé **70,40 %** pour **79,73 %** prévu | 0,5 |
| 2.3-03 | Interprétation : surcoût né du sol (fondations − 360, dalles renforcées − 200 ; hors fondations − 80, compensé en partie par la remise sur les lignes + 120) ; retard concentré sur le bâtiment (− 770, tâche critique) et le trieur (− 630, IPD 0,70, sans surcoût : acomptes à l'avancement) ; propos de M. FONTRELLE réfuté : avancement physique **70,40 %** et non 73,33 % des dépenses ; les **960 k€** « de moins que prévu » sont l'écart total (CBTP − CRTE = − 440 − (− 1 400)) : un retard qui masque un surcoût ; conclusion | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **méthode de la valeur acquise**, qui compare à la fin de janvier le coût budgété du travail prévu (CBTP), le coût budgété du travail effectué (CBTE, mesuré sur l'**avancement physique**) et le coût réel du travail effectué (CRTE). Elle seule sépare la dérive de coût (CBTE − CRTE) du décalage de calendrier (CBTE − CBTP), que la comparaison des dépenses au budget confond. Les indices rendent les tâches comparables entre elles.
- Alternatives acceptées : indices calculés pour le projet seulement si l'interprétation par tâche s'appuie sur les écarts ; courbes en S du CBTE et du CRTE ajoutées au graphique de la question 2.2 ; lecture horizontale de la courbe (retard d'environ 1,2 mois en valeur), en complément.

**Conventions rappelées** (annexe 2.4)

- CBTP d'une tâche = budget cumulé des mois 1 à 10 ; CBTE = budget × avancement physique ; CRTE = coût réel engagé ; écart de coût = CBTE − CRTE ; écart de délai = CBTE − CBTP ; négatif = défavorable ; IPC = CBTE / CRTE ; IPD = CBTE / CBTP ; indices à quatre décimales.

**Calculs détaillés**

*Valeur acquise par tâche à la fin de janvier 2029 (fin du mois 10, k€)*

| Tâche | Budget | CBTP | Avancement | CBTE | CRTE | Écart de coût | Écart de délai | IPC | IPD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A Études d'exécution | 360 | 360 | 100 % | 360 | 360 | 0 | 0 | 1,0000 | 1,0000 |
| B Terrassement et fondations | 1 200 | 1 200 | 100 % | 1 200 | 1 560 | **− 360** | 0 | 0,7692 | 1,0000 |
| C Bâtiment | 4 200 | 5 × 700 = 3 500 | 65 % | 2 730 | 2 930 | **− 200** | **− 770** | 0,9317 | 0,7800 |
| D Lignes | 4 800 | 4 800 | 100 % | 4 800 | 4 680 | **+ 120** | 0 | 1,0256 | 1,0000 |
| E Trieur optique | 2 100 | 7 × 300 = 2 100 | 70 % | 1 470 | 1 470 | 0 | **− 630** | 1,0000 | 0,7000 |
| F à K | 3 040 | 0 | 0 % | 0 | 0 | 0 | 0 | – | – |
| **Projet** | **15 000** | **11 960** | | **10 560** | **11 000** | **− 440** | **− 1 400** | **0,9600** | **0,8829** |

*Projet* : écart de coût = 10 560 − 11 000 = **− 440** (défavorable) ; écart de délai = 10 560 − 11 960 = **− 1 400** (défavorable) ; IPC = 10 560 / 11 000 = **0,9600** ; IPD = 10 560 / 11 960 = **0,8829** ; avancement réalisé = 10 560 / 15 000 = **70,40 %** pour 11 960 / 15 000 = 79,73 % prévu.

*Propos de M. FONTRELLE* : dépenses / budget = 11 000 / 15 000 = 73,33 % ≠ avancement physique 70,40 % ; « 960 k€ de moins que prévu » = CBTP − CRTE = 11 960 − 11 000 = **960** = écart de coût − écart de délai = − 440 − (− 1 400).

*Écart de coût hors fondations* : − 440 − (− 360) = **− 80** (bâtiment − 200, lignes + 120).

*Lecture horizontale de la courbe en S* (facultative) : le travail réalisé (10 560) correspond au budget cumulé prévu entre la fin de novembre (9 160) et la fin de décembre 2028 (10 960) : 8 + (10 560 − 9 160) / 1 800 = 8,78 mois ; le projet a réalisé en 10 mois ce qui était prévu en 8,78, soit environ **1,2 mois** de retard en valeur.

**Réponse attendue**

La valeur acquise mesure ce qui a été réalisé (CBTE) au regard de ce qui était prévu (CBTP) et de ce que cela a coûté (CRTE). À la fin de janvier 2029, le projet a réalisé 70,40 % de son travail pour 79,73 % prévus (IPD de 0,8829) et chaque euro dépensé a produit 0,96 € de travail budgété (IPC de 0,96). Il est à la fois **en retard** et **en surcoût**.

- **Fondations (B) et bâtiment (C)** : le sol argileux explique l'essentiel du surcoût (− 360 sur les fondations, − 200 sur le bâtiment, dont les dalles ont été renforcées sur la zone reprise), soit 560 k€ sur un surcoût de 440 k€ après la remise sur les lignes. Le retard des fondations a décalé d'un mois le début du bâtiment, **tâche critique** : 65 % réalisés pour 83,33 % prévus (− 770).
- **Trieur optique (E)** : retard marqué (IPD 0,70 ; 70 % fabriqués pour 100 % prévus), sans surcoût, parce que les acomptes suivent l'avancement constaté ; sa marge d'un mois ne suffit pas à absorber deux mois de retard (question 2.4).
- **Lignes (D) et études (A)** : achevées à temps ; la remise sur le transport (+ 120) compense une partie du surcoût du génie civil.

**Le propos de M. FONTRELLE** est doublement inexact. D'une part, l'avancement d'un projet se mesure par le travail réalisé valorisé au budget (70,40 %), non par les dépenses (73,33 %) : les dépenses comptent le surcoût des fondations comme du travail fait. D'autre part, les 960 k€ « de moins que prévu » sont l'**écart total**, qui mélange coût et délai : le projet a moins dépensé parce qu'il a moins avancé (− 1 400), et ce qu'il a fait lui a coûté plus que prévu (− 440). Le budget n'est pas tenu.

**Conclusion** : le projet est en retard et en surcoût ; le surcoût a une cause identifiée et en grande partie ponctuelle (le sol), mais le retard touche une tâche critique (le bâtiment) et une tâche presque critique (le trieur) : seule la replanification dira ce qu'il devient pour la mise en service.

**Réponses tolérées**
- IPD interprété comme « environ 12 % de retard en valeur » s'il est précisé qu'il ne mesure pas le retard en mois.
- Retard exprimé à partir des tâches (un mois sur le bâtiment, deux mois sur le trieur) plutôt que sur la courbe.
- Écart total calculé en complément, s'il n'est pas utilisé seul pour conclure.

**Erreurs fréquentes**
- `JUR-T10` — Inverser les signes (CRTE − CBTE), mesurer l'avancement par les dépenses (73,33 %) au lieu de l'avancement physique, ou prendre le budget total de la tâche comme CBTP (C 4 200 au lieu de 3 500).
- `JUR-T03` — Reprendre la conclusion de M. FONTRELLE (« le budget est tenu ») sans séparer coût et délai.
- `JUR-T02` — Calculer les indices sans les relier aux faits de l'annexe 2.2 (sol argileux, caméras du trieur, remise sur le transport).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 802-805 : « courbe en S, suivi budgétaire (coût budgété du travail prévu, coût réel du travail effectué, coût budgété du travail effectué), calcul et analyse des écarts ») ; guide p. 121 (écart total, écart sur coût, écart sur délai ; indices de performance des coûts et des délais) | valeur acquise, écarts, indices | [V] | F05 § 0, § 5 |
| Écart total = CBTP − CRTE = écart de coût − écart de délai | lecture du propos du chef de projet | [V] guide pour le terme ; [S] formule | F05 § 1, § 5 |

---

### 2.4 Analyser les résultats et replanifier (1 pt)

**Compétence visée :**
- `2.2.d` — Analyser les résultats obtenus (coût final estimé, date de mise en service révisée, chemin critique, actions correctives au regard du triptyque qualité, coûts, délais et des risques du projet)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Coût final estimé = 15 000 / 0,96 = **15 625 k€**, dépassement **625 k€ (4,17 %)**, dans l'enveloppe de **15 750 k€** (réserve entamée de 625, solde **125**) ; limite de la convention (dérive des fondations reconduite sur des tâches de montage et de formation ; variante 11 000 + 4 440 = 15 440 k€) ; replanification : C et E achevés à la fin de mars 2029 (mois 12), F avril-juin, H juillet-août, J septembre-octobre, K **novembre 2029 (mois 20)**, **un mois de retard** ; le chemin critique change : **deux chemins critiques** (C-F-H-J-K et E-F-H-J-K), le trieur devient critique ; G 1 mois et I 2 mois de marge | 0,5 |
| 2.4-02 | Mesures : **mesure 1** surcoût 3 000 × 120 € × 50 % + (2 × 2 − 3) × 60 = **240 k€**, mise en service en octobre, coût final **15 865 k€** (réserve dépassée de **115**), raccordements devenus critiques ; **mesure 2** surcoût **30 k€**, octobre, **15 655 k€** (solde de la réserve **95**) ; **les deux** : **septembre 2029**, **15 895 k€** (dépassement de 145), presque toutes les tâches critiques (G et I compris) ; appréciation : coût d'un mois de retard 200 k€ à comparer (la mesure 2 coûte bien moins, la mesure 1 plus qu'elle ne fait gagner), qualité (formation sur des réglages provisoires, réglage des lignes en deux équipes et coactivité avec l'électricien), risques (trieur non confirmé, pas de marge) ; conclusion argumentée | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : la **projection du coût final** selon la convention (budget / IPC), discutée ; la **replanification** des tâches restantes (réseau recalculé à partir de la fin de janvier avec les durées révisées), refaite pour chaque mesure ; l'analyse des mesures selon le **triptyque qualité, coûts, délais** et les **risques du projet**, avec le coût d'un mois de retard comme référence.
- Alternatives acceptées : replanification présentée sur le Gantt de la question 2.1 ; mesure 2 modélisée en scindant les essais (à vide, en charge) ou en notant que la formation chevauche le second mois d'essais ; comparaison des mesures présentée en tableau.

**Conventions rappelées** (annexe 2.4)

- Coût final estimé = budget total / IPC ; le surcoût d'une mesure s'ajoute au coût final estimé ; k€ sans décimale.

**Calculs détaillés**

*Coût final estimé* = 15 000 / (10 560 / 11 000) = 15 000 / 0,96 = **15 625 k€** ; dépassement = **625 k€** (4,17 % du budget) ; reste à faire = 15 625 − 11 000 = 4 625 k€ ; enveloppe = 15 000 + 750 = 15 750 k€ : solde de la réserve **125 k€**. Variante (dérive non reconduite) : 11 000 + (15 000 − 10 560) = **15 440 k€**.

*Replanification à la fin de janvier 2029 (mois numérotés de 1)*

| Tâche | Durée (restante) | Antériorités | Sans mesure : début – fin | Marge | Mesure 1 : début – fin | Mesure 2 : début – fin | Les deux : début – fin |
|---|---:|---|---|---:|---|---|---|
| C Bâtiment | 2 | — | 11 – 12 | **0** | 11 – 12 | 11 – 12 | 11 – 12 |
| E Trieur optique | 2 | — | 11 – 12 | **0** | 11 – 12 | 11 – 12 | 11 – 12 |
| F Installation | 3 (2 avec la mesure 1) | C, E | 13 – 15 | **0** | 13 – 14 | 13 – 15 | 13 – 14 |
| G Raccordements | 2 | C | 13 – 14 | 1 | 13 – 14 (marge 0) | 13 – 14 | 13 – 14 (marge 0) |
| I Recrutement | 3 | C, E | 13 – 15 | 2 | 13 – 15 | 13 – 15 | 13 – 15 (marge 0) |
| H Essais (à vide, puis en charge) | 2 | F, G | 16 – 17 | **0** | 15 – 16 | 16 – 17 | 15 – 16 |
| J Formation | 2 | H, I (mesure 2 : essais à vide et I) | 18 – 19 | **0** | 17 – 18 | 17 – 18 | 16 – 17 |
| K Démarrage | 1 | J (et fin des essais) | **20** | **0** | **19** | **19** | **18** |
| **Mise en service** | | | **novembre 2029** | | **octobre 2029** | **octobre 2029** | **septembre 2029** |

Chemins critiques sans mesure : C-F-H-J-K = 2 + 3 + 2 + 2 + 1 = 10 mois et E-F-H-J-K = 10 mois après la fin de janvier, soit la fin du mois 20. Le bâtiment a glissé d'un mois (début décalé, durée inchangée) ; le trieur a glissé de deux mois pour une marge d'un mois : chacun décale à lui seul la mise en service d'un mois.

*Surcoût et comparaison des mesures (k€)*

Mesure 1 : 3 000 h × 120 € × 50 % = 180 k€ de majoration ; engins : 2 × 2 × 60 = 240 k€ au lieu de 3 × 60 = 180 k€, soit + 60 k€ ; surcoût = **240 k€**.

| Situation | Mise en service | Surcoût | Coût final estimé | Solde de la réserve (15 750 − coût) | Coût du retard (200 par mois) | Tâches sans marge |
|---|---|---:|---:|---:|---:|---|
| Sans mesure | novembre 2029 | 0 | 15 625 | + 125 | 200 | C, E, F, H, J, K |
| Mesure 1 | octobre 2029 | 240 | 15 865 | **− 115** | 0 | C, E, F, **G**, H, J, K |
| Mesure 2 | octobre 2029 | 30 | 15 655 | + 95 | 0 | C, E, F, essais à vide, J, K |
| Les deux | septembre 2029 | 270 | 15 895 | **− 145** | 0 | toutes sauf les essais en charge |

**Réponse attendue**

*Coût final.* Selon la convention, le projet coûterait **15 625 k€**, soit 625 k€ de plus que le budget, ce qui consomme l'essentiel de la réserve pour aléas (il en resterait 125 k€). Cette projection applique à tout le reste du projet la performance des fondations ; or le surcoût vient d'un aléa de sol aujourd'hui traité, et les équipements sont achetés à prix convenu : si la dérive ne se reproduisait pas, le coût final serait de 15 440 k€. Mais le reste du projet est fait de montage, de réglages et de formation, où les dérives sont fréquentes : la fourchette de 15 440 à 15 625 k€ est à retenir, avec une réserve devenue mince.

*Délai et chemin critique.* La mise en service glisse à la **fin de novembre 2029**, un mois après la date du plan, alors que les premières livraisons aux industriels sont prévues en novembre : le retard coûte 200 k€ (prestation de décorticage prolongée, ventes décalées). Le **chemin critique change** : au chemin du bâtiment s'ajoute celui du trieur optique, qui dépend d'un fabricant dont le retard n'est pas encore confirmé par écrit. Deux branches critiques en parallèle (bâtiment et trieur), qui se rejoignent à l'installation, rendent le projet plus fragile : un mois de plus sur le trieur ferait glisser la mise en service à décembre.

*Mesure 1 (installation en deux équipes).* Elle rattrape le mois perdu, mais coûte **240 k€**, plus que le mois de retard qu'elle évite (200 k€), et porte le coût final au-delà de l'enveloppe (− 115) : il faudrait une décision de la directrice générale. Elle rend les raccordements critiques et fait travailler deux équipes de monteurs à côté de l'électricien, en soirée, sur des réglages qui demandent de l'attention : risques de qualité et de sécurité.

*Mesure 2 (formation pendant les essais en charge).* Elle rattrape aussi le mois perdu, pour **30 k€** seulement, et reste dans l'enveloppe. Son risque est qualitatif : former l'équipe sur des lignes encore en réglage ; la session de remise à niveau le réduit, et la formation sur des lignes en marche réelle a aussi un intérêt pédagogique. Elle suppose que les 30 salariés soient recrutés à la fin de juin 2029 (un mois de marge).

*Les deux mesures.* Elles avanceraient la mise en service à septembre, sans gain commercial (les livraisons commencent en novembre), pour 270 k€ et un dépassement de l'enveloppe, en rendant presque toutes les tâches critiques. Leur seul intérêt serait de constituer un mois de sécurité contre un nouveau retard du trieur.

**Conclusion** : la mesure 2 est à retenir tout de suite (30 k€ pour éviter 200 k€) ; la mesure 1 ne se justifie pas aujourd'hui sur le plan des coûts, mais doit être préparée comme mesure de secours, à décider à la fin de mars 2029, avant le début de l'installation, si la livraison du trieur glisse encore.

**Réponses tolérées**
- Choix de la mesure 1 seule, s'il est justifié par le risque qualité de la mesure 2 et si le dépassement de l'enveloppe est signalé.
- Choix des deux mesures, s'il est justifié par le risque de nouveau retard du trieur et si le coût et la disparition des marges sont signalés.
- Coût final calculé avec l'IPC arrondi (identique ici) ; écarts à 1 k€ près.

**Erreurs fréquentes**
- `JUR-T10` — Ajouter les deux mois de retard du trieur au mois de retard du bâtiment (mise en service en janvier 2030) sans tenir compte de la marge du trieur ni du fait que les deux retards portent sur des chemins parallèles.
- `JUR-P02` — Oublier le surcoût des engins de levage dans la mesure 1, ou ne pas ajouter le surcoût des mesures au coût final estimé.
- `JUR-T03` — Retenir une mesure sur son seul effet sur le délai, sans la comparer au coût d'un mois de retard ni apprécier ses effets sur la qualité et sur les marges des autres tâches.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 795-796 : triptyque qualité, coûts, délais ; risques du projet ; l. 806 : tableau de bord du projet et reporting) ; guide p. 121 | analyse des résultats, actions correctives | [V] | F05 § 2, § 6 |
| Coût final estimé = budget total / IPC (convention écrite dans l'annexe) ; variante CRTE + (budget − CBTE) | projection du coût final | [S] | F05 § 1, § 5 |

---

### 2.5 Rédiger la note au comité de pilotage du projet (20 lignes au maximum) (1 pt)

**Compétence visée :**
- `2.2.e` — Produire une synthèse rédigée et structurée concernant le pilotage du projet

**Barème (1 pt)** — grille de notation d'une réponse rédigée

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Point d'avancement et dérives (retard et surcoût, causes, coût final estimé 15 625 k€ dans l'enveloppe de 15 750, mise en service en novembre 2029 sans mesure) ; tableau de bord de quatre à six indicateurs avec formule, valeur et cible : avancement **70,40 %** (prévu 79,73 %), IPC **0,96** (cible 0,98), IPD **0,88** (cible 0,95), coût final estimé **15 625 k€** (≤ 15 750), mise en service estimée (**novembre 2029**, octobre avec la mesure 2 ; cible octobre), salariés recrutés (0 sur 30, à suivre à partir d'avril), ou jalon (livraison du trieur confirmée par écrit) | 0,5 |
| 2.5-02 | Décisions proposées et reliées au deuxième axe du plan et aux débouchés des associés : adopter la mesure 2 (30 k€ prélevés sur la réserve) ; obtenir l'engagement écrit du fabricant du trieur et le suivre de près ; préparer la mesure 1 en secours, décision à la fin de mars ; garder le prestataire en réserve pour la récolte 2029 ; informer les industriels et les associés (contrats de culture de 2030) ; revue mensuelle sur la valeur acquise ; note structurée, 20 lignes au maximum, qui prend position | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une **note de reporting de projet** construite comme une revue d'avancement (situation, projection, décisions, indicateurs), qui reprend les résultats des questions 2.1 à 2.4 sans les recalculer (F05 § 7), et un **tableau de bord du projet** limité à quelques indicateurs reliés aux objectifs de l'annexe 2.4, dont au moins un indicateur de délai exprimé en date.
- Alternatives acceptées : présentation par feux (vert, orange, rouge) par axe qualité, coûts, délais, si chaque feu est justifié par un chiffre ; autres indicateurs pertinents avec formule et cible (solde de la réserve pour aléas, jalons franchis, défauts relevés aux essais) ; décisions différentes si elles sont argumentées par le coût du retard, la qualité et les risques.

**Réponse attendue** (exemple de note, 18 lignes environ)

> **Note au comité de pilotage — unité de Clairsoult — situation à la fin de janvier 2029**
>
> | Indicateur (formule) | Valeur | Cible | État |
> |---|---:|---:|---|
> | Avancement (travail réalisé au budget / budget) | 70,40 % | 79,73 % | en retard |
> | Indice des coûts (travail réalisé au budget / coût réel) | 0,96 | ≥ 0,98 | dépassé |
> | Indice des délais (travail réalisé / travail prévu, au budget) | 0,88 | ≥ 0,95 | en retard |
> | Coût final estimé (budget / indice des coûts) | 15 625 k€ | ≤ 15 750 k€ | réserve presque épuisée |
> | Mise en service estimée | novembre 2029 | octobre 2029 | alerte |
>
> **1. Situation.** Le chantier n'est pas « sous budget » : il a moins dépensé parce qu'il a moins avancé. Le sol argileux a coûté 560 k€ de plus (fondations et dalles) et retardé le bâtiment d'un mois ; le trieur aura deux mois de retard. Sans mesure, mise en service fin novembre 2029.
>
> **2. Décisions proposées.** (a) Former l'équipe pendant les essais en charge : retour à octobre pour 30 k€, contre 200 k€ par mois de retard. (b) Exiger du fabricant du trieur une date écrite. (c) Préparer l'installation en deux équipes (240 k€, hors réserve), décision fin mars si le trieur glisse encore. (d) Recruter les 30 salariés avant fin juin ; garder le prestataire en réserve pour la récolte 2029.
>
> **3. Enjeux et suivi.** Les livraisons aux industriels commencent en novembre 2029 et les associés hésitent à signer les contrats de culture de 2030 : les informer dès maintenant. Revue mensuelle sur la valeur acquise (réserve restante : 95 k€ après la mesure 2) ; jalons : bâtiment et trieur fin mars, fin des essais en août.

**Grille** : critères 1 à 6 de la grille de notation (concept, mobilisation, faits du cas, analyse, préconisation, forme). La note doit prendre position sur la mesure à retenir, relier chaque décision à un risque ou à un chemin critique et rester lisible pour un comité qui n'est pas spécialiste de la valeur acquise.

**Réponses tolérées**
- Plan différent (constat, causes, projection, décisions), si les éléments demandés sont présents.
- Tableau de bord de quatre indicateurs seulement, s'il couvre coûts et délais et comporte une date.
- Proposition de saisir la directrice générale d'une demande de complément de réserve, si elle est argumentée par la fragilité du calendrier.

**Erreurs fréquentes**
- `JUR-T03` — Note qui résume les calculs sans proposer de décisions ni d'indicateurs.
- `JUR-T06` — Longueur dépassée, absence de structure, sigles (CBTE, CRTE) non expliqués.
- `JUR-T05` — Note purement technique, qui ne relie pas le calendrier aux débouchés des associés et aux contrats avec les industriels.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 806 : tableau de bord du projet et reporting) ; guide p. 113 et p. 121 | note de reporting, tableau de bord du projet | [V] | F05 § 7 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck` sur le dossier : 0 erreur, 0 avertissement ; planification de référence, budget par tâche (ressources comprises) et par mois, budget cumulé, valeur acquise du projet et des tâches A à E, replanification à la fin de janvier 2029 sans mesure, avec chaque mesure et avec les deux, et tableau de bord du projet recalculés par l'outil ; surcoût des mesures, coûts finaux, solde de la réserve, variante du coût final et lecture horizontale de la courbe en S recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2298/donnees.py`).
- [x] Données partagées du sujet n° 52 respectées : présentation commune reprise mot pour mot ; unité de Clairsoult ; chantier d'avril 2028 à octobre 2029 dans le plan initial ; deuxième axe du plan ; début de février 2029.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans les questions ; aucune actualisation, aucun critère de choix d'investissement, aucune rentabilité ni aucun financement du projet ; aucune méthode de projet informatique ni aucun logiciel ; aucune TVA, aucun impôt.
- [x] Conventions écrites dans les annexes : mois numérotés, répartition uniforme, planification, valeur acquise et signes, coût final estimé et surcoût des mesures, arrondis ; coûts des tâches, ressources et coût d'un mois de retard déclarés données du cas ; objectifs du tableau de bord donnés.
- [x] Entités et personnes fictives ; bureau d'études, entreprises, fabricants, prestataire et industriels non nommés ; conséquences d'un retard présentées comme données du cas, sans règle réelle sur les contrats de travaux ou de vente ; propos fictifs.
