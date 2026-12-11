# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 99 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F05 ingénierie financière, F07 risques de taux et de change, trésorerie, climat et matières premières, F08 gouvernance et finance durable, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (VAN, TRI et indice de profitabilité de l'usine ; VAN des trois scénarios, espérance, écart-type, coefficient de variation ; coût actuariel avant et après impôt des obligations vertes et du prêt bancaire ; valeur, duration et sensibilité des obligations à taux fixe, baisse d'un point ; floor dans trois scénarios ; option sur l'indice de houle ; achat à terme d'acier ; position en couronnes et cours à terme ; barème, liste noire, hors-programme ; flux de l'usine, seuil de VAN nulle, interpolations, intérêts des trois supports, résultats nets de la houle, marges sur l'acier et coût total couvert vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un flux central erroné à la question 3.1, repris dans les scénarios B et C de la question 3.2).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Flux de l'usine dans le scénario central, VAN au taux du projet, indice de profitabilité, TRI | `7.1.a` Évaluer et classer des projets en milieu certain | 1,5 |
| 3.2 VAN des trois scénarios d'attribution, espérance, écart-type, coefficient de variation, probabilité de VAN négative, flux et nombre de fondations qui annulent la VAN, recommandation | `7.1.b` Évaluer et classer des projets en milieu incertain | 2,5 |
| 3.3 Coût actuariel après impôt des obligations vertes et du prêt bancaire, autres caractéristiques ; ce qui distingue les obligations vertes ; motifs et limites de la société commune avec le port | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.c` Analyser les nouveaux outils de financement ; `4.2.b` Analyser les motifs des opérations de réorganisation | 3,5 |
| 3.4 Placement des acomptes : intérêts des trois supports selon l'échéancier, rendement, liquidité et risque, recommandation | `6.1.b` Discerner les différents types de financement et de placement | 2 |
| 3.5 Floor sur le dépôt à taux variable dans trois scénarios ; valeur, duration et sensibilité des obligations à taux fixe, baisse d'un point ; couverture naturelle | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux | 3 |
| 3.6 Option sur l'indice de houle et achat à terme d'acier dans trois scénarios, limites, place dans la gestion des risques | `6.4.a` Sensibiliser aux instruments de couverture des risques physiques et financiers liés au changement climatique et à la raréfaction des ressources naturelles | 2,5 |
| 3.7 Position en couronnes, contre-valeur, hausse de 5 % ; cours à terme, coût couvert, déport de la couronne | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) | 2 |
| **Total** | | **17** |

Répartition par sous-partie : 7.1 : 4 points (7.1.a 1,5, 7.1.b 2,5) ; 7.2 : 2,5 points (7.2.a 1,5, 7.2.c 1) ; 4.2 : 1 point (4.2.b) ; 6.1 : 2 points (6.1.b) ; 6.2 : 3 points (6.2.a 1, 6.2.b 2) ; 6.4 : 2,5 points (6.4.a) ; 6.3 : 2 points (6.3.a 1, 6.3.b 1). Part du calcul : environ 9 points (3.1-01 à 3.1-03, 3.2-01 à 3.2-03, 3.3-01, 3.3-02, 3.4-01, 3.5-01 à 3.5-04, 3.6-01, 3.6-03, 3.7-01 à 3.7-03, en partie). Part de l'analyse : environ 8 points. Les questions 3.3 à 3.7 se traitent sans les résultats des questions 3.1 et 3.2 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 3.1 L'usine dans le scénario central (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Chiffre d'affaires 18 × 7,50 = 135,00 ; charges 18 × 5,70 + 9,00 = 111,60 ; **EBITDA 23,40 M€** ; dotations 120,00 / 10 = 12,00 ; résultat d'exploitation 11,40 ; **impôt 2,85 M€** ; **flux net 20,55 M€** par an | 0,5 |
| 3.1-02 | **VAN = 9,10 M€** (20,55 × 6,2788 = 129,03 ; (8,00 + 12,00) × 1,095⁻¹⁰ = 8,07 ; − 128,00) ; **indice de profitabilité 1,07** (137,10 / 128,00) | 0,5 |
| 3.1-03 | **TRI 11,01 %** (VAN 5,98 à 10 % et 0,07 à 11 %) ; conclusion : l'usine crée de la valeur dans le scénario central, mais la marge est mince (TRI supérieur de 1,5 point au taux du projet ; 7 € de valeur créée pour 100 € engagés) | 0,5 |

**Flux du scénario central (item 3.1-01, M€).**

| | Années 1 à 10 (2028-2037) |
|---|---:|
| Chiffre d'affaires (18 × 7,50) | 135,00 |
| Charges variables décaissées (18 × 5,70) | − 102,60 |
| Charges fixes décaissées | − 9,00 |
| **EBITDA** | **23,40** |
| Dotations aux amortissements (120,00 / 10) | − 12,00 |
| Résultat d'exploitation | 11,40 |
| **Impôt (25 %)** | **− 2,85** |
| **Flux net de trésorerie (EBITDA − impôt)** | **20,55** |

À la date 0 (31/12/2027) : investissement 120,00 et besoin en fonds de roulement 8,00, soit 128,00 M€ engagés. À la fin de 2037 : récupération du BFR (8,00) et valeur résiduelle nette d'impôt (12,00).

**VAN, indice et TRI (items 3.1-02 et 3.1-03).** Facteur d'annuité sur dix ans à 9,50 % : (1 − 1,095⁻¹⁰) / 0,095 = 6,2788 ; 1,095⁻¹⁰ = 0,4035.
- Valeur actuelle des flux : 20,55 × 6,2788 = 129,03 M€ ; du BFR et de la valeur résiduelle : 20,00 × 0,4035 = 8,07 M€.
- **VAN = 129,03 + 8,07 − 128,00 = 9,10 M€.**
- **Indice de profitabilité = 137,10 / 128,00 = 1,07** : chaque euro engagé rapporte 1,07 € en valeur actuelle.
- TRI : VAN de 5,98 M€ à 10 % et de 0,07 M€ à 11 % ; interpolation : 10 % + 1 % × 5,98 / (5,98 − 0,07) = **11,01 %**.

Le projet est acceptable dans le scénario central : sa VAN est positive et son TRI dépasse le taux du projet. Mais la création de valeur reste modeste au regard des 128,00 M€ engagés : 7 % de l'investissement, et il suffirait de livrer un peu plus d'une fondation de moins par an pour que la VAN s'annule (question 3.2). Le taux de 9,50 % est un taux du projet (coût du capital exigé de l'usine, majoré pour son risque technologique) : il s'applique à des flux avant financement, ce qui justifie de ne retrancher ni intérêts ni remboursements.

**Réponses tolérées** : facteurs arrondis (6,279 ; 0,404) donnant une VAN entre 9,08 et 9,12 M€ ; TRI de 11,0 % ; indice présenté comme VAN / investissement (0,07) si la définition est écrite ; délai de récupération (6,2 ans en flux non actualisés) donné en plus, sans bonification.

**Erreurs fréquentes**
- Calculer l'impôt sur l'EBITDA (5,85 M€) au lieu du résultat d'exploitation, ou retrancher les dotations du flux (`JUR-T04`).
- Oublier le BFR initial ou sa récupération, ou ajouter la valeur résiduelle avant impôt.
- Déduire des frais financiers d'un flux actualisé à un taux de projet, ce qui compte deux fois le coût du financement.

**Références** : F01 § 4.1 et § 4.2 (construction des flux, VAN, TRI, indice de profitabilité) [S] ; programme 7.1.a, guide p. 81 (VAN, TRI, IP ; flux ou éléments pour les construire et taux d'actualisation fournis) [V].

---

### 3.2 Les scénarios d'attribution (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | VAN : **A 43,01 M€** (25,95 × 6,2788 + 8,07 − 128,00) ; **B 9,10 M€** ; **C − 24,77 M€** (7,05 × 2,5089 = 17,69 ; 20,55 × (6,2788 − 2,5089) = 77,47 ; + 8,07 − 128,00) ; flux de C reconnu : EBITDA 5,40, perte d'exploitation 6,60, économie d'impôt 1,65 | 0,5 |
| 3.2-02 | **Espérance 12,50 M€** ; variance environ 562,8 ; **écart-type 23,72 M€** ; **coefficient de variation 1,90** ; **probabilité d'une VAN négative 20 %** (scénario C) | 0,5 |
| 3.2-03 | Flux annuel constant qui annule la VAN : (128,00 − 8,07) / 6,2788 = **19,10 M€** ; EBITDA correspondant (19,10 − 3,00) / 0,75 = 21,47 M€ ; fondations : (21,47 + 9,00) / 1,80 = **16,93 par an** (17 fondations : VAN de 0,62 M€ ; 16 : − 7,85 M€) | 0,5 |
| 3.2-04 | Lecture : espérance positive mais dispersion presque double de l'espérance ; la perte du scénario C (− 24,77 M€) vient du retard de trois ans, pas d'un défaut de rentabilité à 18 fondations ; marge de sécurité de seulement 1,07 fondation par an sur le scénario central ; réponse à M. KERGALEC (l'espérance n'est pas une garantie ; elle n'est atteinte en moyenne que sur de nombreux projets, pas sur un projet unique de cette taille) et à Mme SAUVENTRE (une chance sur cinq de détruire environ 25 M€, soit environ 10 % des capitaux propres consolidés de 240 M€, à mettre en regard de près d'une chance sur trois de créer 43 M€) | 0,5 |
| 3.2-05 | Recommandation argumentée : par exemple, décider l'usine mais réduire l'exposition au scénario C (lancer les travaux après les premières attributions ou une fois signés des accords de fourniture, construire par tranches, partager le risque avec le port, question 3.3) ; ou investir dès 2027 en assumant le risque, si le conseil juge l'avance industrielle décisive ; toute position cohérente avec les chiffres | 0,5 |

**VAN par scénario (item 3.2-01, M€).** Les flux des scénarios A et C se reconstituent avec les données de l'annexe 3.1 : avec 22 fondations, EBITDA 22 × 1,80 − 9,00 = 30,60, impôt 0,25 × (30,60 − 12,00) = 4,65, flux 25,95 ; avec 8 fondations, EBITDA 8 × 1,80 − 9,00 = 5,40, résultat d'exploitation − 6,60, économie d'impôt 1,65, flux 7,05 (le groupe bénéficiaire impute la perte de l'usine).

| | Probabilité | VA des flux d'exploitation | VA BFR + valeur résiduelle | Engagé | **VAN** |
|---|---:|---:|---:|---:|---:|
| A – deux parcs | 0,30 | 25,95 × 6,2788 = 162,94 | 8,07 | 128,00 | **43,01** |
| B – un parc (central) | 0,50 | 129,03 | 8,07 | 128,00 | **9,10** |
| C – attributions retardées | 0,20 | 17,69 + 77,47 = 95,16 | 8,07 | 128,00 | **− 24,77** |

Facteur sur trois ans : (1 − 1,095⁻³) / 0,095 = 2,5089 ; facteur des années 4 à 10 : 6,2788 − 2,5089 = 3,7699.

**Espérance et risque (item 3.2-02).**
- Espérance : 0,30 × 43,01 + 0,50 × 9,10 + 0,20 × (− 24,77) = **12,50 M€**.
- Variance : 0,30 × 30,51² + 0,50 × (− 3,40)² + 0,20 × (− 37,27)² = 279,26 + 5,78 + 277,81 ≈ **562,8** ; **écart-type 23,72 M€**.
- Coefficient de variation : 23,72 / 12,50 = **1,90** ; probabilité d'une VAN négative : **20 %**.

**Seuil (item 3.2-03).** La VAN s'annule si le flux annuel constant F vérifie F × 6,2788 + 8,07 = 128,00, soit **F = 19,10 M€**. Comme F = 0,75 × EBITDA + 0,25 × 12,00, l'EBITDA doit atteindre (19,10 − 3,00) / 0,75 = 21,47 M€, et EBITDA = 1,80 × n − 9,00 donne **n = 16,93 fondations par an** : il faut livrer 17 fondations chaque année pendant dix ans (77 % de la capacité). Le scénario central (18) ne dépasse ce seuil que d'une fondation.

**Lecture et recommandation (items 3.2-04 et 3.2-05).** M. KERGALEC a raison sur l'espérance (12,50 M€, supérieure à la VAN centrale grâce au scénario A), mais l'espérance n'est qu'une moyenne pondérée : le groupe ne construira qu'une usine et vivra un seul scénario. L'écart-type de 23,72 M€, près de deux fois l'espérance, montre un projet très risqué. Mme SAUVENTRE pointe le vrai risque : il ne tient pas à la rentabilité de l'usine en régime normal, mais au calendrier de l'État ; trois années à 8 fondations suffisent à détruire environ 25 M€, soit environ 10 % des capitaux propres consolidés. À l'inverse, refuser le projet, c'est renoncer à près d'une chance sur trois de créer 43 M€ et laisser à un concurrent la base industrielle que demandent les appels d'offres.

Le conseil peut donc :
- décider l'usine, mais lier le lancement des travaux à la signature d'accords de fourniture avec des développeurs candidats, ou construire une première tranche ;
- réduire la part du risque portée par HOULMAREC : société commune avec le port (question 3.3), clauses de prix ou d'acomptes plus élevés dans les accords de fourniture ;
- ou investir dès 2027 en connaissance de cause, si l'avance industrielle est jugée décisive pour gagner les attributions.

Le choix final relève de l'appétence au risque du conseil ; la VAN espérée seule ne suffit pas à le trancher.

**Réponses tolérées** : variance calculée avec les VAN non arrondies (562,77) ; coefficient de variation de 1,9 ou de 190 % ; seuil exprimé en chiffre d'affaires (16,93 × 7,50 = 127,0 M€) ; recommandation de ne pas investir si elle est argumentée par le risque et la taille du projet.

**Erreurs fréquentes**
- Calculer l'écart-type sans les probabilités (variance sur n ou n − 1), ou une moyenne simple des trois VAN (`JUR-T04`).
- Faire un arbre de décision ou chercher une valeur à la flexibilité : les probabilités et les flux sont donnés, la question porte sur l'espérance et la dispersion.
- Conclure sur la seule espérance positive sans parler du risque ni de la taille de la perte possible (`JUR-T13`).

**Références** : F01 § 5 (milieu probabilisable : espérance, variance et écart-type de la VAN) [S] ; programme 7.1.b, guide p. 81 (analyses de scénarios, espérance et écart-type de la VAN, sensibilité ; probabilités et flux fournis) [V].

---

### 3.3 Les financements et la société commune (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Obligations vertes : flux après impôt 99,10 (100,00 − 1,20 + 0,30) ; − 3,12 (années 1 à 6 : (4,10 + 0,06) × 0,75) ; − 103,12 (année 7) ; **coût après impôt 3,27 %** (VAN de l'emprunteur − 1,6476 à 3 % et + 1,4235 à 3,50 %) | 0,5 |
| 3.3-02 | Prêt bancaire : flux après impôt 99,70 ; − 23,30 ; − 22,64 ; − 21,98 ; − 21,32 ; − 20,66 ; **coût après impôt 3,41 %** (− 1,1406 à 3 % et + 0,2542 à 3,50 %) ; obligations moins chères de **0,14 point** | 0,5 |
| 3.3-03 | Autres caractéristiques : 7 ans in fine contre 5 ans amortissables (20,00 M€ par an, soit presque tout le flux annuel de l'usine dans le scénario central, et près de trois fois son flux des années 2028 à 2030 dans le scénario C) ; risque de refinancement de 100,00 M€ en 2034 pour les obligations, durée plus proche de celle de l'usine ; clause financière et nantissement pour le prêt, aucun des deux pour les obligations ; diversification des prêteurs ; conclusion argumentée | 0,5 |
| 3.3-04 | Ce qui distingue les obligations vertes : fonds affectés à un projet vert désigné, sélection et suivi des fonds, rapport annuel d'affectation et d'effets environnementaux, revue externe ; investisseurs orientés vers la transition, qui peuvent accepter un rendement un peu plus faible ; pour HOULMAREC, accès à ces investisseurs, signal de crédibilité de sa stratégie, discipline interne ; contraintes et risques : coûts de mise en place et de compte rendu, rigidité d'usage des fonds, risque de réputation (écoblanchiment) en cas de manquement publié | 0,5 |
| 3.3-05 | Réponse à M. KERGALEC : l'écart de coupon (4,25 % − 4,10 % = 0,15 point, soit 0,15 M€ par an avant impôt) dépasse les frais annuels (0,06 M€) : le caractère vert fait gagner un peu sur le taux, mais il n'est pas que de la communication : il engage le groupe pendant 7 ans, et son intérêt tient surtout à l'accès aux investisseurs et au signal envoyé ; l'avantage de taux reste faible et instable | 0,5 |
| 3.3-06 | Motifs de la société commune : partager avec le port le risque d'attribution (scénario C) et le besoin de financement (HOULMAREC apporterait 60,00 M€ dont 5,00 M€ en nature, au lieu de 128,00 M€) ; sécuriser durablement le terrain et le quai (apport du terrain, fin de la redevance) ; isoler l'activité flottante dans une filiale dédiée, avec son propre financement, par l'apport du bureau d'études et des brevets ; signal de soutien local adressé aux développeurs et à l'État avant les appels d'offres ; pour le port, emplois, trafic et ancrage de la filière | 0,5 |
| 3.3-07 | Limites pour HOULMAREC : 25 % de la valeur créée revient au port (ordre de grandeur : 25 % de la VAN espérée de 12,50 M€, environ 3,1 M€, avant effet de la fin de la redevance et des apports du port) ; décisions clés soumises à l'accord du port (budget, investissements, nouvel associé), avec un risque de blocage et des objectifs différents (emplois et trafic contre rentabilité : coûts d'agence) ; quai partagé avec d'autres industriels, peut-être concurrents ; brevets et équipe transférés hors de HOULMAREC Fondations ; sortie du port impossible avant dix ans, puis conditions à négocier | 0,5 |

**Coût actuariel après impôt (items 3.3-01 et 3.3-02, M€).** Le coût est le taux qui égalise le montant reçu net des frais (et de l'économie d'impôt sur ces frais à la date 0) et la valeur actuelle des décaissements après impôt.

| M€ | Obligations vertes | Prêt bancaire |
|---|---:|---:|
| Montant | 100,00 | 100,00 |
| Frais de mise en place | 1,20 | 0,40 |
| Flux 0 après impôt (montant − frais + 25 % des frais) | 99,10 | 99,70 |
| Année 1 | − 3,12 | − 23,30 (20,00 + 4,40 × 0,75) |
| Année 2 | − 3,12 | − 22,64 (20,00 + 3,52 × 0,75) |
| Année 3 | − 3,12 | − 21,98 (20,00 + 2,64 × 0,75) |
| Année 4 | − 3,12 | − 21,32 (20,00 + 1,76 × 0,75) |
| Année 5 | − 3,12 | − 20,66 (20,00 + 0,88 × 0,75) |
| Années 6 et 7 | − 3,12 ; − 103,12 | |
| VAN de l'emprunteur à 3 % / 3,50 % | − 1,6476 / + 1,4235 | − 1,1406 / + 0,2542 |
| **Coût après impôt (interpolation)** | **3,27 %** | **3,41 %** |
| Coût avant impôt (pour information, non exigé) | 4,36 % | 4,55 % |

Obligations vertes : charge annuelle de 4,10 (coupon) + 0,06 (frais de compte rendu) = 4,16 M€, soit 3,12 M€ après impôt ; 3 % + 0,5 % × 1,6476 / 3,0711 = **3,27 %**. Prêt : 3 % + 0,5 % × 1,1406 / 1,3948 = **3,41 %**. Les obligations vertes coûtent 0,14 point de moins après impôt.

**Autres caractéristiques (item 3.3-03).**

| Critère | Obligations vertes | Prêt bancaire |
|---|---|---|
| Coût après impôt | 3,27 % | 3,41 % |
| Remboursement | en une fois en 2034 : aucune charge de capital pendant 7 ans, mais 100,00 M€ à refinancer | 20,00 M€ par an de 2028 à 2032 : le capital pèse dès le démarrage de l'usine |
| Adéquation aux flux de l'usine | durée de 7 ans pour une usine de 10 ans ; intérêts de 3,12 M€ après impôt couverts même dans le scénario C (7,05 M€) | service de 23,30 M€ la première année, supérieur au flux central (20,55 M€) et au triple du flux du scénario C : le reste du groupe devrait payer |
| Contraintes | affectation des fonds, rapport annuel, revue externe | clause financière (dette financière nette / EBITDA ≤ 3,00) et nantissement des équipements |
| Prêteurs | une trentaine d'investisseurs, nouveaux pour le groupe | deux banques déjà partenaires, relation plus souple en cas de difficulté |

Les obligations vertes sont moins chères et mieux adaptées au profil d'une usine dont les flux montent en charge, au prix d'un risque de refinancement en 2034 et d'engagements de compte rendu. Le prêt pèse sur la trésorerie au moment où le risque d'attribution est le plus fort. Une recommandation en faveur des obligations, ou d'un financement mixte, est attendue ; le choix du prêt est accepté s'il est argumenté par la souplesse de la relation bancaire.

**Ce qui distingue les obligations vertes (items 3.3-04 et 3.3-05).** Une obligation verte est une obligation ordinaire (même rang, même remboursement) dont l'émetteur s'engage à **affecter** les fonds à un projet environnemental désigné, ici l'usine de fondations flottantes, et à en rendre compte : sélection du projet, suivi des fonds, rapport annuel sur leur affectation et sur les effets environnementaux, revue par un vérificateur externe. Elle se distingue d'un financement indexé sur la durabilité, dont les fonds sont libres et le coût varie avec des objectifs. Pour HOULMAREC :
- elle ouvre l'accès à des investisseurs orientés vers la transition énergétique, qui diversifient les prêteurs du groupe ;
- elle peut réduire un peu le coût : coupon de 4,10 % au lieu de 4,25 % pour une émission classique, soit 0,15 M€ par an avant impôt (0,1125 M€ après impôt), contre 0,06 M€ de frais annuels (0,045 M€ après impôt) et des frais de mise en place plus élevés que ceux d'un prêt ;
- elle envoie un signal coûteux, donc crédible, sur la stratégie du groupe (au sens de Spence, 1973), et impose une discipline de suivi ;
- elle crée des contraintes : fonds bloqués sur un projet, coûts de compte rendu pendant 7 ans, risque de réputation si l'usine servait à autre chose ou si les effets annoncés n'étaient pas atteints (écoblanchiment), le manquement devant être publié.

Réponse à M. KERGALEC : il a raison de dire que l'avantage de taux est faible, et que l'écart avec une obligation classique (le « greenium ») est instable. Il a tort d'y voir seulement de la communication : l'engagement est réel et contrôlé, et l'intérêt principal est l'accès à des investisseurs, le signal et la cohérence avec l'activité d'un groupe de l'éolien en mer.

**La société commune (items 3.3-06 et 3.3-07).** L'opération est une réorganisation : HOULMAREC filialiserait l'activité flottante en apportant son bureau d'études (apport partiel d'actif d'une branche) à une société dont le port deviendrait associé à 25 % en apportant le terrain et du numéraire. Ses motifs économiques et financiers :
- **partage du risque** d'attribution : le port supporterait 25 % d'une perte du scénario C ;
- **financement** : la société commune lève 80,00 M€ de capitaux propres, dont 20,00 M€ apportés par le port ; HOULMAREC n'engage plus que 55,00 M€ de trésorerie et ses moyens d'études, et le solde emprunté par la filiale se réduit ;
- **sécurisation du site** : le terrain en bord de quai devient un actif de la société commune, la redevance disparaît, la base industrielle est assurée pour la durée de vie de l'usine ;
- **organisation du groupe** : l'activité flottante, plus risquée, est isolée dans une filiale avec son propre financement, ce qui protège les activités existantes et permettrait d'accueillir un autre partenaire ;
- **signal** : le soutien d'un acteur public local peut peser auprès des développeurs et de l'État dans les appels d'offres ; pour le port, l'opération sert l'emploi, le trafic et l'ancrage de la filière.

Ses limites pour HOULMAREC :
- 25 % de la valeur créée reviendrait au port, soit un ordre de grandeur de 3,1 M€ sur la VAN espérée de 12,50 M€ (calcul approché, la fin de la redevance et les apports du port modifiant les flux) ;
- le port aurait un droit de blocage sur le budget, les investissements et l'entrée d'un nouvel associé : ses objectifs (emplois, trafic) ne sont pas ceux d'un actionnaire qui cherche la rentabilité, d'où des coûts d'agence (Jensen et Meckling, 1976) et un risque de décisions lentes ;
- le quai serait partagé avec d'autres industriels du port, peut-être des concurrents ;
- les brevets et l'équipe d'ingénieurs quitteraient HOULMAREC Fondations : le savoir-faire serait partagé avec un associé ;
- le port ne pourrait pas sortir avant dix ans ; ensuite, les conditions de sa sortie restent à négocier.

L'opération a du sens si HOULMAREC veut réduire son exposition au scénario C (question 3.2) ; elle suppose de négocier la gouvernance (domaines soumis à l'accord du port, règlement des blocages, conditions de sortie, usage du quai par des concurrents). Les parties prenantes locales (Freeman, 1984) y trouvent leur compte, mais HOULMAREC cède une part de la valeur en échange d'une part du risque.

**Réponses tolérées** : coûts de 3,3 % et 3,4 % selon les interpolations ; coûts avant impôt calculés en plus, sans bonification ; coût après impôt approché par le taux avant impôt × 0,75 (3,27 % et 3,41 %) si la méthode est écrite (0,25 point au plus sur chacun des items 3.3-01 et 3.3-02) ; frais annuels des obligations ignorés (coût de 3,22 %) si l'oubli n'empêche pas la comparaison (0,25 point au plus sur l'item 3.3-01) ; motifs présentés sous les rubriques « stratégiques » et « financiers » au lieu de la liste ci-dessus.

**Erreurs fréquentes**
- Comparer les taux nominaux (4,10 % et 4,40 %) sans les frais, l'impôt ni le profil de remboursement (`JUR-T04`).
- Confondre obligation verte (fonds affectés) et financement indexé sur des objectifs de durabilité, ou affirmer que le caractère vert garantit un taux plus bas.
- Développer le régime juridique de la société commune ou l'évaluation des apports : les conditions sont des faits d'énoncé ; la question porte sur les motifs et les limites (`JUR-T13`).

**Références** : F01 § 2 (actualisation, taux actuariel) [S] ; programme 7.2.a, guide p. 81-82 (comparaison des financements par le taux actuariel, coût net d'impôt, frais) [V] ; F08 § 5.1 et § 5.3 (obligations vertes : affectation des fonds, compte rendu, revue externe ; intérêt et coûts pour l'entreprise ; écart de rendement faible et instable) [S] ; programme 7.2.c, guide p. 82 (financements durables et verts) [V] ; programme 4.2.b, guide p. 69 (motifs économiques et financiers des réorganisations : apport partiel d'actif, organisation du groupe, effets sur la structure financière et la gouvernance) [V] ; F10 : Spence (1973), Jensen et Meckling (1976), Freeman (1984) [S].

---

### 3.4 Le placement des acomptes (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Intérêts en plaçant chaque tranche jusqu'à sa date : compte à terme **1 105 167 €** (164 694 + 230 750 + 709 722) ; titres de créances négociables **1 207 528 €** (181 500 + 252 938 + 773 090) ; fonds monétaire **962 194 €** (157 972 + 208 563 + 595 660) | 0,5 |
| 3.4-02 | Comparaison : titres + 245 334 € par rapport au fonds et + 102 361 € par rapport au compte à terme (taux moyens 2,95 %, 2,70 % et 2,35 %) ; en contrepartie, liquidité : fonds disponible chaque jour, titres revendus avec une décote, compte à terme dont la sortie anticipée fait perdre tous les intérêts ; risque : défaut de la banque (compte à terme), de chaque émetteur (titres, à diviser entre plusieurs émetteurs), légère variation de la part (fonds, diversifié) | 0,5 |
| 3.4-03 | Réponse à Mme QUÉVRAN : tout placer à 365 jours oblige à revendre 35 000 000 € avant l'échéance, avec une décote d'au moins 105 000 € (0,30 %) et le risque de ne pas trouver d'acheteur sur un marché étroit au moment du besoin ; le placement ne doit pas dépasser la date de consommation de chaque tranche, d'autant que l'échéancier peut avancer et que les acomptes sont dus aux chantiers des clients | 0,5 |
| 3.4-04 | Recommandation : adosser les placements à l'échéancier (titres de plusieurs émetteurs ou comptes à terme pour les tranches dont la date est sûre) et garder en fonds monétaire une réserve pour les tranches dont la date peut avancer (par exemple les 15 000 000 € de décembre) ; actions et obligations longues écartées pour un horizon de moins d'un an | 0,5 |

**Intérêts selon l'échéancier (item 3.4-01, €).** Intérêts = montant × taux × jours / 360.

| Tranche (consommation) | 20 000 000 (30/09/2027, 121 j) | 15 000 000 (31/12/2027, 213 j) | 25 000 000 (31/05/2028, 365 j) | **Total** | Taux moyen |
|---|---:|---:|---:|---:|---:|
| Compte à terme (2,45 / 2,60 / 2,80 %) | 164 694 | 230 750 | 709 722 | **1 105 167** | 2,70 % |
| Titres de créances négociables (2,70 / 2,85 / 3,05 %) | 181 500 | 252 938 | 773 090 | **1 207 528** | 2,95 % |
| Fonds monétaire (2,35 %, attendu) | 157 972 | 208 563 | 595 660 | **962 194** | 2,35 % |

Le taux moyen rapporte les intérêts à la somme des montants × jours / 360 (40 944 444 €) ; il n'est pas exigé.

**Rendement, liquidité, risque (item 3.4-02).** Les titres rapportent le plus (245 334 € de plus que le fonds, 102 361 € de plus que le compte à terme), parce qu'ils rémunèrent un risque de crédit et une liquidité plus faible. Le compte à terme rapporte moins, garantit le capital par la banque, mais immobilise la tranche : un retrait anticipé fait perdre tous ses intérêts. Le fonds monétaire rapporte le moins et son rendement n'est pas garanti, mais il est disponible chaque jour et diversifié entre de nombreux émetteurs.

Si la tranche de 15 000 000 € devait être consommée le 31 octobre 2027 au lieu du 31 décembre (152 jours de placement) : le compte à terme ne rapporterait rien sur cette tranche ; les titres devraient être revendus avec une décote d'environ 45 000 € ; le fonds aurait rapporté 148 833 € sans frais de sortie.

**Réponse à Mme QUÉVRAN et recommandation (items 3.4-03 et 3.4-04).** Le meilleur taux n'est pas le meilleur placement si la date de sortie ne correspond pas au besoin. Placer les 60 000 000 € à 365 jours obligerait à revendre 35 000 000 € avant l'échéance, sur un marché étroit, avec une décote d'au moins 105 000 € et sans certitude de trouver un acheteur au moment où les chantiers appellent les fonds. Les acomptes ne sont pas une trésorerie libre : ils financent des chantiers que le groupe doit livrer aux clients qui les ont versés, et leur placement doit d'abord protéger le capital et la liquidité.

Recommandation possible : placer en titres de créances négociables, répartis entre plusieurs émetteurs, les tranches dont la date est sûre et adossées à leur date (20 000 000 € à 121 jours, 25 000 000 € à 365 jours si l'échéance de mai 2028 est ferme), et garder en fonds monétaire la tranche dont la date peut avancer (15 000 000 €), voire une réserve sur les autres. Le compte à terme convient si le groupe préfère le seul risque de sa banque à celui de plusieurs émetteurs. Les actions et les obligations longues, dont la valeur peut baisser sur un horizon de quelques mois, ne conviennent pas à des fonds qui seront consommés dans l'année.

**Réponses tolérées** : intérêts arrondis au millier d'euros ; base Exact/365 si elle est écrite (0,25 point au plus sur l'item 3.4-01) ; recommandation tout en compte à terme ou tout en fonds si elle est justifiée par la liquidité et le risque.

**Erreurs fréquentes**
- Comparer les seuls taux sans tenir compte de l'échéancier de consommation, ni des pénalités de sortie (`JUR-T13`).
- Placer des acomptes à consommer dans l'année en actions ou en obligations longues pour leur rendement.
- Calculer les intérêts sur l'année entière pour toutes les tranches.

**Références** : F07 § 4.2 (supports de placement à court terme, horizon et couple rendement-risque) [S] ; programme 6.1.b, guide p. 77 (choix d'un placement cohérent avec l'horizon, le couple rendement-risque et les contraintes de trésorerie ; conditions des supports fournies) [V].

---

### 3.5 Le floor et les obligations à taux fixe (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Obligations : flux 420 000 € (années 1 à 3) et 12 420 000 € (année 4) ; **valeur 12 223 026 €** (1 018,59 € par obligation) ; **duration 3,80 ans** ; **sensibilité − 3,69** | 0,5 |
| 3.5-02 | Baisse d'un point : variation approchée + 3,69 % × 12 223 026 = **+ 451 385 €** ; valeur exacte à 2,00 % **12 685 391 €**, soit **+ 462 365 €** (+ 3,78 %) ; relation inverse : flux fixes actualisés à un taux plus bas ; l'écart vient de la courbure de la relation prix-taux | 0,5 |
| 3.5-03 | Floor, par scénario (1,50 % ; 2,65 % ; 3,20 %) : intérêts du dépôt **671 000 €**, **1 138 667 €**, **1 362 333 €** ; versement du floor **366 000 €**, 0, 0 ; prime **61 000 €** dans chaque scénario | 0,5 |
| 3.5-04 | Produit net **976 000 €**, **1 077 667 €**, **1 301 333 €** ; taux effectif **2,40 %**, **2,65 %**, **3,20 %** (contre 1,65 %, 2,80 % et 3,35 % sans floor) ; taux minimal garanti **2,40 %** (prix d'exercice + marge − prime) | 0,5 |
| 3.5-05 | Pourquoi le floor convient : il garantit un rendement minimal sur des fonds dus aux chantiers tout en gardant le bénéfice d'une hausse ; il coûte 61 000 € (0,15 point) dans tous les cas et ne rapporte davantage que sa prime que si l'Euribor passe sous 2,25 % ; un instrument ferme (vente d'un FRA, swap où HOULMAREC reçoit un taux fixe) fixerait le taux sans prime, mais en renonçant à la hausse | 0,5 |
| 3.5-06 | Réponses à Mme QUÉVRAN : (1) le coupon est fixe, mais la valeur ne l'est pas : par la sensibilité, une hausse d'un point la ferait baisser d'environ 451 000 € (valeur exacte à 4,00 % : 11 782 206 €, non exigée) ; (2) la couverture naturelle existe (baisse à 1,50 % : − 467 667 € d'intérêts du dépôt contre + 462 365 € de valeur des obligations), mais elle est imparfaite : gain latent, réalisé seulement en vendant les obligations, horizons différents (dépôt d'un an, obligations jusqu'en 2031), et vente qui priverait le groupe d'un coupon de 3,50 % ; décision argumentée sur le floor | 0,5 |

**Les obligations à taux fixe (items 3.5-01 et 3.5-02, €).** Coupon annuel : 12 000 000 × 3,50 % = 420 000 €.

| Année | 2028 | 2029 | 2030 | 2031 | Total |
|---|---:|---:|---:|---:|---:|
| t | 1 | 2 | 3 | 4 | |
| Flux | 420 000 | 420 000 | 420 000 | 12 420 000 | |
| Flux actualisé à 3,00 % | 407 767 | 395 890 | 384 359 | 11 035 009 | **12 223 026** |
| t × flux actualisé | 407 767 | 791 781 | 1 153 078 | 44 140 037 | 46 492 663 |

Valeur **12 223 026 €** (supérieure au nominal : le coupon de 3,50 % dépasse le taux du marché) ; duration = 46 492 663 / 12 223 026 = **3,80 ans** ; sensibilité = − 3,8037 / 1,03 = **− 3,69**. Baisse d'un point : approximation + 3,69 % × 12 223 026 = **+ 451 385 €** ; valeur exacte à 2,00 % : **12 685 391 €**, soit **+ 462 365 €** (+ 3,78 %). La valeur d'un titre à taux fixe est la somme de flux fixes actualisés au taux du marché : quand le taux baisse, ces flux valent plus. L'écart de 10 980 € avec l'approximation vient de la courbure de la relation prix-taux, que la sensibilité, linéaire, ignore.

**Le floor (items 3.5-03 et 3.5-04, €).** Fraction d'année : 366 / 360. Prime : 40 000 000 × 0,15 % × 366 / 360 = 61 000 €, due dans tous les scénarios.

| € | Euribor 1,50 % | Euribor 2,65 % | Euribor 3,20 % |
|---|---:|---:|---:|
| Intérêts du dépôt (Euribor + marge de 15 points de base) | 671 000 | 1 138 667 | 1 362 333 |
| Versement du floor (2,40 % − Euribor, si positif) | 366 000 | 0 | 0 |
| Prime | − 61 000 | − 61 000 | − 61 000 |
| **Produit net** | **976 000** | **1 077 667** | **1 301 333** |
| **Taux effectif** | **2,40 %** | **2,65 %** | **3,20 %** |
| Taux sans floor | 1,65 % | 2,80 % | 3,35 % |

Le floor garantit un rendement minimal de **2,40 %** (prix d'exercice 2,40 % + marge 0,15 point − prime 0,15 point) et laisse le placement profiter d'une hausse, diminuée du coût de la prime.

**Lecture et réponses (items 3.5-05 et 3.5-06).** Le floor est une assurance : HOULMAREC paie 61 000 € pour que le rendement des 40 000 000 € ne descende pas sous 2,40 % ; le versement ne dépasse la prime que si l'Euribor passe sous 2,25 %. Cette protection convient à des acomptes dont le rendement finance une partie des chantiers et dont la direction craint la baisse. Une couverture ferme (vente d'un FRA, ou swap où HOULMAREC recevrait un taux fixe contre l'Euribor) fixerait le rendement sans prime, mais HOULMAREC renoncerait à la hausse ; le floor coûte plus quand les taux montent, mais garde l'avantage de la hausse.

Mme QUÉVRAN se trompe deux fois, partiellement :
- le coupon est fixe, mais la **valeur** des obligations varie en sens inverse des taux : par la sensibilité, une hausse d'un point la ferait baisser d'environ 451 000 € (la valeur exacte à 4,00 %, 11 782 206 €, soit − 440 820 €, n'est pas exigée) ; le risque ne disparaît que si elles sont gardées jusqu'en 2031 ;
- la **couverture naturelle** existe : dans le scénario de baisse à 1,50 %, le dépôt rapporterait 467 667 € de moins qu'avec un Euribor de 2,65 %, et les obligations gagneraient 462 365 € de valeur si le taux de marché baissait d'un point. Mais le gain est latent : pour le toucher, il faudrait vendre les obligations, et donc renoncer à leur coupon de 3,50 % pour réinvestir à un taux plus bas. Les horizons diffèrent aussi (un an pour le dépôt, quatre ans pour les obligations), et rien ne garantit que les taux longs baissent autant que l'Euribor.

Le floor reste donc utile si HOULMAREC veut un rendement garanti sur les acomptes sans vendre ses obligations. Si la direction considère les deux placements comme un tout et accepte un rendement variable, elle peut s'en passer et économiser 61 000 €.

**Réponses tolérées** : duration de 3,8 ans et sensibilité de − 3,7 ; variation approchée calculée avec la sensibilité arrondie (+ 451 030 €) ; intérêts et versements trimestriels présentés séparément (un quart des montants annuels environ) si les totaux concordent ; taux effectif calculé sur 365 jours si la convention est écrite.

**Erreurs fréquentes**
- Confondre floor et cap : le floor protège un placeur contre la baisse, le cap un emprunteur contre la hausse (`JUR-T12`).
- Oublier la prime dans les scénarios où le floor n'est pas exercé, ou oublier la marge du dépôt.
- Conclure qu'une obligation à taux fixe ne comporte aucun risque, ou qu'une baisse des taux réduit sa valeur (`JUR-T14`).

**Références** : F07 § 2.1 (relation inverse, duration, sensibilité) et § 2.3 (floor, prime donnée) [S] ; F07 § 2.4 (choix d'une couverture : coût, protection, souplesse, risque résiduel) [S] ; programme 6.2.a et 6.2.b, guide p. 78 (relation inverse valeur-taux ; résultat d'un cap, d'un floor ou d'un collar, prime donnée) [V].

---

### 3.6 La houle et l'acier (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Houle, par scénario (30 ; 44 ; 65 jours) : coût des jours d'arrêt **0**, **1 620 000 €**, **5 400 000 €** ; indemnité **0**, **1 350 000 €**, **3 000 000 €** (plafond) ; résultat net sans l'instrument **0**, **− 1 620 000 €**, **− 5 400 000 €** ; avec l'instrument **− 450 000 €**, **− 720 000 €**, **− 2 850 000 €** | 0,5 |
| 3.6-02 | Limites de l'instrument : couverture partielle (150 000 € pour un coût de 180 000 € par jour) ; plafond atteint à 55 jours ; prime perdue dans une saison calme et rentabilisée seulement au-delà de 38 jours ; risque de base (bouée de référence différente des sites, arrêts dus à d'autres causes que la houle) ; risque de contrepartie sur le réassureur | 0,5 |
| 3.6-03 | Acier, par scénario (760 ; 880 ; 1 040 €) : coût sans couverture **10,64**, **12,32**, **14,56 M€** ; avec l'achat à terme **12,39 M€** dans tous les cas ; gain **− 1,75**, **− 0,07**, **+ 2,17 M€** (coût d'opportunité de 1,75 M€ si le prix baisse) ; la marge sur l'acier par rapport au prix du contrat (900 €), garantie à 0,21 M€, est appréciée sans être exigée | 0,5 |
| 3.6-04 | Limites de l'achat à terme : engagement ferme qui renonce à une baisse du prix ; quantité et date fixées, à prendre même si le chantier glisse (stock et financement) ; qualité des tôles et délai de livraison à vérifier ; risque de défaut du négociant si le prix s'envole ; autres solutions : clause d'indexation du prix du contrat sur l'acier, achat d'une option (prime), contrat d'approvisionnement avec une aciérie | 0,5 |
| 3.6-05 | Place dans la gestion des risques : la houle est un risque physique lié au climat (risque de volume, couvert par un dérivé climatique ou une assurance), l'acier un risque de prix lié à la raréfaction des ressources et à la transition des aciéries (couvert par un dérivé sur matière) ; ces instruments transfèrent les conséquences financières, ils ne réduisent pas le risque : adaptation des navires, des plannings et des franchises météo, clauses des contrats, sobriété en acier ; articulation avec la performance durable et l'information sur les risques climatiques | 0,5 |

**La houle (items 3.6-01 et 3.6-02, €).** Coût = 180 000 × max (0 ; jours − 35) ; indemnité = min (3 000 000 ; 150 000 × max (0 ; indice − 35)).

| € | 30 jours | 44 jours | 65 jours |
|---|---:|---:|---:|
| Jours au-delà de la franchise | 0 | 9 | 30 |
| Coût des jours d'arrêt | 0 | 1 620 000 | 5 400 000 |
| **Résultat sans l'instrument** | **0** | **− 1 620 000** | **− 5 400 000** |
| Indemnité | 0 | 1 350 000 | 3 000 000 (plafond) |
| Prime | − 450 000 | − 450 000 | − 450 000 |
| Résultat de l'instrument | − 450 000 | + 900 000 | + 2 550 000 |
| **Résultat avec l'instrument** | **− 450 000** | **− 720 000** | **− 2 850 000** |

L'instrument réduit fortement la perte d'une saison agitée, mais :
- il ne couvre que 150 000 € des 180 000 € de chaque jour d'arrêt ;
- le plafond est atteint à 55 jours : au-delà, toute la perte reste à HOULMAREC Marine (à 65 jours, 10 jours ne sont pas couverts du tout) ;
- la prime de 450 000 € est perdue dans une saison calme ; l'indemnité ne dépasse la prime qu'au-delà de 38 jours ;
- l'indice est mesuré à une bouée de référence : les chantiers peuvent être arrêtés quand la bouée ne l'est pas, ou l'inverse, et le vent ou la visibilité arrêtent aussi les navires (risque de base) ;
- le réassureur doit pouvoir payer après une saison qui frapperait tous les chantiers de la région (risque de contrepartie).

Le plafond laisse à HOULMAREC Marine les saisons les plus graves, que la direction a pourtant envisagées (65 jours) : la protection ne remplace pas une marge de sécurité dans les plannings et dans la trésorerie.

**L'acier (items 3.6-03 et 3.6-04, M€).**

| M€ | 760 € la tonne | 880 € la tonne | 1 040 € la tonne |
|---|---:|---:|---:|
| Coût sans couverture (14 000 t au comptant) | 10,64 | 12,32 | 14,56 |
| Coût avec l'achat à terme (14 000 × 885 €) | 12,39 | 12,39 | 12,39 |
| **Gain de la couverture (+) ou coût d'opportunité (−)** | **− 1,75** | **− 0,07** | **+ 2,17** |
| Marge sur l'acier par rapport au prix du contrat (14 000 × 900 € = 12,60), sans couverture | + 1,96 | + 0,28 | − 1,96 |
| Même marge avec l'achat à terme | + 0,21 | + 0,21 | + 0,21 |

L'achat à terme fixe le coût de l'acier à 885 € la tonne, sous le prix de 900 € retenu dans le contrat client : la marge sur l'acier est garantie à 0,21 M€, quel que soit le marché. C'est cohérent avec un contrat à prix ferme : sans couverture, une hausse à 1 040 € ferait perdre 1,96 M€. L'engagement est ferme : si le prix tombe à 760 €, HOULMAREC paie 1,75 M€ de plus que le marché. Les quantités et la date sont figées : si le chantier glisse, l'acier devra être reçu, stocké et financé. Le négociant pourrait faire défaut si le prix s'envolait. Une clause d'indexation du prix client sur l'acier, ou un contrat d'approvisionnement avec une aciérie, sont d'autres réponses.

**Place dans la gestion des risques (item 3.6-05).** Les deux instruments couvrent des risques différents : la houle est un **risque physique** lié au climat, qui touche le **volume** de travail possible ; l'acier est un **risque de prix**, nourri par la demande, la **raréfaction des ressources** de qualité et le coût de la décarbonation des aciéries (risque de transition). Les dérivés transfèrent la conséquence financière à un réassureur ou à un négociant, contre une prime ou contre le renoncement à une baisse ; ils ne réduisent pas le risque lui-même. Une politique de gestion des risques les combine avec l'assurance, l'adaptation (navires capables de travailler par houle plus forte, franchises météo négociées dans les contrats, plannings), la répartition des risques dans les contrats (indexation) et la sobriété en matières. Elle relève aussi de la performance durable : le groupe gagne à décrire ses risques climatiques et ses mesures d'adaptation dans l'information qu'il donne à ses investisseurs, notamment à ceux des obligations vertes (question 3.3).

**Réponses tolérées** : résultats présentés en coût net positif au lieu de résultats négatifs ; acier en euros (10 640 000 €…) ; marge sur l'acier par rapport au prix du contrat non calculée (elle n'est pas exigée) ; seuil de rentabilité de l'instrument non calculé si la prime perdue en saison calme est commentée.

**Erreurs fréquentes**
- Oublier le plafond de l'indemnité ou la prime dans les scénarios où l'instrument est exercé (`JUR-T04`).
- Présenter l'achat à terme comme un gain dans tous les cas, ou oublier le coût d'opportunité en cas de baisse.
- Confondre couverture du volume (indice de houle) et couverture du prix (acier), ou valoriser l'option : la prime est donnée.

**Références** : F07 § 5 (risques physiques et de transition, dérivés climatiques, risque de base, dérivés sur matières premières) [S] ; programme 6.4.a, guide p. 80 (assurance, dérivés climatiques, couverture des matières premières ; résultat d'une couverture à terme ou optionnelle, prime donnée ; articulation avec la performance durable) [V].

---

### 3.7 L'affrètement en couronnes norvégiennes (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.7-01 | Position (k NOK) : **− 36 000** au 30/09/2027 ; **− 42 000** au 31/12/2027 (6 000 restitués − 48 000 payés) ; **− 78 000** au total ; position **courte** et ouverte : risque de **hausse de la couronne** ; contre-valeur au comptant **− 3 158 k€**, **− 3 684 k€**, **− 6 842 k€** | 0,5 |
| 3.7-02 | Hausse de 5 % de la couronne : cours 11,4000 / 1,05 = **10,8571** ; effet **− 342 k€** (78 000 / 10,8571 − 78 000 / 11,4000) ; la restitution du dépôt compense une partie du paiement du 31 décembre : seuls 42 000 000 NOK nets sont à couvrir à cette date | 0,5 |
| 3.7-03 | Cours à terme : **11,4607** (129 jours, **607 points**) et **11,5034** (221 jours, **1 034 points**) ; coût couvert **3 141 169 €** et **3 651 094 €**, soit **6 792 263 €**, contre 6 842 105 € au comptant du jour (− 49 842 €) | 0,5 |
| 3.7-04 | Déport : le taux de la couronne (4,00 %) dépasse celui de l'euro (2,50 %) ; sinon un arbitrage sans risque (emprunter en euros, placer en couronnes, revendre à terme) rapporterait la différence ; la couronne vaut donc moins à terme qu'au comptant (plus de couronnes pour un euro) : la couronne est en déport, l'euro en report ; pour HOULMAREC Marine, qui achète des couronnes, le terme coûte moins d'euros que le comptant du jour, mais c'est le différentiel de taux, pas une prévision ; l'achat à terme est ferme et renonce à une baisse de la couronne | 0,5 |

**Position de change (items 3.7-01 et 3.7-02, k NOK et k€).**

| | 30/09/2027 | 31/12/2027 | Total |
|---|---:|---:|---:|
| Encaissements (restitution du dépôt) | 0 | 6 000 | 6 000 |
| Décaissements (affrètement) | 36 000 | 48 000 | 84 000 |
| **Position** | **− 36 000** | **− 42 000** | **− 78 000** |
| Contre-valeur au comptant de 11,4000 (k€) | − 3 158 | − 3 684 | **− 6 842** |

HOULMAREC Marine doit plus de couronnes qu'elle n'en recevra : sa position est **courte** et ouverte. Elle craint une **hausse** de la couronne, qui renchérirait le coût de l'affrètement en euros. Une hausse de 5 % porterait le cours à 11,4000 / 1,05 = **10,8571** et le coût à 7 184 k€, soit **342 k€** de plus. Le dépôt de 6 000 000 NOK restitué le 31 décembre se compense avec le paiement du même jour : il suffit de couvrir 42 000 000 NOK à cette date.

**Cours à terme et coût couvert (item 3.7-03).** F = 11,4000 × (1 + 4,00 % × j / 360) / (1 + 2,50 % × j / 360).

| | 30/09/2027 (129 jours) | 31/12/2027 (221 jours) | Total |
|---|---:|---:|---:|
| Couronnes à acheter | 36 000 000 | 42 000 000 | 78 000 000 |
| Cours à terme | 11,4000 × 1,014333 / 1,008958 = **11,4607** | 11,4000 × 1,024556 / 1,015347 = **11,5034** | |
| Points de terme | **+ 607** | **+ 1 034** | |
| **Coût en euros couvert** | **3 141 169** | **3 651 094** | **6 792 263** |
| Au cours au comptant du jour (pour comparaison) | 3 157 895 | 3 684 211 | 6 842 105 |

**Report et déport (item 3.7-04).** Le cours à terme découle de la parité des taux d'intérêt. Si le cours à terme était égal au comptant, un trésorier pourrait emprunter des euros à 2,50 %, les convertir en couronnes, les placer à 4,00 % et revendre à terme les couronnes obtenues : il gagnerait la différence de taux sans risque. L'arbitrage fait donc monter le cours à terme : à terme, un euro vaut plus de couronnes (11,5034 contre 11,4000), l'euro est en **report** et la couronne en **déport**. Pour HOULMAREC Marine, qui achète des couronnes, le déport est favorable : l'affrètement couvert coûte 49 842 € de moins qu'au comptant du jour. Ce n'est pas un gain de change ni une prévision de baisse de la couronne : HOULMAREC renonce aux intérêts plus élevés qu'elle aurait obtenus en achetant les couronnes tout de suite pour les placer à 4,00 %. L'achat à terme est ferme : si la couronne baissait (cours de 12,00, par exemple), HOULMAREC Marine paierait quand même le cours à terme.

**Réponses tolérées** : positions en NOK ou en millions de NOK ; contre-valeurs en euros ; cours à terme non arrondis (coût de 3 141 161 € et 3 651 098 €) ; effet de la hausse calculé avec le cours × 0,95 (10,8300, − 360 k€) si la convention est écrite (0,25 point au plus sur l'item 3.7-02) ; couverture des 48 000 000 NOK bruts au 31 décembre, si le candidat explique qu'il revendra au comptant les 6 000 000 NOK restitués (0,25 point au plus sur l'item 3.7-02).

**Erreurs fréquentes**
- Dire la position longue parce que l'entreprise « détient » un contrat, ou se tromper de sens du risque : l'importateur craint la hausse de la devise (`JUR-T12`).
- Lire la cotation à l'envers : au certain, une hausse du cours est une baisse de la couronne.
- Présenter le déport comme une anticipation de baisse de la couronne ou comme un gain sans contrepartie.

**Références** : F07 § 3.1 (position de change longue ou courte, ouverte ou fermée, cotation) et § 3.3 (cours à terme par la parité des taux, report et déport) [S] ; programme 6.3.a et 6.3.b, guide p. 78-79 (position de change ; comptant et terme, report et déport, parité des taux ; flux, cours et taux fournis) [V].
