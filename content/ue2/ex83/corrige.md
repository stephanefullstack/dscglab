# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 83 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital, F07 risques de taux et de change, F10 auteurs et théories, F11 données de marché, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (rentabilité exigée des capitaux propres et CMPC du projet ; VAN, TRI, indices de profitabilité, VAN globales et TRI globaux des projets A et B, VAN d'encadrement des TRI, TRI du flux différentiel ; VAN des trois scénarios de mortalité, espérance, écart-type, coefficient de variation et probabilité d'une VAN négative ; VAN du scénario central avec un prix en baisse de 5 % ; VAN de la conservation des parcs de la rivière ; tunnel de taux et cap seul dans les trois scénarios, primes, bornes du taux effectif ; flux et coûts actuariels avant et après IS de l'emprunt aux deux taux de calcul et du crédit-bail ; barème, liste noire, hors-programme ; primes de risque, valeurs acquises, sensibilité au prix et prix qui annule la VAN, marge des parcs qui annule la VAN de l'arrêt, exposition au risque de taux et rapports de la dette financière nette à l'EBITDA vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un CMPC erroné à la question 2.1, repris dans les VAN des questions 2.2 et 2.3, ou un taux effectif maximal du tunnel erroné à la question 2.6, repris dans le coût de l'emprunt à la question 2.7).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Rentabilité exigée des capitaux propres par le MEDAF, CMPC du projet, prime de risque du projet et de l'activité historique, limites de l'estimation | `5.2.c` Maîtriser les principaux modèles d'évaluation du risque financier utilisés en finance ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché | 3 |
| 2.2 Flux, VAN, TRI et indice de profitabilité des projets A et B, conflit de classement, VAN globale et TRI global sur un horizon commun, projet retenu | `7.1.a` Évaluer et classer des projets en milieu certain | 3 |
| 2.3 VAN de la nurserie dans trois scénarios de mortalité, espérance, écart-type, probabilité d'une VAN négative, sensibilité au prix, risque du projet pour le groupe | `7.1.b` Évaluer et classer des projets en milieu incertain | 2,5 |
| 2.4 VAN de l'arrêt des parcs de la rivière, création de valeur et éléments non chiffrés | `7.1.c` Déterminer la création de valeur à travers la décision d'investissement ou de désinvestissement | 1,5 |
| 2.5 Exposition du groupe au risque de taux, effet d'une hausse d'un point avant et après le nouvel emprunt | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt | 1,5 |
| 2.6 Coût de l'emprunt variable sans couverture, avec le tunnel et avec le cap seul dans trois scénarios, bornes du taux effectif, position recommandée | `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux | 2,5 |
| 2.7 Coûts actuariels de l'emprunt et du crédit-bail, rapport de la dette financière nette à l'EBITDA de la clause bancaire, financement recommandé | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants | 3 |
| **Total** | | **17** |

Répartition par sous-partie : 5.2 : 3 points (5.2.c 2, 5.2.a 1) ; 7.1 : 7 points (7.1.a 3, 7.1.b 2,5, 7.1.c 1,5) ; 6.2 : 4 points (6.2.a 1,5, 6.2.b 2,5) ; 7.2 : 3 points (7.2.a 1,5, 7.2.b 1,5). Part du calcul : environ 11 points (2.1-01, 2.1-02, 2.2-01 à 2.2-03, 2.2-05, 2.3-01 à 2.3-03, 2.4-01, 2.4-02, 2.5-01, 2.6-01 à 2.6-03, 2.7-01 à 2.7-03). Part de l'analyse : environ 6 points. Les questions 2.6 et 2.7, en fin de dossier, valent 5,5 points : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 2.1 Coût du capital du projet (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Rentabilité exigée des capitaux propres du projet : 4,0 % + 1,40 × 5,0 % = **11,00 %** ; aucun ajustement du bêta, donné pour la structure cible | 0,5 |
| 2.1-02 | Coût de la dette après impôt 5,00 % × 0,75 = **3,75 %** ; CMPC = 60 % × 11,00 % + 40 % × 3,75 % = **8,10 %**, taux à appliquer aux flux d'exploitation des projets | 0,75 |
| 2.1-03 | Prime de risque différente : le projet a un risque systématique plus élevé que l'élevage sur l'estran (coûts fixes élevés, ventes plus sensibles à la conjoncture) ; prime de l'actif 8,10 − 4,0 = 4,10 points contre 7,00 − 4,0 = 3,00 points ; les mortalités, risque surtout spécifique, ne relèvent pas le bêta ; un taux unique de 7,00 % ferait accepter des projets trop risqués pour leur rentabilité | 1 |
| 2.1-04 | Limites : bêta d'aquaculteurs cotés plus grands et d'autres espèces, mesuré sur le passé ; MEDAF qui ne rémunère que le risque systématique alors que les associés exploitants (82 %) ne sont pas diversifiés ; facteur de taille absent (Fama et French) ; prime de marché et taux sans risque supposés ; conclusion : 8,10 % est un minimum pour les associés exploitants, à compléter par une analyse du risque (question 2.3) | 0,75 |

**Rentabilité exigée des capitaux propres (0,5 pt).** Le MEDAF (Sharpe, 1964) donne la rentabilité exigée par des actionnaires diversifiés : ke = taux sans risque + bêta × prime de risque du marché = 4,0 % + 1,40 × 5,0 % = **11,00 %**. Le bêta de 1,40 est mesuré pour une structure de 40 % de dette, égale à la structure cible du projet : il n'y a ni désendettement ni réendettement à faire (annexe 2.4).

**CMPC (0,75 pt).** Les flux des projets sont des flux d'exploitation, avant frais financiers (annexe 2.7) : ils rémunèrent ensemble les prêteurs et les actionnaires et s'actualisent donc au coût moyen pondéré du capital, et non au coût des capitaux propres.
- Coût de la dette après impôt : 5,00 % × (1 − 25 %) = **3,75 %**.
- CMPC = 11,00 % × 60 % + 3,75 % × 40 % = 6,60 % + 1,50 % = **8,10 %**.

**Pourquoi un taux différent de 7,00 % (1 pt).**
- Le taux d'actualisation dépend du risque **du projet**, non de celui de l'entreprise qui le porte. Les projets A et B ne ressemblent pas à l'élevage sur l'estran : coûts fixes élevés (énergie de pompage, personnel, entretien), qui créent un levier opérationnel, et ventes supplémentaires plus sensibles aux achats des restaurants et de l'export, donc à la conjoncture. Leur risque systématique est plus fort : bêta de 1,40 pour les aquaculteurs intensifs comparables.
- Rapportée au taux sans risque, la prime exigée sur l'actif est de **4,10 points** pour le projet (8,10 − 4,0) contre **3,00 points** pour l'activité historique (7,00 − 4,0). Plus l'incertitude non diversifiable est forte, plus la rentabilité exigée est élevée.
- Le risque de mortalité, très fort pour NACRIVE, est en grande partie **spécifique** : il dépend de la température de l'eau de la baie et du golfe, pas de la conjoncture. Un investisseur diversifié peut l'éliminer en détenant d'autres titres (Markowitz, 1952) ; le MEDAF ne le rémunère pas. Il ne justifie donc pas une prime plus forte : il est traité par les scénarios de la question 2.3, pas par le taux.
- Actualiser les projets au taux de 7,00 % de l'activité historique gonflerait leur VAN et ferait accepter, à terme, des projets plus risqués que l'activité du groupe sans exiger la rentabilité qui correspond à ce risque.

**Limites de l'estimation pour les associés de NACRIVE (0,75 pt).**
- **Comparables** : cinq aquaculteurs cotés, plus grands, qui élèvent aussi des poissons ; leur bêta, mesuré sur des cours passés, n'est qu'une approximation de celui d'une nurserie d'huîtres non cotée.
- **Hypothèses du MEDAF** : seul le risque systématique est rémunéré. C'est vrai pour OCÉVAL Développement, qui détient une trentaine de participations ; ce ne l'est pas pour les trois associés exploitants, qui détiennent 82 % du capital et dont l'essentiel du patrimoine est investi dans NACRIVE : ils supportent le risque total, mortalités comprises, et exigent en pratique plus que 11,00 %.
- **Facteur de taille** : le modèle à trois facteurs de Fama et French (1993) ajoute au marché une prime de taille et une prime de valeur ; une petite société non cotée comme NACRIVE porterait une prime de taille que le MEDAF ignore.
- **Paramètres** : la prime de marché de 5,0 %, le taux sans risque de 4,0 % et la structure cible sont des hypothèses ; un écart d'un point sur la prime de marché change le ke de 1,40 point et le CMPC de 0,84 point.
- **Conclusion** : 8,10 % est un plancher raisonnable pour les projets ; pour des associés peu diversifiés, la décision doit aussi tenir compte du risque total, mesuré par les scénarios.

**Réponses tolérées** : CMPC présenté avec les rapports D / CP = 2/3 (même résultat) ; mention d'une prime de taille ou de liquidité ajoutée au ke, si le candidat garde 8,10 % pour les calculs demandés ou explique son choix ; prime de risque comparée sur le coût des capitaux propres (7,00 points pour le projet) plutôt que sur le CMPC.

**Erreurs fréquentes**
- Actualiser les flux d'exploitation à 11,00 % (coût des capitaux propres) ou au coût de l'emprunt (5,00 % ou 3,75 %) : le taux d'actualisation ne dépend pas du financement particulier du projet.
- Désendetter puis réendetter le bêta alors que l'annexe le donne pour la structure cible : calcul inutile, sans effet ici (`JUR-E02` : appliquer la formule donnée par l'énoncé, ici aucune).
- Appliquer le taux de 7,00 % de l'activité historique à tous les projets du groupe.
- Expliquer la prime plus élevée par les seules mortalités, sans distinguer risque spécifique et risque systématique (`JUR-T14`).

**Références** : F02 § 2 (MEDAF et ses limites), § 5 (CMPC, valeurs de marché, structure cible) et § 7 (Fama et French, principe seulement) [S] ; F10 (Sharpe, 1964 ; Markowitz, 1952 ; Fama et French, 1993) [V programme 5.2 et 5.3] ; F11 § 1 et § 2 (taux sans risque de 4 %, prime de marché de 5 %) [V] ; programme 5.2.a et 5.2.c, guide p. 74-75 [V].

---

### 2.2 Projets A et B en avenir certain (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Flux : A : EBITDA 2,80 − 1,36 = 1,44 ; IS 25 % × (1,44 − 0,72) = 0,18 ; flux **1,26** de 2028 à 2036, **2,06** en 2037 (+ 0,20 + 0,60), **− 7,40** à la date 0 ; B : EBITDA 1,10 ; IS 25 % × (1,10 − 0,60) = 0,125 ; flux **0,975** de 2028 à 2032, **1,175** en 2033, **− 3,80** à la date 0 | 0,5 |
| 2.2-02 | VAN à 8,10 % : A **1,38 M€**, B **0,82 M€** ; indices de profitabilité : A **1,19**, B **1,22** | 0,5 |
| 2.2-03 | TRI par interpolation : A **11,93 %** (entre 11 % et 12 %), B **14,78 %** (entre 14 % et 15 %) | 0,5 |
| 2.2-04 | Conflit : la VAN classe A, le TRI et l'IP classent B ; explication par la taille (7,40 contre 3,80), la durée (10 ans contre 6) et le réinvestissement implicite au TRI ; taux d'indifférence voisin de 10,40 % (non exigé) | 0,5 |
| 2.2-05 | Horizon commun de dix ans à 6,00 % : valeurs acquises A **17,41**, B **8,84** ; VAN globales A **0,59 M€**, B **0,26 M€** ; TRI globaux A **8,93 %**, B **8,81 %** | 0,75 |
| 2.2-06 | Classement : les deux critères globaux retiennent **A**, qui crée le plus de valeur ; les deux projets étant exclusifs, A est retenu en avenir certain | 0,25 |

**Flux des projets (0,5 pt).** Flux annuel = EBITDA − IS sur (EBITDA − dotations), soit EBITDA × 0,75 + dotations × 0,25.

| M€ | A, nurserie à terre | B, filières en eau profonde |
|---|---:|---:|
| Investissement + BFR à la date 0 (31/12/2027) | − 7,20 − 0,20 = **− 7,40** | − 3,60 − 0,20 = **− 3,80** |
| EBITDA supplémentaire (chiffre d'affaires − charges décaissées) | 2,80 − 1,36 = 1,44 | 1,80 − 0,70 = 1,10 |
| Dotations aux amortissements | 7,20 / 10 = 0,72 | 3,60 / 6 = 0,60 |
| IS à 25 % sur (EBITDA − dotations) | 0,18 | 0,125 |
| **Flux annuel** | **1,26** (2028 à 2036) | **0,975** (2028 à 2032) |
| Dernière année : + BFR récupéré + valeur résiduelle | 2037 : 1,26 + 0,20 + 0,60 = **2,06** | 2033 : 0,975 + 0,20 = **1,175** |

**VAN et indices de profitabilité (0,5 pt).** Coefficients à 8,10 % : [1 − 1,081^−10] / 0,081 = 6,679921 et 1,081^−10 = 0,458926 ; [1 − 1,081^−6] / 0,081 = 4,608889 et 1,081^−6 = 0,626680.
- VAN(A) = 1,26 × 6,679921 + 0,80 × 0,458926 − 7,40 = 8,42 + 0,37 − 7,40 = **1,38 M€**.
- VAN(B) = 0,975 × 4,608889 + 0,20 × 0,626680 − 3,80 = 4,49 + 0,13 − 3,80 = **0,82 M€**.
- IP(A) = (1,38 + 7,40) / 7,40 = **1,19** ; IP(B) = (0,82 + 3,80) / 3,80 = **1,22**.

**TRI (0,5 pt).**
- Projet A : VAN à 11 % = + 0,302 ; VAN à 12 % = − 0,023 (non exigées). TRI = 11 % + 0,302 / (0,302 + 0,023) × 1 % = **11,93 %**.
- Projet B : VAN à 14 % = + 0,083 ; VAN à 15 % = − 0,024. TRI = 14 % + 0,083 / (0,083 + 0,024) × 1 % = **14,78 %** (14,77 % exact).

**Conflit et explication (0,5 pt).**

| Critère | Projet A | Projet B | Classement |
|---|---:|---:|---|
| VAN à 8,10 % | 1,38 | 0,82 | A |
| TRI | 11,93 % | 14,78 % | B |
| Indice de profitabilité | 1,19 | 1,22 | B |

Les deux projets sont rentables isolément (VAN positives, TRI supérieurs au CMPC), mais un seul peut être financé. Les critères divergent pour trois raisons :
- **la taille** : A engage 7,40 M€, B 3,80 M€. La VAN mesure la valeur créée en euros, le TRI et l'IP une rentabilité par euro investi ;
- **la durée et la chronologie** : A produit des flux pendant dix ans, B pendant six ; les flux lointains de A pèsent moins quand le taux monte, si bien que sa VAN, plus forte à 8,10 %, s'annule à un taux plus bas ;
- **le réinvestissement implicite** : le TRI suppose que les flux intermédiaires sont réinvestis au TRI lui-même (14,78 % pour B), la VAN au CMPC. Ces hypothèses ne sont pas réalistes pour B pendant les quatre années où A produit encore.

Le flux différentiel A − B (− 3,60 à la date 0 ; + 0,285 de 2028 à 2032 ; + 0,085 en 2033 ; + 1,26 de 2034 à 2036 ; + 2,06 en 2037) a un TRI de **10,40 %** (non exigé) : c'est le taux d'indifférence. En dessous, A a la VAN la plus forte ; au CMPC de 8,10 %, A l'emporte.

**VAN globale et TRI global sur dix ans (0,75 pt).** Les deux projets sont comparés sur le même horizon, la fin de 2037 : les flux de B, qui s'arrêtent en 2033, sont réinvestis à 6,00 % jusqu'en 2037. Coefficient de capitalisation de dix flux à 6 % : (1,06^10 − 1) / 0,06 = 13,180795 ; de six flux : (1,06^6 − 1) / 0,06 = 6,975319 ; 1,06^4 = 1,262477.

| M€ | Projet A | Projet B |
|---|---:|---:|
| Valeur acquise | 1,26 × 13,180795 + 0,80 = **17,41** (fin 2037) | (0,975 × 6,975319 + 0,20) × 1,262477 = 7,00 × 1,262477 = **8,84** (fin 2037) |
| Valeur acquise actualisée à 8,10 % (× 0,458926) | 7,99 | 4,06 |
| **VAN globale** (− décaissement de la date 0) | **0,59** | **0,26** |
| **TRI global** = (valeur acquise / décaissement)^(1/10) − 1 | (17,41 / 7,40)^0,1 − 1 = **8,93 %** | (8,84 / 3,80)^0,1 − 1 = **8,81 %** |

**Classement (0,25 pt).** Avec un taux de réinvestissement explicite de 6,00 %, inférieur au CMPC, les deux VAN globales baissent (les flux sont réinvestis moins bien qu'au CMPC), mais la VAN globale **et** le TRI global classent A en tête : le conflit tenait à l'hypothèse de réinvestissement implicite au TRI et à la durée plus courte de B. Le projet **A, la nurserie à terre**, est retenu en avenir certain : c'est celui qui crée le plus de valeur parmi deux projets exclusifs.

**Réponses tolérées** : VAN de 1,38 ou 1,39 et de 0,81 ou 0,82 selon les arrondis ; TRI de 11,9 % à 12,0 % et de 14,7 % à 14,8 % selon les taux d'encadrement ; VAN globale et TRI global de B calculés sur six ans (VAN globale 0,59 M€, TRI global 10,72 %), si le candidat explique ensuite qu'ils ne sont pas comparables à ceux de A et refait la comparaison sur dix ans, ou si sa conclusion repose sur la VAN globale sur un horizon commun ; flux de A et de B présentés en séparant la valeur résiduelle et le BFR.

**Erreurs fréquentes**
- Oublier la récupération du BFR ou l'impôt sur l'EBITDA, ou calculer l'impôt sur l'EBITDA sans déduire les dotations (`JUR-T04` : acquis du DCG).
- Retenir B parce que son TRI est le plus élevé, sans analyser la divergence (`JUR-I05`).
- Comparer des TRI globaux calculés sur des durées différentes (10 et 6 ans), ou capitaliser les flux au CMPC (la VAN globale est alors égale à la VAN).
- Calculer le TRI global sur la valeur acquise actualisée.

**Références** : F01 § 4 (construction des flux, VAN, TRI, indice de profitabilité, VAN globale et TRI global) et § 8 (arrondis) [S] ; programme 7.1.a, guide p. 80-81 (projets mutuellement exclusifs, conflit VAN / TRI, hypothèse de réinvestissement, VANG / TRIG) [V].

---

### 2.3 La nurserie dans trois scénarios de mortalité (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Chiffre d'affaires 2,08 / 2,80 / 3,20 ; flux 0,72 / 1,26 / 1,56 ; VAN : mortalités modérées **− 2,22 M€**, comparables **1,38 M€**, très fortes **3,39 M€** | 0,75 |
| 2.3-02 | Espérance **1,26 M€** ; variance 3,79 ; écart-type **1,95 M€** ; probabilité d'une VAN négative **20 %** | 0,75 |
| 2.3-03 | Sensibilité : − 0,14 M€ de VAN par point de baisse du prix ; VAN pour une baisse de 5 % : **0,68 M€** ; baisse qui annule la VAN **9,86 %**, soit un prix de **7,21 €** le kilo | 0,5 |
| 2.3-04 | Conclusion : risque élevé (écart-type supérieur à l'espérance, une chance sur cinq de perdre) mais la nurserie rapporte le plus quand les mortalités sont fortes, donc quand le reste du groupe souffre : elle réduit le risque global du groupe ; marge de sécurité faible sur le prix ; projet retenu avec un suivi des mortalités et des prix | 0,5 |

**VAN par scénario (0,75 pt).** Flux annuel = (tonnes × 8,00 € − 1,36) × 0,75 + 0,72 × 0,25 ; en 2037, + 0,80 (BFR et valeur résiduelle).

| M€ | Probabilité | Chiffre d'affaires | Flux 2028 à 2036 | Flux actualisés (× 6,679921) | + 0,80 × 0,458926 − 7,40 | VAN |
|---|---:|---:|---:|---:|---:|---:|
| Mortalités modérées | 20 % | 260 t × 8,00 = 2,08 | 0,72 | 4,81 | − 7,03 | **− 2,22** |
| Mortalités comparables | 50 % | 350 t × 8,00 = 2,80 | 1,26 | 8,42 | − 7,03 | **1,38** |
| Mortalités très fortes | 30 % | 400 t × 8,00 = 3,20 | 1,56 | 10,42 | − 7,03 | **3,39** |

**Espérance et risque (0,75 pt).**
- E(VAN) = 0,20 × (− 2,22) + 0,50 × 1,38 + 0,30 × 3,39 = − 0,44 + 0,69 + 1,02 = **1,26 M€**.
- Variance = 0,20 × (− 2,22 − 1,26)² + 0,50 × (1,38 − 1,26)² + 0,30 × (3,39 − 1,26)² = 2,43 + 0,01 + 1,35 = **3,79** ; écart-type = **1,95 M€** ; coefficient de variation = 1,95 / 1,26 = 1,54 (non exigé).
- Probabilité d'une VAN négative = probabilité des mortalités modérées = **20 %**.

**Sensibilité au prix (0,5 pt).** Une baisse de 1 % du prix réduit le chiffre d'affaires de 2,80 × 1 % = 0,028 M€ par an, le flux de 0,028 × 0,75 = 0,021 M€ et la VAN de 0,021 × 6,679921 = **0,14 M€**.
- Baisse de 5 % (7,60 € le kilo) : VAN = 1,38 − 5 × 0,14 = **0,68 M€**.
- Baisse qui annule la VAN : 1,3838 / 0,1403 = **9,86 %**, soit un prix de 8,00 × (1 − 9,86 %) = **7,21 €** le kilo.

**Conclusion sur le risque (0,5 pt).**
- L'espérance de VAN (1,26 M€) reste positive, un peu inférieure à la VAN du scénario central. Le risque est élevé : l'écart-type dépasse l'espérance et la nurserie détruit 2,22 M€ si les étés redeviennent cléments (une chance sur cinq).
- Ce risque est d'une nature particulière : la nurserie gagne le plus quand les mortalités sont très fortes, c'est-à-dire quand les parcs du groupe perdent le plus d'huîtres. Ses flux varient **en sens inverse** de ceux de l'activité historique : elle réduit la variabilité des résultats du groupe, comme un actif peu ou négativement corrélé réduit le risque d'un portefeuille (Markowitz, 1952). Le scénario défavorable au projet (mortalités modérées) est favorable au reste du groupe.
- La VAN est très sensible au prix : une baisse de 10 % suffit à l'annuler, alors qu'un retour d'étés cléments ferait justement remonter l'offre d'huîtres et baisser les prix. Les deux risques (moins d'huîtres sauvées, prix plus bas) iraient alors dans le même sens.
- **Conclusion** : la nurserie est retenue (espérance positive, effet stabilisateur sur le groupe), à condition de suivre chaque année les mortalités et les prix, de vendre une partie des juvéniles à d'autres conchyliculteurs sous contrat et de ne pas l'engager dans des coûts fixes supplémentaires avant d'avoir observé ses premiers résultats. Le projet B, plus petit, réduit moins ce risque, mais il n'a pas été étudié par scénario : la comparaison reste incomplète.

**Réponses tolérées** : espérance de 1,26 ou 1,27 et écart-type de 1,94 à 1,95 selon les arrondis ; espérance calculée à partir du flux espéré (347 tonnes, soit 1,242 par an), qui donne le même résultat ; seuil de prix de 7,20 € ou 7,21 € ; sensibilité exprimée en élasticité (variation de la VAN rapportée à la variation du prix).

**Erreurs fréquentes**
- Calculer l'écart-type sans pondérer par les probabilités, ou sur n − 1.
- Appliquer la baisse de prix aux charges, ou oublier l'impôt sur la perte de chiffre d'affaires.
- Évoquer une méthode hors programme (tables statistiques, tirages aléatoires répétés) : la probabilité se lit sur les trois scénarios donnés.
- Conclure sur la seule espérance, sans le risque ni le lien avec l'activité du groupe (`JUR-T13`).

**Références** : F01 § 5 (milieu probabilisable : espérance, variance et écart-type de la VAN pondérés par les probabilités) [S] ; F10 (Markowitz, 1952, diversification) [V programme 5.3] ; programme 7.1.b, guide p. 81 (analyses de scénarios, espérance et écart-type de la VAN, analyses de sensibilité ; techniques avancées exclues) [V].

---

### 2.4 Arrêt des parcs de la rivière (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Flux : à la fin de 2027, produit net 1,80 − 0,40 = **+ 1,40** ; flux abandonnés : 0,24 × 0,75 = **0,18** par an de 2028 à 2035, et **0,20** à la fin de 2035 | 0,5 |
| 2.4-02 | VAN de l'arrêt à 7,00 % = 1,40 − 0,18 × 5,971299 − 0,20 × 0,582009 = 1,40 − 1,07 − 0,12 = **+ 0,21 M€** | 0,5 |
| 2.4-03 | L'arrêt crée un peu de valeur ; marge faible (VAN nulle pour une marge de 0,29 M€ avant impôt, + 19 %) ; décision irréversible (concessions rendues) ; éléments non chiffrés : fermetures qui pourraient se raréfier, histoire du groupe, salariés, image ; recommandation argumentée | 0,5 |

**Flux de la décision (0,5 pt).** Arrêter les parcs, c'est encaisser tout de suite le produit net de la vente et renoncer aux marges futures et au produit net de la fin de 2035.

| M€ | Fin 2027 | 2028 à 2034, par an | 2035 |
|---|---:|---:|---:|
| Vente du matériel et du bâtiment, nette d'impôt | + 1,80 | | |
| Démontage et remise en état, nets d'impôt | − 0,40 | | |
| Marges abandonnées (0,24 × 0,75) | | − 0,18 | − 0,18 |
| Produit net de 2035 abandonné | | | − 0,20 |
| **Flux de l'arrêt** | **+ 1,40** | **− 0,18** | **− 0,38** |

**VAN (0,5 pt).** Coefficients à 7,00 % (taux de l'activité historique, à laquelle appartiennent les parcs) : [1 − 1,07^−8] / 0,07 = 5,971299 ; 1,07^−8 = 0,582009. VAN de l'arrêt = 1,40 − 0,18 × 5,971299 − 0,20 × 0,582009 = 1,40 − 1,07 − 0,12 = **+ 0,21 M€**. Symétriquement, conserver les parcs a une VAN de − 0,21 M€ : c'est renoncer à 1,40 M€ tout de suite pour 1,19 M€ de valeur actuelle.

**Création de valeur et éléments non chiffrés (0,5 pt).**
- L'arrêt crée de la valeur, mais peu : 0,21 M€. Il suffirait que la marge annuelle atteigne 0,29 M€ avant impôt au lieu de 0,24 (+ 19 %) pour que la VAN de l'arrêt s'annule. Or cette marge déduit des fermetures « prévisibles » : des fermetures moins fréquentes la relèveraient.
- La décision est **irréversible** : le groupe rend ses concessions et ne pourra pas les retrouver si les fermetures diminuent. Attendre un ou deux ans permettrait d'observer les fermetures avant de rendre les concessions, mais retarderait la vente et ses 1,40 M€.
- Éléments non chiffrés : la rivière fait partie de l'histoire d'un groupe né de l'ostréiculture en rivière ; les six salariés sont affectés aux autres parcs (aucun départ), mais leur reclassement doit être organisé ; le transfert des huîtres en élevage est supposé sans perte ; la concentration des parcs sur des zones moins exposées réduit le risque de fermetures avant Noël.
- **Recommandation** : l'arrêt est financièrement justifié ; il peut être décidé si la direction juge durable la fréquence des fermetures de cette rivière. Faute de certitude, il est raisonnable d'arrêter les parcs, de redéployer l'activité sur les zones moins exposées et d'expliquer la décision aux salariés et aux associés exploitants.

**Réponses tolérées** : VAN de la conservation (− 0,21 M€) présentée à la place de celle de l'arrêt, avec une conclusion cohérente ; VAN de 0,20 ou 0,21 selon les arrondis ; recommandation de conserver les parcs, si elle est argumentée par l'irréversibilité et par une marge jugée sous-estimée.

**Erreurs fréquentes**
- Comparer le produit de la vente (1,80 M€) à la somme des marges sans actualisation, ou oublier les coûts de démontage.
- Oublier l'impôt sur la marge annuelle, ou actualiser au CMPC du projet (8,10 %) au lieu du taux de l'activité historique.
- Développer les règles des concessions de cultures marines ou de leur restitution : la restitution est un fait d'énoncé.

**Références** : F01 § 4 (VAN d'un désinvestissement : flux évités, valeur de cession, coûts de sortie) [S] ; programme 7.1.c, guide p. 81 (arbitrage conserver / vendre, VAN et création de valeur, conclusion opérationnelle) [V].

---

### 2.5 Exposition du groupe au risque de taux (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | 31/12/2026 : 60 % des emprunts à taux variable ; position nette à taux variable 18,00 − 4,00 = **14,00 M€** ; hausse d'un point : **+ 0,14 M€** de frais financiers avant impôt, **0,105 M€** après impôt, soit **2,92 %** du résultat net ; avec l'emprunt : 65,62 % variables, position **18,90 M€**, **+ 0,189 M€** avant impôt, **0,14 M€** après impôt, **3,94 %** du résultat net | 0,75 |
| 2.5-02 | Analyse : exposition aux flux (frais financiers) sur la dette variable, compensée en partie par la trésorerie placée ; exposition en valeur sur la dette fixe (relation inverse : quand les taux montent, la valeur de la dette fixe baisse, gain d'opportunité ; quand ils baissent, coût d'opportunité) ; montant modeste rapporté au résultat, mais qui s'ajoute aux risques climatiques, à la clause de 3,00 et à un projet à coûts fixes ; besoin de couvrir le nouvel emprunt | 0,75 |

**Positions et effet d'une hausse d'un point (0,75 pt).**

| M€ | 31/12/2026 | Avec l'emprunt du projet A |
|---|---:|---:|
| Emprunts à taux fixe | 12,00 | 12,00 |
| Emprunts à taux variable | 18,00 | 18,00 + 4,90 = 22,90 |
| Part variable des emprunts | 18,00 / 30,00 = **60,00 %** | 22,90 / 34,90 = **65,62 %** |
| Trésorerie placée à taux variable | − 4,00 | − 4,00 |
| **Position nette à taux variable** | **14,00** | **18,90** |
| Hausse d'un point : frais financiers supplémentaires avant impôt | **0,14** | **0,189** |
| Après impôt (× 0,75) | **0,105** | **0,1418** |
| Rapportés au résultat net de 2026 (3,60) | **2,92 %** | **3,94 %** |

**Analyse (0,75 pt).**
- **Risque sur les flux** : 60 % des emprunts sont à taux variable ; la trésorerie, placée à taux variable, compense une partie de la hausse des frais financiers (adossement naturel). La position nette de 14,00 M€, portée à 18,90 M€ par un nouvel emprunt variable non couvert, expose le résultat à une hausse des taux : environ 4 % du résultat net par point.
- **Risque sur la valeur** : les 12,00 M€ à taux fixe ne coûtent pas plus cher si les taux montent ; leur valeur de marché baisse alors (relation inverse entre la valeur et les taux : les flux fixes s'actualisent à un taux plus élevé). Pour NACRIVE, emprunteur, c'est un gain d'opportunité en cas de hausse et un coût d'opportunité en cas de baisse : le groupe ne pourrait pas profiter d'une baisse sans rembourser ces prêts.
- **Mise en perspective** : l'effet est modeste au regard du résultat, mais le groupe sort de deux années de fortes mortalités, sa marge sous la clause de 3,00 est étroite (question 2.7) et le projet A ajoute des coûts fixes. Avec une courbe des taux pentue (taux courts voisins de 2,65 %, taux longs voisins de 4 %, taux sans risque de l'annexe 2.4), une remontée des taux courts est plausible. Une couverture partielle du nouvel emprunt est justifiée ; couvrir toute la position nette réduirait aussi le bénéfice d'une baisse.

**Réponses tolérées** : position nette présentée en part de la dette financière nette (14,00 / 26,00 = 53,85 %) ; effet calculé sur les emprunts variables bruts (0,18 et 0,229 M€), si le candidat signale l'effet compensateur de la trésorerie ; effet rapporté au résultat avant impôt (4,80 M€), qui donne les mêmes pourcentages.

**Erreurs fréquentes**
- Oublier la trésorerie placée à taux variable dans la position nette.
- Dire que la dette à taux fixe « ne présente aucun risque » : elle expose à un risque de valeur et d'opportunité.
- Confondre position longue et courte : emprunteur net à taux variable, NACRIVE perd quand les taux montent.

**Références** : F07 § 2.1 (exposition au risque de taux, dette fixe ou variable, relation valeur-taux) [S] ; F11 § 1 (Euribor 3 mois et OAT 10 ans d'octobre 2026, courbe pentue) [V] ; programme 6.2.a, guide p. 78 (diagnostic d'une exposition, dette fixe ou variable, refinancement) [V].

---

### 2.6 Tunnel de taux sur l'emprunt variable (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Sans couverture, intérêts du trimestre = 4 900 000 × (taux de référence + 1,50 %) × 90 / 360 : **39 812,50 €** (3,25 %), **53 900,00 €** (4,40 %), **74 725,00 €** (6,10 %) | 0,5 |
| 2.6-02 | Tunnel : prime nette (0,50 % − 0,30 %) × 4 900 000 × 90 / 360 = **2 450,00 €** ; versement au floor **6 125,00 €** (baisse), versement du cap **13 475,00 €** (forte hausse) ; coûts nets **48 387,50 €**, **56 350,00 €**, **63 700,00 €** ; taux effectifs **3,95 %**, **4,60 %**, **5,20 %** | 0,75 |
| 2.6-03 | Bornes du taux effectif avec le tunnel : **3,95 %** (2,25 % + 1,50 % + 0,20 %) et **5,20 %** (3,50 % + 1,50 % + 0,20 %) ; cap seul : prime 6 125,00 €, taux effectifs 3,75 %, 4,90 %, 5,50 %, plafond **5,50 %** sans plancher | 0,5 |
| 2.6-04 | Recommandation : tunnel sur le nouvel emprunt (plafond de 5,20 % compatible avec le projet et la clause, coût réduit par rapport au cap seul, prix : renoncer aux baisses sous 2,25 %) ; couverture d'une partie de la dette variable existante à étudier ; cohérence avec le taux de 5,00 % retenu pour le CMPC | 0,75 |

**Sans couverture (0,5 pt).**

| Trimestre de 90 jours, 4 900 000 € | Baisse | Hausse modérée | Forte hausse |
|---|---:|---:|---:|
| Taux de référence du trimestre | 1,75 % | 2,90 % | 4,60 % |
| Taux de l'emprunt (+ 1,50 %) | 3,25 % | 4,40 % | 6,10 % |
| **Intérêts** (€) | **39 812,50** | **53 900,00** | **74 725,00** |

**Avec le tunnel (0,75 pt).** NACRIVE achète un cap à 3,50 % (prime de 0,50 % par an) et vend un floor à 2,25 % (prime de 0,30 % par an reçue). Prime nette du trimestre = (0,50 % − 0,30 %) × 4 900 000 × 90 / 360 = **2 450,00 €**.

| € | Baisse (1,75 %) | Hausse modérée (2,90 %) | Forte hausse (4,60 %) |
|---|---:|---:|---:|
| Intérêts | 39 812,50 | 53 900,00 | 74 725,00 |
| Versement reçu au titre du cap : max (0 ; taux − 3,50 %) | 0 | 0 | − 13 475,00 |
| Versement payé au titre du floor : max (0 ; 2,25 % − taux) | + 6 125,00 | 0 | 0 |
| Prime nette | + 2 450,00 | + 2 450,00 | + 2 450,00 |
| **Coût net** | **48 387,50** | **56 350,00** | **63 700,00** |
| **Taux effectif** = coût net / (4 900 000 × 90 / 360) | **3,95 %** | **4,60 %** | **5,20 %** |
| Rappel sans couverture | 3,25 % | 4,40 % | 6,10 % |

**Bornes et cap seul (0,5 pt).**
- Le tunnel enferme le taux effectif entre **3,95 %** (plancher 2,25 % + marge 1,50 % + prime nette 0,20 %) et **5,20 %** (plafond 3,50 % + 1,50 % + 0,20 %). Entre 2,25 % et 3,50 %, NACRIVE paie le taux du marché majoré de la prime nette.
- Le cap seul coûte 0,50 % par an, soit 6 125,00 € par trimestre : taux effectifs de **3,75 %**, **4,90 %** et **5,50 %**. Il plafonne le taux à 5,50 % sans plancher : NACRIVE garde tout le bénéfice d'une baisse. Sa valeur intrinsèque est nulle au 17 mai 2027 (taux de référence de 2,65 % inférieur au taux d'exercice) : la prime n'est que de la valeur temps.

**Recommandation (0,75 pt).**
- Le tunnel protège contre une forte hausse (5,20 % au lieu de 6,10 %) pour une prime nette réduite (0,20 % par an au lieu de 0,50 % pour le cap seul) ; en contrepartie, NACRIVE renonce à la baisse des taux au-dessous de 2,25 % (3,95 % au lieu de 3,25 % dans le scénario de baisse).
- Pour un groupe à la marge étroite sous la clause de 3,00, dont le projet a été évalué avec un coût de la dette de 5,00 %, la protection contre la hausse compte plus que le gain possible d'une baisse : le plafond de 5,20 % garantit un coût de la dette voisin de celui du CMPC. Le **tunnel** est recommandé sur le nouvel emprunt, pour toute sa durée et sur le capital restant dû.
- Le cap seul reste préférable si la direction attend une baisse marquée des taux ; un swap (taux fixe) supprimerait toute incertitude mais aussi tout gain de baisse. Une couverture d'une partie des 18,00 M€ de dette variable existante peut être étudiée avec la Banque LÉVANDEC.

**Réponses tolérées** : coûts calculés sur une année entière (× 4) avec les mêmes taux effectifs ; prime nette présentée en taux (0,20 %) sans le montant ; recommandation du cap seul ou d'une absence de couverture, si elle est argumentée (anticipation de baisse, adossement par la trésorerie placée).

**Erreurs fréquentes**
- Inverser les sens : l'emprunteur achète le cap et vend le floor ; le versement au titre du floor est payé par NACRIVE quand les taux baissent.
- Oublier la marge de 1,50 % dans les bornes, ou ajouter la prime du cap seul au lieu de la prime nette.
- Chercher à recalculer les primes : elles sont données, aucun modèle d'évaluation n'est attendu.

**Références** : F07 § 2.3 (cap, floor, tunnel ; prime donnée, valeur intrinsèque et valeur temps) et § 2.4 (choisir une couverture de taux : coût, protection, renoncement, risque résiduel) [S] ; programme 6.2.b, guide p. 78 (calculs des opérations, résultat d'un cap, d'un floor ou d'un tunnel, prime donnée ; choix argumenté) [V].

---

### 2.7 Emprunt ou crédit-bail, structure financière (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.7-01 | Emprunt au taux de calcul de 5,00 % : flux avant impôt 4,8755 puis 0,945 à 0,735 ; coût **5,14 %** ; flux après impôt 4,8816 puis 0,8838 à 0,7262 ; coût **3,85 %** ; au taux maximal de 5,20 % : **5,35 %** et **4,01 %** | 0,75 |
| 2.7-02 | Crédit-bail : 4,90 reçus, sept loyers de 0,87 et option de 0,05 ; coût avant impôt **5,94 %** ; après impôt, loyers × 0,75 et économies d'impôt perdues 0,1225 de 2028 à 2037 : coût **4,25 %** | 0,75 |
| 2.7-03 | Rapport de la clause : 2,65 avant ; projet A : (26,00 + 7,40) / (9,80 + 1,44) = **2,97**, **identique** avec l'emprunt et avec le crédit-bail (compté par la banque) ; B : **2,73** ; A et B : **3,01** > 3,00 ; marge de A : 0,11 M€ d'EBITDA ou 0,32 M€ de dette | 0,75 |
| 2.7-04 | Recommandation : emprunt avec tunnel, moins cher que le crédit-bail même au taux maximal (4,01 % contre 4,25 % après impôt), sans effet différent sur la clause ; avantages du crédit-bail (loyers fixes, aucune garantie) ; marge étroite : négocier avec la banque un seuil temporaire ou renforcer les capitaux propres ; lien avec le financement hiérarchique | 0,75 |

**Emprunt (0,75 pt).** Fonds reçus 4,90 − 0,0245 = 4,8755 M€ ; amortissement de 0,70 par an ; intérêts au taux de calcul de 5,00 % sur le capital du début d'année.

| M€ | 0 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Capital du début d'année | | 4,90 | 4,20 | 3,50 | 2,80 | 2,10 | 1,40 | 0,70 |
| Intérêts | | 0,245 | 0,21 | 0,175 | 0,14 | 0,105 | 0,07 | 0,035 |
| Flux avant impôt | + 4,8755 | − 0,945 | − 0,91 | − 0,875 | − 0,84 | − 0,805 | − 0,77 | − 0,735 |
| Économie d'impôt (25 % des intérêts ; des frais en 0) | + 0,0061 | + 0,0613 | + 0,0525 | + 0,0438 | + 0,035 | + 0,0263 | + 0,0175 | + 0,0088 |
| Flux après impôt | + 4,8816 | − 0,8838 | − 0,8575 | − 0,8313 | − 0,805 | − 0,7788 | − 0,7525 | − 0,7262 |

Coût avant impôt : la valeur actuelle des flux vaut − 0,0076 à 5,10 % et + 0,0093 à 5,20 % : **5,14 %** (5,15 % par interpolation entre 5 % et 6 %). Coût après impôt : − 0,0096 à 3,80 % et + 0,0079 à 3,90 % : **3,85 %** (3,86 % par interpolation entre 3 % et 4 %, ou par l'approximation admise 5,14 % × 0,75). Au taux effectif maximal du tunnel (5,20 %, intérêts de 0,2548 à 0,0364) : **5,35 %** avant impôt et **4,01 %** après impôt. L'estimation admise par l'annexe 2.7 donne 5,14 % + (5,20 % − 5,00 %) = 5,34 %, puis 5,34 % × 0,75 = 4,01 %.

**Crédit-bail (0,75 pt).** NACRIVE ne décaisse pas les 4,90 M€ (flux 0 positif), paie sept loyers de 0,87 et l'option de 0,05 en 2034. En renonçant à l'achat, elle perd l'économie d'impôt sur l'amortissement des équipements : 25 % × 4,90 / 10 = 0,1225 M€ par an de 2028 à 2037.
- Avant impôt : 4,90 = 0,87 × [1 − (1 + t)^−7] / t + 0,05 × (1 + t)^−7 ; t = **5,94 %**.
- Après impôt : flux de − 0,87 × 0,75 − 0,1225 = − 0,775 de 2028 à 2033, − 0,825 en 2034, − 0,1225 de 2035 à 2037 ; la valeur actuelle vaut − 0,0088 à 4,20 % et + 0,0106 à 4,30 % : **4,25 %**.

**Rapport de la dette financière nette à l'EBITDA (0,75 pt).**

| Lecture pro forma | Dette financière nette | EBITDA | Rapport |
|---|---:|---:|---:|
| 2026, avant projet | 26,00 | 9,80 | **2,65** |
| Projet A financé par l'emprunt | 26,00 + 7,40 = 33,40 | 9,80 + 1,44 = 11,24 | **2,97** |
| Projet A financé par le crédit-bail (capital restant dû compté par la banque, EBITDA avant loyers) | 33,40 | 11,24 | **2,97** |
| Projet B | 26,00 + 3,80 = 29,80 | 9,80 + 1,10 = 10,90 | **2,73** |
| Projets A et B réunis | 26,00 + 11,20 = 37,20 | 12,34 | **3,01** |

Le crédit-bail n'allège pas le rapport suivi par la banque : la clause compte son capital restant dû comme une dette et retient l'EBITDA avant loyers. Les deux financements ont le même effet. Le projet A respecte la clause, mais de justesse : il suffirait d'une baisse de l'EBITDA de 11,24 − 33,40 / 3 = **0,11 M€** ou d'une dette supplémentaire de 3 × 11,24 − 33,40 = **0,32 M€** pour atteindre 3,00. Cette lecture en année pleine suppose l'EBITDA du projet déjà acquis : au 31 décembre 2027, les décaissements sont faits mais la nurserie n'a encore rien produit, et le rapport atteindrait 33,40 / 9,80 = 3,41 si les flux de 2027 ne réduisaient pas la dette (29,80 / 9,80 = 3,04 pour B). Les deux projets réunis dépasseraient le seuil (3,01) : c'est la raison de leur exclusivité. Le projet B laisserait plus de marge (2,73).

**Recommandation (0,75 pt).**
- **Coût** : l'emprunt coûte 3,85 % après impôt au taux de calcul de 5,00 % et au plus 4,01 % avec le tunnel, contre 4,25 % pour le crédit-bail, dont les loyers intègrent la marge du bailleur et qui fait perdre les économies d'impôt sur l'amortissement. L'emprunt avec tunnel est moins cher même dans le cas le plus défavorable. Comme le taux de référence anticipé (3,50 %) est égal au taux d'exercice du cap, le taux de calcul avec le tunnel est déjà au plafond de 5,20 % : 4,01 % est à la fois le coût attendu et le coût maximal de la solution recommandée (3,85 % est le coût sans la prime nette), et c'est lui qu'il faut comparer aux 4,25 % du crédit-bail.
- **Structure financière** : effet identique sur la clause ; le crédit-bail n'apporte ni « hors bilan » ni marge supplémentaire. Ses avantages sont ailleurs : loyers fixes (aucun risque de taux), aucune garantie ; ceux de l'emprunt : propriété des équipements, remboursement anticipé possible, coût plus bas.
- **Choix** : emprunt de la Banque LÉVANDEC à taux variable, couvert par le tunnel. Le financement hiérarchique de Myers et Majluf (1984) conforte le recours à l'autofinancement (2,50 M€) puis à la dette, plutôt qu'à une émission d'actions.
- **Réserve** : la marge sous le seuil de 3,00 est presque nulle. Une année de fortes mortalités ou de fermetures ferait dépasser le seuil : il faut négocier avec la banque un seuil temporaire pendant la montée en charge de la nurserie dès le 31 décembre 2027 et pendant la montée en charge (par exemple 3,50 en 2027, puis 3,25 en 2028 et 2029), ou réduire la dette autrement (renforcement des capitaux propres par les associés ou par OCÉVAL Développement), au lieu de compter sur le crédit-bail pour contourner la clause.

**Réponses tolérées** : coûts actuariels de 5,14 % ou 5,15 %, de 3,85 % ou 3,86 % (approximation 5,14 % × 0,75), de 5,34 % ou 5,35 % et de 4,01 % au taux maximal du tunnel (estimation de l'annexe 2.7), de 4,24 % ou 4,25 % selon l'interpolation ; coût après impôt du crédit-bail avec un amortissement perdu sur sept ans (4,57 %), si l'hypothèse est écrite ; coût de l'emprunt calculé seulement au taux de 5,00 % avec une discussion du risque de taux ; recommandation du crédit-bail fondée sur la suppression du risque de taux et l'absence de garantie, si l'écart de coût est reconnu ; à l'item 2.7-04, la remarque sur le décalage entre l'investissement (fin 2027) et l'EBITDA du projet (à partir de 2028), qui porterait le rapport à 3,41 au premier test, est valorisée.

**Erreurs fréquentes**
- Comparer le coût de l'emprunt après impôt au coût du crédit-bail avant impôt, ou oublier la perte des économies d'impôt sur l'amortissement.
- Affirmer que le crédit-bail améliore le rapport de la dette à l'EBITDA alors que l'annexe 2.6 précise que la banque le compte dans la dette.
- Développer les règles du crédit-bail ou de sa présentation dans les comptes consolidés : seuls ses flux et la définition contractuelle de la clause sont utiles.
- Calculer des annuités constantes alors que l'emprunt est remboursé par amortissements constants (`JUR-T04` : tableaux d'amortissement, acquis du DCG).

**Références** : F01 § 3 (tableaux d'amortissement, amortissement constant) [S] ; F02 § 4 (coût de la dette, taux actuariel avant et après IS) [S] ; F10 (Myers et Majluf, 1984, financement hiérarchique) [V programme 7.2] ; programme 7.2.a et 7.2.b, guide p. 81-82 (comparaison des financements par leur coût, effets sur les équilibres financiers, recommandation) [V].

---

**Points d'attention pour le correcteur**
- Le CMPC de 8,10 % conditionne les questions 2.2 et 2.3 : un candidat qui actualise à un autre taux (11,00 % ou 7,00 %) est noté en cohérence sur les calculs, mais perd l'item 2.1-02 et une partie de l'item 2.1-03.
- À la question 2.2, la VAN globale et le TRI global de B sur six ans ne sont pas comparables à ceux de A : un candidat qui les calcule puis les ramène à dix ans obtient l'item 2.2-05 ; celui qui conclut en faveur de B sur la base d'un TRI global sur six ans (10,72 %) ne l'obtient que partiellement.
- À la question 2.3, la remarque sur l'effet stabilisateur de la nurserie pour le groupe est la clé de l'item 2.3-04 : elle montre que le risque d'un projet se lit aussi par rapport aux autres activités.
- À la question 2.7, le résultat attendu sur la clause est que le crédit-bail ne change rien : un candidat qui calcule un rapport plus faible avec le crédit-bail en ignorant la définition de l'annexe 2.6 perd la moitié de l'item 2.7-03.
