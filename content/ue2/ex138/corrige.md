# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 138 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital (MEDAF), F06 marchés financiers, finance comportementale et fintech, F07 risques de taux et de change et trésorerie de groupe, F08 gouvernance et finance durable (obligations vertes), F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels de l'emprunt obligataire vert, de l'émission classique et du crédit à terme ; budget de trésorerie trimestriel, coûts du crédit renouvelable et du découvert ; centralisation ; bêtas, MEDAF, décomposition du risque, deux répartitions, ratios de Sharpe et de Treynor ; prix, duration et sensibilité des obligations ; swap et cap ; position en pesos, cours à terme, vente à terme et option de vente ; barème, liste noire, hors-programme ; interpolations, structure financière, tranches de l'excédent, conditions internes de la centralisation, valeur de la ligne d'obligations, point mort du cap, coûts des paiements, possibilités internes et cours d'indifférence vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un solde de trésorerie erroné repris dans le coût du crédit renouvelable, ou un cours à terme erroné repris dans la comparaison avec l'option).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Emprunt obligataire vert ou crédit à terme : coûts, structure financière, obligation verte, théories du financement, banques ou marché, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives ; `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle | 3,5 |
| 3.2 Trésorerie issue des acomptes : soldes, besoin de l'été 2028, crédit renouvelable ou découvert, supports par horizon ; centralisation avec SERVANDINE et VALCORDE Schweiz | `6.1.b` Discerner les différents types de financement et de placement ; `6.1.a` Appliquer les mécanismes de centralisation de trésorerie | 2,5 |
| 3.3 Réserve de long terme : bêtas, MEDAF, risque systématique et spécifique, deux répartitions, Sharpe et Treynor, diversification, recommandation | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 4 |
| 3.4 Obligations détenues ; crédit à terme couvert par un swap payeur ou par un cap | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3 |
| 3.5 Fintech de paiements internationaux KAMBIORA | `5.4.b` Comprendre le rôle des nouveaux acteurs | 1 |
| 3.6 Peso mexicain : position, cours à terme, possibilités internes, vente à terme et option de vente | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 3 points (7.2.a = 1,5 avec 3.1-01 à 3.1-03 ; 7.2.b = 0,5 avec 3.1-04 ; 7.2.c = 0,5 avec 3.1-05 ; 7.2.d = 0,5 avec 3.1-06) ; 5.1 = 0,5 point (5.1.a avec 3.1-07) ; 6.1 = 2,5 points (6.1.b = 1,5 avec 3.2-01 à 3.2-03 ; 6.1.a = 1 avec 3.2-04 et 3.2-05) ; 5.2 = 1 point (5.2.b avec 3.3-01 et 3.3-02) ; 5.3 = 3 points (5.3.a = 1 avec 3.3-03 et 3.3-04 ; 5.3.c = 1 avec 3.3-05 et 3.3-06 ; 5.3.b = 1 avec 3.3-07 et 3.3-08) ; 6.2 = 3 points (6.2.a = 1 avec 3.4-01 et 3.4-02 ; 6.2.b = 1 avec 3.4-03 et 3.4-04 ; 6.2.c = 1 avec 3.4-05 et 3.4-06) ; 5.4 = 1 point (5.4.b avec 3.5-01 et 3.5-02) ; 6.3 = 3 points (6.3.a = 0,5 avec 3.6-01 ; 6.3.b = 0,5 avec 3.6-02 ; 6.3.c = 1 avec 3.6-03 et 3.6-04 ; 6.3.d = 1 avec 3.6-05 et 3.6-06). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les six questions se traitent indépendamment les unes des autres ; la question 3.5, surtout rédigée, ne doit pas être sacrifiée faute de temps (`JUR-T15`).

Frontière du programme. Les conditions des financements, les engagements de l'obligation verte, les conditions de la centralisation et de la convention de trésorerie, l'agrément de la fintech, les placements et les couvertures sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendues (exclusions de 6.1 et de 7.2). Les primes du cap et de l'option de change sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). Le portefeuille est limité à deux fonds, et les corrélations, les écarts-types et les rentabilités espérées annoncées sont fournis (5.3.b, 5.3.c). Le dossier finance le programme de 120,00 M€ comme une décision prise ; SERVANDINE n'y est étudiée, pour la centralisation, que comme une hypothèse de travail, avec ses seuls soldes de trésorerie : ni sa valeur, ni le prix, ni le financement de l'acquisition ne sont donnés ou attendus.

---

### 3.1 Emprunt obligataire vert ou crédit à terme (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | A : frais 0,80 ; flux 0 après impôt 80,00 − 0,80 + 0,20 = **79,40** ; décaissement annuel après impôt (3,04 + 0,06) × 0,75 = **2,325** (années 1 à 6), **82,325** l'année 7 ; VAN **− 0,133** à 3,00 % (valeur actuelle fournie) et **+ 2,304** à 3,50 % (valeur actuelle 77,096) : coût après impôt **3,03 %** (pour information : 4,04 % avant impôt) | 0,5 |
| 3.1-02 | B : tableau d'amortissement constant (intérêts 3,00 ; 2,40 ; 1,80 ; 1,20 ; 0,60) ; flux 0 après impôt **79,76** ; décaissements après impôt **18,25 ; 17,80 ; 17,35 ; 16,90 ; 16,45** ; VAN **− 0,948** à 2,50 % (valeur actuelle fournie) et **+ 0,180** à 3,00 % (valeur actuelle 79,580) : coût après impôt **2,92 %** (pour information : 3,90 % avant impôt) | 0,5 |
| 3.1-03 | Ce que la comparaison ne mesure pas : le coût de B repose sur un Euribor supposé constant à 2,40 % (couvert par le swap de l'annexe 3.7 : environ 3,07 % après impôt, non exigé) ; durées différentes (7 ans in fine contre 5 ans amortis, durée de vie moyenne de 3 ans) ; B rembourse 16,00 M€ par an sur les flux, A demande 80,00 M€ en 2034 (risque de refinancement) ; garanties et engagement de B ; avantages non chiffrés de A (investisseurs nouveaux, image) | 0,5 |
| 3.1-04 | Dette financière nette **130,00 → 250,00 M€** avec A ou B ; DFN / capitaux propres **0,21 → 0,40** ; DFN / EBITDA **0,83 → 1,60** ; engagement des crédits **0,54 → 1,31** pour 2,50 (marge **185,00 M€**) ; part des banques **83,93 %** → **87,50 %** avec B, **65,28 %** avec A ; commentaire : même effet sur l'endettement, différence de maturité, de dépendance aux banques et de capacité d'emprunt bancaire | 0,5 |
| 3.1-05 | Obligation verte : fonds affectés à la modernisation énergétique (80,00 M€, seule partie éligible), rapport annuel d'affectation et d'impact vérifié, placement des fonds non dépensés ; prime de taux de − 0,15 point = **0,12 M€** par an, absorbée en partie par 0,16 M€ de frais supplémentaires et 0,06 M€ par an de suivi : coût après impôt **3,03 %** contre **3,06 %** pour l'émission classique ; intérêt surtout non financier (investisseurs engagés, crédibilité de la transition, visibilité), contraintes (discipline de dépense, risque d'écoblanchiment et de réputation, coût de reporting) ; pas de majoration du coupon en cas d'échec (différence avec une obligation liée à la durabilité) | 0,5 |
| 3.1-06 | Théories appliquées : financement hiérarchique de Myers et Majluf (1984) (autofinancement 40,00 M€, puis dette ; pas d'émission d'actions) ; théorie du compromis (Myers, 1977) : économie d'impôt sur les intérêts (0,76 M€ la première année avec A, 0,75 M€ avec B) contre coûts de difficultés financières, faibles à 1,60 fois l'EBITDA : la capacité d'endettement existe ; garder une marge de manœuvre (avis de Mme VERNOZAC) est cohérent avec la hiérarchie : la dette bancaire de réserve sert les besoins imprévus | 0,5 |
| 3.1-07 | Banques ou marché : financement intermédié (information privée, relation de long terme, souplesse de renégociation, rapidité, mais garanties, engagement, concentration à 84 %) ; financement direct (diversification des prêteurs, maturité longue, aucune sûreté, mais transparence, coût de l'information publique, taille modeste de 80,00 M€, rigidité) ; discussion des quatre avis et recommandation argumentée, par exemple **A** (taux fixe, maturité adaptée à des actifs longs, lignes bancaires préservées), B couvert restant défendable | 0,5 |

**Coût actuariel de A (item 3.1-01, M€).** Le coût est le taux qui égalise le montant reçu, diminué des frais et augmenté de l'économie d'impôt sur ces frais à la date 0, et la valeur actuelle des décaissements après impôt (annexe 3.9).

| M€ | Date 0 | Années 1 à 6 | Année 7 |
|---|---:|---:|---:|
| Montant reçu − frais (1,00 % × 80,00) | 80,00 − 0,80 = 79,20 | | |
| Économie d'impôt sur les frais | + 0,20 | | |
| Coupon 3,80 % + frais annuels | | − (3,04 + 0,06) = − 3,10 | − 3,10 |
| Économie d'impôt | | + 0,775 | + 0,775 |
| Remboursement | | | − 80,00 |
| **Flux après impôt** | **79,40** | **− 2,325** | **− 82,325** |

À 3,00 % : valeur actuelle fournie 79,533, VAN = 79,40 − 79,533 = **− 0,133**. À 3,50 % : 2,325 × (1 − 1,035⁻⁷) / 0,035 + 80,00 × 1,035⁻⁷ = 2,325 × 6,1145 + 80,00 × 0,7860 = **77,096**, VAN = **+ 2,304**. Coût après impôt = 3,00 % + 0,50 % × 0,133 / 2,437 = **3,03 %**.

**Coût actuariel de B (item 3.1-02, M€).**

| Année | Capital dû en début d'année | Intérêts (3,75 %) | Amortissement | Décaissement avant impôt | Décaissement après impôt |
|---|---:|---:|---:|---:|---:|
| 0 | | frais 0,32, après impôt 0,24 | | flux reçu 79,68 | flux reçu **79,76** |
| 1 | 80,00 | 3,00 | 16,00 | 19,00 | **18,25** |
| 2 | 64,00 | 2,40 | 16,00 | 18,40 | **17,80** |
| 3 | 48,00 | 1,80 | 16,00 | 17,80 | **17,35** |
| 4 | 32,00 | 1,20 | 16,00 | 17,20 | **16,90** |
| 5 | 16,00 | 0,60 | 16,00 | 16,60 | **16,45** |

À 2,50 % : valeur actuelle fournie 80,708, VAN = 79,76 − 80,708 = **− 0,948**. À 3,00 % : 18,25 / 1,03 + 17,80 / 1,03² + 17,35 / 1,03³ + 16,90 / 1,03⁴ + 16,45 / 1,03⁵ = **79,580**, VAN = **+ 0,180**. Coût après impôt = 2,50 % + 0,50 % × 0,948 / 1,128 = **2,92 %**.

**Ce que la comparaison ne mesure pas (item 3.1-03).** B paraît moins cher de 0,11 point, mais les deux coûts ne portent pas sur le même risque ni sur la même durée :
- le coût de B suppose un Euribor de 2,40 % pendant cinq ans ; si VALCORDE fixe son taux par le swap de l'annexe 3.7 (2,60 % + 1,35 point = 3,95 %), le coût après impôt de B monte à environ **3,07 %** (non exigé), au-dessus de A ; le coût de A est certain ;
- A rapporte 80,00 M€ pendant sept ans ; B est amorti dès la première année (durée de vie moyenne : (1 + 2 + 3 + 4 + 5) × 16,00 / 80,00 = **3 ans**), alors que les investissements financés produiront leurs flux sur vingt ans ou plus ; en contrepartie, A concentre un remboursement de 80,00 M€ en 2034, qu'il faudra financer ou refinancer ;
- B exige un nantissement des titres de deux filiales et un engagement financier, A aucune sûreté ; B peut être remboursé par anticipation sans pénalité, A ne prévoit aucun remboursement anticipé ;
- l'obligation verte procure des avantages non chiffrés (nouveaux investisseurs, visibilité, crédibilité de la stratégie de transition) et impose des contraintes (question 3.1-05).

**Structure financière (item 3.1-04, M€).**

| M€ | 31/12/2026 | Après le programme, avec A | Après le programme, avec B |
|---|---:|---:|---:|
| Dettes financières | 280,00 | 360,00 | 360,00 |
| dont emprunts bancaires | 235,00 | 235,00 | 315,00 |
| Trésorerie | 150,00 | 110,00 | 110,00 |
| **Dette financière nette** | **130,00** | **250,00** | **250,00** |
| **DFN / capitaux propres (620,00)** | **0,21** | **0,40** | **0,40** |
| **DFN / EBITDA (156,00)** | **0,83** | **1,60** | **1,60** |
| DFN hors dettes locatives | 85,00 | 205,00 | 205,00 |
| **Engagement des crédits (≤ 2,50)** | **0,54** | **1,31** | **1,31** |
| **Part des banques dans les dettes financières** | **83,93 %** | **65,28 %** | **87,50 %** |

Le programme est payé par 80,00 M€ de dette et 40,00 M€ prélevés sur la trésorerie : la dette financière nette augmente de 120,00 M€ quelle que soit la source. L'endettement reste modéré (0,40 fois les capitaux propres, 1,60 fois l'EBITDA) et l'engagement bancaire laisse une marge de 2,50 × 156,00 − 205,00 = **185,00 M€** de dette nette supplémentaire. Les sources diffèrent ailleurs :
- **B** porte la dépendance aux banques à 87,50 % et consomme une partie de la capacité d'emprunt bancaire, au moment où le groupe peut avoir besoin de ses banques (acquisitions, cautions sur les contrats, besoin de l'été 2028) ; il se rembourse vite (64,00 M€ restant dus fin 2028), ce qui réduit l'endettement plus tôt si les flux le permettent ;
- **A** ramène la part des banques à 65,28 %, allonge la maturité moyenne de la dette et laisse intactes les lignes bancaires, mais crée une échéance unique de 80,00 M€ en 2034.
L'EBITDA de 2026 est maintenu inchangé : les rapports sont prudents, puisque le programme doit réduire les coûts d'énergie de l'usine à partir de 2028.

**Obligation verte (item 3.1-05).** Une obligation verte est une dette dont le produit est **affecté** à des projets environnementaux, avec un suivi et un rapport publiés (F08 § 5.1). Ici, les 80,00 M€ doivent financer la seule modernisation énergétique de l'usine, jugée éligible par l'examinateur externe ; le banc d'essai et les outils numériques sont financés par l'autofinancement. La prime de taux de − 0,15 point (« greenium ») réduit le coupon de 80,00 × 0,15 % = **0,12 M€** par an ; elle est absorbée en partie par les frais supplémentaires (1,00 % au lieu de 0,80 %, soit 0,16 M€) et par les 0,06 M€ annuels de rapport et d'examen : le coût après impôt de A (**3,03 %**) n'est inférieur que de 0,03 point à celui d'une émission classique (**3,06 %**). L'intérêt de l'obligation verte est donc surtout ailleurs :
- accès à des investisseurs engagés (fonds d'investissement responsable) qui élargissent la base des prêteurs, visibilité utile pour une première émission ;
- crédibilité de la stratégie de transition auprès des clients (collectivités, autorités de transport) et des actionnaires, cohérente avec le rapport de durabilité du groupe.
Les contraintes sont réelles : discipline de dépense (les 80,00 M€ doivent être affectés à la modernisation, les fonds non dépensés de 2028 à 2030 placés en supports qui excluent les activités fossiles), rapport annuel vérifié pendant sept ans, risque d'écoblanchiment et de réputation si les travaux prennent du retard ou si les gains énergétiques déçoivent. Contrairement à une obligation liée à la durabilité, le coupon n'est pas majoré si un objectif est manqué : la sanction est de réputation. L'appellation européenne d'obligation verte, facultative, imposerait en plus l'alignement sur la taxonomie et un examinateur enregistré auprès de l'AEMF (non exigé).

**Théories du financement (item 3.1-06).** Selon le financement hiérarchique de Myers et Majluf (1984), l'asymétrie d'information conduit l'entreprise à préférer l'autofinancement, puis la dette, puis en dernier l'émission d'actions, que le marché interprète comme le signe d'une action surévaluée. Le plan respecte cet ordre : 40,00 M€ d'autofinancement, puis 80,00 M€ de dette, sans émission d'actions ; la préférence de Mme VERNOZAC pour des lignes bancaires gardées en réserve s'inscrit dans la même logique (conserver une capacité de financement peu sensible à l'information pour les besoins imprévus). La théorie du compromis (Myers, 1977) justifie de s'endetter tant que l'économie d'impôt sur les intérêts l'emporte sur les coûts de difficultés financières : à 0,83 puis 1,60 fois l'EBITDA, ces coûts sont faibles, et l'économie d'impôt sur les intérêts atteint 25 % × 3,04 = 0,76 M€ la première année avec A (0,78 M€ en comptant les frais annuels de suivi), 0,75 M€ avec B. Le groupe dispose donc d'une capacité d'endettement, que le choix de la source doit préserver.

**Banques ou marché, avis et recommandation (item 3.1-07).** Le **financement intermédié** (crédit à terme) repose sur la banque, qui produit une information privée sur l'emprunteur dans une relation de long terme : décision rapide, renégociation possible, pas de publicité ; en contrepartie, la banque protège son risque par des garanties (nantissement) et un engagement financier, et la concentration sur quelques banques expose le groupe à leurs propres contraintes. Le **financement direct** (obligation) met VALCORDE en relation avec des investisseurs : diversification des prêteurs, maturité longue, aucune sûreté, mais information publique et transparence permanentes (prospectus, communication financière, notation financière sollicitée par le groupe), frais de mise en place, montant de 80,00 M€ modeste pour une émission obligataire (liquidité limitée sur le marché secondaire) et rigidité (pas de renégociation simple).

Les avis se discutent ainsi : Mme DARVENAZ compare un coût à taux variable non couvert à un coût à taux fixe ; M. SANDRANT a raison sur la concentration bancaire (83,93 % aujourd'hui, 87,50 % avec B) et sur l'intérêt d'une première émission pour préparer les suivantes ; Mme VERNOZAC pointe à juste titre le nantissement et la capacité bancaire, et la condition de traçabilité est remplie si le groupe met en place le suivi des dépenses ; M. BRUSSERAND rappelle que B exige une couverture (question 3.4). Recommandation possible : **l'emprunt obligataire vert A**, à taux fixe et sans sûreté, de maturité adaptée à des investissements longs, qui diversifie les prêteurs et garde les lignes bancaires pour le cycle des contrats ; le crédit à terme couvert par un swap reste défendable si le conseil privilégie la souplesse et la rapidité de mise en place.

**Réponses tolérées** : coûts de 3,0 % et 2,9 % ; coûts calculés à la calculatrice financière, sans interpolation (3,03 %, 2,92 %) ; intérêts de B calculés par trimestre, si la convention est signalée ; frais annuels de A oubliés dans le coût (environ 2,97 %) sanctionnés sur l'item 3.1-01 seulement ; part des banques calculée sur la dette hors dettes locatives (100 % puis 74,60 % avec A), si la définition est donnée ; recommandation de B couvert, ou d'un mélange des deux sources, si le coût, le risque de taux, la maturité et la dépendance bancaire sont discutés.

**Erreurs fréquentes**
- Oublier les frais, les frais annuels ou l'économie d'impôt dans le coût actuariel (`JUR-T04`).
- Conclure sur le seul coût de B sans voir qu'il repose sur un Euribor constant.
- Présenter l'obligation verte comme nettement moins chère, ou comme une obligation dont le coupon dépend d'objectifs extra-financiers.
- Citer les théories sans les appliquer à l'ordre du plan et à la capacité d'endettement de VALCORDE (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel) [S] ; F07 § 4.2 (financements : coût, souplesse, garanties, engagements, maturité) [S] ; F08 § 5.1 à 5.3 (obligations vertes, règlement (UE) 2023/2631, coût et intérêt) [V règlement ; S pour le greenium] ; F06 § 1 (financement direct et indirect) [V guide p. 72] ; programme 5.1.a et 7.2.a à 7.2.d, guide p. 72 et 81-82 [V] ; F10, lignes « Myers et Majluf (1984) » et « Myers (1977) » [V programme 7.2].

---

### 3.2 Trésorerie issue des acomptes et centralisation (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Flux nets + 35,00 ; − 25,00 ; − 50,00 ; − 45,00 ; + 55,00 ; soldes de fin de trimestre **95,00 ; 70,00 ; 20,00 ; − 25,00 ; 30,00** M€ ; besoin maximal **25,00 M€ fin septembre 2028** (un seul trimestre négatif) ; excédent maximal de 95,00 M€ fin 2027 | 0,5 |
| 3.2-02 | Crédit renouvelable : intérêts **198 056 €** + commission de non-utilisation **111 250 €** = **309 306 €**, taux effectif **4,84 %** ; découvert : intérêts **287 500 €** + commission du plus fort découvert **37 500 €** = **325 000 €**, taux effectif **5,09 %** ; choix : crédit renouvelable, moins cher et surtout confirmé pour 5 ans (découvert révocable) | 0,5 |
| 3.2-03 | Supports par horizon : **20,00 M€** disponibles jusqu'à fin juin 2028 (compte à terme ou titres de créances à 9 mois) ; **40,00 M€** jusqu'à fin mars 2028 (6 mois) ; excédent supplémentaire de fin 2027 (jusqu'à 35,00 M€) et fluctuations en OPCVM monétaire ; obligations d'entreprises et fonds exclus (horizon inférieur à un an, acomptes à restituer en travaux, risque de moins-value) ; besoin de l'été couvert par le crédit renouvelable | 0,5 |
| 3.2-04 | Sans centralisation : VALCORDE SA **+ 153 333 €**, SERVANDINE **− 207 000 €**, VALCORDE Schweiz **+ 7 667 €**, total **− 46 000 €** ; avec : solde net + 18 000 000 €, intérêts **+ 96 600 €**, frais 4 500 €, total **+ 92 100 €** ; gain **138 100 €** (essentiellement le découvert de SERVANDINE à 4,50 % remplacé par les excédents du groupe) | 0,5 |
| 3.2-05 | Conditions et limites : convention de trésorerie, conditions internes (SERVANDINE paie 3,40 % au lieu de 4,50 %, économie 50 600 € ; VALCORDE Schweiz reçoit 2,10 % au lieu de 0,50 % ; non exigé), limite de 25 M€ ; pour SERVANDINE : hypothèse de travail seulement, banque, logiciel et lignes de crédit propres à renégocier, autonomie de ses dirigeants, risque de contagion ; comptes en francs suisses, dollars canadiens et pesos hors du dispositif ; dépendance à une banque | 0,5 |

**Prévisions de trésorerie de VALCORDE SA (item 3.2-01, M€).**

| M€ | T4 2027 | T1 2028 | T2 2028 | T3 2028 | T4 2028 |
|---|---:|---:|---:|---:|---:|
| Encaissements | 310,00 | 255,00 | 240,00 | 225,00 | 330,00 |
| Décaissements | 275,00 | 280,00 | 290,00 | 270,00 | 275,00 |
| Flux net | + 35,00 | − 25,00 | − 50,00 | − 45,00 | + 55,00 |
| **Solde de fin de trimestre** (départ 60,00) | **95,00** | **70,00** | **20,00** | **− 25,00** | **30,00** |

Les acomptes de l'automne gonflent la trésorerie jusqu'à 95,00 M€ fin 2027 ; elle est ensuite consommée par les décaissements des chantiers jusqu'à un besoin de **25,00 M€ fin septembre 2028**, au terme de la saison de montage, avant les acomptes de l'automne 2028. Cette trésorerie appartient en grande partie aux clients : ce sont des avances sur des travaux à réaliser, qui ne constituent pas un excédent durable.

**Coût du besoin de T3 2028 (item 3.2-02, euros ; 92 jours).**

| Euros | Intérêts | Commissions | **Coût** | **Taux effectif** |
|---|---:|---:|---:|---:|
| Crédit renouvelable (2,40 % + 0,70 point = 3,10 %) | 25 000 000 × 3,10 % × 92 / 360 = 198 056 | non-utilisation : 0,25 % × (40 000 000 × 458 jours − 25 000 000 × 92 jours) / 360 = 111 250 | **309 306** | **4,84 %** |
| Découvert (2,40 % + 2,10 points = 4,50 %) | 25 000 000 × 4,50 % × 92 / 360 = 287 500 | plus fort découvert : 0,05 % × 25 000 000 × 3 = 37 500 | **325 000** | **5,09 %** |

La commission de non-utilisation est payée sur cinq trimestres (25 556 ; 25 278 ; 25 278 ; 9 583 ; 25 556 €), soit 458 jours sur 40 000 000 €, diminués des 25 000 000 € tirés au troisième trimestre de 2028 ; le taux effectif rapporte le coût à 25 000 000 × 92 / 360 = 6 388 889 €. Le crédit renouvelable coûte 15 694 € de moins et, surtout, il est **confirmé** pour cinq ans : la banque s'engage, alors que le découvert, révocable, peut être réduit au moment où le groupe en a besoin, et que 25,00 M€ approchent sa limite de 30,00 M€. La commission de non-utilisation est le prix de cette sécurité, utile pour un groupe dont les flux dépendent du calendrier des contrats.

**Supports de placement et de financement (item 3.2-03).** Le placement suit l'horizon pendant lequel chaque tranche reste disponible, d'après les soldes prévus :

| Tranche (à partir d'octobre 2027) | Horizon | Support adapté |
|---|---|---|
| 20,00 M€ (solde minimal d'octobre 2027 à juin 2028) | 9 mois, jusqu'au 30 juin 2028 | compte à terme de 9 mois (2,55 %, capital garanti), ou titres de créances à 9 mois d'émetteurs bien notés (2,60 %, risque de l'émetteur) |
| 40,00 M€ (le reste des 60,00 M€, disponible tant que le solde dépasse 60,00) | 6 mois, jusqu'au 31 mars 2028 | compte à terme de 6 mois (2,45 %) ou titres de créances à 6 mois (2,50 %) |
| jusqu'à 35,00 M€ reçus au quatrième trimestre (dont 10,00 M€ jusqu'à fin mars) et variations courantes | quelques semaines à 3 mois | OPCVM monétaire (environ 2,20 %, rachat quotidien) ou compte à terme de 3 mois pour la part stable |
| besoin de 25,00 M€ au troisième trimestre de 2028 | un trimestre | tirage du crédit renouvelable confirmé |

Les obligations d'entreprises (environ 3,30 %) et a fortiori des fonds actions ne conviennent pas : tout l'excédent sera consommé avant septembre 2028, et une hausse des taux ou une baisse des marchés obligerait à vendre avec une moins-value des sommes dues aux clients sous forme de travaux. La priorité est la sécurité du capital et la liquidité, puis la rentabilité. La réserve de long terme de l'annexe 3.5, d'un autre horizon, relève d'une autre logique (question 3.3).

**Centralisation (item 3.2-04, euros, 92 jours).**

| Euros | Solde moyen | Sans centralisation | Avec centralisation |
|---|---:|---:|---:|
| VALCORDE SA (2,00 %) | + 30 000 000 | + 153 333 | |
| SERVANDINE (4,50 %) | − 18 000 000 | − 207 000 | |
| VALCORDE Schweiz, compte en euros (0,50 %) | + 6 000 000 | + 7 667 | |
| Compte centralisateur (2,10 %) | + 18 000 000 | | + 96 600 |
| Frais (3 × 1 500) | | | − 4 500 |
| **Total** | | **− 46 000** | **+ 92 100** |
| **Gain** | | | **+ 138 100** |

Sans centralisation, le groupe paie 4,50 % sur le découvert de SERVANDINE pendant que VALCORDE SA et VALCORDE Schweiz placent leurs excédents à 2,00 % et 0,50 %. Le gain se décompose ainsi : 18 000 000 × (4,50 % − 2,10 %) × 92 / 360 = 110 400 € sur le découvert supprimé, 6 000 000 × (2,10 % − 0,50 %) × 92 / 360 = 24 533 € sur l'excédent suisse, 30 000 000 × (2,10 % − 2,00 %) × 92 / 360 = 7 667 € sur celui de VALCORDE SA, moins 4 500 € de frais.

**Conditions et limites (item 3.2-05).** Les conditions internes répartissent le gain sans le modifier : SERVANDINE paie 3,40 % au lieu de 4,50 % (économie de 50 600 €), VALCORDE Schweiz reçoit 2,10 % au lieu de 0,50 % (24 533 €), VALCORDE SA garde le reste (62 967 €) (calculs non exigés). Le dispositif apporte aussi une vision quotidienne de la trésorerie en euros, réduit le recours au découvert et renforce le pouvoir de négociation du groupe. Ses limites :
- **pour SERVANDINE** : la centralisation n'est étudiée qu'à titre d'hypothèse de travail ; elle suppose que la société fasse effectivement partie du groupe, signe la convention de trésorerie, abandonne ou renégocie sa banque et ses lignes de crédit, et raccorde son logiciel de trésorerie ; ses dirigeants perdent la maîtrise de leur trésorerie, et le groupe finance un découvert qui peut traduire un besoin durable : la limite de 25 M€ et un suivi du besoin de SERVANDINE s'imposent ;
- **pour le groupe** : risque qu'une difficulté d'une filiale pèse sur toutes les autres, dépendance accrue à la Banque MERVALLON, conditions internes à justifier pour chaque société ;
- **hors euro** : les comptes en francs suisses, dollars canadiens et pesos ne peuvent pas être compensés sans conversion (coût et risque de change, règles locales) ; seul le compte en euros de VALCORDE Schweiz est intégré.

**Réponses tolérées** : coûts calculés sur un besoin moyen raisonné, si la méthode est cohérente ; commission de non-utilisation calculée sur le seul troisième trimestre de 2028 (9 583 €, coût 207 639 €), si le candidat signale que la ligne est confirmée pour 5 ans et en discute ; tranches présentées par date plutôt que par montant ; titres de créances préférés au compte à terme, si le risque de l'émetteur est mentionné ; centralisation notionnelle proposée comme variante pour SERVANDINE tant que l'acquisition n'est pas réalisée.

**Erreurs fréquentes**
- Confondre le flux net du trimestre et le solde cumulé.
- Placer les acomptes en obligations ou en fonds pour leur rendement, sans tenir compte de l'horizon.
- Calculer la centralisation sans les frais, ou additionner les soldes en francs suisses et en euros.
- Traiter SERVANDINE comme une filiale acquise sans signaler l'hypothèse de travail (`JUR-T03`).

**Références** : F07 § 4.1 (centralisation, cash pooling physique, limites) et § 4.2 (supports de placement et de financement) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 3.3 Réserve de trésorerie de long terme : deux fonds (4 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Bêtas : O = 0,25 × 6 / 15 = **0,10** ; I = 0,75 × 18 / 15 = **0,90** ; interprétation (I suit presque le marché, O en est presque indépendant) | 0,5 |
| 3.3-02 | Rentabilités exigées (MEDAF) : O 3,5 % + 0,10 × 5,5 % = **4,05 %**, I **8,45 %** ; écarts avec les rentabilités annoncées **+ 0,35 point** (O) et **− 0,45 point** (I) ; interprétation : I ne rémunère pas tout son risque systématique ; O rémunère des risques (taux, crédit) que l'indice actions ne mesure pas, limite du MEDAF : valorisée, non exigée ; prudence sur des rentabilités annoncées par le vendeur | 0,5 |
| 3.3-03 | Décomposition : I variance 324,00 %², systématique 0,90² × 225 = **182,25 %²** (**56,25 %**), spécifique **141,75 %²** (écart-type 11,91 %) ; O 36,00 %², systématique **2,25 %²** (**6,25 %**), spécifique **33,75 %²** ; part systématique = corrélation² | 0,5 |
| 3.3-04 | Risque systématique (marché, conjoncture, taux, inflation), non diversifiable et seul rémunéré selon le MEDAF ; risque spécifique (propre aux titres du fonds), éliminable par diversification, non rémunéré ; application aux deux fonds | 0,5 |
| 3.3-05 | Covariance 0,15 × 6 × 18 = **16,20 %²** ; prudente : rentabilité **5,12 %**, variance 41,18 %², écart-type **6,42 %**, bêta **0,26** ; équilibrée : **6,20 %**, variance 98,10 %², écart-type **9,90 %**, bêta **0,50** | 0,5 |
| 3.3-06 | Sharpe : prudente **0,25**, équilibrée **0,27** (O seul 0,15, I seul 0,25 : non exigé) ; Treynor : prudente **6,23 %**, équilibrée **5,40 %** ; interprétation : le classement s'inverse ; le ratio de Sharpe (risque total) est le plus pertinent pour une réserve qui constitue un placement isolé | 0,5 |
| 3.3-07 | Diversification au sens de Markowitz (1952) : écarts-types inférieurs aux moyennes pondérées (**8,40 %** et **12,00 %**, corrélation de 1), réduction de **1,98** et **2,10 points** ; la répartition prudente a presque le risque de O seul (6,42 % contre 6,00 %) pour 0,72 point de rentabilité de plus | 0,5 |
| 3.3-08 | Rôle de la corrélation (plus elle est faible, plus le gain est grand ; nul à 1) ; la diversification n'élimine pas le risque commun ; recommandation argumentée pour une réserve de cinq ans destinée aux garanties (par exemple la répartition prudente, compte tenu de l'objectif de sécurité et de l'écart négatif de I) | 0,5 |

**Bêtas et MEDAF (items 3.3-01 et 3.3-02).** Le bêta mesure la sensibilité de la rentabilité d'un fonds à celle du marché : bêta = covariance (fonds, indice) / variance de l'indice = corrélation × écart-type du fonds / écart-type de l'indice.

| | O – Fonds obligataire | I – Fonds actions d'infrastructures |
|---|---:|---:|
| Bêta | 0,25 × 6 / 15 = **0,10** | 0,75 × 18 / 15 = **0,90** |
| Rentabilité exigée selon le MEDAF | 3,5 % + 0,10 × 5,5 % = **4,05 %** | 3,5 % + 0,90 × 5,5 % = **8,45 %** |
| Rentabilité espérée annoncée | 4,40 % | 8,00 % |
| **Écart (annoncée − exigée)** | **+ 0,35 point** | **− 0,45 point** |

Le fonds I amplifie presque autant que le marché ses variations (bêta 0,90) ; le fonds O n'en suit qu'un dixième. Selon le MEDAF, seul ce risque systématique doit être rémunéré : le fonds I promet 0,45 point de moins que ce qu'exigerait son bêta (frais de gestion, prix élevé des infrastructures cotées) ; le fonds O promet 0,35 point de plus. Ce surplus ne signifie pas forcément une bonne affaire : la rentabilité d'un fonds obligataire rémunère des risques de taux et de crédit que l'indice actions ne capte pas, ce qui illustre une limite du MEDAF à un seul facteur. Enfin, ces rentabilités sont annoncées par le gérant qui vend les fonds : ce sont des hypothèses, pas des garanties.

**Risque systématique et spécifique (items 3.3-03 et 3.3-04).** Variance de l'indice : 15² = 225 %².

| %² | O | I |
|---|---:|---:|
| Variance totale | 6² = 36,00 | 18² = 324,00 |
| Risque systématique (bêta² × 225) | 2,25 (**6,25 %**) | 182,25 (**56,25 %**) |
| Risque spécifique | **33,75** (écart-type 5,81 %) | **141,75** (écart-type 11,91 %) |

Le risque **systématique** vient des facteurs qui touchent tout le marché (conjoncture, taux, inflation, crises) : on ne peut pas l'éliminer en diversifiant, et c'est le seul que le marché rémunère selon le MEDAF. Le risque **spécifique** tient aux titres du fonds (sociétés concessionnaires, émetteurs obligataires) : il se réduit par la diversification et n'est pas rémunéré. La part systématique est égale au carré de la corrélation avec l'indice (0,75² = 56,25 %). Pour le fonds O, l'essentiel du risque échappe à l'indice actions : il relève des taux et du crédit, systématiques pour le marché obligataire mais non mesurés ici.

**Deux répartitions (items 3.3-05 et 3.3-06).** Covariance des deux fonds : 0,15 × 6 × 18 = **16,20 %²**.

| | Prudente (80 % O, 20 % I) | Équilibrée (50 % O, 50 % I) |
|---|---:|---:|
| Rentabilité espérée | 0,8 × 4,40 + 0,2 × 8,00 = **5,12 %** | **6,20 %** |
| Variance | 0,64 × 36 + 0,04 × 324 + 2 × 0,8 × 0,2 × 16,20 = **41,18 %²** | 0,25 × 36 + 0,25 × 324 + 2 × 0,25 × 16,20 = **98,10 %²** |
| **Écart-type** | **6,42 %** | **9,90 %** |
| Écart-type sans diversification (corrélation de 1) | 8,40 % | 12,00 % |
| Bêta | 0,8 × 0,10 + 0,2 × 0,90 = **0,26** | **0,50** |
| Ratio de Sharpe (5,12 − 3,5) / 6,42 | **0,25** | (6,20 − 3,5) / 9,90 = **0,27** |
| Ratio de Treynor (5,12 − 3,5) / 0,26 | **6,23 %** | 2,70 / 0,50 = **5,40 %** |

Le ratio de Sharpe rapporte la prime de rentabilité au risque total ; le ratio de Treynor, au seul risque systématique. Ils classent les répartitions en sens inverse : l'équilibrée rémunère un peu mieux le risque total, la prudente rémunère mieux le risque de marché (le fonds I, d'écart négatif, pèse plus dans l'équilibrée). Le ratio de Treynor convient à un portefeuille qui n'est qu'une petite partie d'un patrimoine diversifié ; la réserve de VALCORDE est un placement isolé, dont tout le risque compte : le ratio de Sharpe est le plus pertinent, et l'écart entre 0,25 et 0,27 est faible.

**Diversification et recommandation (items 3.3-07 et 3.3-08).** Selon Markowitz (1952), le risque d'un portefeuille dépend des covariances entre les titres, et pas seulement de leurs risques propres. La corrélation des deux fonds n'étant que de 0,15, l'écart-type de chaque répartition est inférieur à la moyenne pondérée des écarts-types : 6,42 % au lieu de 8,40 % (− **1,98 point**) et 9,90 % au lieu de 12,00 % (− **2,10 points**). La répartition prudente a presque le risque du seul fonds O (6,42 % contre 6,00 %) pour une rentabilité supérieure de 0,72 point : ajouter un actif plus risqué mais peu corrélé améliore le couple rentabilité-risque (ratio de Sharpe 0,25 contre 0,15). Plus la corrélation est faible, plus le gain est grand ; avec une corrélation de 1, il disparaît. La diversification n'élimine cependant que le risque spécifique : une crise qui touche à la fois les actions et les obligations ferait baisser les deux fonds.

La réserve sert à payer des garanties de bon fonctionnement sur deux à cinq ans, et la direction ne prévoit pas de l'utiliser avant cinq ans : elle peut supporter des fluctuations, mais pas une perte importante au moment d'un appel de garantie. La **répartition prudente** convient le mieux : écart-type de 6,42 %, rentabilité espérée de 5,12 % (1,62 point au-dessus du taux sans risque), faible exposition au marché (bêta 0,26) et part limitée du fonds I, dont la rentabilité annoncée est inférieure à la rentabilité exigée. Une année défavorable d'un écart-type ramènerait la rentabilité à environ − 1,30 % contre − 3,70 % pour l'équilibrée (indication, non exigée). L'équilibrée rapporte 1,08 point de plus, soit environ 162 000 € par an sur 15 000 000 €, au prix d'un risque une fois et demie plus élevé.

**Réponses tolérées** : bêta calculé par la covariance (0,25 × 6 × 15 / 225), résultat identique ; variances exprimées en décimales (0,0036 ; 0,0324) ; écart avec le MEDAF présenté comme un alpha de Jensen ; recommandation de l'équilibrée si l'horizon long, le ratio de Sharpe et l'acceptation du risque sont argumentés ; mention du portefeuille de variance minimale (environ 94 % de O, non exigé).

**Erreurs fréquentes**
- Calculer le bêta comme le rapport des écarts-types, sans la corrélation.
- Calculer l'écart-type d'une répartition comme la moyenne pondérée des écarts-types (`JUR-T12`).
- Appliquer la part systématique à l'écart-type au lieu de la variance.
- Confondre les dénominateurs des ratios de Sharpe et de Treynor.

**Références** : F02 § 2 (MEDAF, bêta) [S] ; F10, lignes « Markowitz (1952) », « Sharpe (1964) » et « Treynor (1965) » [V programme 5.3 ; MEDAF au programme 5.2] ; programme 5.2.b et 5.3.a à 5.3.c, guide p. 74-76 [V].

---

### 3.4 Obligations détenues ; couverture du crédit à terme (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Prix pour 100 € : **100,00** à 3,00 % ; **96,37** à 4,00 % ; **103,81** à 2,00 % ; ligne de 150 000 titres : **15 000 000 €**, **14 455 516 €** (**− 544 484 €**, − 3,63 %) et **15 571 159 €** (**+ 571 159 €**, + 3,81 %) | 0,5 |
| 3.4-02 | Duration **3,83 ans**, sensibilité **− 3,72** (variation estimée − 3,72 % pour + 1 point, exacte − 3,63 %) ; relation inverse entre valeur et taux ; la réserve n'est exposée qu'en cas de cession avant l'échéance : détenues jusqu'en 2031, les obligations sont remboursées au pair ; horizon de la réserve (5 ans) supérieur à la duration | 0,5 |
| 3.4-03 | Sans couverture : **637 000 €** (3,15 %) et **1 001 000 €** (4,95 %) ; swap : différentiel **− 161 778 €** (versé) à 1,80 %, **+ 202 222 €** (reçu) à 3,60 % ; coût net **798 778 €** dans les deux cas, taux effectif **3,95 %** | 0,5 |
| 3.4-04 | Cap : prime du trimestre **91 000 €** ; à 1,80 % : pas de versement, coût net **728 000 €** (**3,60 %**) ; à 3,60 % : versement **273 000 €**, coût net **819 000 €** (**4,05 %**, taux maximal) | 0,5 |
| 3.4-05 | Option de taux de gré à gré : droit, prime payée, abandon possible ; cap dans la monnaie (Euribor 2,40 % > 2,25 %) : valeur intrinsèque **30 333 €**, valeur temps **60 667 €** ; différence avec un contrat sur un marché organisé (standardisation, chambre de compensation) | 0,5 |
| 3.4-06 | Point mort : cap et swap équivalents pour un Euribor de **2,15 %** ; le cap coûte au plus **20 222 €** (0,10 point) de plus que le swap et économise **70 778 €** à 1,80 % ; à l'Euribor du jour (2,40 %), le swap est moins cher ; recommandation argumentée (par exemple swap, sauf anticipation d'une baisse nette), en lien avec le choix de 3.1 | 0,5 |

**Obligations détenues (items 3.4-01 et 3.4-02).**

| | Taux actuariel | Prix pour 100 € | Ligne de 150 000 titres | Variation |
|---|---:|---:|---:|---:|
| Aujourd'hui | 3,00 % | 100,00 | 15 000 000 € | — |
| Hausse | 4,00 % | 3 × (1 − 1,04⁻⁴) / 0,04 + 100 × 1,04⁻⁴ = **96,37** | **14 455 516 €** | **− 544 484 €** (− 3,63 %) |
| Baisse | 2,00 % | **103,81** | **15 571 159 €** | **+ 571 159 €** (+ 3,81 %) |

Duration au taux de 3,00 % : (1 × 2,9126 + 2 × 2,8278 + 3 × 2,7454 + 4 × 91,5142) / 100 = **3,83 ans** ; sensibilité = − 3,83 / 1,03 = **− 3,72** : une hausse d'un point fait baisser le prix d'environ 3,72 % (variation exacte − 3,63 %, la relation n'étant pas linéaire). La valeur d'une obligation à taux fixe est la somme de flux fixes actualisés au taux du marché : si le taux monte, la valeur baisse, car un acheteur exige que le coupon de 3,00 % lui procure 4,00 %. Pour la réserve, la perte n'est réalisée qu'en cas de vente avant 2031 : détenues jusqu'à l'échéance, les obligations sont remboursées au pair ; l'horizon de la réserve (cinq ans) dépasse la duration, et la hausse des taux améliore en contrepartie le placement des coupons. Le risque subsiste si un appel de garantie important oblige à vendre après une hausse des taux.

**Crédit à terme au premier trimestre de 2028 (items 3.4-03 et 3.4-04, euros ; 80 000 000 €, 91 jours).**

| Euribor 3 mois | 1,80 % | 3,60 % |
|---|---:|---:|
| Intérêts du crédit : 80 000 000 × (Euribor + 1,35 point) × 91 / 360 | 637 000 | 1 001 000 |
| **Sans couverture** (taux effectif) | **637 000** (3,15 %) | **1 001 000** (4,95 %) |
| Différentiel du swap : 80 000 000 × (Euribor − 2,60 %) × 91 / 360 | − 161 778 (versé) | + 202 222 (reçu) |
| **Avec le swap** (taux effectif) | **798 778** (3,95 %) | **798 778** (3,95 %) |
| Versement du cap : 80 000 000 × max (0 ; Euribor − 2,25 %) × 91 / 360 | 0 | + 273 000 |
| Prime du cap : 80 000 000 × 0,45 % × 91 / 360 | − 91 000 | − 91 000 |
| **Avec le cap** (taux effectif) | **728 000** (3,60 %) | **819 000** (4,05 %) |
| Écart cap − swap | − 70 778 | + 20 222 |

Le **swap** payeur de taux fixe transforme le crédit à taux variable en crédit à taux fixe : VALCORDE paie toujours 2,60 % + 1,35 point = **3,95 %**, et renonce au bénéfice d'une baisse de l'Euribor (elle verse 161 778 € à 1,80 %). Le **cap** plafonne le taux à 2,25 % + 1,35 + 0,45 = **4,05 %** et laisse le bénéfice d'une baisse (3,60 % à 1,80 %), contre une prime payée dans tous les cas.

**Le cap, option de taux, et le choix de la couverture (items 3.4-05 et 3.4-06).** Le cap est une série d'options de gré à gré négociées avec la Banque MERVALLON : VALCORDE achète le droit, et non l'obligation, de recevoir la différence entre l'Euribor et 2,25 % ; elle paie une prime et supporte le risque de sa banque. Sur un marché organisé, des options sur contrats à terme d'Euribor offriraient une couverture comparable, standardisée et garantie par une chambre de compensation, mais moins ajustée au nominal amorti et aux dates du crédit. La prime du trimestre (91 000 €) se décompose en une **valeur intrinsèque** de 80 000 000 × (2,40 % − 2,25 %) × 91 / 360 = **30 333 €** (le cap serait exercé si l'Euribor restait à son niveau du jour : il est dans la monnaie) et une **valeur temps** de **60 667 €**, qui rémunère la possibilité d'une hausse ou d'une baisse d'ici au début de chaque trimestre.

Le cap et le swap coûtent autant quand Euribor + 1,35 + 0,45 = 3,95 %, soit un Euribor de **2,15 %** : au-dessous, le cap est moins cher ; au-dessus, le swap l'est, l'écart étant plafonné à 0,10 point (20 222 € par trimestre). Au niveau du jour de l'Euribor (2,40 %), le taux effectif serait de 3,95 % avec le swap et de 4,05 % avec le cap. Le swap est donc préférable si la direction anticipe des taux stables ou en hausse et veut un coût certain, ce qui rejoint l'objectif d'un plan de financement prévisible ; le cap ne se justifie que si elle anticipe une baisse nette de l'Euribor sous 2,15 %, ou si elle veut garder la possibilité de rembourser le crédit par anticipation sans avoir à dénouer un swap. Couvert par le swap, B coûte environ 3,07 % après impôt, contre 3,03 % pour A : la couverture confirme l'intérêt de l'obligation verte à taux fixe. Le nominal du swap ou du cap doit suivre l'amortissement du crédit (80 M€ en 2028, 64 M€ en 2029…).

**Réponses tolérées** : prix de 96,4 et 103,8 ; duration de 3,8 ans ; taux effectifs exprimés en coût annuel ; recommandation du cap si l'anticipation d'une baisse et la souplesse sont argumentées, ou d'aucune couverture si le candidat retient A en 3.1 et le dit ; mention d'un tunnel comme variante moins chère, sans calcul.

**Erreurs fréquentes**
- Appliquer le prix d'exercice du cap à l'Euribor majoré de la marge, ou oublier la marge dans le coût net.
- Inverser le sens du différentiel du swap pour un payeur de taux fixe.
- Calculer la prime ou les intérêts sur un an au lieu de 91 jours.
- Conclure qu'une obligation à taux fixe ne présente aucun risque parce que son coupon est fixe.

**Références** : F07 § 2.1 (exposition, relation valeur-taux, duration et sensibilité), § 2.2 (swap), § 2.3 (cap, prime donnée, valeur intrinsèque et valeur temps) et § 2.4 (choix d'une couverture) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.2.a à 6.2.c, guide p. 78 [V].

---

### 3.5 La fintech de paiements internationaux KAMBIORA (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Contre-valeur annuelle 18 000 000 € ; banque : 1,30 % × 18 000 000 + 12 × 25 = **234 300 €** ; KAMBIORA : 0,65 % × 18 000 000 + 12 × 400 = **121 800 €** ; économie **112 500 €** par an ; autres apports : paiement le jour même, suivi en temps réel, raccordement au logiciel comptable, comptes en pesos qui permettent de payer avec les pesos reçus du client | 0,5 |
| 3.5-02 | Risques : jeune société non rentable, dépendante de ses levées de fonds ; risque opérationnel (interruption de deux jours en 2026, retards de paiement sur les chantiers), cybersécurité et fraude au virement, données de paiement confiées à un tiers ; cantonnement des fonds et agrément (faits d'énoncé) qui limitent le risque sur les sommes en transit ; place face à la banque : nouvel acteur spécialisé sur un service rentable, désintermédiation partielle, pression sur les marges, mais ni crédit ni couverture : la banque reste nécessaire ; commentaire de M. BRUSSERAND excessif | 0,5 |

**Coût et apports (item 3.5-01, euros).**

| Euros, sur douze mois | Banque MERVALLON | KAMBIORA |
|---|---:|---:|
| Marge de change (sur 18 000 000) | 1,20 % : 216 000 | 0,35 % : 63 000 |
| Commission proportionnelle | 0,10 % : 18 000 | 0,30 % : 54 000 |
| Frais fixes | 12 × 25 = 300 | 12 × 400 = 4 800 |
| **Coût annuel** | **234 300** (1,30 %) | **121 800** (0,68 %) |

KAMBIORA divise presque par deux le coût des paiements (**112 500 €** d'économie par an), surtout grâce à une marge de change plus faible : la banque se rémunère moins par la commission visible que par l'écart de cours. La fintech apporte aussi la rapidité (crédit le jour même au lieu de deux à quatre jours, ce qui peut améliorer la relation avec les sous-traitants et le respect des délais de chantier), la traçabilité de chaque paiement et le raccordement au logiciel comptable. Ses comptes en pesos permettraient de garder une partie des pesos reçus du client et de payer les sous-traitants sans double conversion, ce qui réduit aussi l'exposition au change (question 3.6).

**Risques et place du nouvel acteur (item 3.5-02).** KAMBIORA est une jeune société qui n'est pas encore rentable et dépend de ses levées de fonds : sa disparition ou un changement de modèle obligerait à revenir en urgence à la banque. Le cantonnement des fonds des clients et l'agrément d'établissement de paiement (faits d'énoncé) protègent les sommes en transit, pas la continuité du service. L'interruption de deux jours en 2026 montre le risque opérationnel : un paiement en retard peut arrêter un chantier. Le raccordement au logiciel comptable et les paiements en ligne exposent aux cyberattaques et aux fraudes au virement ; l'identification préalable de chaque sous-traitant, exigée par la fintech au titre de la lutte contre le blanchiment, est une contrainte mais aussi une protection.

KAMBIORA illustre le rôle des **nouveaux acteurs** de la finance numérique : une fintech spécialisée sur un service rentable des banques (le paiement international et le change au comptant), qui le rend moins cher et plus rapide grâce à sa plateforme. Elle désintermède en partie les banques et les oblige à baisser leurs marges ; VALCORDE peut s'en servir pour renégocier avec la Banque MERVALLON. Mais elle n'offre ni crédit, ni couverture à terme, ni options de change, ni relation de conseil : le groupe a toujours besoin de sa banque pour le crédit renouvelable, les couvertures du peso et le crédit à terme éventuel. Le commentaire de M. BRUSSERAND est donc excessif : KAMBIORA est un complément pour les paiements courants, à tester sur une partie des flux, la banque restant la solution de secours.

**Réponses tolérées** : économie exprimée en points de la contre-valeur (0,63 point) ; mention de la concurrence des banques qui créent leurs propres offres en ligne ou rachètent des fintechs ; rapprochement avec les plateformes de financement, si la différence (paiement et non financement) est faite.

**Erreurs fréquentes**
- Comparer les seules commissions en oubliant la marge de change.
- Décrire la fintech sans l'appliquer aux paiements mexicains de VALCORDE (`JUR-T13`).
- Voir dans la fintech un substitut complet à la banque (`JUR-M02`).

**Références** : F06 § 6 (fintechs : principes, avantages, risques) [S] ; F09 (fraude au virement, cybersécurité, LCB-FT) [S] ; programme 5.4.b (l. 601), guide p. 51 [V].

---

### 3.6 Le peso mexicain (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Positions : 13/03/2028 : 200 − 50 − 30 = **+ 120 000 000 MXN** ; 13/09/2028 : 150 − 50 = **+ 100 000 000 MXN** ; total **+ 220 000 000 MXN**, position **longue** et ouverte ; contre-valeur **6 000 000 €**, **5 000 000 €**, **11 000 000 €** ; risque de baisse du peso ; baisse de 10 % (cours 22,2222) : **− 1 100 000 €** | 0,5 |
| 3.6-02 | Cours à terme = 20,0000 × (1 + 8,40 % × 182 / 360) / (1 + 2,40 % × 182 / 360) = **20,5994** ; points de swap **+ 5 994** ; l'euro cote en **report** (le peso en déport), le taux du peso étant supérieur à celui de l'euro ; vente à terme : 120 000 000 / 20,5994 = **5 825 412 €**, soit **174 588 €** de moins qu'au comptant du jour (écart de taux, pas une commission) | 0,5 |
| 3.6-03 | Compensation déjà réalisée (80 000 000 MXN payés avec les pesos reçus, sans conversion) ; achats locaux : position du 13 mars réduite à **80 000 000 MXN**, couverture naturelle durable, mais charge de travail perdue à Bressonnaz et qualité à vérifier ; facturation de 40 % en euros pour le 13 septembre : position réduite à **40 000 000 MXN**, remise **45 000 €** | 0,5 |
| 3.6-04 | Avance ou retard : paiement anticipé du client contre un escompte de 0,50 % (environ 50 000 €) : réduit la durée d'exposition, utile si le peso doit baisser ; retard du paiement de VALCORDE México : déplace le risque à l'intérieur du groupe sans le supprimer (position du 13 mars accrue de 50 000 000 MXN pour VALCORDE SA) ; position totale ramenée à 120 000 000 MXN après les deux techniques ; garanties externes et avance en devises : non exigées, valorisées si elles sont citées | 0,5 |
| 3.6-05 | Option : prime 1,20 % × 120 000 000 / 20,0000 = **72 000 €** (en dehors de la monnaie : valeur intrinsèque nulle, non exigé) ; à **19,2000** : abandon, 6 250 000 − 72 000 = **6 178 000 €** ; à **22,4000** : exercice à 20,8000, 5 769 231 − 72 000 = **5 697 231 €** (montant minimal garanti) | 0,5 |
| 3.6-06 | Comparaison : l'option rapporte **352 588 €** de plus que le terme à 19,2000 et **128 182 €** de moins à 22,4000 ; cours d'indifférence 120 000 000 / (5 825 412 + 72 000) = **20,3479** ; au comptant du jour (20,0000), l'option l'emporterait ; recommandation argumentée (par exemple achats locaux, puis vente à terme du solde pour un montant certain, ou option si la direction ne croit pas à la baisse du peso que traduit le report) | 0,5 |

**Position (item 3.6-01).**

| MXN | 13 mars 2028 | 13 septembre 2028 | Total |
|---|---:|---:|---:|
| Encaissement du client | 200 000 000 | 150 000 000 | 350 000 000 |
| VALCORDE México et sous-traitants | − 80 000 000 | − 50 000 000 | − 130 000 000 |
| **Position** | **+ 120 000 000** | **+ 100 000 000** | **+ 220 000 000** |
| Contre-valeur au comptant (20,0000) | 6 000 000 € | 5 000 000 € | **11 000 000 €** |

VALCORDE SA recevra plus de pesos qu'elle n'en paiera : sa position est **longue** et **ouverte** tant qu'elle n'est pas couverte. Elle craint une baisse du peso, c'est-à-dire, en cotation au certain, une hausse du cours : si le peso perd 10 %, le cours passe à 20,0000 / 0,90 = 22,2222 et la position ne vaut plus que 9 900 000 €, soit **− 1 100 000 €**.

**Cours à terme (item 3.6-02).** Cours à terme = 20,0000 × (1 + 0,084 × 182 / 360) / (1 + 0,024 × 182 / 360) = 20,0000 × 1,042467 / 1,012133 = **20,5994** ; points de swap = **+ 5 994**. Le taux du peso (8,40 %) dépasse celui de l'euro (2,40 %) : un euro vaut plus de pesos à terme qu'au comptant, l'euro cote en **report** et le peso en déport. La vente à terme garantit 120 000 000 / 20,5994 = **5 825 412 €**, soit 174 588 € de moins qu'au comptant du jour : ce n'est pas une perte, mais l'écart de taux entre les deux devises (la banque qui achète les pesos à terme les emprunte et place les euros), qui reflète aussi la dépréciation du peso attendue par le marché.

**Possibilités internes (items 3.6-03 et 3.6-04).**
- **Compensation des flux** : elle est déjà faite ; sans elle, VALCORDE SA vendrait 200 000 000 MXN puis en rachèterait 80 000 000 : la position brute serait plus forte et les frais de change doublés. C'est la première des couvertures, sans coût.
- **Achats locaux** : en faisant acheter au Mexique, en pesos, les structures métalliques des gares, VALCORDE SA ajoute 40 000 000 MXN de décaissements le 13 mars : position ramenée à **80 000 000 MXN** (4 000 000 € au comptant). C'est une couverture naturelle et durable, qui rapproche les coûts de la monnaie des recettes, mais elle retire une charge de travail aux ateliers de Bressonnaz (coûts fixes à absorber, enjeu social) et suppose de vérifier la qualité des fournisseurs locaux pour des pièces de sécurité.
- **Facturation en euros** : refusée pour le 13 mars, elle est possible pour le 13 septembre : 40 % de 150 000 000 MXN, soit 3 000 000 € reçus en euros au cours de 20,0000, réduisent la position de cette échéance à 150 000 000 × 60 % − 50 000 000 = **40 000 000 MXN** ; la remise coûte 1,50 % × 3 000 000 = **45 000 €**, beaucoup moins que la perte de 300 000 € qu'une baisse de 10 % du peso infligerait aux 60 000 000 MXN ainsi convertis (non exigé). Le risque passe en partie au client.
- **Avance ou retard (termaillage)** : faire payer le client un mois plus tôt contre un escompte de 0,50 % (1 000 000 MXN, environ 50 000 €) raccourcit l'exposition et se justifie si la direction anticipe une baisse rapide du peso ; retarder le paiement de VALCORDE México ne réduit pas le risque du groupe : VALCORDE SA garderait 50 000 000 MXN de plus le 13 mars, que sa filiale devrait de toute façon recevoir.
Après les achats locaux et la facturation partielle en euros, la position totale tombe à 80 000 000 + 40 000 000 = **120 000 000 MXN**. Les garanties externes (assurance change d'un organisme public d'assurance export) et l'avance en devises (emprunter des pesos à 8,40 % et les convertir aujourd'hui) sont d'autres solutions, la seconde étant coûteuse vu le taux du peso.

**Vente à terme ou option de vente (items 3.6-05 et 3.6-06, euros).** Prime : 1,20 % × 120 000 000 / 20,0000 = **72 000 €**. Au prix d'exercice de 20,8000, l'option donne moins d'euros qu'au comptant du jour : elle est en dehors de la monnaie, sa valeur intrinsèque est nulle et toute la prime est de la valeur temps.

| Cours le 13 mars 2028 | 19,2000 (hausse du peso) | 22,4000 (baisse du peso) |
|---|---:|---:|
| Exercice de l'option | non (19,2000 < 20,8000) | oui |
| Montant en euros | 120 000 000 / 19,2000 = 6 250 000 | 120 000 000 / 20,8000 = 5 769 231 |
| **Montant net avec l'option** (prime déduite) | **6 178 000** | **5 697 231** |
| Vente à terme | 5 825 412 | 5 825 412 |
| Sans couverture | 6 250 000 | 5 357 143 |
| Écart option − terme | + 352 588 | − 128 182 |

L'option garantit au minimum **5 697 231 €**, soit 128 182 € de moins que le terme dans le pire des cas, et laisse le bénéfice d'une hausse du peso (352 588 € de plus à 19,2000). Elle devient préférable au terme dès que le cours du 13 mars est inférieur à 120 000 000 / (5 825 412 + 72 000) = **20,3479** : si le peso restait à son cours du jour (20,0000), l'option rapporterait 5 928 000 €, plus que le terme. Le choix dépend donc de ce que la direction attend : le cours à terme intègre une baisse du peso de près de 3 % en six mois ; si elle n'y croit pas, l'option est intéressante ; si elle veut un montant certain pour protéger la marge du contrat, la vente à terme s'impose. Recommandation possible : mettre en œuvre les achats locaux, puis vendre à terme le solde de l'échéance de mars (80 000 000 MXN) ; négocier la facturation partielle en euros pour septembre et couvrir le solde à l'approche de l'échéance ; l'option reste une solution pour une part de la position si le conseil accepte de payer la prime.

**Réponses tolérées** : cours à terme obtenu par la formule approchée (comptant × [1 + (taux du peso − taux de l'euro) × 182 / 360] = 20,6067), si elle est signalée ; montants arrondis à la dizaine d'euros ; couverture calculée sur la position réduite par les achats locaux (80 000 000 MXN : terme 3 883 608 €, option 3 798 154 € au minimum), si le candidat l'annonce ; recommandation de l'option ou du terme, si le montant minimal, le cours d'indifférence et l'anticipation sont discutés.

**Erreurs fréquentes**
- Qualifier de courte la position d'un exportateur, ou oublier les décaissements en pesos.
- Inverser le report et le déport en cotation au certain.
- Exercer l'option de vente quand le cours est inférieur au prix d'exercice, ou oublier la prime dans le montant net.
- Présenter la facturation en euros ou le termaillage comme gratuits.

**Références** : F07 § 3.1 (cotation, position), § 3.2 (techniques internes : termaillage, compensation, facturation, garanties externes, avance en devises) et § 3.3 (terme, options : prime donnée, valeur intrinsèque et valeur temps) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].
