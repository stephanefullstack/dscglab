# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 80 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières, F02 coût du capital, F03 évaluation, F05 ingénierie financière, F10 auteurs et théories, F11 données de marché et F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (équilibre du bilan de la branche, actif net réévalué, bêta réendetté, coût des fonds propres et CMPC, business plan et flux de trésorerie disponibles, flux actualisés, valeur terminale, VGE et VCP, multiple médian de l'échantillon, entrée de l'investisseur et répartition du capital, coût actuariel de l'emprunt hypothécaire et de la cession-bail, barème, liste noire, hors-programme ; valeurs hors droits, vacance et marges, poids de la valeur terminale, décotes, valeur de la participation d'OUVRANDE et effets des trois solutions sur la dette et le ratio des banques vérifiés par script).

Bien que le corrigé mentionne des textes et des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple une VCP calculée avec un CMPC erroné, ou un prix de l'investisseur calculé avec un ANR erroné).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Motifs de l'apport des murs à une filiale et de l'ouverture de son capital | `4.2.b` Analyser les motifs des opérations de réorganisation | 2 |
| 2.2 Actif net comptable, actif net réévalué, apports et limites, cycle de vie | `3.3.a` Déterminer la valeur de l'entreprise à partir de la valeur économique de son patrimoine ; `3.3.c` Savoir calculer la valeur d'une entreprise en fonction de son cycle de vie | 4 |
| 2.3 Flux des loyers, bêta réendetté et CMPC, valeur terminale, VGE et VCP | `3.1.b` Construire un business plan ; `3.1.a` Maîtriser les méthodes d'évaluation par les flux financiers ; `3.1.c` Déterminer une valeur terminale à l'infini avec ou sans taux de croissance ; `3.1.d` Distinguer la valeur globale de l'entreprise (VGE) de la valeur des capitaux propres (VCP) | 4 |
| 2.4 Décote médiane des foncières cotées, comparaison des valeurs et fourchette | `3.2.b` Savoir déterminer le multiple d'un échantillon pour valoriser l'entreprise | 1,5 |
| 2.5 Entrée de l'investisseur : prix, actions nouvelles, répartition, valeur pour les associés, contrôle et loyers | `4.2.a` Repérer les stratégies des groupes dans la gestion de leur capital | 2 |
| 2.6 Cession-bail ou emprunt hypothécaire : coûts actuariels, structure financière, ratio des banques, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants | 3,5 |
| **Total** | | **17** |

Part du calcul : environ 9 points (2.2-01 à 2.2-04, 2.3-01, 2.3-02, 2.3-04 à 2.3-06, 2.3-08, une partie de 2.3-07, 2.4-01, 2.5-01, 2.5-02, 2.6-01, 2.6-02 et 2.6-04). Part de l'analyse : environ 8 points. Le dossier reprend du sujet commun le taux sans risque, la prime de risque du marché, le taux d'IS et les montants consolidés de 2026 (EBITDA, dette financière nette, capitaux propres) ; il donne lui-même le bêta désendetté des foncières, la structure cible et le coût de la dette. Aucun résultat d'un autre dossier n'est utilisé, et l'opération n'est supposée faite dans aucun autre dossier.

---

### 2.1 Motifs de l'apport des murs à une filiale et de l'ouverture de son capital (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Mécanisme : apport d'une branche (actifs et dettes) contre des actions, filiale à 100 %, puis augmentation de capital réservée qui ramène OUVRANDE à 60 % ; la trésorerie entre dans le groupe, pas chez la coopérative en tant que vendeur | 0,5 |
| 2.1-02 | Effets sur la valeur : séparation de deux métiers au risque différent, valeur des murs rendue visible, au-dessus de leur valeur comptable (chiffrage non exigé), prix de l'investisseur fondé sur cette valeur | 0,5 |
| 2.1-03 | Effets sur la structure financière et la gouvernance : fonds propres levés sans dette nouvelle, ratio des banques préservé ; investisseur minoritaire dans la filiale, pas dans la coopérative ; conflits d'intérêts possibles sur les loyers (théorie de l'agence) | 0,5 |
| 2.1-04 | Intérêts des associés, propriétaires et locataires : loyers, contrôle, partage de la valeur des murs ; conclusion argumentée | 0,5 |

**Mécanisme (0,5 pt).**
- **L'apport** : OUVRANDE transfère à une société nouvelle une branche complète, les 34 bâtiments avec leurs baux, les dépôts de garantie et les 46,00 M€ d'emprunts qui les financent. Elle ne reçoit pas d'argent mais 6 000 000 actions, soit 100 % d'OUVRANDE Patrimoine : elle échange des murs contre des titres. Le groupe ne change pas de patrimoine ; il l'organise autrement, avec une filiale de plus, qui porte ses propres dettes et perçoit les loyers.
- **L'ouverture du capital** : OUVRANDE Patrimoine émet des actions nouvelles payées par l'investisseur. OUVRANDE ne vend aucune action : sa part passe de 100 % à 60 % parce que le nombre d'actions augmente. L'argent entre dans la filiale, donc dans le groupe, et finance l'entrepôt et les magasins (40,00 M€). Ce n'est pas une cession : il n'y a ni prix de vente pour la coopérative ni impôt sur une plus-value (fait d'énoncé), à la différence de la cession-bail de l'annexe 2.7.

**Effets sur la valeur (0,5 pt).**
- **Deux métiers, deux risques.** La centrale vit de marges faibles sur des achats revendus aux associés, avec des stocks saisonniers et des fournisseurs à payer ; la foncière vit de loyers contractuels, réguliers, peu risqués (bêta désendetté de 0,50 des foncières de commerce). Les réunir dans une même société mêle deux risques et deux besoins de financement ; les séparer permet de financer chaque métier selon son risque : la foncière supporte une dette de 40 % de sa valeur, la centrale garde sa capacité d'emprunt pour ses stocks et son entrepôt.
- **Une valeur rendue visible.** Les murs figurent pour 80,00 M€ dans les comptes ; le cabinet les estime à 130,00 M€ hors droits (résultat de la question 2.2, non exigé ici). Dans le bilan d'une centrale d'achat, cette valeur reste cachée : personne ne l'achète ni ne la prête. Dans une foncière, elle devient le prix d'une participation : l'investisseur paie l'actif net réévalué, diminué d'une décote. L'opération transforme une plus-value non réalisée en fonds propres disponibles, sans vendre les murs.
- **Limite** : séparer les métiers ne crée pas de valeur en soi (les loyers restent les mêmes) ; la valeur créée tient au financement obtenu et à son coût, et la coopérative en cède une partie à l'investisseur si le prix est inférieur à la valeur des actions (question 2.5).

**Structure financière et gouvernance (0,5 pt).**
- **Structure financière** : le groupe lève des fonds propres (41,40 M€, résultat de la question 2.5, non exigé ici) au lieu d'emprunter ; la dette consolidée n'augmente pas et le ratio des banques (au plus 2,50 fois l'EBITDA) reste respecté (question 2.6). Les fonds propres apportés par l'investisseur augmentent les capitaux propres consolidés du montant levé (convention de l'annexe 2.8), sans dette nouvelle.
- **Gouvernance** : l'investisseur n'entre pas dans la coopérative. Il ne devient pas associé, et la règle « un associé, une voix » reste intacte. Il entre dans une filiale, où il détient 40 % des voix et demande deux sièges sur cinq et un droit d'accord sur les décisions importantes (annexe 2.6). Le groupe gagne un actionnaire qui surveille la gestion des murs, mais doit partager ces décisions.
- **Conflit d'intérêts** : selon la théorie de l'agence (Jensen et Meckling, 1976), quand celui qui décide n'est pas celui qui apporte les capitaux, leurs intérêts divergent et la surveillance de l'un par l'autre a un coût (coûts d'agence). Ici, OUVRANDE décide pour la filiale : actionnaire majoritaire, elle assure aussi sa gestion locative et représente ses locataires. L'investisseur, qui apporte 40 % des fonds propres, en est le principal. Un loyer bas profite aux associés locataires, mais réduit les dividendes de l'investisseur, qui reçoit 40 % du résultat. L'investisseur se protège par l'accord (loyers indexés, loyer de marché aux renouvellements, accord sur les ventes et les emprunts, sièges au conseil) : ce sont des coûts d'agence, que la coopérative paie en liberté de décision.

**Intérêts des associés (0,5 pt).**
- **Comme propriétaires de la coopérative** : ils gardent 60 % des murs et en financent l'entrepôt et les magasins, qui servent leur réseau, sans endetter davantage la centrale. Mais ils partagent avec l'investisseur 40 % des loyers futurs et des plus-values des murs, constitués par les réserves de générations d'associés ; la crainte des administrateurs est fondée si le prix est inférieur à la valeur des murs.
- **Comme locataires** (32 associés) : leur loyer, fixé aujourd'hui par leur propre conseil, deviendrait une question de négociation avec un actionnaire extérieur, qui a intérêt à le relever (loyer de marché aux renouvellements). Les autres associés, non locataires, n'ont pas le même intérêt : la hausse des loyers enrichirait la foncière, donc leur coopérative. Selon la théorie des parties prenantes (Freeman, 1984), la décision doit tenir compte de ces intérêts différents, et pas seulement de la valeur.
- **Conclusion** : le projet est cohérent financièrement (fonds propres sans dette nouvelle, valeur des murs mobilisée) ; il n'est acceptable pour les associés que si le prix est proche de la valeur et si l'accord protège la majorité de la coopérative et des loyers prévisibles pour les associés locataires.

**Réponses tolérées** : présentation de l'apport comme une « filialisation » des murs ; analyse qui distingue la valeur pour la coopérative et la valeur pour le groupe ; mention de la théorie du signal (l'entrée d'un investisseur averti signale la qualité du patrimoine) si elle est reliée au cas.

**Erreurs fréquentes**
- Présenter l'ouverture du capital comme une vente de murs par la coopérative, ou dire que l'investisseur devient associé de la coopérative.
- Développer les règles de droit, de comptabilité ou d'imposition de l'apport, hors programme : les conditions de l'apport sont des faits d'énoncé.
- `JUR-D02` — gouvernance sans la théorie de l'agence ; `JUR-T13` — motifs généraux sans lien avec les associés locataires.

**Références** : programme 4.2.b « motifs économiques et financiers : […] recentrage, organisation du groupe, création de valeur » ; « mécanismes (transfert d'actifs et de passifs, périmètre, structure du capital) » ; « effets sur la VGE, la structure financière et la gouvernance » [V guide p. 69] ; F05 § 0 (restructurations : motifs et mécanismes) [V programme l. 549-554] ; F10 Jensen et Meckling (1976), Freeman (1984) [V programme 2.1].

---

### 2.2 Actif net comptable, actif net réévalué, apports et limites, cycle de vie (4 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Actif net comptable de la branche : 80,30 − 46,00 − 2,50 = **31,80 M€** ; après retrait des frais d'émission : **31,50** | 0,5 |
| 2.2-02 | Valeurs hors droits : terrains 42,40 / 1,06 = **40,00** ; constructions 95,40 / 1,06 = **90,00** ; total **130,00** ; droits et frais **7,80** | 0,5 |
| 2.2-03 | Écarts par élément, terrains **18,00** et constructions **32,00**, soit **50,00** ; impôt à déduire par élément (4,50 et 8,00), soit 25 % × 50,00 = **12,50**, présentés en tableau | 0,5 |
| 2.2-04 | **ANR = 69,00 M€**, soit **11,50 € par action** (69,00 / 6 000 000 actions) | 0,5 |
| 2.2-05 | Justification de chaque retraitement : valeur hors droits, impôt à déduire, frais d'émission, dettes à leur valeur comptable | 0,5 |
| 2.2-06 | Apports et limites de l'ANR pour la foncière | 0,5 |
| 2.2-07 | Cycle de vie et nature des actifs : pertinence pour une foncière mature, pas pour la centrale | 1 |

**Calculs (2 pts).**

| M€ | Valeur nette comptable | Valeur hors droits | Écart | Impôt à déduire (25 %) |
|---|---:|---:|---:|---:|
| Terrains (42,40 / 1,06) | 22,00 | 40,00 | 18,00 | 4,50 |
| Constructions (95,40 / 1,06) | 58,00 | 90,00 | 32,00 | 8,00 |
| **Total** | **80,00** | **130,00** | **50,00** | **12,50** |

| Actif net réévalué d'OUVRANDE Patrimoine au 31/12/2026 | M€ |
|---|---:|
| Actif net comptable de la branche (80,30 − 46,00 − 2,50) | 31,80 |
| − Frais d'émission des emprunts (actif sans valeur) | − 0,30 |
| + Écarts entre valeur hors droits et valeur comptable | + 50,00 |
| − Impôt à déduire sur ces écarts | − 12,50 |
| **ANR** | **69,00** |
| **ANR par action** (69,00 M€ / 6 000 000) | **11,50 €** |

Présentation équivalente : ANR = valeur hors droits des murs (130,00) − emprunts (46,00) − dépôts (2,50) − impôt à déduire (12,50) = 69,00. L'ANR représente 2,17 fois l'actif net comptable : la plus-value des murs, nette d'impôt (37,50), en fait l'essentiel. Droits et frais : 137,80 − 130,00 = 7,80 M€ (6,00 % de 130,00).

**Justification des retraitements (0,5 pt).**
- **Valeur hors droits** : l'ANR mesure ce que recevraient les actionnaires si la foncière vendait ses murs et payait ses dettes. Le vendeur reçoit la valeur hors droits ; les droits de mutation et les frais d'acte (7,80 M€) sont payés par l'acquéreur et ne reviennent pas au vendeur. Les ANR publiés par les foncières de l'échantillon sont aussi calculés hors droits (annexe 2.5) : retenir la même base rend la comparaison possible à la question 2.4.
- **Impôt à déduire** : l'écart de 50,00 M€ entre valeur vénale et valeur comptable n'a pas encore été imposé. Si les murs étaient vendus, le groupe paierait 12,50 M€ d'impôt (25 %) ; l'actionnaire ne dispose donc que de 37,50 M€ de plus-value nette. Le retraitement est fourni par l'énoncé ; il donne une valeur prudente, puisqu'une foncière qui garde ses murs ne paie pas cet impôt aujourd'hui.
- **Frais d'émission des emprunts** : c'est une charge payée d'avance, étalée sur la durée des emprunts ; elle ne se vend pas et ne rapporte aucun flux. Comme tout actif sans valeur, elle est retirée de l'actif net (0,30 M€), sans impôt à déduire selon l'énoncé.
- **Emprunts et dépôts à leur valeur comptable** : ce sont les sommes à rembourser ; les dépôts de garantie (2,50 M€) sont dus aux locataires en fin de bail et constituent une dette, même sans intérêt.

**Apports et limites (0,5 pt).**
- **Apports** : pour une foncière, la valeur tient presque entièrement à des actifs corporels, qui ont un marché et une valeur estimée par un cabinet ; l'ANR est la référence que publient les foncières cotées et que retient l'investisseur pour fixer son prix (annexe 2.6) : c'est la langue commune de la négociation.
- **Limites** : l'ANR dépend d'une seule estimation, celle du cabinet mandaté par la coopérative, qui vend ; c'est une valeur statique, à une date, qui ne dit rien des loyers futurs ni de leur risque. Rien ne garantit que la valeur du cabinet tienne pleinement compte des travaux de remise aux normes déjà prévus (3,00 et 2,50 M€ en 2027 et 2028), que l'évaluation par les flux déduit explicitement. L'ANR ignore aussi le fait que les locataires sont aussi les actionnaires de la coopérative, qui fixe leurs loyers « un peu en dessous du marché » dans les petites villes. Il retient la valeur d'un patrimoine vendu bâtiment par bâtiment, alors que la filiale ne se vendra pas en bourse.

**Cycle de vie et nature des actifs (1 pt).**
- **Une foncière mature** : ses revenus sont des loyers contractuels, indexés, qui croissent lentement (1,50 % à l'infini) ; elle investit surtout pour entretenir son patrimoine. Sa valeur repose sur des actifs corporels séparables, qui se vendent sur un marché actif et que l'on peut estimer un par un. À ce stade du cycle de vie, la valeur des actifs et la valeur des flux convergent : la VGE par les flux (130,22 M€, résultat de la question 2.3, non exigé ici) est presque égale à la valeur hors droits des murs (130,00 M€). L'approche patrimoniale capte donc l'essentiel de la valeur.
- **La centrale d'achat, au contraire** : sa valeur ne tient pas à des actifs que l'on vendrait séparément, mais à son activité : un réseau de 312 associés et de 341 magasins, une enseigne, des contrats avec les fournisseurs, une logistique. Ces actifs immatériels ne figurent pas au bilan et n'ont pas de valeur vénale isolée. Ses actifs corporels (stocks, créances sur les associés, entrepôt) n'ont de valeur que par l'activité qu'ils servent. Elle se trouve, de plus, dans une phase d'investissement (automatisation de l'entrepôt, reprise des magasins) dont la valeur se mesure par les flux futurs. Enfin, la coopérative rend une partie de sa marge aux associés par la ristourne : sa valeur tient au service qu'elle leur rend, qu'un actif net ne mesure pas, pas plus que la valeur du réseau.
- **Conclusion** : l'ANR est la méthode de référence pour OUVRANDE Patrimoine, à confronter aux flux ; pour la centrale, l'approche patrimoniale ne donnerait qu'un plancher, très en dessous de la valeur de son activité.

**Réponses tolérées** : présentation de l'ANR par la valeur hors droits des murs diminuée des dettes et de l'impôt ; ANR par action de 11,50 € obtenu en M€ par million d'actions (69,00 / 6) ; mention, sans calcul exigé, d'un ANR droits inclus (69,00 + 7,80 = 76,80 M€ avant tout impôt sur les droits) que la coopérative peut opposer à l'investisseur, qui achète des actions et non des murs et ne paie donc pas les droits de mutation.

**Erreurs fréquentes**
- Retenir la valeur droits inclus (137,80) au lieu de la valeur hors droits, ou retrancher les droits de la valeur hors droits.
- Calculer l'impôt sur la valeur vénale entière au lieu de l'écart avec la valeur comptable, ou l'oublier ; calculer un impôt sur les frais d'émission retirés.
- Oublier les dépôts de garantie dans les dettes, ou laisser les frais d'émission à l'actif.
- `JUR-T13` — apports et limites de l'approche patrimoniale récités sans lien avec la foncière et la centrale.

**Références** : F03 § 4 (ANC, ANCC, retraitements fournis, actifs sans valeur, limites de l'approche, pertinence pour les sociétés patrimoniales) [V guide p. 65-66 ; corrigé du sujet zéro p. 106 ; S] ; programme 3.3.a « pertinence de l'approche selon l'activité, la situation financière, le cycle de vie » et 3.3.c « influence du cycle de vie […] sur le choix de la méthode », « interprétation selon […] la nature des actifs » [V guide p. 66-67].

---

### 2.3 Flux des loyers, bêta réendetté et CMPC, valeur terminale, VGE et VCP (4 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Loyers encaissés **9,79 ; 9,98 ; 10,18 ; 10,37 ; 10,56** ; EBITDA **8,89 ; 9,06 ; 9,24 ; 9,41 ; 9,58** | 0,5 |
| 2.3-02 | Résultat d'exploitation, impôt, flux de trésorerie disponibles **4,24 ; 4,88 ; 6,13 ; 6,26 ; 6,30**, présentés en tableau | 0,5 |
| 2.3-03 | Commentaire des flux : marge d'EBITDA d'environ 91 %, travaux de 2027-2028, investissements inférieurs aux dotations | 0,5 |
| 2.3-04 | D / CP = 40 / 60 = 0,6667 ; bêta réendetté 0,50 × (1 + 0,75 × 0,6667) = **0,75** ; coût des fonds propres 4,00 % + 0,75 × 5,00 % = **7,75 %** | 0,5 |
| 2.3-05 | Coût de la dette après impôt **3,30 %** ; **CMPC = 7,75 % × 60 % + 3,30 % × 40 % = 5,97 %** | 0,5 |
| 2.3-06 | Somme des flux actualisés **23,17** ; valeur terminale 6,30 × 1,015 / (0,0597 − 0,015) = **143,05**, actualisée **107,05** | 0,5 |
| 2.3-07 | Poids de la valeur terminale (82,21 % de la VGE) et sensibilité à l'écart entre CMPC et croissance | 0,5 |
| 2.3-08 | **VGE = 130,22 M€** ; **VCP = 130,22 − 48,50 = 81,72 M€**, soit **13,62 € par action** | 0,5 |

**Business plan d'OUVRANDE Patrimoine (M€)**

| | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---:|---:|---:|---:|---:|
| Loyers potentiels | 10,20 | 10,40 | 10,60 | 10,80 | 11,00 |
| − Vacance (4 %) | − 0,41 | − 0,42 | − 0,42 | − 0,43 | − 0,44 |
| **Loyers encaissés** | **9,79** | **9,98** | **10,18** | **10,37** | **10,56** |
| − Charges non refacturées et frais de gestion | − 0,90 | − 0,92 | − 0,94 | − 0,96 | − 0,98 |
| **EBITDA** | **8,89** | **9,06** | **9,24** | **9,41** | **9,58** |
| Marge d'EBITDA | 90,81 % | 90,78 % | 90,77 % | 90,74 % | 90,72 % |
| − Dotations aux amortissements | − 2,30 | − 2,35 | − 2,40 | − 2,40 | − 2,45 |
| **Résultat d'exploitation** | **6,59** | **6,71** | **6,84** | **7,01** | **7,13** |
| − Impôt sur le résultat d'exploitation (25 %) | − 1,65 | − 1,68 | − 1,71 | − 1,75 | − 1,78 |
| **Résultat d'exploitation après impôt** | **4,94** | **5,03** | **5,13** | **5,26** | **5,35** |
| + Dotations aux amortissements | + 2,30 | + 2,35 | + 2,40 | + 2,40 | + 2,45 |
| − Variation du BFR | 0 | 0 | 0 | 0 | 0 |
| − Travaux (investissements) | − 3,00 | − 2,50 | − 1,40 | − 1,40 | − 1,50 |
| **Flux de trésorerie disponible** | **4,24** | **4,88** | **6,13** | **6,26** | **6,30** |

- **Flux de 2027** : 6,59 − 1,65 + 2,30 − 3,00 = **4,24 M€**. Présentation équivalente : EBITDA − impôt − travaux = 8,89 − 1,65 − 3,00 = 4,24. Somme des flux de 2027 à 2031 : 27,81 M€.

**Commentaire des flux (0,5 pt).**
- **Marge** : l'EBITDA représente environ 91 % des loyers encaissés, chaque année : une foncière a peu de charges (gestion, charges non refacturées), ses revenus sont contractuels et son résultat varie peu. C'est le profil d'une activité mature et peu risquée.
- **Évolution** : les flux passent de 4,24 à 6,30 M€. Ils sont faibles en 2027 et 2028 à cause de la remise aux normes énergétiques de onze bâtiments (3,00 puis 2,50 M€ de travaux), puis se stabilisent à partir de 2029, quand ne restent que les travaux d'entretien (1,40 à 1,50 M€). Les loyers croissent d'environ 1,9 % par an.
- **Regard critique** : à partir de 2029, les travaux (1,40 à 1,50) restent inférieurs aux dotations (2,40 à 2,45). Un patrimoine qui vieillit demande, à long terme, des travaux proches des dotations : le flux de 2031, qui sert de base à la valeur terminale, est peut-être un peu élevé. La vacance (4 %) est supposée constante, alors que deux bâtiments sont vides et que le départ d'un associé locataire peut en vider d'autres.

**Coût du capital (1 pt).**
- **Structure cible** : D / (CP + D) = 40 %, donc D / CP = 40 / 60 = 0,6667.
- **Bêta réendetté** : 0,50 × [1 + (1 − 0,25) × 0,6667] = 0,50 × 1,50 = **0,75**. La dette accroît le risque des actionnaires : leur bêta dépasse celui de l'actif.
- **Coût des fonds propres** (MEDAF) : 4,00 % + 0,75 × 5,00 % = **7,75 %**.
- **Coût de la dette après impôt** : 4,40 % × (1 − 25 %) = **3,30 %**.
- **CMPC** = 7,75 % × 60 % + 3,30 % × 40 % = 4,65 % + 1,32 % = **5,97 %**. C'est le CMPC, et non le coût des fonds propres, qui actualise les flux de trésorerie disponibles : ces flux reviennent aux actionnaires et aux prêteurs.

**Valeur terminale, VGE et VCP (1,5 pt).**

| | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---:|---:|---:|---:|---:|
| Flux de trésorerie disponible | 4,24 | 4,88 | 6,13 | 6,26 | 6,30 |
| Facteur d'actualisation (1,0597^−t) | 0,943663 | 0,890500 | 0,840333 | 0,792991 | 0,748317 |
| Flux actualisé | 4,00 | 4,35 | 5,15 | 4,96 | 4,71 |

- **Somme des flux actualisés** : **23,17 M€**.
- **Valeur terminale** à la fin de 2031 : 6,30 × 1,015 / (0,0597 − 0,015) = 6,3945 / 0,0447 = **143,05 M€** (modèle de Gordon-Shapiro) ; actualisée : 143,05 × 0,748317 = **107,05 M€**.
- **VGE** = 23,17 + 107,05 = **130,22 M€**.
- **VCP** = 130,22 − 46,00 (emprunts) − 2,50 (dépôts de garantie) = **81,72 M€**, soit 81,72 / 6 000 000 = **13,62 € par action**.

**Poids de la valeur terminale (0,5 pt).**
- La valeur terminale actualisée représente **82,21 %** de la VGE (107,05 / 130,22) : l'essentiel de la valeur d'une foncière tient aux loyers au-delà de cinq ans. C'est normal pour des actifs de très longue durée, mais la valeur dépend alors de deux hypothèses : le flux de 2031 et l'écart entre le CMPC et la croissance, très faible (5,97 − 1,50 = 4,47 points).
- **Sensibilité** (illustration non exigée) : avec une croissance de 1,00 %, la VCP tomberait à 70,48 M€ ; avec 2,00 %, elle monterait à 95,79 M€. Un demi-point de croissance déplace la VCP de 11 à 14 M€.
- **Rapprochement** : la VGE (130,22) est presque égale à la valeur hors droits du cabinet (130,00) : les flux confirment l'estimation des murs. La VCP par les flux (81,72) dépasse l'ANR (69,00) de 12,72 M€, soit à peu près l'impôt à déduire (12,50) : l'évaluation par les flux suppose que la foncière garde ses murs, l'ANR qu'elle les vend.

**Réponses tolérées** : somme des flux actualisés de 23,18, VGE de 130,23 et VCP de 81,73 si les flux actualisés ne sont pas arrondis un à un ; bêta de 0,7500 ; présentation des flux à partir de l'EBITDA ; valeur par action de 13,62 € calculée en M€ par million d'actions.

**Erreurs fréquentes**
- Actualiser les flux au coût des fonds propres (7,75 %) au lieu du CMPC, ou appliquer le MEDAF au bêta désendetté (coût des fonds propres de 6,50 %) (`JUR-E01`, `JUR-E02`).
- Réendetter le bêta avec D / (CP + D) = 0,40 au lieu de D / CP = 0,6667 (bêta de 0,65).
- Calculer l'impôt sur l'EBITDA, ou déduire les intérêts des emprunts des flux (`JUR-E01`).
- Oublier les dépôts de garantie dans le passage de la VGE à la VCP, ou actualiser la valeur terminale sur six ans.
- `JUR-T07` — business plan non présenté en tableau.

**Références** : F03 § 2.1 (FTD = résultat d'exploitation × (1 − t) + dotations − variation du BFR − investissements) et § 2.2 (valeur terminale, VGE, VCP) [V guide p. 64 ; corrigé 2023 ; S] ; F02 § 3 (formule de Hamada avec IS, donnée par l'énoncé) et § 5 (CMPC) [V sujet 2025 annexe 1 ; S] ; F10 Sharpe (1964) pour le MEDAF, Gordon et Shapiro (1956) pour la valeur terminale [V programme 3.1 et 5.2] ; F11 pour le taux sans risque et la prime de marché, posés comme hypothèses d'énoncé.

---

### 2.4 Décote médiane des foncières cotées, comparaison des valeurs et fourchette (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Décotes des sept foncières ; décote médiane **25 %** ; valeur des capitaux propres 69,00 × 0,75 = **51,75 M€** | 0,5 |
| 2.4-02 | Pertinence de l'échantillon : ce que mesure la décote d'une foncière cotée, taille, liquidité, rendement des loyers d'OUVRANDE Patrimoine en 2026 (9,60 / 130,00 = 7,38 %) comparé à celui de l'échantillon (médiane 6,40 %) | 0,5 |
| 2.4-03 | Comparaison des trois valeurs (51,75 ; 69,00 ; 81,72) et fourchette argumentée | 0,5 |

| Foncière | Capitalisation / ANR | Décote | Rendement des loyers |
|---|---:|---:|---:|
| A | 540 / 720 = 0,75 | 25 % | 6,4 % |
| B | 1 020 / 1 200 = 0,85 | 15 % | 6,0 % |
| C | 330 / 500 = 0,66 | 34 % | 7,6 % |
| D | 2 340 / 3 000 = 0,78 | 22 % | 6,2 % |
| E | 288 / 400 = 0,72 | 28 % | 7,0 % |
| F | 1 610 / 2 300 = 0,70 | 30 % | 7,3 % |
| G | 176 / 200 = 0,88 | 12 % | 5,8 % |

- **Décotes classées** : 12 %, 15 %, 22 %, **25 %**, 28 %, 30 %, 34 % ; la médiane de sept valeurs est la quatrième : **25 %**. La médiane écarte l'effet des valeurs extrêmes (12 % et 34 %) ; la moyenne serait de 23,71 %.
- **Valeur des capitaux propres** : 69,00 × (1 − 25 %) = **51,75 M€**.

**Pertinence de l'échantillon (0,5 pt).**
- **Ce que mesure la décote** : le cours de bourse est le prix d'une action isolée, minoritaire, d'une société cotée ; il traduit l'opinion du marché sur les taux, sur l'avenir du commerce physique et sur les frais de structure de chaque foncière. Une décote de 25 % sur un ANR ne signifie pas que les murs valent 25 % de moins ; elle mesure ce qu'un actionnaire minoritaire accepte de payer pour un portefeuille qu'il ne contrôle pas.
- **Taille et liquidité** : les foncières de l'échantillon ont des patrimoines de 200 à 3 000 M€ d'ANR et des actions qui se vendent chaque jour ; OUVRANDE Patrimoine (69,00 M€) est plus petite et non cotée, ce qui justifierait une décote plus forte pour un minoritaire. À l'inverse, l'investisseur entre par une négociation, avec des droits (sièges, accord sur les ventes et les emprunts), qu'aucun actionnaire en bourse n'obtient.
- **Rendement des loyers** : OUVRANDE Patrimoine rapporte 9,60 / 130,00 = **7,38 %** de sa valeur hors droits, plus que la médiane de l'échantillon (**6,40 %**) : ses murs, des magasins isolés de villes moyennes loués à des commerçants indépendants, sont estimés plus prudemment par euro de loyer. Les foncières les plus proches par le rendement et le patrimoine (C, E et F, de 7,0 % à 7,6 %) ont des décotes de 28 % à 34 % (médiane 30 %, soit 48,30 M€) : l'investisseur pourrait s'en servir pour demander une décote plus forte. La coopérative peut répondre que le risque de ces murs est déjà compté dans leur valeur vénale, établie à un rendement élevé : appliquer en plus la décote de foncières comparables par le rendement compterait deux fois le même risque.

**Comparaison et fourchette (0,5 pt).**

| Méthode | VCP d'OUVRANDE Patrimoine (M€) | Ce qu'elle mesure |
|---|---:|---|
| ANR diminué de la décote médiane | 51,75 | prix d'une participation minoritaire et liquide dans une foncière cotée |
| ANR | 69,00 | valeur des murs vendus, après dettes et impôt |
| Flux actualisés | 81,72 | valeur des loyers pour un actionnaire qui garde les murs |

- Les trois valeurs ne mesurent pas la même chose : l'ANR suppose la vente des murs et déduit l'impôt sur la plus-value ; les flux supposent leur conservation ; la décote donne le prix d'un minoritaire en bourse.
- **Fourchette proposée** : pour 100 % des capitaux propres, entre **69,00 et 81,72 M€** : la coopérative, qui garde les murs, ne devrait pas raisonner en dessous de l'ANR. Pour la participation minoritaire que vise l'investisseur, entre **51,75 et 69,00 M€** pour 100 % : une décote se justifie, l'investisseur n'achetant ni le contrôle ni une action cotée. Un prix proche du milieu de cette seconde fourchette (environ 60 M€) serait une base de négociation défendable pour l'investisseur ; la coopérative a intérêt à rester près de l'ANR.

**Réponses tolérées** : décote moyenne (23,71 %) si le candidat dit pourquoi il préfère la moyenne ; médiane calculée sur un sous-échantillon argumenté (C, E, F : 30 %, 48,30 M€) ; fourchette différente si elle distingue la valeur de 100 % des actions et celle d'une participation minoritaire.

**Erreurs fréquentes**
- Confondre le rapport capitalisation / ANR (0,75) et la décote (25 %), d'où une valeur de 69,00 × 0,25 = 17,25 M€ ; appliquer la décote à la VGE ou à la valeur hors droits des murs.
- Prendre la quatrième valeur de la liste non triée.
- `JUR-E03` — trois méthodes juxtaposées sans fourchette argumentée.

**Références** : F03 § 3 (multiples, médiane ou moyenne de l'échantillon, décote) et § 8 (réconciliation des méthodes, fourchette) [V guide p. 65 ; sujet 2024 ; S] ; programme 3.2.b « constituer ou exploiter un échantillon (secteur, taille, modèle économique, stade de développement) ; multiple moyen ou médian ; fourchette de valeur » [V guide p. 65].

---

### 2.5 Entrée de l'investisseur : prix, actions nouvelles, répartition, valeur pour les associés, contrôle et loyers (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Prix 11,50 × 0,90 = **10,35 €** ; actions nouvelles 6 000 000 × 40 / 60 = **4 000 000** ; montant levé **41,40 M€** ; répartition **60 % / 40 %** sur 10 000 000 actions | 0,5 |
| 2.5-02 | Valeur de la participation d'OUVRANDE après l'opération : **66,24** (ANR, − 2,76), **73,87** (flux, − 7,85), **55,89** (décote, + 4,14) | 0,5 |
| 2.5-03 | Le prix préserve-t-il la valeur pour les associés ? Conclusion argumentée | 0,5 |
| 2.5-04 | Contrôle et loyers : majorité gardée mais droits d'accord de l'investisseur ; loyers indexés et portés au marché aux renouvellements ; dividende et sortie | 0,5 |

**Calculs (1 pt).**
- **Prix par action** : 11,50 × (1 − 10 %) = **10,35 €**. La valeur des 6 000 000 actions existantes à ce prix est de 62,10 M€.
- **Actions nouvelles** : pour détenir 40 % après l'augmentation de capital, l'investisseur reçoit n actions telles que n / (6 000 000 + n) = 40 %, soit n = 6 000 000 × 40 / 60 = **4 000 000 actions** (nombre entier, l'arrondi à l'unité inférieure ne change rien).
- **Montant levé** : 4 000 000 × 10,35 = **41,40 M€**, qui couvre les 40,00 M€ de besoins.
- **Répartition après l'opération** : 10 000 000 actions ; OUVRANDE 6 000 000, soit **60 %** ; l'investisseur 4 000 000, soit **40 %**.
- **Valeur de la participation d'OUVRANDE** (60 % de la valeur avant l'opération augmentée de 41,40 M€) :

| Référence | Valeur avant (M€) | Valeur après (M€) | 60 % pour OUVRANDE (M€) | Écart pour OUVRANDE (M€) |
|---|---:|---:|---:|---:|
| ANR | 69,00 | 110,40 | 66,24 | − 2,76 |
| Flux actualisés | 81,72 | 123,12 | 73,87 | − 7,85 |
| ANR diminué de la décote médiane | 51,75 | 93,15 | 55,89 | + 4,14 |

À l'ANR, l'ANR par action passe de 11,50 € à 110,40 / 10 000 000 = **11,04 €** ; la perte d'OUVRANDE, 2,76 M€, est exactement le gain de l'investisseur (40 % × 110,40 = 44,16 M€ pour 41,40 M€ payés), soit 40 % × 10 % × 69,00.

**Le prix préserve-t-il la valeur ? (0,5 pt)**
- **Non, au regard de la valeur des murs** : l'investisseur achète ses actions 10,35 €, moins que l'ANR (11,50 €) et que la valeur par les flux (13,62 €). Toute émission à un prix inférieur à la valeur des actions transfère de la valeur des anciens actionnaires vers le nouveau : de 2,76 M€ (4 % de l'ANR) à 7,85 M€ (près de 10 % de la valeur par les flux). La crainte des administrateurs (« vendre une part de nos murs moins cher que ce qu'ils valent ») est fondée.
- **Oui, au regard du prix de marché d'une participation minoritaire** : à la décote médiane de l'échantillon, la participation d'OUVRANDE gagne 4,14 M€ ; la décote négociée (10 %) est bien inférieure à celle des foncières cotées (25 %).
- **Le prix d'un financement** : le transfert de 2,76 M€ est le prix payé pour lever 41,40 M€ de fonds propres sans dette nouvelle et pour faire entrer un partenaire de long terme. La coopérative peut négocier une décote plus faible en rappelant que l'investisseur, qui achète des actions, ne paie pas les 7,80 M€ de droits de mutation qu'il supporterait en achetant les murs, et que le risque des bâtiments est déjà compté dans leur valeur vénale (rendement de 7,38 %).

**Contrôle et loyers (0,5 pt).**
- **Contrôle** : avec 60 % des actions, et une voix par action, OUVRANDE garde la majorité à l'assemblée et trois sièges sur cinq au conseil de la filiale. Mais la vente d'un bâtiment, tout nouvel emprunt et tout changement de la règle des loyers exigeraient l'accord de l'investisseur : sur ces décisions, la majorité ne suffit plus. Le souhait de garder le contrôle n'est respecté que pour la gestion courante.
- **Loyers** : le souhait de garder le droit de fixer les loyers des associés n'est pas respecté. Les loyers évolueraient selon l'indice des baux et seraient portés au loyer de marché aux renouvellements s'il est plus élevé : la coopérative ne pourrait plus les baisser pour aider un associé en difficulté, et les associés locataires des petites villes, aujourd'hui « un peu en dessous du marché », paieraient plus. C'est la crainte des administrateurs.
- **Dividende et sortie** : la distribution d'au moins 85 % du résultat fait remonter 40 % des loyers nets hors du groupe chaque année ; la sortie après dix ans, avec une priorité de rachat à l'ANR, pourrait obliger la coopérative à trouver des fonds pour racheter 40 % des murs, ou à accepter un nouvel actionnaire.
- **Recommandation** : négocier une décote plus faible (5 % ou moins), une règle de loyers qui garde une marge de décision à la coopérative (loyer de marché plafonné, ou fixé par le conseil dans une fourchette), et un droit d'accord limité aux ventes importantes.

**Réponses tolérées** : effet mesuré par action (ANR par action de 11,50 € avant et 11,04 € après) plutôt qu'en M€ ; conclusion favorable au prix si elle s'appuie sur la décote de l'échantillon et sur le coût d'un autre financement (question 2.6), à condition de chiffrer le transfert de valeur à l'ANR.

**Erreurs fréquentes**
- Calculer les actions nouvelles comme 40 % des actions existantes (2 400 000), ce qui ne donne que 28,57 % du capital après l'opération.
- Calculer le prix avec la décote médiane de l'échantillon au lieu de la décote négociée.
- Conclure que l'opération est neutre parce que le montant levé reste dans le groupe, sans voir qu'il entre pour 40 % dans le patrimoine de l'investisseur.
- `JUR-D02` — contrôle analysé par le seul pourcentage du capital, sans les droits d'accord de l'investisseur.

**Références** : programme 4.2.a « opérations sur le nombre d'actions : augmentation […] de capital », « objectifs : structure financière […], gestion de la dilution » [V guide p. 68] ; F05 § 4 (augmentation de capital, prix d'émission, effet sur la valeur des anciens actionnaires) [V guide p. 68 ; S] ; F10 Jensen et Meckling (1976) pour les droits de l'investisseur minoritaire [V programme 2.1].

---

### 2.6 Cession-bail ou emprunt hypothécaire : coûts actuariels, structure financière, ratio des banques, recommandation (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Emprunt hypothécaire : flux après impôt **39,40** à la date 0, **− 1,26** par an, **− 41,26** en année 12 ; coût après impôt par interpolation **3,31 %** (taux exact 3,30 %) | 0,75 |
| 2.6-02 | Cession-bail : 130,00 − 12,50 = **117,50** à la date 0 ; **− 6,60** par an (8,00 × 0,75 + 2,40 × 0,25) ; **− 106,60** en année 12 ; coût après impôt par interpolation **4,67 %** (taux exact 4,66 %) | 0,75 |
| 2.6-03 | Comparaison des coûts, y compris celui des fonds propres apportés par l'investisseur, et des éléments non chiffrés (propriété des murs, plus-values, contrôle des loyers) | 0,5 |
| 2.6-04 | Effets : ouverture du capital DFN **62,60**, ratio **1,74** ; cession-bail DFN **− 13,50**, EBITDA **28,00**, ratio **− 0,48** ; emprunt DFN **104,00**, ratio **2,89** > 2,50 ; capitaux propres 223,40 / 219,50 / 182,00 (rapport DFN / capitaux propres accepté en complément, non exigé) | 0,5 |
| 2.6-05 | Lecture des effets : seuil des banques, engagements de loyers, déterminants de la structure financière (théorie du compromis, financement hiérarchique) | 0,5 |
| 2.6-06 | Recommandation argumentée au conseil | 0,5 |

**Emprunt hypothécaire (0,75 pt).**
- Date 0 : 40,00 − 0,80 de frais + 0,80 × 25 % d'économie d'impôt = **39,40 M€**.
- Années 1 à 12 : intérêts 40,00 × 4,20 % = 1,68, soit **1,26 M€** après impôt ; en année 12, s'y ajoute le remboursement : **41,26 M€**.
- Coût après impôt t tel que 39,40 = 1,26 × [1 − (1 + t)^−12] / t + 40,00 × (1 + t)^−12. À 3,00 %, la valeur actuelle des décaissements vaut 40,60 (écart − 1,20) ; à 3,50 %, 38,65 (écart + 0,75) ; par interpolation linéaire, **t ≈ 3 + 0,5 × 1,20 / 1,95 = 3,31 %** (taux exact : 3,30 %). Le taux de 4,20 % ne coûte que 3,15 % après impôt ; les frais ajoutent environ 0,15 point. Avant impôt, le coût est de 4,42 %.

**Cession-bail (0,75 pt).**
- Date 0 : prix de 130,00 M€ moins l'impôt sur la plus-value, 25 % × (130,00 − 80,00) = 12,50, soit **117,50 M€**.
- Années 1 à 12 : loyer après impôt 8,00 × 75 % = 6,00, plus l'économie d'impôt perdue sur les dotations, 2,40 × 25 % = 0,60, soit **6,60 M€** par an ; en année 12, s'y ajoute le rachat : **106,60 M€**.
- Coût après impôt t tel que 117,50 = 6,60 × [1 − (1 + t)^−12] / t + 100,00 × (1 + t)^−12. À 4,50 %, la valeur actuelle des décaissements vaut 119,15 (écart − 1,65) ; à 5,00 %, 114,18 (écart + 3,32) ; par interpolation linéaire, **t ≈ 4,5 + 0,5 × 1,65 / 4,97 = 4,67 %** (taux exact : 4,66 %).

**Comparaison des coûts (0,5 pt).**
- **L'emprunt hypothécaire est le moins cher** (3,31 % après impôt) ; la cession-bail coûte 1,36 point de plus (4,67 %). L'offre de cession-bail est d'ailleurs généreuse pour la coopérative : l'acheteur, qui paierait aussi les 7,80 M€ de droits, n'obtiendrait qu'environ 4 % avant impôt sur sa mise, moins qu'une foncière n'exige (CMPC de 5,97 %) ; une offre plus réaliste (loyer plus élevé ou rachat plus cher) rendrait la cession-bail plus coûteuse encore et renforcerait la conclusion.
- **L'ouverture du capital n'a pas de taux d'intérêt, mais elle n'est pas gratuite** : l'investisseur attend la rentabilité des fonds propres d'une foncière, de l'ordre de 7,75 % (question 2.3), sous forme de dividendes (au moins 85 % du résultat) et de plus-values sur 40 % des murs ; s'y ajoute le transfert de valeur à l'entrée (2,76 M€ à l'ANR, question 2.5). C'est la ressource la plus chère, mais elle ne s'ajoute pas à la dette.
- **Éléments non chiffrés** : la cession-bail fait perdre la propriété des murs pendant douze ans ; les plus-values de cette période reviennent à l'acheteur, et le rachat à 100,00 M€ suppose que la coopérative trouve alors cette somme. Elle laisse à OUVRANDE le droit de fixer les loyers des associés, puisqu'elle reste locataire principale, mais avec une marge très mince : 9,60 de loyers encaissés en 2026, moins 8,00 de loyer et 0,90 de charges, soit environ 0,70 M€. L'emprunt laisse les murs et les loyers à la coopérative, mais hypothèque 20 bâtiments.

**Effets sur la structure financière et le ratio des banques (0,5 pt).**

| M€ | Avant | Ouverture du capital | Cession-bail | Emprunt hypothécaire |
|---|---:|---:|---:|---:|
| Dette financière nette | 64,00 | 64,00 + 40,00 − 41,40 = **62,60** | 64,00 + 40,00 − 117,50 = **− 13,50** | 64,00 + 40,00 = **104,00** |
| EBITDA | 36,00 | **36,00** | 36,00 − 8,00 = **28,00** | **36,00** |
| Capitaux propres consolidés | 182,00 | 182,00 + 41,40 = **223,40** | 182,00 + 37,50 = **219,50** | **182,00** |
| DFN / EBITDA (seuil : 2,50) | 1,78 | **1,74** | **− 0,48** | **2,89** |
| DFN / capitaux propres | 0,35 | 0,28 | − 0,06 | 0,57 |

**Lecture (0,5 pt).**
- **Seuil des banques** : avant l'opération, le groupe peut encore emprunter 2,50 × 36,00 − 64,00 = 26,00 M€. L'emprunt hypothécaire de 40,00 M€ porte le ratio à **2,89** : il dépasse le seuil de 14,00 M€ et n'est pas possible seul. L'ouverture du capital laisse le ratio à **1,74**, presque inchangé ; la cession-bail fait apparaître une trésorerie nette de 13,50 M€.
- **Engagements de loyers** : la cession-bail améliore le ratio des banques parce que les loyers restant dus (8,00 × 12 = 96,00 M€) ne sont pas comptés dans la dette ; c'est pourtant un engagement fixe, comme une dette, qui réduit l'EBITDA de 8,00 M€ par an. Un prêteur qui les compterait verrait une situation bien moins favorable. Elle lève aussi bien plus que le besoin (117,50 M€ pour 40,00 M€).
- **Déterminants** : selon la théorie du compromis (Myers, 1977), la dette est avantageuse par l'économie d'impôt sur les intérêts (le coût de 4,20 % tombe à 3,15 %), tant que le risque de difficultés financières reste limité ; ici, ce risque prend la forme concrète du seuil des banques, que l'emprunt dépasserait. Selon le financement hiérarchique (Myers et Majluf, 1984), les fonds propres externes viennent en dernier, parce que l'investisseur, moins informé, demande une décote ; mais l'asymétrie d'information est faible sur des murs estimés par un cabinet et loués par baux : c'est pourquoi la décote négociée (10 %) reste inférieure à celle des foncières cotées.

**Recommandation (0,5 pt).**
- **Écarter l'emprunt hypothécaire seul** : moins cher, il ferait dépasser le seuil des banques ; il ne pourrait financer qu'une partie du besoin (26,00 M€ au plus).
- **Écarter la cession-bail** : plus chère que l'emprunt, surdimensionnée, elle fait perdre la propriété et les plus-values des murs pendant douze ans et laisse à la coopérative un loyer fixe qui absorbe presque tous les loyers des associés.
- **Retenir l'ouverture du capital de la foncière**, qui finance le besoin sans dette nouvelle, garde 60 % des murs et la majorité, et respecte le ratio des banques ; à condition de négocier le prix (décote plus faible, question 2.5) et la règle des loyers. **Variante** défendable : un emprunt de 20,00 à 26,00 M€, compatible avec le seuil, et une ouverture du capital plus petite (environ 20 % à 25 %), qui réduit la part des murs et des loyers cédée à l'investisseur.

**Réponses tolérées** : taux exacts de 3,30 % et 4,66 % (calculatrice ou essais plus fins) ; coût de l'emprunt calculé sans l'économie d'impôt sur les frais (3,36 %) si le candidat le signale ; recommandation de la variante mixte, ou de la cession-bail si le candidat argumente sur le ratio et chiffre la perte des murs et la marge locative restante.

**Erreurs fréquentes**
- Oublier, dans la cession-bail, l'impôt sur la plus-value ou l'économie d'impôt perdue sur les dotations, ou déduire le prix de rachat avant la douzième année.
- Calculer le coût de l'emprunt avant impôt seulement, ou omettre les frais.
- Conclure sur le seul coût, sans le seuil des banques ni la propriété des murs (`JUR-T13`).
- `JUR-T04` — taux actuariel non encadré par deux taux et interpolé ; `JUR-M01` — théories du financement non mobilisées.

**Références** : F01 § 4 (taux actuariel encadré par interpolation linéaire) [V 00_LISEZMOI ; S] ; programme 7.2.a « comparaison de plusieurs solutions de financement par leur coût (taux actuariel, coût net d'IS, frais) » et 7.2.b « effets sur les équilibres financiers : levier, liquidité, autonomie financière, capacité de remboursement » [V guide p. 81-82] ; F10 Myers (1977), Myers et Majluf (1984) [V programme 7.2].
