# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 132 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F05 pilotage des projets (§ 0, compétences 2.2.a à 2.2.e ; § 1, conventions ; § 2, triptyque qualité, coût, délai ; § 3, budget du projet ; § 4, réseau et diagramme de Gantt à partir d'un texte ; § 5, courbe en S et valeur acquise ; § 6, risques du projet ; § 7, tableau de bord et reporting ; § 8, pièges), F08 gestion des risques (§ 0, compétences 2.5.a à 2.5.d ; § 1, typologie et identification ; traitement : éviter, réduire, transférer, accepter), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (planning de référence : dates, marges totales et libres, chemin critique ; budget du projet par tâche et par mois et budget cumulé ; valeur acquise du projet et des tâches A, B, C, E et F : écarts, indices, coût final estimé ; replanification à la fin de février 2028 : dates, marges, deux chemins critiques ; tableau de bord du projet : valeurs, écarts aux cibles ; lecture horizontale de la courbe en S, variante du coût final et surcoût des canalisations recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Planning de référence tiré du compte rendu (antériorités, dates, marges, chemin critique), fin des travaux et marge sur la fin de septembre 2028 ; budget par mois et budget cumulé (courbe en S), profil commenté | `2.2.a` Concevoir le plan de financement d'un projet ; `2.2.b` Élaborer la planification du projet | 1,5 |
| 2.2 Valeur acquise à la fin de février 2028 par tâche et pour le projet : CBTP, CBTE, CRTE, écarts de coût et de délai, IPC, IPD, coût final estimé ; interprétation par tâche | `2.2.c` Réaliser un suivi de l'avancement et des coûts du projet | 2 |
| 2.3 Nouvelle date de fin et marge restante ; résultats au regard de la qualité, des coûts et des délais ; risques identifiés, classés par type, conséquences sur le calendrier, le budget et le modèle économique | `2.2.d` Analyser les résultats obtenus ; `2.5.a` Identifier les risques rencontrés par l'organisation ; `2.5.b` Analyser les risques rencontrés par l'organisation | 1,5 |
| 2.4 Note de reporting à l'assemblée des associés (20 lignes au maximum) : tableau de bord du projet, situation, mesures pour tenir la date butoir, traitement des principaux risques | `2.2.e` Produire une synthèse rédigée et structurée concernant le pilotage du projet ; `2.5.d` Élaborer des préconisations permettant de gérer les risques | 2 |
| **Dossier 2 – Réussir l'extension du réseau : budget du chantier, valeur acquise, risques et reporting du projet** | | **7** |

---

## DOSSIER 2 – RÉUSSIR L'EXTENSION DU RÉSEAU : BUDGET DU CHANTIER, VALEUR ACQUISE, RISQUES ET REPORTING DU PROJET (7 points)

### 2.1 Établir le planning de référence et le budget du projet dans le temps (1,5 pt)

**Compétences visées :**
- `2.2.a` — Concevoir le plan de financement d'un projet (budget du projet par tâche et par période)
- `2.2.b` — Élaborer la planification du projet (diagramme construit à partir d'un texte, durées, marges, chemin critique)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Concepts présentés (antériorité, dates au plus tôt et au plus tard, marge totale, chemin critique, budget du projet, courbe en S) ; antériorités tirées du texte : B après A ; **F après A** ; C après B ; **E après B** ; D après C ; **G après E et F** ; H après D ; **I après G et H** ; réseau ou diagramme de Gantt cohérent | 0,5 |
| 2.1-02 | Mois de début et de fin au plus tôt et au plus tard (tableau ci-dessous) ; marges totales **E 1, F 1, G 1**, les autres nulles ; chemin critique **A-B-C-D-H-I** ; travaux achevés à la **fin du mois 11 (fin d'août 2028)** ; marge du projet **1 mois** sur la fin de septembre 2028 | 0,5 |
| 2.1-03 | Budget mensuel **45 ; 45 ; 150 ; 460 ; 460 ; 420 ; 420 ; 255 ; 175 ; 120 ; 50 ; 0** (total **2 600**) ; cumul **45 ; 90 ; 240 ; 700 ; 1 160 ; 1 580 ; 2 000 ; 2 255 ; 2 430 ; 2 550 ; 2 600** (1,73 % ; 3,46 % ; 9,23 % ; 26,92 % ; **44,62 %** ; 60,77 % ; 76,92 % ; 86,73 % ; 93,46 % ; 98,08 % ; 100 %) ; profil en S commenté (départ lent, **67,69 %** du budget de janvier à avril 2028, queue de chantier de mai à août) et conséquences (référence datée du suivi, dépenses engagées concentrées de janvier à avril) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **réseau des antériorités**, parcouru en avant pour les dates au plus tôt et en arrière, depuis la fin des travaux, pour les dates au plus tard, et le **diagramme de Gantt**, qui place les tâches sur les mois et fait voir les chevauchements. Le compte rendu doit d'abord être transformé en tableau des antériorités : le programme attend des diagrammes construits « à partir de données brutes (textes) ». Puis le **budget du projet par période**, qui répartit le coût de chaque tâche sur ses mois selon le planning au plus tôt, et son cumul, la **courbe en S** du coût budgété du travail prévu (CBTP), référence de chaque revue d'avancement.
- Alternatives acceptées : réseau en tâches sur les nœuds ou sur les flèches ; dates comptées à partir de 0 (A de 0 à 2, fin des travaux à la date 11) si la fin est bien située à la fin d'août 2028 ; Gantt seul s'il porte les dates au plus tard et les marges ; budget présenté par tâche et par mois ou par seuls totaux mensuels ; courbe tracée ou décrite.

**Conventions rappelées** (annexe 2.5)

- Mois 1 = octobre 2027, mois 12 = septembre 2028 ; une tâche de durée *d* commencée au mois *m* occupe les mois *m* à *m* + *d* − 1 ; marge totale = début au plus tard − début au plus tôt ; marge du projet = 12 − mois de fin des travaux.
- Coût d'une tâche réparti à parts égales sur ses mois, tâches à leur date au plus tôt ; budget cumulé = CBTP cumulé ; k€ sans décimale, pourcentages à deux décimales.

**Calculs détaillés**

*Planning de référence (mois numérotés de 1)*

| Tâche | Durée | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale |
|---|---:|---|---:|---:|---:|---:|---:|
| A Études d'exécution | 2 | — | 1 | 2 | 1 | 2 | **0** |
| B Autorisations | 1 | A | 3 | 3 | 3 | 3 | **0** |
| C Tronçon 1 | 2 | B | 4 | 5 | 4 | 5 | **0** |
| D Tronçon 2 | 3 | C | 6 | 8 | 6 | 8 | **0** |
| E Bâtiment et plateforme | 4 | B | 4 | 7 | 5 | 8 | 1 |
| F Fabrication de la chaudière | 5 | A | 3 | 7 | 4 | 8 | 1 |
| G Installation de la chaudière | 2 | E, F | 8 | 9 | 9 | 10 | 1 |
| H Raccordements des abonnés | 2 | D | 9 | 10 | 9 | 10 | **0** |
| I Essais et mise en service | 1 | G, H | 11 | 11 | 11 | 11 | **0** |

Chemins : A-B-C-D-H-I = 2 + 1 + 2 + 3 + 2 + 1 = **11 mois** (critique) ; A-B-E-G-I = 2 + 1 + 4 + 2 + 1 = 10 ; A-F-G-I = 2 + 5 + 2 + 1 = 10. Les travaux s'achèvent à la **fin d'août 2028** (mois 11) : le projet dispose d'**un mois de marge** sur la fin de septembre 2028. Marges libres (non exigées) : G 1, les autres nulles ; E et F partagent la même marge d'un mois.

*Diagramme de Gantt du planning de référence* (■ = mois occupé au plus tôt ; □ = marge)

| Tâche | 1 oct. | 2 nov. | 3 déc. | 4 janv. | 5 févr. | 6 mars | 7 avr. | 8 mai | 9 juin | 10 juil. | 11 août | 12 sept. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | ■ | ■ | | | | | | | | | | |
| B | | | ■ | | | | | | | | | |
| C | | | | ■ | ■ | | | | | | | |
| D | | | | | | ■ | ■ | ■ | | | | |
| E | | | | ■ | ■ | ■ | ■ | □ | | | | |
| F | | | ■ | ■ | ■ | ■ | ■ | □ | | | | |
| G | | | | | | | | ■ | ■ | □ | | |
| H | | | | | | | | | ■ | ■ | | |
| I | | | | | | | | | | | ■ | |

*Budget mensuel des tâches* (coût / durée) : A 90 / 2 = 45 (mois 1-2) ; B 30 (mois 3) ; C 480 / 2 = 240 (4-5) ; D 600 / 3 = 200 (6-8) ; E 400 / 4 = 100 (4-7) ; F 600 / 5 = 120 (3-7) ; G 110 / 2 = 55 (8-9) ; H 240 / 2 = 120 (9-10) ; I 50 (11).

*Budget du projet par mois et budget cumulé (k€)*

| Mois | Tâches imputées | Budget du mois | Cumul (CBTP) | Cumul (%) |
|---|---|---:|---:|---:|
| 1 octobre 2027 | A 45 | 45 | 45 | 1,73 |
| 2 novembre 2027 | A 45 | 45 | 90 | 3,46 |
| 3 décembre 2027 | B 30 ; F 120 | 150 | 240 | 9,23 |
| 4 janvier 2028 | C 240 ; E 100 ; F 120 | 460 | 700 | 26,92 |
| 5 février 2028 | C 240 ; E 100 ; F 120 | 460 | **1 160** | **44,62** |
| 6 mars 2028 | D 200 ; E 100 ; F 120 | 420 | 1 580 | 60,77 |
| 7 avril 2028 | D 200 ; E 100 ; F 120 | 420 | 2 000 | 76,92 |
| 8 mai 2028 | D 200 ; G 55 | 255 | 2 255 | 86,73 |
| 9 juin 2028 | G 55 ; H 120 | 175 | 2 430 | 93,46 |
| 10 juillet 2028 | H 120 | 120 | 2 550 | 98,08 |
| 11 août 2028 | I 50 | 50 | 2 600 | 100,00 |
| 12 septembre 2028 | — | 0 | 2 600 | 100,00 |
| **Total** | | **2 600** | | |

*Profil* : octobre à décembre 2027, 240 k€ (9,23 %) ; janvier à avril 2028, 460 + 460 + 420 + 420 = **1 760 k€ (67,69 %)**, quand les deux tronçons, le bâtiment et la fabrication de la chaudière se superposent ; mai à août 2028, 600 k€ (23,08 %).

**Réponse attendue**

Planifier le chantier, c'est fixer le mois de chaque tâche compte tenu de ses antériorités. La **date au plus tôt** d'une tâche est le mois qui suit la fin de son dernier prédécesseur ; sa **date au plus tard** est le dernier mois où elle peut commencer sans retarder la fin des travaux. La **marge totale** mesure le retard qu'une tâche peut prendre sans retarder la fin ; le **chemin critique**, formé des tâches sans marge, fixe la durée du chantier. Le **budget du projet** affecte à chaque mois les coûts des tâches qui s'y déroulent ; son cumul forme la **courbe en S**, référence datée du suivi.

Le chemin critique est celui des canalisations : études, autorisations, tronçon 1, tronçon 2, raccordements, essais. Tout retard sur l'un des deux tronçons ou sur les raccordements décale la mise en service, alors que le bâtiment, la chaudière et son installation ont un mois de marge. Le projet lui-même n'a qu'**un mois** de marge sur la date butoir : c'est peu pour un chantier de voirie conduit en plein hiver, sans réserve pour aléas, avec une chaudière fabriquée à l'étranger.

La courbe a bien un profil en S : un départ lent (études et autorisations), une forte pente de janvier à avril 2028, puis une queue de chantier. Plus des deux tiers du budget sont engagés de janvier à avril, en fin d'hiver et au début du printemps, au moment où le gel et les pluies freinent les travaux de voirie : c'est la période où les écarts naîtront. À la fin de février, 44,62 % du budget devait être engagé : c'est la référence de la revue du 2 mars.

**Conclusion** : le planning de référence achève les travaux à la fin d'août 2028, avec un mois de marge sur un chemin critique qui passe par les deux tronçons et les raccordements ; la courbe en S montre que l'essentiel des dépenses se joue au cœur de l'hiver.

**Réponses tolérées**
- Dates comptées à partir de 0 (fin des travaux à la date 11) si l'écriture est cohérente.
- Marges libres calculées en plus, si elles sont justes.
- Courbe en S dessinée sans le tableau, si les cumuls de la fin de février et de la fin d'août sont lisibles ; cumul en k€ seulement : moitié des points de l'item 2.1-03 si le profil n'est pas commenté.

**Erreurs fréquentes**
- `JUR-T10` — Oublier une antériorité multiple (G après E **et** F ; I après G **et** H) ou faire commencer la fabrication de la chaudière après les autorisations alors qu'elle suit les études ; calculer les dates au plus tard sans repartir de la fin des travaux.
- `JUR-P02` — Ne pas appliquer la convention de répartition (coût d'une tâche placé sur son premier mois) ou prendre le mois 12 comme fin des travaux.
- `JUR-T02` — Donner une durée sans la traduire en date (fin d'août 2028) ni la comparer à la date butoir de la fin de septembre.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-801 : diagrammes « à partir de données brutes (textes) » ; plan de financement (budget) du projet ; Gantt, marges, chemin critique) ; guide p. 121 | planning et budget du projet | [V] | F05 § 0, § 3, § 4 |
| `ue3/00_LISEZMOI.md`, conventions d'ordonnancement et de budget (périodes numérotées de 1, répartition uniforme) | dates, marges, courbe en S | [V] | F05 § 1 |
| Diagramme de Gantt (Henry L. Gantt, années 1910) | lecture calendaire | [V] programme ; [S] origine | F13 § 8 |

---

### 2.2 Mesurer l'avancement et la performance du projet à la fin de février 2028 (2 pts)

**Compétence visée :**
- `2.2.c` — Réaliser un suivi de l'avancement et des coûts du projet (coût budgété du travail prévu, coût réel du travail effectué, coût budgété du travail effectué, écarts, indices)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Concepts présentés (CBTP, CBTE sur l'avancement physique, CRTE) ; par tâche, CBTP **A 90 ; B 30 ; C 480 ; E 200 ; F 360** (total **1 160**) et CBTE **A 90 ; B 30 ; C 360 ; E 240 ; F 240** (total **960**) ; CRTE **1 056** ; tâche D non commencée et non prévue avant mars (CBTP nul) | 0,5 |
| 2.2-02 | Écarts et indices par tâche (tableau ci-dessous) et pour le projet : écart de coût **− 96** et écart de délai **− 200**, tous deux défavorables ; IPC **0,9091** ; IPD **0,8276** ; avancement réalisé **36,92 %** pour **44,62 %** prévu | 0,5 |
| 2.2-03 | Coût final estimé = 2 600 / 0,9091 = **2 860 k€**, dépassement de **260 k€ (10 %)** (reste à faire 1 804 k€ : facultatif) ; lecture trompeuse des dépenses (1 056) inférieures au budget à date (1 160) : écart total + 104 = − 96 − (− 200), un retard masque un surcoût | 0,5 |
| 2.2-04 | Interprétation par tâche : le surcoût vient presque entièrement du tronçon 1 (− 102 ; hors tronçon 1, écart de coût **+ 6**) ; retard du tronçon 1 (IPD 0,75) et de la chaudière (IPD 0,6667, sans surcoût : acomptes à l'avancement) ; bâtiment en avance et moins cher (+ 40 ; + 12) ; autorisations (− 6) ; le coût final par l'IPC reconduit la dérive du tronçon 1 sur toutes les tâches (variante 1 056 + 1 640 = **2 696 k€** si elle ne se reproduit pas), mais le tronçon 2 est aussi sous les voies ; l'IPD en valeur (retard d'environ **0,4 mois** sur la courbe en S) ne dit pas si la date butoir sera tenue ; conclusion | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **méthode de la valeur acquise**, qui compare à la fin de février le coût budgété du travail prévu (CBTP), le coût budgété du travail effectué (CBTE, mesuré sur l'**avancement physique**) et le coût réel du travail effectué (CRTE). Elle seule sépare la dérive de coût (CBTE − CRTE) du décalage de calendrier (CBTE − CBTP), que la comparaison des dépenses au budget à date confond. Les indices (IPC, IPD) rendent les tâches comparables entre elles.
- Alternatives acceptées : indices calculés pour le projet seulement si l'interprétation par tâche s'appuie sur les écarts ; écart total (CBTP − CRTE) calculé en complément, s'il n'est pas utilisé seul pour conclure ; courbes en S du CBTE et du CRTE représentées sur le graphique de la question 2.1.

**Conventions rappelées** (annexe 2.5)

- CBTP d'une tâche = budget cumulé des mois 1 à 5 ; CBTE = budget × avancement physique ; CRTE = coût réel engagé ; écart de coût = CBTE − CRTE ; écart de délai = CBTE − CBTP ; négatif = défavorable ; IPC = CBTE / CRTE ; IPD = CBTE / CBTP ; coût final estimé = budget total / IPC ; indices à quatre décimales.

**Calculs détaillés**

*Valeur acquise par tâche à la fin de février 2028 (fin du mois 5, k€)*

| Tâche | Budget | CBTP | Avancement | CBTE | CRTE | Écart de coût | Écart de délai | IPC | IPD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A Études | 90 | 2 × 45 = 90 | 100 % | 90 | 90 | 0 | 0 | 1,0000 | 1,0000 |
| B Autorisations | 30 | 30 | 100 % | 30 | 36 | **− 6** | 0 | 0,8333 | 1,0000 |
| C Tronçon 1 | 480 | 2 × 240 = 480 | 75 % | 360 | 462 | **− 102** | **− 120** | 0,7792 | 0,7500 |
| E Bâtiment et plateforme | 400 | 2 × 100 = 200 | 60 % | 240 | 228 | **+ 12** | **+ 40** | 1,0526 | 1,2000 |
| F Fabrication de la chaudière | 600 | 3 × 120 = 360 | 40 % | 240 | 240 | 0 | **− 120** | 1,0000 | 0,6667 |
| D, G, H, I | 1 000 | 0 | 0 % | 0 | 0 | 0 | 0 | – | – |
| **Projet** | **2 600** | **1 160** | | **960** | **1 056** | **− 96** | **− 200** | **0,9091** | **0,8276** |

*Projet* : écart de coût = 960 − 1 056 = **− 96** (défavorable) ; écart de délai = 960 − 1 160 = **− 200** (défavorable) ; IPC = 960 / 1 056 = **0,9091** ; IPD = 960 / 1 160 = **0,8276** ; avancement réalisé = 960 / 2 600 = **36,92 %** pour 1 160 / 2 600 = 44,62 % prévu.

*Coût final estimé* = 2 600 / (960 / 1 056) = 2 600 × 1,1 = **2 860 k€** ; dépassement = **260 k€**, soit 10 % du budget ; reste à faire = 2 860 − 1 056 = 1 804 k€.

*Écart total* = CBTP − CRTE = 1 160 − 1 056 = **+ 104** = écart de coût − écart de délai = − 96 − (− 200).

*Lecture horizontale de la courbe en S* : le travail réalisé (960) correspond au budget cumulé prévu un peu après la fin de janvier (700 à la fin du mois 4, 1 160 à la fin du mois 5) : 4 + (960 − 700) / 460 = 4,57 mois ; le chantier a réalisé en 5 mois ce qui était prévu en 4,57, soit environ **0,4 mois** de retard en valeur.

*Écart de coût hors tronçon 1* : 0 − 6 + 12 + 0 = **+ 6** ; *variante du coût final* (dérive non reconduite) : CRTE + (budget − CBTE) = 1 056 + (2 600 − 960) = **2 696 k€**.

**Réponse attendue**

La valeur acquise mesure ce qui a été réalisé (CBTE) au regard de ce qui était prévu (CBTP) et de ce que cela a coûté (CRTE). À la fin de février, le chantier a réalisé 36,92 % de son travail pour 44,62 % prévus (IPD de 0,8276) et chaque euro dépensé a produit 0,91 € de travail budgété (IPC de 0,9091). Le projet est à la fois **en retard** et **en surcoût**.

- **Tronçon 1 (C)** : c'est le foyer des difficultés. Il cumule le plus fort surcoût (− 102, IPC 0,78 : roche, déviation autour d'une conduite d'eau, pompage) et un retard d'un quart du travail prévu (− 120). Il est sur le chemin critique : son retard compte directement pour la date butoir.
- **Chaudière (F)** : retard marqué (IPD 0,67 ; 40 % fabriqués pour 60 % prévus), sans surcoût, parce que les acomptes suivent l'avancement constaté. Sa marge d'un mois sera vite dépassée si la livraison glisse de deux mois (question 2.3).
- **Bâtiment (E)** : en avance (+ 40, IPD 1,20) et un peu moins cher (+ 12) grâce au renfort de l'équipe et à la charpente livrée tôt ; mais cette avance ne sert à rien tant que la chaudière n'est pas livrée.
- **Études et autorisations (A, B)** : achevées à temps ; le léger surcoût des autorisations (− 6) vient des plans demandés pour la traversée de la route départementale, c'est-à-dire de la même difficulté que le tronçon 1.

**Lecture trompeuse** : Mme BOUSSAGOL a raison sur les chiffres (1 056 engagés pour 1 160 prévus à cette date) mais tort sur la conclusion : cet écart total favorable de 104 k€ résulte d'un retard (− 200) qui masque un surcoût (− 96).

**Projection** : selon la convention, le projet coûterait 2 860 k€, soit 260 k€ (10 %) de plus que le budget, qui ne comprend aucune réserve pour aléas. Cette estimation applique à tout le reste du chantier la performance du tronçon 1 ; or, hors tronçon 1, l'écart de coût est légèrement favorable (+ 6) et la chaudière est achetée à prix convenu : si la dérive ne se reproduisait pas, le coût final serait de 2 696 k€ (+ 96). Mais le tronçon 2 passe lui aussi sous les voies (réseaux non répertoriés sous la rue de la Gare) et ses canalisations risquent d'être payées 10 % plus cher : la fourchette de 2 696 à 2 860 k€ est à présenter aux associés.

**Conclusion** : le chantier est en retard et en surcoût, et le surcoût est concentré sur les travaux de voirie ; l'IPD en valeur (environ 0,4 mois de retard sur la courbe) sous-estime le problème, car le retard porte sur une tâche critique (tronçon 1) et sur une tâche presque critique (chaudière) : seule la replanification dit si la fin de septembre sera tenue.

**Réponses tolérées**
- Coût final calculé avec l'IPC arrondi (2 600 / 0,9091 = 2 859,97, soit 2 860) ; à 1 k€ près.
- Variante du coût final (2 696 k€) présentée en analyse, si la convention imposée est d'abord appliquée.
- Retard en valeur exprimé en semaines (environ deux semaines), ou retard en temps lu sur les tâches (un mois sur le tronçon 1, deux mois sur la chaudière) plutôt que sur la courbe.

**Erreurs fréquentes**
- `JUR-T10` — Inverser les signes (CRTE − CBTE), mesurer l'avancement par les dépenses (1 056 / 2 600 = 40,62 %) au lieu de l'avancement physique, ou prendre le budget total de la tâche comme CBTP (E 400 au lieu de 200 ; F 600 au lieu de 360).
- `JUR-T03` — Conclure, comme Mme BOUSSAGOL, que le projet « tient son budget » parce que les dépenses sont inférieures au budget à date, sans séparer coût et délai.
- `JUR-P02` — Ne pas appliquer la convention du coût final estimé (budget / IPC) ou l'appliquer avec un IPC de tâche.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 802-805 : « courbe en S, suivi budgétaire (coût budgété du travail prévu, coût réel du travail effectué, coût budgété du travail effectué), calcul et analyse des écarts ») ; guide p. 121 (indices de performance des coûts et des délais) | valeur acquise, écarts, indices | [V] | F05 § 0, § 5 |
| Coût final estimé = budget total / IPC (convention écrite dans l'annexe) ; variante CRTE + (budget − CBTE) | projection du coût final | [S] | F05 § 1, § 5 |

---

### 2.3 Analyser les résultats et les risques du projet (1,5 pt)

**Compétences visées :**
- `2.2.d` — Analyser les résultats obtenus (date de fin révisée, triptyque qualité, coûts, délais)
- `2.5.a` — Identifier les risques rencontrés par l'organisation (typologie)
- `2.5.b` — Analyser les risques rencontrés par l'organisation (conséquences)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Replanification à la fin de février : C achevé en mars (mois 6), D avril-juin (7-9), H juillet-août (10-11) ; F livrée fin juin (9), G juillet-août (10-11) ; I en septembre (12) : travaux achevés **à la fin de septembre 2028**, **marge nulle** ; **deux chemins critiques** (C-D-H-I et F-G-I) ; bâtiment 3 mois de marge ; triptyque : délais (plus aucun droit à l'erreur, deux sources de retard indépendantes), coûts (+ 96 à + 260 k€, sans réserve pour aléas, + 30 k€ de canalisations si la commande attend avril), qualité (tentation de raccourcir les essais, réfection des chaussées, repli au fioul contraire à la promesse d'une chaleur peu émettrice) ; les trois sommets se tiennent | 0,5 |
| 2.3-02 | Risques identifiés à partir des faits de l'annexe 2.4 et classés par type : techniques (réseaux non répertoriés sous la rue de la Gare, roche, mise en service et réglage des postes), fournisseurs (chaudière sans fabricant de secours, entreprise de travaux unique sans renfort avant juillet, prix des canalisations), financiers (dépassement, absence de réserve, pénalités plafonnées à 30 k€), commerciaux (fromagerie et blanchisserie, **30 %** des ventes attendues de l'extension ; deux foyers non signés), environnementaux et d'acceptabilité (gel et pluies, riverains, camions devant l'école, poussière, fioul de repli) | 0,5 |
| 2.3-03 | Conséquences analysées sur le calendrier (risques portés par les deux chemins critiques), le budget et le modèle économique : une saison de chauffe manquée prive l'entreprise de tout ou partie des **480 000 €** de chiffre d'affaires annuel attendus de l'extension alors que ses charges, pour l'essentiel fixes, sont engagées ; sans les deux entreprises, les canalisations des Brandes sont payées pour 70 % des volumes ; confiance des associés-habitants du quartier de la gare ; risque d'image d'une chaleur « locale et peu émettrice » chauffée au fioul ; conclusion sans cotation | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : la **replanification** des tâches restantes (réseau recalculé à partir de la fin de février avec les durées révisées) pour mesurer la marge restante, l'analyse selon le **triptyque qualité, coûts, délais**, puis une **typologie des risques** du projet, reliée aux tâches et aux chemins critiques et prolongée par l'analyse des conséquences. Aucune échelle de probabilité ni de gravité n'est donnée : la cotation n'est pas attendue.
- Alternatives acceptées : replanification présentée sur le Gantt de la question 2.1 ; autre typologie (stratégiques, opérationnels, financiers, de conformité ; ou internes et externes ; ou par phase du projet) si chaque risque est relié à un fait du cas et à ses conséquences ; tableau risque, type, tâche touchée, conséquence.

**Calculs détaillés**

*Replanification à la fin de février 2028 (mois numérotés de 1)*

| Tâche | Durée restante | Antériorités | Début au plus tôt | Fin au plus tôt | Marge totale |
|---|---:|---|---:|---:|---:|
| C Tronçon 1 | 1 | — | 6 | 6 | **0** |
| D Tronçon 2 | 3 | C | 7 | 9 | **0** |
| E Bâtiment et plateforme | 1 | — | 6 | 6 | 3 |
| F Fabrication de la chaudière | 4 | — | 6 | 9 | **0** |
| G Installation de la chaudière | 2 | E, F | 10 | 11 | **0** |
| H Raccordements des abonnés | 2 | D | 10 | 11 | **0** |
| I Essais et mise en service | 1 | G, H | 12 | 12 | **0** |

Chemins : C-D-H-I = 1 + 3 + 2 + 1 = 7 mois ; F-G-I = 4 + 2 + 1 = 7 mois ; E-G-I = 4 mois. Les travaux s'achèvent à la **fin du mois 12 (fin de septembre 2028)** : la marge du projet tombe de 1 mois à **0**. Le retard d'un mois du tronçon 1 consomme la marge du chemin des canalisations ; le retard de deux mois de la chaudière dépasse sa marge d'un mois et rend critique le chemin de la chaudière.

*Données utiles aux conséquences* : part des deux entreprises hésitantes dans les ventes attendues de l'extension = 1 260 / 4 200 = **30 %** ; ventes de l'extension = 4 200 / 15 600 = 26,92 % des livraisons de 2027 ; hausse des canalisations du tronçon 2 si elles sont commandées après le 31 mars : 10 % × 300 = **30 k€**.

**Réponse attendue**

*Résultats au regard du triptyque.* Un projet se pilote sous trois contraintes liées : qualité, coûts, délais ; agir sur l'une déplace les deux autres.
- **Délais** : avec les prévisions révisées, les travaux finissent exactement à la date butoir. Le projet n'a plus aucune marge et dépend de **deux chemins critiques indépendants**, l'un tenu par l'entreprise de travaux publics, l'autre par le fabricant de la chaudière : un seul mois de retard sur l'un ou l'autre fait manquer la saison de chauffe. L'avance du bâtiment (3 mois de marge) ne peut pas être reportée sur ces chemins.
- **Coûts** : le dépassement probable se situe entre 96 et 260 k€ ; il n'existe aucune réserve pour aléas ; la commande tardive des canalisations du tronçon 2 ajouterait 30 k€ ; le recours à la chaudière au fioul à l'automne, en repli, coûterait en combustible.
- **Qualité** : la pression du calendrier pousse à raccourcir les essais, ce que M. FAUVERGEAS refuse à juste titre (postes mal réglés, abonnés qui ont froid en décembre) ; la réfection des chaussées et la propreté du chantier comptent pour des riverains qui sont aussi associés ; le repli au fioul abîmerait la promesse d'une chaleur locale et peu émettrice.

*Risques classés par type et conséquences* (sans cotation)

| Type | Risque (fait du cas) | Tâche touchée | Conséquences |
|---|---|---|---|
| Technique | réseaux anciens non répertoriés sous la rue de la Gare ; roche | D (critique) | arrêt du chantier, déviation : retard direct de la mise en service ; surcoût comme sur le tronçon 1 |
| Technique | réglage insuffisant des postes de livraison si les essais sont raccourcis | I (critique) | pannes et plaintes au premier hiver ; image du réseau |
| Fournisseurs | retard de la chaudière non confirmé par écrit ; aucun fabricant de secours | F, G (critiques) | un mois de plus = saison manquée pour la part de chaleur que la chaufferie actuelle ne peut pas fournir |
| Fournisseurs | dépendance à une seule entreprise de travaux, sans renfort avant juillet | C, D, H (critiques) | aucun moyen de rattraper un retard sur le chemin des canalisations |
| Fournisseurs et financier | hausse de 10 % des canalisations après le 31 mars | D | + 30 k€ |
| Financier | dépassement de 96 à 260 k€ sans réserve ; pénalités de la chaudière plafonnées à 30 k€ | projet | budget voté dépassé ; les pénalités ne couvrent pas la perte d'une saison |
| Commercial | fromagerie et blanchisserie (30 % des ventes attendues) hésitent : offre concurrente au gaz, demande de visibilité sur le prix | H, modèle économique | canalisations des Brandes payées pour des volumes réduits ; une date incertaine pousse la fromagerie vers le gaz |
| Environnemental et d'acceptabilité | gel et pluies au printemps sur le tronçon 2 | D (critique) | retard direct |
| Environnemental et d'acceptabilité | riverains inquiets des camions devant l'école et de la poussière | E, exploitation | opposition locale, contraintes d'horaires de livraison, image auprès des associés-habitants |
| Environnemental et d'acceptabilité | repli au fioul si la chaudière est en retard | exploitation | émissions et coûts plus élevés, promesse d'une chaleur peu émettrice mise à mal |

*Conséquences sur le modèle économique.* L'extension doit apporter 4 200 MWh et 480 000 € de chiffre d'affaires par an, soit plus d'un quart des livraisons de 2027. Les charges de l'entreprise étant pour l'essentiel fixes, chaque abonné raccordé à temps améliore fortement le résultat, et chaque saison manquée le dégrade d'autant : les remboursements et l'entretien des nouvelles installations courront dès leur mise en service, que les abonnés soient raccordés ou non. Si la fromagerie et la blanchisserie renoncent, 30 % des volumes attendus disparaissent alors que le tronçon 2 est construit jusqu'aux Brandes. Enfin, le capital citoyen fait des futurs abonnés du quartier de la gare des associés : un retard ou une information tardive toucherait la confiance qui fonde le modèle de l'entreprise.

**Conclusion** : le projet n'a plus aucune marge et porte deux chemins critiques que l'entreprise ne maîtrise pas directement ; les risques majeurs sont ceux qui touchent ces chemins (chaudière, entreprise de travaux, réseaux sous la rue de la Gare, météo) et le risque commercial des deux entreprises des Brandes, qui menace la rentabilité de l'extension plus que son calendrier.

**Réponses tolérées**
- Replanification qui garde H en une seule campagne et constate la marge nulle sans calculer les marges de chaque tâche, si les deux chemins critiques sont identifiés.
- Risque classé dans un autre type, s'il est justifié (dépendance à l'entreprise de travaux classée parmi les risques de ressources ; hausse des canalisations parmi les risques financiers).
- Mention des leviers de traitement dès cette question, si l'analyse des conséquences est faite.

**Erreurs fréquentes**
- `JUR-T03` — Recopier la liste des faits de l'annexe 2.4 sans relier chaque risque à une tâche, à un chemin critique et à ses conséquences.
- `JUR-T10` — Conclure de l'IPD (0,83) que le projet a « environ 17 % de retard » sans replanifier : seule la marge des chemins critiques dit si la date butoir est tenue.
- `JUR-T05` — Analyse purement technique, qui oublie les conséquences sur le chiffre d'affaires, les charges fixes et la confiance des associés-habitants.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 795-796 : triptyque qualité, coûts, délais ; risques du projet ; l. 806 : tableau de bord du projet et reporting) ; guide p. 121 | analyse des résultats | [V] | F05 § 2, § 6 |
| Programme UE 3, partie 2.5 (l. 835-837 : cartographie des risques, types de risques, criticité) ; guide p. 123 | identification et analyse des risques | [V] | F08 § 0, § 1 |

---

### 2.4 Rédiger la note de reporting du projet pour l'assemblée des associés (20 lignes au maximum) (2 pts)

**Compétences visées :**
- `2.2.e` — Produire une synthèse rédigée et structurée concernant le pilotage du projet
- `2.5.d` — Élaborer des préconisations permettant de gérer les risques

**Barème (2 pts)** — grille de notation d'une réponse rédigée

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Tableau de bord de quatre à six indicateurs avec formule, valeur et cible, lus par rapport aux objectifs de l'annexe 2.5 : avancement **36,92 %** (prévu 44,62 %), IPC **0,9091** et IPD **0,8276** (cibles 0,95), coût final estimé **2 860 k€** (budget 2 600), marge sur la date butoir **0 mois** (cible 1), contrats signés **33** (cible 36 ; 38 à la fin d'avril) ; au moins un indicateur exprimé en temps (marge sur la date butoir, ou jalon : fin du tronçon 1, livraison de la chaudière confirmée) | 0,5 |
| 2.4-02 | Situation à date expliquée simplement aux associés : retard et surcoût, concentrés sur le tronçon 1, retard de la chaudière ; « dépenses inférieures au budget » démenti ; fourchette de coût final (2 696 à 2 860 k€) ; mise en service possible à la fin de septembre, mais sans aucune marge | 0,5 |
| 2.4-03 | Mesures pour tenir la date butoir, réalistes pour une entreprise de sept salariés : séparer les raccordements du quartier de la gare (dès la fin du tronçon 1) de ceux des Brandes, en les confiant si besoin à une seconde entreprise ; engagement écrit et suivi rapproché du fabricant, installation préparée dans le bâtiment achevé en mars ; repli préparé (chaufferie actuelle et appoint au fioul pour le quartier de la gare à l'automne) ; essais maintenus ; revue d'avancement tous les quinze jours ; signature des deux entreprises avant la fin d'avril | 0,5 |
| 2.4-04 | Traitement des principaux risques selon les options réduire, transférer, accepter (éviter le cas échéant), avec un responsable : réduire (relevé complémentaire des réseaux sous la rue de la Gare avant le tronçon 2, commande des canalisations avant le 31 mars, seconde entreprise, itinéraire et horaires des camions définis avec les riverains) ; transférer (pénalités du fabricant, prix ferme demandé à l'entreprise de travaux pour le tronçon 2) ; accepter (aléa météo résiduel, surcoût du fioul de repli, sous surveillance) ; note structurée, 20 lignes au maximum, qui prend position | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une **note de reporting de projet** construite comme une revue d'avancement (tableau de bord, situation, projection, décisions, risques), qui reprend les résultats des questions 2.1 à 2.3 sans les recalculer (F05 § 7), et un **plan de traitement des risques** (éviter, réduire, transférer, accepter) avec un responsable par risque (F08). Le **tableau de bord du projet** se limite à quelques indicateurs reliés aux objectifs : le lecteur est un associé-habitant, non un spécialiste.
- Alternatives acceptées : présentation par feux (vert, orange, rouge) par axe qualité, coûts, délais, si chaque feu est justifié par un chiffre ; autres indicateurs pertinents avec formule et cible (taux de raccordements réalisés, nombre de risques majeurs ouverts, jours de chantier perdus) ; mesures différentes si elles sont reliées aux chemins critiques et réalistes pour une très petite entreprise.

**Réponse attendue** (exemple de note, 20 lignes au maximum)

> **Note aux associés — extension du réseau — situation à la fin de février 2028 (M. Thibaut VERNAGUET)**
>
> | Indicateur (formule) | Valeur | Cible | État |
> |---|---:|---:|---|
> | Avancement (travail réalisé au budget / budget total) | 36,92 % | 44,62 % | en retard |
> | Indice des coûts (travail réalisé au budget / coût réel) | 0,91 | ≥ 0,95 | dépassé |
> | Indice des délais (travail réalisé / travail prévu, au budget) | 0,83 | ≥ 0,95 | en retard |
> | Coût final estimé | 2 860 k€ | ≤ 2 600 k€ | + 10 % |
> | Marge avant la fin de septembre 2028 | 0 mois | ≥ 1 mois | alerte |
> | Contrats de raccordement signés | 33 / 38 | 36 | à relancer |
>
> **1. Où en sommes-nous ?** Nous avons dépensé moins que prévu, mais parce que nous sommes en retard : le travail fait vaut 960 k€ pour 1 056 k€ dépensés. Le tronçon sous la route départementale concentre le surcoût ; la chaudière aura deux mois de retard. Coût final estimé : entre 2 696 et 2 860 k€ (budget 2 600 k€).
>
> **2. Mise en service possible à la fin de septembre, sans aucune marge**, tenue par deux chemins : les canalisations et la chaudière.
>
> **3. Ce que nous faisons pour la tenir.** Raccorder le quartier de la gare dès la fin du tronçon 1, avec une seconde entreprise ; engagement écrit du fabricant ; installation préparée dans le bâtiment achevé en mars ; revue du chantier et du fabricant tous les quinze jours ; essais non raccourcis.
>
> **4. Les risques et leur traitement.** *Réduire* : relevé des réseaux sous la rue de la Gare avant le tronçon 2, canalisations commandées avant le 31 mars (30 k€ évités), fromagerie et blanchisserie rencontrées avant fin avril (30 % des ventes attendues) ; itinéraire des camions fixé avec les riverains. *Transférer* : pénalités du fabricant, prix ferme pour le tronçon 2. *Accepter* : aléa météo et, en dernier recours, chauffage de la gare à l'automne par la chaufferie actuelle et le fioul.
>
> **5. Prochain point** : fin d'avril (chaudière confirmée, 38 contrats).

**Grille** : critères 1 à 6 de la grille de notation (concept, mobilisation, faits du cas, analyse, préconisation, forme). La note doit être lisible par des associés non spécialistes, prendre position sur la date butoir et le coût, et relier chaque mesure à un risque ou à un chemin critique.

**Réponses tolérées**
- Plan différent (constat, risques, décisions), si les quatre éléments demandés sont présents.
- Tableau de bord de quatre indicateurs seulement, s'il couvre coûts, délais et raccordements.
- Proposition d'informer les associés d'un dépassement probable du budget voté et de leur demander de prendre acte, sans discussion de son financement (hors du dossier).

**Erreurs fréquentes**
- `JUR-T03` — Note qui résume les calculs sans proposer de mesures ni de traitement des risques.
- `JUR-T06` — Longueur dépassée, absence de structure, jargon (CBTE, CRTE) non expliqué à des associés non spécialistes.
- `JUR-T09` — Mesures disproportionnées pour une entreprise de sept salariés (cellule de gestion de crise, recrutement d'une équipe projet), ou recours à des moyens qu'elle n'a pas.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 806 : tableau de bord du projet et reporting) ; guide p. 113 et p. 121 | note de reporting, tableau de bord du projet | [V] | F05 § 7 |
| Programme UE 3, partie 2.5 (l. 839-844) ; guide p. 123 | traitement des risques : éviter, réduire, transférer, accepter | [V] programme ; [S] options de traitement | F08 § 0, § 1 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck` sur le dossier : 0 erreur, 0 avertissement ; planning de référence, budget par tâche et par mois et budget cumulé, valeur acquise du projet et des tâches A, B, C, E et F, replanification à la fin de février 2028 et tableau de bord du projet recalculés par l'outil ; lecture horizontale de la courbe en S, variante du coût final, écart de coût hors tronçon 1 et surcoût des canalisations recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2098/donnees.py`).
- [x] Données partagées du sujet n° 45 respectées : présentation commune reprise mot pour mot ; 152 abonnés et 11 km de réseau ; deuxième axe du plan ; mise en service avant le début de la saison de chauffe 2028 ; début de mars 2028.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans les questions ; aucune durée minimale ni aucun coût d'accélération (pas d'arbitrage coût-délai), aucune contrainte d'équipe unique, aucune cotation de criticité ; aucune actualisation, aucun critère de choix d'investissement, aucun financement du projet ; aucune TVA, aucun impôt.
- [x] Conventions écrites dans les annexes : mois numérotés, répartition uniforme, planning et marge du projet, valeur acquise et signes, coût final estimé, arrondis ; coûts des tâches déclarés « à utiliser tels quels » ; objectifs du tableau de bord donnés.
- [x] Entités et personnes fictives ; bureau d'études, entreprises, fabricant, fromagerie, blanchisserie et riverains non nommés ; autorisations présentées comme tâches du cas, sans règle réelle de l'urbanisme, de la voirie ou des marchés de travaux ; aucun logiciel de gestion de projet ; durées, coûts, ventes et chiffre d'affaires présentés comme données du cas ; propos et courrier fictifs.
