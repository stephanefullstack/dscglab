# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 169 — Dossier 1 (16 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières, F04 diagnostic financier consolidé, F05 ingénierie financière, F06 marchés et finance comportementale, F08 gouvernance et ESG, F09 éthique, conformité et cybersécurité, F10 auteurs et théories, F99 liste noire, fiche commune CSRD et ESRS, fiche commune Sapin II, LCB-FT et MiCA (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (équilibre des bilans, des bilans économiques, des comptes de résultat, du chiffre d'affaires par gamme, des dotations, des capitaux propres, des flux de trésorerie, des immobilisations, des frais de développement, de la provision pour retraites, du BFR, des dettes financières et locatives, de l'actionnariat, des coûts de l'incident ; rentabilités, coût net de l'endettement, effet de levier, rapports de la dette à l'EBITDA et aux capitaux propres, marges d'EBITDA, rotation, BFR en jours, endettement élargi, émissions rapportées au chiffre d'affaires et par tondeuse, taux de fréquence, dette rapportée à l'EBITDA après dividende ; notation intrinsèque et notation avec soutien ; chiffrage de l'incident et de l'assurance cyber ; rentabilité espérée de l'action ; VAN, TRI, indice de profitabilité et délai de récupération actualisé des deux variantes et de l'investissement différentiel ; VAN des trois états, espérance, écart-type, coefficient de variation et probabilité d'une VAN négative ; valeur de l'arrêt progressif plutôt que de la cession ; barème, liste noire, hors-programme ; variations, marges par gamme, notes IFRS, surcoûts des opérations avec HALDRACHT, indicateurs de durabilité, coût de la marge bancaire, commissions de l'ancien distributeur, dividende et gamme thermique vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple une DFN erronée reprise dans les capitaux engagés de la question 1.3, dans la notation de la question 1.5 ou dans la question 1.8, une VAN erronée de la question 1.10 reprise dans la question 1.11).

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Activité, marges par gamme, BFR, investissements et structure financière face aux références | `1.a` Réaliser une analyse financière des comptes consolidés | 2 |
| 1.2 Notes IFRS : frais de développement activés et engagements de retraite | `1.b` Interpréter les états financiers des groupes en normes comptables internationales (IFRS) | 2 |
| 1.3 Capitaux engagés, rentabilités et effet de levier | `1.c` Apprécier la performance opérationnelle et financière d'un groupe | 1,5 |
| 1.4 Modèle d'affaires, gouvernance et minoritaires, état de durabilité | `2.1.a` Identifier les éléments extra-financiers pour le diagnostic, dans la lignée du modèle d'affaires de l'entreprise (1 pt) ; `2.1.b` Interpréter le reporting RSE et de durabilité (1 pt) | 2 |
| 1.5 Notation de la banque et soutien de HALDRACHT | `2.1.c` Utiliser les outils de notation financière et extra-financière | 1 |
| 1.6 Le rançongiciel d'avril 2026 et l'assurance cyber | `2.2.e` Sensibiliser au risque d'attaque cyber et de récupération des flux financiers internationaux | 1 |
| 1.7 La demande de l'autorité étrangère et la loi de blocage | `2.2.d` Sensibiliser au risque de corruption et de fraude interne et externe | 1 |
| 1.8 Dividende demandé par l'actionnaire de contrôle | `4.1.a` Déchiffrer la politique de dividende et les signaux associés | 1 |
| 1.9 Rentabilité espérée de l'action pour le fonds de valeurs moyennes | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier | 1 |
| 1.10 Atelier de reconditionnement : deux variantes exclusives | `7.1.a` Évaluer et classer des projets en milieu certain | 1,5 |
| 1.11 Trois états du volume de reprises | `7.1.b` Évaluer et classer des projets en milieu incertain | 1 |
| 1.12 Cession ou arrêt progressif de la gamme thermique grand public | `7.1.c` Déterminer la création de valeur à travers la décision d'investissement ou de désinvestissement | 1 |
| **Total** | | **16** |

Part du calcul : environ 7 points (1.1-01, 1.1-02, 1.2-01, 1.2-02, 1.3-01, 1.3-02, 1.4-02 pour partie, 1.4-03, 1.5-01, 1.6-01, 1.7-01 pour partie, 1.8-01, 1.9-01, 1.10-01, 1.10-02, 1.11-01, 1.12-01). Part de l'analyse : environ 9 points. Les questions 1.4 à 1.12 se traitent sans les calculs des questions 1.1 à 1.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 1.1 Activité, marges par gamme, BFR, investissements et structure financière face aux références (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.1-01 | Chiffre d'affaires − 6,92 % puis + 4,73 % ; thermique − 17,34 % puis − 7,34 % ; batterie et robots + 17,40 % puis + 24,55 % ; part de la batterie 30,00 %, 37,84 %, 45,00 % ; taux de marge sur coûts variables : thermique 35,94 %, 35,33 %, 36,01 %, batterie 28,30 %, 29,46 %, 32,26 % ; marge d'EBITDA 13,08 %, 10,07 %, 12,00 % ; marge opérationnelle 10,06 %, 6,55 %, 8,00 % ; EBITDA courant de 2026 37,70, soit 12,16 % | 0,5 |
| 1.1-02 | BFR 66,80, 76,80, 75,00, soit 75,62, 93,41, 87,10 jours ; stocks 95,09, 116,76, 106,84 jours ; clients 63,40, 60,81, 67,35 jours ; flux disponible 20,35, 1,75, 19,70 ; intensité des investissements 3,77 %, 4,39 %, 4,61 % ; DFN 50,68, 61,16, 50,00 ; DFN / EBITDA 1,22, 2,05, 1,34 ; DFN / capitaux propres 0,31, 0,36, 0,28 | 0,5 |
| 1.1-03 | Analyse : recul de 2025 par le climat, reprise de 2026 freinée par l'incident ; glissement du thermique vers la batterie, encore moins margée mais en progrès ; charges fixes en hausse ; marge sous la référence, au niveau de la référence hors incident ; BFR lourd (stocks, créances des enseignes) et saisonnier ; investissements modestes avant le programme ; structure saine au 31 décembre mais mesurée au point bas de l'endettement ; conclusion hiérarchisée | 1 |

**Activité, marges par gamme et marges (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Variation du chiffre d'affaires** | | 296 / 318 − 1 = **− 6,92 %** | 310 / 296 − 1 = **+ 4,73 %** | + 5,00 % |
| **Variation de la gamme thermique** | | 184 / 222,60 − 1 = **− 17,34 %** | 170,50 / 184 − 1 = **− 7,34 %** | |
| **Variation de la gamme sur batterie et robots** | | 112 / 95,40 − 1 = **+ 17,40 %** | 139,50 / 112 − 1 = **+ 24,55 %** | |
| **Part de la batterie et des robots** | 95,40 / 318 = **30,00 %** | 112 / 296 = **37,84 %** | 139,50 / 310 = **45,00 %** | 50,00 % |
| **Taux de marge sur coûts variables : thermique** | 80 / 222,60 = **35,94 %** | 65 / 184 = **35,33 %** | 61,40 / 170,50 = **36,01 %** | |
| **Taux de marge sur coûts variables : batterie et robots** | 27 / 95,40 = **28,30 %** | 33 / 112 = **29,46 %** | 45 / 139,50 = **32,26 %** | |
| Marge sur coûts variables totale − EBITDA = charges fixes | 107,00 − 41,60 = 65,40 | 98,00 − 29,80 = 68,20 | 106,40 − 37,20 = 69,20 | |
| **Marge d'EBITDA** | 41,60 / 318 = **13,08 %** | 29,80 / 296 = **10,07 %** | 37,20 / 310 = **12,00 %** | 12,50 % |
| **Marge opérationnelle** | 32 / 318 = **10,06 %** | 19,40 / 296 = **6,55 %** | 24,80 / 310 = **8,00 %** | 8,50 % |

**EBITDA courant de 2026** = 37,20 + 3,00 (coûts de l'incident comptabilisés) − 2,50 (indemnité comptabilisée) = **37,70 M€**, soit **12,16 %** du chiffre d'affaires. L'indemnité figure au bilan du 31/12/2026 (autres créances) ; son calcul est demandé à la question 1.6.

**BFR, flux, investissements et endettement (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| BFR = stocks + clients + autres créances − fournisseurs − autres dettes − provisions pour retraites | 148,00 − 81,20 = **66,80** | 154,00 − 77,20 = **76,80** | 160,00 − 85,00 = **75,00** | |
| **BFR en jours** | 66,80 / 318 × 360 = **75,62** | 76,80 / 296 × 360 = **93,41** | 75 / 310 × 360 = **87,10** | 75 |
| **Stocks en jours** | 84 / 318 × 360 = **95,09** | 96 / 296 × 360 = **116,76** | 92 / 310 × 360 = **106,84** | 95 |
| **Clients en jours** | 56 / 318 × 360 = **63,40** | 50 / 296 × 360 = **60,81** | 58 / 310 × 360 = **67,35** | |
| **Flux de trésorerie disponible** | 32,35 − 12,00 = **20,35** | 14,75 − 13,00 = **1,75** | 34,00 − 14,30 = **19,70** | |
| **Intensité des investissements** | 12 / 318 = **3,77 %** | 13 / 296 = **4,39 %** | 14,30 / 310 = **4,61 %** | |
| **DFN** | 74,68 − 24 = **50,68** | 79,16 − 18 = **61,16** | 70 − 20 = **50,00** | |
| **DFN / EBITDA** | 50,68 / 41,60 = **1,22** | 61,16 / 29,80 = **2,05** | 50 / 37,20 = **1,34** | 1,50 |
| **DFN / capitaux propres** | 50,68 / 164,62 = **0,31** | 61,16 / 167,74 = **0,36** | 50 / 180 = **0,28** | |

**Analyse (1 pt).**
- **L'activité** : le chiffre d'affaires recule de 6,92 % en 2025 (printemps sec) et ne se redresse que de 4,73 % en 2026, un peu moins que la branche (+ 5,00 %), alors que l'arrêt de l'usine en avril a fait perdre 7,20 M€ de ventes (question 1.6) : sans l'incident, la croissance aurait été de 7,16 % (317,20 / 296 − 1). Derrière le total, deux mouvements opposés : la gamme thermique recule chaque année (− 17,34 % puis − 7,34 %) et la gamme sur batterie et robots progresse vite (+ 17,40 % puis + 24,55 %) ; sa part passe de 30 % à 45 %, encore sous la référence (50 %) : la transition est engagée mais PELOUVANE reste plus thermique que ses concurrents.
- **La rentabilité et le mix** : la batterie est moins margée que le thermique (32,26 % contre 36,01 % de marge sur coûts variables en 2026 : cellules achetées en Asie, robots sous-traités), mais son taux progresse de 4 points en deux ans (effet de volume et de prix). Le glissement du mix pèse donc sur la marge, pendant que les charges fixes augmentent (65,40 → 69,20 M€ : bureau d'études, usine, frais de l'incident). La marge d'EBITDA retrouve 12,00 % en 2026, sous la référence (12,50 %) ; hors incident comptabilisé, 12,16 % ; la marge opérationnelle (8,00 %) reste sous la référence (8,50 %). Le niveau de 2024 (13,08 %) n'est pas retrouvé.
- **Le BFR** : il est lourd et sa mesure au 31 décembre est trompeuse dans les deux sens. Les stocks d'avant-saison (106,84 jours contre 95 pour la branche, soit environ 10 M€ de plus : 92 − 95 / 360 × 310) et les créances des grandes surfaces (67,35 jours, en hausse) en font l'essentiel ; 2025 montre la fragilité du modèle : un printemps sec laisse des invendus (116,76 jours de stocks) et le BFR absorbe 11 M€ de trésorerie. En 2026, la baisse des stocks libère 2 M€, mais les créances clients augmentent (58 contre 50, soit 67,35 jours), de même que les autres créances, qui comprennent l'indemnité d'assurance non encaissée (2,50).
- **Les investissements et les flux** : l'intensité des investissements reste modeste (4 à 5 % du chiffre d'affaires, un peu plus que les dotations), dont près de la moitié en frais de développement en 2026 (7,00 sur 14,30), contre un tiers en 2024 (question 1.2) ; le groupe investit surtout dans la batterie, avant le programme de 40 M€ de 2027-2028. Le flux disponible, effondré en 2025 (1,75 M€), remonte à 19,70 M€ en 2026 grâce à l'EBITDA et aux stocks ; il couvre les intérêts, les loyers et le dividende de 2026 (5,04 M€), et a permis de réduire la dette.
- **La structure financière** : la DFN revient à 50 M€ (1,34 fois l'EBITDA, sous la référence de 1,50 ; 0,28 fois les capitaux propres) après un pic de 2,05 fois en 2025. Mais elle est mesurée au 31 décembre, point bas de l'endettement : elle culmine à la fin de l'hiver à environ deux fois ce niveau (environ 100 M€), quand les stocks sont au plus haut, soit près de 2,7 fois l'EBITDA.
- **Conclusion** : un groupe solide, redevenu rentable en 2026 et peu endetté en fin d'année, dont les faiblesses sont une marge sous la branche, un mix qui se déplace vers une gamme encore moins margée, un BFR lourd et très sensible au climat, et un endettement saisonnier élevé ; priorités : marge de la batterie, réduction des stocks, pilotage de la dette de fin d'hiver avant le programme d'investissement.

**Réponses tolérées** : jours calculés sur 365 jours si la convention est annoncée ; DFN / capitaux propres en % (30,79 %, 36,46 %, 27,78 %) ; provisions pour retraites exclues du BFR et ajoutées à la DFN, si le choix est justifié et appliqué de façon cohérente aux trois exercices (c'est l'objet de la question 1.2) ; EBITDA courant calculé sans ajouter l'indemnité (37,20 + 3,00 = 40,20), si le candidat explique que l'indemnité compense une marge perdue qui n'est pas dans les comptes : la lecture est défendable, à condition de ne pas retenir en plus la marge perdue.

**Erreurs fréquentes**
- Juger la structure financière sur la seule DFN du 31 décembre sans voir la saisonnalité.
- Conclure que la batterie « améliore la marge » sans calculer les taux par gamme.
- `JUR-T07` — calculs dispersés au lieu d'un tableau ; `JUR-T13` — analyse générale sans les chiffres du groupe.

Références : programme l. 465-473 et guide p. 57 (démarche du diagnostic : activité, rentabilité, structure financière et flux, comptes consolidés fournis, périmètre constant), d'après `programme/perimetre_ue2.yaml` ; F04 § 2, § 4, § 5 et § 6.

---

### 1.2 Notes IFRS : frais de développement activés et engagements de retraite (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.2-01 | Taux d'activation 44,44 %, 52,38 %, 56,00 % ; si tout était en charges : EBITDA 37,60, 24,30, 30,20 (11,82 %, 8,21 %, 9,74 %) ; résultat opérationnel 30,00, 16,60, 22,40 ; effet sur le résultat net − 1,50, − 2,10, − 1,80 | 0,5 |
| 1.2-02 | Endettement élargi 57,88, 69,36, 58,00 ; rapport à l'EBITDA 1,39, 2,33, 1,56 ; résultat global 22,00, 12,00, 17,30 | 0,5 |
| 1.2-03 | Ce que changent les notes : EBITDA flatté par une activation croissante, qualité du résultat, dépréciation d'un projet, risque technologique et dépendance aux projets en cours ; engagement de retraite = dette non financière, ratios d'endettement plus élevés et plus proches de la référence, coût financier ; écarts actuariels hors résultat, résultat global plus volatil que le résultat net ; conséquences pour le diagnostic et la comparaison aux références | 1 |

**Frais de développement (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Taux d'activation** | 4 / 9 = **44,44 %** | 5,50 / 10,50 = **52,38 %** | 7 / 12,50 = **56,00 %** |
| **EBITDA si toutes les dépenses étaient en charges** | 41,60 − 4 = **37,60** | 29,80 − 5,50 = **24,30** | 37,20 − 7 = **30,20** |
| **Marge d'EBITDA correspondante** | **11,82 %** | **8,21 %** | **9,74 %** |
| **Résultat opérationnel correspondant** | 32 − 4 + 2 = **30,00** | 19,40 − 5,50 + 2,70 = **16,60** | 24,80 − 7 + 3,40 + 1,20 = **22,40** |
| Effet sur le résultat opérationnel | − 2,00 | − 2,80 | − 2,40 |
| **Effet sur le résultat net** (× 0,75) | **− 1,50** | **− 2,10** | **− 1,80** |

**Engagements de retraite et résultat global (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Endettement élargi** = DFN + provision pour retraites | 50,68 + 7,20 = **57,88** | 61,16 + 8,20 = **69,36** | 50 + 8 = **58,00** |
| **Endettement élargi / EBITDA** | **1,39** | **2,33** | 58 / 37,20 = **1,56** |
| **Résultat global** = résultat net − pertes actuarielles (+ gains) | 22,20 − 0,20 = **22,00** | 12,60 − 0,60 = **12,00** | 16,50 + 0,80 = **17,30** |

**Ce que changent les notes (1 pt).**
- **Frais de développement, performance et qualité du résultat** : l'activation traduit la substance économique (ces dépenses créent des produits vendus plusieurs années) et rapproche la charge des ventes futures. Mais elle rend l'EBITDA dépendant d'un jugement de la direction : une part croissante des dépenses est activée (44 % → 56 %) et sort ainsi de l'EBITDA. Si toutes les dépenses étaient en charges, la marge d'EBITDA de 2026 serait de 9,74 % au lieu de 12,00 %, et sa remontée de 2025 à 2026 est en partie due à l'activation : + 1,93 point publié, contre + 1,53 point si tout était en charges (le groupe active 1,50 M€ de plus qu'en 2025). Le résultat opérationnel n'est réduit que de 2,40 M€ (effet net des amortissements) : l'activation flatte surtout l'EBITDA et les indicateurs qui en dépendent (DFN / EBITDA, notation de la banque, question 1.5), beaucoup moins le résultat. Pour comparer PELOUVANE aux références, il faut savoir si les concurrents activent autant.
- **Le risque technologique** : la dépréciation de 1,20 M€ du robot de grande pelouse, abandonné après les essais, montre que ces actifs n'ont de valeur que si les produits réussissent ; 6,50 M€ de projets ne sont pas encore commercialisés. Les frais activés (15,70 M€, 8,72 % des capitaux propres) sont un actif fragile dans une course technologique (batteries, logiciels des robots) où les concurrents asiatiques sont rapides.
- **Les engagements de retraite, une dette non financière** : la provision (8,00 M€) est un engagement certain dans son principe envers les salariés, non couvert par des actifs placés ; les analystes et les agences l'ajoutent souvent à la dette. L'endettement élargi porte le rapport à l'EBITDA à 1,56 en 2026 (au-dessus de la référence de 1,50, calculée sans les retraites) et à 2,33 en 2025 ; il faut alors lui associer le coût financier de 0,30 M€, classé dans le résultat financier. La provision reste faible (environ 4 % des capitaux propres) mais elle grossit avec l'âge du personnel ouvrier et les hausses de salaires.
- **Les écarts actuariels et le résultat global** : ils ne passent pas par le résultat net mais directement en capitaux propres (autres éléments du résultat global). Ils dépendent surtout du taux d'actualisation : sa baisse de 3,40 % à 3,10 % a créé une perte de 0,60 M€ en 2025, sa hausse à 3,70 % un gain de 0,80 M€ en 2026. Le résultat global (17,30 M€) dépasse donc le résultat net en 2026 ; la rentabilité des capitaux propres calculée sur le résultat net ignore ces variations, qui n'ont rien à voir avec l'exploitation. Les capitaux propres varient ainsi sans que le résultat ne l'explique entièrement.
- **Au total** : les notes ne changent pas les totaux mais la lecture : une marge d'EBITDA qui dépend de l'activation, un risque technologique réel, une dette plus élevée qu'affichée. Le diagnostic doit présenter l'EBITDA avec et sans activation et l'endettement avec et sans retraites.

**Réponses tolérées** : taux d'activation exprimé en part des dépenses en charges ; endettement élargi net d'un effet d'impôt (× 0,75 : 56,08, 67,31, 56,00), si la démarche est annoncée ; lecture qui ajoute la provision pour retraites aux capitaux engagés plutôt que de la déduire du BFR ; mention du coût financier dans le coût de l'endettement élargi.

**Erreurs fréquentes**
- Refaire l'évaluation de la provision ou discuter les critères d'activation (exclu : les traitements sont fournis).
- Croire que l'activation augmente la trésorerie : les dépenses sont décaissées de la même façon (elles passent en acquisitions d'immobilisations dans le tableau des flux).
- `JUR-T13` — notes paraphrasées sans conséquence sur l'analyse.

Références : programme l. 468 et l. 472, guide p. 58 (adapter l'analyse au référentiel IFRS, substance, approche économique de la performance, effet d'une norme sur la lecture financière, retraitements fournis), d'après `programme/perimetre_ue2.yaml` ; F04 § 1, § 2 et § 6.

---

### 1.3 Capitaux engagés, rentabilités et effet de levier (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.3-01 | Capitaux engagés 215,30, 228,90, 230,00 ; rentabilité économique après impôt 11,15 %, 6,36 %, 8,09 % = marge opérationnelle après impôt 7,55 %, 4,92 %, 6,00 % × rotation 1,48, 1,29, 1,35 ; rentabilité des capitaux propres 13,49 %, 7,51 %, 9,17 % | 0,5 |
| 1.3-02 | Coût net de l'endettement 3,55 %, 3,19 %, 4,20 % ; effet de levier 2,34, 1,16, 1,08 point ; rentabilité économique de 2026 hors incident comptabilisé 8,25 % | 0,5 |
| 1.3-03 | Appréciation : rentabilité économique supérieure à la référence en 2024, très inférieure en 2025, encore inférieure en 2026 (y compris hors incident) ; marge et rotation en cause ; levier favorable mais modeste ; rentabilité des capitaux propres sous la référence ; capacité à créer de la valeur à reconstruire ; leviers | 0,5 |

**Rentabilités (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Capitaux engagés** = capitaux propres + DFN | 164,62 + 50,68 = **215,30** | 167,74 + 61,16 = **228,90** | 180 + 50 = **230,00** | |
| **Rentabilité économique après impôt** | 32 × 0,75 / 215,30 = **11,15 %** | 19,40 × 0,75 / 228,90 = **6,36 %** | 24,80 × 0,75 / 230 = **8,09 %** | 9,00 % |
| **Marge opérationnelle après impôt** | 24 / 318 = **7,55 %** | 14,55 / 296 = **4,92 %** | 18,60 / 310 = **6,00 %** | |
| **Rotation des capitaux engagés** | 318 / 215,30 = **1,48** | 296 / 228,90 = **1,29** | 310 / 230 = **1,35** | |
| **Rentabilité des capitaux propres** | 22,20 / 164,62 = **13,49 %** | 12,60 / 167,74 = **7,51 %** | 16,50 / 180 = **9,17 %** | 10,50 % |

**Levier et rentabilité hors incident (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Coût net de l'endettement** = frais financiers nets × 0,75 / DFN | 2,40 × 0,75 / 50,68 = **3,55 %** | 2,60 × 0,75 / 61,16 = **3,19 %** | 2,80 × 0,75 / 50 = **4,20 %** |
| **Effet de levier** = (rentabilité économique − coût net) × DFN / capitaux propres | (11,15 − 3,55) × 0,3079 = **2,34 points** | (6,36 − 3,19) × 0,3646 = **1,16 point** | (8,09 − 4,20) × 0,2778 = **1,08 point** |
| Contrôle : rentabilité économique + effet de levier | 13,49 % | 7,51 % (7,52 % avec les valeurs arrondies) | 9,17 % |

**Rentabilité économique de 2026 hors incident comptabilisé** : résultat opérationnel 24,80 + 3,00 − 2,50 = 25,30 ; 25,30 × 0,75 / 230 = **8,25 %**.

**Appréciation (0,5 pt).**
- **La performance opérationnelle** : la rentabilité économique, supérieure à la référence en 2024 (11,15 % contre 9,00 %), s'effondre en 2025 (6,36 %) sous l'effet conjugué de la marge (4,92 % après impôt) et de la rotation (1,29 : stocks invendus) ; elle remonte à 8,09 % en 2026, encore sous la référence, et même hors incident comptabilisé (8,25 %). Il manque environ 2 M€ de résultat opérationnel après impôt pour l'atteindre (0,91 point × 230). Les leviers sont la marge de la gamme sur batterie et la rotation (stocks, créances).
- **La performance financière** : la rentabilité des capitaux propres (9,17 %) reste sous la référence (10,50 %). L'effet de levier est favorable (la rentabilité économique dépasse le coût net de la dette) mais modeste (1,08 point) : le groupe est peu endetté en fin d'année. Le coût net de la dette (4,20 %) est calculé sur la DFN du 31 décembre, point bas de l'année : rapportés à l'endettement moyen, plus élevé, les frais financiers donnent un coût par euro emprunté plus faible ; le bras de levier moyen (DFN / capitaux propres) est bien plus élevé que celui du 31 décembre, et le risque financier aussi. Le coût net comprend aussi le coût financier des retraites (0,30), alors que la provision n'est pas dans la DFN : le coût de la seule dette financière est de 3,75 % (2,50 × 0,75 / 50).
- **La création de valeur** : le dossier ne calcule pas le coût du capital ; le taux de 9,00 % exigé par HALDRACHT pour les projets (annexe 1.9) donne un ordre de grandeur des attentes du groupe. En 2026, la rentabilité économique (8,09 %) est proche de ce taux sans l'atteindre : la capacité à créer de la valeur durablement reste à reconstruire, après une année 2025 qui en a détruit. Les frais de développement activés (question 1.2) rendent aussi la rentabilité économique dépendante du succès des projets.
- **Les leviers** : ramener les stocks vers 95 jours (environ 10 M€ de capitaux libérés), relever la marge de la batterie, mieux négocier les achats de moteurs (question 1.4).

**Réponses tolérées** : rentabilités calculées sur des capitaux moyens si la convention est annoncée ; effet de levier calculé avec un rapport DFN / capitaux propres arrondi (écart de 0,01 point accepté) ; frais financiers limités au coût de l'endettement (2,50 M€) si le coût financier des retraites est traité comme une charge d'exploitation de façon cohérente (le contrôle par la rentabilité des capitaux propres ne tombe plus juste).

**Erreurs fréquentes**
- Comparer la rentabilité des capitaux propres au taux exigé pour les projets.
- Oublier les dettes locatives dans la DFN, ou prendre la dette brute dans l'effet de levier.
- `JUR-T14` — effet de levier mal défini ; `JUR-T02` — formules sans interprétation.

Références : programme l. 469-473 et guide p. 58 (bilan économique, rentabilité économique et des capitaux propres, effet de levier, capacité à créer de la valeur de manière durable, comparaison avec des références sectorielles), d'après `programme/perimetre_ue2.yaml` ; F04 § 2 et § 3.

---

### 1.4 Modèle d'affaires, gouvernance et minoritaires, état de durabilité (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.4-01 | Modèle d'affaires et éléments extra-financiers : transition du thermique vers la batterie (émissions d'usage, bruit, règles locales), composants achetés en Asie, réparabilité et fin de vie des batteries, usine saisonnière et intérimaires (sécurité, absentéisme, formation), conduite des affaires à l'export ; lien avec les coûts, les risques et la valeur | 0,5 (`2.1.a`) |
| 1.4-02 | Gouvernance et agence : surcoût des moteurs 1,36, de la redevance 1,24, total 2,60 avant impôt, 1,95 après impôt, dont 0,82 supporté par les autres actionnaires (42 %) ; conflit entre actionnaire de contrôle et minoritaires (Jensen et Meckling), transferts de valeur, rôle des administrateurs indépendants et du comité d'audit, cumul des fonctions ; parties prenantes | 0,5 (`2.1.a`) |
| 1.4-03 | Émissions d'usage 566,04, 506,76, 435,48 t par M€ ; 0,30 t par tondeuse chaque année ; − 25,00 % de 2024 à 2026 ; collecte 18,00 %, 22,00 %, 25,00 % ; part recyclée 70,00 %, 72,00 %, 75,00 % ; taux de fréquence 19,00, 18,75, 22,00 ; formation 13,50, 13,00, 15,00 heures par salarié | 0,5 (`2.1.b`) |
| 1.4-04 | Interprétation : baisse des émissions d'usage due au recul des volumes thermiques, pas à leur efficacité ; cohérence avec le mix et la cession envisagée ; collecte loin de l'objectif de 2030 ; sécurité dégradée en 2026 (rattrapage après l'incident, intérimaires) ; formation en hausse ; limites (publication volontaire, non vérifiée, estimation des émissions) ; cohérence avec la performance financière | 0,5 (`2.1.b`) |

**Modèle d'affaires et éléments extra-financiers (0,5 pt).**
- **Un industriel en transition** : PELOUVANE vend des machines dont l'impact principal se produit chez les clients (émissions et bruit des moteurs thermiques) ; les règles locales sur le bruit et les attentes des clients accélèrent le recul du thermique. L'élément extra-financier central est donc la **transition vers la batterie**, qui est aussi l'enjeu financier central (question 1.1 : mix et marges).
- **Une chaîne de valeur mondiale** : cellules de batteries et robots achetés en Asie : dépendance aux fournisseurs, conditions de travail et d'extraction des métaux en amont, coûts logistiques ; la **réparabilité** (pièces disponibles dix ans) et la **fin de vie des batteries** (collecte, recyclage) deviennent des arguments commerciaux et des obligations croissantes.
- **Une usine saisonnière** : production concentrée de février à juin, intérimaires nombreux, troubles musculaires et coupures : la **santé et la sécurité**, l'**absentéisme** (5,8 % → 7,9 %) et la **formation** conditionnent la capacité à livrer en pleine saison (l'incident d'avril 2026 l'a montré).
- **La conduite des affaires** : ventes aux collectivités étrangères par des intermédiaires (question 1.7), données des utilisateurs des robots (question 1.6).
- **Le lien avec la valeur** : émissions et bruit dans le chiffre d'affaires futur du thermique (question 1.12) ; batterie dans la croissance et la marge ; accidents et absentéisme dans les coûts de personnel et les livraisons ; conduite des affaires dans la réputation, la notation et le coût du crédit (question 1.5).

**Gouvernance, minoritaires et agence (0,5 pt).**

| Opérations avec HALDRACHT (2026) | Calcul | Surcoût (M€) |
|---|---|---:|
| Moteurs achetés 6 % au-dessus des meilleures offres | 24 × 6 / 106 | **1,36** |
| Redevance de marque et de services | (1,00 % − 0,60 %) × 310 = 3,10 − 1,86 | **1,24** |
| **Surcoût avant impôt** | | **2,60** |
| **Surcoût après impôt** | 2,60 × 0,75 | **1,95** |
| **Part supportée par les autres actionnaires** (42 %) | 1,95 × 0,42 | **0,82** |

- **Le conflit d'agence** : dans une filiale cotée contrôlée à 58 %, le conflit principal n'oppose pas les dirigeants aux actionnaires, mais l'actionnaire de contrôle aux minoritaires (théorie de l'agence, Jensen et Meckling, 1976, étendue aux relations entre actionnaires). HALDRACHT reçoit ses dividendes comme les autres, mais elle capte aussi de la valeur par les prix des moteurs et par la redevance : ces 2,60 M€ (1,95 M€ après impôt, environ 12 % du résultat net) sont payés à 100 % par PELOUVANE et reçus à 100 % par HALDRACHT ; les minoritaires en supportent 42 %, soit 0,82 M€ par an, sans contrepartie. Le même conflit apparaît dans la demande de dividende (question 1.8), dans l'urgence du directeur juridique de HALDRACHT (question 1.7) et dans le taux de projets imposé à toutes les filiales (question 1.10).
- **Les mécanismes de contrôle** : trois administrateurs indépendants sur neuf, un comité d'audit présidé par un indépendant, des opérations avec l'actionnaire de contrôle soumises au conseil sans vote de HALDRACHT ; l'étude du comité d'audit montre que ces mécanismes fonctionnent (les écarts sont mesurés) ; il reste à obtenir la renégociation des prix et de la redevance. Le cumul des fonctions de président et de directeur général affaiblit le contre-pouvoir au sein de la direction ; l'administrateur représentant les salariés et le fonds d'épargne salariale représentent d'autres parties prenantes (Freeman, 1984).
- **Ce que cela change pour le diagnostic** : les comptes de PELOUVANE incluent des coûts fixés par le groupe ; la marge « de marché » serait supérieure d'environ 0,84 point (2,60 / 310).

**Indicateurs de l'état de durabilité (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Émissions de la phase d'utilisation / chiffre d'affaires** (t éq. CO₂ par M€) | 180 000 / 318 = **566,04** | 150 000 / 296 = **506,76** | 135 000 / 310 = **435,48** |
| **Par tondeuse thermique vendue** (t éq. CO₂) | 180 000 / 600 000 = **0,30** | **0,30** | **0,30** |
| **Taux de collecte des batteries** | 72 / 400 = **18,00 %** | 110 / 500 = **22,00 %** | 150 / 600 = **25,00 %** |
| **Part des batteries collectées qui est recyclée** | 50,4 / 72 = **70,00 %** | 79,2 / 110 = **72,00 %** | 112,5 / 150 = **75,00 %** |
| **Taux de fréquence des accidents du travail** | 38 × 10⁶ / 2 000 000 = **19,00** | 36 × 10⁶ / 1 920 000 = **18,75** | 44 × 10⁶ / 2 000 000 = **22,00** |
| **Heures de formation par salarié** | 18 900 / 1 400 = **13,50** | 17 160 / 1 320 = **13,00** | 20 250 / 1 350 = **15,00** |

De 2024 à 2026, **émissions de la phase d'utilisation − 25,00 %** (135 000 / 180 000 − 1).

**Interprétation (0,5 pt).**
- **Les émissions d'usage** : elles baissent de 25 % en deux ans et de 23 % rapportées au chiffre d'affaires, mais les émissions par tondeuse thermique sont stables (0,30 t) : la baisse vient uniquement du recul des volumes thermiques, pas de moteurs plus sobres. L'indicateur est cohérent avec la transition du mix (question 1.1) ; il baisserait encore fortement si la gamme grand public était cédée (question 1.12), sans que les tondeuses cessent d'émettre chez l'acheteur : une baisse « par cession » n'a pas la même valeur qu'une baisse par substitution.
- **Les batteries** : la collecte progresse (18 % → 25 %) mais reste loin de l'objectif que le groupe s'est fixé (45 % en 2030) ; les tonnages mis sur le marché augmentent de 50 % en deux ans, donc le gisement futur de batteries usagées aussi ; seules 18,75 % des batteries mises sur le marché sont recyclées. C'est le point faible d'une stratégie qui mise sur la batterie, et la justification de l'atelier de reconditionnement (question 1.10).
- **Le social** : le taux de fréquence se dégrade en 2026 (22,00 contre 20 pour le secteur), année du rattrapage des livraisons après l'incident, avec heures supplémentaires et intérimaires ; l'absentéisme de pleine saison augmente. La formation progresse (15 heures par salarié) mais reste modeste pour une usine qui change de technologie.
- **Les limites** : l'état est publié volontairement, sans vérification par un tiers ; les émissions d'usage sont une estimation (durée de vie, heures d'utilisation) ; les indicateurs n'ont ni trajectoire ni objectif chiffré, sauf la collecte. **Cohérence avec la performance financière** : la baisse des émissions va de pair avec la baisse du chiffre d'affaires thermique, la moins bonne sécurité avec l'année de l'incident ; l'état de durabilité raconte la même transition que les comptes, avec ses coûts.

**Réponses tolérées** : émissions exprimées en kg par tondeuse (300) ; part recyclée rapportée aux batteries mises sur le marché (12,60 %, 15,84 %, 18,75 %), si la définition est annoncée ; surcoût des moteurs calculé à 24 × 6 % = 1,44 (total 2,68, après impôt 2,01, minoritaires 0,84), si la démarche est annoncée ; mention de la publication volontaire comme signal (Spence, 1973).

**Erreurs fréquentes**
- Présenter la baisse des émissions comme un progrès technique des moteurs.
- Citer la théorie de l'agence dans sa seule version dirigeants-actionnaires, sans l'appliquer à l'actionnaire de contrôle (`JUR-D02`).
- Confondre RSE et critères ESG (`JUR-D01`) ; réciter les normes de durabilité au lieu de les relier au modèle d'affaires ; `JUR-T05` — performance durable absente du raisonnement.

Références : programme l. 477-489 et guide p. 59-60 (éléments extra-financiers en lien avec le modèle d'affaires, gouvernance et théorie de l'agence, valeur partenariale, lecture et interprétation des indicateurs ESG), d'après `programme/perimetre_ue2.yaml` ; F08 § 1 et § 2 ; fiche commune CSRD et ESRS § 1 et § 5 ; F10 § 3.

---

### 1.5 Notation de la banque et soutien de HALDRACHT (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.5-01 | DFN / EBITDA 1,34 → 4 points ; EBITDA / coût de l'endettement 14,88 → 4 ; marge d'EBITDA 12,00 % → 3 ; taille 3 ; saisonnalité 2 ; score 3,35, classe intrinsèque 4, marge 1,45 %, coût 435 k€ ; classe retenue 3, marge 1,15 %, coût 345 k€ ; économie due au soutien 90 k€ | 0,5 |
| 1.5-02 | Méthode et limites : grille mêlant critères financiers au 31 décembre et appréciations ; EBITDA flatté par l'activation ; saisonnalité ; soutien non écrit, révocable, lié au contrôle de HALDRACHT (dépendance, asymétrie) ; effets sur l'accès au crédit et son coût ; actions | 0,5 |

**Calculs (0,5 pt).**

| Critère (poids) | Valeur 2026 | Points | Pondérés |
|---|---:|---:|---:|
| DFN / EBITDA (30 %) | 50 / 37,20 = 1,34 | **4** | 1,20 |
| EBITDA / coût de l'endettement financier net (20 %) | 37,20 / 2,50 = 14,88 | **4** | 0,80 |
| Marge d'EBITDA (20 %) | 12,00 % | **3** | 0,60 |
| Taille, diversification, position (15 %) | appréciation | 3 | 0,45 |
| Saisonnalité et stabilité (15 %) | appréciation | 2 | 0,30 |
| **Score** | | | **3,35** |

| | Classe | Marge | Coût annuel sur 30,00 M€ |
|---|---:|---:|---:|
| **Note intrinsèque** | **4** | **1,45 %** | **435 k€** |
| **Note retenue avec le soutien de HALDRACHT** (une classe de mieux) | **3** | **1,15 %** | **345 k€** |
| **Économie due au soutien** | | 0,30 point | **90 k€** |

Avec une garantie écrite (deux classes de mieux, classe 2, 0,90 %), le coût serait de 270 k€.

**Méthode, limites et effets (0,5 pt).**
- **La méthode** : une grille qui combine des critères financiers calculés (70 %) et des appréciations de l'analyste (30 %), puis un rehaussement pour le soutien de la maison mère. Les critères financiers sont mesurés au 31 décembre, point bas de l'endettement (question 1.1) : à la fin de l'hiver, la DFN / EBITDA approcherait 2,7 et ne vaudrait que 3 points. L'EBITDA retenu est flatté par l'activation des frais de développement (question 1.2 : 30,20 M€ sans activation, soit DFN / EBITDA de 1,66, toujours 4 points, mais une marge de 9,74 %, qui tomberait à 2 points) et ne tient pas compte des retraites. Les critères d'appréciation (taille, saisonnalité) pèsent 30 % : avec 4 points chacun, le score atteindrait 3,80 et PELOUVANE serait en classe 3 par elle-même ; ils reposent sur le jugement de l'analyste.
- **Le soutien de la maison mère** : la classe retenue dépend d'un jugement sur la volonté de HALDRACHT, **non écrit** et **révocable** ; la banque le perdrait si HALDRACHT passait sous 50 % ou si la filiale cessait d'être jugée stratégique. PELOUVANE emprunte donc en partie sur la réputation de sa mère : c'est un avantage (90 k€ par an), mais aussi une **dépendance** qui renforce le pouvoir de HALDRACHT sur la filiale et qui lie le coût du crédit aux choix du groupe (dividende, projet sur le capital). HALDRACHT refuse la garantie écrite, qui ferait gagner 75 k€ de plus mais l'engagerait : elle profite du soutien implicite sans en supporter le coût, ce que la banque intègre déjà en n'accordant qu'une classe. Pour les minoritaires, le soutien est une protection fragile : un dividende excessif ou un changement d'actionnariat dégraderait la note.
- **L'accès au crédit et son coût** : la classe fixe la marge des crédits existants ; elle conditionne aussi la disposition de la banque à financer le programme de 2027-2028 et les crédits de saison. L'enjeu chiffré est modeste, mais il se cumule sur tous les concours.
- **Les actions** : améliorer la note intrinsèque (marge de la batterie, réduction des stocks et donc de la dette de fin d'hiver, communication des comptes avec et sans activation), expliquer la saisonnalité à la banque, et ne pas faire reposer la structure financière sur un soutien que le groupe refuse d'écrire.

**Réponses tolérées** : score exprimé sur 100 (67) si les seuils sont convertis de la même façon ; coût de la marge exprimé en M€ (0,44 ; 0,35 ; 0,09) ; toute analyse argumentée du soutien implicite.

**Erreurs fréquentes**
- Calculer le score sans en discuter la méthode, ou critiquer la méthode sans calcul (`JUR-T10`).
- Présenter le soutien de HALDRACHT comme une garantie.
- Calculer un ratio prudentiel de la banque (exclu : seules les conséquences pour l'entreprise sont attendues).

Références : programme l. 490 et guide p. 60-61 (mesures et scoring, calcul d'une note sur une grille fournie, influence de la notation financière sur les conditions de crédit), d'après `programme/perimetre_ue2.yaml` ; F08 § 3 ; F09 § 2.2.

---

### 1.6 Le rançongiciel d'avril 2026 et l'assurance cyber (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.6-01 | Livraisons non faites 12,00, ventes perdues 7,20, marge perdue 2,52 ; marge indemnisable 1,68 ; montants garantis 3,78, moins la franchise 3,28, indemnité 2,50 (plafond) ; coût net 3,02 (8,12 % de l'EBITDA publié) ; effet sur l'EBITDA publié 0,50 (coûts comptabilisés nets de l'indemnité), effet économique 3,02 ; effet sur la trésorerie de 2026 5,52, ramené à 3,02 après l'encaissement de février 2027 ; sans l'incident : chiffre d'affaires 317,20, EBITDA 40,22 (12,68 %), DFN 44,48 ; DFN / EBITDA 1,11 sans l'incident, 1,34 avec | 0,5 |
| 1.6-02 | Traitement dans le diagnostic : coûts et indemnité isolés comme éléments non courants, mais une part est récurrente (prime et franchise en hausse, sécurité, risque de nouvelle attaque) ; trésorerie et saisonnalité ; rôle des acteurs publics (ANSSI, Cybermalveillance.gouv.fr, services d'enquête du ministère de l'Intérieur, DGSI, CNIL, SISSE) ; refus de payer la rançon | 0,5 |

**Chiffrage (0,5 pt).**

| | Calcul | M€ |
|---|---|---:|
| Livraisons non faites | 2,00 × 6 | 12,00 |
| **Ventes perdues** | 12,00 × (1 − 40 %) | **7,20** |
| **Marge perdue** | 7,20 × 35 % | **2,52** |
| **Marge indemnisable** (jours au-delà de la carence) | 2,00 × 4 × 60 % × 35 % | **1,68** |
| Coûts garantis | 1,20 + 0,30 + 0,60 | 2,10 |
| Coûts exclus (pénalités, amélioration de la sécurité) | 0,40 + 0,50 | 0,90 |
| Montants garantis − franchise | 2,10 + 1,68 − 0,50 | 3,28 |
| **Indemnité** | min(2,50 ; 3,28) | **2,50** |
| **Coût net de l'incident** | 3,00 + 2,52 − 2,50 | **3,02** |

- **Effet sur l'EBITDA de 2026** : l'EBITDA publié ne supporte que les coûts comptabilisés nets de l'indemnité, **0,50 M€** ; mais la marge perdue (2,52 M€), absente des comptes, l'a aussi réduit : l'effet économique est de **3,02 M€**, soit 8,12 % de l'EBITDA publié.
- **Effet sur la trésorerie** : en 2026, le groupe a décaissé les 3,00 M€ de coûts et n'a pas encaissé 2,52 M€ de marge, soit **5,52 M€** ; l'indemnité n'a été encaissée qu'en février 2027 (effet net **3,02 M€** après l'encaissement).
- **Sans l'incident** : chiffre d'affaires **317,20 M€** (+ 7,16 % au lieu de + 4,73 %), EBITDA **40,22 M€** (**12,68 %**, au-dessus de la référence), DFN **44,48 M€** ; DFN / EBITDA **1,11** au lieu de **1,34**.

**Traitement dans le diagnostic et acteurs publics (0,5 pt).**
- **Élément non récurrent ?** Les coûts de remise en état et l'indemnité sont liés à un événement daté : il est légitime de les isoler (EBITDA courant de 37,70 M€, question 1.1) et de présenter ce que l'année aurait été sans l'attaque. Mais l'incident n'est pas entièrement non récurrent : la prime d'assurance passe de 0,30 à 0,55 M€ et la franchise double, le renforcement de la sécurité (0,50 M€) est une dépense durable, et une entreprise attaquée une fois reste une cible ; la marge perdue ne se « retraite » pas dans les comptes, car elle n'y figure pas. Il faut donc montrer l'EBITDA publié, l'EBITDA courant et l'EBITDA sans l'incident, sans présenter ce dernier comme la norme. L'attaque en pleine saison montre aussi la fragilité d'un modèle qui réalise deux tiers de ses ventes en cinq mois : quelques jours d'arrêt en avril coûtent bien plus qu'à l'automne, et le décaissement intervient au moment où la dette est la plus élevée.
- **Le refus de payer la rançon** est cohérent avec l'exclusion de l'assurance et évite de financer les réseaux criminels, sans garantie de récupérer les données.
- **Les acteurs publics** (principes, d'après F09) : l'**ANSSI** (Agence nationale de la sécurité des systèmes d'information, autorité nationale en la matière, avec le CERT-FR) aide les victimes d'attaques importantes et qualifie les prestataires de réponse à incident ; **Cybermalveillance.gouv.fr** oriente les entreprises vers une assistance ; les **services d'enquête du ministère de l'Intérieur** (COMCYBER-MI, police et gendarmerie) reçoivent la plainte et enquêtent sur les rançongiciels ; la **DGSI** intervient si l'attaque relève de l'espionnage économique (les pirates ont eu accès aux systèmes d'une usine qui développe des batteries et des robots) ; la **CNIL** doit être informée de la violation des données des 40 000 utilisateurs de l'application des robots ; le **SISSE** protège les entreprises dont les savoir-faire intéressent des acteurs étrangers. La plainte, déposée dès le lendemain, était indispensable ; le groupe aurait dû aussi informer la CNIL et se rapprocher de l'ANSSI ou de Cybermalveillance.gouv.fr.

**Réponses tolérées** : marge indemnisable calculée sans carence si le candidat ne retient pas le délai (l'indemnité reste plafonnée à 2,50 M€, même résultat) ; coût net présenté en décaissements et en pertes séparément ; DFN / EBITDA sans l'incident calculée avec l'EBITDA courant (50 / 37,70 = 1,33), si la démarche est annoncée.

**Erreurs fréquentes**
- Additionner les ventes perdues (7,20) et non la marge perdue au coût.
- Oublier que l'indemnité n'est pas encaissée en 2026.
- Développer des solutions techniques (exclu : approche financière et institutionnelle, non informatique) ; `JUR-T13` — acteurs cités sans lien avec l'incident.

Références : programme l. 499-502 et guide p. 63 (enjeux financiers du risque cyber, paralysie de l'activité, acteurs institutionnels, chiffrage des conséquences, assurance cyber, EBITDA, capacité d'endettement ; analyse informatique exclue), d'après `programme/perimetre_ue2.yaml` ; F09 § 5.1 à § 5.3 ; F04 § 4.

---

### 1.7 La demande de l'autorité étrangère et la loi de blocage (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.7-01 | Commissions versées 1,80 / 15,00 = 12,00 % ; commission prévue 0,60 ; écart 1,20 M€ (trois fois le contrat) : indice d'une rémunération sans contrepartie, risque de corruption par l'intermédiaire ; conduite à tenir : ne pas répondre directement, saisir le SISSE, passer par les voies prévues par les traités, se faire conseiller, conserver tous les documents, informer le conseil et le comité d'audit ; la décision appartient à PELOUVANE, pas à HALDRACHT | 0,5 |
| 1.7-02 | Lien avec le dispositif anticorruption : évaluation des intermédiaires et contrôles comptables des commissions défaillants avant 2023 ; enquête interne, mise à jour de la cartographie, revue des autres intermédiaires ; conséquences financières (frais, sanctions étrangères possibles, exclusion de marchés, notation, coût du crédit, cours) et de réputation ; conflit d'intérêts avec HALDRACHT | 0,5 |

**Chiffrage et conduite à tenir (0,5 pt).**
- **Les commissions** : 1,80 / 15,00 = **12,00 %** des ventes, contre **4 %** prévus au contrat (0,60 M€) : **1,20 M€** ont été versés au-delà du contrat, sans prestation connue. Un tel écart, au profit d'un intermédiaire qui vendait à des acheteurs publics, est un signal classique de corruption par intermédiaire ; il n'appartient pas à PELOUVANE de rechercher l'infraction, mais de traiter le risque.
- **La loi de blocage** : elle interdit de communiquer à une autorité publique étrangère des documents économiques, commerciaux ou financiers lorsque cette communication porte atteinte aux intérêts essentiels de la France, et de les communiquer en vue de la constitution de preuves dans une procédure étrangère en dehors des voies prévues par les traités. Son objet est de protéger les entreprises françaises contre des demandes directes d'autorités étrangères, dont les lois ont une portée extraterritoriale ; elle ne permet pas de cacher des faits de corruption.
- **La conduite à tenir** : ne pas répondre directement ni envoyer « tout, vite » ; saisir sans délai le **SISSE**, guichet de l'État pour la loi de blocage, qui aide l'entreprise à déterminer ce qui peut être transmis et par quelle voie (coopération entre autorités prévue par les traités) ; se faire assister d'un conseil ; accuser réception auprès de l'autorité étrangère en indiquant que la demande est examinée dans le respect du droit français ; **conserver tous les documents** (aucune destruction) ; informer le conseil d'administration et le comité d'audit. La décision appartient au conseil de PELOUVANE, société cotée française, et non au directeur juridique de HALDRACHT, dont l'intérêt (ses propres ventes dans ce pays) peut diverger de celui de PELOUVANE et de ses minoritaires.

**Dispositif anticorruption et conséquences (0,5 pt).**
- **Le lien avec le dispositif** : le groupe, soumis à l'obligation de prévention de la loi Sapin II, devait évaluer ses intermédiaires et contrôler ses commissions ; une commission trois fois supérieure au contrat pendant quatre ans montre que ces contrôles ont échoué avant 2023. Il faut mener une **enquête interne** (flux versés, prestations réelles, personnes impliquées), **mettre à jour la cartographie** (ventes aux acheteurs publics étrangers par intermédiaire en risque élevé), **réévaluer tous les intermédiaires** en place et documenter les mesures prises : un dispositif qui détecte et corrige est le meilleur argument face à toute autorité.
- **Les conséquences financières** : frais de conseil et d'enquête, sanction possible à l'étranger, exclusion de marchés publics (la gamme professionnelle vend aux collectivités, 20 % du chiffre d'affaires), remboursement éventuel de marchés, effet sur la notation de la banque et le coût du crédit (question 1.5), baisse du cours d'une société cotée. Une transmission irrégulière exposerait aussi la société aux poursuites prévues par la loi de blocage en France.
- **Les conséquences de réputation** : auprès des collectivités clientes, des grandes surfaces, des salariés et des investisseurs ; une affaire de corruption ternit durablement l'image d'une marque grand public.
- **La gouvernance** : ce dossier montre à nouveau le conflit entre l'actionnaire de contrôle et la filiale cotée (question 1.4) ; les administrateurs indépendants doivent veiller à ce que la réponse serve l'intérêt de PELOUVANE.

**Réponses tolérées** : mention de la protection des données personnelles contenues dans les courriels ; recommandation d'informer le marché si l'affaire devient significative ; mention du dispositif d'alerte interne pour recueillir des informations.

**Erreurs fréquentes**
- Recommander de tout envoyer pour « montrer sa bonne foi », ou au contraire d'ignorer la demande.
- Rechercher l'infraction constituée, détailler la procédure ou les peines (exclu : principes seulement).
- `JUR-T13` — règles récitées sans application au cas (commissions, HALDRACHT, collectivités clientes).

Références : programme l. 495 et l. 497-498, guide p. 62 (risques de corruption, prévention par Sapin II, devoir de vigilance, loi de blocage, conséquences sur la performance, la confiance et la réputation ; recherche des infractions exclue), d'après `programme/perimetre_ue2.yaml` ; F09 § 4.2 et § 4.3 ; fiche commune Sapin II, LCB-FT et MiCA § 1.

---

### 1.8 Dividende demandé par l'actionnaire de contrôle (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.8-01 | Résultat par action 1,850 €, 1,050 €, 1,375 € ; taux de distribution 2024 et 2025 : 40,00 % ; 2026 : 0,55 € (40,00 %) ou 0,96 € (69,82 %) ; montant 6,60 ou 11,52 ; HALDRACHT 3,83 ou 6,68 ; fonds de valeurs moyennes 0,40 ou 0,69 ; fonds d'épargne salariale 0,13 ou 0,23 ; public 2,24 ou 3,92 ; 42,04 % ou 73,38 % du flux disponible après intérêts et loyers (15,70) ; DFN / EBITDA après versement 1,52 ou 1,65 | 0,5 |
| 1.8-02 | Appréciation et signal : trésorerie de décembre = point bas de la dette, programme de 40 M€, BFR saisonnier ; dividende versé en juillet ; signal (Spence, Ross) et effet cliquet ; financement hiérarchique (Myers et Majluf) ; neutralité de Modigliani et Miller et frictions ; conflit d'agence avec les minoritaires (Jensen et Meckling) ; recommandation | 0,5 |

**Calculs (0,5 pt).**

| | 2024 | 2025 | 2026 (40 %) | 2026 (HALDRACHT) |
|---|---:|---:|---:|---:|
| **Résultat par action** | 22,20 / 12 = **1,850 €** | 12,60 / 12 = **1,050 €** | 16,50 / 12 = **1,375 €** | **1,375 €** |
| **Dividende par action** | 0,74 € | 0,42 € | **0,55 €** | **0,96 €** |
| **Taux de distribution** | 0,74 / 1,85 = **40,00 %** | **40,00 %** | **40,00 %** | 0,96 / 1,375 = **69,82 %** |
| **Montant distribué** (M€) | | | **6,60** | **11,52** |
| **HALDRACHT** (58 %) | | | **3,83** | **6,68** |
| **Fonds de valeurs moyennes** (6 %) | | | **0,40** | **0,69** |
| **Fonds d'épargne salariale** (2 %) | | | **0,13** | **0,23** |
| **Public** (34 %) | | | **2,24** | **3,92** |
| **Part du flux disponible après intérêts et loyers** (19,70 − 2,50 − 1,50 = 15,70) | | | **42,04 %** | **73,38 %** |
| **DFN / EBITDA après versement** | | | 56,60 / 37,20 = **1,52** | 61,52 / 37,20 = **1,65** |

**Appréciation, signal et recommandation (0,5 pt).**
- **Ce que permettent le résultat et la trésorerie** : le résultat de 2026 est redevenu correct, et même un dividende de 70 % laisserait la DFN / EBITDA à 1,65 au 31 décembre. Mais la trésorerie de 20 M€ invoquée par HALDRACHT est celle du 31 décembre, point bas de la dette ; le dividende serait versé le 1er juillet, après une saison qui consomme la trésorerie, et le programme de 40 M€ de 2027-2028 commence. Le supplément demandé (4,92 M€) absorberait, avec le dividende de base, près des trois quarts du flux disponible de 2026, qui comprend pourtant une baisse des stocks non reproductible ; il serait en pratique financé par de la dette.
- **Les théories** : en marché parfait, la politique de dividende ne change pas la valeur (Modigliani et Miller, 1961) ; mais les frictions (coût de la dette supplémentaire, asymétrie d'information, coûts d'agence) la rendent significative. Le dividende est un signal (Spence, 1973 ; Ross, 1977, qui étudie le signal par l'endettement, rapproché du dividende par le programme) : un bond de 0,42 € à 0,96 € (+ 128,57 %) annoncerait des résultats durablement plus élevés, et l'effet cliquet rendrait difficile le retour à 40 %. Selon le financement hiérarchique (Myers et Majluf, 1984), distribuer l'autofinancement pour emprunter ensuite renchérit le financement du programme.
- **Le conflit d'agence** : la demande vient de l'actionnaire de contrôle, qui finance ses propres investissements en Allemagne et recevrait 6,68 M€ au lieu de 3,83 M€. Les minoritaires reçoivent aussi davantage, mais ils supportent le risque d'un programme financé par dette et d'une note bancaire dégradée ; les analystes lisent d'ailleurs la hausse comme une « remontée » de trésorerie vers la mère (question 1.9). Le signal serait moins « confiance dans l'avenir » que « priorité aux besoins de HALDRACHT » (Jensen et Meckling, 1976, conflit entre actionnaire de contrôle et minoritaires).
- **Recommandation** : maintenir le taux de 40 % (0,55 €, + 30,95 % par rapport à 2025, qui suit la reprise du résultat), en annonçant une politique stable pendant le programme ; les administrateurs indépendants doivent défendre l'intérêt de tous les actionnaires. Toute recommandation argumentée est acceptée.

**Réponses tolérées** : taux de distribution calculés sur les montants (8,88 / 22,20 = 40,00 %) ; dividende de HALDRACHT calculé à 70 % exactement (0,9625 €, 11,55 M€), si la démarche est annoncée ; mention d'un dividende exceptionnel non reconductible, si son financement est discuté.

**Erreurs fréquentes**
- Juger le dividende sur la trésorerie du 31 décembre sans voir la saisonnalité.
- Appliquer la neutralité de Modigliani et Miller sans discuter les frictions.
- `JUR-I04` — opposer revenu immédiat et renforcement des fonds propres sans auteurs ni chiffres du cas.

Références : programme l. 542-546 et guide p. 67-68 (dividende comme outil de répartition de la valeur et signal, neutralité de Modigliani et Miller, effet cliquet, frictions, arbitrage distribution et réinvestissement), d'après `programme/perimetre_ue2.yaml` ; F05 § 2 ; F10 § 2 et § 3.

---

### 1.9 Rentabilité espérée de l'action pour le fonds de valeurs moyennes (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.9-01 | Cours attendu 24,00 € ou 23,20 € ; rendement du dividende 2,55 % ou 4,44 % ; plus-value attendue 11,11 % ou 7,41 % ; rentabilité espérée 13,66 % ou 11,85 % ; écart avec la rentabilité exigée de 12,00 % : + 1,66 point ou − 0,15 point | 0,5 |
| 1.9-02 | Conclusion : le dividende plus élevé ne compense pas la baisse attendue du cours ; en marché parfait, le cours baisserait seulement du supplément de dividende ; écart dû aux frictions et au risque perçu ; le fonds a intérêt à soutenir la proposition de 40 % ; limites (objectifs des analystes, horizon d'un an, risque non mesuré) | 0,5 |

**Calculs (0,5 pt).**

| | Dividende de 0,55 € | Dividende de 0,96 € |
|---|---:|---:|
| **Cours attendu dans un an** (moyenne des objectifs) | (23,20 + 24,00 + 24,40 + 24,40) / 4 = **24,00 €** | (22,40 + 23,20 + 23,60 + 23,60) / 4 = **23,20 €** |
| **Rendement du dividende** | 0,55 / 21,60 = **2,55 %** | 0,96 / 21,60 = **4,44 %** |
| **Plus-value attendue** | (24,00 − 21,60) / 21,60 = **11,11 %** | (23,20 − 21,60) / 21,60 = **7,41 %** |
| **Rentabilité espérée sur un an** | (0,55 + 24,00 − 21,60) / 21,60 = **13,66 %** | (0,96 + 23,20 − 21,60) / 21,60 = **11,85 %** |
| **Écart avec la rentabilité exigée (12,00 %)** | **+ 1,66 point** | **− 0,15 point** |

**Conclusion (0,5 pt).**
- Avec le dividende de 0,55 €, l'action offre au fonds une rentabilité espérée de 13,66 %, supérieure à ce qu'il exige ; avec 0,96 €, elle tombe à 11,85 %, juste sous son exigence : le supplément de dividende (0,41 € par action) ne compense pas la baisse du cours attendu (0,80 €).
- **Lecture théorique** : si le marché était parfait (Modigliani et Miller, 1961), un dividende plus élevé ferait seulement baisser le cours du montant supplémentaire distribué, sans changer la rentabilité. Les analystes anticipent une baisse deux fois plus forte : ils intègrent des frictions (dette supplémentaire pour financer le programme) et un risque d'agence (filiale qui « sert d'abord sa maison mère ») ; au sens semi-fort de l'efficience (Fama, 1970), le cours du 2 avril intègre déjà l'information publique sur les deux propositions ; tant que le conseil n'a pas tranché, il reflète un mélange des deux issues, et c'est la décision du 15 avril qui fera évoluer le cours vers l'un ou l'autre objectif.
- **La position du fonds** : il a intérêt à soutenir la proposition de 40 %, contre l'intérêt immédiat de trésorerie de HALDRACHT ; c'est aussi un argument pour les administrateurs indépendants.
- **Limites** : les objectifs de cours sont des opinions d'analystes, dispersés (de 22,40 € à 24,40 €) ; l'horizon est d'un an ; la rentabilité espérée ne dit rien du risque de l'action (saisonnalité, climat, incident).

**Réponses tolérées** : rentabilité exprimée en euros (2,95 € ou 2,56 € par action ; 2,12 M€ ou 1,84 M€ pour les 720 000 actions du fonds) en plus des taux ; dividende placé jusqu'à la fin de l'année si l'hypothèse est annoncée (écart minime) ; valeur de l'action sur une période ((0,55 + 24,00) / 1,12 = 21,92 € ou (0,96 + 23,20) / 1,12 = 21,57 €), comparée au cours, si la conclusion est la même.

**Erreurs fréquentes**
- Oublier le dividende ou la plus-value dans la rentabilité.
- Comparer la rentabilité espérée à un taux exigé pour les projets.
- `JUR-T02` — calcul sans interprétation.

Références : programme l. 579 et l. 584-586, guide p. 75 (rentabilité espérée d'un titre à partir de données fournies, valeur sur une période, interprétation), d'après `programme/perimetre_ue2.yaml` ; F06 § 1 ; F10 § 1 et § 2.

---

### 1.10 Atelier de reconditionnement : deux variantes exclusives (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.10-01 | Facteurs à 9 % : 0,9174 ; 0,8417 ; 0,7722 ; 0,7084 ; 0,6499 ; 0,5963 ; atelier manuel : valeur actuelle 3,08, VAN 0,68, indice de profitabilité 1,28 ; atelier automatisé : valeur actuelle 6,22, VAN 1,22, indice 1,24 ; investissement différentiel : VAN 0,54 | 0,5 |
| 1.10-02 | TRI manuel 17,38 % (VAN de 0,03 à 17 % et de − 0,04 à 18 %) ; TRI automatisé 15,91 % (VAN de 0,14 à 15 % et de − 0,01 à 16 %) ; délais de récupération actualisés 4,69 ans et 5,05 ans | 0,5 |
| 1.10-03 | Classement : la VAN retient l'automatisé, le TRI, l'indice et le délai le manuel ; divergence due à la taille et à la chronologie des flux ; l'investissement différentiel a une VAN positive (TRI différentiel d'environ 14,65 %, au-dessus de 9 %) ; décision par la VAN si le capital n'est pas rationné ; réserves (taux du groupe, risque, question 1.11) | 0,5 |

**VAN et indice de profitabilité (0,5 pt).**

| Année | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Facteur à 9 % | 0,9174 | 0,8417 | 0,7722 | 0,7084 | 0,6499 | 0,5963 | |
| Manuel : flux actualisé | 0,50 | 0,55 | 0,54 | 0,50 | 0,45 | 0,54 | **3,08** |
| Cumul (non arrondi) | 0,50 | 1,05 | 1,59 | 2,09 | 2,54 | 3,08 | |
| Automatisé : flux actualisé | 0,87 | 1,05 | 1,04 | 1,03 | 0,94 | 1,28 | **6,22** |
| Cumul (non arrondi) | 0,87 | 1,92 | 2,97 | 3,99 | 4,94 | 6,22 | |

| | Manuel | Automatisé | Différentiel |
|---|---:|---:|---:|
| Investissement | 2,40 | 5,00 | 2,60 |
| **VAN** | 3,08 − 2,40 = **0,68** | 6,22 − 5,00 = **1,22** | **0,54** |
| **Indice de profitabilité** | 3,08 / 2,40 = **1,28** | 6,22 / 5,00 = **1,24** | |

**TRI et délais (0,5 pt).**
- **TRI manuel** : VAN de 0,03 à 17 % et de − 0,04 à 18 % : 17 % + 0,0257 / 0,0663 × 1 % = 17,39 % par interpolation ; TRI exact **17,38 %**.
- **TRI automatisé** : VAN de 0,14 à 15 % et de − 0,01 à 16 % : 15 % + 0,1384 / 0,1520 × 1 % ≈ **15,91 %**.
- **Délai de récupération actualisé** : manuel : cumul de 2,09 à la fin de l'année 4, il manque 0,31, récupérés en 0,31 / 0,45 = 0,69 année : **4,69 ans** ; automatisé : cumul de 4,94 à la fin de l'année 5, il manque 0,06, récupérés en 0,06 / 1,28 = 0,05 année : **5,05 ans**.

**Classement et divergence (0,5 pt).**
- **Les critères divergent** : l'atelier automatisé crée le plus de valeur (VAN de 1,22 contre 0,68 M€), mais l'atelier manuel a le meilleur TRI (17,38 % contre 15,91 %), le meilleur indice de profitabilité (1,28 contre 1,24) et se récupère plus vite (4,69 contre 5,05 ans).
- **L'explication** : les deux variantes n'ont pas la même taille (2,40 contre 5,00 M€) et l'automatisé reçoit une part plus grande de ses flux à la fin (valeur résiduelle de 0,70). Le TRI suppose implicitement que les flux sont réinvestis au TRI lui-même, et il mesure un rendement par euro sans tenir compte du montant créé. L'**investissement différentiel** (2,60 M€ de plus pour l'automatisé) a une VAN positive de 0,54 M€ au taux de 9 % (son propre TRI, d'environ 14,65 %, dépasse 9 %) : les 2,60 M€ supplémentaires rapportent plus que le taux exigé. Au-dessus d'environ 14,65 %, le classement s'inverserait.
- **Décision** : en milieu certain et sans rationnement du capital, la VAN, qui mesure la valeur créée pour les apporteurs de capitaux, l'emporte : **atelier automatisé**. L'indice de profitabilité ne serait décisif que si le capital était limité (programme de 40 M€ à financer). Réserves : le taux de 9 % est imposé par HALDRACHT à toutes ses filiales, sans lien avec le risque propre de cette activité nouvelle ; l'automatisé dépend davantage du volume de reprises (question 1.11).

**Réponses tolérées** : TRI à 0,1 point près ; TRI manuel obtenu par interpolation (17,39 %) ; indice de profitabilité défini comme 1 + VAN / investissement (même résultat) ; délais arrondis (4,7 et 5,0 ans) ; valeurs actuelles différant de 0,01 si les flux actualisés sont arrondis avant d'être additionnés ; taux de Fisher (environ 14,65 %) calculé en plus, valorisé.

**Erreurs fréquentes**
- Choisir par le TRI ou l'indice entre deux projets exclusifs de tailles différentes (`JUR-I05`).
- Oublier la valeur résiduelle et la récupération du BFR comprises dans le flux de l'année 6, ou les ajouter une seconde fois.
- `JUR-T04` — erreur de facteur d'actualisation ou d'interpolation du TRI.

Références : programme l. 643-645 et guide p. 80-81 (VAN, TRI, indice de profitabilité, délai de récupération actualisé, projets exclusifs et divergence des critères, interprétation de la création de valeur), d'après `programme/perimetre_ue2.yaml` ; F01 § 4.

---

### 1.11 Trois états du volume de reprises (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.11-01 | Somme des facteurs des années 1 à 6 : 4,4859 ; manuel : VAN 0,01, 0,68, 1,35, espérance 0,61, écart-type 0,47, coefficient de variation 0,77, probabilité d'une VAN négative 0 ; automatisé : VAN − 0,80, 1,22, 3,24, espérance 1,02, écart-type 1,41, coefficient de variation 1,39, probabilité d'une VAN négative 0,30 | 0,5 |
| 1.11-02 | Décision selon l'attitude face au risque : un décideur neutre choisit l'automatisé (espérance plus élevée) ; un décideur averse peut préférer le manuel (risque plus faible, jamais de VAN négative) ; critère espérance-écart-type, coefficient de variation ; recommandation | 0,5 |

**VAN probabilisée (0,5 pt).** Somme des facteurs des années 1 à 6 à 9 % : 0,9174 + 0,8417 + 0,7722 + 0,7084 + 0,6499 + 0,5963 = **4,4859**. VAN d'un état = VAN prévue + écart × 4,4859.

| État (probabilité) | Manuel | Automatisé |
|---|---:|---:|
| Faible (0,30) | 0,68 − 0,15 × 4,4859 = **0,01** | 1,22 − 0,45 × 4,4859 = **− 0,80** |
| Prévu (0,50) | **0,68** | **1,22** |
| Fort (0,20) | 0,68 + 0,15 × 4,4859 = **1,35** | 1,22 + 0,45 × 4,4859 = **3,24** |
| **Espérance** | **0,61** | **1,02** |
| **Écart-type** | **0,47** | **1,41** |
| **Coefficient de variation** | **0,77** | **1,39** |
| **Probabilité d'une VAN négative** | **0** | **0,30** |

Détail pour l'automatisé : espérance = 0,30 × (− 0,8010) + 0,50 × 1,2177 + 0,20 × 3,2364 = 1,0158 ; variance = 0,30 × (− 1,8168)² + 0,50 × 0,2019² + 0,20 × 2,2205² = 1,9967 ; écart-type = 1,4131. Pour le manuel : espérance 0,6124, variance 0,2219, écart-type 0,4710.

**Décision (0,5 pt).**
- Les deux espérances sont positives et plus faibles que les VAN du volume prévu, parce que l'état faible est plus probable que l'état fort. L'automatisé garde la meilleure espérance (1,02 contre 0,61 M€), mais son risque est trois fois plus élevé (écart-type de 1,41 contre 0,47) et il détruit de la valeur dans l'état faible (− 0,80 M€, probabilité 0,30), alors que le manuel ne fait jamais perdre d'argent (0,01 au pire).
- **Selon l'attitude face au risque** : un décideur neutre au risque retient l'espérance la plus élevée, donc l'automatisé ; un décideur averse, qui raisonne en espérance et en écart-type, ne peut pas trancher par la dominance (l'automatisé a plus d'espérance et plus de risque) : il compare le risque par unité d'espérance (coefficient de variation de 0,77 contre 1,39) et peut préférer le manuel. L'aversion aux pertes (Kahneman et Tversky) renforcerait ce choix.
- **Recommandation** : pour une activité nouvelle dont le volume de reprises est incertain, l'atelier manuel est le choix prudent ; il peut être automatisé plus tard si les reprises dépassent les prévisions. Si le groupe retient l'automatisé, il doit s'assurer des volumes (bons d'achat incitatifs, accord avec les revendeurs). Toute conclusion argumentée est acceptée.

**Réponses tolérées** : VAN recalculées flux par flux (même résultat à 0,01 près) ; variance et écart-type calculés avec les VAN arrondies (écart de 0,01) ; coefficient de variation défini comme espérance / écart-type, si la lecture est cohérente.

**Erreurs fréquentes**
- Calculer l'écart-type avec des poids égaux ou sur n − 1 au lieu des probabilités.
- Appliquer l'écart à l'investissement ou à une seule année.
- `JUR-T13` — conclusion sans lien avec l'attitude face au risque des décideurs.

Références : programme l. 646-647 et guide p. 81 (milieu probabilisable, espérance et écart-type de la VAN, choix selon l'attitude face au risque), d'après `programme/perimetre_ue2.yaml` ; F01 § 5 ; F10 § 1.

---

### 1.12 Cession ou arrêt progressif de la gamme thermique grand public (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.12-01 | Flux de l'arrêt 8,00, 6,00, 4,00, 3,20 ; flux actualisés 7,34, 5,05, 3,09, 2,27, valeur actuelle 17,75 ; plus-value 22,00 − 12,50 − 0,50 = 9,00 ; impôt 2,25 ; produit net 19,25 ; contrat de fourniture 0,7339 + 0,5050 = 1,24 ; valeur de la cession 20,49 ; valeur créée 2,74 M€, soit 0,23 € par action ; prix minimal 18,34 M€ | 0,5 |
| 1.12-02 | Conclusion : la cession crée de la valeur par rapport à l'arrêt ; elle concentre le groupe sur la batterie, évite les coûts de sortie et préserve les emplois ; réserves (renforcement d'un concurrent, gamme complète demandée par les enseignes, dépendance du contrat de fourniture, effet sur les émissions publiées) ; ne pas céder sous 18,34 M€ | 0,5 |

**Calculs (0,5 pt).**

| Année | 1 | 2 | 3 | 4 | Total |
|---|---:|---:|---:|---:|---:|
| Flux de l'arrêt progressif (année 4 : 2,00 − 2,40 + 3,60) | 8,00 | 6,00 | 4,00 | 3,20 | |
| Facteur à 9 % | 0,9174 | 0,8417 | 0,7722 | 0,7084 | |
| Flux actualisé | 7,34 | 5,05 | 3,09 | 2,27 | **17,75** |

| | Montant (M€) |
|---|---:|
| Prix proposé | 22,00 |
| Plus-value = 22,00 − 12,50 − 0,50 | **9,00** |
| Impôt sur la plus-value (25 %) | **2,25** |
| **Produit net** = 22,00 − 0,50 − 2,25 | **19,25** |
| Valeur actuelle du contrat de fourniture = 0,80 × 0,9174 + 0,60 × 0,8417 | **1,24** |
| **Valeur de la cession** | **20,49** |
| Valeur actuelle de l'arrêt progressif | 17,75 |
| **Valeur créée par la cession par rapport à l'arrêt** | **2,74** |
| **Par action** (12 000 000 actions) | **0,23 €** |
| **Prix minimal** : 0,75 × P − 0,75 × 0,50 + 0,25 × 12,50 + 1,24 = 17,75 | **18,34** |

**Conclusion (0,5 pt).**
- Au prix de 22,00 M€, la cession vaut 20,49 M€ (produit net et contrat de fourniture) contre 17,75 M€ pour l'arrêt progressif : elle crée 2,74 M€ de valeur (0,23 € par action). La plus-value comptable (9,00 M€) n'est pas la mesure de la valeur créée : ce qui compte est la comparaison du produit net avec les flux auxquels le groupe renonce.
- **Les arguments qualitatifs** : la cession accélère la transition vers la batterie, évite les coûts de sortie et le démontage des lignes, et les 120 salariés sont repris (question 1.4 : dimension sociale). En revanche, elle renforce un concurrent sur le thermique d'entrée de gamme, alors que les grandes surfaces achètent volontiers une gamme complète au même fournisseur ; le contrat de fourniture crée une dépendance de deux ans ; les émissions d'usage publiées baisseraient sans que les tondeuses cessent d'émettre (question 1.4). Le taux de 9 % imposé par HALDRACHT s'applique mal à une activité en déclin, dont les flux sont plus prévisibles : avec un taux plus faible, la valeur de l'arrêt augmenterait et l'écart se réduirait.
- **Réponse recommandée** : accepter l'offre sous réserve de garanties sur les relations avec les enseignes, et ne jamais descendre sous 18,34 M€. Toute recommandation argumentée est acceptée.

**Réponses tolérées** : valeur actuelle de l'arrêt calculée en actualisant séparément les coûts de sortie et le BFR (même résultat) ; valeur par action à trois décimales (0,229 €) ; prix minimal à 0,01 près selon les arrondis intermédiaires ; contrat de fourniture ajouté à la valeur de l'arrêt avec le signe contraire (même valeur créée).

**Erreurs fréquentes**
- Conclure à partir de la plus-value comptable, ou oublier l'impôt et les frais.
- Oublier le contrat de fourniture, ou compter les coûts de sortie dans la cession.
- `JUR-T13` — conclusion sans les éléments non chiffrés (salariés, enseignes, concurrent).

Références : programme l. 648 et guide p. 81 (arbitrage céder ou conserver : flux futurs, valeur de cession, coûts associés ; lecture de la VAN comme création de valeur), d'après `programme/perimetre_ue2.yaml` ; F01 § 4.
