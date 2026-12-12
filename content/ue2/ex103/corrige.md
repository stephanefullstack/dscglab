# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 103 — Dossier 1 (16 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières, F04 diagnostic financier consolidé, F05 ingénierie financière, F07 risques, trésorerie, climat et matières premières, F08 gouvernance et ESG, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026) ; fiche commune CSRD et ESRS (`commun/fiches/CSRD_ESRS_omnibus.md`). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (équilibre des bilans, des capitaux engagés, des comptes de résultat, des flux et de la dette financière nette, des capitaux propres, des dettes locatives, des droits d'utilisation, des immobilisations et du chiffre d'affaires par activité ; rentabilités, coût net de l'endettement, effet de levier, rapports de la dette à l'EBITDA et aux capitaux propres, marges d'EBITDA, couverture des frais financiers ; score et note ESG ; VAN par scénario, VAN espérée et dispersion ; indemnité et résultat de la couverture indexée ; barème, liste noire, hors-programme ; indicateurs d'activité, lecture IFRS, indicateurs de durabilité, effets des actions sur le score, flux du projet, coûts avec et sans couverture et dividendes vérifiés par script).

Bien que le corrigé mentionne des auteurs et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple des capitaux engagés erronés repris dans la rentabilité économique, ou un flux annuel erroné repris dans la valeur actuelle nette et dans son espérance).

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Activité, occupation, marges, intensité d'investissement et structure financière face aux références | `1.a` Réaliser une analyse financière des comptes consolidés | 2 |
| 1.2 Contrats de location retraités, produits facturés d'avance et lecture des comptes IFRS | `1.b` Interpréter les états financiers des groupes en normes comptables internationales (IFRS) | 1,5 |
| 1.3 Rentabilités, coût de l'endettement, effet de levier et création de valeur | `1.c` Apprécier la performance opérationnelle et financière d'un groupe | 2 |
| 1.4 Indicateurs de durabilité, parties prenantes et analyse de double matérialité | `2.1.a` Identifier les éléments extra-financiers pour le diagnostic, dans la lignée du modèle d'affaires de l'entreprise (1 pt) ; `2.1.d` Maîtriser le principe de double matérialité (2 pts) | 3 |
| 1.5 Score ESG selon la grille de la Banque ARNOVÈRE et actions de progrès | `2.1.c` Utiliser les outils de notation financière et extra-financière | 1,5 |
| 1.6 Projet d'adaptation aux vagues de chaleur en trois scénarios | `7.1.a` Évaluer et classer des projets en milieu certain (1 pt) ; `7.1.b` Évaluer et classer des projets en milieu incertain (2 pts) | 3 |
| 1.7 Couverture indexée sur les degrés-jours de refroidissement | `6.4.a` Sensibiliser aux instruments de couverture des risques physiques et financiers liés au changement climatique | 2 |
| 1.8 Dividende demandé par QUIVRANDE Vie | `4.1.a` Déchiffrer la politique de dividende et les signaux associés | 1 |
| **Total** | | **16** |

Part du calcul : environ 7,5 points (1.1-01, 1.1-02, 1.2-01, 1.3-01, 1.3-02, 1.4-01, 1.5-01, 1.5-02, 1.6-01 à 1.6-03, 1.7-01, 1.7-02, 1.8-01). Part de l'analyse : environ 8,5 points. Les questions 1.4 à 1.8 se traitent sans les calculs des questions 1.1 à 1.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 1.1 Activité, occupation, marges, intensité d'investissement et structure financière face aux références (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.1-01 | Croissance du chiffre d'affaires + 12,33 % et + 13,95 %, de l'hébergement + 13,44 % et + 16,21 % ; taux d'occupation 83,93 %, 80,95 %, 80,00 % ; marge d'EBITDA 43,50 %, 42,58 %, 40,99 % ; hors refacturation d'énergie 56,88 %, 54,58 %, 51,89 % | 0,5 |
| 1.1-02 | Intensité d'investissement 45,00 %, 44,51 %, 41,67 % ; investissement par MW supplémentaire 11,25, 10,71, 10,00 ; DFN / EBITDA 2,58, 2,76, 2,90 ; DFN / capitaux propres 0,63, 0,71, 0,77 | 0,5 |
| 1.1-03 | Analyse de l'activité et de la marge : croissance supérieure au secteur portée par l'hébergement (volumes et prix), mais capacité construite plus vite que les réservations, marge en baisse (occupation, chaleur, charges), refacturation d'énergie qui dilue la marge | 0,5 |
| 1.1-04 | Analyse de l'investissement et de la structure : effort d'investissement supérieur au secteur, coût par MW en baisse, flux après investissements négatif financé par la dette ; endettement en hausse mais très inférieur aux références : capacité d'endettement réelle, à préserver | 0,5 |

**Activité et marges (0,5 pt)** (M€).

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Croissance du chiffre d'affaires** | | 337,00 / 300,00 − 1 = **+ 12,33 %** | 384,00 / 337,00 − 1 = **+ 13,95 %** | + 10,00 % |
| **Croissance de l'hébergement** | | 234,60 / 206,80 − 1 = **+ 13,44 %** | 272,64 / 234,60 − 1 = **+ 16,21 %** | |
| **Taux d'occupation** | 94,0 / 112 = **83,93 %** | 102,0 / 126 = **80,95 %** | 113,6 / 142 = **80,00 %** | 85,00 % |
| **Marge d'EBITDA** | 130,50 / 300,00 = **43,50 %** | 143,50 / 337,00 = **42,58 %** | 157,40 / 384,00 = **40,99 %** | 44,00 % |
| Chiffre d'affaires hors refacturation d'énergie | 300,00 − 70,56 = 229,44 | 337,00 − 74,09 = 262,91 | 384,00 − 80,64 = 303,36 | |
| **Marge d'EBITDA hors refacturation d'énergie** | 130,50 / 229,44 = **56,88 %** | 143,50 / 262,91 = **54,58 %** | 157,40 / 303,36 = **51,89 %** | |

Information : refacturation d'énergie + 5,00 % puis + 8,84 % ; connectivité et services + 25,04 % puis + 8,51 % ; charges de personnel / chiffre d'affaires 17,53 %, 18,49 %, 18,96 % ; autres achats et charges externes / chiffre d'affaires 5,74 %, 8,81 %, 10,97 %.

**Investissement et structure financière (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Intensité d'investissement** | 135,00 / 300,00 = **45,00 %** | 150,00 / 337,00 = **44,51 %** | 160,00 / 384,00 = **41,67 %** | 40,00 % |
| **Investissement par MW installé supplémentaire** | 135,00 / (112 − 100) = **11,25** | 150,00 / 14 = **10,71** | 160,00 / 16 = **10,00** | |
| DFN (dettes locatives comprises) | 280,20 + 102,00 − 45,00 = 337,20 | 338,40 + 110,00 − 52,00 = 396,40 | 401,00 + 119,00 − 64,00 = 456,00 | |
| **DFN / EBITDA** | 337,20 / 130,50 = **2,58** | 396,40 / 143,50 = **2,76** | 456,00 / 157,40 = **2,90** | 4,50 |
| **DFN / capitaux propres** | 337,20 / 531,20 = **0,63** | 396,40 / 561,80 = **0,71** | 456,00 / 590,00 = **0,77** | 1,20 |

Information : flux après investissements, intérêts nets et loyers, avant dividendes : − 35,80, − 41,00, − 39,80 (annexe 1.1) ; la DFN hors dettes locatives augmente de 147,20 M€ en trois ans.

**Analyse de l'activité et de la marge (0,5 pt).**
- **Une croissance plus rapide que le secteur, tirée par l'hébergement** : + 13,95 % en 2026 contre 10,00 % ; l'hébergement, cœur du modèle (contrats de trois à dix ans à puissance réservée, payée qu'elle soit utilisée ou non), croît par les volumes (+ 11,6 MW réservés en 2026) et par les prix (2,30 à 2,40 M€ par MW). La refacturation d'énergie, simple transfert du prix de l'électricité majoré d'une marge fixe, gonfle le chiffre d'affaires sans créer de marge : la marge pertinente est celle du chiffre d'affaires hors énergie.
- **Une capacité construite plus vite que les réservations** : 30 MW installés en deux ans pour 19,6 MW réservés de plus ; le taux d'occupation recule de 83,93 % à 80,00 %, sous la référence (85,00 %). Les deux sites mis en service en 2025 et 2026 se remplissent en deux à trois ans : leurs coûts fixes (personnel, maintenance, amortissements) précèdent les revenus.
- **Une marge en baisse** : − 2,51 points sur le chiffre d'affaires total (sous la référence de 44,00 %), − 4,99 points hors énergie. Trois causes : la sous-occupation des nouveaux sites, les charges de personnel qui croissent plus vite que le chiffre d'affaires, et les vagues de chaleur de 2026 (10,40 M€ de surcoûts et de pénalités compris dans les autres charges externes, contre 6,00 en 2025). Sans le surcroît de coût de la chaleur par rapport à 2025 (4,40), la marge de 2026 aurait été de 42,14 % (information).

**Analyse de l'investissement et de la structure financière (0,5 pt).**
- **Un effort d'investissement élevé** : 41,67 % du chiffre d'affaires en 2026, au-dessus de la référence (40,00 %), mais en baisse ; le coût d'un MW supplémentaire baisse (11,25 à 10,00 M€), signe d'une meilleure maîtrise des chantiers ou d'extensions de sites existants. Ces investissements ne rapportent qu'avec le remplissage des salles : leur rentabilité se lit avec le taux d'occupation et la rentabilité économique (question 1.3).
- **Une croissance financée par la dette** : le flux après investissements, intérêts et loyers est négatif chaque année (environ − 40 M€), et les dividendes s'y ajoutent ; la DFN passe de 337,20 à 456,00 M€. L'endettement reste pourtant très modéré : 2,90 fois l'EBITDA contre 4,50 dans le secteur, 0,77 fois les capitaux propres contre 1,20. Le groupe dispose d'une capacité d'endettement réelle (les contrats à puissance réservée donnent des revenus récurrents), utile pour le rachat de TORVENDAL et le site suédois, mais qu'il consomme d'environ 0,15 point de DFN / EBITDA par an.
- **Synthèse** : un groupe en forte croissance, peu endetté, mais dont la rentabilité d'exploitation s'érode ; enjeux : remplir les nouveaux sites, maîtriser les charges et la chaleur avant de construire davantage.

**Réponses tolérées** : taux d'occupation calculé sur une puissance installée moyenne (106, 119, 134 MW : 88,68 %, 85,71 %, 84,78 %), si la convention est annoncée ; DFN hors dettes locatives dans les ratios de structure, si le candidat le signale et compare avec prudence aux références (définies dettes locatives comprises).

**Erreurs fréquentes**
- Lire la marge sur le chiffre d'affaires total comme la marge d'exploitation, sans voir l'effet de la refacturation d'énergie au coût.
- Conclure à un groupe surendetté parce que la dette augmente, sans la comparer à l'EBITDA et aux références.
- `JUR-T07` — calculs en texte plutôt qu'en tableau ; `JUR-T13` — analyse générale du secteur sans les données du groupe.

Références : programme l. 466-468 (démarche du diagnostic, analyse de l'activité) [V] ; guide p. 57 (démarche structurée tenant compte du contexte du groupe ; analyse hiérarchisée) [V] ; F04 § 0, § 4 et § 6.

---

### 1.2 Contrats de location retraités, produits facturés d'avance et lecture des comptes IFRS (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.2-01 | EBITDA diminué des loyers 119,10, 131,30, 144,40 ; DFN hors dettes locatives 235,20, 286,40, 337,00 ; rapport 1,97, 2,18, 2,33 ; produits constatés d'avance 29,40, 29,38, 30,00 jours | 0,5 |
| 1.2-02 | Locations : EBITDA majoré du montant des loyers, dettes locatives comprises dans l'endettement, flux d'activité majoré de la part des loyers classée en financement ; les deux effets se compensent en partie dans le ratio ; engagements longs (terrains des sites) assimilables à une dette | 0,5 |
| 1.2-03 | Produits facturés d'avance : ressource de BFR et visibilité (contrats signés), mais ni dette financière ni trésorerie disponible à volonté ; conclusion : se comparer au secteur avec la DFN dettes locatives comprises (mêmes définitions) et présenter aux prêteurs les deux lectures et le flux après loyers | 0,5 |

**Calculs (0,5 pt)** (M€).

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **EBITDA diminué des loyers décaissés** | 130,50 − 11,40 = **119,10** | 143,50 − 12,20 = **131,30** | 157,40 − 13,00 = **144,40** |
| (marge correspondante, information) | 39,70 % | 38,96 % | 37,60 % |
| **DFN hors dettes locatives** | 280,20 − 45,00 = **235,20** | 338,40 − 52,00 = **286,40** | 401,00 − 64,00 = **337,00** |
| **DFN hors dettes locatives / EBITDA diminué des loyers** | 235,20 / 119,10 = **1,97** | 286,40 / 131,30 = **2,18** | 337,00 / 144,40 = **2,33** |
| (rappel : DFN / EBITDA, dettes locatives comprises) | 2,58 | 2,76 | 2,90 |
| **Produits constatés d'avance en jours de chiffre d'affaires** | 24,50 / 300,00 × 360 = **29,40** | 27,50 / 337,00 × 360 = **29,38** | 32,00 / 384,00 × 360 = **30,00** |

Information : dettes locatives / DFN 30,25 %, 27,75 %, 26,10 % ; flux d'activité diminué des loyers 107,10, 120,20, 134,40 ; contrats signés restant à facturer : 960 / 234,60 = 4,09 et 1 090 / 272,64 = 4,00 années de chiffre d'affaires d'hébergement ; BFR − 24,50, − 27,00, − 30,00.

**Ce que changent les contrats de location retraités (0,5 pt).**
- **EBITDA** : les loyers des terrains et des bâtiments loués (13,00 M€ en 2026) ne sont plus des charges d'exploitation ; ils sont remplacés par l'amortissement du droit d'utilisation (9,20, sous l'EBITDA) et par les intérêts de la dette locative (4,80, en résultat financier). L'EBITDA est majoré d'environ 13 M€ (8,26 % de l'EBITDA publié, information) : la marge de 40,99 % serait de 37,60 % sans ce retraitement. Le résultat opérationnel n'est que légèrement majoré (loyers 13,00 − amortissement 9,20 = 3,80 M€, environ 5 %).
- **Endettement** : les dettes locatives (119,00 M€, un quart de la DFN) entrent dans la dette. C'est la primauté de la substance sur la forme : le groupe s'est engagé pour 15 à 30 ans sur les terrains de ses sites, qu'il ne peut quitter sans abandonner des bâtiments et des équipements qu'il possède ; ces loyers sont aussi incompressibles que des remboursements d'emprunt.
- **Ratios** : le numérateur (dette) et le dénominateur (EBITDA) augmentent tous deux ; le rapport passe de 2,33 à 2,90, car les dettes locatives représentent 9,15 années de loyers (119,00 / 13,00), bien plus que le rapport hors locations (2,33). Un prêteur ou un analyste qui mélange les deux lectures (dette hors locations sur EBITDA retraité : 337,00 / 157,40 = 2,14, information) sous-estime l'endettement.
- **Flux** : dans le tableau des flux publié, la part des loyers qui rembourse la dette locative est classée en financement : le flux d'activité paraît plus fort qu'il n'est. Pour juger la capacité de remboursement ou de distribution, il faut déduire tous les loyers, comme le fait le tableau de l'annexe 1.1.

**Ce que changent les produits facturés d'avance, et la lecture à retenir (0,5 pt).**
- **Une ressource de BFR** : les frais de raccordement et d'aménagement facturés à la signature et le mois de janvier facturé en décembre (30 jours de chiffre d'affaires) rendent le BFR négatif (− 30,00 M€) : la croissance des contrats procure de la trésorerie avant le chiffre d'affaires. Ce n'est ni une dette financière (elle s'éteint par la prestation, sans décaissement), ni une trésorerie libre : si les signatures ralentissent, la ressource se réduit et la trésorerie baisse. Le chiffre d'affaires reconnu suit le service rendu, pas l'encaissement.
- **Une visibilité** : 1 090 M€ de chiffre d'affaires d'hébergement restent à facturer sur des contrats signés, soit quatre années d'hébergement de 2026 ; cette information, propre aux comptes IFRS, soutient la capacité d'endettement, mais elle ne dit rien des salles encore vides (taux d'occupation de 80 %).
- **Lecture à retenir** : pour se comparer aux références sectorielles, établies selon les mêmes définitions, garder la lecture IFRS (DFN dettes locatives comprises / EBITDA : 2,90 contre 4,50). Pour les prêteurs, présenter les deux lectures de façon cohérente et le flux après loyers, en vérifiant la définition retenue par chaque contrat de prêt.

**Réponses tolérées** : EBITDA diminué des seuls remboursements de dettes locatives (149,20 en 2026), si l'écart avec les loyers complets (intérêts) est expliqué ; produits constatés d'avance en jours de chiffre d'affaires d'hébergement (42,25 jours en 2026), si la convention est annoncée.

**Erreurs fréquentes**
- Ajouter les produits constatés d'avance à la dette financière, ou au contraire les traiter comme une trésorerie disponible.
- Refaire les retraitements des locations au lieu d'en interpréter les effets (exclu : le retraitement est fourni).
- `JUR-T02` — définitions sans application au cas ; `JUR-T12` — confusion entre EBITDA et flux de trésorerie.

Références : programme l. 468 et l. 472 (analyse de l'activité et de la structure financière) [V] ; guide p. 58 (adapter l'analyse aux spécificités du référentiel IFRS, substance sur la forme ; interpréter l'effet d'une norme sans justification technique ; écritures et reconstitution des retraitements exclues) [V] ; F04 § 2, § 4 et § 5.

---

### 1.3 Rentabilités, coût de l'endettement, effet de levier et création de valeur (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.3-01 | Capitaux engagés 868,40, 958,20, 1 046,00 ; rentabilité économique après impôt 5,87 %, 5,48 %, 5,09 % ; rentabilité des capitaux propres 7,91 %, 7,26 %, 6,61 % | 0,5 |
| 1.3-02 | Coût net de l'endettement 2,67 %, 2,95 %, 3,13 % ; effet de levier + 2,03, + 1,78, + 1,52 point ; EBITDA / frais financiers nets 10,88, 9,20, 8,28 | 0,5 |
| 1.3-03 | Commentaire de la performance : rentabilité économique en baisse et sous la référence, capitaux engagés qui croissent plus vite que le résultat opérationnel, rotation très lente propre au métier ; création de valeur subordonnée au remplissage des sites | 0,5 |
| 1.3-04 | Rôle de l'endettement : levier positif mais en recul (coût de la dette en hausse, rentabilité économique en baisse), couverture des frais financiers confortable ; la rentabilité des capitaux propres baisse malgré la dette ; limites d'un levier accru | 0,5 |

**Capitaux engagés et rentabilités (0,5 pt)** (M€).

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| BFR (information) | − 24,50 | − 27,00 | − 30,00 | |
| **Capitaux engagés** = immobilisations + droits d'utilisation + BFR | 796,10 + 96,80 − 24,50 = **868,40** | 881,20 + 104,00 − 27,00 = **958,20** | 964,00 + 112,00 − 30,00 = **1 046,00** | |
| (= capitaux propres + DFN) | 531,20 + 337,20 | 561,80 + 396,40 | 590,00 + 456,00 | |
| **Rentabilité économique après impôt** | 68,00 × 0,75 / 868,40 = **5,87 %** | 70,00 × 0,75 / 958,20 = **5,48 %** | 71,00 × 0,75 / 1 046,00 = **5,09 %** | 6,00 % |
| **Rentabilité des capitaux propres** | 42,00 / 531,20 = **7,91 %** | 40,80 / 561,80 = **7,26 %** | 39,00 / 590,00 = **6,61 %** | |

**Coût de l'endettement et levier (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Coût net de l'endettement** | 12,00 × 0,75 / 337,20 = **2,67 %** | 15,60 × 0,75 / 396,40 = **2,95 %** | 19,00 × 0,75 / 456,00 = **3,13 %** | |
| **Effet de levier** (points) | (5,873 − 2,669) × 337,20 / 531,20 = **+ 2,03** | (5,479 − 2,952) × 396,40 / 561,80 = **+ 1,78** | (5,091 − 3,125) × 456,00 / 590,00 = **+ 1,52** | |
| **EBITDA / frais financiers nets** | 130,50 / 12,00 = **10,88** | 143,50 / 15,60 = **9,20** | 157,40 / 19,00 = **8,28** | 5,00 |

Contrôle : rentabilité des capitaux propres = rentabilité économique + effet de levier (5,09 % + 1,52 = 6,61 % en 2026), car le résultat ne comporte aucun élément exceptionnel. Le coût net de 2026 vaut exactement 3,125 %, arrondi à 3,13 %. Information : rotation des capitaux engagés (chiffre d'affaires / capitaux engagés) 0,35, 0,35, 0,37 ; marge opérationnelle 22,67 %, 20,77 %, 18,49 % ; résultat opérationnel / frais financiers nets 5,67, 4,49, 3,74.

**Commentaire de la performance (0,5 pt).**
- **Une rentabilité économique faible et en baisse** : 5,87 % puis 5,09 %, sous la référence (6,00 %). Les capitaux engagés augmentent de 10 % par an (investissements de 135 à 160 M€), le résultat opérationnel de 3 % puis 1 % : chaque euro investi ne rapporte pas encore. La rotation des capitaux (0,37) est celle d'un métier d'infrastructure : la rentabilité dépend de la marge et du taux d'occupation des bâtiments.
- **Une création de valeur conditionnelle** : le groupe ne crée de la valeur que si sa rentabilité économique dépasse le coût de ses capitaux ; avec une rentabilité qui s'éloigne de celle du secteur, la valeur des investissements récents repose sur le remplissage des salles. À titre d'ordre de grandeur, 85 % d'occupation en 2026 (référence) aurait représenté 7,10 MW réservés et 17,04 M€ d'hébergement de plus (information).

**Rôle de l'endettement (0,5 pt).**
- **Un levier positif mais en recul** : la rentabilité économique reste supérieure au coût net de la dette, et la dette accroît la rentabilité des capitaux propres de 1,52 point en 2026 ; mais l'écart se resserre (3,20 points en 2024, 1,96 en 2026) parce que le coût de la dette monte (2,67 % à 3,13 %, nouveaux emprunts à des taux plus élevés) pendant que la rentabilité économique baisse. La rentabilité des capitaux propres recule de 7,91 % à 6,61 % malgré une dette plus forte.
- **Une solvabilité confortable** : l'EBITDA couvre 8,28 fois les frais financiers (référence 5,00) ; la marge de manœuvre existe pour financer la croissance, mais accroître la dette n'augmentera la rentabilité des capitaux propres que si la rentabilité économique se redresse : un levier qui repose sur un écart qui se réduit accroît surtout le risque des actionnaires (théorie du compromis, Myers, 1977, selon le programme).
- **Conclusion** : un groupe solide mais dont la performance baisse depuis trois ans ; priorité au remplissage des capacités et à la maîtrise des coûts de la chaleur, avant tout nouvel accroissement de la dette.

**Réponses tolérées** : résultats obtenus avec des intermédiaires arrondis à deux décimales (effet de levier + 1,79 en 2025 et + 1,51 en 2026) : acceptés ; rentabilité économique avant impôt (7,83 %, 7,31 %, 6,79 %) comparée à un coût de la dette avant impôt (3,56 %, 3,94 %, 4,17 %) ; capitaux engagés moyens, si la convention est annoncée et appliquée aux trois années.

**Erreurs fréquentes**
- Oublier les dettes locatives dans la DFN alors que leurs intérêts sont dans le résultat financier (coût de la dette surestimé).
- Conclure qu'un levier positif justifie à lui seul de s'endetter davantage.
- `JUR-T07` — absence de tableau ; `JUR-T13` — commentaire sans les références sectorielles.

Références : programme l. 469-473 (rentabilité économique et des capitaux propres, flux) [V] ; guide p. 58 (bilan économique, effet de levier, capacité à créer de la valeur durablement, comparaison avec des références sectorielles) [V] ; F04 § 2 et § 3 ; F10 (Myers, 1977).

---

### 1.4 Indicateurs de durabilité, parties prenantes et analyse de double matérialité (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.4-01 | Efficacité énergétique 1,40, 1,35, 1,36 ; eau 0,70, 0,70, 0,80 l par kWh ; chaleur récupérée 3,00 %, 4,00 %, 5,00 % ; D2 : 10,40 / 157,40 = 6,61 % et D7 : 11,00 / 157,40 = 6,99 %, soit une cotation de 4 confirmée | 0,5 (`2.1.a`) |
| 1.4-02 | Éléments extra-financiers reliés au modèle d'affaires (énergie, eau, chaleur, disponibilité, exigences des clients) et aux parties prenantes, avec la théorie des parties prenantes et la théorie de l'agence (famille majoritaire, assureur minoritaire) | 0,5 (`2.1.a`) |
| 1.4-03 | Classement : impact et financier D1, D6 ; financier seul D2, D7 ; impact seul D3, D4, D5 ; non matériels D8, D9, D10 ; définition des deux matérialités | 1 (`2.1.d`) |
| 1.4-04 | Diagnostic et valeur : les enjeux financiers expliquent déjà les comptes (chaleur, contrat bancaire, électricité, disponibilité) ; les enjeux d'impact peuvent devenir financiers (eau liée à la chaleur, emprise foncière et croissance, chaleur récupérée et acceptation locale) et peser sur le coût du capital ; limites de la grille (gouvernance, indicateurs non vérifiés) ; recommandations | 1 (`2.1.d`) |

**Calculs (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Efficacité énergétique des sites** | 784 / 560 = **1,40** | 837 / 620 = **1,35** | 918 / 675 = **1,36** |
| **Eau par kWh consommé par les serveurs** | 392 000 × 1 000 / 560 000 000 = **0,70 l** | 434 000 × 1 000 / 620 000 000 = **0,70 l** | 540 000 × 1 000 / 675 000 000 = **0,80 l** |
| **Part de la chaleur récupérée** | 23,52 / 784 = **3,00 %** | 33,48 / 837 = **4,00 %** | 45,90 / 918 = **5,00 %** |

| Cotation financière | Effet annuel | / EBITDA 2026 | Classe | Cotation donnée |
|---|---:|---:|---|---:|
| D2 Vagues de chaleur (coût de 2026) | 10,40 | **6,61 %** | de 6 % à moins de 10 % | 4 : confirmée |
| D7 Exigences ESG des clients (contrat ARNOVÈRE) | 11,00 | **6,99 %** | de 6 % à moins de 10 % | 4 : confirmée |

Information : en 2026, la consommation d'eau augmente de 24,42 % pour une énergie des serveurs en hausse de 8,87 % ; dans le scénario C de l'annexe 1.5, le coût de la chaleur (15,20) atteindrait 9,66 % de l'EBITDA de 2026, encore en cotation 4, à la limite de 5.

**Éléments extra-financiers et modèle d'affaires (0,5 pt).**
- **L'énergie** est la matière première du métier : le groupe vend de la puissance électrique et du froid. L'électricité des serveurs est refacturée, celle du refroidissement et des parties communes reste à sa charge : chaque point d'efficacité énergétique gagné réduit ses coûts. L'efficacité s'est améliorée en 2025 (nouveaux sites), puis dégradée en 2026 sous l'effet des vagues de chaleur (1,36) ; la part renouvelable sous contrat (58 %) progresse vers l'objectif de 80 % en 2030.
- **L'eau et la chaleur** : la consommation d'eau par kWh remonte en 2026 (0,80 l), dans des bassins soumis à des restrictions ; la chaleur récupérée (5 % de l'énergie, vendue à un prix symbolique) est une contribution au territoire qui améliore l'acceptation des sites par la collectivité.
- **La disponibilité** des installations est la promesse faite aux clients (banques, administrations) : une panne coûte des pénalités et des contrats.
- **Les parties prenantes** (Freeman, 1984) : clients, qui reportent sur leurs prestataires leurs propres exigences ESG (Banque ARNOVÈRE) ; collectivité et riverains (eau, chaleur, foncier) ; salariés ; prêteurs ; et deux actionnaires aux horizons différents. La gouvernance relève de la théorie de l'agence (Jensen et Meckling, 1976) : la famille contrôle le conseil (quatre sièges sur huit et la présidence) et un seul administrateur est indépendant ; QUIVRANDE Vie, minoritaire et sans possibilité de céder facilement ses titres, dépend des décisions de la majorité (question 1.8). La rémunération variable des dirigeants ne comporte aucun critère de durabilité.

**Classement des enjeux (1 pt).** La **matérialité d'impact** mesure l'effet du groupe sur les personnes et l'environnement ; la **matérialité financière**, l'effet de l'enjeu sur les flux, la performance, l'accès au financement ou le coût du capital du groupe ; un enjeu est matériel au titre de l'une, de l'autre ou des deux (double matérialité).

| Classement (seuil : une cotation ≥ 3) | Enjeux |
|---|---|
| **Matériels au titre de l'impact et de l'effet financier** | D1 électricité et émissions (4 ; 3) ; D6 disponibilité et sécurité (3 ; 5) |
| **Matériels au titre de l'effet financier seul** | D2 vagues de chaleur (1 ; 4) ; D7 exigences ESG des clients et des financeurs (1 ; 4) |
| **Matériels au titre de l'impact seul** | D3 eau (3 ; 2) ; D4 chaleur récupérée, impact positif (3 ; 1) ; D5 emprise foncière (3 ; 2) |
| **Non matériels** | D8 santé et sécurité des techniciens (2 ; 1) ; D9 fin de vie des batteries et groupes électrogènes (2 ; 1) ; D10 gouvernance familiale et succession (1 ; 2) |

**Ce qui compte pour le diagnostic et pour la valeur (1 pt).**
- **Pour le diagnostic financier** : les enjeux à cotation financière élevée expliquent déjà les comptes. La chaleur (D2) a coûté 10,40 M€ en 2026 et explique une partie de la baisse de la marge (question 1.1) ; le contrat ARNOVÈRE (D7) pèse 6,99 % de l'EBITDA ; l'électricité (D1) est le premier poste de charges et la refacturation au coût dilue la marge ; la disponibilité (D6) conditionne les pénalités et le renouvellement des contrats. Ces enjeux doivent être chiffrés dans l'analyse de la rentabilité et des risques.
- **Pour la valeur** : la valeur dépend des flux futurs et du risque. Les enjeux d'impact peuvent devenir financiers (matérialité dynamique) : l'eau (D3) est liée à la chaleur (D2) et à la disponibilité (D6) : une restriction pendant une canicule obligerait à refroidir autrement, ou à arrêter des salles ; l'emprise foncière (D5) conditionne l'obtention des terrains et des autorisations des futurs sites, donc la croissance ; la chaleur récupérée (D4) est une opportunité (acceptation locale, recettes possibles si elle était vendue à son prix). Les exigences des clients et des financeurs (D7) agissent sur le coût du capital et l'accès au financement : la note ESG conditionne un contrat et, demain, les conditions de crédit.
- **Limites de l'analyse fournie** : la gouvernance familiale (D10) est jugée non matérielle, alors que la succession de la direction et l'alignement entre la famille et l'assureur minoritaire comptent pour la valeur de l'entreprise non cotée et pour QUIVRANDE Vie ; les cotations sont établies par le groupe lui-même et les indicateurs ne sont pas vérifiés par un tiers.
- **Recommandations** : traiter ensemble chaleur, eau et disponibilité (projet d'adaptation, question 1.6) ; suivre l'efficacité énergétique, l'eau par kWh et la part renouvelable comme des indicateurs de pilotage ; faire vérifier le rapport par un tiers ; revoir chaque année les cotations, notamment D3 et D10.

**Réponses tolérées** : D4 classé comme opportunité financière (si le candidat propose de valoriser la chaleur), dès lors que la cotation fournie (1) est respectée pour le classement ; mobilisation de la loi Pacte ou du code AFEP-MEDEF comme grille de lecture de la gouvernance, si elle est reliée au cas (société non cotée : le code ne s'impose pas).

**Erreurs fréquentes**
- Confondre RSE (démarche de l'entreprise) et ESG (critères des investisseurs et des clients) (`JUR-D01`).
- Ne retenir que les enjeux financiers et écarter les enjeux d'impact du diagnostic, ou l'inverse.
- Réciter le détail des normes de durabilité au lieu de raisonner sur les enjeux du groupe (exclu du programme).
- `JUR-D02` — gouvernance sans théorie ; `JUR-T05` — performance durable absente du raisonnement.

Références : programme l. 477-487 (gouvernance, valeur actionnariale et partenariale, RSE et critères extra-financiers) [V] ; guide p. 59 (éléments extra-financiers dans le diagnostic global ; double matérialité) [V] et p. 60 (détail des normes ESRS exclu) [V] ; fiche commune CSRD et ESRS § 1 (double matérialité ; accès au financement et coût du capital) [V] ; F08 § 1 et § 2 ; F10 (Freeman, 1984 ; Jensen et Meckling, 1976).

---

### 1.5 Score ESG selon la grille de la Banque ARNOVÈRE et actions de progrès (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.5-01 | Points 80, 60, 60, 40, 60 ; score 64 ; note C, inférieure à la note B exigée (écart de 6 points) | 0,5 |
| 1.5-02 | Effet des actions : + 5 (renouvelable 65 %), + 4 (vérification par un tiers), + 4 (critère de rémunération), + 3 (eau 0,70 l), + 2 (chaleur 6 %) ; combinaison : vérification et critère de rémunération dès 2027 (72, note B), complétées par le contrat d'électricité renouvelable (77) | 0,5 |
| 1.5-03 | Portée : enjeu de 11,00 M€ d'EBITDA par an ; score qui récompense la substance (énergie, eau) et la gouvernance ; risque d'un progrès de façade ; grille propre au client | 0,5 |

**Score de 2026 (0,5 pt).**

| Critère | Valeur 2026 | Points | Poids | Points pondérés |
|---|---:|---:|---:|---:|
| Efficacité énergétique | 1,36 (≤ 1,40) | **80** | 30 % | 24,00 |
| Électricité renouvelable sous contrat | 58 % (≥ 50 %) | **60** | 25 % | 15,00 |
| Eau par kWh | 0,80 l (≤ 1,00) | **60** | 15 % | 9,00 |
| Chaleur récupérée | 5,00 % (≥ 3 %) | **40** | 10 % | 4,00 |
| Gouvernance de la durabilité | 20 + 2 × 20 (politique climat, administrateur indépendant) | **60** | 20 % | 12,00 |
| **Score** | | | | **64** |

La note est **C** (de 50 à 70), inférieure à la note **B** exigée : il manque 70 − 64 = **6 points**. Information : avec les indicateurs de 2025, le score aurait été de 67 (eau 0,70 l : 80 points) ; la vague de chaleur de 2026, par l'eau consommée, a coûté 3 points.

**Effet des actions et combinaison proposée (0,5 pt).** Un palier gagné vaut 20 points multipliés par le poids du critère.

| Action | Palier | Effet sur le score | Date de prise en compte |
|---|---|---:|---|
| Contrat d'électricité renouvelable : 65 % | 60 → 80 | 0,25 × 20 = **+ 5** | indicateurs de 2027 |
| Vérification des indicateurs par un tiers | 60 → 80 | 0,20 × 20 = **+ 4** | dès septembre 2027 |
| Critère de durabilité dans la rémunération variable | 60 → 80 (80 → 100 avec la vérification) | 0,20 × 20 = **+ 4** | dès septembre 2027 |
| Projet d'adaptation : eau 0,70 l | 60 → 80 | 0,15 × 20 = **+ 3** | indicateurs de 2028 |
| Troisième site raccordé : chaleur 6 % | 40 → 60 | 0,10 × 20 = **+ 2** | indicateurs de 2028 |
| (Efficacité énergétique ≤ 1,30, non envisagée) | 80 → 100 | 0,30 × 20 = + 6 | |

- **Pour septembre 2027** (indicateurs de 2026), seules les mesures de gouvernance peuvent jouer : vérification par un tiers et critère de durabilité dans la rémunération : 64 + 4 + 4 = **72, note B**, avec 2 points de marge seulement.
- **Combinaison recommandée** : ces deux mesures, plus le contrat d'électricité renouvelable, qui porterait le score à 77 sur les indicateurs de 2027 ; avec toutes les actions, le score atteindrait 82 (note A, information). Le contrat d'électricité seul (+ 5) ne suffit pas.

**Portée de la notation (0,5 pt).**
- **L'enjeu** : le contrat rapporte 11,00 M€ d'EBITDA par an (6,99 % de l'EBITDA) : le coût d'une vérification par un tiers et d'un critère de rémunération est sans commune mesure. Mais d'autres banques et de grands clients appliquent des grilles comparables : la note conditionne une part croissante du chiffre d'affaires et, à terme, les conditions de crédit (`JUR-T05`).
- **Ce que mesure la grille** : 70 % du score porte sur la performance environnementale réelle (énergie, eau, chaleur), 20 % sur la gouvernance. Atteindre B par la seule gouvernance laisserait le groupe à la merci d'un nouvel été chaud (l'eau a déjà fait perdre 3 points) ; le contrat d'électricité renouvelable et le projet d'adaptation améliorent la substance et le score. Inscrire un critère de durabilité dans la rémunération est aussi un mécanisme d'alignement des dirigeants (Jensen et Meckling, 1976) s'il est mesurable et exigeant.
- **Limites** : la grille est propre à la Banque ARNOVÈRE (choix des critères et des poids) : une grille interne d'un client n'est pas une notation ESG publiée par une agence et n'entre pas dans le champ du règlement européen sur les notations ESG ; les seuils créent des effets de palier (0,80 l donne 60 points comme 1,00 l) ; les indicateurs non vérifiés exposent à une contestation. La RSE du groupe ne se réduit pas à ce score (`JUR-D01`).

**Réponses tolérées** : score exprimé sur 5 (3,20) si l'échelle est convertie de façon cohérente ; combinaison différente atteignant au moins 70, si sa date de prise en compte par la banque est discutée.

**Erreurs fréquentes**
- Faire la moyenne simple des points sans les poids (60 points, note C).
- Compter les actions de 2028 (eau, chaleur) dans la notation de septembre 2027.
- `JUR-T13` — recommandations sans lien avec la grille et les données du groupe.

Références : programme l. 490 (mesures ESG et scoring) [V] ; guide p. 60 (calculer un score ou une notation ESG à partir d'une grille fournie) et p. 61 (influence de la notation sur les conditions de crédit) [V] ; F08 § 3.2 (champ du règlement (UE) 2024/3005, exclusions des notations privées et à usage interne) [V] et § 3.3.

---

### 1.6 Projet d'adaptation aux vagues de chaleur en trois scénarios (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.6-01 | Économies 4,00, 8,00, 12,00 ; amortissement 4,00 ; flux annuels 3,25, 6,25, 9,25 (économie d'impôt dans le scénario A) | 0,5 (`7.1.a`) |
| 1.6-02 | Facteur d'actualisation 5,9713 ; valeur résiduelle actualisée 1,75 ; VAN − 10,85, + 7,07, + 24,98 | 0,5 (`7.1.a`) |
| 1.6-03 | VAN espérée 5,28 ; écart-type 12,54 ; coefficient de variation 2,38 ; probabilité d'une VAN négative 30 % | 1 (`7.1.b`) |
| 1.6-04 | Conclusion : VAN espérée positive mais forte dispersion ; avantages non chiffrés (disponibilité, eau, contrats, note ESG) ; limites (probabilités subjectives, scénario constant sur huit ans, taux donné) ; recommandation argumentée | 1 (`7.1.b`) |

**Flux annuels (0,5 pt)** (M€, années 1 à 8 ; amortissement = 32,00 / 8 = 4,00).

| | A – étés modérés | B – étés chauds | C – étés caniculaires |
|---|---:|---:|---:|
| Coût sans projet (surcoûts + pénalités) | 2,90 + 1,50 = 4,40 | 6,00 + 4,00 = 10,00 | 8,70 + 6,50 = 15,20 |
| Coût avec le projet | 0,40 | 2,00 | 3,20 |
| **Économies** | **4,00** | **8,00** | **12,00** |
| − Coûts d'exploitation et de maintenance | − 1,00 | − 1,00 | − 1,00 |
| − Amortissement | − 4,00 | − 4,00 | − 4,00 |
| Résultat avant impôt | − 1,00 | 3,00 | 7,00 |
| Impôt (25 %) | + 0,25 (économie d'impôt du groupe) | − 0,75 | − 1,75 |
| + Amortissement | 4,00 | 4,00 | 4,00 |
| **Flux annuel** | **3,25** | **6,25** | **9,25** |

**VAN par scénario (0,5 pt)** (taux du projet 7,00 % ; facteur d'actualisation des annuités (1 − 1,07^−8) / 0,07 = 5,9713 ; valeur résiduelle actualisée 3,00 × 1,07^−8 = 1,75).

| Scénario | Calcul | VAN |
|---|---|---:|
| A | − 32,00 + 3,25 × 5,9713 + 1,746 = − 32,00 + 19,407 + 1,746 | **− 10,85** |
| B | − 32,00 + 6,25 × 5,9713 + 1,746 = − 32,00 + 37,321 + 1,746 | **+ 7,07** |
| C | − 32,00 + 9,25 × 5,9713 + 1,746 = − 32,00 + 55,234 + 1,746 | **+ 24,98** |

**Espérance et dispersion (1 pt).**

| | Calcul | Résultat |
|---|---|---:|
| **VAN espérée** | 0,30 × (− 10,85) + 0,50 × 7,07 + 0,20 × 24,98 = − 3,26 + 3,54 + 5,00 | **5,28** |
| Variance | 0,30 × (− 10,85 − 5,28)² + 0,50 × (7,07 − 5,28)² + 0,20 × (24,98 − 5,28)² | 157,24 |
| **Écart-type** | √157,24 | **12,54** |
| **Coefficient de variation** | 12,54 / 5,28 | **2,38** |
| **Probabilité d'une VAN négative** | scénario A seul | **30 %** |

La variance calculée avec les VAN arrondies vaut 157,27 : l'écart-type est de 12,54 dans les deux cas. Information : le flux annuel qui annule la VAN est (32,00 − 1,746) / 5,9713 = 5,0666, arrondi à 5,07, soit des économies annuelles avant impôt de (5,0666 − 1,00) / 0,75 + 1,00 = 6,42 M€.

**Conclusion (1 pt).**
- **Un projet qui crée de la valeur en moyenne, mais risqué** : la VAN espérée est positive (5,28 M€) ; mais l'écart-type (12,54) dépasse deux fois l'espérance, et le projet détruit de la valeur avec une probabilité de 30 % (perte de 10,85 M€ si les étés restent modérés). Il faut des économies d'au moins 6,42 M€ par an, plus que dans le scénario A (4,00), moins que dans le scénario B (8,00).
- **Des avantages non chiffrés qui plaident pour le projet** : moindre risque d'arrêt de salles (D6), consommation d'eau ramenée à 0,70 l par kWh (D3, + 3 points sur la note ESG, question 1.5), protection des contrats et de la réputation auprès des clients exigeants (D7), meilleure efficacité énergétique en été. Le coût de 2026 (10,40 M€ pour 470 DJR) est déjà supérieur au scénario B : la tendance observée rend le scénario A peu probable.
- **Limites** : les probabilités sont celles de la direction ; un même scénario est supposé pour huit ans ; la relation entre les DJR et les coûts est une estimation moyenne qui ne rend pas compte des écarts entre sites (sud-est) ; le taux de 7,00 % est un taux de projet donné ; la valeur résiduelle et les coûts de maintenance sont incertains.
- **Recommandation** : réaliser le projet, en commençant si possible par les deux sites du sud-est, qui ont supporté la moitié du coût de 2026, et en suivant chaque été les économies réalisées ; l'actionnaire averse au risque peut compléter l'analyse par la couverture de l'annexe 1.6 (question 1.7).

**Réponses tolérées** : résultats obtenus avec des intermédiaires arrondis à deux décimales (VAN du scénario A − 10,84) : acceptés ; impôt du scénario A compté à zéro (flux 3,00 : VAN − 12,34, espérance 4,83) si le candidat suppose que le résultat négatif du projet ne réduit pas l'impôt, malgré l'hypothèse de l'énoncé ; valeur résiduelle oubliée (VAN diminuées de 1,75) : seul l'item 1.6-02 est pénalisé.

**Erreurs fréquentes**
- Actualiser les économies avant impôt, ou oublier l'économie d'impôt sur l'amortissement.
- Calculer la variance avec des poids égaux ou en divisant par n − 1 (les probabilités sont données).
- Conclure sur la seule VAN espérée sans commenter la dispersion et la probabilité de perte.
- `JUR-T04` — acquis du DCG (VAN, facteur d'annuité) non maîtrisés ; `JUR-T06` — calculs sans réflexion managériale.

Références : programme l. 643-647 (critères de choix, milieu probabilisable) [V] ; guide p. 81 (VAN ; scénarios, espérance et écart-type de la VAN, analyses de sensibilité ; techniques avancées exclues) [V] ; F01 § 4 et § 5.

---

### 1.7 Couverture indexée sur les degrés-jours de refroidissement (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.7-01 | Indemnités 0, 1,60, 5,00 (plafond atteint en C, au lieu de 6,80) ; résultat de la couverture − 2,00, − 0,40, + 3,00 | 0,5 |
| 1.7-02 | Coût sans couverture 4,40, 10,00, 15,20 ; avec couverture 6,40, 10,40, 12,20 ; avec le projet 0,40, 2,00, 3,20, et avec projet et couverture 2,40, 2,40, 0,20 ; espérances : indemnité 1,80, coût sans 9,36, avec 9,56 | 0,5 |
| 1.7-03 | Complément ou substitut : la couverture transfère une partie du risque financier d'un été, sans réduire le risque physique ; resserrement des coûts (écart 10,80 → 5,80) au prix d'un coût espéré de 0,20 ; avec le projet, couverture surabondante | 0,5 |
| 1.7-04 | Limites : risque de base (2026), seuil élevé (point mort 530 DJR), plafond, prime perdue, contrat annuel revu au vu des étés passés, risque de contrepartie | 0,5 |

**Indemnité et résultat de la couverture (0,5 pt)** (M€ ; indemnité = min(5,00 ; 0,04 × max(0 ; DJR − 480))).

| Scénario | DJR | Indemnité | Résultat de la couverture (indemnité − prime de 2,00) |
|---|---:|---:|---:|
| A | 380 | 0 (sous 480) | **− 2,00** |
| B | 520 | 0,04 × 40 = **1,60** | **− 0,40** |
| C | 650 | 0,04 × 170 = 6,80, plafonnée à **5,00** | **+ 3,00** |

**Coûts avec et sans couverture (0,5 pt)** (coût avec couverture = coût − indemnité + prime).

| Scénario (probabilité) | Sans projet, sans couverture | Sans projet, avec couverture | Avec projet, sans couverture | Avec projet et couverture |
|---|---:|---:|---:|---:|
| A (30 %) | 4,40 | 4,40 + 2,00 = **6,40** | 0,40 | 0,40 + 2,00 = **2,40** |
| B (50 %) | 10,00 | 10,00 − 1,60 + 2,00 = **10,40** | 2,00 | **2,40** |
| C (20 %) | 15,20 | 15,20 − 5,00 + 2,00 = **12,20** | 3,20 | **0,20** |
| **Espérance** | **9,36** | **9,56** | (1,76) | (1,96) |

Espérance de l'indemnité : 0,50 × 1,60 + 0,20 × 5,00 = **1,80**, inférieure à la prime (2,00) : la couverture coûte 0,20 M€ par an en moyenne (chargement de l'assureur). Écart entre le meilleur et le pire scénario : 10,80 sans couverture, 5,80 avec. Information : l'indemnité égale la prime à 480 + 2,00 / 0,04 = 530 DJR ; le plafond est atteint à 480 + 5,00 / 0,04 = 605 DJR ; les espérances avec le projet ne sont pas demandées.

**Complément ou substitut ? (0,5 pt)**
- **Ce que fait la couverture** : elle transfère à CORNAVELLE Assurances une partie du risque financier d'un été, contre une prime ; elle réduit la dispersion du coût (de 4,40-15,20 à 6,40-12,20), pour un coût espéré faible (0,20). C'est un instrument de gestion du résultat et de la trésorerie d'une année.
- **Ce qu'elle ne fait pas** : elle ne réduit ni la chaleur dans les salles, ni le risque de panne, ni les pénalités et l'insatisfaction des clients, ni la consommation d'eau ; elle n'améliore aucun indicateur de la grille ARNOVÈRE. Si les étés chauds se répètent, l'assureur relèvera la prime ou le seuil : la couverture ne protège pas contre la tendance, que seul le projet traite sur huit ans.
- **Avec le projet**, les coûts résiduels sont faibles (0,40 à 3,20) : la couverture n'apporte presque plus rien et surcompense dans le scénario C (indemnité de 5,00 pour 3,20 de coûts) ; elle devient un pari sur la météo. La couverture est donc un **complément transitoire** (été 2028 si le projet prend du retard, ou montant par DJR réduit après le projet), pas un **substitut** au projet.

**Limites (0,5 pt).**
- **Risque de base** : l'indice est relevé à Valserde, en Île-de-France, alors que la moitié du coût de 2026 a été supportée par les sites du sud-est. En 2026, la relation moyenne donnait 0,04 × (470 − 270) = 8,00 M€ pour un coût réel de 10,40 (écart 2,40), et le contrat n'aurait rien versé (470 < 480).
- **Seuil et plafond** : la couverture ne paie qu'au-delà de 480 DJR et ne devient rentable qu'au-delà de 530 ; au-delà de 605 DJR, le plafond laisse tout le surcoût à la charge du groupe (10,20 M€ non couverts dans le scénario C).
- **Prime et durée** : prime de 2,00 M€ perdue les étés modérés ; contrat d'un an, renouvelé à un prix revu au vu des étés passés.
- **Contrepartie** : l'indemnité dépend de la solidité de l'assureur ; elle est versée en octobre, sans constat des dommages (rapidité, mais aucun lien avec les pertes réelles).

**Réponses tolérées** : comparaison faite en espérance de coût net sans le tableau complet, si les quatre situations sont commentées ; résultat de la couverture présenté hors prime (indemnité seule), si la prime est ensuite déduite du coût.

**Erreurs fréquentes**
- Calculer l'indemnité sans le plafond (6,80 en C).
- Présenter la couverture comme une réduction du risque physique ou comme une source de profit.
- Chercher à valoriser l'option (exclu : la prime est donnée).
- `JUR-T05` — couverture sans lien avec la performance durable ; `JUR-T13` — limites générales sans les données de 2026.

Références : programme l. 635-639 (assurance des risques climatiques, dérivés climatiques) [V] ; guide p. 80 (risques physiques, rôle de l'assurance et des dérivés climatiques, résultat d'une couverture optionnelle prime donnée, articulation avec la performance durable ; valorisation des options exclue) [V] ; F07 § 5.

---

### 1.8 Dividende demandé par QUIVRANDE Vie (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.8-01 | Taux de distribution 24,29 %, 26,47 %, 29,23 % ; demande 19,20 M€, supplément 7,80 M€, taux de distribution 49,23 % | 0,5 |
| 1.8-02 | Analyse (flux après investissements négatif, dividende financé par la dette, neutralité et frictions, signal et effet cliquet, financement hiérarchique, conflit entre majoritaire et minoritaire) et recommandation | 0,5 |

**Calculs (0,5 pt)** (M€).

| Au titre de | Dividende | Résultat net | Taux de distribution |
|---|---:|---:|---:|
| 2024 | 10,20 | 42,00 | **24,29 %** |
| 2025 | 10,80 | 40,80 | **26,47 %** |
| 2026, proposition du conseil (0,95 €) | 11,40 | 39,00 | **29,23 %** |
| **2026, demande de QUIVRANDE Vie** (1,60 € × 12 000 000) | **19,20** | 39,00 | **49,23 %** |

Supplément demandé : 19,20 − 11,40 = **7,80 M€**. Information : QUIVRANDE Vie recevrait 5,76 M€ au lieu de 3,42 ; avec le supplément, la DFN de fin 2026, majorée du supplément versé en juin 2027, rapportée à l'EBITDA de 2026, passerait de 2,90 à (456,00 + 7,80) / 157,40 = 2,95.

**Analyse et recommandation (0,5 pt).**
- **Le dividende est déjà financé par la dette** : le flux après investissements, intérêts et loyers est de − 39,80 M€ en 2026, et le plan prévoit de poursuivre les extensions au même rythme jusqu'en 2029 (150 à 160 M€ par an en 2025 et 2026, hors adaptation et rachat de TORVENDAL), au-delà du flux d'activité après intérêts et loyers. Chaque euro distribué en plus est emprunté. L'effet sur l'endettement est faible (2,95 au lieu de 2,90), mais l'engagement d'en distribuer la moitié chaque année l'est moins.
- **Neutralité et frictions** : selon Modigliani et Miller (1961), en marché parfait, la politique de dividende ne change pas la valeur, l'actionnaire pouvant céder des titres pour se créer un revenu. Ici, les actions ne sont pas cotées : QUIVRANDE Vie ne peut pas « fabriquer » son dividende et doit servir des revenus réguliers à ses assurés ; c'est un conflit entre l'actionnaire majoritaire, qui décide, et un minoritaire sans liquidité (théorie de l'agence, Jensen et Meckling, 1976). À l'inverse, la famille applique le financement hiérarchique (Myers et Majluf, 1984) : l'autofinancement avant la dette et avant toute émission d'actions.
- **Signal et effet cliquet** : le dividende augmente de 0,05 € par an depuis 2019 ; passer à 1,60 € puis à 50 % du résultat créerait un niveau difficile à maintenir pendant le pic d'investissement ; une baisse ultérieure serait lue comme un signal négatif (Lintner, 1956, effet cliquet ; signal coûteux au sens de Spence, 1973). Avec une rentabilité économique en baisse (5,09 %), réinvestir n'est justifié que si les nouveaux sites se remplissent : l'argument de la famille suppose des projets créateurs de valeur.
- **Recommandation** : refuser 50 % du résultat dès 2026, mais reconnaître le besoin de revenu régulier de l'assureur : par exemple un dividende de 1,20 € au titre de 2026 (14,40 M€, 36,92 %), puis une progression régulière inscrite dans un accord entre les associés, liée à l'endettement (DFN / EBITDA) et au flux après investissements, avec un rendez-vous sur la liquidité de la participation de QUIVRANDE Vie (rachat d'une partie par la famille ou par la société) ; la décision revient à l'assemblée du 17 juin 2027.

**Réponses tolérées** : toute recommandation argumentée (maintien de 0,95 €, compromis ou acceptation encadrée) qui s'appuie sur les besoins d'investissement, l'endettement et les signaux ; taux de distribution calculés sur le dividende versé dans l'année (10,80 / 39,00 = 27,69 % en 2026), si la convention est annoncée.

**Erreurs fréquentes**
- Citer Modigliani et Miller pour conclure que le dividende est sans importance, sans voir que les titres ne sont pas cotés.
- Raisonner sur le seul résultat net, sans le flux de trésorerie après investissements.
- `JUR-I04` — revenu immédiat et renforcement des fonds propres non opposés ; `JUR-T14` — théories du dividende mal connues.

Références : programme l. 542-546 (effets informationnels du dividende, signal, effet cliquet, neutralité) [V] ; guide p. 67-68 (dividende, signal, effet cliquet, frictions ; démonstration du modèle exclue) [V] ; F05 § 2 ; F10 (Modigliani et Miller, 1961 ; Spence, 1973 ; Lintner, 1956 ; Myers et Majluf, 1984 ; Jensen et Meckling, 1976).
