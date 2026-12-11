# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 98 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F02 coût du capital, F03 évaluation, F05 ingénierie financière, F06 marchés financiers, F10 auteurs et théories, F11 données de marché, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (bêta réendetté, coût des capitaux propres avec le bêta économique et avec le bêta observé, CMPC ; résultat opérationnel, impôt, variation du BFR, flux de trésorerie disponibles ; flux actualisés, valeur terminale, VGE, valeur des capitaux propres et par action, erreur du double compte des acomptes, sensibilité au CMPC ; multiples de chaque société comparable, médianes, VGE, valeur des capitaux propres et par action, erreur de la moyenne non épurée ; rentabilité espérée, variance, écart-type, bêta, ratios de Sharpe et de Treynor du fonds avant et après le renforcement, décomposition du risque de l'action, alpha, écart-type avec une corrélation égale à 1 ; barème, liste noire, hors-programme ; part du carnet, carnet de fin d'année, multiples propres de HOULMAREC, poids de la ligne, part systématique du risque du fonds, primes, prix et VGE implicites, actions nécessaires, synergies et prix maximal vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple des flux erronés à la question 2.1 ou un CMPC erroné à la question 2.2, repris dans la valeur de la question 2.3, puis dans les primes de la question 2.6).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Business plan 2027-2031 tiré du carnet de commandes, consommation des acomptes, flux de trésorerie disponibles | `3.1.b` Construire un business plan | 1,5 |
| 2.2 Bêta réendetté, MEDAF, CMPC ; bêta observé ; incertitude et rentabilité exigée ; limites du MEDAF | `3.1.a` Maîtriser les méthodes d'évaluation par les flux financiers ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché ; `5.2.c` Maîtriser les principaux modèles d'évaluation du risque financier utilisés en finance | 2,5 |
| 2.3 Flux actualisés, valeur terminale, VGE, valeur des capitaux propres et par action ; trésorerie, dettes de location et acomptes | `3.1.a` Maîtriser les méthodes d'évaluation par les flux financiers ; `3.1.c` Déterminer une valeur terminale à l'infini avec ou sans taux de croissance ; `3.1.d` Distinguer la valeur globale de l'entreprise (VGE) de la valeur des capitaux propres (VCP) | 2,5 |
| 2.4 Multiples des sociétés cotées comparables, médianes, valeurs de HOULMAREC, écart avec les flux et le cours | `3.2.a` Maîtriser et calculer les inducteurs de comparaison permettant de déterminer la VGE et la VCP ; `3.2.b` Savoir déterminer le multiple d'un échantillon pour valoriser l'entreprise | 3 |
| 2.5 Fonds d'ESTRAMAR Gestion avant et après le renforcement : rentabilité, risque, Sharpe, Treynor, limite de risque ; risque systématique et spécifique ; corrélation et diversification | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 4,5 |
| 2.6 Offre évoquée par KALDERWYN : primes, prix implicites, actions nécessaires, synergies ; décision d'ESTRAMAR Gestion ; vulnérabilité d'une société sans actionnaire de contrôle | `4.2.e` Analyser les introductions en bourse, les retraits de la cotation et les offres publiques | 3 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 3.1 = 4 points (3.1.b = 1,5 ; 3.1.a = 1 avec 2.3-01 et 2.3-05, également mobilisée par le réendettement du bêta et le CMPC en 2.2-01 et 2.2-02, comptés en 5.2.c ; 3.1.c = 0,5 avec 2.3-02 ; 3.1.d = 1 avec 2.3-03 et 2.3-04), 3.2 = 3 points (3.2.a = 1,5 avec 2.4-01, 2.4-02 et 2.4-05 ; 3.2.b = 1,5 avec 2.4-03, 2.4-04 et 2.4-06), 5.2 = 2,5 points (5.2.c = 1,5 avec 2.2-01 à 2.2-03 ; 5.2.a = 1 avec 2.2-04 et 2.2-05), 5.3 = 4,5 points (5.3.c = 2 avec 2.5-01 à 2.5-04 ; 5.3.a = 1 avec 2.5-05 et 2.5-06 ; 5.3.b = 1,5 avec 2.5-07 à 2.5-09), 4.2 = 3 points (4.2.e). Part du calcul : environ 9,5 points. Part de l'analyse : environ 7,5 points. Les questions 2.4 et 2.5 se traitent sans les résultats des questions 2.1 à 2.3, et la question 2.6 n'en reprend que les valeurs par action : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Le bêta économique, la structure cible, le coût de la dette, le bêta observé, les paramètres du fonds d'ESTRAMAR Gestion (espérances, écarts-types, bêtas, corrélation) et les synergies sont fournis (3.1.a, 5.2.c, 5.3.c) : le candidat n'estime rien. Le fonds ne compte que deux poches et aucune composition optimale n'est recherchée (exclusions de 5.3.b et 5.3.c). L'approche par les multiples reste comparative et interprétative (exclusion de 3.2.b). L'offre de KALDERWYN est étudiée sous l'angle financier (prime, valeur, création de valeur, structure du capital) : la procédure, les règles boursières et les conditions juridiques d'une offre publique ne sont pas attendues (exclusion de 4.2.e) ; la condition de détention de la moitié du capital est fixée par KALDERWYN et constitue un fait d'énoncé. Les retraitements des locations et la reconnaissance du chiffre d'affaires à l'avancement sont fournis : aucun traitement comptable n'est demandé.

---

### 2.1 Business plan 2027-2031 et flux de trésorerie disponibles (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Chiffre d'affaires (**460,00** ; 470,00 ; 480,00 ; 500,00 ; **510,00 M€**), EBITDA (59,80 à 73,95), résultat opérationnel (40,80 à 51,60), impôt de 25 % sur le résultat opérationnel (10,20 à 12,90) | 0,5 |
| 2.1-02 | Variation du BFR hors passifs sur contrats (9,60 ; 2,00 ; 2,00 ; 4,00 ; 2,00), variation des passifs sur contrats (− 25,00 ; − 10,00 ; − 5,00 ; + 5,00 ; + 3,00), variation du BFR (**34,60** ; 12,00 ; 7,00 ; − 1,00 ; − 1,00) ; flux de trésorerie disponibles **− 21,00 ; 10,65 ; 22,70 ; 36,80 ; 39,70 M€** | 0,5 |
| 2.1-03 | Part assurée par le carnet (100 % ; 87,23 % ; 41,67 % ; 16,00 % ; 0 %) ; flux de 2027 négatif : consommation de 25,00 M€ d'acomptes déjà encaissés, BFR de croissance (9,60) et investissements (36,00) ; la trésorerie de 2026 est en partie celle des clients | 0,5 |

**Calcul (1 pt)** (M€, montants arrondis ligne par ligne)

| | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---:|---:|---:|---:|---:|
| Exécution du carnet du 31/12/2026 | 460,00 | 410,00 | 200,00 | 80,00 | 0,00 |
| Exécution des commandes à prendre | 0,00 | 60,00 | 280,00 | 420,00 | 510,00 |
| **Chiffre d'affaires** | **460,00** | **470,00** | **480,00** | **500,00** | **510,00** |
| EBITDA (13,0 % à 14,5 %) | 59,80 | 63,45 | 67,20 | 72,50 | 73,95 |
| Dotations aux amortissements | − 19,00 | − 20,25 | − 21,20 | − 21,70 | − 22,35 |
| Résultat opérationnel | 40,80 | 43,20 | 46,00 | 50,80 | 51,60 |
| Impôt (25 %) | − 10,20 | − 10,80 | − 11,50 | − 12,70 | − 12,90 |
| Variation du BFR hors passifs sur contrats (20 % de la variation du chiffre d'affaires) | 9,60 | 2,00 | 2,00 | 4,00 | 2,00 |
| Variation des passifs sur contrats (185,00 → 160,00 → 150,00 → 145,00 → 150,00 → 153,00) | − 25,00 | − 10,00 | − 5,00 | + 5,00 | + 3,00 |
| Variation du BFR | 34,60 | 12,00 | 7,00 | − 1,00 | − 1,00 |
| Investissements | − 36,00 | − 30,00 | − 26,00 | − 24,00 | − 22,35 |
| **Flux de trésorerie disponible** = EBITDA − impôt − variation du BFR − investissements | **− 21,00** | **10,65** | **22,70** | **36,80** | **39,70** |
| Part du chiffre d'affaires assurée par le carnet du 31/12/2026 | 100,00 % | 87,23 % | 41,67 % | 16,00 % | 0,00 % |
| Carnet de commandes au 31 décembre (+ prises − chiffre d'affaires ; non exigé) | 1 140,00 | 1 150,00 | 1 170,00 | 1 180,00 | 1 190,00 |

Par exemple en 2027 : 460,00 × 13,0 % = 59,80 ; 59,80 − 19,00 = 40,80 ; 40,80 × 25 % = 10,20 ; 20 % × (460,00 − 412,00) = 9,60 ; 160,00 − 185,00 = − 25,00 ; 9,60 − (− 25,00) = 34,60 ; 59,80 − 10,20 − 34,60 − 36,00 = **− 21,00 M€**. Somme des flux de 2027 à 2031 : 88,85 M€. Pour information (non exigé), le carnet de 2031 vaut 2,33 années de chiffre d'affaires, contre 2,79 à la fin de 2026.

**Lecture du plan (0,5 pt).** L'EBITDA progresse de 59,80 à 73,95 M€, mais le flux de 2027 est négatif. Le chiffre d'affaires de 2027 provient entièrement de contrats dont les clients ont déjà versé une partie du prix : 25,00 M€ d'acomptes encaissés avant 2027 sont consommés sans nouvel encaissement correspondant, et les passifs sur contrats baissent de 40,00 M€ de 2026 à 2029. S'y ajoutent le BFR lié à la hausse de 11,65 % du chiffre d'affaires (9,60 M€) et des investissements élevés pour adapter l'usine aux fondations plus lourdes (36,00 M€). Le flux disponible ne dit pas que l'activité de 2027 perd de l'argent : il dit que la trésorerie de la fin de 2026 a été en partie encaissée d'avance sur ce travail. Le plan comporte enfin deux parts de risque très différentes : le chiffre d'affaires de 2027 et de 2028 est presque entièrement signé, celui de 2030 et de 2031 repose sur des commandes encore à remporter auprès des développeurs (420,00 et 510,00 M€ de chiffre d'affaires) ; le plan suppose 2 460,00 M€ de prises de commandes de 2027 à 2031, et la marge de 14,5 % suppose des prix meilleurs que ceux du carnet.

**Réponses tolérées** : flux calculés à partir du résultat opérationnel après impôt augmenté des dotations (même résultat) ; variation des passifs sur contrats présentée en ressource (+ 25,00 en 2027) dans un tableau en emplois et ressources, si le flux est juste ; écart d'un centime dû aux arrondis.

**Erreurs fréquentes**
- `JUR-E01` — retrancher la baisse des passifs sur contrats comme une ressource, ou l'oublier ; retrancher le niveau des passifs au lieu de leur variation ; déduire les intérêts des emprunts ou les loyers des flux disponibles.
- Calculer l'impôt sur l'EBITDA au lieu du résultat opérationnel.
- Retenir les seules prises de commandes comme chiffre d'affaires de l'année, ou ajouter les prises de commandes à l'exécution.

**Références** : F03 § 2.1 (flux de trésorerie disponibles : EBITDA ou résultat d'exploitation, impôt sur le résultat d'exploitation, variation du BFR, investissements) [V guide p. 64] ; programme 3.1.b « construction des flux prévisionnels à partir d'hypothèses d'exploitation » [V guide p. 64].

---

### 2.2 Coût des capitaux propres, CMPC et limites du MEDAF (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | D / CP = 25 / 75, soit un tiers ; bêta réendetté 0,92 × (1 + 0,75 × 1/3) = 0,92 × 1,25 = **1,15** | 0,5 |
| 2.2-02 | Coût des capitaux propres 4,0 % + 1,15 × 5,0 % = **9,75 %** ; coût de la dette après impôt 5,00 % × 0,75 = 3,75 % ; CMPC = 9,75 % × 75 % + 3,75 % × 25 % = **8,25 %** | 0,5 |
| 2.2-03 | Avec le bêta observé de 1,20 : **10,00 %** (CMPC de 8,44 %, non exigé) ; limites du MEDAF et du bêta : bêta estimé sur le passé et instable, marqué par des annonces propres à HOULMAREC, structure actuelle (trésorerie nette) différente de la cible, un seul facteur de risque, prime de marché estimée ; d'où le choix d'un bêta économique sectoriel réendetté | 0,5 |
| 2.2-04 | Relation entre incertitude et rentabilité exigée : un investisseur qui craint le risque n'accepte un placement incertain que contre une prime ; le taux sans risque rémunère le temps, la prime le risque ; seule la part du risque que la diversification ne supprime pas (systématique, bêta) est rémunérée par le marché | 0,5 |
| 2.2-05 | Application à HOULMAREC : activité liée aux décisions d'investissement des développeurs et aux appels d'offres publics, chantiers en mer, prix de l'acier, carnet concentré sur cinq développeurs, sensibilité à la conjoncture et aux taux (bêta supérieur à 1) ; le risque d'un client ou d'un chantier est spécifique et n'est pas rémunéré par le MEDAF | 0,5 |

**Calculs (1 pt).**
- Structure cible : D / (D + CP) = 25 % donc D / CP = 25 / 75, soit un tiers.
- Bêta des capitaux propres = 0,92 × [1 + 0,75 × 1/3] = 0,92 × 1,25 = **1,15**.
- MEDAF : 4,0 % + 1,15 × 5,0 % = **9,75 %**.
- Dette : 5,00 % × (1 − 25 %) = 3,75 %.
- **CMPC** = 9,75 % × 0,75 + 3,75 % × 0,25 = 7,3125 % + 0,9375 % = **8,25 %**.
- Avec le bêta observé : 4,0 % + 1,20 × 5,0 % = **10,00 %** (CMPC de 8,44 % à la même structure, non exigé).

**Incertitude et rentabilité exigée (1 pt).** La rentabilité exigée rémunère d'abord le temps (taux sans risque de 4,0 %), puis le risque : à rentabilité espérée égale, un investisseur qui craint le risque préfère l'actif le plus sûr ; il n'achète une action dont la rentabilité est incertaine que si elle lui offre une prime (programme 5.2.a). HOULMAREC est exposée à des incertitudes fortes : ses commandes dépendent du rythme des appels d'offres de l'État et des pays de la mer du Nord et des décisions d'investissement des développeurs, elles-mêmes sensibles aux taux d'intérêt ; ses contrats à prix ferme l'exposent au prix de l'acier et aux aléas des chantiers en mer ; cinq développeurs font tout le carnet (neuf contrats). Le MEDAF (Sharpe, 1964) distingue toutefois deux parts de ce risque : un actionnaire diversifié élimine le risque propre à un client, à un chantier ou à un contrat (risque spécifique), mais il garde le risque lié à la conjoncture, aux taux et aux politiques énergétiques, commun à toutes les actions (risque systématique). Seul ce dernier, mesuré par le bêta, est rémunéré : la prime exigée est de 1,15 × 5,0 % = 5,75 points, supérieure à celle du marché, car un bêta supérieur à 1 signifie que l'action amplifie les mouvements du marché.

**Limites du MEDAF et du bêta retenu (0,5 pt).**
- Le bêta observé (1,20) est estimé sur les rentabilités passées : il dépend de la période, de l'indice et d'événements propres à HOULMAREC (annonces de commandes, rumeurs), et il est instable. Il correspond en outre à une société en trésorerie nette, alors que l'évaluation retient une structure cible endettée : il ne peut pas être utilisé tel quel. Désendetté avec la trésorerie nette (non exigé), il vaudrait environ 1,22, au-dessus du bêta sectoriel de 0,92 : le marché juge le risque d'exploitation de HOULMAREC plus élevé que celui du secteur ; le candidat qui le relève est valorisé.
- Le bêta économique sectoriel, réendetté à la structure cible, est plus stable mais emprunté à d'autres sociétés, plus grandes ou plus diversifiées ; la structure cible (25 %) est une hypothèse du cabinet.
- Le MEDAF repose sur un seul facteur ; il ignore la taille et la liquidité du titre, que d'autres modèles (Fama et French, 1993) prennent en compte ; la prime de marché de 5,0 % est elle-même une estimation.
- L'écart est sensible : 9,75 % ou 10,00 % pour le coût des capitaux propres. Une variation de 0,50 point du CMPC fait passer la valeur par action de 21,04 € à 23,14 € (7,75 %) ou à 19,26 € (8,75 %) (question 2.3, non exigé).

**Réponses tolérées** : D / CP écrit 0,3333 ; CMPC calculé avec le bêta observé si le candidat le justifie et en discute les limites (8,44 %) ; mention du modèle à trois facteurs comme prolongement, sans calcul.

**Erreurs fréquentes**
- `JUR-E02` — utiliser D / (D + CP) = 0,25 au lieu de D / CP dans la formule ; réendetter avec la structure actuelle (trésorerie nette) au lieu de la structure cible.
- Appliquer l'impôt au coût des capitaux propres, ou ajouter la prime de marché sans la multiplier par le bêta.
- `JUR-T14` — affirmer que le MEDAF rémunère tout le risque de l'action, ou citer le modèle sans en tirer de conséquence pour HOULMAREC.

**Références** : F02 § 2 (MEDAF et ses limites : instabilité du bêta, facteur unique), § 3 (Hamada avec IS), § 4 et § 5 (coût de la dette et CMPC) [V programme l. 509-511 et 580-582 ; V guide p. 64 et 75] ; F10 § 1 et § 2 (Sharpe, 1964 ; Fama et French, 1993) [S] ; F11 § 3 (bêta d'une société industrielle cotée de 0,8 à 1,3 ; CMPC de 6 % à 9 %) [V].

---

### 2.3 Valeur terminale, VGE et valeur par action (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Flux actualisés à 8,25 % : − 19,40 ; 9,09 ; 17,90 ; 26,80 ; 26,71 ; somme **61,10 M€** | 0,5 |
| 2.3-02 | Valeur terminale fin 2031 = 39,70 × 1,02 / (8,25 % − 2,00 %) = **647,90 M€**, actualisée sur cinq ans : **435,88 M€** ; flux de 2031 normatif (croissance de 2 %, investissements égaux aux dotations, BFR en hausse de 2 %), g inférieur au CMPC | 0,5 |
| 2.3-03 | VGE = **496,98 M€** ; dette nette = 140,00 + 12,00 − 160,00 = **− 8,00 M€** ; valeur des capitaux propres = 496,98 + 8,00 = **504,98 M€**, soit **21,04 €** par action | 0,5 |
| 2.3-04 | Trésorerie retenue en totalité car la consommation des acomptes est déjà dans les flux ; dettes de location déduites car l'EBITDA est avant loyers ; analyste qui déduit aussi les passifs sur contrats : 504,98 − 185,00 = 319,98 M€, **13,33 €** par action : double compte | 0,5 |
| 2.3-05 | Commentaire : valeur supérieure de 16,89 % au cours du 31/12/2026 ; poids de la valeur terminale (par exemple 87,71 %, non exigé) ; dépendance aux commandes non signées, à la marge de 14,5 % et au CMPC ; valeur de l'activité existante, sans l'usine de fondations flottantes | 0,5 |

**Calcul (1 pt).**

| M€ | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---:|---:|---:|---:|---:|
| Flux de trésorerie disponible | − 21,00 | 10,65 | 22,70 | 36,80 | 39,70 |
| Facteur d'actualisation à 8,25 % | 0,923788 | 0,853383 | 0,788345 | 0,728263 | 0,672760 |
| Flux actualisé | − 19,40 | 9,09 | 17,90 | 26,80 | 26,71 |

- Somme des flux actualisés : **61,10 M€**.
- Valeur terminale à la fin de 2031 : 39,70 × 1,02 / (0,0825 − 0,02) = 40,494 / 0,0625 = **647,90 M€** ; actualisée : 647,90 × 0,672760 = **435,88 M€**.
- **VGE** = 61,10 + 435,88 = **496,98 M€**.
- Dette nette au 31/12/2026 = 140,00 + 12,00 − 160,00 = − 8,00 M€ (trésorerie nette, dettes de location comprises).
- **Valeur des capitaux propres** = 496,98 − (− 8,00) = **504,98 M€**, soit 504 980 000 / 24 000 000 = **21,04 €** par action.

**Le flux de la valeur terminale (0,5 pt, avec 2.3-02).** Le modèle de Gordon et Shapiro capitalise un flux qui croît à taux constant, inférieur au taux d'actualisation, pour toujours. Le flux de 2031 s'y prête, ce qui n'est le cas d'aucune autre année : le chiffre d'affaires y croît de 2 % comme à l'infini, les investissements égalent les dotations (l'outil industriel est entretenu, sans extension), et le BFR, passifs sur contrats compris, croît de 2 % comme l'activité. Capitaliser le flux de 2027 ou celui de 2028, gonflés ou réduits par la consommation des acomptes et par les investissements d'adaptation, n'aurait pas de sens. Le taux de 2 % est prudent pour une activité portée par la transition énergétique, mais le carnet ne garantit rien au-delà de 2030.

**Trésorerie, locations et acomptes (0,5 pt).** La valeur des capitaux propres s'obtient en retranchant de la VGE les droits des autres apporteurs de capitaux, comptés de la même façon que dans les flux.
- **Dettes de location** : l'EBITDA est calculé avant les loyers ; les flux ne paient donc pas les bailleurs, qui sont des apporteurs de capitaux comme les prêteurs : les dettes de location (12,00 M€) sont retranchées, et les nouveaux droits d'utilisation figurent dans les investissements.
- **Trésorerie** : elle est retenue en totalité (160,00 M€), car les flux du plan supportent déjà la consommation des acomptes qui la financent (− 25,00 M€ en 2027, − 40,00 M€ de 2026 à 2029).
- **Acomptes** : les passifs sur contrats ne portent pas intérêt et seront éteints par des travaux, non par un remboursement ; leur consommation est un emploi d'exploitation, compté dans la variation du BFR. Les déduire aussi de la VGE, comme une dette, compterait deux fois la même sortie de trésorerie : la valeur tomberait à 504,98 − 185,00 = 319,98 M€, soit **13,33 €** par action. L'autre traitement cohérent consisterait à déduire les passifs sur contrats de la VGE et à exclure leur variation des flux ; il ne donnerait pas le même résultat, car le plan prévoit aussi les acomptes des contrats futurs, mais il ne doit jamais être combiné avec le premier.

**Commentaire (0,5 pt).** La valeur par les flux (21,04 €) dépasse de 16,89 % le cours du 31 décembre 2026 (18,00 €). Elle repose surtout sur le long terme : la valeur terminale représente 87,71 % de la VGE, et le chiffre d'affaires de 2031 provient entièrement de commandes encore à remporter (le plan suppose 2 460,00 M€ de prises de commandes de 2027 à 2031), avec une marge de 14,5 %, supérieure à celle du carnet. Une variation de 0,50 point du CMPC déplace la valeur de 19,26 € à 23,14 € par action (non exigé). Le marché peut donc douter de la marge future ou du rythme des appels d'offres, ou appliquer un taux plus élevé à une société très dépendante de cinq développeurs. La valeur trouvée est celle de l'activité existante : l'usine de fondations flottantes, étudiée mais non décidée, n'y figure pas.

**Réponses tolérées** : valeur terminale calculée et actualisée en une étape (40,494 / 0,0625 × 0,672760) ; somme des flux actualisés de 61,09 M€ (flux non arrondis) et VGE de 496,97 M€ à 496,98 M€ ; valeur par action de 21,04 €.

**Erreurs fréquentes**
- `JUR-E01` — actualiser la valeur terminale sur six ans, ou oublier le facteur 1 + g appliqué au flux de 2031.
- Déduire 8,00 M€ au lieu de les ajouter (trésorerie nette), déduire la dette brute de 140,00 M€, ou oublier les dettes de location.
- Déduire les passifs sur contrats en plus de leur consommation dans les flux (13,33 € par action).

**Références** : F03 § 2.2 (valeur terminale, VGE, passage à la VCP en retranchant la dette financière nette) [V guide p. 64 et 106] ; F10 § 2 (Gordon et Shapiro : g inférieur au taux et plausible à long terme) [S] ; programme 3.1.a, 3.1.c et 3.1.d [V guide p. 64].

---

### 2.4 Les sociétés cotées comparables (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | VGE des cinq sociétés (602,00 ; 414,00 ; 1 056,00 ; 1 536,00 ; 240,00) et multiples de VGE sur EBITDA : **8,60** ; **9,20** ; **8,80** ; **9,60** ; 16,00 | 0,5 |
| 2.4-02 | PER : **22,00** ; **19,00** ; **21,00** ; **17,60** ; DUNMARRA non significatif (perte) | 0,5 |
| 2.4-03 | DUNMARRA écartée (EBITDA réduit par une perte de chantier, restructuration : multiple de 16,00 non représentatif, PER impossible) ; médianes de quatre sociétés : (8,80 + 9,20) / 2 = **9,00** et (19,00 + 21,00) / 2 = **20,00** ; la médiane résiste aux extrêmes | 0,5 |
| 2.4-04 | VGE = 9,00 × 53,60 = **482,40 M€**, capitaux propres 482,40 + 8,00 = **490,40 M€**, **20,43 €** ; PER : 20,00 × 24,00 = **480,00 M€**, **20,00 €** | 0,5 |
| 2.4-05 | Inducteur avant frais financiers (EBITDA) → VGE, puis dette nette ; inducteur après frais financiers (résultat net) → capitaux propres ; même définition de la dette nette (dettes de location comprises) pour les comparables et pour HOULMAREC, car l'EBITDA est avant loyers ; limites de l'échantillon (taille, modèle, flotte de MERLAVIK, diversification de VELKSTAD) | 0,5 |
| 2.4-06 | Multiples de HOULMAREC à 18,00 € : **7,91** et **18,00** ; fourchette 20,00 € à 21,04 € ; le marché décotait HOULMAREC (taille, concentration des clients, croissance non encore reconnue) ; écart faible entre flux et multiples (2,99 % et 5,20 %, non exigé) | 0,5 |

**Calcul des multiples (1 pt).**

| Société | Capitalisation | Dette nette | VGE | EBITDA 2026 | VGE / EBITDA | Résultat net 2026 | PER |
|---|---:|---:|---:|---:|---:|---:|---:|
| QUERNHOLM Offshore | 550,00 | 52,00 | 602,00 | 70,00 | 8,60 | 25,00 | 22,00 |
| SALTREVIK Structures | 399,00 | 15,00 | 414,00 | 45,00 | 9,20 | 21,00 | 19,00 |
| MERLAVIK Marine | 756,00 | 300,00 | 1 056,00 | 120,00 | 8,80 | 36,00 | 21,00 |
| VELKSTAD Steel | 1 320,00 | 216,00 | 1 536,00 | 160,00 | 9,60 | 75,00 | 17,60 |
| DUNMARRA Offshore (écartée) | 150,00 | 90,00 | 240,00 | 15,00 | 16,00 | − 12,00 | n.s. |
| **Médiane des quatre sociétés retenues** | | | | | **9,00** | | **20,00** |

**Choix de l'échantillon et des multiples (0,5 pt).** DUNMARRA est écartée : son EBITDA de 2026 est réduit par la perte d'un chantier et sa restructuration ; rapportée à cet EBITDA anormal, sa VGE donne un multiple de 16,00 qui ne mesure pas la valeur d'une activité normale, et son PER n'a pas de sens avec une perte. La garder porterait la moyenne à 10,44 et la valeur à 23,65 € par action. La médiane des quatre autres sociétés (moyenne des deux valeurs centrales) est retenue : elle résiste mieux qu'une moyenne aux valeurs extrêmes (VELKSTAD, plus grande et diversifiée vers le pétrole et le gaz). Les moyennes (9,05 et 19,90) en sont proches.

**Valeurs de HOULMAREC (0,5 pt).**
- VGE / EBITDA : VGE = 9,00 × 53,60 = **482,40 M€** ; capitaux propres = 482,40 − (− 8,00) = **490,40 M€**, soit **20,43 €** par action.
- PER : capitaux propres = 20,00 × 24,00 = **480,00 M€**, soit **20,00 €** par action.

**Inducteurs et dette nette (0,5 pt).** Un multiple doit rapporter une valeur à l'agrégat qui revient aux mêmes apporteurs de capitaux (programme 3.2.a). L'EBITDA est formé avant les frais financiers et avant les loyers : il revient aux actionnaires, aux prêteurs et aux bailleurs ; il s'applique donc à la VGE, dettes de location comprises, et l'on retranche ensuite la dette nette de HOULMAREC calculée de la même façon (− 8,00 M€). Retenir pour les comparables une dette hors locations, ou un EBITDA après loyers pour HOULMAREC, fausserait la comparaison, surtout pour MERLAVIK, dont la flotte et les locations pèsent lourd (dette nette de 2,50 fois l'EBITDA). Le résultat net, après frais financiers et impôt, ne revient qu'aux actionnaires : le PER s'applique directement aux capitaux propres. Il est plus sensible à la structure financière et à la fiscalité de chaque société, alors que le multiple d'EBITDA ignore l'intensité capitalistique : MERLAVIK, qui possède ses navires, supporte des dotations bien plus lourdes que HOULMAREC, qui affrète les siens.

**Écart avec les flux et le cours (0,5 pt).** Au cours du 31 décembre 2026, HOULMAREC valait 7,91 fois son EBITDA (VGE de 424,00 M€) et 18,00 fois son résultat net, sous les médianes de ses concurrents (9,00 et 20,00). Le marché lui appliquait une décote : taille plus petite que QUERNHOLM ou VELKSTAD, dépendance à cinq développeurs et à une seule usine, liquidité moindre du titre, et peut-être croissance de 2027 et de 2028 non encore reconnue. Les trois méthodes donnent une fourchette de 20,00 € à 21,04 € par action ; l'écart entre les flux et les multiples (2,99 % et 5,20 %) est faible et vient de ce que le DCF intègre la progression de la marge vers 14,5 %, que les multiples d'un EBITDA de 2026 ignorent. Les multiples observés traduisent les anticipations du marché sur des sociétés voisines à un moment donné ; ils ne sont pas une norme (approche comparative et interprétative). Croiser les méthodes donne une fourchette de négociation (`JUR-E03`).

**Réponses tolérées** : multiples calculés sur la capitalisation au lieu de la VGE pour l'EBITDA s'ils sont ensuite appliqués de façon cohérente aux capitaux propres, avec la limite signalée ; choix argumenté de la moyenne (9,05 et 19,90 ; 20,55 € et 19,90 €) ; maintien de DUNMARRA pour le seul multiple d'EBITDA, si le candidat discute la sensibilité. Est valorisé le candidat qui remarque que la méthode des multiples ne porte pas la consommation des acomptes (passifs sur contrats de 45 % du chiffre d'affaires chez HOULMAREC) : ajouter la trésorerie nette suppose que les sociétés comparables se financent par leurs clients dans la même proportion ; retrancher une partie des passifs sur contrats en le justifiant est accepté.

**Erreurs fréquentes**
- Appliquer le multiple de VGE et oublier la dette nette, ou retrancher 8,00 M€ au lieu de les ajouter ; appliquer le PER à l'EBITDA.
- `JUR-E03` — retenir une seule méthode sans fourchette ni confrontation avec le DCF et le cours.
- Garder DUNMARRA dans la moyenne (10,44 ; 23,65 €), ou calculer un PER négatif.

**Références** : F03 § 3 (multiples de VGE et de VCP, médiane, cohérence de l'inducteur et de la dette) [V corrigé 2023 ; V guide p. 64-65] ; F11 § 3 (EV/EBITDA de 6× à 12× pour l'industrie) [V] ; programme 3.2.a et 3.2.b [V guide p. 65].

---

### 2.5 La ligne HOULMAREC dans le fonds d'ESTRAMAR Gestion (4,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Ligne 2 160 000 × 19,50 = 42,12 M€, poids **6,00 %** ; achat de 720 000 actions = 14,04 M€, poids **8,00 %** ; rentabilité espérée **8,71 %** et **8,78 %** | 0,5 |
| 2.5-02 | Variance 0,000369 + 0,019881 + 0,002978 = 0,023228, écart-type **15,24 %** ; après : 0,023585, **15,36 %** | 0,5 |
| 2.5-03 | Bêta 0,918 et 0,924 ; Sharpe **0,3090** et **0,3112** ; Treynor **5,13 %** et **5,17 %** (indice : 0,3125 et 5,00 %) | 0,5 |
| 2.5-04 | Limite de 15,30 % respectée avant (15,24 %), dépassée après (15,36 %) : le renforcement prévu n'est pas possible sans réduire le risque de la poche diversifiée ; ratio de Sharpe pertinent pour juger le fonds | 0,5 |
| 2.5-05 | Action HOULMAREC : variance 0,1024 ; systématique 1,20² × 0,16² = **0,036864** (**36 %**, écart-type 19,20 %) ; spécifique **0,065536** (**64 %**, écart-type 25,60 %) | 0,5 |
| 2.5-06 | Dans le fonds, le risque spécifique de la ligne est largement éliminé (par exemple, part systématique du risque du fonds de 92,88 % puis 92,67 %, non exigé) ; seul le risque systématique est rémunéré (rentabilité exigée selon le MEDAF de 10,00 % contre 12,00 % attendus par ESTRAMAR, non exigé) | 0,5 |
| 2.5-07 | Corrélation égale à 1 : 6 % × 32 % + 94 % × 15 % = 16,02 % et 16,36 % ; réduction due à la diversification **0,78 point** et **1,00 point** | 0,5 |
| 2.5-08 | Rôle de la corrélation (Markowitz, 1952) : avec ρ = 0,55, la ligne ajoute moins de risque que son écart-type ne le laisse croire ; un titre au ratio de Sharpe plus faible (0,25) améliore pourtant celui du fonds ; limites des paramètres (estimations, corrélation instable) | 0,5 |
| 2.5-09 | Conclusion argumentée : gain de rentabilité faible (+ 0,07 point), risque accru, limite dépassée, concentration sur une société, prix de 21,30 € depuis le 7 mai ; renforcement limité (environ 7 % du fonds, non exigé) ou différé ; rôle d'ESTRAMAR face à l'offre | 0,5 |

**Rentabilité, risque et ratios (2 pts).** Ligne : 2 160 000 × 19,50 € = 42,12 M€, soit 42,12 / 702,00 = 6,00 % du fonds ; après l'achat de 720 000 actions (14,04 M€) financé par la poche diversifiée : 56,16 / 702,00 = 8,00 %. Covariance = 0,55 × 0,32 × 0,15 = 0,0264.

| | Avant le renforcement | Après le renforcement |
|---|---:|---:|
| Poids : ligne HOULMAREC / poche diversifiée | 6 % / 94 % | 8 % / 92 % |
| Rentabilité espérée | 0,06 × 12,00 + 0,94 × 8,50 = **8,71 %** | 0,08 × 12,00 + 0,92 × 8,50 = **8,78 %** |
| Variance | 0,000369 + 0,019881 + 0,002978 = **0,023228** | 0,000655 + 0,019044 + 0,003886 = **0,023585** |
| Écart-type | **15,24 %** | **15,36 %** |
| Bêta | 0,06 × 1,20 + 0,94 × 0,90 = **0,918** | 0,08 × 1,20 + 0,92 × 0,90 = **0,924** |
| Ratio de Sharpe | 4,71 / 15,2406 = **0,3090** | 4,78 / 15,3576 = **0,3112** |
| Ratio de Treynor | 4,71 / 0,918 = **5,13 %** | 4,78 / 0,924 = **5,17 %** |
| Limite de 15,30 % | respectée | **dépassée** |

Pour mémoire : action HOULMAREC seule, Sharpe 8,00 / 32,00 = 0,2500 et Treynor 8,00 / 1,20 = 6,67 % ; poche diversifiée, 0,3000 et 5,00 % ; indice de marché, 0,3125 et 5,00 %.

Les deux ratios progressent avec le renforcement, mais faiblement. Le ratio de Sharpe rapporte la prime de rentabilité au risque total ; le ratio de Treynor, au seul risque systématique. Les porteurs de parts d'un fonds spécialisé jugent souvent le fonds lui-même, sur sa rentabilité et sur sa volatilité, comme le rappelle Mme ARVENNEC : le ratio de Sharpe et la limite d'écart-type sont alors les bons critères. Le ratio de Treynor conviendrait si le fonds n'était qu'une petite partie de patrimoines déjà diversifiés. Le fonds reste un peu en dessous de l'indice selon le ratio de Sharpe (0,3112 contre 0,3125).

La limite interne est respectée aujourd'hui (15,24 %) mais dépassée après le renforcement (15,36 % > 15,30 %) : le comité des risques ne peut pas accepter l'achat de 720 000 actions tel qu'il est prévu, sauf à réduire le risque de la poche diversifiée. Pour information, la limite autorise une ligne d'environ 7,05 % du fonds, soit environ 2 540 000 actions au cours du 30 avril (calcul non exigé, qui suppose de résoudre une équation du second degré).

**Risque systématique et risque spécifique (1 pt).** La variance de l'action HOULMAREC (0,32² = 0,1024) se décompose ainsi :
- risque systématique = 1,20² × 0,16² = 1,44 × 0,0256 = **0,036864**, soit **36 %** de la variance (écart-type de 19,20 %) ;
- risque spécifique = 0,1024 − 0,036864 = **0,065536**, soit **64 %** (écart-type de 25,60 %).

Près des deux tiers du risque de l'action tiennent à HOULMAREC elle-même : cinq développeurs, une usine, l'issue des consultations, les chantiers en mer. Dans le fonds, ce risque se dilue avec celui des autres sociétés : le bêta du fonds (0,918) donne une variance systématique de 0,918² × 0,0256 = 0,021574, soit 92,88 % de la variance du fonds (92,67 % après le renforcement) ; le risque spécifique ne représente plus que 7 % environ. Le risque systématique, lui, ne s'élimine pas : il est commun à toutes les actions et le bêta du fonds monte de 0,918 à 0,924. C'est pourquoi le marché ne rémunère que lui : selon le MEDAF, l'action devrait rapporter 4,0 % + 1,20 × 5,0 % = 10,00 % ; ESTRAMAR en attend 12,00 %, soit un excès de 2,00 points (alpha de Jensen, non exigé). Ce supplément repose sur la conviction de son équipe d'analyse que le carnet et la marge future sont mal appréciés par le marché, ce que confirme la valeur par les flux (21,04 € contre 18,00 € au 31 décembre 2026).

**Corrélation et diversification (1 pt).** Si la ligne et la poche diversifiée évoluaient exactement ensemble (corrélation égale à 1), l'écart-type du fonds serait la moyenne pondérée des écarts-types : 0,06 × 32 % + 0,94 × 15 % = 16,02 % avant, 16,36 % après. Avec une corrélation de 0,55, il n'est que de 15,24 % et de 15,36 % : la diversification retire 0,78 et 1,00 point. C'est l'enseignement de Markowitz (1952) : le risque d'un portefeuille dépend des corrélations entre ses actifs, pas seulement de leurs risques propres. L'action HOULMAREC, prise seule, offre un moins bon couple rentabilité-risque que la poche diversifiée (Sharpe de 0,25 contre 0,30) ; l'ajouter améliore pourtant légèrement le ratio du fonds, car une partie de son risque se compense avec celui des autres titres. L'effet reste limité : une corrélation de 0,55 est élevée, la poche est elle-même très liée au marché (bêta de 0,90) et chaque point de poids supplémentaire coûte davantage de risque. Les paramètres sont fragiles : l'écart-type et la corrélation sont estimés sur le passé et augmentent souvent ensemble dans les crises, au moment où la diversification serait la plus utile.

**Conclusion (avec 2.5-09).** Le renforcement apporte peu (+ 0,07 point de rentabilité espérée, + 0,0022 de ratio de Sharpe), viole la limite de risque et concentre davantage le fonds sur une société dont les deux tiers du risque sont spécifiques. Les conditions ont en outre changé depuis avril : le cours est passé de 19,50 € à 21,30 € avec l'annonce de KALDERWYN ; acheter maintenant, c'est payer une partie de la prime de l'offre sans certitude qu'elle sera lancée. ESTRAMAR peut limiter le renforcement à ce que permet la limite (environ 7 % du fonds), le différer jusqu'à ce que l'issue de l'offre soit connue, ou réduire le risque de la poche diversifiée si elle garde sa conviction sur HOULMAREC. À 12 % du capital, elle deviendrait l'interlocuteur obligé de tout initiateur (question 2.6). Toute conclusion argumentée est acceptée.

**Réponses tolérées** : variances exprimées en %² (232,28 et 235,85) ; ratios de Sharpe de 0,3091 et 0,3112 calculés sur l'écart-type arrondi ; Treynor calculé avec des bêtas du fonds arrondis à 0,92 (5,12 % et 5,20 %), accepté sans pénalité ; réduction du risque exprimée en pourcentage de la moyenne pondérée.

**Erreurs fréquentes**
- Omettre le terme de covariance ou le multiplier par 1 au lieu de 2 ; utiliser la corrélation comme une covariance.
- Calculer le poids après l'achat sur 702,00 + 14,04 M€ alors que l'achat est financé par la poche diversifiée.
- Décomposer le risque avec le bêta au lieu du bêta au carré, ou écrire que la diversification supprime le risque systématique.
- `JUR-T13` — calculer sans conclure sur le renforcement ni relier le résultat à la limite du comité des risques.

**Références** : F10 § 2 (Markowitz, 1952 ; Sharpe, 1964 et ratio de Sharpe ; Treynor, 1965 ; Jensen, 1968, facultatif) [S ; V programme 5.3] ; programme 5.3.a à 5.3.c (corrélation fournie, deux titres) [V guide p. 76-77].

---

### 2.6 L'offre évoquée par KALDERWYN SE (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Primes : **30,00 %** sur 18,00 € ; **20,00 %** sur 19,50 € ; **9,86 %** sur 21,30 € ; **11,22 %** sur 21,04 € (flux), **14,54 %** sur 20,43 € (VGE / EBITDA), **17,00 %** sur 20,00 € (PER) | 0,5 |
| 2.6-02 | Prix de 100 % = **561,60 M€** ; VGE implicite 561,60 − 8,00 = **553,60 M€**, soit **10,33** fois l'EBITDA 2026 (PER de 23,40, non exigé) ; actions nécessaires 12 000 000 − 1 104 000 = **10 896 000** (45,40 % du capital, 254,97 M€) ; ESTRAMAR en représente **19,82 %** (26,43 % à 12 %) | 0,5 |
| 2.6-03 | Synergies : 6,00 / 8,25 % / 1,0825 = **67,18 M€**, **2,80 €** par action ; prix maximal 21,04 + 2,80 = **23,84 €** ; KALDERWYN cède l'essentiel des synergies (84,29 %, non exigé) ; création de valeur pour l'initiateur limitée, risque d'excès de confiance | 0,5 |
| 2.6-04 | Intérêt d'ESTRAMAR : prix supérieur à toutes les valeurs autonomes et à l'espérance de son équipe ; gain sur le cours du 30 avril (8,42 M€, non exigé) ; liquidité d'un bloc de 9 % ; contre : conviction de long terme, croissance au-delà du plan non payée, possibilité d'un meilleur prix (autre acheteur), synergies captées par KALDERWYN | 0,5 |
| 2.6-05 | Vulnérabilité : capital dispersé, aucun bloc de contrôle, trois sociétés de gestion (20 %) qui détiennent la clé, cours sous les valeurs (décote de 7,91 contre 9,00), trésorerie visible au bilan, carnet sécurisé ; prise de contrôle sans payer tout le capital | 0,5 |
| 2.6-06 | Ce que peut faire la direction : réduire l'asymétrie d'information (carnet, marge, plan, usine), évaluer le prix au regard des synergies, chercher d'autres acheteurs ou des actionnaires stables, dialoguer avec les sociétés de gestion et les salariés ; agence : intérêt des actionnaires et maintien de l'emploi | 0,5 |

**Primes et prix implicites (1 pt).**

| Référence | Valeur | Prime de 23,40 € |
|---|---:|---:|
| Cours du 31/12/2026 | 18,00 € | **30,00 %** |
| Cours du 30/04/2027, avant les annonces | 19,50 € | **20,00 %** |
| Cours du 07/05/2027, après l'annonce de la participation | 21,30 € | **9,86 %** |
| Valeur par les flux (question 2.3) | 21,04 € | **11,22 %** |
| Valeur par le multiple de VGE / EBITDA (question 2.4) | 20,43 € | **14,54 %** |
| Valeur par le PER (question 2.4) | 20,00 € | **17,00 %** |

- Prix de 100 % des capitaux propres = 23,40 × 24 000 000 = **561,60 M€** ; VGE implicite = 561,60 + (− 8,00) = **553,60 M€**, soit **10,33** fois l'EBITDA de 2026 (médiane des comparables : 9,00) et un PER de 23,40 (médiane : 20,00).
- Pour détenir la moitié du capital, KALDERWYN doit obtenir 12 000 000 − 1 104 000 = **10 896 000** actions (45,40 % du capital), soit 10 896 000 × 23,40 = **254,97 M€** ; acheter toutes les actions qu'elle ne détient pas coûterait 535,77 M€.
- Les 2 160 000 actions d'ESTRAMAR représentent **19,82 %** des actions nécessaires (26,43 % avec 2 880 000 actions après le renforcement). Les trois sociétés de gestion réunies (4 800 000 actions) en représentent 44,05 % : sans elles, KALDERWYN devrait obtenir 10 896 000 actions parmi les 18 096 000 du fonds d'épargne salariale et du public (hors ses propres actions), soit 60,21 % d'entre elles (non exigé).

Le cours du 30 avril, le moins influencé des cours disponibles, même s'il a pu être soutenu par les achats de KALDERWYN depuis le 1er mars, est la référence pertinente (prime de 20,00 %) : le cours du 7 mai intègre déjà une partie de l'offre anticipée, et celui du 31 décembre est ancien. Le prix dépasse aussi les trois valeurs autonomes de 11 % à 17 %.

**Synergies et création de valeur (0,5 pt).** Valeur des synergies au 31 décembre 2026 : (6,00 / 0,0825) / 1,0825 = 72,73 / 1,0825 = **67,18 M€**, soit **2,80 €** par action. Pour KALDERWYN, HOULMAREC vaut au plus sa valeur autonome augmentée des synergies : 21,04 + 2,80 = **23,84 €**. Au prix de 23,40 €, la prime sur la valeur par les flux (2,36 € par action, 56,64 M€) reverse aux actionnaires de HOULMAREC 84,29 % des synergies : l'opération ne créerait que 0,44 € par action de valeur pour les actionnaires de KALDERWYN, avant les coûts de l'opération et le risque de ne pas réaliser les synergies. L'initiateur risque de payer trop cher par excès de confiance de ses dirigeants dans les synergies : la réaction du cours de KALDERWYN à l'annonce de l'offre dira si le marché juge que l'opération crée de la valeur pour ses actionnaires.

**La position d'ESTRAMAR Gestion (0,5 pt).**
- **Pour l'apport** : 23,40 € dépassent toutes les valeurs autonomes, y compris la valeur par les flux qui intègre la marge de 14,5 % ; ESTRAMAR encaisserait 2 160 000 × 23,40 = 50,54 M€, soit un gain de 8,42 M€ par rapport à la valeur de la ligne au 30 avril, et obtiendrait en une fois une sortie qu'un bloc de 9 % trouverait difficilement en bourse sans faire baisser le cours. Le prix dépasse de 20,00 % le cours du 30 avril, alors que son équipe attend de l'action 12,00 % par an.
- **Contre l'apport, ou pour attendre** : la prime rémunère surtout des synergies que KALDERWYN captera ; l'usine de fondations flottantes et la croissance au-delà de 2031 ne sont pas payées ; KALDERWYN peut encore monter jusqu'à 23,84 € selon ses propres synergies, et un autre industriel pourrait surenchérir. ESTRAMAR, dont l'accord pèse près d'un cinquième des actions nécessaires, dispose d'un pouvoir de négociation. En revanche, si l'offre n'était pas lancée, le cours reviendrait sans doute vers 19,50 €.
- Conclusion possible : ESTRAMAR a intérêt à apporter à un prix proche de 23,84 €, et à ne pas renforcer sa ligne à 21,30 € dans l'attente. Toute conclusion argumentée est acceptée.

**Vulnérabilité et réponse de la direction (1 pt).** Une société cotée sans actionnaire de contrôle est une cible naturelle : 76 % du capital est dans le public et aucun bloc ne peut s'opposer seul à une offre. Le cours du 31 décembre 2026 décotait HOULMAREC par rapport à ses concurrents (7,91 fois l'EBITDA contre 9,00) et à sa valeur par les flux ; le bilan montre une trésorerie de 160,00 M€ (qui appartient pour l'essentiel aux clients, sous forme d'acomptes à consommer) et un carnet de 1 150,00 M€ qui sécurise deux années d'activité. Un initiateur prend le contrôle avec la moitié du capital, soit 254,97 M€ dans ce cas, sans payer la totalité ; la décision se joue auprès de quelques sociétés de gestion, sensibles à la prime immédiate (les deux autres annoncent qu'elles examineront « tout prix comportant une prime significative »). La direction ne peut pas empêcher les actionnaires de vendre, mais elle peut :
- réduire l'asymétrie d'information avec le marché (Akerlof, 1970) : publier ses hypothèses de commandes et de marge, son plan d'investissement, la valeur de son carnet, pour que le cours reflète la valeur de l'activité ; si le marché est efficient au sens semi-fort (Fama, 1970), une information nouvelle et crédible est intégrée dans le cours ;
- apprécier le prix au regard de la valeur autonome et des synergies, et négocier un meilleur prix si le projet industriel est jugé intéressant ;
- rechercher d'autres industriels ou des actionnaires de long terme, et dialoguer avec les sociétés de gestion et avec les salariés actionnaires.

La théorie de l'agence (Jensen et Meckling, 1976) rappelle que les dirigeants peuvent résister à une offre pour protéger leur poste plutôt que l'intérêt des actionnaires : la menace d'une prise de contrôle discipline aussi la direction. Les inquiétudes des salariés pour l'usine et l'emploi à Sornel-sur-Mer rappellent enfin que l'offre concerne d'autres parties prenantes que les actionnaires (Freeman, 1984).

**Réponses tolérées** : primes exprimées en euros par action ; VGE implicite calculée avec la seule dette financière nette hors locations (561,60 − 20,00 = 541,60 M€, 10,10 fois l'EBITDA) si l'écart de définition est signalé ; nombre d'actions nécessaires pour plus de la moitié du capital (10 896 001) ; candidat qui relève l'écart de quatre mois entre des valeurs au 31/12/2026 et un prix de mai 2027 (capitalisation au coût des capitaux propres, dividende de 2027), non exigé.

**Erreurs fréquentes**
- Calculer la prime sur le cours du 7 mai seulement, qui intègre déjà l'anticipation de l'offre ; inverser le rapport (1 − 21,30 / 23,40).
- `JUR-I03` — calculer les parts du capital sans en tirer les conséquences sur le contrôle et sur le rôle des sociétés de gestion.
- Développer la procédure, les obligations déclaratives ou les règles boursières de l'offre : hors sujet.
- `JUR-M01` — analyser l'offre sans asymétrie d'information, signal ou efficience.

**Références** : F05 § 6 (offres publiques : prime, prise de contrôle, création ou destruction de valeur) [V guide p. 71 ; S] ; F06 § 5 (lecture « marchés » d'une offre, synergies et excès de confiance de l'initiateur) [V guide p. 71 ; S] ; F10 § 1 et § 3 (Akerlof, 1970 ; Fama, 1970 ; Jensen et Meckling, 1976 ; Freeman, 1984) [S] ; programme 4.2.e [V guide p. 71].
