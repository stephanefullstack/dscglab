# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 81 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F04 pilotage des processus de production (§ 0, compétences ; § 7, coût cible et analyse de la valeur ; § 8, coûts pertinents ; § 9, qualité, dysfonctionnements et cartographie des processus ; § 10, pièges), F08 gestion des risques (§ 2, cartographie et criticité ; § 6, pièges), F13 registre des auteurs (§ 6, criticité ; § 8, Pareto et Ishikawa) (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (diagramme de Pareto des retours recalculé ; décision de contrôle au poste de polissage par les coûts pertinents recalculée ; taux de retour, poids de la non-qualité, parts des fonctions et indices de valeur recalculés ; processus, coût de la non-qualité, criticité, coût cible, coût par fonction et pistes de reconception en calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Cartographie du processus de finition, étapes à risque et étapes sans valeur pour le client ; hiérarchisation des causes de retours ; évolution depuis 2025 ; causes probables | `2.1.a` Analyser la situation de gestion ; `2.1.b` Sélectionner des outils de gestion adaptés au contexte | 2 |
| 2.2 Coût de la non-qualité de 2026 ; criticité des sept défauts ; décision d'ajouter un contrôle au poste de polissage par les coûts pertinents | `2.1.e` Élaborer des préconisations en matière de gestion des processus de production ; `2.5.b` Analyser les risques rencontrés par l'organisation | 1,5 |
| 2.3 Coût cible du couteau de chef professionnel, écart à résorber, coût par fonction, indices de valeur, pistes de reconception et atteinte du coût cible | `2.1.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte ; `2.1.d` Évaluer les résultats obtenus | 2 |
| 2.4 Note au comité de direction (20 lignes au maximum) | `2.1.f` Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production ; `2.5.e` Produire une synthèse rédigée et structurée sur la gestion des risques | 1,5 |
| **Dossier 2 – Fiabiliser la qualité de l'atelier de finition et concevoir la gamme professionnelle : retours, coût de la non-qualité, criticité, coût cible et analyse de la valeur** | | **7** |

---

## DOSSIER 2 – FIABILISER LA QUALITÉ DE L'ATELIER DE FINITION ET CONCEVOIR LA GAMME PROFESSIONNELLE : RETOURS, COÛT DE LA NON-QUALITÉ, CRITICITÉ, COÛT CIBLE ET ANALYSE DE LA VALEUR (7 points)

### 2.1 Représenter le processus de finition et hiérarchiser les causes des retours (2 pts)

**Compétences visées :**
- `2.1.a` — Analyser la situation de gestion (cartographie de processus)
- `2.1.b` — Sélectionner des outils de gestion adaptés au contexte (outils de la qualité, analyse des dysfonctionnements)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Processus défini et représenté (logigramme ou tableau) : entrées (lames de la filiale, manches, colle, abrasifs, emballages), sept étapes, acteurs et effectifs, contrôles, sortie vers l'entrepôt, boucles de reprise (46 000 couteaux), de déclassement (28 000) et de renvoi des lames à la filiale (14 400) ; étapes à risque : affûtage (9 intérimaires sur 34, autocontrôle), montage et polissage (aucun contrôle), contrôle final tardif (éclairage, tranchant essayé sur un couteau sur 20) ; étapes sans valeur pour le client : stock de lames (5 jours), attentes (8,5 jours ouvrés pour 6,5 minutes de travail, soit 0,18 % du délai), manutentions, reprises et déclassements ; contrôle final et séchage nécessaires mais sans valeur directe | 0,5 |
| 2.1-02 | Outil choisi et justifié : diagramme de **Pareto** (plusieurs causes dénombrées, effort à concentrer) ; causes classées par nombre décroissant, « autres causes » en dernier ; parts **35 %, 27 %, 19 %**, 7 %, 6 %, 3 %, 2 %, 1 % ; cumuls 35 %, 62 %, **81 %**, 88 %, 94 %, 97 %, 99 %, 100 % ; classe A : tranchant irrégulier, manche décollé ou fendu, rayures de polissage (3 causes sur 8, soit 37,50 % des causes, pour **81 %** des retours) ; B : rouille, lame voilée, gravure ; C : emballage, autres causes | 0,5 |
| 2.1-03 | Évolution : taux de retour **1,10 %** en 2025, **1,50 %** en 2026 ; **+ 7 580** retours (**+ 37,86 %**) ; tranchant **+ 4 200** (+ 76,92 %) et manche **+ 2 612** (+ 53,97 %) font **89,87 %** de la hausse ; rayures + 23,10 % ; lame voilée − 9,01 % : la hausse vient de l'atelier de Saint-Rouvant, pas de la forge | 0,5 |
| 2.1-04 | Causes probables analysées avec les faits du cas (diagramme d'Ishikawa ou analyse par étape) : main-d'œuvre (intérimaires formés en deux jours), matière (colle moins chère depuis avril, bois humide, lames mal trempées), matériel (disques de polissage usés, fours de trempe de vingt ans), méthode (aucun contrôle entre les postes, tranchant essayé sur un couteau sur 20, couteaux rincés laissés en bacs), milieu (humidité, éclairage du contrôle, pleine charge) ; conclusion : priorités à l'affûtage et au montage, puis au polissage ; la lame voilée, peu fréquente, appelle un examen par la gravité (question 2.2) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : la **cartographie du processus** (programme, partie 2.1), parce que la question porte sur l'enchaînement des étapes, leurs acteurs et leurs contrôles, et qu'elle permet de situer chaque défaut à l'étape qui le crée ; puis le **diagramme de Pareto**, parce que les retours ont huit causes dénombrées et qu'il faut concentrer l'effort sur le petit nombre de causes qui font l'essentiel des retours ; le **diagramme d'Ishikawa** (causes et effet, « 5 M ») organise ensuite la recherche des causes probables à partir des propos de l'annexe 2.2.
- Alternatives acceptées : un Pareto classé selon le coût complet des retours (28 € par retour quel que soit le défaut : même classement, montants de 270 480 € à 7 728 €) ; une analyse des causes par étape du processus au lieu de l'Ishikawa ; une représentation en tableau plutôt qu'en logigramme, si les boucles de reprise et de renvoi y figurent. Non accepté : une cartographie des risques de toute l'entreprise, un diagnostic stratégique (FFOM, cinq forces) à la place de l'analyse des dysfonctionnements, une méthode de calcul de coûts.

**Conventions rappelées** (annexe 2.5)

- Critère : nombre de retours de 2026 ; « autres causes » en dernier ; classe A tant que le cumul des causes qui précèdent est strictement inférieur à 80 %, B tant qu'il est strictement inférieur à 95 %, C au-delà. Taux de retour = retours / couteaux vendus.

**Réponse attendue**

*Cartographie du processus (2.1-01).* Un **processus** est un enchaînement d'activités qui transforme des entrées en sorties ayant de la valeur pour un client ; le **cartographier** consiste à représenter ses étapes, ses acteurs, ses flux et ses contrôles pour comprendre où naissent les défauts et les délais, et l'améliorer. La finition est un **processus de réalisation**, appuyé sur des processus support (achats des manches et de la colle, maintenance des meules et des tourets, qualité) et alimenté par la forge de la filiale.

| N° | Étape (acteurs) | Travail (min) | Attente avant (jours) | Contrôle | Valeur pour le client | Risque de défaut |
|---|---|---:|---:|---|---|---|
| 1 | Réception des lames (magasin, 6) | 0,1 | – | 1 lame sur 50 | nécessaire, sans valeur directe | lames voilées non repérées |
| – | Stock de lames | – | 5 | – | **aucune** (attente) | – |
| 2 | Affûtage (34, dont 9 intérimaires) | 1,6 | – | autocontrôle | **crée la valeur** (tranchant) | **élevé** : tranchant irrégulier |
| 3 | Montage des manches (38) | 2,0 | 0,5 | aucun | **crée la valeur** | **élevé** : manche décollé ou fendu |
| – | Séchage de la colle et attente | – | 1,5 | – | nécessaire, sans valeur directe | humidité |
| 4 | Polissage et rinçage (30) | 1,4 | – | aucun | **crée la valeur** (finition) | **élevé** : rayures, rouille |
| 5 | Contrôle final (12) | 0,5 | 0,5 | aspect de chaque couteau ; tranchant sur 1 sur 20 | nécessaire, sans valeur directe | défauts non détectés |
| 6 | Gravure (6) | 0,3 | 0,5 | aucun | valeur de marque | gravure défectueuse |
| 7 | Emballage (18) | 0,6 | 0,5 | aucun | protection, présentation | emballage abîmé |
| ↺ | Reprises (46 000), déclassements (28 000), lames renvoyées (14 400) | | | | **aucune** (non-qualité) | |

Le couteau traverse l'atelier en **8,5 jours ouvrés** pour **6,5 minutes** de travail : le travail représente **0,18 %** du délai (6,5 / (8,5 × 7 × 60 + 6,5)). Le stock de lames (5 jours), les attentes entre postes et les manutentions par bacs de 200 n'ajoutent aucune valeur pour le client ; les reprises et les déclassements non plus. Trois étapes qui créent la valeur (affûtage, montage, polissage) ne sont suivies d'aucun contrôle : le seul contrôle porte sur le produit fini, **trop tard** pour repolir un couteau rayé (règle de l'atelier) et avec un essai du tranchant sur un couteau sur vingt seulement.

*Hiérarchisation des causes (2.1-02).*

| Rang | Cause | Retours 2026 | Part | Cumul | Classe |
|---:|---|---:|---:|---:|:---:|
| 1 | Tranchant irrégulier | 9 660 | 35,00 % | 35,00 % | A |
| 2 | Manche décollé ou fendu | 7 452 | 27,00 % | 62,00 % | A |
| 3 | Rayures de polissage | 5 244 | 19,00 % | 81,00 % | A |
| 4 | Taches de rouille | 1 932 | 7,00 % | 88,00 % | B |
| 5 | Lame voilée | 1 656 | 6,00 % | 94,00 % | B |
| 6 | Gravure défectueuse | 828 | 3,00 % | 97,00 % | B |
| 7 | Emballage abîmé | 552 | 2,00 % | 99,00 % | C |
| 8 | Autres causes | 276 | 1,00 % | 100,00 % | C |
| | **Total** | **27 600** | **100 %** | | |

Trois causes sur huit (37,50 %) expliquent **81 %** des retours : ce sont les trois étapes de l'atelier qui créent la valeur et ne sont pas contrôlées.

*Évolution depuis 2025 (2.1-03).* Le taux de retour passe de 20 020 / 1 820 000 = **1,10 %** à 27 600 / 1 840 000 = **1,50 %**, alors que les ventes n'augmentent que de 1,10 %. Les retours augmentent de **7 580 (+ 37,86 %)**. Le tranchant irrégulier (+ 4 200, + 76,92 %) et le manche décollé ou fendu (+ 2 612, + 53,97 %) font **6 812 retours de plus, soit 89,87 % de la hausse** ; les rayures progressent de 23,10 %, la rouille de 6,15 %. Les défauts venus de la forge (lame voilée : − 9,01 %), la gravure et l'emballage reculent. La hausse vient donc de l'atelier, et précisément des changements de 2026 : intérimaires à l'affûtage depuis mars, nouvelle colle depuis avril, entretien espacé.

*Causes probables (2.1-04).*

| Défaut | Main-d'œuvre | Matière | Matériel | Méthode | Milieu |
|---|---|---|---|---|---|
| Tranchant irrégulier | 9 intérimaires formés en deux jours | – | meules (entretien espacé) | autocontrôle seul ; essai sur 1 couteau sur 20 | pleine charge, cadence |
| Manche décollé ou fendu | – | colle moins chère depuis avril ; bois humide | – | aucun contrôle après montage | humidité ; usage au lave-vaisselle chez les restaurateurs |
| Rayures | – | – | disques de polissage changés moins souvent | aucun contrôle au polissage ; éclairage du contrôle final | – |
| Rouille | – | – | – | couteaux rincés laissés une nuit en bacs | humidité des bacs |
| Lame voilée | – | lames mal trempées | fours de trempe de vingt ans | prélèvement à la sortie de la trempe ; 1 lame sur 50 à la réception | – |

Conclusion : l'effort doit porter d'abord sur l'**affûtage** (formation des intérimaires, essai systématique du tranchant) et le **montage** (colle, séchage du bois), puis sur le **polissage** (disques, contrôle, séchage des couteaux rincés). La lame voilée, en classe B, ne doit pas être écartée pour autant : un couteau voilé est inutilisable et le défaut vient de la filiale ; sa gravité est examinée à la question 2.2. Le Pareto hiérarchise par fréquence, pas par gravité.

**Calculs détaillés**

- Parts : 9 660 / 27 600 = 35 % ; 7 452 / 27 600 = 27 % ; 5 244 / 27 600 = 19 % ; cumul avant la rouille 81 % ≥ 80 % → rouille en B ; cumul avant l'emballage 97 % ≥ 95 % → emballage en C.
- Hausse : 27 600 − 20 020 = 7 580 ; 7 580 / 20 020 = 37,86 % ; (4 200 + 2 612) / 7 580 = 89,87 %.
- Effectif : 6 + 34 + 38 + 30 + 12 + 6 + 18 + 8 = 152 ; attentes 5 + 0,5 + 1,5 + 0,5 + 0,5 + 0,5 = 8,5 jours.

**Réponses tolérées**
- Pareto classé selon le coût complet des retours (même ordre et mêmes parts).
- Lecture des classes par le cumul inclus (rayures en B à 81 %), si la règle est dite : la conclusion sur les trois premières causes reste attendue.
- Délai exprimé en heures (59,5 heures d'attente) ou sans le ratio de 0,18 %, si le constat est fait.

**Erreurs fréquentes**
- `JUR-T07` — Prescrire ou réciter les outils sans les adapter : un Pareto sans conclusion sur les étapes du processus ; un Ishikawa générique sans les faits de l'annexe 2.2.
- `JUR-T03` — Recopier le tableau des retours sans mesurer l'évolution ni relier la hausse aux changements de 2026.
- `JUR-T05` — Séparer le processus et les retours : chaque défaut doit être rattaché à l'étape qui le crée et au contrôle qui manque.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.1 (l. 784-788 : gestion stratégique de la qualité, analyse des dysfonctionnements, cartographie de processus) ; guide p. 120 (Pareto, Ishikawa, dysfonctionnements « dans une optique d'amélioration des processus ») | cartographie, Pareto, Ishikawa | [V] | F04 § 0, § 9 |
| Diagramme de Pareto (Vilfredo Pareto ; usage en qualité popularisé par J. M. Juran) ; diagramme d'Ishikawa (Kaoru Ishikawa, années 1960) | attributions | [S] | F13 § 8 |

---

### 2.2 Chiffrer la non-qualité, coter la criticité des défauts et décider d'un contrôle au poste de polissage (1,5 pt)

**Compétences visées :**
- `2.1.e` — Élaborer des préconisations en matière de gestion des processus de production (décision fondée sur les coûts pertinents)
- `2.5.b` — Analyser les risques rencontrés par l'organisation (criticité)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Coûts classés : prévention **96 000 €** (formation, entretien préventif) ; détection **564 000 €** (contrôle final 504 000 €, examen des lames 60 000 €) ; défaillances internes **786 000 €** (reprises 230 000 €, déclassements 448 000 €, lames écartées 108 000 € à la charge de la filiale) ; défaillances externes **772 800 €** (retours) ; **coût de la non-qualité 1 558 800 €**, soit **3,26 %** du chiffre d'affaires des couteaux et **45,85 %** du résultat d'exploitation du groupe (0,85 € par couteau vendu) ; coût total de la qualité 2 218 800 €, dont 70,25 % de non-qualité : l'entreprise dépense peu pour prévenir | 0,5 |
| 2.2-02 | Criticité : manche décollé ou fendu **16** et tranchant irrégulier **12** (critiques) ; lame voilée **8**, rayures **6**, rouille **6** (majeurs) ; gravure 2, emballage 1 (mineurs) ; lecture croisée avec le Pareto : la lame voilée, en classe B, est un défaut majeur ; les rayures, en classe A, ne sont qu'un défaut d'aspect | 0,5 |
| 2.2-03 | Décision par les coûts pertinents : coûts évités **247 527 €** (retours 3 933 × 19,00 € = 74 727 € ; déclassements évités 10 800 × 16,00 € = 172 800 €) ; coûts pertinents **159 000 €** (contrôleurs 126 000 €, location 6 000 €, repolissage 27 000 €) ; **résultat + 88 527 €** par an : ajouter le contrôle ; écartés : formation par la responsable (6 000 €), frais de structure (30 000 €), quotes-parts de charges fixes (5 400 € et 5,00 € par retour) ; le calcul du responsable de l'atelier (110 124 − 168 000 = − 57 876 €) mêle des coûts qui ne varient pas, valorise les retours au coût complet et oublie les déclassements évités | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **coût de la qualité**, décomposé en coûts d'obtention (prévention, détection) et coût de la non-qualité (défaillances internes et externes), parce qu'il traduit les dysfonctionnements en euros et montre le déséquilibre entre ce que l'entreprise dépense pour prévenir et ce que les défauts lui coûtent ; la **criticité**, produit de la fréquence et de la gravité sur les échelles de l'annexe 2.3, parce que le nombre de retours ne dit rien de la gravité d'un défaut ; l'**approche marginale par les coûts pertinents** pour la décision, parce que seuls les coûts et les gains qui changent avec la décision doivent être comparés.
- Alternatives acceptées : un coût de la non-qualité limité à la Coutellerie DRAVELIN (1 450 800 €), si le candidat signale les 108 000 € supportés par la filiale ; une matrice fréquence × gravité au lieu d'un tableau. Non accepté : une quantification probabiliste des défauts ; une cartographie de tous les risques du groupe ; une décision prise sur le coût complet du contrôle.

**Conventions rappelées** (annexes 2.3 et 2.5)

- Coût de la non-qualité = défaillances internes (y compris celles supportées par la filiale) + défaillances externes ; coûts d'obtention = prévention + détection ; coûts de 2026 valorisés aux coûts unitaires complets de l'annexe 2.3.
- Criticité = fréquence × gravité ; 12 ou plus : critique ; 6 à 11 : majeur ; 5 ou moins : mineur.
- Les salaires des permanents, les frais de structure et les quotes-parts de charges fixes ne varient pas avec la décision ; les heures supplémentaires, les fournitures, les transports, les locations et les salaires à recruter ne sont engagés que si la décision est prise.

**Réponse attendue**

*Coût de la non-qualité (2.2-01).* Le **coût de la qualité** regroupe ce que l'entreprise dépense pour obtenir la qualité (prévention des défauts, détection par les contrôles) et ce que lui coûtent les défauts (**coût de la non-qualité** : défaillances internes, repérées avant la livraison ; défaillances externes, découvertes par le client).

| Nature | Élément | Calcul | € |
|---|---|---|---:|
| Prévention | formation, entretien préventif | 36 000 + 60 000 | 96 000 |
| Détection | contrôle final | 12 × 42 000 | 504 000 |
| Détection | examen des lames à la réception | donné | 60 000 |
| **Coûts d'obtention de la qualité** | | | **660 000** |
| Défaillances internes | reprises | 46 000 × 5,00 | 230 000 |
| Défaillances internes | déclassements | 28 000 × (26,00 − 10,00) | 448 000 |
| Défaillances internes | lames écartées (filiale) | 14 400 × 7,50 | 108 000 |
| Défaillances externes | retours | 27 600 × 28,00 | 772 800 |
| **Coût de la non-qualité** | | | **1 558 800** |
| **Coût total de la qualité** | | | **2 218 800** |

La non-qualité coûte **1 558 800 €**, soit **3,26 %** du chiffre d'affaires des couteaux (47,8 M€), **0,85 €** par couteau vendu et surtout **45,85 %** du résultat d'exploitation du groupe (3,4 M€). Elle pèse **70,25 %** du coût total de la qualité : l'entreprise dépense 96 000 € pour prévenir et 564 000 € pour trier en fin de chaîne, mais laisse filer les défauts. Les défaillances externes (49,58 % de la non-qualité) sont les plus dommageables : au coût s'ajoute l'atteinte à la réputation d'une marque haut de gamme, non chiffrée. La filiale supporte 108 000 € (6,93 %) : la non-qualité de la forge est un coût du groupe, même si Saint-Rouvant ne le voit pas.

*Criticité des défauts (2.2-02).* La **criticité** d'un défaut est le produit de sa fréquence et de sa gravité, cotées sur des échelles connues ; elle permet de hiérarchiser les risques de non-qualité au-delà de leur seul nombre.

| Défaut | Retours 2026 | Fréquence | Gravité | Criticité | Niveau | Classe Pareto |
|---|---:|---:|---:|---:|---|:---:|
| Manche décollé ou fendu | 7 452 | 4 | 4 | **16** | critique | A |
| Tranchant irrégulier | 9 660 | 4 | 3 | **12** | critique | A |
| Lame voilée | 1 656 | 2 | 4 | **8** | majeur | B |
| Rayures de polissage | 5 244 | 3 | 2 | **6** | majeur | A |
| Taches de rouille | 1 932 | 2 | 3 | **6** | majeur | B |
| Gravure défectueuse | 828 | 1 | 2 | **2** | mineur | B |
| Emballage abîmé | 552 | 1 | 1 | **1** | mineur | C |

Les deux défauts **critiques** sont ceux qui touchent ce qui fait la réputation de la marque, le tranchant et le manche. La **lame voilée**, en classe B du Pareto, est un défaut **majeur** (couteau inutilisable) et le troisième par la criticité : la gravité corrige la seule lecture par la fréquence, et elle désigne la filiale. À l'inverse, les **rayures**, troisième cause en nombre, ne sont qu'un défaut d'aspect : elles sont traitées parce qu'elles sont fréquentes et coûteuses, pas parce qu'elles sont graves.

Limite de la cotation : la fréquence n'est cotée que sur les retours ; en comptant les 14 400 lames écartées à Saint-Rouvant, la lame voilée serait cotée 4 en fréquence (criticité 16). L'échelle sous-estime donc le défaut de la forge, ce qui renforce les actions à mener avec la filiale.

*Décision : ajouter un contrôle au poste de polissage (2.2-03).* Un **coût pertinent** est un coût futur qui varie selon la décision ; les coûts qui ne changent pas, quelle que soit la décision (salaire d'une salariée déjà en poste, frais de structure, quotes-parts de charges fixes), sont écartés. On compare les coûts que la décision évite à ceux qu'elle engage.

| | Calcul | € |
|---|---|---:|
| Retours évités | 75 % × 5 244 = 3 933 retours × (7,00 + 12,00) | 74 727 |
| Déclassements évités (couteaux vendus en premier choix) | 90 % × 12 000 = 10 800 × 16,00 | 172 800 |
| **Coûts évités** | | **247 527** |
| Trois contrôleurs recrutés | 3 × 42 000 | 126 000 |
| Location de l'éclairage et des loupes | donné | 6 000 |
| Repolissage | 10 800 × 2,50 | 27 000 |
| **Coûts pertinents** | | **159 000** |
| **Résultat de la décision** | 247 527 − 159 000 | **+ 88 527** |
| *Écartés* : formation par Mme MARQUIRAC, frais de structure, quote-part des charges fixes du repolissage | 6 000 + 30 000 + 10 800 × 0,50 | *41 400* |

Le contrôle rapporte **88 527 € par an** (35,76 % des coûts évités) : il faut l'ajouter. La décision est robuste : sans aucun retour évité, le seul repolissage des couteaux aujourd'hui déclassés dégage encore 172 800 − 159 000 = **13 800 €**. Le calcul de M. CORVELLAN conduit à la décision inverse (110 124 − 168 000 = − 57 876 €) pour trois raisons : il compte 36 000 € de coûts qui ne varient pas (formation par une salariée en poste, frais de structure) ; il valorise un retour à 28,00 € au lieu de 19,00 €, alors que la quote-part de charges fixes du couteau de remplacement (5,00 €) et le temps du service clients (4,00 €) ne changent pas ; surtout, il oublie l'essentiel du gain, les 10 800 couteaux qui ne seraient plus déclassés. Au-delà des chiffres, le contrôle au polissage traite le problème là où il naît, et il fait remonter aux polisseurs une information sur l'usure des disques : il devra s'accompagner d'actions de prévention (remplacement des disques, séchage des couteaux rincés), moins coûteuses que les contrôles.

**Calculs détaillés**

- Retour pertinent : 7,00 (transport) + 12,00 (coûts variables du couteau de remplacement) = 19,00 € ; 3 933 × 19,00 = 74 727 €.
- Coût complet de la décision : 159 000 + 41 400 = 200 400 € ; résultat en coût complet 247 527 − 200 400 = 47 127 € (même décision, gain sous-estimé).
- Avec les seuls retours évités (sans repolissage) : 74 727 − 132 000 = − 57 273 € : c'est le repolissage des couteaux rayés qui justifie le contrôle.
- Coût de la non-qualité de la Coutellerie DRAVELIN seule : 1 558 800 − 108 000 = 1 450 800 €.

**Réponses tolérées**
- Coût de la non-qualité présenté en k€ (1 558,8 k€) ou limité à la Coutellerie DRAVELIN, si les 108 000 € de la filiale sont mentionnés.
- Classement de l'examen des lames à la réception en prévention (il évite d'affûter et de monter une lame défectueuse), s'il est justifié : coût de la non-qualité inchangé.
- Retours évités valorisés avec le traitement par le service clients (23,00 €), si l'hypothèse d'un temps libéré est explicite : résultat + 104 259 € ; même décision.
- Repolissage compté aussi pour les 3 933 couteaux dont le retour est évité (3 933 × 2,50 = 9 832,50 €) : résultat + 78 694,50 € (78 694 € ou 78 695 € selon l'arrondi) ; même décision.
- Lame voilée recotée en fréquence à partir des 14 400 lames écartées à Saint-Rouvant (fréquence 4, criticité 16), si le candidat le justifie : c'est la limite de l'échelle relevée ci-dessus.

**Erreurs fréquentes**
- `JUR-T10` — Prendre la décision sur le coût complet du contrôle, ou compter le salaire de la responsable de la qualité et les frais de structure : confusion entre coût complet et coût pertinent.
- `JUR-T03` — Calculer les criticités sans les comparer au Pareto, ou les présenter comme une cartographie de tous les risques du groupe.
- `JUR-T05` — Chiffrer la non-qualité sans la rapporter au résultat du groupe ni à la stratégie haut de gamme de la marque.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Coûts de la qualité : prévention, détection, défaillances internes et externes | coût de la non-qualité | [S] | F04 § 9 |
| Programme UE 3, partie 2.5 (l. 837 : notion de criticité) ; criticité = probabilité × gravité sur des échelles données | criticité | [V] programme ; [S] formule | F08 § 2 ; F13 § 6 |
| Guide p. 120 (approche marginale « qui devra servir à l'ensemble de l'UE ») ; coûts pertinents et coûts écartés | décision de contrôle | [V] | F04 § 8 |

---

### 2.3 Établir le coût cible du couteau de chef professionnel et apprécier les pistes de reconception (2 pts)

**Compétences visées :**
- `2.1.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte (coût cible et analyse de la valeur, étudiés conjointement)
- `2.1.d` — Évaluer les résultats obtenus

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | **Coût cible** présenté comme une démarche de gestion stratégique des coûts qui part du prix accepté par le marché ; prix net = 64,00 × 0,75 = **48,00 €** ; marge visée 14,40 € ; **coût cible 33,60 €** ; coût estimé **40,00 €** (finition : 19,2 min × 40 €/h = 12,80 €) ; **écart à résorber 6,40 €** (16,00 % du coût estimé ; 256 000 € de marge manquante sur 40 000 couteaux) ; la logique « coût + marge » conduirait à 57,14 € net, prix refusé par le marché | 0,5 |
| 2.3-02 | Coût par fonction et parts : F1 **16,46 €** (41,15 %), F2 **5,06 €** (12,65 %), F3 **4,26 €** (10,65 %), F4 **3,48 €** (8,70 %), F5 **10,74 €** (26,85 %) ; coûts justifiés 11,76 € ; 8,40 € ; 3,36 € ; 6,72 € ; 3,36 € ; écarts + 4,70 € ; − 3,34 € ; + 0,90 € ; − 3,24 € ; **+ 7,38 €** (total 6,40 €) | 0,5 |
| 2.3-03 | Indices de valeur : F1 **0,85** ; F2 **1,98** ; F3 **0,94** ; F4 **2,30** ; F5 **0,37** ; interprétation : l'esthétique (polissage miroir, étui-coffret, gravure décorative) coûte près de trois fois ce que les cuisiniers lui accordent ; le manche (F2) et la résistance au lave-vaisselle (F4) sont sous-dotés, alors que le manche est le défaut le plus critique de l'atelier ; le tranchant (F1) coûte un peu plus que son importance, mais il fonde la marque | 0,5 |
| 2.3-04 | Pistes appréciées : retenir P1, P2, P3 et P5, écarter P4 (dégrade F1, la fonction la plus importante, et le tranchant forgé qui fonde la marque ; retire 40 000 lames à la filiale ; « fabriqué en Asie ») ; coût après pistes **32,60 €**, **1,00 €** sous le coût cible ; marge 15,40 € (**32,08 %**) ; sans P3, 35,80 € : coût cible manqué de 2,20 € ; usage de la marge de manœuvre : renforcer F2 et F4, ou absorber une hausse du prix de la lame jusqu'à un prix de base de 16,00 € (16,20 € avec l'émouture plus fine) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **coût cible**, parce que le prix est imposé par les cuisiniers et les distributeurs et la marge par la direction : le coût est la seule variable sur laquelle agir, et il se décide à la conception ; l'**analyse de la valeur**, étudiée conjointement (guide p. 120), parce que l'écart doit être résorbé fonction par fonction, en supprimant ce que les clients ne valorisent pas plutôt qu'en réduisant tous les coûts dans la même proportion.
- Alternatives acceptées : un indice calculé comme coût justifié / coût estimé (F1 0,71 ; F2 1,66 ; F3 0,79 ; F4 1,93 ; F5 0,31), si la formule est écrite (même lecture) ; retenir P1, P2 et P3 sans P5 (33,40 €, coût cible atteint de 0,20 €), si le candidat juge l'accord de la filiale incertain ; refuser P3 pour garder le bois, à condition de dire que le coût cible n'est alors pas atteint (35,80 €) et de proposer une autre réponse (prix, marge, autre économie). Non accepté : fixer le prix à partir du coût estimé ; un calcul actualisé ou un critère de choix d'investissement (UE 2) ; une méthode de coût complet avec répartition des charges fixes.

**Conventions rappelées** (annexe 2.5)

- Prix net = prix accepté × (1 − remise) ; coût cible = prix net × (1 − 30 %).
- Coût d'une fonction = Σ (coût de l'élément × part consacrée à la fonction) ; coût justifié = coût cible × importance ; écart = coût estimé − coût justifié ; indice de valeur = importance / part du coût estimé (arrondie à deux décimales).

**Réponse attendue**

*Coût cible et écart (2.3-01).* Le **coût cible** est le coût que le produit ne doit pas dépasser pour être vendu au prix que le marché accepte en dégageant la marge exigée : **coût cible = prix accepté − marge visée**. C'est une **démarche de gestion stratégique des coûts**, qui part du client et des concurrents, s'applique dès la conception, où se décide l'essentiel du coût, et se prolonge par l'analyse de la valeur.

Les cuisiniers acceptent 64,00 € ; les distributeurs prennent 25 % : la Coutellerie DRAVELIN encaisse **48,00 €**. La marge visée (30 %) est de 14,40 € : le **coût cible est de 33,60 €**. La conception actuelle coûte **40,00 €** (lame et transport 15,40 € ; manche 6,60 € ; mitre 2,40 € ; finition 19,2 × 40 / 60 = 12,80 € ; étui-coffret 2,80 €). L'**écart à résorber est de 6,40 € par couteau** (16,00 % du coût estimé, 19,05 % du coût cible). Sans reconception, la marge tomberait à 8,00 € (16,67 %) et manquerait de 6,40 × 40 000 = **256 000 €** en 2028. Le raisonnement « coût + marge » de M. QUERMOND donnerait un prix net de 40,00 / 0,70 = 57,14 € (76,19 € pour le cuisinier) : c'est l'inverse de la démarche.

*Coût par fonction (2.3-02).*

| Élément (€) | F1 Tranchant | F2 Manche | F3 Équilibre | F4 Lave-vaisselle | F5 Esthétique | Total |
|---|---:|---:|---:|---:|---:|---:|
| Lame et transport (15,40) | 10,78 | – | 2,31 | 1,54 | 0,77 | 15,40 |
| Manche et rivets (6,60) | – | 3,30 | 0,99 | 0,66 | 1,65 | 6,60 |
| Mitre (2,40) | – | 0,48 | 0,96 | – | 0,96 | 2,40 |
| Finition (12,80) | 5,12 | 1,28 | – | 1,28 | 5,12 | 12,80 |
| Étui-coffret (2,80) | 0,56 | – | – | – | 2,24 | 2,80 |
| **Coût estimé** | **16,46** | **5,06** | **4,26** | **3,48** | **10,74** | **40,00** |
| Part du coût | 41,15 % | 12,65 % | 10,65 % | 8,70 % | 26,85 % | 100 % |
| Importance | 35 % | 25 % | 10 % | 20 % | 10 % | 100 % |
| Coût justifié (33,60 × importance) | 11,76 | 8,40 | 3,36 | 6,72 | 3,36 | 33,60 |
| Écart | + 4,70 | − 3,34 | + 0,90 | − 3,24 | **+ 7,38** | + 6,40 |
| Indice de valeur | 0,85 | 1,98 | 0,94 | 2,30 | **0,37** | |

*Interprétation (2.3-03).* L'**esthétique** (F5) absorbe 26,85 % du coût pour 10 % de l'importance (indice 0,37) : polissage miroir, gravure décorative et étui-coffret en bois sont des attributs de la gamme vendue aux particuliers, que les cuisiniers ne paient pas. À l'inverse, la **prise en main et l'hygiène du manche** (1,98) et la **résistance au lave-vaisselle** (2,30) sont sous-dotées : le manche en bois collé est mal adapté à une cuisine professionnelle, ce que confirment le chef de la brasserie belge et le défaut le plus critique de l'atelier (manche décollé ou fendu). Le **tranchant** (0,85) coûte un peu plus que son importance : c'est un choix de marque, pas une sur-qualité à supprimer. L'équilibre est proche de sa cible (0,94).

*Pistes de reconception (2.3-04).*

| Piste | Économie | Appréciation | Décision |
|---|---:|---|---|
| P1 finition satinée | 1,40 € | réduit la fonction la plus sur-dotée ; rend les rayures d'usage moins visibles et raccourcit le polissage, poste à l'origine de 19 % des retours | retenir |
| P2 protège-lame et marquage simple | 2,00 € | même protection du tranchant ; présentation sans valeur pour un cuisinier qui range ses couteaux dans une trousse | retenir |
| P3 manche en composite moulé | 3,20 € | renforce F4 et supprime la colle, donc le décollement ; fin du bois sur cette seule gamme, alors que la marque est connue pour ses manches en bois : le bois reste sur les gammes de table et de cuisine, et le tranchant forgé reste la signature | retenir |
| P4 lame découpée achetée en Asie | 6,00 € | dégrade F1 (tenue du tranchant − 40 %) et F3 ; atteint ce qui fonde la marque ; prive la filiale de 40 000 lames ; contredit le discours sur l'origine | **écarter** |
| P5 émouture plus fine à la forge | 0,80 € | tranchant identique ; transfère un peu de travail à la filiale et raccourcit l'affûtage, étape critique de l'atelier | retenir, sous réserve de l'accord de la filiale |

| | F1 | F2 | F3 | F4 | F5 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Coût après P1, P2, P3, P5 (€) | 15,66 | 4,86 | 3,46 | 3,88 | 4,74 | **32,60** |
| Écart au coût justifié (€) | + 3,90 | − 3,54 | + 0,10 | − 2,84 | + 1,38 | **− 1,00** |
| Indice de valeur | 0,73 | 1,68 | 0,94 | 1,68 | 0,69 | |

Avec P1, P2, P3 et P5, le couteau coûte **32,60 €**, **1,00 € sous le coût cible** ; la marge atteint 15,40 € (**32,08 %**), soit 616 000 € en 2028. Sans le manche en composite, le coût resterait à 35,80 € (2,20 € au-dessus du coût cible) : le choix du composite est donc nécessaire, et il est cohérent avec les attentes des cuisiniers. P4 permettrait de descendre plus bas (29,80 € avec P1, P2 et P5), mais au prix de ce qui fonde la marque : c'est la limite d'une démarche qui ne viserait que la réduction des coûts.

La **marge de manœuvre de 1,00 €** peut servir à deux usages : renforcer les fonctions encore sous-dotées (prise en main antidérapante, manche plus long, tranchant garanti par un essai systématique) ; ou absorber une hausse du prix de la lame, en cours de révision avec NOURVAL Industrie : le coût cible reste tenu tant que le prix de base de la lame ne dépasse pas **16,00 €** (16,20 € avec le supplément de l'émouture plus fine). L'indice du tranchant (0,73) reste inférieur à 1 : c'est assumé, car le tranchant est l'avantage concurrentiel de la marque ; la pondération des fonctions, tirée d'une étude auprès de 160 cuisiniers, ne mesure pas la valeur de la marque elle-même.

**Calculs détaillés**

- F1 = 15,40 × 70 % + 12,80 × 40 % + 2,80 × 20 % = 10,78 + 5,12 + 0,56 = 16,46 € ; F5 = 0,77 + 1,65 + 0,96 + 5,12 + 2,24 = 10,74 €.
- Indice F5 = 10 / 26,85 = 0,37 ; F4 = 20 / 8,70 = 2,30.
- Après pistes : F1 = 16,46 − 0,80 = 15,66 ; F2 = 5,06 − 0,20 = 4,86 ; F3 = 4,26 − 0,80 = 3,46 ; F4 = 3,48 + 0,40 = 3,88 ; F5 = 10,74 − 1,40 − 2,00 − 2,60 = 4,74 ; total 32,60 €.
- Prix de base de la lame (hors supplément de P5) : 15,00 + (33,60 − 32,60) = 16,00 € ; soit 16,20 € avec l'émouture plus fine.

**Réponses tolérées**
- Indice calculé avec la part non arrondie (mêmes valeurs à deux décimales).
- P5 écartée faute d'accord de la filiale : coût 33,40 €, coût cible atteint de 0,20 € ; position argumentée.
- P3 refusée pour préserver le bois, si le candidat constate que le coût cible n'est pas atteint (35,80 €) et propose une solution (manche en bois traité, prix plus élevé pour une gamme haut de gamme, marge réduite justifiée).

**Erreurs fréquentes**
- `JUR-T08` — Retenir les pistes par ordre d'économie décroissante (P4 en premier) sans examiner leurs effets sur les fonctions ni sur la marque.
- `JUR-T03` — Calculer les indices sans les interpréter, ou conclure qu'il faut réduire le coût du tranchant parce que son indice est inférieur à 1.
- `JUR-T05` — Traiter le coût cible comme un calcul isolé, sans lien avec les défauts de l'atelier (manche, rayures) ni avec la filiale (lames, prix de la lame).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.1 (l. 780-781 : analyse de la valeur, coûts cibles) ; guide p. 120 (démarche de gestion stratégique des coûts ; étudiés conjointement ; intérêt, limites et adaptations) | coût cible et analyse de la valeur | [V] | F04 § 0, § 7 |
| Coût justifié d'une fonction = coût cible × importance ; indice de valeur = importance / part du coût | calculs | [S] | F04 § 7 |

---

### 2.4 Note au comité de direction (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.1.f` — Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production
- `2.5.e` — Produire une synthèse rédigée et structurée sur la gestion des risques

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui ne traite que la qualité ou que la gamme professionnelle, ou qui répète les calculs sans prendre position, ou qui dépasse nettement les 20 lignes |
| 1 | Qualité et gamme professionnelle traitées, mais sans hiérarchie des défauts par la criticité, ou sans action sur la filiale, ou sans conditions de lancement de la gamme |
| 1,5 | Six critères satisfaits : causes prioritaires et coût de la non-qualité chiffrés ; contrôle au polissage justifié par les coûts pertinents ; défauts critiques et actions associées ; actions avec la filiale ; coût cible, pistes retenues et conditions de lancement ; indicateurs de suivi ; 20 lignes au maximum |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **décision** en deux parties (qualité de l'atelier, gamme professionnelle) et une conclusion, qui reprend les résultats des questions 2.1 à 2.3 sans refaire les calculs et relie les deux parties : le manche en composite de la gamme professionnelle répond au défaut le plus critique de l'atelier, et la qualité des lames dépend de la filiale.
- Alternatives acceptées : un plan par horizon (actions immédiates, actions de 2027, lancement de 2028) ; une note qui retient P1, P2 et P3 sans P5, ou qui refuse le composite, si elle est cohérente avec la question 2.3.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

> **Au comité de direction — Objet : plan qualité de l'atelier de finition et lancement du couteau de chef professionnel**
>
> **1. Une non-qualité concentrée et coûteuse.** Les retours sont passés de 1,10 % à 1,50 % des ventes (27 600 couteaux). Trois causes font 81 % des retours (tranchant, manche, rayures), et la hausse vient à 90 % de l'affûtage et du montage. La non-qualité a coûté 1 558 800 € en 2026, 46 % du résultat d'exploitation du groupe, pour 96 000 € de prévention.
>
> **2. Décisions pour l'atelier.** (a) Ajouter le contrôle au polissage : + 88 527 € par an en coûts pertinents (le calcul qui l'écartait comptait des coûts fixes et oubliait les couteaux non déclassés). (b) Traiter d'abord les défauts critiques : manche (criticité 16) par une colle adaptée et le séchage du bois ; tranchant (12) par la formation des intérimaires et l'essai de chaque couteau. (c) Prévenir plutôt que trier : disques changés à temps, couteaux séchés après rinçage. (d) Avec DRAVELIN Atlas Forge, pour la lame voilée (défaut majeur, 14 400 lames écartées) : contrôle à la sortie de la trempe, repérage des lots, indicateur partagé, fours à renouveler en priorité. Suivi mensuel du taux de retour (revenir sous 1,10 %) et de la non-qualité.
>
> **3. Gamme professionnelle.** Coût à ne pas dépasser : 33,60 € pour un prix de 64,00 € ; la conception actuelle coûte 40,00 €. Avec la finition satinée, le protège-lame, le manche en composite et l'émouture à la forge, il tombe à 32,60 € (marge de 32,08 %), sans toucher à la lame forgée par la filiale. Conditions : accord de la filiale, lame à 16,00 € au plus hors supplément d'émouture, essais de lavage confirmés en présérie, coût réel suivi dès 2028.
>
> **Conclusion.** Fiabiliser l'atelier et concevoir la gamme professionnelle relèvent d'un même choix : faire payer au client le tranchant et la fiabilité, pas l'apparat.

**Réponses tolérées**
- Autre ordre (gamme professionnelle d'abord), si le lien avec les défauts de l'atelier est fait.
- Autres actions avec la filiale (participation de Saint-Rouvant au choix des fours, retour d'information sur les lames écartées, objectifs de qualité dans le budget de la filiale), si elles découlent des faits du cas.

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans structure ni conclusion.
- `JUR-T03` — Résumer les calculs sans prendre position sur le contrôle ni sur les pistes.
- `JUR-T05` — Oublier la filiale dans le plan qualité, ou présenter la gamme professionnelle sans conditions de lancement.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, parties 2.1 (synthèse sur les décisions de production) et 2.5 (synthèse sur la gestion des risques) ; sujet 2025 (q. 1.5, 20 lignes au maximum) | forme et contenu de la note | [V] | F04 § 0 ; F08 § 0 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex81_atelier_finition_non_qualite_cout_cible_professionnels/corrige.yaml` : 0 erreur, 0 avertissement ; diagramme de Pareto des retours, décision de contrôle par les coûts pertinents, taux de retour, poids de la non-qualité, parts des fonctions et indices de valeur recalculés ; processus, coût de la non-qualité, criticité, coût cible, coût par fonction et pistes en calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-1477/calculs.py`) ; barème partiel sur 7 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 28 respectées : présentation commune reprise mot pour mot ; 152 salariés à l'atelier de finition (détail par poste : 6 + 34 + 38 + 30 + 12 + 6 + 18 + 8) et 18 à la conception et à la qualité ; 1,84 million de couteaux vendus en 2026 (prix moyen de premier choix de 26,00 €, cohérent avec 47,8 M€) ; 1 840 milliers de lames livrées par la filiale en 2026, qui supporte ses lames refusées ; gamme professionnelle de 40 milliers de couteaux en 2028 ; prix de la lame de 15,00 € en 2028 selon la méthode actuelle ; deuxième axe du plan.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans l'énoncé ; chaque question présente le concept, l'applique au cas et conclut ; synthèse bornée (2.4, 20 lignes au maximum) ; montants hors taxes retenus pour le cas, sans TVA ni droits de douane ; aucun impôt ; ni actualisation, ni critère de choix d'investissement, ni facteur rare, ni chutes ; criticité sur des échelles données, sans quantification probabiliste ni cartographie de tous les risques ; politique de retour présentée comme un fait du cas, sans règle réelle de garantie ni norme de qualité.
- [x] Entités fictives (M. Bastien CORVELLAN, Mme Inès MARQUIRAC, M. Romain QUERMOND, la brasserie belge cliente, le fabricant asiatique de lames, l'étude auprès des cuisiniers) ; propos et étude fictifs et signalés comme tels ; aucun chiffre réel du secteur ; attributions limitées à F13.
