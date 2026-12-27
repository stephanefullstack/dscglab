# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 138 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F05 pilotage des projets (§ 0, compétences 2.2.a à 2.2.e ; § 1, conventions ; § 2, organisation projet et triptyque qualité, coût, délai ; § 3, budget du projet ; § 4, réseau et diagramme de Gantt à partir d'un texte ; § 6, risques du projet ; § 7, tableau de bord et reporting ; § 8, pièges), F06 approvisionnements et processus support (§ 0, compétences 2.3.a à 2.3.g ; § 7, application aux processus logistiques), F04 production et coûts (§ 9, cartographie des processus et coûts de la non-qualité), F12 performance globale (§ 2, facteurs clés de succès et fiche d'un indicateur), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (planning de référence : dates au plus tôt et au plus tard, marges totales, chemin critique ; plannings après le retard et après la réorganisation de la formation ; budget de référence par tâche et budget cumulé à la fin de chaque mois ; indicateurs du processus d'expédition de 2027 et coût par palette après le regroupement : valeurs, écarts aux cibles ; budget par tâche et par mois, coût de la double logistique et coûts du processus recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Planning de référence tiré du compte rendu (antériorités, dates au plus tôt et au plus tard, marges totales, durée, chemin critique) ; mise en service située par rapport au jalon de la semaine 38 | `2.2.b` Élaborer la planification du projet | 2 |
| 2.2 Budget de référence par tâche et par mois, budget cumulé en k€ et en pourcentage ; répartition des dépenses commentée et usage pour le suivi | `2.2.a` Concevoir le plan de financement d'un projet | 1,5 |
| 2.3 Effet du retard des rayonnages et de la réorganisation de la formation sur la mise en service, le chemin critique et le jalon ; coût de la double logistique ; coût par palette avant et après le regroupement ; faiblesses du processus d'expédition | `2.2.d` Analyser les résultats obtenus ; `2.3.a` Analyser la situation de gestion | 1,5 |
| 2.4 Note au comité de pilotage (20 lignes au maximum) : avancement, risque sur le jalon, décisions ; pilotage du processus d'expédition après le regroupement relié à la montée en gamme | `2.2.e` Produire une synthèse rédigée et structurée concernant le pilotage du projet ; `2.3.f` Élaborer des préconisations afin de mieux piloter la performance des activités hors production ; `2.3.g` Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support | 2 |
| **Dossier 2 – Regrouper les expéditions : planification et budget de la plateforme, retard d'un fournisseur et pilotage du processus d'expédition** | | **7** |

---

## DOSSIER 2 – REGROUPER LES EXPÉDITIONS : PLANIFICATION ET BUDGET DE LA PLATEFORME, RETARD D'UN FOURNISSEUR ET PILOTAGE DU PROCESSUS D'EXPÉDITION (7 points)

### 2.1 Établir le planning de référence du projet de plateforme (2 pts)

**Compétence visée :**
- `2.2.b` — Élaborer la planification du projet (diagramme construit à partir d'un texte, durées, marges, jalon, chemin critique)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Concepts présentés (tâche, antériorité, date au plus tôt et au plus tard, marge totale, chemin critique, jalon) ; antériorités tirées du texte : B après A ; C après B ; **E après A** ; **F après C et E** ; D après C ; G après C ; **H après A** ; **I après F et H** ; **J après D, F et G** ; **K après I et J** ; L après K ; réseau ou diagramme de Gantt cohérent | 0,5 |
| 2.1-02 | Semaines de début et de fin au plus tôt (tableau ci-dessous) ; fin du projet à la **fin de la semaine 36 (vendredi 8 septembre 2028)** ; durée **36 semaines** | 0,5 |
| 2.1-03 | Dates au plus tard et marges totales : **D 1, E 3, G 1, H 16, J 1**, les autres nulles ; chemin critique **A-B-C-F-I-K-L** (36 semaines) ; chemins voisins de 35 semaines par les quais, l'éclairage ou le transfert | 0,5 |
| 2.1-04 | Jalon : **2 semaines d'avance** sur la fin de la semaine 38 : l'objectif de délai est tenu, mais avec une faible marge ; les rayonnages, fournis par un tiers, n'ont que **3 semaines** de marge ; le bâtiment fixe la durée du projet | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **réseau des antériorités**, parcouru en avant pour les dates au plus tôt puis en arrière, depuis la fin du projet, pour les dates au plus tard, complété par le **diagramme de Gantt**, qui place les tâches sur les semaines et fait voir les chevauchements et les marges. Le compte rendu de l'annexe 2.1 doit d'abord être transformé en tableau des antériorités : le programme attend des diagrammes construits « à partir de données brutes (textes) ». Le jalon de la semaine 38 traduit l'objectif de délai du triptyque qualité, coût, délai.
- Alternatives acceptées : réseau en tâches sur les nœuds ou sur les flèches ; dates comptées à partir de 0 (A de 0 à 6, fin du projet à la date 36) si la fin est bien située à la fin de la semaine 36 ; Gantt seul s'il porte les dates au plus tard et les marges ; marges libres calculées en plus.

**Conventions rappelées** (annexe 2.5)

- Semaine 1 = du 3 au 7 janvier 2028 ; une tâche de durée *d* commencée en semaine *s* occupe les semaines *s* à *s* + *d* − 1 ; elle commence la semaine qui suit la fin de ses prédécesseurs.
- Marge totale = début au plus tard − début au plus tôt ; chemin critique = tâches de marge totale nulle ; avance sur le jalon = 38 − semaine de fin de la mise en service.

**Calculs détaillés**

*Planning de référence (semaines numérotées de 1)*

| Tâche | Durée | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale |
|---|---:|---|---:|---:|---:|---:|---:|
| A Études et choix des entreprises | 6 | — | 1 | 6 | 1 | 6 | **0** |
| B Terrassement et fondations | 5 | A | 7 | 11 | 7 | 11 | **0** |
| C Construction du bâtiment | 15 | B | 12 | 26 | 12 | 26 | **0** |
| D Quais de chargement | 4 | C | 27 | 30 | 28 | 31 | 1 |
| E Fabrication et livraison des rayonnages | 17 | A | 7 | 23 | 10 | 26 | 3 |
| F Montage des rayonnages | 4 | C, E | 27 | 30 | 27 | 30 | **0** |
| G Éclairage et équipements de sécurité | 4 | C | 27 | 30 | 28 | 31 | 1 |
| H Recrutement des préparateurs | 8 | A | 7 | 14 | 23 | 30 | 16 |
| I Formation des préparateurs | 3 | F, H | 31 | 33 | 31 | 33 | **0** |
| J Transfert des stocks | 2 | D, F, G | 31 | 32 | 32 | 33 | 1 |
| K Essais | 2 | I, J | 34 | 35 | 34 | 35 | **0** |
| L Mise en service | 1 | K | 36 | 36 | 36 | 36 | **0** |

*Chemins* : A-B-C-F-I-K-L = 6 + 5 + 15 + 4 + 3 + 2 + 1 = **36 semaines** (critique) ; A-B-C-D-J-K-L, A-B-C-G-J-K-L et A-B-C-F-J-K-L = 35 ; A-E-F-I-K-L = 6 + 17 + 4 + 3 + 2 + 1 = 33 ; A-H-I-K-L = 20.

*Diagramme de Gantt simplifié* (semaines occupées au plus tôt ; entre parenthèses, la marge totale)

| Tâche | Semaines au plus tôt | Mois |
|---|---|---|
| A | 1 à 6 | janvier – mi-février |
| B | 7 à 11 | mi-février – mars |
| C | 12 à 26 | mars – juin |
| E (3) | 7 à 23 | mi-février – juin |
| H (16) | 7 à 14 | mi-février – début avril |
| D (1), F, G (1) | 27 à 30 | juillet |
| I ; J (1) | 31 à 33 ; 31 à 32 | août |
| K | 34 à 35 | août |
| L | 36 | début septembre |

*Jalon* : 38 − 36 = **2 semaines d'avance** ; la plateforme serait en service le vendredi 8 septembre 2028, avec deux semaines de battement avant le jalon du 22 septembre et la semaine de rodage qui précède le pic.

**Réponse attendue**

Planifier le projet, c'est fixer la semaine de chaque tâche compte tenu de ses antériorités. La **date au plus tôt** d'une tâche est la semaine qui suit la fin de son dernier prédécesseur ; sa **date au plus tard** est la dernière semaine où elle peut commencer sans retarder la fin du projet. La **marge totale** mesure le retard qu'une tâche peut prendre sans retarder la mise en service ; le **chemin critique**, formé des tâches sans marge, fixe la durée du projet. Le **jalon** est une date imposée qui traduit l'objectif de délai.

Le chemin critique est celui du bâtiment : études, fondations, bâtiment, montage des rayonnages, formation, essais, mise en service. Tout retard sur le gros œuvre retarde la plateforme. Les quais, l'éclairage et le transfert des stocks n'ont qu'une semaine de marge : le projet a en fait **quatre chemins de 35 ou 36 semaines**, ce qui le rend fragile. Les rayonnages, commandés à un fournisseur extérieur, n'ont que trois semaines de marge, alors que BRENNALEC ne maîtrise pas leur fabrication ; seul le recrutement dispose d'une marge confortable (16 semaines).

**Conclusion** : la plateforme serait en service à la fin de la semaine 36, deux semaines avant le jalon : l'objectif de délai est tenu dans le planning de référence, mais la marge est mince et deux tâches confiées à des tiers (bâtiment, rayonnages) la conditionnent.

**Réponses tolérées**
- Dates comptées à partir de 0 (fin du projet à la date 36), si l'écriture est cohérente.
- Marges libres calculées en plus, si elles sont justes (D 0, E 3, G 0, H 16, J 1).
- D et G rattachés à C et E (lecture de « pendant le montage des rayonnages ») : dates de fin inchangées dans le planning de référence, points accordés.
- Gantt dessiné par semaine sans tableau, si les dates au plus tard et les marges y figurent.

**Erreurs fréquentes**
- `JUR-T10` — Oublier une antériorité multiple (F après C **et** E ; J après D, F **et** G ; K après I **et** J) ou faire commencer la fabrication des rayonnages après le bâtiment, alors qu'elle commence à la commande, à la fin des études ; calculer les dates au plus tard sans repartir de la fin du projet.
- `JUR-P02` — Ne pas appliquer la convention des semaines (faire commencer B en semaine 6) ou situer la fin du projet en semaine 37.
- `JUR-T02` — Donner une durée sans la traduire en date (8 septembre 2028) ni la comparer au jalon.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-792 : diagrammes « à partir de données brutes (textes) » ; l. 795 : triptyque qualité, coûts, délais ; l. 799-801 : diagramme de Gantt, marges, jalons, chemin critique) ; guide p. 121 | planning de référence | [V] | F05 § 0, § 2, § 4 |

---

### 2.2 Établir le budget de référence du projet (1,5 pt)

**Compétence visée :**
- `2.2.a` — Concevoir le plan de financement d'un projet (budget du projet par tâche et par période)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Coûts calculés : F = 6 × 4 × 2,5 = **60 k€** ; I = 18 + 900 × 30 € = **45 k€** ; J = 80 × 250 € + 10 = **30 k€** ; budget total **4 200 k€** ; coûts hebdomadaires (A 15, B 80, C 140, D 60, F 15, G 75, H 10, I 15, J 15, K 15, L 25) ; rayonnages (**800 k€**) imputés en totalité à la semaine 23, en juin | 0,5 |
| 2.2-02 | Budget par tâche et par mois (tableau ci-dessous) : **60 ; 210 ; 570 ; 570 ; 560 ; 1 500 ; 600 ; 105 ; 25** ; cumul **60 ; 270 ; 840 ; 1 410 ; 1 970 ; 3 470 ; 4 070 ; 4 175 ; 4 200** (1,43 % ; 6,43 % ; 20,00 % ; 33,57 % ; 46,90 % ; **82,62 %** ; 96,90 % ; 99,40 % ; 100 %) | 0,5 |
| 2.2-03 | Répartition commentée : **76,19 %** du budget de mars à juin, **35,71 %** en juin (fin du bâtiment et paiement des rayonnages), queue réduite de juillet à septembre ; usage : référence datée des revues d'avancement (à la fin de février, 270 k€ prévus), suivi des engagements tâche par tâche et du décaissement de juin ; budget à réviser si le calendrier change | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **budget du projet par période**, qui affecte à chaque mois les coûts des tâches qui s'y déroulent d'après le planning au plus tôt, et son **cumul**, exprimé en k€ et en pourcentage du budget total. Le cumul forme la courbe des dépenses prévues : c'est la référence à laquelle chaque revue d'avancement compare les coûts engagés. Le programme range ce budget sous le « plan de financement (budget) du projet ».
- Alternatives acceptées : budget hebdomadaire puis regroupé par mois ; présentation par mois sans le détail par tâche si les totaux sont justes (moitié des points de l'item 2.2-02) ; courbe cumulée tracée ou décrite.

**Conventions rappelées** (annexe 2.5)

- Coût de chaque tâche réparti à parts égales sur ses semaines, sauf les rayonnages, engagés la semaine de livraison (semaine 23) ; tâches à leur date au plus tôt.
- Semaines rattachées aux mois : janvier 1 à 4, février 5 à 8, mars 9 à 13, avril 14 à 17, mai 18 à 21, juin 22 à 26, juillet 27 à 30, août 31 à 35, septembre 36 à 39 ; k€ sans décimale, pourcentages à deux décimales.

**Calculs détaillés**

*Coûts calculés* : F = 6 monteurs × 4 semaines × 2,5 k€ = 60 k€ ; I = 18 + 900 h × 0,03 k€ = 18 + 27 = 45 k€ ; J = 80 × 0,25 + 10 = 20 + 10 = 30 k€. Budget total = 90 + 400 + 2 100 + 240 + 800 + 60 + 300 + 80 + 45 + 30 + 30 + 25 = **4 200 k€**, conforme au budget approuvé.

*Budget de référence par tâche et par mois (k€)*

| Tâche (semaines) | janv. | févr. | mars | avril | mai | juin | juil. | août | sept. | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A (1-6) 15 / sem. | 60 | 30 | | | | | | | | 90 |
| B (7-11) 80 / sem. | | 160 | 240 | | | | | | | 400 |
| C (12-26) 140 / sem. | | | 280 | 560 | 560 | 700 | | | | 2 100 |
| D (27-30) 60 / sem. | | | | | | | 240 | | | 240 |
| E (livraison sem. 23) | | | | | | 800 | | | | 800 |
| F (27-30) 15 / sem. | | | | | | | 60 | | | 60 |
| G (27-30) 75 / sem. | | | | | | | 300 | | | 300 |
| H (7-14) 10 / sem. | | 20 | 50 | 10 | | | | | | 80 |
| I (31-33) 15 / sem. | | | | | | | | 45 | | 45 |
| J (31-32) 15 / sem. | | | | | | | | 30 | | 30 |
| K (34-35) 15 / sem. | | | | | | | | 30 | | 30 |
| L (36) 25 | | | | | | | | | 25 | 25 |
| **Budget du mois** | **60** | **210** | **570** | **570** | **560** | **1 500** | **600** | **105** | **25** | **4 200** |
| **Cumul** | 60 | 270 | 840 | 1 410 | 1 970 | 3 470 | 4 070 | 4 175 | 4 200 | |
| **Cumul (%)** | 1,43 | 6,43 | 20,00 | 33,57 | 46,90 | 82,62 | 96,90 | 99,40 | 100,00 | |

*Répartition* : mars à juin = 570 + 570 + 560 + 1 500 = 3 200 k€, soit **76,19 %** du budget ; juin seul = 1 500 k€, soit **35,71 %** (700 k€ de bâtiment et 800 k€ de rayonnages) ; juillet à septembre = 730 k€ (17,38 %).

**Réponse attendue**

Le **budget du projet** répartit dans le temps le coût de chaque tâche selon le planning et la règle d'engagement retenue ; son **cumul** à la fin de chaque mois est la dépense prévue à cette date. Il sert de référence au suivi : à chaque revue d'avancement, le chef de projet compare les coûts engagés au cumul prévu, tâche par tâche, et la direction financière y lit les décaissements à prévoir.

Le profil est très concentré : plus des trois quarts du budget sont engagés de mars à juin, pendant la construction du bâtiment, et plus du tiers en juin, quand s'achève le bâtiment et que les rayonnages sont payés en une fois. La fin du projet (aménagement, formation, essais, mise en service) coûte peu (17,38 % du budget) mais porte l'essentiel du risque de délai. À la fin de février, 270 k€ (6,43 %) devaient être engagés : la revue du 25 février constate des coûts conformes à ce budget. Le paiement des rayonnages à la livraison protège BRENNALEC (rien n'est payé avant d'être livré) mais fait de juin un mois lourd pour la trésorerie ; si la livraison est retardée, le décaissement glisse avec elle.

**Conclusion** : le budget de référence de 4 200 k€ est engagé pour 82,62 % à la fin de juin ; il fournit la référence datée des revues d'avancement, à condition d'être tenu à jour si le planning change.

**Réponses tolérées**
- Budget établi par semaine puis regroupé par mois, ou présentation des seuls totaux mensuels avec le cumul (voir item 2.2-02).
- Budget mensuel juste dans sa logique mais fondé sur un planning erroné à la question 2.1 : les points de l'item 2.2-02 sont accordés en cohérence avec ce planning.

**Erreurs fréquentes**
- `JUR-P02` — Ne pas appliquer la règle d'engagement de l'annexe 2.2 (rayonnages répartis sur 17 semaines) ou le rattachement des semaines aux mois (mois de quatre semaines partout).
- `JUR-T10` — Oublier les tâches dont le coût est à calculer (F, I, J), d'où un budget total différent de 4 200 k€.
- `JUR-T03` — Présenter le tableau sans commenter la concentration des dépenses ni l'usage du budget pour le suivi.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-794 : plan de financement (budget) du projet, revues d'avancement) ; guide p. 121 | budget du projet par tâche et par période | [V] | F05 § 0, § 3 |

---

### 2.3 Analyser le retard annoncé et le processus d'expédition (1,5 pt)

**Compétences visées :**
- `2.2.d` — Analyser les résultats obtenus (effet d'un retard, actions correctives, revue d'avancement)
- `2.3.a` — Analyser la situation de gestion (processus logistique)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Retard de **7 semaines** sur E, qui n'avait que **3 semaines** de marge : E devient critique, mise en service retardée de **4 semaines**, à la **fin de la semaine 40 (6 octobre 2028)** ; nouveau chemin critique **A-E-F-I-K-L** (40 semaines) ; jalon manqué de **2 semaines** ; avec la formation à l'entrepôt du port (I après H seulement) : fin de la **semaine 39 (29 septembre)**, chemin critique **A-E-F-J-K-L**, jalon manqué d'**une semaine** | 0,5 |
| 2.3-02 | Double logistique due au retard : 1 mois de prolongation × 60 000 × 1,25 = **75 000 €** + 4 × 28 × 250 = **28 000 €**, soit **103 000 €** ; avec la réorganisation : baux non prolongés, 3 × 7 000 = **21 000 €** (**82 000 €** évités) ; coût par palette **120 €** en 2027 (2 880 000 / 24 000) et **90 €** après le regroupement (2 160 000 / 24 000), soit 720 000 € par an ; **96 €** au volume de 2031 | 0,5 |
| 2.3-03 | Faiblesses du processus actuel : étapes sans valeur ajoutée (chargement, transport, déchargement, contrôle et rangement avant toute préparation ; navette entre entrepôts pour **30 %** des commandes) ; erreurs **1,80 %** des commandes (**116 640 €**) ; délai moyen **3,6 jours** (5 jours pour les commandes des deux entrepôts) et **91 %** de commandes complètes à la date, loin des cibles ; conséquences pour les épiceries fines, l'export et les coffrets de la gamme haut de gamme (trois de ces mesures suffisent ; le coût des erreurs est valorisé, non exigé) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : la **replanification** du réseau avec la nouvelle durée de la tâche retardée, qui montre que l'effet d'un retard sur la fin du projet dépend de la **marge totale** de la tâche (retard du projet = retard de la tâche − marge, s'il est positif) ; la même méthode mesure l'effet d'une **modification d'antériorité** sur une tâche non critique. Le coût de la double logistique est un **coût différentiel** : seuls les coûts que le retard ajoute par rapport au planning de référence sont retenus. Pour le processus, une **cartographie du processus** d'expédition (étapes, acteurs, coûts, indicateurs) et un **coût par palette** (coût du processus / unité d'œuvre) avant et après le regroupement.
- Alternatives acceptées : raisonnement par les chemins sans refaire tout le tableau, si les durées des chemins sont justes ; mesure du délai en dates (6 octobre, 29 septembre) ; coût par commande en complément (80 € en 2027) ; analyse du processus présentée sous forme de schéma.

**Conventions rappelées** (annexes 2.4 et 2.5)

- Baux dénoncés pour le 30 septembre 2028 ; prolongation par mois entier, tout mois commencé dû, loyer majoré de 25 % ; navettes de 2027 réparties sur 50 semaines : (1 150 + 250) / 50 = 28 navettes par semaine, à 250 € ; main-d'œuvre indépendante de la date de mise en service.
- Coût par palette = coût annuel du processus / palettes expédiées ; pourcentages à deux décimales, délais à une décimale.

**Calculs détaillés**

*Effet du retard* : E dure 17 + 7 = 24 semaines (semaines 7 à 30). F ne peut commencer qu'en semaine 31 (au lieu de 27) : F 31-34, I 35-37, J 35-36, K 38-39, L **40**.

| Chemin | Référence | Après le retard | Après le retard, formation déplacée |
|---|---:|---:|---:|
| A-B-C-F-I-K-L | **36** | 36 | — |
| A-E-F-I-K-L | 33 | **40** | — |
| A-E-F-J-K-L | 32 | 39 | **39** |
| A-B-C-D (ou G)-J-K-L | 35 | 35 | 35 |
| A-H-I-K-L | 20 | 20 | 6 + 8 + 3 + 2 + 1 = 20 |

Retard du projet = 7 − 3 = **4 semaines** ; nouveau chemin critique **A-E-F-I-K-L** ; marges après le retard : B et C 4, D et G 5, J 1, H 20 ; le bâtiment a désormais quatre semaines de marge. Fin de la mise en service : semaine 40 (vendredi 6 octobre 2028) ; écart au jalon : 38 − 40 = **−2 semaines**, et la plateforme démarrerait pendant le pic, sans rodage.

*Formation déplacée* (I après H seulement) : I se déroule en semaines 15 à 17 (marge 19) ; J 35-36, K 37-38, L **39** ; chemin critique **A-E-F-J-K-L** (6 + 24 + 4 + 2 + 2 + 1 = 39) ; écart au jalon −1 semaine : mise en service le vendredi 29 septembre, sans semaine de rodage avant le pic.

*Coût de la double logistique dû au retard*

| | Retard seul | Retard et formation déplacée |
|---|---:|---:|
| Fin de la mise en service | semaine 40 (6 octobre) | semaine 39 (29 septembre) |
| Semaines de retard sur la référence (semaine 36) | 4 | 3 |
| Mois de prolongation des baux (au-delà du 30 septembre) | 1 (octobre) | 0 |
| Loyers de prolongation : (36 000 + 24 000) × 1,25 × mois | 75 000 | 0 |
| Navettes : 28 × 250 = 7 000 € par semaine de retard | 28 000 | 21 000 |
| **Coût de la double logistique dû au retard** | **103 000** | **21 000** |

La réorganisation évite 103 000 − 21 000 = **82 000 €**. Les pénalités de retard du fournisseur (40 k€ au plus) ne couvriraient pas le coût du retard sans réorganisation.

*Coût du processus d'expédition (€)*

| | 2027 | Après le regroupement (2029) |
|---|---:|---:|
| Loyers (36 000 + 24 000) × 12 | 720 000 | — |
| Navettes (1 150 + 250) × 250 | 350 000 | — |
| Charge de la plateforme | — | 680 000 |
| Main-d'œuvre | 1 560 000 | 1 320 000 |
| Autres charges | 250 000 | 160 000 |
| **Total** | **2 880 000** | **2 160 000** |
| **Coût par palette** (/ 24 000) | **120** | **90** |

Économie : 720 000 € par an, 30 € par palette ; l'objectif de 90 € est atteint juste, au volume de 2027. Avec 22 500 palettes en 2031 : 2 160 000 / 22 500 = **96 €**, au-dessus de la cible, parce que les coûts de la plateforme sont presque tous fixes.

*Qualité et délais en 2027* : erreurs 648 / 36 000 = **1,80 %** (cible 0,50 %), coût 648 × 180 = **116 640 €** ; commandes servies par les deux entrepôts 10 800 / 36 000 = **30 %** ; délai moyen 0,70 × 3 + 0,30 × 5 = **3,6 jours ouvrés** (cible 2) ; commandes complètes à la date 32 760 / 36 000 = **91 %** (cible 98 %).

**Réponse attendue**

Un retard sur une tâche ne retarde le projet que s'il dépasse sa **marge totale**. Les rayonnages avaient trois semaines de marge ; un retard de sept semaines retarde donc la mise en service de quatre semaines et fait passer le chemin critique par le fournisseur : c'est désormais lui, et non plus le bâtiment, qui fixe la date de mise en service. Le jalon est manqué de deux semaines et la bascule tomberait au début du pic de fin d'année, au moment où sortent les coffrets de la gamme haut de gamme (annexe 2.3) : le risque n'est pas seulement un coût, c'est un risque sur la qualité de service aux clients que la montée en gamme veut conquérir. Accélérer le bâtiment ne servirait à rien : il a maintenant quatre semaines de marge.

La proposition de M. Tanguy BRIZOLEC agit sur une tâche **non critique** à l'origine (la formation) en levant l'une de ses antériorités : la formation ne dépend plus des rayonnages montés et sort du chemin critique. La mise en service gagne une semaine (semaine 39), les baux n'ont pas à être prolongés et 82 000 € sont évités ; le jalon reste manqué d'une semaine et la semaine de rodage est perdue. Il reste à négocier avec le fournisseur une **livraison en deux lots**, qui permettrait de commencer le montage plus tôt, et à faire jouer les pénalités, plafonnées à 40 k€. Une formation sur d'autres rayonnages que ceux de la plateforme demande aussi une courte mise en situation sur place pendant les essais.

Le **processus d'expédition** actuel est un processus support coûteux et lent. Avant qu'un préparateur ne touche une palette, celle-ci a été chargée, transportée, déchargée, contrôlée et rangée : autant d'étapes **sans valeur ajoutée** pour le client, qui coûtent les loyers et les navettes (1 070 000 €, 37,15 % du coût du processus). Le stock est coupé en deux : 30 % des commandes attendent une navette entre entrepôts, ce qui porte leur délai à 5 jours et explique en partie le délai moyen de 3,6 jours et les 9 % de commandes incomplètes ou en retard. Les erreurs (1,80 %, 116 640 €) pèsent le plus sur les commandes composées à la main, celles des épiceries fines et de l'export, où une erreur sur une série datée atteint la marque (annexe 2.4). Dans la **chaîne de valeur** de Porter (1985), la logistique fait partie des activités principales : pour une marque qui veut se différencier par la qualité et les séries datées, une erreur ou un retard sur un coffret détruit de la valeur perçue. Le regroupement supprime les étapes inutiles et ramène le coût par palette à 90 €, mais ce coût est surtout fixe : si les volumes des marques de distributeurs baissent, le coût par palette remonte (96 € en 2031), et l'indicateur devra être lu avec le nombre de commandes et de colis préparés.

**Conclusion** : le retard des rayonnages fait manquer le jalon de deux semaines et coûte 103 000 € ; la réorganisation de la formation ramène le retard à une semaine et le coût à 21 000 €, sans tenir le jalon. Le regroupement est justifié par les faiblesses du processus actuel (coût, erreurs, délais), à condition de piloter aussi la qualité de service.

**Réponses tolérées**
- Coût des navettes compté à partir du nombre de navettes usine-entrepôts seul (23 par semaine, 5 750 €), si l'hypothèse est écrite : moitié des points de la partie navettes.
- Ajout des pénalités du fournisseur en déduction du coût, si elles sont présentées à part comme une récupération incertaine et non comme un coût évité.
- D et G rattachés à C et E : après le retard, leur marge est de 1 semaine au lieu de 5, la mise en service reste en semaine 40 (semaine 39 avec la réorganisation) ; points accordés.
- Mention que le report de la mise en service après le pic (janvier 2029) serait une autre option, à chiffrer en loyers et navettes, si elle est présentée comme une piste et non comme un calcul attendu.

**Erreurs fréquentes**
- `JUR-T10` — Conclure que le projet prend sept semaines de retard sans tenir compte de la marge des rayonnages, ou garder l'ancien chemin critique.
- `JUR-P02` — Ne pas appliquer la convention de prolongation (tout mois commencé dû, loyer majoré) ou compter la main-d'œuvre dans le coût du retard.
- `JUR-T03` — Paraphraser la description du processus sans en tirer les étapes sans valeur ajoutée, ni relier les erreurs et les délais à la dispersion des stocks.
- `JUR-T05` — Analyse purement logistique, qui oublie le lien avec la montée en gamme (épiceries fines, export, coffrets).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 794-796 : revues d'avancement, triptyque qualité, coûts, délais, risques du projet) ; guide p. 121 | effet d'un retard selon la marge, actions correctives | [V] | F05 § 4, § 6 |
| Programme UE 3, partie 2.3 (l. 811-812 : exploitation dans divers processus, dont la logistique) ; guide p. 121 | analyse du processus d'expédition | [V] | F06 § 0, § 7 ; F04 § 9 |
| Porter (1985), chaîne de valeur | logistique et création de valeur | [S] | F13 |

---

### 2.4 Rédiger la note au comité de pilotage du projet (20 lignes au maximum) (2 pts)

**Compétences visées :**
- `2.2.e` — Produire une synthèse rédigée et structurée concernant le pilotage du projet
- `2.3.f` — Élaborer des préconisations afin de mieux piloter la performance des activités hors production
- `2.3.g` — Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support

**Barème (2 pts)** — grille de notation d'une réponse rédigée

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Avancement et risque : projet à l'heure et dans le budget à la fin de février (études achevées, fondations et recrutement conformes, 270 k€ prévus) ; retard des rayonnages : mise en service en semaine 40 (6 octobre), jalon manqué de 2 semaines, bascule pendant le pic et la sortie des coffrets, 103 000 € de double logistique | 0,5 |
| 2.4-02 | Décisions proposées : adopter la formation à l'entrepôt du port (semaine 39, 82 000 € évités) ; négocier une livraison en deux lots et faire jouer les pénalités ; suivi hebdomadaire du fournisseur, chemin critique désormais porté par les rayonnages ; maintien des essais ; décision de repli datée (par exemple à la revue de juin : bascule fin septembre ou report après le pic) ; information des salariés des deux entrepôts sur l'organisation et les horaires | 0,5 |
| 2.4-03 | Pilotage du processus après le regroupement : quelques indicateurs de coût (coût par palette, complété par le coût par commande ou par colis), de qualité (taux d'erreurs, commandes complètes à la date) et de délai (délai moyen), avec formule, valeur de 2027, cible de 2029, fréquence et responsable ; lecture séparée des commandes des épiceries fines, de l'export et des coffrets | 0,5 |
| 2.4-04 | Lien avec la montée en gamme (la logistique au service de la différenciation : fiabilité, séries datées, coffrets, délais courts pour les épiceries fines et l'export ; préparateurs affectés à la gamme haut de gamme) ; préconisations proportionnées à une entreprise de 410 salariés, sans outil numérique à choisir ; note structurée, 20 lignes au maximum, qui prend position | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une **note de reporting de projet** (situation, risque, décisions demandées), qui reprend les résultats des questions 2.1 à 2.3 sans les recalculer (F05 § 7), suivie d'un **tableau de bord du processus d'expédition** limité à quelques indicateurs reliés aux objectifs du cas et au facteur clé de succès de la gamme haut de gamme (F12 § 2 : formule, source, fréquence, cible).
- Alternatives acceptées : présentation par feux (vert, orange, rouge) sur la qualité, les coûts et les délais, si chaque feu est justifié par un chiffre ; autres indicateurs pertinents avec formule et cible (productivité en palettes par heure de préparation, taux de remplissage des camions, part des commandes expédiées le jour même) ; autre décision de repli, si elle est datée et chiffrée en ordre de grandeur.

**Réponse attendue** (exemple de note, 20 lignes au maximum)

> **Note au comité de pilotage du 15 mars 2028 — plateforme d'expédition (contrôle de gestion)**
>
> **1. Avancement.** À la fin de février, le projet est à l'heure et dans son budget : études achevées, fondations et recrutement conformes, 270 k€ engagés comme prévu sur 4 200 k€.
>
> **2. Risque sur le jalon.** Les rayonnages arriveront avec sept semaines de retard ; leur marge n'était que de trois semaines. La mise en service glisserait au 6 octobre (semaine 40), deux semaines après le jalon, en plein pic et pendant les expéditions de coffrets : 103 000 € de baux prolongés et de navettes, et un risque sur nos clients les plus exigeants.
>
> **3. Décisions proposées.** (a) Former les préparateurs dès avril à l'entrepôt du port : mise en service le 29 septembre, baux non prolongés, 82 000 € évités. (b) Négocier une livraison en deux lots et appliquer les pénalités (40 k€ au plus). (c) Point hebdomadaire avec le fournisseur, désormais sur le chemin critique ; essais maintenus. (d) Décider à la revue de juin : bascule fin septembre ou report après le pic. (e) Présenter dès mars aux salariés des deux entrepôts l'organisation et les horaires de la plateforme.
>
> **4. Piloter l'expédition après le regroupement.** Un tableau de bord mensuel du directeur de la logistique : coût par palette (120 € en 2027, cible 90 €) et par commande, car les volumes des marques de distributeurs baisseront ; taux d'erreurs (1,80 %, cible 0,50 %) ; commandes complètes à la date (91 %, cible 98 %) ; délai moyen (3,6 jours, cible 2). Chaque indicateur est suivi à part pour les épiceries fines, l'export et les coffrets.
>
> **5. Pourquoi.** La gamme haut de gamme se vend sur la qualité et la confiance : une erreur sur une série datée ou un coffret en retard coûte plus que 180 €. La plateforme doit d'abord fiabiliser le service, puis réduire le coût.

**Grille** : critères 1 à 6 de la grille de notation (concept, mobilisation, faits du cas, analyse, préconisation, forme). La note doit rendre compte, prendre position sur le jalon et proposer des décisions datées, puis relier le pilotage du processus d'expédition à la stratégie de montée en gamme.

**Réponses tolérées**
- Plan différent (situation, options, recommandation, pilotage), si les éléments demandés sont présents.
- Tableau de bord de trois indicateurs seulement, s'il couvre le coût, la qualité et le délai et s'il porte les cibles.
- Recommandation de reporter la mise en service après le pic, si elle est justifiée par le risque sur les coffrets et accompagnée de son coût en ordre de grandeur (baux et navettes de trois mois de plus).

**Erreurs fréquentes**
- `JUR-T03` — Note qui résume les calculs sans proposer de décision ni de date de décision.
- `JUR-T06` — Longueur dépassée, absence de structure.
- `JUR-T05` — Pilotage réduit au coût par palette, sans indicateur de qualité ni de délai, ni lien avec la montée en gamme.
- `JUR-T09` — Préconisations disproportionnées (cellule de crise, changement de fournisseur impossible selon l'annexe) ou fondées sur un outil numérique à choisir.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 806 : tableau de bord du projet et reporting) ; guide p. 113 et p. 121 | note de reporting au comité de pilotage | [V] | F05 § 7 |
| Programme UE 3, partie 2.3 (l. 815-818 : pilotage des activités hors production, synthèse) ; guide p. 113 et p. 121 | préconisations sur le processus d'expédition | [V] | F06 § 0, § 7 |
| Guide p. 124 et p. 126 (quelques indicateurs ciblés, avec formule et interprétation) | tableau de bord du processus | [V] | F12 § 2 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck` sur le dossier : 0 erreur, 0 avertissement ; planning de référence, plannings après le retard et après la réorganisation de la formation, budget de référence et budget cumulé, indicateurs du processus d'expédition et coût par palette recalculés par l'outil ; budget par tâche et par mois, coût de la double logistique et coûts du processus recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2143/donnees.py`).
- [x] Données partagées du sujet n° 47 respectées : présentation commune reprise mot pour mot ; deux entrepôts loués éloignés de l'usine ; M. Tanguy BRIZOLEC directeur de la logistique et chef de projet ; deuxième axe du plan ; début de mars 2028.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans les questions ; aucune valeur acquise, aucun reste à faire, aucune contrainte d'équipe, aucune durée minimale ni aucun coût d'accélération ; aucune actualisation, aucun critère de choix d'investissement, aucun financement du projet ; aucune TVA, aucun impôt.
- [x] Conventions écrites dans les annexes : semaines numérotées et rattachées aux mois, planning et jalon, règle d'engagement des coûts, double logistique, indicateurs, arrondis ; coûts des tâches et charge de la plateforme déclarés « à utiliser tels quels » ; objectifs de 2029 donnés.
- [x] Entités et personnes fictives ; architecte, entreprises, fournisseur des rayonnages, transporteur, bailleurs et salariés non nommés ; aucune règle réelle sur la construction, les entrepôts, la sécurité ou le droit du travail ; aucun outil numérique ni logiciel ; durées, coûts, volumes et délais présentés comme données du cas ; compte rendu et propos fictifs.
