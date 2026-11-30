# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 81 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F02 coût du capital, F06 marchés et finance comportementale, F07 risques de taux et trésorerie, F09 éthique, conformité et Bâle III, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (rentabilité espérée, variance et écart-type du fonds actions sur les scénarios ; rentabilité exigée selon le MEDAF et le modèle à trois facteurs ; rentabilité espérée, variance, écart-type, bêta, ratios de Sharpe et de Treynor des trois allocations et des deux fonds ; écart-type de l'allocation 60/40 avec une corrélation de 1 ; décomposition du risque de l'action du fournisseur et du fonds actions ; prix, duration, sensibilité et variations estimée et exacte du fonds obligataire ; barème, liste noire, hors-programme ; besoins et rendement de la poche liquide, règle de perte, effet de la corrélation, perte espérée des prêts et exposition du fonds vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un écart-type du fonds A erroné à la question 3.2, repris dans les allocations de la question 3.3 et dans la décomposition du risque de la question 3.4).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Supports de placement, besoin de liquidité, poche liquide, rendement et manque à gagner | `6.1.b` Discerner les différents types de financement et de placement | 2 |
| 3.2 Rentabilité espérée et écart-type du fonds actions, MEDAF, prime de risque, modèle à trois facteurs | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché ; `5.2.c` Maîtriser les principaux modèles d'évaluation du risque financier utilisés en finance | 3,5 |
| 3.3 Trois allocations entre deux fonds, Sharpe et Treynor, règle de perte, recommandation, effet de la corrélation | `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) | 3,5 |
| 3.4 Risque systématique et spécifique de l'action du fournisseur et du fonds actions, biais des administrateurs | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.1.d` Maîtriser les grands enseignements de la finance comportementale | 2,5 |
| 3.5 Sensibilité du fonds obligataire, hausse d'un point, relation inverse valeur-taux, horizon | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt | 1,5 |
| 3.6 Prêts aux associés : financement indirect, asymétrie d'information, perte espérée, Bâle et notation, garantie, exposition | `5.1.a` Appréhender le rôle des sources de financement et le rôle des banques dans l'économie réelle ; `5.1.b` Maîtriser les enseignements des asymétries d'information (Akerlof, 1970) ; `2.2.b` Mettre en œuvre la déontologie, la conformité et l'organisation déontologique (réglementation bancaire) | 4 |
| **Total** | | **17** |

Répartition par sous-partie : 6.1 : 2 points (6.1.b) ; 5.2 : 3,5 points (5.2.b 1,5, 5.2.a 0,5, 5.2.c 1,5) ; 5.3 : 4,5 points (5.3.c 2,5, 5.3.b 1, 5.3.a 1) ; 6.2 : 1,5 point (6.2.a) ; 5.1 : 4 points (5.1.a 1,5, 5.1.b 1, 5.1.d 1,5) ; 2.2 : 1,5 point (2.2.b). Part du calcul : environ 7,5 points (3.1-02, 3.1-03, 3.2-01 à 3.2-03, 3.2-05, 3.3-01 à 3.3-04, une partie de 3.3-06, 3.4-01, 3.5-01, une partie de 3.6-03 et de 3.6-06). Part de l'analyse : environ 9,5 points. Les questions 3.5 et 3.6 se traitent sans les résultats des questions précédentes : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 3.1 Supports de placement et liquidité du fonds (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Comparaison des quatre supports selon l'horizon, le couple rendement-risque et la liquidité : compte à terme et fonds monétaire pour les besoins à moins d'un an (capital préservé, rendement inférieur au taux sans risque de long terme) ; fonds O pour trois ans et plus (risque de taux et de crédit) ; fonds A pour cinq ans et plus (perte en capital possible) ; aucun support ne réunit rendement, sécurité et liquidité | 0,5 |
| 3.1-02 | Besoin sous un mois 1 100 + 700 = **1 800 k€** ; sur douze mois 1 800 + 750 + 450 = **3 000 k€** ; couverture du mois par le fonds monétaire 2 000 / 1 800 = **1,11** ; couverture des douze mois par la poche liquide 3 000 / 3 000 = **1,00** ; part liquide **25,00 %** de la trésorerie à placer | 0,5 |
| 3.1-03 | Revenu espéré de la poche liquide 2 000 × 2,55 % + 1 000 × 2,80 % = **79 k€**, soit **2,63 %** ; manque à gagner par rapport au fonds O (4,80 % × 3 000 − 79) = **65 k€** par an | 0,5 |
| 3.1-04 | Proposition argumentée : garder 3 000 k€ (25 %) en supports liquides, dont au moins le besoin du mois en fonds monétaire, le compte à terme couvrant les mois suivants ; 9 000 k€ placés à long terme, horizon compatible avec les fonds O et A ; prix de la liquidité accepté ; le fonds O sert de réserve de second rang, au risque de vendre en baisse | 0,5 |

**Comparaison des supports (item 3.1-01).**

| Support | Horizon | Rendement et risque | Liquidité | Usage pour le fonds |
|---|---|---|---|---|
| Compte à terme 12 mois | un an | 2,80 % fixe, capital préservé ; seul risque : la banque | retrait possible après un mois, à 1,50 % | besoins du deuxième au douzième mois |
| Fonds monétaire | jours à un an | environ 2,55 %, variable ; risque très faible | rachat le jour ouvré suivant | besoins du mois (avances d'urgence, garanties appelées) |
| Fonds obligataire O | trois ans et plus | 4,80 % espéré, écart-type 4,00 % ; risque de taux (perte si les taux montent) et de défaillance des émetteurs | rachat sous deux jours, mais à une valeur qui varie | cœur de la poche de long terme |
| Fonds actions A | cinq ans et plus | 10,00 % espéré, écart-type 18,00 % (question 3.2) ; perte de 20 % dans le scénario de récession | rachat sous trois jours, à une valeur très variable | complément de rendement, à doser sous la règle du conseil |

Le fonds de solidarité a deux horizons : une partie de son argent peut être demandée sous un mois (avances d'urgence, garanties appelées), le reste n'est pas demandé avant plusieurs années. Un support liquide et sûr rapporte peu : le compte à terme et le fonds monétaire rapportent moins que le taux sans risque de long terme (4,00 %), parce que les taux courts sont plus bas (Euribor 3 mois : 2,65 %). Les fonds O et A rapportent plus, mais leur valeur varie : leur liquidité est réelle (rachat sous deux ou trois jours), mais une vente forcée après une baisse transforme une perte latente en perte définitive.

**Besoin et couverture (items 3.1-02 et 3.1-03).**

| k€ | Sous un mois | Douze mois |
|---|---:|---:|
| Avances d'urgence | 1 100 | 1 850 |
| Garanties appelées | 700 | 1 150 |
| **Besoin** | **1 800** | **3 000** |
| Supports liquides proposés | 2 000 (fonds monétaire) | 3 000 (fonds monétaire et compte à terme) |
| Couverture | 1,11 | 1,00 |

La poche liquide rapporte 51 + 28 = 79 k€, soit 2,63 % de 3 000 k€. Placés dans le fonds O, ces 3 000 k€ rapporteraient en espérance 144 k€ : la liquidité coûte donc 65 k€ par an. C'est le prix d'une assurance : le fonds peut payer sous un mois sans rien vendre de la poche de long terme. Cette couverture vaut pour les besoins estimés, pas pour un choc extrême : si les 4 000 k€ de garanties étaient appelés ensemble (crise du secteur du bricolage), en plus des 1 850 k€ d'avances prévues, le besoin atteindrait 5 850 k€ et il manquerait 2 850 k€, à prendre dans le fonds O, peut-être en baisse au même moment.

**Proposition (item 3.1-04).** La proposition de Mme FERVILLE est cohérente : 25 % de la trésorerie à placer en supports liquides couvrent le besoin du mois avec une marge de 11 % et le besoin de l'année sans marge. On peut la retenir, en plaçant en fonds monétaire au moins le besoin du mois (2 000 k€ pour 1 800 k€), et le reste sur le compte à terme, dont le retrait anticipé reste possible au prix d'un taux réduit. La poche de long terme (9 000 k€, 75 %) peut alors être placée pour cinq ans, horizon qui correspond à celui des fonds O et A ; elle sert de réserve de second rang par le fonds O, le plus liquide et le moins risqué des deux. Une poche liquide un peu plus grande (3 500 à 4 000 k€) est aussi défendable pour couvrir une partie des appels extrêmes, au prix d'un rendement plus faible.

**Réponses tolérées** : poche liquide proposée de 3 000 à 4 000 k€ si la proposition est justifiée par les besoins et par le coût de la liquidité ; manque à gagner calculé par rapport à une allocation de long terme (par exemple 60/40 : 6,88 % × 3 000 − 79 = 127 k€) si la référence est annoncée ; couverture présentée comme un excédent (2 000 − 1 800 = 200 k€) ; compte à terme compté dans la couverture du mois (3 000 / 1 800 = 1,67), puisqu'il est remboursable après un mois, si l'hypothèse est écrite.

**Erreurs fréquentes**
- Choisir les supports sur leur seul rendement, sans relier l'horizon des besoins à celui des placements (`JUR-T13`).
- Présenter le fonds obligataire comme sans risque parce qu'il est liquide : sa valeur baisse quand les taux montent (question 3.5).
- Additionner le besoin du mois au besoin de douze mois (le second inclut le premier).

**Références** : F07 § 4.2 (supports de placement à court et à long terme, à relier à l'horizon et au couple rendement-risque) [S] ; programme 6.1.b, guide p. 77 (choix d'un placement cohérent avec l'horizon, le couple rendement-risque et les contraintes de trésorerie ; conditions des supports fournies) [V].

---

### 3.2 Rentabilité espérée et rentabilité exigée du fonds actions (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | E(A) = 0,15 × (− 20) + 0,25 × 4 + 0,40 × 10 + 0,20 × 40 = − 3 + 1 + 4 + 8 = **10,00 %** | 0,5 |
| 3.2-02 | Variance = 0,15 × 30² + 0,25 × 6² + 0,40 × 0² + 0,20 × 30² = 324 (%²), soit **0,032400** ; écart-type **18,00 %** ; perte de 20 % avec une probabilité de 0,15 | 0,5 |
| 3.2-03 | MEDAF : 4,00 % + 1,10 × 5,00 % = **9,50 %** ; rentabilité espérée supérieure de **0,50 point** à la rentabilité exigée | 0,5 |
| 3.2-04 | Prime de risque exigée du fonds 1,10 × 5,00 = **5,50 points** au-dessus du taux sans risque : rémunération du risque systématique, seul risque que le marché rémunère, plus élevée que celle du marché parce que le bêta dépasse 1 ; un actif plus risqué doit offrir plus en espérance ; pour le fonds de solidarité, accepter cette prime, c'est accepter des années de perte | 0,5 |
| 3.2-05 | Trois facteurs : 9,50 % + 0,30 × 2,00 % + 0,20 × 1,50 % = 9,50 + 0,60 + 0,30 = **10,40 %** ; rentabilité espérée inférieure de **0,40 point** | 0,5 |
| 3.2-06 | Limite du MEDAF corrigée : un seul facteur, le bêta, alors que les petites valeurs et les valeurs « décotées » ont des rentabilités que le bêta n'explique pas (Fama et French, 1993) ; autres limites (bêta estimé sur le passé et instable, prime de marché estimée, investisseurs supposés diversifiés) ; conclusion : l'écart entre rentabilité espérée et exigée (+ 0,50 ou − 0,40 point) est faible et dépend du modèle : le fonds A rémunère normalement son risque, sans avantage démontré | 1 |

**Rentabilité espérée et risque (items 3.2-01 et 3.2-02).**

| Scénario | p | R (%) | p × R | R − E | p × (R − E)² |
|---|---:|---:|---:|---:|---:|
| Récession | 0,15 | − 20 | − 3,00 | − 30 | 135 |
| Ralentissement | 0,25 | 4 | 1,00 | − 6 | 9 |
| Croissance modérée | 0,40 | 10 | 4,00 | 0 | 0 |
| Reprise forte | 0,20 | 40 | 8,00 | 30 | 180 |
| **Total** | 1 | | **10,00** | | **324** |

Variance = 324 %², soit 0,032400 en fraction ; écart-type = √0,0324 = **18,00 %**. La rentabilité espérée de 10,00 % cache une forte dispersion : une perte de 20 % avec une probabilité de 15 %, un gain de 40 % avec une probabilité de 20 %.

**MEDAF et prime de risque (items 3.2-03 et 3.2-04).** Selon le MEDAF (Sharpe, 1964), la rentabilité exigée d'un actif est le taux sans risque augmenté d'une prime proportionnelle à son bêta : k(A) = 4,00 % + 1,10 × 5,00 % = **9,50 %**. Le taux sans risque rémunère l'attente ; la prime de 5,50 points rémunère le risque systématique du fonds, c'est-à-dire sa sensibilité aux variations du marché d'actions, que la diversification ne supprime pas. Le bêta de 1,10 signifie que le fonds amplifie de 10 % les mouvements du marché : il exige plus que le marché (9,00 %). Le risque spécifique, lui, n'est pas rémunéré, car tout investisseur peut l'éliminer en diversifiant (question 3.4). Avec 10,00 % espérés, le fonds A offre 0,50 point de plus que ce qu'exige son risque systématique.

**Modèle à trois facteurs et conclusion (items 3.2-05 et 3.2-06).** Fama et French (1993) ajoutent au facteur de marché un facteur de taille (rentabilité des petites capitalisations moins celle des grandes) et un facteur de valeur (rentabilité des titres à fort rapport valeur comptable sur valeur de marché moins celle des titres à rapport faible). Le fonds A, investi en petites et moyennes valeurs, est sensible au premier (0,30) et un peu au second (0,20) : k = 9,50 % + 0,60 % + 0,30 % = **10,40 %**. Le MEDAF ne voit que le bêta : il sous-estime la rentabilité exigée des petites valeurs, dont le risque tient aussi à leur taille et à leur liquidité. Selon le modèle retenu, la rentabilité espérée du fonds dépasse de 0,50 point ou manque de 0,40 point la rentabilité exigée : l'écart est faible au regard des incertitudes sur les scénarios, le bêta et les primes. Le conseil ne doit pas retenir le fonds A pour un rendement « anormal », mais parce qu'il rémunère normalement un risque que le fonds de solidarité peut porter sur une partie de ses réserves.

**Réponses tolérées** : variance calculée en %² (324) ou en fraction (0,0324) ; prime espérée de 6,00 points (rentabilité espérée − taux sans risque) si elle est distinguée de la prime exigée de 5,50 points ; limites du MEDAF autres que celle corrigée par Fama et French si l'apport du modèle à trois facteurs est expliqué.

**Erreurs fréquentes**
- Calculer une moyenne simple des quatre scénarios (8,50 %) au lieu de les pondérer par les probabilités, ou diviser la variance par n − 1.
- Écrire 4,00 % + 1,10 × 9,00 % = 13,90 % en appliquant le bêta à la rentabilité du marché au lieu de la prime (`JUR-E02`).
- Présenter l'écart de 0,50 point comme une preuve que le fonds « bat le marché », sans lien avec l'incertitude des données (`JUR-T13`).
- Citer le modèle à trois facteurs sans dire ce qu'il ajoute au MEDAF (`JUR-T14`).

**Références** : F02 § 2 (MEDAF, interprétation du bêta, limites) et § 7 (modèle à trois facteurs, primes et sensibilités données par l'énoncé) [S] ; F10 (Sharpe, 1964 ; Fama et French, 1993) [V programme 5.2] ; programme 5.2.a, 5.2.b et 5.2.c, guide p. 74-75 (rentabilité espérée à partir de scénarios probabilisés, prime de risque, MEDAF et ses limites, modèle de Fama et French ; données fournies) [V].

---

### 3.3 Trois allocations de la poche de long terme (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Rentabilités espérées **5,84 %**, **6,88 %**, **7,92 %** ; bêtas **0,30**, **0,50**, **0,70** | 0,5 |
| 3.3-02 | Variances **0,002781**, **0,006451**, **0,012611** ; écarts-types **5,27 %**, **8,03 %**, **11,23 %** | 0,5 |
| 3.3-03 | Sharpe **0,35**, **0,36**, **0,35** ; Treynor **6,13**, **5,76**, **5,60** points (ratios des fonds seuls non exigés : Sharpe 0,20 et 0,33, Treynor 8,00 et 5,45) | 0,5 |
| 3.3-04 | Rentabilité défavorable **− 4,71 %**, **− 9,18 %**, **− 14,54 %** ; perte possible **424**, **827**, **1 309 k€** pour 900 k€ admis : 80/20 et 60/40 respectent la règle, 40/60 non | 0,5 |
| 3.3-05 | Recommandation : allocation **60/40**, meilleur ratio de Sharpe parmi les allocations qui respectent la règle, gain espéré 619 k€ contre 526 k€ ; le ratio de Sharpe est pertinent parce que le fonds ne détient que ces deux fonds (risque total) ; Treynor suppose un portefeuille déjà diversifié et classe en tête l'allocation la plus obligataire ; marge faible (0,82 point) : rééquilibrage à prévoir | 0,5 |
| 3.3-06 | Effet de la corrélation : moyennes pondérées **6,80 %**, **9,60 %**, **12,40 %**, soit des gains de diversification de **1,53**, **1,57**, **1,17** point ; avec une corrélation de 1, l'écart-type de la 60/40 serait **9,60 %**, sa rentabilité défavorable **− 12,32 %** (perte **1 109 k€**) : la règle ne serait pas respectée ; diversification au sens de Markowitz (1952) ; limite : les corrélations montent dans les crises | 1 |

**Calculs (items 3.3-01 à 3.3-03).** E(O) = 4,80 %, σ(O) = 4,00 %, β(O) = 0,10 ; E(A) = 10,00 %, σ(A) = 18,00 %, β(A) = 1,10 ; ρ = 0,20 ; covariance = 0,20 × 0,04 × 0,18 = 0,00144.

| | 80/20 | 60/40 | 40/60 |
|---|---:|---:|---:|
| Rentabilité espérée | 0,8 × 4,80 + 0,2 × 10,00 = **5,84 %** | **6,88 %** | **7,92 %** |
| w_O² σ_O² | 0,001024 | 0,000576 | 0,000256 |
| w_A² σ_A² | 0,001296 | 0,005184 | 0,011664 |
| 2 w_O w_A × covariance | 0,000461 | 0,000691 | 0,000691 |
| **Variance** | **0,002781** | **0,006451** | **0,012611** |
| **Écart-type** | **5,27 %** | **8,03 %** | **11,23 %** |
| Bêta | 0,8 × 0,10 + 0,2 × 1,10 = **0,30** | **0,50** | **0,70** |
| Sharpe (E − 4 %) / σ | 1,84 / 5,27 = **0,35** | 2,88 / 8,03 = **0,36** | 3,92 / 11,23 = **0,35** |
| Treynor (E − 4 %) / β, en points | 1,84 / 0,30 = **6,13** | **5,76** | **5,60** |

Pour les fonds seuls (non exigés) : Sharpe 0,80 / 4,00 = 0,20 (O) et 6,00 / 18,00 = 0,33 (A) ; Treynor 0,80 / 0,10 = 8,00 (O) et 6,00 / 1,10 = 5,45 (A).

**Règle du conseil (item 3.3-04).**

| | 80/20 | 60/40 | 40/60 |
|---|---:|---:|---:|
| Rentabilité défavorable E − 2σ | 5,84 − 10,55 = **− 4,71 %** | 6,88 − 16,06 = **− 9,18 %** | 7,92 − 22,46 = **− 14,54 %** |
| Perte possible sur 9 000 k€ | **424 k€** | **827 k€** | **1 309 k€** |
| Règle (− 10 %, 900 k€) | respectée (marge 5,29 points) | respectée (marge 0,82 point) | **non respectée** (dépassement 4,54 points) |
| Gain espéré sur 9 000 k€ | 526 k€ | 619 k€ | 713 k€ |

**Recommandation (item 3.3-05).** Le conseil doit écarter l'allocation 40/60, dont la perte possible (1 309 k€) dépasse sa limite. Entre les deux allocations admises, la 60/40 offre la meilleure rentabilité par unité de risque total (Sharpe de 0,36 contre 0,35) et 94 k€ de gain espéré de plus par an. C'est le ratio de Sharpe qu'il faut retenir : le fonds de solidarité ne détient que ces deux fonds, il supporte donc tout leur risque, spécifique compris. Le ratio de Treynor rapporte la prime au seul risque systématique ; il convient à un portefeuille noyé dans un ensemble déjà diversifié. Ici, il classe en tête l'allocation la plus obligataire, parce que le fonds O a un bêta très faible (0,10) alors que l'essentiel de son risque vient des taux et non du marché d'actions : son ratio de Treynor (8,00) surestime son intérêt. Les écarts de Sharpe sont faibles : la règle du conseil et le gain espéré font la décision. La marge de la 60/40 sur la règle est étroite (0,82 point, soit 73 k€) : après une hausse des actions, la part du fonds A dépassera 40 % ; le conseil doit prévoir de revenir à l'allocation cible au moins une fois par an.

**Effet de la corrélation (item 3.3-06).**

| | 80/20 | 60/40 | 40/60 |
|---|---:|---:|---:|
| Moyenne pondérée des écarts-types (ρ = 1) | 6,80 % | 9,60 % | 12,40 % |
| Écart-type avec ρ = 0,20 | 5,27 % | 8,03 % | 11,23 % |
| Gain de diversification (points) | 1,53 | 1,57 | 1,17 |

Au sens de Markowitz (1952), le risque d'un portefeuille dépend des covariances entre ses composantes, et pas seulement de leurs risques propres. Avec une corrélation de 1, l'écart-type serait la moyenne pondérée des écarts-types : la diversification ne réduirait rien. Avec une corrélation de 0,20, les baisses de l'un des fonds sont en partie compensées par l'autre : l'écart-type baisse de 1,17 à 1,57 point selon l'allocation, sans que la rentabilité espérée change. Pour la 60/40, l'effet est décisif : avec une corrélation de 1, sa rentabilité défavorable serait 6,88 − 2 × 9,60 = − 12,32 %, soit une perte possible de 1 109 k€, au-delà de la règle. C'est la faible corrélation entre obligations et actions qui rend la 60/40 admissible. Limite : les corrélations tendent à monter dans les crises (scénario de récession), précisément quand la diversification serait la plus utile ; la règle de perte, qui se fonde sur une corrélation moyenne, peut sous-estimer la perte d'une mauvaise année.

**Réponses tolérées** : ratios de Sharpe à trois décimales (0,349 ; 0,359 ; 0,349) ; ratio de Treynor exprimé en fraction (0,0613 ; 0,0576 ; 0,0560) ; écarts-types arrondis repris dans la règle (− 4,70 % ; − 9,18 % ; − 14,54 %) ; recommandation de l'allocation 80/20 si elle est justifiée par la faible marge de la 60/40 et par la mission du fonds, à condition que la 60/40 soit reconnue admissible.

**Erreurs fréquentes**
- Calculer l'écart-type du portefeuille comme la moyenne pondérée des écarts-types, en oubliant la covariance.
- Écrire w_O σ_O² au lieu de w_O² σ_O², ou ne pas doubler le terme de covariance.
- Interpréter la règle « E − 2σ » comme une probabilité (par exemple « 2,5 % de chances de perdre plus ») : c'est une règle de prudence du conseil, sans hypothèse sur la loi des rentabilités.
- Retenir l'allocation 40/60 parce qu'elle a la plus forte rentabilité espérée, sans vérifier la règle (`JUR-T13`).

**Références** : F10 (Markowitz, 1952 ; Sharpe, ratio de Sharpe ; Treynor, ratio de Treynor) [V programme 5.3 ; S] ; programme 5.3.b et 5.3.c, guide p. 76-77 (rentabilité, variance et écart-type d'un portefeuille de deux titres, ratios de Sharpe et de Treynor, effet de la corrélation ; corrélations, espérances, écarts-types, bêtas et taux sans risque fournis) [V].

---

### 3.4 Risque spécifique et biais des administrateurs (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Action du fournisseur : variance 0,090000, systématique 1,00² × 0,15² = **0,022500 (25,00 %)**, spécifique **0,067500 (75,00 %)**, écart-type spécifique 25,98 % ; fonds A : variance 0,032400, systématique 1,10² × 0,0225 = **0,027225 (84,03 %)**, spécifique **0,005175 (15,97 %)** | 0,5 |
| 3.4-02 | Proposition de M. SERMONTEL : les trois quarts du risque de l'action sont spécifiques, donc non rémunérés ; 1 500 k€ sur un seul titre concentrent 16,67 % de la poche de long terme ; surtout, l'action dépend de la même dépense des ménages en bricolage que les associés : elle baisserait au moment où le fonds doit payer avances et garanties ; elle réduit la diversification au lieu de l'accroître | 0,5 |
| 3.4-03 | Biais : M. SERMONTEL, biais de familiarité et excès de confiance (connaître les produits n'est pas connaître la valeur de l'action) ; Mme CHAUMERAIS, aversion aux pertes et disponibilité d'un épisode récent et marquant ; M. ROUSSELAC, extrapolation de deux bonnes années (représentativité, Kahneman et Tversky, 1973) ; les deux derniers lisent les mêmes chiffres du fonds A en sens opposé (cadrage) | 1 |
| 3.4-04 | Protection : politique de placement écrite et adoptée à froid (poche liquide, allocation cible, règle de perte, horizon), rééquilibrage périodique vers la cible, interdiction des lignes directes liées au réseau, décisions fondées sur les scénarios et non sur les performances récentes, avis d'un comité ou d'un conseil extérieur ; des règles simples pour décider dans la complexité (simplexité, Berthoz, 2009) | 0,5 |

**Décomposition du risque (item 3.4-01).**

| | Action du fournisseur | Fonds A |
|---|---:|---:|
| Écart-type, bêta | 30,00 % ; 1,00 | 18,00 % ; 1,10 |
| Variance totale | 0,090000 | 0,032400 |
| Variance systématique (β² × 0,15²) | 0,022500 | 0,027225 |
| Variance spécifique | 0,067500 | 0,005175 |
| Part systématique / spécifique | 25,00 % / 75,00 % | 84,03 % / 15,97 % |
| Écart-type systématique / spécifique | 15,00 % / 25,98 % | 16,50 % / 7,19 % |

**Analyse (item 3.4-02).** Le risque systématique vient des variations du marché d'actions dans son ensemble ; le risque spécifique, des événements propres à l'entreprise (perte d'un client, rappel de produits, échec d'une gamme). Le fonds A, diversifié, n'a plus qu'un risque spécifique faible (16 % de sa variance) ; l'action du fournisseur en garde 75 %. Ce risque spécifique n'est pas rémunéré : le marché ne paie que le risque systématique (question 3.2), puisque tout investisseur peut éliminer le reste en diversifiant. L'annexe le montre : l'action promet 9,00 %, comme l'indice, avec un écart-type double (30,00 % contre 15,00 %). Placer 1 500 k€ sur ce titre, c'est prendre un risque supplémentaire sans rentabilité espérée supplémentaire. Le défaut est aggravé par le cas : le fournisseur vend de l'outillage aux mêmes ménages que les magasins des associés. Une baisse de la dépense en bricolage ferait baisser à la fois son action et le chiffre d'affaires des associés, au moment où ils demanderaient des avances et où leurs banques appelleraient les garanties. Le fonds perdrait de la valeur au moment où il doit payer : au lieu de diversifier le risque du réseau, ce placement le concentre. La relation d'achat avec ce fournisseur rend en outre le placement délicat pour la neutralité du référencement.

**Biais (item 3.4-03).**
- **M. SERMONTEL** : biais de familiarité, préférence pour ce que l'on connaît, renforcé par l'excès de confiance. Connaître les produits du fournisseur et sa place dans les magasins ne dit rien de la valeur de son action : cette information est publique, donc déjà dans le cours si le marché est efficient au sens semi-fort (Fama, 1970).
- **Mme CHAUMERAIS** : aversion aux pertes (Kahneman et Tversky, théorie des perspectives) : une perte pèse plus lourd qu'un gain du même montant ; elle retient un épisode récent et pénible (disponibilité) et cadre son jugement sur deux mois au lieu de l'horizon de cinq ans. Tout placer sans risque coûterait cher : 2,63 % (question 3.1) au lieu de 6,88 % espérés pour la 60/40, soit environ 382 k€ par an sur 9 000 k€, alors que la règle du conseil limite déjà la perte possible.
- **M. ROUSSELAC** : extrapolation des deux dernières années, forme du biais de représentativité (Kahneman et Tversky, 1973) : deux bonnes années ne changent ni la rentabilité espérée (10,00 %) ni la probabilité d'une baisse de 20 % (15 %). L'allocation qu'il demande ne respecte pas la règle (question 3.3).
- Mme CHAUMERAIS et M. ROUSSELAC regardent la même année 2026 du fonds A, l'une par sa baisse de printemps, l'autre par sa hausse annuelle : c'est un effet de cadrage.

**Protection (item 3.4-04).** Le conseil doit décider à froid et par des règles : une politique de placement écrite, votée avant et non après les mouvements de marché (poche liquide, allocation cible 60/40 avec des bornes, règle de perte, horizon de cinq ans), révisée une fois par an ; un rééquilibrage périodique vers la cible, qui conduit à vendre ce qui a monté et à racheter ce qui a baissé, à l'inverse de l'extrapolation ; l'interdiction des lignes directes sur des titres liés au réseau (fournisseurs, associés) ; une analyse fondée sur les scénarios et la règle, et non sur les performances des derniers mois ; l'avis d'un comité de placement comprenant un professionnel extérieur. Ces règles simples permettent de décider vite dans un environnement complexe sans céder aux heuristiques de chacun (simplexité, Berthoz, 2009).

**Réponses tolérées** : décomposition présentée sur les écarts-types plutôt que sur les variances si la méthode est annoncée (les parts ne s'additionnent alors pas) ; biais de Mme CHAUMERAIS qualifié de biais de statu quo ou de comptabilité mentale, et biais de M. ROUSSELAC qualifié de mimétisme ou de biais de récence, s'ils sont reliés au propos ; tout dispositif de protection pertinent.

**Erreurs fréquentes**
- Affirmer que le risque spécifique est rémunéré parce que l'action est plus risquée.
- Réciter une liste de biais sans les rattacher aux propos des administrateurs (`JUR-T13`) ; faire de la finance comportementale un exposé de psychologie.
- Attribuer le prix Nobel aux deux auteurs de la théorie des perspectives (seul Kahneman l'a reçu), ou attribuer les biais à Berthoz (`JUR-T14`).
- Oublier le lien entre l'activité du fournisseur et celle des associés, qui fait de ce placement un risque de concentration.

**Références** : F10 (Kahneman et Tversky, 1973 ; Berthoz, 2009 ; Fama, 1970 ; Markowitz, 1952) [V programme 5.1 et 5.3] ; F06 § 4.2 (biais à connaître : représentativité, disponibilité, aversion aux pertes, cadrage) [S] ; programme 5.3.a et 5.1.d, guide p. 74 et 76 (risque spécifique et systématique ; biais cognitifs et comportementaux des investisseurs, sans approfondissement psychologique ni mathématique) [V].

---

### 3.5 Sensibilité du fonds obligataire (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Sensibilité = − 4,56 / 1,048 = **− 4,35** ; variation estimée − 4,35 % × 5 400 = **− 235 k€** pour une hausse d'un point (variation exacte − 229 k€) | 0,5 |
| 3.5-02 | Relation inverse : les coupons sont fixes ; quand les taux de marché montent, les flux du fonds sont actualisés à un taux plus élevé et sa valeur baisse ; une baisse des taux produirait un gain du même ordre ; le fonds O n'est donc pas un placement à capital garanti | 0,5 |
| 3.5-03 | Horizon : si le fonds garde sa part obligataire au moins 4,56 ans (la duration), le réinvestissement des coupons à des taux plus élevés compense la perte de valeur ; la perte ne devient définitive qu'en cas de vente forcée, d'où l'utilité de la poche liquide ; la perte de 235 k€ peut s'ajouter à une baisse des actions | 0,5 |

**Calcul (item 3.5-01).** Sensibilité = − duration / (1 + taux actuariel) = − 4,56 / 1,048 = **− 4,35**. Pour une hausse d'un point, la valeur du fonds O baisse d'environ 4,35 % : − 0,0435 × 5 400 = **− 235 k€**. Le calcul exact (valeur des flux de l'obligation équivalente au taux de 5,80 %) donne − 4,24 %, soit − 229 k€ : l'estimation par la sensibilité est une approximation linéaire, d'autant meilleure que la variation des taux est faible.

**Relation inverse (item 3.5-02).** La valeur d'une obligation à taux fixe est la valeur actuelle de ses coupons et de son remboursement. Si les taux de marché passent de 4,80 % à 5,80 %, un investisseur peut acheter des obligations nouvelles qui rapportent 5,80 % : il n'achète les anciennes, qui rapportent 4,80 %, qu'à un prix plus bas. La baisse est d'autant plus forte que la duration est longue. Le fonds O, liquide sous deux jours, n'est donc pas sans risque : sa valeur liquidative baisse quand les taux montent.

**Horizon (item 3.5-03).** La duration est aussi la durée au bout de laquelle les deux effets d'une variation de taux se compensent : la valeur du fonds baisse tout de suite, mais ses coupons et ses remboursements sont réinvestis à des taux plus élevés. Si le fonds de solidarité garde sa part obligataire au moins 4,56 ans, ce qui est cohérent avec l'horizon de cinq ans de la poche de long terme, la hausse des taux ne lui fait pas perdre de rendement sur la période. La perte ne devient définitive que si le fonds doit vendre avant, par exemple pour payer des garanties appelées : c'est une raison de plus de garder une poche liquide suffisante (question 3.1). Dans une mauvaise année, la baisse du fonds O peut s'ajouter à celle des actions : la règle du conseil, calculée avec une corrélation moyenne, doit être suivie avec ce risque en tête.

**Réponses tolérées** : sensibilité exprimée en valeur absolue (4,35) si le sens de la variation est correct ; variation estimée de − 235 k€ calculée avec la sensibilité non arrondie (− 4,354) ; calcul de la variation exacte non demandé, accepté en complément.

**Erreurs fréquentes**
- Multiplier la duration au lieu de la sensibilité par la variation des taux (− 4,56 % au lieu de − 4,35 %).
- Écrire que la valeur du fonds monte quand les taux montent parce que « les obligations rapportent plus ».
- Confondre la liquidité du fonds (rachat rapide) avec la garantie du capital.

**Références** : F07 § 2.1 (relation valeur-taux, duration de Macaulay, sensibilité, approximation linéaire) [S] ; programme 6.2.a, guide p. 78 (diagnostic d'un placement à taux fixe, impact d'une variation de taux sur la valeur par la duration et la sensibilité) [V].

---

### 3.6 Prêts aux associés (4 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Financement direct (émission de titres sur un marché, réservée aux entreprises d'une certaine taille, transparentes et souvent notées) et indirect (intermédiaire qui collecte des ressources et prête) ; M. MAUBLANCHE (300 k€, société de 150 k€ de capitaux propres, sans note ni information publique) n'a accès qu'au financement indirect | 0,5 |
| 3.6-02 | Rôle de la coopérative : elle deviendrait intermédiaire, en transformant les réserves du fonds, apportées par tous les associés, en prêts à quelques-uns ; comme une banque, elle produirait de l'information et suivrait l'emprunteur ; mais elle n'a ni dépôts, ni refinancement, ni diversification hors du réseau, et ses prêts de cinq ans sont illiquides | 0,5 |
| 3.6-03 | Asymétrie d'information (Akerlof, 1970) : la banque distingue mal les bons des mauvais commerçants, applique des conditions moyennes, exige des garanties ou refuse (sélection adverse, rationnement du crédit) ; la coopérative en sait plus (achats, retards de paiement, caisse, visites) et peut mieux choisir ; mais des prêts réservés aux associés refusés par leur banque attirent les risques les plus élevés ; perte espérée 4 % × 50 % = **2,00 %**, rentabilité nette espérée **2,50 %**, inférieure de **2,30 points** au fonds O, probablement surestimée | 1 |
| 3.6-04 | Comité de Bâle : chaque crédit doit être couvert par des fonds propres d'autant plus importants que le risque de l'emprunteur est élevé ; finalisation de Bâle III appliquée dans l'Union européenne depuis le 1er janvier 2025 ; un petit commerçant sans note externe, aux comptes tardifs, est mal noté en interne : son crédit coûte cher en fonds propres, d'où un taux plus élevé, des garanties ou un refus ; aucun ratio à calculer | 1 |
| 3.6-05 | Garantie à 70 % : la banque ne supporte plus que 30 % de la perte, ses fonds propres immobilisés baissent et le crédit devient possible ; le fonds ne décaisse qu'en cas de défaillance (210 k€ au plus pour M. MAUBLANCHE) au lieu de prêter 300 k€ ; la garantie combine l'information de la coopérative et le bilan de la banque | 0,5 |
| 3.6-06 | Exposition sur les associés : avant 1 000 + 4 000 = **5 000 k€**, soit **38,46 %** des 13 000 k€ de ressources ; après 6 500 k€, soit **50,00 %** ; poche de long terme ramenée à 7 500 k€ ; recommandation : enveloppe de prêts limitée et encadrée, préférence pour la garantie portée à 70 % au cas par cas, plafond global d'exposition sur le réseau | 0,5 |

**Financement direct et indirect (items 3.6-01 et 3.6-02).** Une entreprise peut se financer directement auprès des investisseurs, en émettant des actions ou des obligations sur un marché, ou indirectement, par un intermédiaire qui collecte des ressources et les prête. Le financement direct suppose une taille suffisante, une information publique régulière et souvent une notation : ses coûts fixes (frais d'émission, transparence) sont hors de portée d'un magasin qui cherche 300 k€. M. MAUBLANCHE ne peut se financer que par un intermédiaire : sa banque, ou désormais la coopérative. En lui prêtant, la coopérative transformerait les réserves du fonds, constituées sur le résultat de tous les associés, en crédits à quelques-uns : elle jouerait le rôle d'une banque. Elle en aurait l'atout principal, la production d'information et le suivi de l'emprunteur dans une relation de long terme. Elle n'en aurait pas les moyens : pas de dépôts ni d'accès au refinancement, pas de diversification hors d'un réseau de commerçants exposés au même marché, et des prêts de cinq ans qui immobilisent une partie de la poche de long terme.

**Asymétrie d'information (item 3.6-03).** Selon Akerlof (1970), quand l'acheteur ne peut pas distinguer la qualité de ce qu'on lui vend, il paie un prix moyen ; les vendeurs de bonne qualité se retirent, la qualité moyenne baisse, et le marché peut disparaître. Pour le crédit, la banque connaît mal un commerçant indépendant (comptes déposés cinq mois après la clôture, peu détaillés) : si elle applique un taux moyen, les bons emprunteurs le trouvent trop cher et les mauvais l'acceptent ; elle préfère donc exiger des garanties ou refuser, c'est le rationnement du crédit. Le refus opposé à M. MAUBLANCHE ne prouve pas que son projet soit mauvais : il traduit en partie le manque d'information de la banque. La coopérative en sait beaucoup plus : achats mensuels à la centrale, retards de paiement, chiffre d'affaires journalier, visites d'un animateur. Elle peut mieux distinguer les associés solides. Mais l'enveloppe est réservée aux associés que leur banque refuse : elle attirera surtout les dossiers les plus fragiles. C'est une sélection adverse du côté des demandeurs. Avec les taux de l'historique des avances, la perte espérée vaut 4 % × 50 % = **2,00 %** par an, et la rentabilité nette espérée 4,50 − 2,00 = **2,50 %** : moins que le compte à terme (2,80 %) et 2,30 points de moins que le fonds O, sur toute l'enveloppe. Cette estimation est sans doute optimiste, puisque les emprunteurs seront plus risqués que la moyenne des bénéficiaires d'avances ; s'y ajoute un aléa moral après le prêt, si les associés comptent sur la solidarité du réseau en cas de difficulté. Les prêts ne sont donc pas un placement : ce sont une aide, dont le coût doit être assumé et limité.

**Bâle et notation (items 3.6-04 et 3.6-05).** Les règles du comité de Bâle imposent aux banques de couvrir chaque crédit par une part de fonds propres d'autant plus grande que l'emprunteur est risqué ; la finalisation de Bâle III, appliquée dans l'Union européenne depuis le 1er janvier 2025, a renforcé ces exigences. Les fonds propres étant la ressource la plus chère de la banque, un crédit mal noté doit rapporter plus, être garanti, ou être refusé. Un petit commerçant n'a pas de note d'agence : il est noté par la banque à partir de comptes tardifs et peu détaillés, souvent dans les classes de risque élevé. Ces règles renforcent donc le rationnement du crédit aux petits commerçants né de l'asymétrie d'information. Une garantie du fonds portée à 70 % change l'analyse de la banque : sa perte en cas de défaillance porte sur 30 % du prêt, les fonds propres qu'elle doit immobiliser baissent, et le crédit devient possible. Pour le fonds, la garantie ne coûte rien tant que l'associé rembourse et 210 k€ au plus en cas de défaillance de M. MAUBLANCHE, contre 300 k€ décaissés pour un prêt direct. Elle combine l'information de la coopérative, qui choisit les associés à garantir, et le bilan de la banque, qui finance et porte la liquidité.

**Exposition et recommandation (item 3.6-06).**

| k€ | Avant les prêts | Après les prêts |
|---|---:|---:|
| Avances en cours | 1 000 | 1 000 |
| Encours garanti | 4 000 | 4 000 |
| Prêts aux associés | — | 1 500 |
| **Exposition sur les associés** | **5 000** | **6 500** |
| Part des 13 000 k€ de ressources | **38,46 %** | **50,00 %** |

Après les prêts, la moitié des ressources du fonds dépendrait de la santé des associés, donc de la même dépense des ménages en bricolage, et la poche de long terme placée sur les marchés tomberait de 9 000 à 7 500 k€. Le fonds perdrait la diversification qui lui permet de payer quand le réseau souffre. Recommandation au conseil : ne pas consacrer d'emblée 1 500 k€ à des prêts directs ; privilégier, dossier par dossier, une garantie portée à 70 % pour les associés dont les données de la coopérative montrent la solidité, comme M. MAUBLANCHE si ses achats et ses paiements le confirment ; si une enveloppe de prêts est maintenue, la limiter, fixer des critères d'octroi fondés sur ces données, un suivi par les animateurs, et un plafond global d'exposition du fonds sur les associés, garanties comprises ; garder la poche liquide de la question 3.1.

**Réponses tolérées** : exposition rapportée à la seule trésorerie de 12 000 k€ (41,67 % puis 54,17 %) si la base est annoncée ; recommandation de maintenir l'enveloppe de prêts si elle est encadrée et si son coût et ses risques pour le fonds sont reconnus ; mention de l'aléa moral en complément de la sélection adverse.

**Erreurs fréquentes**
- Confondre sélection adverse (avant le contrat : on ne connaît pas la qualité de l'emprunteur) et aléa moral (après le contrat : on ne contrôle pas son comportement).
- Calculer un ratio de fonds propres de la banque : seuls les principes de Bâle sont attendus.
- Analyser les conditions juridiques d'un prêt par la coopérative : les conditions des prêts sont des faits d'énoncé.
- Traiter les prêts comme un placement de rendement, sans perte espérée ni concentration (`JUR-T13`).

**Références** : F06 § 1 (financement direct et indirect, rôle des banques, choix selon la taille et la notation) et § 2 (asymétries d'information, sélection adverse, rationnement) [V guide p. 72-73 ; S] ; F10 (Akerlof, 1970) [V programme 5.1] ; F09 § 2 (Bâle III, principes sans calcul, finalisation de 2017, application dans l'Union européenne depuis le 1er janvier 2025) [V CRR3 art. 2 ; S pour les effets] ; programme 5.1.a, 5.1.b et 2.2.b, guide p. 61 et 72-73 (contraintes bancaires sur l'accès au crédit, exigences de fonds propres, notation ; principes seulement, aucun ratio à calculer) [V].
