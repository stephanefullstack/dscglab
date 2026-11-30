# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 87 — Dossier 3 (16 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital, F06 marchés et finance comportementale, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026) ; fiche commune Sapin II, LCB-FT et MiCA, § 3.5 (financement participatif, règlement (UE) 2020/1503). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (VAN et TRI du terminal, VAN à 11 % et 12 %, VAN quasi nulle à 250 kt ; flux et coûts actuariels avant et après IS du prêt et des obligations sur chaque plateforme ; dette financière nette sur EBITDA et sur capitaux propres avant et pro forma ; barème, liste noire, hors-programme ; compte d'exploitation, valeur résiduelle, sensibilité au tonnage, frais des plateformes, marges sous la clause, profils de remboursement, rentabilité espérée et risque de l'obligation, exposition de l'agriculteur vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un EBITDA du terminal erroné à la question 3.1, repris dans l'EBITDA pro forma de la question 3.2, ou une rentabilité espérée erronée à la question 3.4, reprise dans le supplément espéré de la question 3.5).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Flux du terminal, VAN, TRI, perte de VAN par millier de tonnes, tonnage qui annule la VAN | `7.1.a` Évaluer et classer des projets en milieu certain ; `7.1.b` Évaluer et classer des projets en milieu incertain (analyse de sensibilité) | 3 |
| 3.2 Coûts actuariels après impôt du prêt et des obligations, endettement du groupe avant et pro forma, comparaison des montages, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants | 3,5 |
| 3.3 Frais et comparaison des deux plateformes, rôle des nouveaux acteurs et du numérique, émission comparée à un prêt bancaire et à une émission sur un marché | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs ; `5.1.a` Appréhender le rôle des sources de financement (direct, intermédié) ; `7.2.c` Analyser les nouveaux outils de financement | 4,5 |
| 3.4 Rentabilité espérée et écart-type de l'obligation, perte espérée, coupon d'indifférence, probabilité de défaut en cinq ans, prime exigée | `5.2.b` Calculer la rentabilité espérée d'un titre financier ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée | 3 |
| 3.5 Exposition de l'agriculteur, concentration sur son principal acheteur, risque spécifique et risque de marché, limite de souscription | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `7.2.c` Analyser les nouveaux outils de financement | 2 |
| **Total** | | **16** |

Répartition par sous-partie : 7.1 : 3 points (7.1.a 2, 7.1.b 1) ; 7.2 : 5 points (7.2.a 2,5, 7.2.b 1, 7.2.c 1,5) ; 5.4 : 3 points (5.4.a 2, 5.4.b 1) ; 5.2 : 3 points (5.2.a 1, 5.2.b 2) ; 5.1 : 1 point (5.1.a) ; 5.3 : 1 point (5.3.a). Part du calcul : environ 8 points (3.1-01 à 3.1-04, 3.2-01 à 3.2-03, 3.2-05, 3.2-06, 3.3-01, 3.4-01 à 3.4-04, 3.5-01). Part de l'analyse : environ 8 points. Les questions 3.3 à 3.5 se traitent sans les résultats des questions 3.1 et 3.2 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 3.1 Flux du terminal, VAN, TRI et point mort en tonnage (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Économie nette 11,50 − 2,50 = **9,00 € par tonne** ; EBITDA 300 × 9,00 − 900 = **1 800 k€** ; amortissements 5 600 / 20 + 4 000 / 10 = **680 k€** ; résultat d'exploitation **1 120 k€** ; impôt 280 k€ ; flux net d'une campagne courante 1 120 − 280 + 680 = **1 520 k€** | 0,5 |
| 3.1-02 | Date 0 : − (9 600 + BFR 600) = **− 10 200 k€** ; campagnes 1 à 9 : **1 520 k€** ; valeur résiduelle nette 4 000 − 25 % × (4 000 − 2 800) = **3 700 k€** ; campagne 10 : 1 520 + 600 + 3 700 = **5 820 k€** | 0,5 |
| 3.1-03 | VAN à 7,50 % = 12 520 − 10 200 = **2 320 k€** (1 520 × 6,8641 + 4 300 × 1,075^−10) ; TRI **11,53 %** (VAN de 266 k€ à 11 % et de − 227 k€ à 12 % ; interpolation 11,54 %) | 0,5 |
| 3.1-04 | Perte de VAN par millier de tonnes en moins chaque campagne : 9,00 × 0,75 × 6,8641 = **46,33 k€** ; tonnage qui annule la VAN : 300 − 2 319,74 / 46,33 = **249,93 kt**, soit 50,07 kt (16,69 %) sous la prévision | 0,5 |
| 3.1-05 | Conclusion : terminal créateur de valeur pour le groupe (VAN positive, TRI supérieur de 4 points au CMPC) ; le taux est un CMPC parce que les flux sont des flux d'exploitation avant financement ; 17 % de la valeur actuelle vient de la fin de la 10e campagne (BFR et valeur résiduelle) | 0,5 |
| 3.1-06 | Sensibilité : la marge de sécurité est d'un sixième du tonnage ; une baisse de 10 % (30 kt) ramène la VAN à 930 k€ ; levier opérationnel des 900 k€ de charges fixes (EBITDA nul à 100 kt) ; causes d'une baisse (récoltes, ventes à l'export, crues et basses eaux de la Saône) ; leviers (engagement de tonnage de MERVAUDE Collecte, ouverture du terminal à d'autres chargeurs) ; limite : une seule variable à la fois | 0,5 |

**Compte d'exploitation d'une campagne courante (item 3.1-01).**

| k€ | Chaque campagne de 1 à 10 |
|---|---:|
| Économie de transport (300 kt × 11,50 €) | 3 450 |
| Coûts variables du terminal (300 kt × 2,50 €) | − 750 |
| Charges fixes décaissées | − 900 |
| **EBITDA** | **1 800** |
| Amortissements (5 600 / 20 + 4 000 / 10 = 280 + 400) | − 680 |
| **Résultat d'exploitation** | **1 120** |
| Impôt (25 %) | − 280 |
| + amortissements | + 680 |
| **Flux net d'une campagne courante** | **1 520** |

Le terminal ne vend rien au-dehors : pour le groupe, son « chiffre d'affaires » est le coût des camions évité. La redevance que MERVAUDE Collecte versera à sa filiale est une recette pour l'une et une charge pour l'autre, sans effet sur les flux du groupe.

**Flux nets de trésorerie (item 3.1-02).** Valeur nette comptable à la fin de la 10e campagne : quai 5 600 − 10 × 280 = 2 800 k€ ; silo amorti en totalité. Plus-value 4 000 − 2 800 = 1 200 k€, impôt 300 k€, valeur résiduelle nette **3 700 k€**. Le BFR de 600 k€, constitué à la date 0, est récupéré à la fin de la 10e campagne.

| k€ | Date 0 | Campagnes 1 à 9 (chacune) | Campagne 10 |
|---|---:|---:|---:|
| Investissement | − 9 600 | | |
| Résultat d'exploitation après impôt | | 840 | 840 |
| + amortissements | | 680 | 680 |
| − BFR / + récupération | − 600 | | + 600 |
| + valeur résiduelle nette | | | + 3 700 |
| **Flux net** | **− 10 200** | **1 520** | **5 820** |

Flux actualisés à 7,50 % (k€) : 1 414 ; 1 315 ; 1 224 ; 1 138 ; 1 059 ; 985 ; 916 ; 852 ; 793 ; 2 824.

**VAN et TRI (item 3.1-03).**
- Facteur d'annuité sur dix campagnes à 7,50 % : (1 − 1,075^−10) / 0,075 = **6,8641** ; 1,075^−10 = 0,4852.
- Valeur actuelle des flux des campagnes 1 à 10 : 1 520 × 6,8641 + (600 + 3 700) × 0,4852 = 10 433 + 2 086 = **12 520 k€** (12 519,74) ; VAN = 12 519,74 − 10 200 = **2 320 k€**.
- TRI : VAN de 266 k€ à 11 % et de − 227 k€ à 12 % ; interpolation 11 % + 266 / (266 + 227) × 1 % = 11,54 % ; valeur exacte **11,53 %**.

**Point mort en tonnage (item 3.1-04).** Chaque millier de tonnes expédiées en moins chaque campagne réduit l'économie nette de 9,00 k€, le flux de 9,00 × 0,75 = 6,75 k€ (l'impôt économisé compense un quart de la perte), et la VAN de 6,75 × 6,8641 = **46,33 k€**. L'investissement, les charges fixes, le BFR et la valeur résiduelle ne dépendent pas du tonnage : la VAN est une fonction linéaire du tonnage, nulle pour 300 − 2 319,74 / 46,33 = **249,93 kt**. Contrôle : à 250 kt, le flux courant vaut (250 × 9,00 − 900 − 680) × 0,75 + 680 = 1 182,50 k€ et la VAN 3 k€, pratiquement nulle.

**Conclusion (items 3.1-05 et 3.1-06).** Au CMPC du projet de 7,50 %, le terminal crée de la valeur : VAN de 2 320 k€, TRI de 11,53 %, soit 4 points au-dessus du taux exigé. Le taux est un CMPC, et non un coût des fonds propres ou le taux d'un emprunt, parce que les flux sont des flux d'exploitation avant financement : ils rémunèrent ensemble les actionnaires et les prêteurs, et le financement est étudié à la question 3.2. Ce CMPC, propre au projet, intègre le risque du tonnage et de la navigabilité. La valeur repose peu sur la fin de la période : 2 086 k€ sur 12 520 k€ (17 %) viennent du BFR et de la valeur résiduelle.

Le résultat est sensible au tonnage. La VAN s'annule à 249,93 kt, soit 50 kt sous la prévision : une baisse durable d'un sixième du tonnage suffit à détruire la valeur. Une baisse de 10 % (30 kt) ramène déjà la VAN à 2 320 − 30 × 46,33 = 930 k€. La sensibilité vient du levier opérationnel : les 900 k€ de charges fixes sont dus quel que soit le tonnage, et l'EBITDA serait nul à 100 kt. Le tonnage dépend de facteurs que le groupe ne maîtrise pas : l'importance des récoltes, la part des grains vendus à l'export vers Fos-sur-Mer, et la navigabilité de la Saône (crues, basses eaux). Leviers : un engagement de MERVAUDE Collecte d'y faire passer un tonnage minimal, l'ouverture du terminal à d'autres expéditeurs de la région, des contrats de transport fluvial pluriannuels. Limite de l'analyse : elle ne fait varier qu'un paramètre à la fois ; l'économie par tonne (prix du gazole, coût de la barge) mériterait la même analyse.

**Réponses tolérées** : TRI de 11,53 % à 11,54 % selon l'interpolation ; VAN de 2 319 à 2 320 k€ ; tonnage de VAN nulle de 249,9 à 250,0 kt, ou calculé en cherchant le tonnage pour lequel le flux courant donne une VAN nulle ; perte de VAN par millier de tonnes présentée par tonne (46,33 €) ; indice de profitabilité (12 520 / 10 200 = 1,23) en plus, non exigé.

**Erreurs fréquentes**
- Retrancher le BFR chaque année ou oublier de le récupérer à la fin de la 10e campagne (`JUR-E01`).
- Compter la redevance facturée à MERVAUDE Collecte comme une recette du groupe, en plus de l'économie de transport.
- Oublier l'impôt sur la plus-value de cession du terminal, ou calculer la plus-value sur le coût d'origine.
- Déduire des flux les intérêts du prêt ou les coupons des obligations, alors que le financement est apprécié à part ; actualiser au taux du prêt ou au coût des fonds propres (`JUR-T04`, `JUR-T14`).
- Calculer le point mort sur l'EBITDA (100 kt) au lieu de la VAN : ce tonnage couvre les charges fixes mais pas l'investissement.

**Références** : F01 § 4 (VAN, TRI, construction des flux) et § 8 (arrondis) [S] ; programme 7.1.a et 7.1.b, guide p. 80-81 (critères en milieu certain, analyses de sensibilité ; flux ou éléments permettant de les construire, taux d'actualisation fournis) [V] ; F02 § 5 (CMPC, taux d'actualisation de flux d'exploitation) [S].

---

### 3.2 Coût des financements, endettement du groupe et choix du montage (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Tableau d'amortissement du prêt de 9 600 k€ : amortissement **1 200 k€** par an ; intérêts 422,40 ; 369,60 ; … ; 52,80 k€ ; annuités **1 622,40** ; 1 569,60 ; … ; **1 252,80 k€** ; frais de dossier **72 k€** | 0,5 |
| 3.2-02 | Flux après impôt du prêt : + 9 600 − 72 × 0,75 = **+ 9 546** ; − (1 200 + intérêts × 0,75) : − 1 516,80 … − 1 239,60 ; coût actuariel après impôt **3,44 %** (avant impôt 4,59 %) | 0,5 |
| 3.2-03 | Obligations sur ÉPILLANE : commission 250 k€, frais annuels 10 k€ ; flux après impôt + 5 000 − 250 × 0,75 = **+ 4 812,50** ; − (300 + 10) × 0,75 = **− 232,50** chaque année ; **− 5 232,50** la 5e année ; coût après impôt **5,53 %** (avant impôt 7,43 %) | 0,5 |
| 3.2-04 | Comparaison des coûts : obligations plus chères de **2,09 points** après impôt (environ 105 k€ par an sur 5 000 k€) ; causes : risque supporté par des particuliers sans garantie de la mère, petit montant, frais de la plateforme (1,43 point du coût avant impôt) ; le prêt profite de la garantie de MERVAUDE SA | 0,5 |
| 3.2-05 | Dette financière nette sur EBITDA : 96,00 / 31,50 = **3,05** avant ; (96,00 + 10,20) / (31,50 + 1,80) = 106,20 / 33,30 = **3,19** pro forma ; marge sous la clause : 3,50 × 31,50 − 96,00 = **14,25 M€** avant, 3,50 × 33,30 − 106,20 = **10,35 M€** après ; dette financière nette / capitaux propres : **57,14 %** avant, **63,21 %** pro forma ; **identiques dans les deux montages** | 0,5 |
| 3.2-06 | Profil : montage 1, 1 200 k€ de capital par an pendant huit ans ; montage 2, 575 k€ par an et **5 000 k€** in fine, soit **5 575 k€** à la 5e campagne contre 1 520 k€ de flux annuel du terminal (7 600 k€ cumulés sur cinq campagnes) : refinancement ou trésorerie du groupe à prévoir ; le montage 2 réduit la dépendance envers la banque (4 600 k€ au lieu de 9 600 k€) et diversifie les prêteurs | 0,5 |
| 3.2-07 | Recommandation argumentée, par exemple le montage 2 sur ÉPILLANE : surcoût modéré au regard de la VAN, aucun effet sur le ratio surveillé, prêteurs diversifiés, lien avec les agriculteurs ; à condition de préparer le refinancement partiel du remboursement de 2033 et de limiter les souscriptions de chaque agriculteur (question 3.5) ; le montage 1, moins cher et plus simple, est aussi défendable | 0,5 |

**Prêt de la Banque CHAUDRAVEL, montage 1 (items 3.2-01 et 3.2-02).** Le coût en taux ne dépend pas du montant : il est le même pour les 4 600 k€ du montage 2.

| k€ | Date 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Capital dû au début de l'année | | 9 600 | 8 400 | 7 200 | 6 000 | 4 800 | 3 600 | 2 400 | 1 200 |
| Intérêts (4,40 %) | | 422,40 | 369,60 | 316,80 | 264,00 | 211,20 | 158,40 | 105,60 | 52,80 |
| Amortissement | | 1 200 | 1 200 | 1 200 | 1 200 | 1 200 | 1 200 | 1 200 | 1 200 |
| Annuité | | 1 622,40 | 1 569,60 | 1 516,80 | 1 464,00 | 1 411,20 | 1 358,40 | 1 305,60 | 1 252,80 |
| **Flux avant impôt** (montant − frais 72) | **+ 9 528** | − 1 622,40 | − 1 569,60 | − 1 516,80 | − 1 464,00 | − 1 411,20 | − 1 358,40 | − 1 305,60 | − 1 252,80 |
| **Flux après impôt** (frais et intérêts × 0,75) | **+ 9 546** | − 1 516,80 | − 1 477,20 | − 1 437,60 | − 1 398,00 | − 1 358,40 | − 1 318,80 | − 1 279,20 | − 1 239,60 |

Valeur actuelle nette des flux après impôt : − 171,64 k€ à 3 % et + 23,21 k€ à 3,50 % ; interpolation 3 % + 171,64 / 194,85 × 0,50 % = **3,44 %**. Coût avant impôt : **4,59 %** (4,59 % × 0,75 = 3,44 % par l'approximation).

**Obligations sur ÉPILLANE (item 3.2-03).** Commission de succès 5,00 % × 5 000 = 250 k€, déductible à la date 0 ; frais annuels 0,20 % × 5 000 = 10 k€ ; coupon 6,00 % × 5 000 = 300 k€.

| k€ | Date 0 | Années 1 à 4 | Année 5 |
|---|---:|---:|---:|
| Flux avant impôt | + 4 750 | − 310 | − 5 310 |
| Flux après impôt | + 4 812,50 | − 232,50 | − 5 232,50 |

Valeur actuelle nette des flux après impôt : − 6,01 k€ à 5,50 % et + 96,83 k€ à 6 % ; coût après impôt **5,53 %** ; avant impôt **7,43 %** (approximation 7,43 % × 0,75 = 5,57 %, ou 5,58 % sans arrondir le coût avant impôt).

**Comparaison des coûts (item 3.2-04).** Les obligations coûtent 5,53 % après impôt, contre 3,44 % pour le prêt : 2,09 points de plus, soit environ 105 k€ par an sur 5 000 k€. Trois raisons : (1) les souscripteurs supportent seuls le risque de la filiale, sans la garantie de MERVAUDE SA dont bénéficie la banque, et ne peuvent pas diversifier ce risque comme elle (question 3.4) ; (2) un émetteur nouveau et de petite taille paie une prime d'information ; (3) les frais de la plateforme ajoutent 7,43 % − 6,00 % = 1,43 point au coût avant impôt, la commission de 250 k€ pesant sur cinq ans seulement. Le coût des obligations après impôt (5,53 %) reste inférieur au CMPC du projet (7,50 %), qui rémunère aussi les actionnaires : le terminal couvre ce financement.

**Endettement du groupe (item 3.2-05).**

| M€ | Avant le projet | Pro forma (montage 1 ou 2) |
|---|---:|---:|
| Dette financière nette | 96,00 | 96,00 + 10,20 = 106,20 |
| EBITDA | 31,50 | 31,50 + 1,80 = 33,30 |
| **Dette financière nette / EBITDA** (clause : 3,50 au plus) | **3,05** | **3,19** |
| Marge sous la clause (3,50 × EBITDA − dette) | 14,25 | 10,35 |
| Capitaux propres | 168,00 | 168,00 |
| **Dette financière nette / capitaux propres** | **57,14 %** | **63,21 %** |

Les obligations sont une dette, comme le prêt : la filiale étant détenue à 100 %, la dette financière nette consolidée augmente de tout le décaissement du projet (10 200 k€, dont 600 k€ de trésorerie du groupe), quel que soit le montage. Le ratio surveillé par les banques passe de 3,05 à 3,19, sous le seuil de 3,50, mais la marge de manœuvre baisse de 3,90 M€. L'EBITDA pro forma suppose que le tonnage de 300 kt soit atteint : à 249,93 kt, l'EBITDA du terminal tomberait à 1 349 k€.

**Profil, dépendance et recommandation (items 3.2-06 et 3.2-07).**

| Critère | Montage 1 : prêt de 9 600 k€ | Montage 2 : obligations de 5 000 k€ et prêt de 4 600 k€ |
|---|---|---|
| Coût après impôt | 3,44 % sur tout le financement | 3,44 % sur 4 600 k€, 5,53 % sur 5 000 k€ |
| Charge de la 1re année (avant impôt) | 422,40 k€ | 202,40 + 300 + 10 = 512,40 k€ |
| Effet sur le ratio du groupe | 3,19 | 3,19 |
| Remboursements | 1 200 k€ par an pendant huit ans, au rythme des flux du terminal (1 520 k€) | 575 k€ par an et 5 000 k€ in fine en 2033 : 5 575 k€ à la 5e campagne, à refinancer ou à payer par la trésorerie du groupe |
| Dépendance envers les banques | une seule banque, garantie de la mère | dette bancaire divisée par deux ; prêteurs diversifiés |
| Relation avec les agriculteurs | aucune | associés au terminal, mais exposés au risque du groupe (questions 3.4 et 3.5) |
| Mise en œuvre | simple, un contrat | collecte incertaine (seuil de 3 000 k€), communication, suivi de milliers de porteurs |

Le montage 1 est le moins cher et le plus simple, et s'amortit au rythme des flux du terminal. Le montage 2 coûte environ 105 k€ par an de plus après impôt, soit un peu plus de 500 k€ sur cinq ans, à comparer à une VAN de 2 320 k€ ; il ne change pas le ratio surveillé, divise par deux la dette bancaire du terminal et associe les agriculteurs à un projet qui sert leurs propres expéditions. Recommandation du corrigé : le montage 2 sur ÉPILLANE, si le directoire tient à cette relation, à deux conditions : préparer dès l'origine le remboursement de 5 000 k€ en 2033 (sur les cinq premières campagnes, les flux du terminal, 7 600 k€, ne couvrent pas le service de la dette du montage 2, environ 9 600 k€ après impôt avec le prêt, les coupons et le remboursement in fine, contre environ 7 200 k€ pour le montage 1 : il faudra refinancer environ 2 M€ ou les prendre sur la trésorerie du groupe) et limiter les souscriptions de chaque agriculteur. Sinon, le montage 1. Toute recommandation argumentée sur ces critères est acceptée.

**Réponses tolérées** : coûts après impôt par l'approximation annoncée (3,44 % et 5,57 % à 5,58 %) ; coût du prêt calculé sur 4 600 k€ (même taux) ; ratio pro forma calculé en ajoutant seulement les 9 600 k€ financés par dette (105,60 / 33,30 = 3,17), si l'hypothèse est écrite : 0,25 point au plus sur l'item 3.2-05 ; rapport dette sur capitaux propres exprimé en nombre de fois (0,57 et 0,63).

**Erreurs fréquentes**
- Comparer le coupon de 6,00 % au taux de 4,40 % sans les frais ni l'impôt, ou comparer les intérêts totaux des deux financements, dont les durées et les profils diffèrent (`JUR-T04`).
- Calculer les intérêts du prêt sur le capital initial chaque année (`JUR-I01`).
- Traiter les obligations comme des fonds propres qui n'augmenteraient pas l'endettement : seule une émission d'actions sur une plateforme aurait cet effet, au prix d'une ouverture du capital.
- Oublier l'économie d'impôt sur la commission de succès, ou l'étaler sur cinq ans contrairement à la convention.

**Références** : F01 § 3 (tableaux d'amortissement, amortissement constant) [S] ; F02 § 4 (coût de la dette, taux actuariel avant et après IS) [S] ; programme 7.2.a et 7.2.b, guide p. 81-82 (comparaison des financements par leur coût, taux actuariel, coût net d'IS, frais ; effets sur le levier, la liquidité et la capacité de remboursement ; conditions fournies) [V].

---

### 3.3 Les deux plateformes, les nouveaux acteurs et le financement direct (4,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | GLANOR : commission **150 k€**, frais annuels **25 k€**, total **275 k€** (4 850 k€ reçus) ; ÉPILLANE : commission **250 k€**, frais annuels **10 k€**, total **300 k€** (4 750 k€ reçus) ; ÉPILLANE plus chère de 25 k€ et plus concentrée à la date 0 (coûts après impôt de 5,40 % et 5,53 %, non exigés) | 0,5 |
| 3.3-02 | Public et information : GLANOR touche vite un public national nombreux (minimum 50 €), mais ne peut pas réserver l'offre aux agriculteurs, objectif du projet ; ÉPILLANE vise les agriculteurs livreurs, avec une information plus riche (analystes de l'agriculture, réunions dans les silos, rapport semestriel, visites) qui réduit l'asymétrie d'information de souscripteurs non professionnels ; la note automatisée de GLANOR est rapide et peu coûteuse, mais un algorithme fondé sur les comptes note mal un émetteur nouveau, sans historique | 0,5 |
| 3.3-03 | Gouvernance : obligations sans droit de vote, donc aucune dilution de la famille (à la différence d'une levée d'actions sur une plateforme) ; ÉPILLANE regroupe les porteurs derrière un mandataire unique, interlocuteur de l'émetteur en cas d'incident, alors que GLANOR laisse des milliers de porteurs isolés ; collecte en tout ou rien chez GLANOR, seuil de 3 000 k€ complété par la banque chez ÉPILLANE ; aucune liquidité réelle dans les deux cas | 0,5 |
| 3.3-04 | Choix argumenté : ÉPILLANE convient au projet (public visé, information, représentation des porteurs) malgré 25 k€ de frais de plus ; mais plus l'offre vise les agriculteurs, plus elle concentre leur risque (question 3.5) ; GLANOR défendable si le groupe cherche d'abord un financement rapide et moins cher | 0,5 |
| 3.3-05 | Rôle des nouveaux acteurs : prestataires de services de financement participatif agréés (AMF), qui mettent en relation l'émetteur et les investisseurs, sélectionnent et notent les projets, organisent la collecte et le versement des coupons, sans prêter eux-mêmes ni porter le risque ; offres limitées à 5 M€ sur douze mois (règlement (UE) 2020/1503, applicable depuis le 10 novembre 2021) ; ils ouvrent aux PME et aux projets locaux un financement par le public | 0,5 |
| 3.3-06 | Place du numérique : souscription et signature en ligne, vérification d'identité automatisée, notation par un outil d'analyse automatisé des comptes, communication à faible coût vers une communauté ; limites : notation opaque ou fondée sur des données incomplètes, cybersécurité (le groupe a subi un rançongiciel en 2026), biais d'investisseurs non professionnels attirés par un projet proche d'eux | 0,5 |
| 3.3-07 | Différence avec le prêt bancaire : le prêt est un financement intermédié (la banque collecte des dépôts, analyse le risque, le porte, le diversifie, obtient la garantie de la mère, renégocie seule) ; l'émission est un financement direct par les investisseurs, qui portent le risque, la plateforme ne faisant que les mettre en relation avec l'émetteur ; renégociation difficile avec des milliers de porteurs | 0,5 |
| 3.3-08 | Différence avec une émission sur un marché : celle-ci exige au moins 50 M€, un prospectus, une notation et vise des investisseurs institutionnels, avec une négociation sur le marché secondaire et un taux plus bas pour un émetteur connu ; inaccessible pour 5 M€ ; la plateforme comble ce vide pour de petits montants, au prix d'un coût plus élevé et d'une liquidité nulle | 0,5 |
| 3.3-09 | Analyse de l'outil : conditions d'accès (plafond, réussite de la collecte, durée de deux mois), avantages (diversification des prêteurs, communauté, image d'un terminal qui remplace des camions et réduit les émissions du transport), limites (coût, remboursement in fine, risque de réputation si les agriculteurs perdent leur épargne) ; ce n'est pas une obligation verte certifiée | 0,5 |

**Frais des plateformes (item 3.3-01).**

| k€ | GLANOR | ÉPILLANE |
|---|---:|---:|
| Commission de succès (date 0) | 3,00 % × 5 000 = 150 | 5,00 % × 5 000 = 250 |
| Frais annuels | 0,50 % × 5 000 = 25 | 0,20 % × 5 000 = 10 |
| Frais sur cinq ans | 150 + 5 × 25 = **275** | 250 + 5 × 10 = **300** |
| Montant reçu à la date 0 | 4 850 | 4 750 |
| Coût après impôt des obligations (non exigé) | 5,40 % | 5,53 % |

ÉPILLANE coûte 25 k€ de plus sur cinq ans et prélève l'essentiel de ses frais à la date 0 ; l'écart de coût, 0,13 point par an après impôt, est faible au regard des autres critères.

**Comparaison et choix (items 3.3-02 à 3.3-04).**

| Critère | GLANOR | ÉPILLANE |
|---|---|---|
| Coût | 275 k€, moins cher | 300 k€ |
| Public visé | national, 120 000 inscrits, sans priorité ; minimum 50 € | régional, agricole, 9 000 inscrits ; offre réservée quinze jours aux livreurs ; minimum 1 000 € |
| Information des souscripteurs | fiche d'informations clés, note automatisée, rapport annuel | fiche d'informations clés, note d'analystes spécialisés, réunions, rapport semestriel, visite annuelle |
| Gouvernance | porteurs isolés, chacun exerce ses droits | mandataire unique des porteurs |
| Réussite de la collecte | tout ou rien (5 000 k€ en un mois) | dès 3 000 k€ en deux mois, le prêt complète |
| Revente | tableau d'annonces, sans garantie | aucune |

Le projet vise à associer les agriculteurs livreurs. GLANOR, moins chère et plus rapide, placerait les obligations auprès d'un public national : les agriculteurs pourraient n'en détenir qu'une faible part, et la collecte en tout ou rien ferait courir le risque d'un échec public. ÉPILLANE réserve l'offre aux livreurs, les informe mieux, ce qui compte pour des investisseurs non professionnels, et regroupe les porteurs derrière un mandataire : en cas de difficulté, MERVAUDE Terminal Saône négocierait avec un interlocuteur au lieu de milliers de créanciers, et chaque petit porteur serait défendu. Le minimum de 1 000 € et l'offre réservée excluent toutefois les plus petits épargnants, et la proximité de la plateforme avec les agriculteurs concentre leur risque sur le groupe (question 3.5). Dans les deux cas, les obligations ne donnent aucun droit de vote : la famille garde le contrôle, ce qui distingue cette émission d'une levée d'actions sur une plateforme, qui disperserait le capital et poserait la question de la gouvernance des nouveaux associés. Choix du corrigé : ÉPILLANE ; GLANOR est acceptée si le candidat privilégie le coût et la vitesse et l'argumente.

**Nouveaux acteurs et numérique (items 3.3-05 et 3.3-06).** Les plateformes de financement participatif sont des prestataires agréés (par l'AMF en France) au sens du règlement (UE) 2020/1503, applicable depuis le 10 novembre 2021 ; les offres supérieures à 5 M€ sur douze mois sortent de son champ, d'où le montant de 5 000 k€. Elles ne prêtent pas et ne portent pas le risque : elles sélectionnent les projets, les notent, présentent l'offre, recueillent les fonds, versent les coupons et informent les investisseurs. Elles réalisent une désintermédiation partielle : le risque passe de la banque aux épargnants, mais un intermédiaire subsiste, rémunéré par des commissions. Avec les autres fintechs, elles ouvrent aux PME, aux ETI et aux projets locaux un accès direct à l'épargne du public, autrefois réservé aux grandes émissions. Le numérique abaisse le coût de cet accès : souscription et signature en ligne en quelques minutes, vérification d'identité automatisée, notation par des outils d'analyse automatisés des comptes, communication vers une communauté. Il apporte ses propres risques : une note produite par un algorithme peut être opaque ou reposer sur des données incomplètes, la plateforme et l'émetteur sont exposés aux attaques informatiques, comme le groupe l'a été en 2026, et des investisseurs non professionnels peuvent surestimer un projet proche d'eux (biais de familiarité).

**Prêt bancaire et émission sur un marché (items 3.3-07 et 3.3-08).** Le prêt de la Banque CHAUDRAVEL est un financement indirect : la banque collecte des dépôts, analyse elle-même l'emprunteur dans une relation de long terme, porte le risque et le dilue dans un portefeuille de crédits, et obtient la garantie de MERVAUDE SA ; en cas de difficulté, elle renégocie seule. L'émission sur la plateforme est un financement direct : les souscripteurs prêtent eux-mêmes et portent le risque ; la plateforme ne fait que les mettre en relation avec l'émetteur. Une émission d'obligations sur un marché est aussi un financement direct, mais à une autre échelle : au moins 50 M€, un prospectus, une notation, des investisseurs institutionnels, un taux plus bas pour un émetteur connu et la possibilité de revendre les titres sur le marché secondaire. Elle est inaccessible à MERVAUDE Terminal Saône pour 5 M€. La plateforme occupe l'espace entre le prêt bancaire et le marché : des montants faibles, des investisseurs particuliers, une information plus légère, aucune liquidité, un coût plus élevé.

**Analyse de l'outil (item 3.3-09).** Conditions d'accès : un montant plafonné, une collecte à réussir en un à deux mois, une information à produire chaque année ou chaque semestre. Avantages : de nouveaux prêteurs, une moindre dépendance envers les banques, une communauté d'agriculteurs attachés au terminal, une image positive (des barges à la place de camions, donc moins d'émissions du transport). Limites : le coût (2,09 points de plus que le prêt), le remboursement in fine, la gestion de milliers de porteurs, et un risque de réputation fort si des agriculteurs perdaient une partie de leur épargne. Le terminal a une dimension durable, mais l'émission n'est pas une obligation verte : aucun cadre, aucun engagement sur l'usage des fonds ni aucun rapport d'impact n'est prévu.

**Réponses tolérées** : comparaison du coût par la valeur actuelle des frais ou par le coût actuariel ; choix de GLANOR argumenté ; présentation du financement participatif comme une « finance alternative » ou une « désintermédiation » si le rôle de la plateforme est expliqué.

**Erreurs fréquentes**
- Confondre la plateforme et une banque : elle ne prête pas et ne porte pas le risque.
- Présenter l'émission comme une levée d'actions ou de jetons (`JUR-M02`, `JUR-I06`) : ce sont des obligations, sans droit de vote, dans le cadre du financement participatif et non d'une offre de crypto-actifs.
- Comparer les plateformes sur le seul coût, sans le public visé ni la gouvernance (`JUR-I06`).
- Réciter le cours sur les fintechs sans l'appliquer au terminal et aux agriculteurs (`JUR-T13`).

**Références** : F06 § 1 (financement direct et indirect) et § 6 (plateformes de financement participatif, fintechs, IA) [S ; V sujet 2025 et synthèse du jury pour l'attendu] ; fiche commune § 3.5 (règlement (UE) 2020/1503 : prestataires agréés, plafond de 5 000 000 EUR sur douze mois, application le 10 novembre 2021) [V] ; programme 5.1.a, 5.4.a, 5.4.b et 7.2.c, guide p. 51, 72 et 82 [V] ; synthèse du jury `JUR-I06`, `JUR-M02` [V].

---

### 3.4 Rentabilité espérée de l'obligation et prime exigée (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Deux états sur un an : sans défaut (98,50 %), rentabilité **+ 6,00 %** ; défaut (1,50 %), rentabilité 40 % − 100 % = **− 60,00 %** ; rentabilité espérée 0,985 × 6 % + 0,015 × (− 60 %) = **5,01 %** | 0,5 |
| 3.4-02 | Variance 0,985 × (6,00 % − 5,01 %)² + 0,015 × (− 60,00 % − 5,01 %)² = **0,006436** (64,36 %²) ; écart-type **8,02 %** | 0,5 |
| 3.4-03 | Perte espérée 6,00 % − 5,01 % = **0,99 point** (1,50 % × (1 + 6 % − 40 %)) ; décomposition du coupon : 6,00 % = 4,00 % (sans risque) + 0,99 % (perte espérée) + **1,01 %** (prime de risque espérée) | 0,5 |
| 3.4-04 | Coupon d'indifférence : (4,00 % + 0,015 × 60 %) / 0,985 = **4,97 %** ; probabilité de n'avoir aucun défaut en cinq ans 0,985^5 = 92,72 %, d'au moins un défaut **7,28 %** | 0,5 |
| 3.4-05 | Comparaison : rentabilité espérée supérieure de 1,01 point au placement sans risque, mais 6 % est une rentabilité promise, pas espérée ; distribution très dissymétrique (gain limité au coupon, perte rare mais forte) ; aucune garantie de la mère, aucune liquidité, risque sur cinq ans de 7,28 % | 0,5 |
| 3.4-06 | Prime exigée : un investisseur qui n'aime pas le risque demande, en plus de la perte espérée, une prime qui rémunère l'incertitude (écart-type de 8 %), l'illiquidité et l'asymétrie d'information sur un émetteur nouveau (sélection adverse, Akerlof, 1970) ; pour un investisseur diversifié, seul le risque non diversifiable serait rémunéré (MEDAF), or le défaut d'un petit émetteur est surtout spécifique ; l'agriculteur, non diversifié, devrait exiger plus que 1,01 point | 0,5 |

**Rentabilité espérée et risque (items 3.4-01 à 3.4-03).** Pour 100 € de nominal sur un an : sans défaut, l'agriculteur reçoit 6 € de coupon et garde son obligation (rentabilité de + 6,00 %) ; en cas de défaut, il ne reçoit pas le coupon et récupère 40 € (rentabilité de − 60,00 %).

| État | Probabilité | Rentabilité | Probabilité × rentabilité |
|---|---:|---:|---:|
| Pas de défaut | 98,50 % | + 6,00 % | + 5,91 % |
| Défaut | 1,50 % | − 60,00 % | − 0,90 % |
| **Rentabilité espérée** | | | **5,01 %** |

- Variance : 0,985 × (0,06 − 0,0501)² + 0,015 × (− 0,60 − 0,0501)² = 0,0000965 + 0,0063394 = **0,006436**, soit 64,36 %² ; écart-type **8,02 %**.
- Perte espérée : 6,00 % − 5,01 % = **0,99 point**, soit la probabilité de défaut multipliée par ce qui est perdu (le coupon et 60 % du nominal) : 1,50 % × 66 % = 0,99 %.
- Le coupon promis de 6,00 % se décompose en 4,00 % de rémunération sans risque, 0,99 % qui compensent en moyenne les défauts et **1,01 %** de prime de risque espérée.

**Coupon d'indifférence et horizon de cinq ans (item 3.4-04).** Le coupon c qui donnerait la rentabilité espérée du placement sans risque vérifie 0,985 × c + 0,015 × (− 60 %) = 4,00 %, d'où c = 4,90 % / 0,985 = **4,97 %** : il ne ferait que compenser la perte espérée. Sur cinq ans, avec des défauts indépendants d'une année à l'autre, la probabilité qu'aucun défaut ne survienne est 0,985^5 = **92,72 %**, et celle d'au moins un défaut **7,28 %** : environ une chance sur quatorze de perdre 60 % du capital.

**Comparaison et prime exigée (items 3.4-05 et 3.4-06).** L'obligation rapporte en moyenne 5,01 %, 1,01 point de plus que le placement sans risque. Mais l'agriculteur qui compare 6 % à 4 % surestime son gain : le coupon est une rentabilité promise, la rentabilité espérée tient compte des défauts. Le risque est très dissymétrique : le gain est plafonné au coupon, la perte, rare, est lourde (− 60 %). L'écart-type de 8,02 % résume mal ce profil, que la probabilité de 7,28 % sur cinq ans rend plus lisible. S'y ajoutent l'absence de garantie de MERVAUDE SA, l'absence de revente possible avant 2033 et une information plus pauvre que celle d'un émetteur coté.

La relation entre incertitude et rentabilité exigée explique la prime : un investisseur qui n'aime pas le risque n'accepte un placement incertain que s'il rapporte en moyenne plus qu'un placement certain. La prime de 1,01 point rémunère l'incertitude du résultat, l'illiquidité et l'asymétrie d'information : face à un émetteur nouveau qu'il connaît mal, l'investisseur exige une prime, faute de distinguer les bons projets des mauvais (sélection adverse, Akerlof, 1970). Selon le MEDAF (Sharpe, 1964), un investisseur diversifié ne devrait être rémunéré que pour le risque systématique : le défaut d'une petite filiale est surtout un risque spécifique, qu'un épargnant détenant de nombreuses obligations de ce type diluerait. L'agriculteur ne l'est pas : il devrait donc exiger davantage que 1,01 point, ou limiter son montant (question 3.5).

**Réponses tolérées** : rentabilité espérée calculée comme coupon − perte espérée (6,00 % − 0,99 %) ; variance présentée en %² (64,36 %²) ; perte subie lors d'un défaut calculée sans le coupon (1,50 % × 60 % = 0,90 %, rentabilité espérée 5,10 %) si l'hypothèse est écrite, contraire à la convention de l'annexe 3.6 : 0,25 point au plus sur l'item 3.4-01, items suivants notés en cohérence ; probabilité sur cinq ans approchée par 5 × 1,50 % = 7,50 % si l'approximation est signalée.

**Erreurs fréquentes**
- Confondre la rentabilité promise (6 %) et la rentabilité espérée (5,01 %).
- Pondérer les deux états à 50 % chacun, ou diviser la variance par n − 1 (`JUR-T12`).
- Écrire que la prime de risque est la différence entre le coupon et le taux sans risque (2 points) : celle-ci comprend aussi la perte espérée.
- Citer le MEDAF sans l'appliquer à un investisseur non diversifié (`JUR-T13`, `JUR-M01`).

**Références** : programme 5.2.a et 5.2.b, guide p. 74-75 (lien entre incertitude et rentabilité exigée ; rentabilité espérée à partir de scénarios probabilisés fournis ; variance, écart-type) [V] ; F02 § 2 (MEDAF, risque rémunéré) [S] ; F10 (Akerlof, 1970, sélection adverse ; Sharpe, 1964, MEDAF) [V programme 5.1 ; S] ; F06 § 2 (asymétries d'information, prime exigée) [S].

---

### 3.5 Le risque de l'agriculteur et la limite de souscription (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Souscription de 30 000 € : **un tiers** de son épargne financière de 90 000 € ; perte si l'émetteur fait défaut : 30 000 × 60 % = **18 000 €**, soit **20 %** de son épargne ; supplément de revenu promis 30 000 × 2 % = 600 € par an, espéré 30 000 × 1,01 % = **303 €** par an | 0,5 |
| 3.5-02 | Concentration : M. FRANVERGE dépend déjà de MERVAUDE pour 85 % de ses recettes, pour ses approvisionnements et pour la part de sa récolte payée en janvier ; en souscrivant, il ajoute son épargne sur le même groupe ; les risques se cumulent au pire moment : si le terminal ou le groupe va mal (mauvaise récolte, baisse des grains, tonnage insuffisant), l'agriculteur perd à la fois des débouchés, une créance et son placement | 0,5 |
| 3.5-03 | Risque spécifique et risque de marché : le défaut de MERVAUDE Terminal Saône est un risque spécifique, propre à un émetteur, qu'on réduit en répartissant son épargne entre de nombreux placements ; le risque de marché (taux, conjoncture) touche tous les placements et ne se diversifie pas ; l'agriculteur supporte en plus ce risque spécifique sans le diversifier, alors que la prime de 1,01 point ne rémunère pas ce choix ; le prix des grains, risque propre au secteur agricole, lie en outre son revenu et la santé du groupe : il aggrave la concentration au lieu de la diluer | 0,5 |
| 3.5-04 | Limite proposée, par exemple 10 % de l'épargne financière : **9 000 €**, perte si l'émetteur fait défaut : **5 400 €** (6 % de l'épargne), supplément espéré **91 €** par an ; pour MERVAUDE : plafond par agriculteur, information claire sur le risque et sur l'absence de garantie, ouverture à d'autres investisseurs, mandataire des porteurs, refus de présenter l'obligation comme sans risque ; limite de l'outil : les souscripteurs naturels d'un financement participatif de proximité sont aussi les plus exposés à l'émetteur | 0,5 |

**Exposition de M. FRANVERGE (item 3.5-01).** 30 000 € représentent un tiers de ses 90 000 € d'épargne financière. En cas de défaut, il récupère 40 % : il perd 18 000 €, soit 20 % de son épargne. En contrepartie, le coupon lui promet 1 800 € par an au lieu de 1 200 € au taux sans risque (+ 600 €), mais le supplément espéré n'est que de 30 000 × 1,01 % = 303 € par an.

**Concentration sur le principal acheteur (items 3.5-02 et 3.5-03).** M. FRANVERGE est déjà très exposé à MERVAUDE : 85 % de ses recettes viennent de ses livraisons à MERVAUDE Collecte, il achète ses engrais et ses semences à MERVAUDE Agrofournitures, et chaque automne il attend du groupe le paiement différé d'une partie de sa récolte. Souscrire les obligations ajoute son épargne au même risque. Or les mauvaises nouvelles arriveraient ensemble : une récolte faible ou une baisse durable des prix des grains réduirait à la fois son revenu, le tonnage du terminal et la capacité du groupe à payer ; en cas de difficulté grave du groupe, il pourrait perdre en même temps un débouché, sa créance de récolte et une partie de son placement. Son épargne, qui devrait le protéger d'une mauvaise année, en dépendrait.

Le risque d'un placement comprend un risque spécifique, propre à l'émetteur (ici le défaut de MERVAUDE Terminal Saône : tonnage, navigabilité, gestion du terminal), et un risque de marché, ou systématique, qui touche tous les placements (taux d'intérêt, conjoncture). Le premier se réduit en répartissant son épargne entre de nombreux émetteurs indépendants ; le second ne se diversifie pas. Les marchés ne rémunèrent que le risque systématique, puisque le risque spécifique peut être éliminé sans coût : l'agriculteur qui garde un risque spécifique concentré n'est pas payé pour cela. Pour lui, de plus, ce risque spécifique est lié à sa propre activité : le prix des grains, qui fait son revenu, pèse aussi sur la santé du groupe. Un épargnant étranger au groupe qui détiendrait la même obligation parmi cinquante autres placements courrait un risque bien moindre que M. FRANVERGE.

**Limite et conséquences pour MERVAUDE (item 3.5-04).** Une limite de 10 % de l'épargne financière, soit 9 000 €, ramène la perte subie si l'émetteur fait défaut à 5 400 €, 6 % de son épargne, pour un supplément espéré de 91 € par an : le placement devient un geste de soutien au terminal, compatible avec sa sécurité. Pour son offre, MERVAUDE doit en retenir qu'il n'a pas intérêt à faire porter le risque du terminal par ceux dont il est déjà le principal client : un défaut ruinerait la confiance des agriculteurs, sur laquelle repose la collecte. Il peut demander à ÉPILLANE de recommander un plafond par souscripteur ou fixer lui-même un montant maximal, présenter clairement le risque (perte espérée, absence de garantie de MERVAUDE SA, absence de revente), ne jamais présenter l'obligation comme un placement sûr, ouvrir l'offre à d'autres investisseurs après la période réservée, et s'appuyer sur le mandataire des porteurs. Ces précautions répondent à la crainte de Mme MERVAUDE.

**Réponses tolérées** : toute limite argumentée (par exemple une perte subie lors d'un défaut plafonnée à 5 % de l'épargne, soit 4 500 € de perte et 7 500 € de souscription, ou un montant fixe de 5 000 à 10 000 €) ; part de l'épargne exprimée en fraction ou en pourcentage arrondi (33 %) ; raisonnement sur le patrimoine total (exploitation comprise) s'il conclut aussi à la concentration.

**Erreurs fréquentes**
- Proposer un calcul de portefeuille (variance de deux titres) : le dossier demande un raisonnement, sans corrélations fournies.
- Affirmer que la diversification supprime tout risque : elle laisse le risque de marché.
- Ne pas relier la concentration aux faits de l'annexe 3.5 (85 % des recettes, paiement différé de la récolte, approvisionnements) (`JUR-T13`).
- Oublier la responsabilité du groupe envers les agriculteurs qu'il sollicite (`JUR-T05`).

**Références** : programme 5.3.a, guide p. 75-76 (risque spécifique, risque systématique, risque diversifiable et non diversifiable) [V] ; F10 (Markowitz, 1952, diversification ; Sharpe, 1964, seul le risque systématique est rémunéré) [V programme 5.3 ; S] ; programme 7.2.c, guide p. 82 (nouveaux outils de financement : conditions d'accès, avantages, limites) [V].
