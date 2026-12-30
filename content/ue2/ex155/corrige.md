# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 155 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F06 marchés financiers, finance comportementale et innovations, F07 risques de taux et de change et trésorerie, F08 gouvernance, ESG et financements durables, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels avant et après impôt du crédit-bail, de l'emprunt, de l'obligation sociale et du placement privé ordinaire ; valeurs de l'obligation selon le taux ; intérêts sans et avec centralisation, soldes nets et gain ; swap à départ différé dans les deux scénarios ; position en francs suisses, vente à terme et option de vente ; bêtas, décomposition du risque, alpha, trois répartitions de deux supports, ratios de Sharpe et de Treynor ; barème, liste noire, hors-programme ; interpolations, structure financière, offre de la fintech, créances et placements, swaption, comparaisons de change et rentabilités exigées vérifiées par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un décaissement annuel erroné du crédit-bail repris dans l'interpolation, un solde net erroné repris dans le gain de la centralisation, un cours à terme erroné repris dans la comparaison avec l'option, ou un écart-type erroné repris dans le ratio de Sharpe).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Crédit-bail ou emprunt, structure financière, obligation sociale et subventions, théories du financement, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 4 |
| 2.2 Financement direct ou intermédié ; initiation de paiement, agrégation des comptes et nouveaux acteurs | `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle ; `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 2 |
| 2.3 Centralisation des soldes ; créances sur les caisses et placement des avances | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement | 2 |
| 2.4 Exposition, valeur de l'obligation et taux ; swap à départ différé et swaption payeuse | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3 |
| 2.5 Franc suisse : position, cours à terme, techniques internes, vente à terme et option | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| 2.6 Épargne salariale : MEDAF, risque systématique et spécifique, corrélation, trois répartitions | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 3 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 4 points (7.2.a = 1,5 avec 2.1-01 à 2.1-03 ; 7.2.b = 0,5 avec 2.1-04 ; 7.2.c = 1,5 avec 2.1-05 à 2.1-07 ; 7.2.d = 0,5 avec 2.1-08) ; 5.1 = 0,5 point (5.1.a avec 2.2-01) ; 5.4 = 1,5 point (5.4.a = 1 avec 2.2-02 et 2.2-03 ; 5.4.b = 0,5 avec 2.2-04) ; 6.1 = 2 points (6.1.a = 1 avec 2.3-01 et 2.3-02 ; 6.1.b = 1 avec 2.3-03 et 2.3-04) ; 6.2 = 3 points (6.2.a = 1 avec 2.4-01 et 2.4-02 ; 6.2.b = 0,5 avec 2.4-03 ; 6.2.c = 1,5 avec 2.4-04 à 2.4-06) ; 6.3 = 3 points (6.3.a = 0,5 avec 2.5-01 ; 6.3.b = 0,5 avec 2.5-02 ; 6.3.c = 0,5 avec 2.5-03 ; 6.3.d = 1,5 avec 2.5-04 à 2.5-06) ; 5.2 = 0,5 point (5.2.b avec 2.6-01) ; 5.3 = 2,5 points (5.3.a = 0,5 avec 2.6-02 ; 5.3.b = 0,5 avec 2.6-03 ; 5.3.c = 1,5 avec 2.6-04 à 2.6-06). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les six questions se traitent indépendamment les unes des autres ; la question 2.6 arrive en fin de dossier et ne doit pas être sacrifiée faute de temps (`JUR-T15`).

Frontière du programme. Les conditions du crédit-bail, de l'emprunt, de l'obligation sociale, des subventions, de l'offre de QUIVERLANE, de la convention de trésorerie, de la cession de créances, des placements, du swap et des options sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendus (exclusions de 6.1 et 7.2) ; la présentation de la dette du crédit-bail dans les comptes consolidés est donnée et n'a pas à être justifiée. Les primes de la swaption et de l'option de change sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). Le coefficient de corrélation des deux supports est fourni, chaque répartition ne compte que deux supports et aucune frontière n'est tracée (exclusions de 5.3). Le dossier finance le plan de 36,00 M€ au niveau de BERCELINE, actionnariat inchangé : ni la valeur du groupe, ni l'acquisition de GALOUVIN, ni les décisions du début de 2027 ne sont attendues.

---

### 2.1 Crédit-bail ou emprunt, obligation sociale et subventions, théories du financement (4 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | A : flux 0 = 20,00 − 1,00 = **19,00** ; décaissement annuel après impôt 2,06 × 0,75 + 18,00 / 12 × 25 % = 1,545 + 0,375 = **1,92** ; l'année 12, 1,92 + (2,00 − 1,00) = **2,92** ; valeur actuelle à 4,00 % **18,6439** ; VAN **− 0,2154** à 3,50 % (19,2154 fournie) et **+ 0,3561** à 4,00 % ; coût après impôt **3,69 %** (4,83 % avant impôt, fourni) | 0,5 |
| 2.1-02 | B : annuité 20,00 × 4,10 % / (1 − 1,041^−12) = **2,1434** ; flux 0 avant impôt 19,70, après impôt 19,70 + 25 % × 0,30 = **19,775** ; VAN **− 0,3161** à 3,00 % (20,0911 fournie) et **+ 0,2798** à 3,50 % (19,4952 fournie) ; coût après impôt **3,27 %** (4,36 % avant impôt, fourni ; 4,10 % × 0,75 = 3,08 % sans frais) | 0,5 |
| 2.1-03 | Écart de **0,42 point** après impôt (0,47 point avant impôt) en faveur de B, soit de l'ordre de 0,08 M€ par an sur 20,00 M€ ; explication : taux implicite plus élevé (4,83 % contre 4,36 % avant impôt) : le crédit-bailleur fait construire, porte la propriété et se rémunère en conséquence ; dépôt de 1,00 M€ immobilisé sans intérêt ; la déduction de la totalité des loyers, part des terrains comprise, réduit un peu l'écart après impôt ; B demande une hypothèque et 0,30 M€ de frais ; avantages non chiffrés du crédit-bail (100 % du programme, suivi des chantiers, aucune autre garantie) à mettre en regard | 0,5 |
| 2.1-04 | Avant : DFN **80,00**, **4,71** fois l'EBITDA, **1,38** fois les capitaux propres ; pro forma : dettes financières **128,00** dans les deux combinaisons ; trésorerie **13,40** (combinaison 1) ou **14,40** (combinaison 2) ; DFN **114,60** ou **113,60** ; **6,74** ou **6,68** fois l'EBITDA ; **1,98** ou **1,96** fois les capitaux propres ; pour le commentaire (non exigé), avec l'EBITDA des nouvelles crèches à maturité, 5,46 ou 5,41 ; commentaire : le choix A ou B change peu la structure en IFRS (la dette du crédit-bail est présentée avec les dettes locatives), seuls le dépôt et les garanties diffèrent ; levier élevé, porté surtout par les locations ; le plan n'est soutenable qu'avec l'EBITDA des ouvertures et l'étalement des décaissements | 0,5 |
| 2.1-05 | C : flux 0 avant impôt 12,00 × (99,50 % − 0,40 %) = **11,892**, après impôt 11,892 + 25 % × 0,108 = **11,919** ; décaissement annuel 0,54 + 0,012 = 0,552, soit **0,414** après impôt, **12,414** l'année 7 ; valeur actuelle à 4,00 % **11,6039** ; VAN **− 0,0443** à 3,50 % et **+ 0,3151** à 4,00 % ; coût après impôt **3,56 %** (4,75 % avant impôt, fourni), soit **0,06 point** de moins que le placement privé ordinaire (3,62 %) | 0,5 |
| 2.1-06 | Obligation sociale : titre de dette dont les fonds sont affectés à des projets sociaux, avec publication d'indicateurs d'impact vérifiés ; avantages pour BERCELINE : taux fixe sur 7 ans, remboursement in fine qui préserve la trésorerie pendant les ouvertures, accès sans notation à des investisseurs institutionnels, diversification des prêteurs, petite économie de coupon (0,024 M€ par an), cohérence avec le projet social et avec le fonds à impact ; limites : économie après frais ramenée à 0,06 point après impôt (0,20 point de coupon), engagement de publier un objectif de 30 % de familles modestes sous des prix encadrés, risque de réputation en cas d'écart (accusation d'affichage social), échéance unique de 12,00 M€ en 2034, petite taille, liquidité faible pour les porteurs | 0,5 |
| 2.1-07 | Subventions : 2,40 M€ (**6,67 %** du plan), ressource non remboursable ni rémunérée, qui réduit l'investissement net (de l'ordre de 0,11 M€ d'intérêts évités par an au coût de C) et n'est pas une dette ; conditions : agrément avant les travaux (délai de six à neuf mois, risque sur le calendrier de 2027), maintien de l'accueil pendant 10 ans (rigidité : remboursement en cas de fermeture, alors qu'un établissement peut devenir déficitaire), accueil de familles orientées par la caisse ; dépendance aux budgets publics ; coût administratif ; cohérence avec l'indicateur de l'obligation sociale | 0,5 |
| 2.1-08 | Financement hiérarchique (Myers et Majluf, 1984) : trésorerie (1,60 M€), puis dette (A ou B et C), aucune émission d'actions, ordre renforcé par le refus des fondatrices (48 % à elles deux face aux 40 % du fonds) et par l'asymétrie d'information d'une société non cotée ; théorie du compromis (Myers, 1977) : économie d'impôt sur les intérêts contre coûts de difficultés financières, à un niveau de levier déjà élevé mais avec des recettes récurrentes et un BFR négatif ; approche partenariale (Freeman, 1984) : caisses, familles, fonds à impact associés au financement ; coûts d'agence avec les prêteurs (Jensen et Meckling, 1976) : hypothèque, propriété du crédit-bailleur, engagements de publication ; recommandation argumentée, par exemple la **combinaison 2** (B + C + subventions + trésorerie) | 0,5 |

**Coût actuariel du crédit-bail (item 2.1-01, M€).** Le coût est le taux qui égalise le montant obtenu à la date 0 et la valeur actuelle des décaissements après impôt (annexe 2.10). BERCELINE obtient l'usage de bâtiments de 20,00 M€ sans les payer, mais verse un dépôt de garantie de 1,00 M€ : flux 0 = **19,00**. Chaque année, elle paie un loyer de 2,06, déductible : 2,06 × 0,75 = 1,545 ; elle perd en outre l'économie d'impôt qu'elle aurait obtenue en amortissant les constructions si elle les avait achetées : 18,00 / 12 × 25 % = 0,375. Décaissement annuel après impôt : **1,92**. L'année 12, elle lève l'option à 2,00, dont 1,00 déjà versé par le dépôt : **2,92**.

| Taux | Valeur actuelle des décaissements après impôt | VAN (19,00 − valeur actuelle) |
|---|---:|---:|
| 3,50 % | 19,2154 (fournie) | **− 0,2154** |
| 4,00 % | 1,92 × [1 − 1,04^−12] / 0,04 + 1,00 × 1,04^−12 = 1,92 × 9,3851 + 0,6246 = **18,6439** | **+ 0,3561** |

Coût après impôt = 3,50 % + 0,50 % × 0,2154 / (0,2154 + 0,3561) = **3,69 %** (4,83 % avant impôt).

**Coût actuariel de l'emprunt (item 2.1-02, M€).** Annuité = 20,00 × 0,041 / (1 − 1,041^−12) = **2,1434**. Flux 0 : 20,00 − 0,30 = 19,70 avant impôt ; après impôt, les frais déductibles à la date 0 rapportent 0,075 : **19,775**. Décaissement après impôt de chaque année = annuité − 25 % × intérêts.

| Année | Capital dû en début d'année | Intérêts (4,10 %) | Amortissement | Décaissement après impôt |
|---|---:|---:|---:|---:|
| 1 | 20,0000 | 0,8200 | 1,3234 | 1,9384 |
| 2 | 18,6766 | 0,7657 | 1,3777 | 1,9520 |
| 3 | 17,2989 | 0,7093 | 1,4342 | 1,9661 |
| … | … | … | … | … |
| 11 | 4,0369 | 0,1655 | 1,9779 | 2,1020 |
| 12 | 2,0590 | 0,0844 | 2,0590 | 2,1223 |

À 3,00 % : valeur actuelle fournie 20,0911, VAN = 19,775 − 20,0911 = **− 0,3161** ; à 3,50 % : 19,4952, VAN = **+ 0,2798**. Coût après impôt = 3,00 % + 0,50 % × 0,3161 / (0,3161 + 0,2798) = **3,27 %**. Sans les frais, le coût après impôt serait de 4,10 % × 0,75 = 3,08 % : les frais ajoutent environ 0,19 point par an. Le tableau complet n'est pas exigé, puisque les valeurs actuelles sont fournies.

| Coût | A – Crédit-bail | B – Emprunt | Écart A − B |
|---|---:|---:|---:|
| Avant impôt (fourni) | 4,83 % | 4,36 % | 0,47 point |
| Après impôt | **3,69 %** | **3,27 %** | **0,42 point** |

**Écart (item 2.1-03).** Le crédit-bail coûte environ 0,4 point de plus après impôt, soit de l'ordre de 0,08 M€ par an sur 20,00 M€. Son taux implicite avant impôt (4,83 %) dépasse celui de l'emprunt (4,36 %, frais compris) : le crédit-bailleur fait construire, porte la propriété et le risque des chantiers et se rémunère en conséquence ; le dépôt de garantie, sans intérêt, renchérit le contrat. La déduction de la totalité des loyers, part des terrains comprise, réduit un peu l'écart après impôt (0,42 point contre 0,47). L'emprunt est moins cher, mais exige une hypothèque de premier rang (les bâtiments ne pourront plus garantir un autre crédit) et 0,30 M€ de frais. Les avantages non chiffrés du crédit-bail (suivi des chantiers, aucune garantie supplémentaire, pas de compétence immobilière à acquérir) doivent être mis en regard de l'écart de coût.

**Structure financière (item 2.1-04, M€).** Avant le plan : DFN = 96,00 − 16,00 = **80,00**, soit 4,71 fois l'EBITDA et 1,38 fois les capitaux propres (18,00 hors dettes locatives). Financement du plan : 20,00 (A ou B) + 12,00 (C) + 2,40 (subventions) + **1,60** de trésorerie = 36,00.

| Pro forma au 31/12/2026 | Combinaison 1 (A) | Combinaison 2 (B) |
|---|---:|---:|
| Dettes financières : 96,00 + 20,00 + 12,00 | **128,00** | **128,00** |
| Trésorerie : 16,00 − 1,60 (− 1,00 de dépôt pour A) | **13,40** | **14,40** |
| Dette financière nette | **114,60** | **113,60** |
| DFN / EBITDA de 2026 (17,00) | **6,74** | **6,68** |
| DFN / capitaux propres (58,00) | **1,98** | **1,96** |
| Pour le commentaire (non exigé) : DFN / EBITDA à maturité (17,00 + 4,00) | 5,46 | 5,41 |

La dette nette augmente d'environ 34 M€ quelle que soit la source des bâtiments : le crédit-bail n'allège pas le bilan consolidé, puisque sa dette est présentée avec les dettes locatives ; il consomme même 1,00 M€ de trésorerie par le dépôt. Une lecture « hors locations », pratiquée par certains prêteurs, ferait disparaître la dette du crédit-bail des ratios : ce n'est qu'une présentation, la charge des loyers étant bien réelle. Le levier est élevé (près de deux fois les capitaux propres), mais il est porté pour l'essentiel par des locations, dont les loyers sont réguliers. Le plan reste soutenable à trois conditions : l'étalement des décaissements jusqu'en 2029, qui étale aussi la dette ; l'EBITDA des 24 crèches à maturité, qui ramène le rapport vers 5,4 ; et le maintien d'une trésorerie suffisante, alors que celle de BERCELINE dépend des avances des employeurs (BFR négatif). Les déterminants de la structure sont donc ici la nature des actifs (locaux loués, bâtiments hypothécables), la régularité des recettes et le refus de toute dilution.

**Coût de l'obligation sociale (item 2.1-05, M€).** Flux 0 avant impôt : 12,00 × (0,995 − 0,004) = **11,892** ; la décote (0,06) et les frais (0,048), soit 0,108, déductibles à la date 0, rapportent 0,027 : **11,919** après impôt. Décaissement annuel : coupon 0,54 + vérification 0,012 = 0,552, soit **0,414** après impôt ; l'année 7, avec le remboursement, **12,414**.

À 4,00 % : 0,414 × [1 − 1,04^−7] / 0,04 + 12,00 × 1,04^−7 = 0,414 × 6,0021 + 9,1190 = **11,6039**, VAN = **+ 0,3151** ; à 3,50 % (11,9633 fournie), VAN = **− 0,0443**. Coût après impôt = 3,50 % + 0,50 % × 0,0443 / (0,0443 + 0,3151) = **3,56 %** (4,75 % avant impôt), contre 3,62 % pour un placement privé ordinaire.

**L'obligation sociale et les subventions comme outils de financement (items 2.1-06 et 2.1-07).** Une obligation sociale est une obligation ordinaire dont le produit est affecté à des projets sociaux ; l'émetteur publie l'emploi des fonds et des indicateurs d'impact, vérifiés par un tiers (F08 § 5.1). Elle se distingue d'un financement indexé sur des objectifs, dont le coût varie selon les résultats : ici, un écart à l'objectif n'a aucune conséquence financière.
- **Intérêts** : un taux fixe sur 7 ans, sans amortissement pendant les ouvertures ; un accès, sans notation ni offre au public, à des investisseurs qui cherchent des actifs à objectif social ; une diversification au-delà de la Banque CORMELIÈRE ; une économie de coupon de 0,20 point (0,024 M€ par an) ; la cohérence avec le projet du groupe, avec AUBELIANE et avec les employeurs réservataires.
- **Limites** : l'économie est presque absorbée par les frais d'arrangement et de vérification (0,06 point après impôt) ; l'objectif de 30 % de places pour des familles modestes, publié chaque année, pèse sur le chiffre d'affaires si les prix sont encadrés ; un écart public exposerait le groupe à un reproche d'affichage social ; 12,00 M€ seront à refinancer en 2034 ; les titres sont peu liquides pour les porteurs.

Les **subventions** des caisses (2 400 € × 1 000 places = **2,40 M€**, 6,67 % du plan) sont une ressource sans intérêt ni remboursement si les conditions sont tenues : au coût de C, elles évitent de l'ordre de 0,11 M€ d'intérêts par an et réduisent l'investissement net sans accroître la dette. Leurs limites tiennent aux conditions : l'agrément avant les travaux et un délai de six à neuf mois, qui menacent le calendrier de 2027 ; l'obligation de maintenir l'accueil 10 ans, qui rend une fermeture coûteuse ; l'accueil de familles orientées par la caisse ; la dépendance aux budgets publics ; le coût administratif des dossiers. Elles relèvent des financements publics que le programme range parmi les nouveaux outils, et renforcent le même objectif social que l'obligation.

**Théories du financement et recommandation (item 2.1-08).** Le financement hiérarchique de Myers et Majluf (1984) explique l'ordre retenu : trésorerie (1,60 M€), puis dette, et aucune émission d'actions. Pour une société non cotée, l'asymétrie d'information entre les associés et de nouveaux investisseurs rendrait une augmentation de capital coûteuse ; surtout, les fondatrices, qui ne détiennent que 48 % à elles deux face aux 40 % du fonds, refusent toute dilution, et le fonds ne veut pas réinvestir. La théorie du compromis (Myers, 1977) met en balance l'économie d'impôt sur les intérêts et les coûts de difficultés financières : le levier de BERCELINE est déjà élevé, mais ses recettes sont récurrentes (places réservées facturées d'avance) et ses charges, surtout salariales, sont prévisibles ; l'endettement supplémentaire reste acceptable si l'EBITDA des ouvertures se matérialise. L'obligation sociale et les subventions associent au financement les parties prenantes du groupe (Freeman, 1984) : caisses, familles, employeurs, fonds à impact. Enfin, les garanties répondent aux coûts d'agence entre associés et prêteurs (Jensen et Meckling, 1976) : propriété conservée par le crédit-bailleur, hypothèque de la banque, publication d'indicateurs pour les porteurs de l'obligation.

Recommandation possible : **la combinaison 2**, emprunt de 20,00 M€, obligation sociale de 12,00 M€, subventions de 2,40 M€ et 1,60 M€ de trésorerie. L'emprunt coûte 0,42 point de moins que le crédit-bail, rend BERCELINE propriétaire de ses murs et la protège des hausses de loyers (souhait de la directrice générale) ; l'obligation sociale apporte un taux fixe in fine et de nouveaux prêteurs ; les subventions réduisent le besoin. Elle suppose de déposer les dossiers d'agrément sans attendre et d'accepter l'hypothèque. La combinaison 1 est défendable si la direction ne veut pas porter la construction et préfère payer environ 0,08 M€ par an pour un financement complet sans hypothèque.

**Réponses tolérées** : coûts de 3,7 %, 3,3 % et 3,6 % ; coûts obtenus à la calculatrice financière sans interpolation (3,69 %, 3,26 % et 3,56 %) ; frais d'origine non déduits fiscalement, s'il le signale ; DFN rapportée aux capitaux propres en % (137,93 %, 197,59 %, 195,86 %) ; dépôt de garantie laissé dans la trésorerie, s'il le signale ; dette du crédit-bail retenue pour 19,00 M€ (montant financé net du dépôt), s'il le signale ; recommandation de la combinaison 1 si le coût, les garanties et la propriété sont discutés.

**Erreurs fréquentes**
- Oublier l'économie d'impôt perdue sur les amortissements, ou la calculer sur les terrains ; oublier le dépôt de garantie dans le flux 0 ou son imputation sur la levée de l'option (`JUR-T04`).
- Croire que le crédit-bail allège la dette au bilan consolidé : sa dette est présentée avec les dettes locatives.
- Présenter l'obligation sociale comme un financement dont le coupon dépend de l'atteinte des objectifs ; oublier les frais annuels de vérification.
- Citer les théories sans les appliquer au refus de dilution des fondatrices et à la position du fonds (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel, tableau d'emprunt) [S] ; F07 § 4.2 (financements : emprunt bancaire, crédit-bail, emprunt obligataire, coût, garanties, maturité) [S] ; F08 § 5.1 et § 5.3 (obligations sociales, affectation des fonds, coût et intérêt d'un financement durable) [S] ; F10, lignes « Myers et Majluf (1984) », « Myers (1977) », « Jensen et Meckling (1976) » et « Freeman (1984) » [V programme] ; programme 7.2.a à 7.2.d, dont les financements publics (subventions) en 7.2.c, guide p. 81-82 [V].

---

### 2.2 Financement direct ou intermédié ; initiation de paiement, agrégation des comptes et nouveaux acteurs (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Crédit-bail et emprunt : financements **intermédiés** (le crédit-bailleur et la banque prêtent sur leur bilan, analysent le risque, prennent des garanties, relation de long terme) ; obligation sociale : financement **direct** (titres de dette souscrits par des investisseurs institutionnels, la banque n'étant qu'arrangeur), sous la forme d'un placement privé qui permet à une société non cotée et non notée d'y accéder ; subventions : financement public, ni marché ni banque ; le choix dépend de la taille, de la notoriété et de la notation | 0,5 |
| 2.2-02 | Opérations : 3 600 × 12 = 43 200 ; frais de prélèvement évités **15 120 €**, rejets évités 864 × 15 = **12 960 €**, temps économisé 18 000 € ; abonnement 24 000 € et frais des virements **8 640 €** ; gain net **13 440 €** par an si toutes les familles adoptent le service, **3 720 €** si la moitié l'adopte ; commentaire : montant faible à l'échelle du groupe, très sensible à l'adoption ; l'intérêt est surtout qualitatif | 0,5 |
| 2.2-03 | Ce qui change : paiement initié par la famille depuis sa banque, instantané et certain (fin des rejets et de la gestion des mandats) ; vue quotidienne des 14 comptes ; prévision par un algorithme d'apprentissage qui détecte plus tôt les besoins et les excédents (utile pour la centralisation et les placements) ; risques : sécurité et cyber (accès aux comptes du groupe), dépendance à une entreprise jeune, consentement et données des familles, adoption inégale, algorithme opaque et peu fiable face à un événement absent de l'historique (le retard des caisses), réversibilité | 0,5 |
| 2.2-04 | Rôle des nouveaux acteurs : prestataires agréés qui s'intercalent entre le client et sa banque en s'appuyant sur l'accès aux comptes que les banques doivent leur ouvrir avec le consentement du client ; ils captent l'interface et les données sans tenir les comptes ni prêter ; pression sur les frais ; réaction des banques (offre gratuite mais limitée à leurs comptes, partenariats, rachats) ; pour BERCELINE : comparer les offres, vérifier la solidité et l'agrément de QUIVERLANE, prévoir la réversibilité, garder la banque pour le crédit | 0,5 |

**Financement direct ou intermédié (item 2.2-01).** Le crédit-bail et l'emprunt sont des **financements intermédiés** : la société de crédit-bail et la banque collectent des ressources et prêtent sur leur bilan ; elles produisent une information privée sur BERCELINE, supportent le risque de crédit et le maîtrisent par des garanties (propriété des bâtiments, hypothèque) (F06 § 1). L'obligation sociale est un **financement direct** : BERCELINE émet des titres de dette souscrits par des investisseurs institutionnels ; la rémunération est fixée par référence au marché et l'émetteur s'engage à informer les porteurs ; la Banque CORMELIÈRE n'est qu'arrangeur. Le placement privé, auprès de trois investisseurs, permet à une société non cotée et non notée d'accéder au marché sans offre au public. Les subventions sont un financement public, sans contrepartie de rémunération. Le choix entre les deux voies dépend de la taille, de la notoriété et de la notation de l'entreprise (guide p. 72) : BERCELINE reste surtout financée par les intermédiaires, et l'obligation sociale ouvre une première porte vers le marché.

**L'offre de QUIVERLANE (items 2.2-02 et 2.2-03, euros).**

| Élément | Toutes les familles | La moitié des familles |
|---|---:|---:|
| Frais de prélèvement évités : 43 200 × 0,35 | 15 120 | 7 560 |
| Rejets évités : 43 200 × 2 % × 15 | 12 960 | 6 480 |
| Temps économisé | 18 000 | 18 000 |
| Abonnement | − 24 000 | − 24 000 |
| Frais des virements initiés : 43 200 × 0,20 | − 8 640 | − 4 320 |
| **Gain annuel net** | **13 440** | **3 720** |

Le gain est faible à l'échelle d'un groupe de 124 M€ de chiffre d'affaires et dépend fortement de l'adoption par les familles : l'abonnement est un coût fixe. L'intérêt de l'offre est surtout ailleurs.
- **Initiation de paiement** : la famille donne elle-même l'ordre de virement depuis l'application de sa banque, à laquelle QUIVERLANE se connecte avec son consentement ; le paiement est instantané et ne peut pas être rejeté faute de provision ; BERCELINE n'a plus de mandats de prélèvement à gérer.
- **Agrégation des comptes** : la trésorière voit chaque jour les quatorze comptes, dans quatre banques et deux pays ; elle peut décider plus tôt des virements, des placements et du recours au découvert.
- **Prévision automatisée** : l'algorithme apprend les régularités des encaissements (facturation semestrielle des employeurs, versements des caisses) et des décaissements (salaires) et prévoit les soldes à treize semaines ; le trésorier passe du rapprochement à l'analyse.
- **Risques** : une société créée en 2023 aurait accès à tous les comptes du groupe (cyberattaque, fraude, continuité si elle disparaît) ; les données bancaires des familles demandent leur consentement et une protection stricte ; certaines familles préfèrent le prélèvement ; l'algorithme est opaque et se fonde sur le passé : il n'aurait pas prévu le retard des caisses dû à leur changement de système ; sortir du service doit rester possible.

**Le rôle des nouveaux acteurs (item 2.2-04).** QUIVERLANE est une fintech de paiement : elle ne tient pas les comptes et ne prête pas, mais s'intercale entre le client et ses banques en utilisant l'accès aux comptes que la réglementation européenne des services de paiement ouvre aux prestataires agréés, avec le consentement du titulaire (ouverture des données bancaires, dite « open banking ») [S]. Elle capte ainsi la relation quotidienne et les données, ce qui fait pression sur les frais de paiement et sur la place des banques. Les banques réagissent par leurs propres services (l'écran gratuit de la Banque CORMELIÈRE, limité à ses comptes, ne répond pas au besoin d'un groupe multibancaire), par des partenariats ou des rachats de fintechs (F06 § 6). Pour BERCELINE, la banque reste indispensable pour le crédit, la centralisation et les couvertures, alors que la fintech peut améliorer les paiements et la visibilité : il faut comparer les offres, vérifier l'agrément et la solidité financière de QUIVERLANE, encadrer par contrat la sécurité, la continuité et la réversibilité. Une fintech agréée est aussi assujettie aux obligations de vigilance contre le blanchiment, ce qui sécurise mais alourdit l'entrée des familles.

**Réponses tolérées** : classement de l'obligation sociale comme « financement de marché » ou « désintermédiation partielle » ; gain net présenté sans le temps économisé, s'il est discuté à part ; mention de la directive européenne sur les services de paiement, sans développement juridique ; mention d'autres nouveaux acteurs (plateformes de financement participatif) si elle est reliée au cas.

**Erreurs fréquentes**
- Classer le crédit-bail comme un financement direct au motif qu'il n'est pas un prêt.
- Décrire la technologie sans dire ce qu'elle change pour BERCELINE et pour les familles (`JUR-T13`, `JUR-M02`).
- Oublier que le gain dépend de l'adoption par les familles, l'abonnement étant fixe.

**Références** : F06 § 1 (financement direct et indirect, choix selon la taille et la notation) [S, V guide p. 72] ; F06 § 6 (fintechs, IA en finance : prévision de trésorerie, risques des algorithmes) [S] ; programme 5.1.a, 5.4.a et 5.4.b [V] ; guide p. 51 [V].

---

### 2.3 Centralisation des soldes ; créances sur les caisses et placement des avances (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Sans centralisation : BERCELINE Île-de-France **3 271 − 23 000 + 2 831 − 25 278 = − 42 176 €** ; BERCELINE Méditerranée **− 10 631 − 13 289 − 10 516 − 15 773 = − 50 209 €** ; groupe avec BERCELINE SAS (− 21 316 €, fourni) : **− 113 700 €** | 0,5 |
| 2.3-02 | Soldes nets : **+ 4 000 000 ; − 4 000 000 ; + 3 000 000 ; − 4 800 000** ; intérêts **+ 20 444 − 38 844 + 15 167 − 46 107 = − 49 340 €** ; frais 7 200 € ; total **− 56 540 €** ; gain **57 160 €** ; conditions : convention de trésorerie, avances internes rémunérées aux conditions de marché, accord et information des dirigeants des filiales, outil de gestion ; limites : BERCELINE Méditerranée financée en permanence par les autres, perte d'autonomie, dépendance à une seule banque, BERCELINE Suisse exclue, gain qui dépend des soldes prévus | 0,5 |
| 2.3-03 | Créances : cession 36 000 + 5 400 = **41 400 €** (taux effectif **4,60 %**) ; découvert 45 000 + 5 400 = **50 400 €** (**5,60 %**) ; attente financée par les avances : manque à gagner 3 600 000 × 2,25 % × 90 / 360 = **20 250 €** ; la solution la moins coûteuse est d'attendre, les avances couvrant les 90 jours de retard ; la cession reste un recours si les avances étaient nécessaires ailleurs | 0,5 |
| 2.3-04 | Placements de 6 000 000 € sur 150 jours : compte à terme **57 500 €**, fonds monétaire **56 250 €**, titres de DORSAMBRE **68 750 €**, mais limités à 2 000 000 € (**22 917 €**) ; proposition cohérente, par exemple 2 000 000 € en titres de DORSAMBRE, 400 000 € sur le compte à terme (**3 833 €**), 3 600 000 € disponibles pour couvrir le retard puis placés 60 jours dans le fonds monétaire (**13 500 €**), soit **40 250 €**, contre 19 850 € net avec la cession des créances (écart **20 400 €**) ; le compte à terme ne convient pas aux sommes qui peuvent être retirées avant l'échéance | 0,5 |

**Intérêts sans centralisation (item 2.3-01, euros).** Intérêts = solde × taux × jours / 360 (taux du découvert pour un solde débiteur, 0,80 % pour un solde créditeur).

| Société | 3e trim. 2027 | 4e trim. 2027 | 1er trim. 2028 | 2e trim. 2028 | Total |
|---|---:|---:|---:|---:|---:|
| BERCELINE SAS (fourni) | | | | | − 21 316 |
| BERCELINE Île-de-France | + 3 271 | − 23 000 | + 2 831 | − 25 278 | **− 42 176** |
| BERCELINE Méditerranée | − 10 631 | − 13 289 | − 10 516 | − 15 773 | **− 50 209** |
| **Groupe** | | | | | **− 113 700** |

Le total du groupe est la somme des montants non arrondis ; la somme des montants arrondis (− 113 701 €) est acceptée.

**Avec la centralisation (item 2.3-02, euros).**

| | 3e trim. 2027 | 4e trim. 2027 | 1er trim. 2028 | 2e trim. 2028 | Total |
|---|---:|---:|---:|---:|---:|
| Solde net des trois sociétés | + 4 000 000 | − 4 000 000 | + 3 000 000 | − 4 800 000 | |
| Intérêts (2,00 % ou 3,80 %) | + 20 444 | − 38 844 | + 15 167 | − 46 107 | **− 49 340** |
| Frais | − 1 800 | − 1 800 | − 1 800 | − 1 800 | − 7 200 |
| **Total avec centralisation** | | | | | **− 56 540** |

Gain = − 56 540 − (− 113 700) = **57 160 €** par an : la charge nette du groupe est divisée par deux. Le gain vient de la compensation des soldes de sens opposé (un excédent rémunéré à 0,80 % ne finance plus un découvert à 5,00 %) et des meilleures conditions du compte centralisateur, obtenues grâce au volume.

**Conditions et limites.** La centralisation physique suppose une convention de trésorerie entre les trois sociétés, qui fixe la rémunération des avances internes à des conditions de marché, l'accord des dirigeants de chaque filiale et un outil de suivi des positions de chacune (l'agrégation de QUIVERLANE serait utile). Ses limites : BERCELINE Méditerranée, débitrice toute l'année, serait financée en permanence par les autres, ce qui doit être rémunéré et suivi ; ses dirigeants perdent la main sur leur trésorerie, ceux de l'Île-de-France demandent une rémunération de leurs excédents qui réduit le gain ; le groupe dépend d'une seule banque ; BERCELINE Suisse, en francs suisses, reste hors du dispositif ; le gain repose sur des soldes prévus. Les aspects juridiques et fiscaux ne sont pas attendus.

**Créances sur les caisses (item 2.3-03, euros).**

| Solution | Intérêts | Commissions | Coût | Taux effectif |
|---|---:|---:|---:|---:|
| Cession à la banque : 3 600 000 × 4,00 % × 90 / 360 | 36 000 | 0,15 % : 5 400 | **41 400** | **4,60 %** |
| Découvert : 3 600 000 × 5,00 % × 90 / 360 | 45 000 | 3 × 0,05 % : 5 400 | **50 400** | **5,60 %** |
| Attente : intérêts perdus dans le fonds monétaire | — | — | **20 250** | 2,25 % |

Le retard des caisses accroît temporairement le BFR. Le groupe dispose, pendant 150 jours, de 6 000 000 € d'avances des employeurs : les employer à couvrir les 90 jours de retard coûte seulement le placement perdu, deux fois moins que la cession. La cession de créances, garantie par des débiteurs publics sûrs, reste la meilleure solution externe et un recours si le retard se prolongeait au-delà du 29 novembre ; le découvert, le plus cher, est à écarter.

**Placement des avances (item 2.3-04, euros).** Sur 6 000 000 € et 150 jours : compte à terme 6 000 000 × 2,30 % × 150 / 360 = **57 500** ; fonds monétaire **56 250** ; titres de DORSAMBRE **68 750**, mais la politique limite cet émetteur à 2 000 000 € (**22 917**). Les trois supports respectent la politique (aucun support dont le capital peut baisser de façon significative). Les titres de DORSAMBRE rapportent le plus mais portent le risque de l'émetteur ; le compte à terme est garanti mais pénalise un retrait anticipé (intérêts recalculés à 0,50 %) ; le fonds monétaire est liquide mais non garanti.

| Proposition | Montant | Durée | Intérêts |
|---|---:|---:|---:|
| Titres de DORSAMBRE, conservés jusqu'à l'échéance | 2 000 000 | 150 jours | 22 917 |
| Compte à terme | 400 000 | 150 jours | 3 833 |
| Fonds monétaire, après le versement des caisses | 3 600 000 | 60 jours | 13 500 |
| **Total** | | | **40 250** |

Avec la cession des créances, les 6 000 000 € pourraient être placés 150 jours (22 917 + 38 333 en compte à terme = 61 250), mais la cession coûterait 41 400 : net **19 850 €**. La proposition rapporte **20 400 €** de plus. La part qui finance le retard doit rester liquide (fonds monétaire ou compte courant), jamais sur le compte à terme, dont un retrait au bout de 90 jours ne rapporterait que 4 500 € sur 3 600 000 €.

**Réponses tolérées** : total sans centralisation de − 113 701 € et gain de 57 161 € ; taux effectifs non calculés si les coûts sont comparés ; autre répartition des avances respectant la limite de 2 000 000 € et la liquidité de la part qui finance le retard ; manque à gagner calculé au taux du compte à terme (20 700 €), s'il est justifié.

**Erreurs fréquentes**
- Appliquer le taux du compte centralisateur aux soldes de chaque société au lieu du solde net ; oublier les frais.
- Placer les 6 000 000 € en titres de DORSAMBRE au mépris de la limite par émetteur, ou sur le compte à terme alors qu'une partie doit couvrir le retard.
- Traiter séparément les créances et les avances sans voir que les secondes financent les premières (`JUR-T03`).

**Références** : F07 § 4.1 (centralisation physique, avantages, prérequis, limites) et § 4.2 (supports de placement et de financement à court terme, dont la cession de créances) [S] ; F07 § 1 (base Exact/360) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 2.4 Exposition, valeur de l'obligation et taux ; swap à départ différé et swaption payeuse (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Crédit de 10,00 M€ à Euribor + 1,10 point à partir du 3 janvier 2028 : emprunteur futur à taux variable, BERCELINE craint la **hausse** (1 point = 100 000 € par an) ; obligation sociale, crédit-bail et emprunt à taux fixe : pas de risque sur les intérêts, mais risque d'opportunité en cas de **baisse** ; avances placées à court terme : BERCELINE craint la **baisse** des taux à chaque renouvellement, ce qui couvre en partie le crédit variable (6 M€ contre 10 M€, une partie de l'année seulement) | 0,5 |
| 2.4-02 | Valeur pour 100 € : **100,00** à 4,50 %, **106,11** à 3,50 % (+ 6,11 %), **94,32** à 5,50 % (− 5,68 %) ; pour l'émission : 12,00, **12,73** et **11,32 M€** ; relation inverse valeur-taux, variation plus forte à la baisse qu'à la hausse ; pour l'émetteur, qui rembourse 12,00 M€ quoi qu'il arrive : une baisse des taux est une perte d'opportunité (0,73 M€ en valeur actuelle), une hausse un gain d'opportunité ; le risque de prix est porté par les investisseurs | 0,5 |
| 2.4-03 | Par an, sans couverture : **470 000 €** (4,70 %) en hausse, **310 000 €** (3,10 %) en baisse ; avec le swap à 2,80 % : différentiel **+ 80 000 €** reçu ou **− 80 000 €** versé, coût **390 000 €** (**3,90 %**) dans les deux scénarios | 0,5 |
| 2.4-04 | Swaption : en hausse, 3,60 % > 2,70 % : **exercée**, coût 470 000 − 90 000 + prime 18 000 = **398 000 €** (**3,98 %**) ; en baisse, 2,00 % < 2,70 % : **abandonnée**, coût 310 000 + 18 000 = **328 000 €** (**3,28 %**) ; comparaison : la swaption coûte 8 000 € de plus par an que le swap en hausse et 62 000 € de moins en baisse | 0,5 |
| 2.4-05 | Prime de 90 000 € = valeur intrinsèque (2,80 % − 2,70 %) × 10 000 000 × 5 = **50 000 €** (la swaption est dans la monnaie) + valeur temps **40 000 €**, prix de la possibilité de ne pas exercer, qui dépend de la durée jusqu'à l'échéance et de l'incertitude sur les taux | 0,5 |
| 2.4-06 | La swaption n'est préférable que si elle est abandonnée et que Euribor + 1,10 + 0,18 < 3,90, soit un Euribor inférieur à **2,62 %** (au-dessus de 2,70 %, elle coûte 3,98 % contre 3,90 %) ; avec un Euribor voisin de 2,60 % et la crainte d'une hausse, recommandation argumentée : le **swap à départ différé** (coût certain de 3,90 %, sans prime, simple), ou la swaption si la direction veut garder le bénéfice d'une baisse en plafonnant le coût à 3,98 % | 0,5 |

**Exposition (item 2.4-01).** Le refinancement du 3 janvier 2028 à taux variable fait de BERCELINE un emprunteur futur à taux variable : chaque point de hausse de l'Euribor coûterait 100 000 € par an pendant 5 ans. L'obligation sociale, le crédit-bail ou l'emprunt des bâtiments sont à taux fixe : leurs intérêts ne varient pas, mais une baisse des taux laisserait BERCELINE payer plus que le marché (risque d'opportunité, mesuré à l'item 2.4-02). Les avances des employeurs, placées à court terme et replacées chaque semestre, exposent au contraire à la baisse des taux ; elles couvrent naturellement une partie du crédit variable, mais pour 6 M€ au plus et une partie de l'année seulement. Le risque net porte donc sur la hausse, ce qui justifie la crainte de Mme VESTANDIER.

**Valeur de l'obligation sociale (item 2.4-02).** Valeur = 4,50 × [1 − (1 + r)^−7] / r + 100 × (1 + r)^−7.

| Taux exigé | Valeur pour 100 € | Variation | Valeur de l'émission (M€) |
|---|---:|---:|---:|
| 4,50 % | **100,00** | — | 12,00 |
| 3,50 % | **106,11** | + 6,11 % | **12,73** |
| 5,50 % | **94,32** | − 5,68 % | **11,32** |

La valeur d'une obligation à taux fixe varie en sens inverse des taux ; pour un même écart d'un point, la hausse de valeur à la baisse des taux dépasse la perte à la hausse. Pour BERCELINE, qui remboursera 12,00 M€ à l'échéance quoi qu'il arrive, ces variations ne sont pas des flux : une baisse à 3,50 % signifierait qu'elle paie un coupon supérieur au marché, ce qui représente une perte d'opportunité de 0,73 M€ en valeur actuelle, sans possibilité de rembourser par anticipation ; une hausse à 5,50 % serait un gain d'opportunité de 0,68 M€. Le risque de prix est supporté par les investisseurs qui revendraient les titres avant l'échéance.

**Swap et swaption (items 2.4-03 et 2.4-04, euros par an, nominal 10 000 000 €).**

| Scénario | Sans couverture | Swap à départ différé | Swaption payeuse |
|---|---:|---:|---:|
| Hausse (3,60 %) : intérêts du crédit 4,70 % | 470 000 | 470 000 − 80 000 = **390 000** | exercée : 470 000 − 90 000 + 18 000 = **398 000** |
| Taux effectif | 4,70 % | **3,90 %** | **3,98 %** |
| Baisse (2,00 %) : intérêts du crédit 3,10 % | 310 000 | 310 000 + 80 000 = **390 000** | abandonnée : 310 000 + 18 000 = **328 000** |
| Taux effectif | 3,10 % | **3,90 %** | **3,28 %** |

Avec le swap, BERCELINE paie 2,80 % et reçoit l'Euribor : son coût est fixé à 2,80 % + 1,10 point = 3,90 % quel que soit le scénario ; elle renonce au bénéfice d'une baisse. Avec la swaption, elle paie une prime de 90 000 €, soit 18 000 € par an, et décide le 3 janvier 2028 : en hausse, elle exerce et paie 2,70 % + 1,10 point + 0,18 point = 3,98 % ; en baisse, elle abandonne et garde le taux variable, à 3,28 %. Sur 5 ans : 1 950 000 € avec le swap, 1 990 000 € ou 1 640 000 € avec la swaption.

**Décomposition de la prime (item 2.4-05).** Le swap à départ différé du jour se négocie à 2,80 %, au-dessus du taux d'exercice de 2,70 % : la swaption est **dans la monnaie**. Valeur intrinsèque = (2,80 % − 2,70 %) × 10 000 000 × 5 = **50 000 €** ; valeur temps = 90 000 − 50 000 = **40 000 €**. La valeur temps rémunère le vendeur pour la possibilité laissée à BERCELINE de ne pas exercer si les taux baissent d'ici janvier ; elle diminue à mesure que l'échéance approche et augmente avec l'incertitude sur les taux (aucun calcul de cette valeur n'est attendu).

**Seuil et recommandation (item 2.4-06).** Si elle est exercée, la swaption coûte toujours 3,98 %, plus que le swap ; elle n'est donc préférable que si elle est abandonnée et que l'Euribor + 1,10 point + 0,18 point reste inférieur à 3,90 %, c'est-à-dire si l'Euribor est inférieur à **2,62 %** pendant les 5 ans. Ce seuil est très proche du niveau actuel de l'Euribor (environ 2,60 %). Comme la trésorière craint une hausse, que le reste de la dette est à taux fixe et que les avances placées à court terme ne couvrent qu'une partie du crédit, une recommandation possible est le **swap à départ différé** : coût certain de 3,90 %, aucune prime à payer aujourd'hui, mise en place simple ; il expose seulement au risque de contrepartie de la banque et au coût d'une sortie anticipée. La swaption se justifie si la direction veut garder une chance de profiter d'une baisse marquée, au prix de 90 000 € payés d'avance et d'un coût plafonné à 3,98 %.

**Réponses tolérées** : coûts sur 5 ans au lieu d'un coût annuel ; mention qu'après l'abandon BERCELINE pourrait conclure un swap au taux du marché (2,00 %), au même coût dans l'hypothèse d'un Euribor constant ; prime actualisée, si la convention est signalée ; recommandation de la swaption si elle est reliée aux anticipations et à la tolérance au risque de la direction.

**Erreurs fréquentes**
- Présenter l'obligation à taux fixe comme exposée à la hausse des taux pour l'émetteur : c'est la baisse qui lui fait perdre une opportunité (`JUR-T02`).
- Exercer la swaption en baisse, ou oublier la prime dans son coût.
- Calculer une valeur intrinsèque nulle alors que le taux d'exercice est inférieur au taux du swap du jour ; tenter de calculer la prime par un modèle (hors programme).

**Références** : F07 § 2.1 (exposition et relation valeur-taux), § 2.2 (swap de taux), § 2.3 (options de taux, valeur intrinsèque et valeur temps, prime donnée) et § 2.4 (choix d'une couverture : coût, simplicité, flexibilité, risque résiduel) [S] ; F01 § 2 (actualisation) [S] ; programme 6.2.a et 6.2.c, guide p. 77-78 [V].

---

### 2.5 Franc suisse : position, cours à terme, techniques internes, vente à terme et option (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Encaissements 2 400 000 + 1 800 000 + 300 000 = 4 500 000 CHF, décaissement 500 000 CHF : position **longue** de **4 000 000 CHF**, **ouverte** ; BERCELINE SAS craint la dépréciation du franc suisse (hausse du cours EUR/CHF) ; contre-valeur au comptant **4 210 526 €** ; dépréciation de 5 % : cours **1,0000**, contre-valeur 4 000 000 €, perte **− 210 526 €** | 0,5 |
| 2.5-02 | Cours à terme = 0,9500 × (1 + 0,40 % × 180 / 360) / (1 + 2,60 % × 180 / 360) = **0,9397** CHF pour 1 EUR ; inférieur au comptant (− 103 points) : le franc suisse cote en **report** (l'euro en déport), car son taux d'intérêt est plus bas ; vente à terme : 4 000 000 / 0,9397 = **4 256 678 €**, soit 46 151 € de plus qu'au comptant du jour | 0,5 |
| 2.5-03 | Techniques internes : avancer la remontée (termaillage) supprime le risque et rapporte le différentiel de taux, mais prive la filiale de la trésorerie de ses ouvertures de 2028 ; facturer en euros transfère le risque à la filiale sans le supprimer pour le groupe ; compenser les deux factures (un seul règlement de 200 000 CHF de BERCELINE SAS à BERCELINE Suisse) réduit les flux et les frais sans changer la position nette ; faire payer les fournisseurs suisses en francs par la filiale adosse dépenses et recettes dans la même monnaie ; limites : coordination, facturation interne à des conditions normales, besoins de la filiale | 0,5 |
| 2.5-04 | Au cours de 0,9000 : sans couverture **4 444 444 €** ; terme **4 256 678 €** ; option non exercée, 4 444 444 − 60 000 = **4 384 444 €** ; au cours de 1,0000 : sans couverture **4 000 000 €** ; terme **4 256 678 €** ; option exercée, 4 000 000 / 0,94 = 4 255 319 − 60 000 = **4 195 319 €** | 0,5 |
| 2.5-05 | Valeur intrinsèque = 4 000 000 / 0,9400 − 4 000 000 / 0,9500 = **44 793 €** (option dans la monnaie au comptant du jour) ; valeur temps **15 207 €** ; l'essentiel de la valeur intrinsèque reflète le report du franc suisse : le prix d'exercice est presque égal au cours à terme | 0,5 |
| 2.5-06 | Cours d'indifférence 4 000 000 / (4 256 678 + 60 000) = **0,9266** : l'option ne l'emporte que si le franc suisse s'apprécie au-delà (cours inférieur à 0,9266) ; elle garantit au moins 4 195 319 €, soit 61 359 € de moins que le terme ; recommandation argumentée : les flux étant certains et décidés, la **vente à terme** du montant net (après les techniques internes), qui fixe un montant supérieur au comptant du jour ; l'option si la direction anticipe une appréciation du franc suisse et accepte la prime | 0,5 |

**Position (item 2.5-01).** Au 29 décembre 2027, BERCELINE SAS encaissera 4 500 000 CHF et paiera 500 000 CHF : sa position est **longue de 4 000 000 CHF** et **ouverte**, puisqu'aucune couverture n'est en place. Elle perd si le franc suisse se déprécie, c'est-à-dire si le cours EUR/CHF monte. Contre-valeur au comptant : 4 000 000 / 0,9500 = **4 210 526 €**. Une dépréciation de 5 % porte le cours à 0,9500 / 0,95 = 1,0000 : contre-valeur 4 000 000 €, perte de **210 526 €**.

**Cours à terme (item 2.5-02).** Cours à terme = 0,9500 × 1,0020 / 1,0130 = **0,9397** CHF pour 1 EUR, soit 103 points de moins que le comptant. Un euro vaut moins de francs suisses à terme qu'au comptant : le franc suisse cote en **report** et l'euro en **déport**, parce que le taux d'intérêt du franc suisse (0,40 %) est inférieur à celui de l'euro (2,60 %). Vente à terme : 4 000 000 / 0,9397 = **4 256 678 €**, soit 46 151 € de plus que la contre-valeur au comptant du jour ; ce supplément traduit le différentiel de taux, ce n'est pas une prévision du cours.

**Techniques internes (item 2.5-03).**
- **Avancer la remontée** du dividende et du remboursement au mois d'août (termaillage) : la conversion se fait presque au comptant du jour, le risque disparaît pour l'essentiel, et les euros reçus plus tôt sont placés à un taux supérieur à celui du franc suisse. Limite : BERCELINE Suisse doit garder la trésorerie de ses ouvertures de 2028 ; le dividende doit avoir été décidé.
- **Facturer en euros** les services du siège : le risque de ces 300 000 CHF passe à la filiale, sans disparaître pour le groupe, dont la filiale vit en francs suisses.
- **Compenser** les deux factures : BERCELINE SAS ne verse plus que le solde de 200 000 CHF à BERCELINE Suisse, au lieu de deux règlements de 300 000 et 500 000 CHF ; les flux bruts passent de 5 000 000 à 4 400 000 CHF et les frais de conversion diminuent, mais la position nette de 4 000 000 CHF ne change pas.
- **Payer en francs suisses** les fournisseurs suisses par la filiale : les dépenses sont adossées aux recettes de même monnaie, ce qui réduit les conversions.

Ces techniques sont gratuites ou peu coûteuses, mais elles demandent une coordination entre les sociétés, une facturation interne à des conditions normales et le respect des besoins de trésorerie de la filiale ; elles ne couvrent pas le dividende et le prêt s'ils restent payés en décembre.

**Vente à terme et option (items 2.5-04 et 2.5-05, euros).** Prime : 60 000 €, payée aujourd'hui.

| Cours au 29 décembre 2027 | Sans couverture | Vente à terme (0,9397) | Option (prix d'exercice 0,9400) |
|---|---:|---:|---:|
| 0,9000 (appréciation du franc suisse) | **4 444 444** | **4 256 678** | non exercée : 4 444 444 − 60 000 = **4 384 444** |
| 1,0000 (dépréciation du franc suisse) | **4 000 000** | **4 256 678** | exercée : 4 255 319 − 60 000 = **4 195 319** |

Valeur intrinsèque de l'option au comptant du jour : 4 000 000 / 0,9400 − 4 000 000 / 0,9500 = 4 255 319 − 4 210 526 = **44 793 €** ; valeur temps = 60 000 − 44 793 = **15 207 €**. Le prix d'exercice (0,9400) est presque égal au cours à terme (0,9397) : la valeur intrinsèque mesurée au comptant reflète surtout le report du franc suisse ; la valeur temps rémunère la possibilité de ne pas exercer si le franc suisse s'apprécie.

**Seuil et recommandation (item 2.5-06).** L'option et le terme rapportent autant si l'option n'est pas exercée et que 4 000 000 / cours − 60 000 = 4 256 678, soit un cours de **0,9266** : l'option ne l'emporte que si le franc suisse s'apprécie de plus de 2,5 % environ par rapport au comptant du jour. Elle garantit au minimum 4 195 319 €, soit 61 359 € de moins que le terme, et rapporterait 127 767 € de plus au cours de 0,9000. Les flux sont certains (dividende décidé, remboursement prévu, factures établies) : la **vente à terme** du montant net, après la compensation des factures, est la couverture la plus adaptée ; elle fixe un montant supérieur au comptant du jour, sans prime. L'option convient à un flux incertain ou à une direction qui anticipe l'appréciation du franc suisse et accepte de payer 60 000 € pour en garder le bénéfice. Avancer la remontée en août, si la filiale le peut, rendrait toute couverture inutile pour cette part.

**Réponses tolérées** : cours à terme non arrondi (0,939684 ; 4 256 750 €) ; position présentée en contre-valeur seulement, si le sens est juste ; mention que le franc suisse est souvent recherché en période d'incertitude, sans donnée réelle ; recommandation de l'option si elle est reliée aux anticipations ; netting présenté comme une compensation multilatérale, s'il est appliqué au cas.

**Erreurs fréquentes**
- Inverser le sens de la cotation : au certain, une hausse du cours EUR/CHF est une dépréciation du franc suisse.
- Appeler « déport » du franc suisse un cours à terme inférieur au comptant.
- Exercer l'option au cours de 0,9000, ou oublier la prime dans le montant net.
- Présenter la facturation en euros comme une suppression du risque pour le groupe.

**Références** : F07 § 3.1 (cotation, position), § 3.2 (termaillage, netting, choix de la monnaie de facturation) et § 3.3 (parité des taux, vente à terme, option de change, valeur intrinsèque et valeur temps, grille de choix) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].

---

### 2.6 Épargne salariale : MEDAF, risque systématique et spécifique, corrélation, trois répartitions (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Rentabilité exigée : A 4,0 % + 0,90 × 5,0 % = **8,50 %** ; O 4,0 % + 0,10 × 5,0 % = **4,50 %** ; A espère 8,0 % : **0,50 point de moins** que ne l'exige son risque systématique (part solidaire non cotée peu rémunérée, frais) ; O espère exactement sa rentabilité exigée | 0,5 |
| 2.6-02 | Variance systématique = bêta² × 15² : A 182,25 sur 256, soit **71,19 %** systématique et **28,81 %** spécifique (écarts-types 13,50 et 8,59 points) ; O 2,25 sur 25, soit **9,00 %** systématique et **91,00 %** spécifique (1,50 et 4,77 points) ; le risque systématique, lié au marché, n'est pas diversifiable et seul rémunéré ; le spécifique, propre au support (émetteurs, titres solidaires, taux pour O), se réduit par diversification ; les salariés sont déjà exposés à BERCELINE par le fonds qui détient 7 % du capital et par leur emploi | 0,5 |
| 2.6-03 | Effet de la corrélation (Markowitz, 1952) : le terme 2 x (1 − x) ρ σA σO réduit le risque tant que ρ < 1 ; « Équilibre » : écart-type **8,62 %** contre **10,50 %** avec ρ = 1 (moyenne pondérée des écarts-types), soit 1,88 point de moins ; plus la corrélation est faible, plus la diversification réduit le risque, sans toucher au risque systématique | 0,5 |
| 2.6-04 | Prudence : rentabilité **5,20 %**, variance 28,80, écart-type **5,37 %**, bêta **0,26** ; Équilibre : **6,25 %**, 74,25, **8,62 %**, **0,50** ; Dynamisme : **7,30 %**, 167,40, **12,94 %**, **0,74** | 0,5 |
| 2.6-05 | Sharpe : Prudence **0,2236**, Équilibre **0,2611**, Dynamisme **0,2551** (A 0,25 ; O 0,10 ; marché 0,33) ; Treynor : **4,62**, **4,50**, **4,46** points (A 4,44 ; O 5,00 ; marché 5,00) ; Équilibre a le meilleur rapport au risque total, Prudence au risque systématique ; aucune répartition n'atteint le marché, en raison de l'écart de A à sa rentabilité exigée | 0,5 |
| 2.6-06 | Conseil : pour une épargne bloquée cinq ans qui constitue une part importante du patrimoine des salariés, le ratio de Sharpe est le plus pertinent : **Équilibre** comme répartition de référence ; Prudence pour les salariés qui craignent les pertes ou ont un horizon court ; Dynamisme pour ceux qui acceptent un écart-type proche de 13 % ; rappeler la concentration sur BERCELINE déjà détenue ; le choix du support solidaire est aussi un choix de valeurs, au prix d'environ 0,5 point de rentabilité sur A ; le comité informe, chaque salarié choisit | 0,5 |

**Rentabilités exigées (item 2.6-01).** Par le MEDAF, rentabilité exigée = 4,0 % + bêta × 5,0 % : **8,50 %** pour A, **4,50 %** pour O. ALTÉRINE Actions Solidaires espère 8,0 %, soit 0,50 point de moins que ce qu'exige son risque systématique : ses 7 % de titres solidaires non cotés, peu rémunérés, et ses frais en sont la cause ; le salarié accepte une rentabilité inférieure en échange de l'impact social. ALTÉRINE Obligations Euro espère exactement sa rentabilité exigée.

**Risque systématique et spécifique (item 2.6-02).**

| Support | Variance (%²) | Variance systématique : bêta² × 15² | Part systématique | Part spécifique | Écart-type systématique / spécifique |
|---|---:|---:|---:|---:|---:|
| A | 256 | 0,90² × 225 = 182,25 | **71,19 %** | **28,81 %** | 13,50 / 8,59 |
| O | 25 | 0,10² × 225 = 2,25 | **9,00 %** | **91,00 %** | 1,50 / 4,77 |

Le risque systématique vient des variations de l'ensemble du marché (conjoncture, taux) : il touche tous les titres, ne se diversifie pas et est le seul que le marché rémunère (MEDAF). Le risque spécifique est propre à chaque support : sociétés détenues, titres solidaires, et, pour le fonds obligataire, risque de taux et de crédit, que le bêta mesuré contre le marché des actions saisit mal (limite d'un modèle à un seul facteur). Il se réduit en combinant des supports. Les salariés de BERCELINE ont déjà une épargne concentrée sur leur employeur (7 % du capital par un fonds d'épargne salariale) et en dépendent pour leur emploi : ce risque spécifique s'ajoute.

**Effet de la corrélation (item 2.6-03).** La variance d'une répartition comprend le terme 2 x (1 − x) ρ σA σO. Avec ρ = 1, l'écart-type serait la moyenne pondérée des écarts-types : 0,5 × 16 + 0,5 × 5 = **10,50 %** pour « Équilibre ». Avec ρ = 0,10, il n'est que de **8,62 %**, soit 1,88 point de moins pour la même rentabilité espérée. Au sens de Markowitz (1952), c'est la faible corrélation, et non le nombre de supports, qui réduit le risque : plus ρ est faible, plus le gain est fort ; la diversification réduit la part spécifique du risque, pas sa part systématique.

**Les trois répartitions (items 2.6-04 et 2.6-05).**

| Répartition | Rentabilité espérée | Variance (%²) | Écart-type | Bêta | Sharpe | Treynor (points) |
|---|---:|---:|---:|---:|---:|---:|
| Prudence (20 / 80) | **5,20 %** | 0,04 × 256 + 0,64 × 25 + 2 × 0,16 × 0,10 × 80 = 28,80 | **5,37 %** | **0,26** | **0,2236** | **4,62** |
| Équilibre (50 / 50) | **6,25 %** | 64 + 6,25 + 4 = 74,25 | **8,62 %** | **0,50** | **0,2611** | **4,50** |
| Dynamisme (80 / 20) | **7,30 %** | 163,84 + 1 + 2,56 = 167,40 | **12,94 %** | **0,74** | **0,2551** | **4,46** |
| A seul | 8,00 % | 256 | 16,00 % | 0,90 | 0,25 | 4,44 |
| O seul | 4,50 % | 25 | 5,00 % | 0,10 | 0,10 | 5,00 |
| Marché | 9,00 % | 225 | 15,00 % | 1,00 | 0,33 | 5,00 |

« Équilibre » offre la meilleure prime par unité de risque total (Sharpe), « Prudence » la meilleure prime par unité de risque systématique (Treynor), mais le ratio de Treynor ne convient qu'à un portefeuille déjà diversifié. Aucune répartition n'atteint les ratios du marché, parce que A rapporte 0,50 point de moins que sa rentabilité exigée : c'est le coût de la part solidaire.

**Conseil (item 2.6-06).** L'épargne salariale est bloquée cinq ans et représente pour beaucoup de salariés une part importante de leur patrimoine, à côté de leur emploi et des actions de BERCELINE déjà détenues : c'est le risque total qui compte, donc le ratio de Sharpe. « Équilibre » est la répartition de référence ; « Prudence » convient aux salariés qui craignent les pertes ou proches d'un déblocage ; « Dynamisme » à ceux qui acceptent un écart-type proche de 13 % pour 1 point de rentabilité de plus. Le comité doit aussi rappeler que ces rentabilités sont des hypothèses du gestionnaire, que le support solidaire coûte environ 0,5 point par an au regard de son risque, en échange d'un impact social cohérent avec le métier du groupe, et que chaque salarié reste libre de son choix : le comité informe, il ne conseille pas individuellement.

**Réponses tolérées** : variances en décimales (0,00288 ; 0,007425 ; 0,01674) ; ratios de Sharpe arrondis à deux décimales (0,22 ; 0,26 ; 0,26) si le classement est discuté avec les valeurs plus précises ; ratios de Treynor en décimales (0,0462…) ; part systématique calculée comme le carré du coefficient de corrélation avec le marché ; mention de l'alpha de Jensen (− 0,50 point pour A) ; référence à l'aversion aux pertes (Kahneman et Tversky) pour expliquer le choix des salariés prudents.

**Erreurs fréquentes**
- Calculer l'écart-type d'une répartition comme la moyenne pondérée des écarts-types (corrélation implicitement égale à 1).
- Calculer la part systématique sur les écarts-types au lieu des variances.
- Comparer des ratios de Treynor sans rappeler qu'ils supposent un portefeuille diversifié ; conseiller sans relier au profil des salariés et à leur exposition à BERCELINE (`JUR-T13`).

**Références** : F10, lignes « Markowitz (1952) », « Sharpe (1964) » et « Treynor (1965) » [V programme pour le MEDAF et les ratios] ; programme 5.2.b, 5.3.a à 5.3.c, guide p. 74-77 [V] ; corrélation fournie et deux supports au plus (exclusions de 5.3) [V perimetre_ue2.yaml].
