# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 102 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital, F05 ingénierie financière, F07 risques de taux et de change, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coût actuariel avant et après impôt des titres participatifs dans trois scénarios de résultat et du prêt amortissable ; rentabilité exigée selon le MEDAF ; VAN, TRI, indice de profitabilité et délai de récupération de la flotte ; VAN et TRI de la conservation du dépôt ; emprunt terme contre terme et deux scénarios ; prix, duration, sensibilité et hausse de 1,5 point des obligations ; position en couronnes, cours à terme à 92 et 184 jours ; barème, liste noire, hors-programme ; mouvements et prévisions du capital, interpolations, échelle des rentabilités, ratio de la banque, flux de la flotte et du dépôt, facturation en euros et paiement immédiat vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un flux net de trésorerie erroné à la question 3.4, repris dans la VAN et le TRI, ou un cours à terme erroné à la question 3.6, repris dans la comparaison avec les techniques internes).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Mouvements du capital variable 2024-2026, part du capital, autonomie financière, prévisions 2027-2029 ; ce que la gestion du capital permet et ne permet pas | `4.2.a` Repérer les stratégies des groupes dans la gestion de leur capital | 3 |
| 3.2 Coût actuariel avant et après impôt des titres participatifs et du prêt amortissable, autres caractéristiques ; rendement du fonds selon le résultat, MEDAF, rentabilité exigée et risque | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché | 3 |
| 3.3 Ratio de la banque pour les deux plans, théories du choix de financement, recommandation | `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 1,5 |
| 3.4 VAN, TRI, indice de profitabilité et délai de récupération de la flotte ; vente du dépôt et valeur créée | `7.1.a` Évaluer et classer des projets en milieu certain ; `7.1.c` Déterminer la création de valeur à travers la décision d'investissement ou de désinvestissement | 3 |
| 3.5 Emprunt terme contre terme et deux scénarios ; prix, duration, sensibilité et hausse de 1,5 point des obligations de la réserve | `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt | 3 |
| 3.6 Position en couronnes, effet d'une hausse de 5 % ; cours à terme, déport ; facturation en euros, paiement immédiat, compensation, politique de couverture | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes | 3,5 |
| **Total** | | **17** |

Répartition par sous-partie : 4.2 : 3 points (4.2.a) ; 7.2 : 3 points (7.2.a 1,5, 7.2.d 1,5) ; 5.2 : 1,5 point (5.2.a) ; 7.1 : 3 points (7.1.a 1,5, 7.1.c 1,5) ; 6.2 : 3 points (6.2.a 1,5, 6.2.b 1,5) ; 6.3 : 3,5 points (6.3.a 1, 6.3.b 1, 6.3.c 1,5). Part du calcul : environ 10 points (3.1-01 à 3.1-03, 3.2-01, 3.2-02, 3.2-04, 3.2-05, 3.3-01, 3.4-01, 3.4-02, 3.4-04, 3.4-05, 3.5-01, 3.5-02, 3.5-04, 3.5-05, 3.6-01 à 3.6-03, 3.6-05, 3.6-06, en partie). Part de l'analyse : environ 7 points. Les questions 3.4 à 3.6 se traitent sans les résultats des questions 3.1 à 3.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 3.1 Le capital variable et les fonds propres (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Mouvements 2024-2026 : souscriptions **6 000 parts (300 k€)** chaque année ; remboursements **220, 270 et 290 k€** ; variation nette **+ 80, + 30 et + 10 k€** (+ 1 600, + 600 et + 200 parts) ; les remboursements absorbent 73,33 %, puis 90,00 %, puis 96,67 % des souscriptions | 0,5 |
| 3.1-02 | Capital 4,58, 4,61 et 4,62 M€ ; part du capital dans les capitaux propres **22,90 %, 20,58 %, 18,33 %** ; autonomie financière **70,42 %, 75,17 %, 79,75 %** ; la croissance des fonds propres vient des réserves (15,42 → 20,58 M€) | 0,5 |
| 3.1-03 | Prévisions : capital au 31/12/2029 **4,53 M€** (90 600 parts) avec les salariés de PALIERNE, **4,41 M€** (88 200 parts) sans eux ; parts à rembourser de 2027 à 2029 **1 110 k€** ; variation nette **− 90 k€** (− 210 k€ sans PALIERNE), soit − 0,56 % du besoin de 16,00 M€ (− 0,90 % des 10,00 M€ à financer) | 0,5 |
| 3.1-04 | Lecture de la gestion du capital : un capital ouvert aux seuls salariés, entretenu par l'épargne régulière (retenues sur salaire) plus que par les entrées ; des sorties qui s'accélèrent avec les départs à la retraite ; un capital à la valeur nominale, sans valeur de marché ni plus-value, qui sert d'abord à associer les salariés au pouvoir (une voix par associé) et aux résultats, pas à lever des fonds | 0,5 |
| 3.1-05 | Ce qu'elle permet : une indépendance durable (aucune prise de contrôle possible, aucun actionnaire extérieur à rémunérer), des réserves impartageables qui s'accumulent et font l'essentiel des fonds propres (81,67 %), une autonomie financière élevée qui rassure les prêteurs ; l'entrée des salariés de PALIERNE comme associés facilite leur intégration | 0,5 |
| 3.1-06 | Ce qu'elle ne permet pas : lever des fonds propres importants (le capital baisse alors que le groupe doit trouver 10,00 M€) ; le capital peut sortir avec les associés (1,11 M€ à rembourser, à prévoir en trésorerie) ; pas d'émission d'actions ni d'investisseur extérieur : la croissance repose sur l'autofinancement mis en réserve, sur des quasi-fonds propres et sur la dette ; réponse nuancée à Mme FORTILLAC | 0,5 |

**Mouvements de 2024 à 2026 (items 3.1-01 et 3.1-02).** Souscriptions = parts des nouveaux associés + parts souscrites par retenue sur salaire ; montants = parts × 50 €.

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| Souscriptions (parts) | 1 400 + 4 600 = 6 000 | 1 300 + 4 700 = 6 000 | 1 200 + 4 800 = 6 000 |
| Souscriptions (k€) | 300 | 300 | 300 |
| Remboursements (parts ; k€) | 4 400 ; 220 | 5 400 ; 270 | 5 800 ; 290 |
| **Variation nette (parts ; k€)** | **+ 1 600 ; + 80** | **+ 600 ; + 30** | **+ 200 ; + 10** |
| Remboursements / souscriptions | 73,33 % | 90,00 % | 96,67 % |
| Capital au 31/12 (M€) | 4,58 | 4,61 | 4,62 |
| Réserves et résultat (M€) = capitaux propres − capital | 15,42 | 17,79 | 20,58 |
| Part du capital dans les capitaux propres | 22,90 % | 20,58 % | 18,33 % |
| Autonomie financière = CP / (CP + dettes financières) | 20,00 / 28,40 = 70,42 % | 22,40 / 29,80 = 75,17 % | 25,20 / 31,60 = 79,75 % |

En trois ans, le capital n'a progressé que de 120 k€ (2 400 parts), alors que les capitaux propres ont gagné 5,20 M€ : la quasi-totalité du renforcement des fonds propres vient des résultats mis en réserve. Les souscriptions sont stables (6 000 parts par an, dont plus des trois quarts par retenue sur salaire) ; les remboursements montent avec les départs, si bien que la variation nette tend vers zéro.

**Prévisions de 2027 à 2029 (item 3.1-03).**

| Parts | 2027 | 2028 | 2029 | Total |
|---|---:|---:|---:|---:|
| Souscriptions des salariés actuels | 6 000 | 6 000 | 6 000 | 18 000 |
| Souscriptions des salariés de PALIERNE | 0 | 1 200 | 1 200 | 2 400 |
| Remboursements | − 6 600 | − 7 400 | − 8 200 | − 22 200 |
| Parts au 31/12 avec PALIERNE | 91 800 | 91 600 | **90 600** | − 1 800 |
| Parts au 31/12 sans PALIERNE | 91 800 | 90 400 | **88 200** | − 4 200 |

Capital au 31 décembre 2029 : 90 600 × 50 = **4,53 M€** avec les salariés de PALIERNE, 88 200 × 50 = **4,41 M€** sans eux. Parts à rembourser : 22 200 × 50 = **1 110 k€** ; souscriptions : 20 400 × 50 = 1 020 k€ ; variation nette **− 90 k€** (− 210 k€ sans PALIERNE). Rapportée au besoin de 16,00 M€, elle vaut − 0,56 % (− 0,90 % des 10,00 M€ de financement externe) : le capital ne finance rien, il consomme de la trésorerie.

**Analyse (items 3.1-04 à 3.1-06).** La gestion du capital d'une SCOP n'a pas les objectifs de celle d'une société cotée (soutien du cours, bénéfice par action, dilution) : la part est remboursée à son nominal, elle n'a pas de valeur de marché et ne procure aucune plus-value. Le capital variable sert à associer les salariés au pouvoir, chaque associé disposant d'une voix quel que soit le nombre de ses parts, et à leur verser une part des résultats. En l'espèce, ÉLEVORNE l'entretient par une épargne régulière (retenues sur salaire), mais les départs à la retraite des générations entrées dans les années 1980 et 1990 font sortir presque autant de capital qu'il en entre, puis davantage à partir de 2027.

Cette gestion **permet** une indépendance totale : personne ne peut acheter le contrôle du groupe, aucun actionnaire extérieur n'attend de rendement. Comme les réserves sont impartageables, les résultats mis en réserve restent dans la SCOP : ils représentent 81,67 % des capitaux propres en 2026 et portent l'autonomie financière à 79,75 %, ce qui rassure les prêteurs. L'entrée des salariés de PALIERNE comme associés (2 400 parts) peut aider à les intégrer et à les fidéliser.

Elle **ne permet pas** de lever des fonds propres pour la croissance : au mieux, le capital reste stable, alors qu'il faut trouver 10,00 M€ de financement externe. Le capital est même une ressource instable, puisqu'il sort avec les associés (1,11 M€ de remboursements à prévoir en trésorerie de 2027 à 2029). La SCOP ne peut ni émettre d'actions ni accueillir un investisseur extérieur : son financement repose sur l'autofinancement mis en réserve, puis sur des quasi-fonds propres sans droit de vote (titres participatifs) et sur la dette. Mme FORTILLAC a raison sur l'indépendance et sur la force des réserves, mais une croissance externe de cette taille demande des ressources que le capital ne fournira pas.

**Réponses tolérées** : autonomie financière mesurée par capitaux propres / total du bilan si le candidat la définit (le total du bilan n'est pas donné : réponse fondée sur la définition de l'annexe attendue) ; variation nette exprimée seulement en parts ou seulement en k€ si l'autre unité est déduite ailleurs ; rapport au besoin calculé sur les 10,00 M€ de financement externe.

**Erreurs fréquentes**
- Compter les remboursements de parts comme une ressource, ou additionner souscriptions et remboursements (`JUR-T12`).
- Raisonner comme pour une société cotée (BPA, cours, dilution des actionnaires) sans tenir compte du remboursement au nominal et d'une voix par associé (`JUR-T13`).
- Oublier que les réserves, et non le capital, expliquent la hausse de l'autonomie financière.

**Références** : programme 4.2.a, guide p. 68 (gestion du capital comme levier de politique financière ; évolution du nombre de titres) [V] ; F05 (opérations sur le capital) [S] ; les règles de la coopérative sont des faits d'énoncé.

---

### 3.2 Les deux offres de financement et la rentabilité exigée par le fonds (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Titres participatifs (résultat de 3,15 M€) : rémunération 3,50 % + 1,50 % = 5,00 % ; flux avant impôt 3 920 ; − 200 (années 1 à 6) ; − 4 200 (année 7) : **5,35 %** ; après impôt 3 940 ; − 150 ; − 4 150 : **4,00 %** | 0,5 |
| 3.2-02 | Prêt : annuités 747,43 à 596,57 ; flux avant impôt 3 976 … : **4,57 %** ; après impôt 3 982 ; − 703,43 ; … ; − 590,29 : **3,43 %** par interpolation (3,42 % au calcul exact) ; écart **0,57 à 0,58 point** après impôt en faveur du prêt | 0,5 |
| 3.2-03 | Autres caractéristiques : titres sans échéance imposée (remboursement à l'initiative d'ÉLEVORNE), sans garantie, sans droit de vote, subordonnés, rémunération en partie variable qui baisse si le résultat baisse, comptés en fonds propres par la banque, mais plafonnés à 4,00 M€ ; prêt moins cher, mais amortissable dès la première année (charge de remboursement de 571 k€ par an pour 4,00 M€), garanti par le nantissement des actions des filiales et soumis à une condition financière | 0,5 |
| 3.2-04 | Rendement de TISSEVAL Coopération (donné pour les scénarios extrêmes) : **4,44 %**, **5,35 %** (base, question précédente), **5,96 %** ; écart de 1,52 point entre les scénarios, parce que la rémunération va de 4,10 % à 5,60 % selon le résultat ; MEDAF : 4,00 % + 1,10 × 5,00 % = **9,50 %** | 0,5 |
| 3.2-05 | Échelle des rentabilités au-dessus du taux sans risque : prêt + 0,57 point ; titres participatifs + 1,35 point (entre + 0,44 et + 1,96 selon le résultat) ; capital + 5,50 points | 0,5 |
| 3.2-06 | Explication : plus l'incertitude sur ses flux est forte, plus l'apporteur exige une prime ; le fonds est subordonné, sans garantie, ne peut pas exiger le remboursement, et sa rémunération dépend en partie du résultat : il prend plus de risque que la banque ; il en prend moins qu'un actionnaire (partie fixe de 3,50 %, priorité sur les associés, réserves de 20,58 M€ qui le protègent) ; réponse à Mme BRIZARDET | 0,5 |

**Coût actuariel (items 3.2-01 et 3.2-02, k€, pour 4 000 k€).** Le coût est le taux qui égalise le montant reçu net des frais (et, après impôt, de l'économie d'impôt sur les frais à la date 0) et la valeur actuelle des décaissements.

*Titres participatifs.* Partie variable = 1,50 % × 3,15 / 3,15 = 1,50 % ; rémunération 5,00 %, soit 200 par an ; frais 2,00 % × 4 000 = 80.

| k€ | Année 0 | Années 1 à 6 | Année 7 |
|---|---:|---:|---:|
| Avant impôt | 4 000 − 80 = 3 920 | − 200 | − 200 − 4 000 = − 4 200 |
| Après impôt | 3 920 + 25 % × 80 = 3 940 | − 200 × 0,75 = − 150 | − 4 150 |

Avant impôt : valeur actuelle nette des flux − 80,00 à 5,00 % et + 33,66 à 5,50 % ; interpolation : 5,00 % + 0,50 % × 80,00 / 113,66 = **5,35 %**. Après impôt : − 121,15 à 3,50 % et + 0,02 à 4,00 % : **4,00 %**.

*Prêt amortissable.* Amortissement 4 000 / 7 = 571,43 par an ; frais 0,60 % × 4 000 = 24.

| Année | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Capital restant dû en début d'année | 4 000,00 | 3 428,57 | 2 857,14 | 2 285,71 | 1 714,29 | 1 142,86 | 571,43 |
| Intérêts à 4,40 % | 176,00 | 150,86 | 125,71 | 100,57 | 75,43 | 50,29 | 25,14 |
| Annuité avant impôt | 747,43 | 722,29 | 697,14 | 672,00 | 646,86 | 621,71 | 596,57 |
| Annuité après impôt (intérêts × 0,75 + amortissement) | 703,43 | 684,57 | 665,71 | 646,86 | 628,00 | 609,14 | 590,29 |

Flux de l'année 0 : 3 976 avant impôt, 3 976 + 25 % × 24 = 3 982 après impôt. Avant impôt : − 9,94 à 4,50 % et + 59,22 à 5,00 % : **4,57 %**. Après impôt : − 61,98 à 3,00 % et + 10,91 à 3,50 % ; interpolation : 3,00 % + 0,50 % × 61,98 / 72,89 = **3,43 %** (3,42 % au calcul exact, accepté).

Les titres participatifs coûtent **0,57 point** de plus après impôt (4,00 % contre 3,43 % ; 0,58 point avec le taux exact), soit environ 23 k€ par an pour 4,00 M€.

**Autres caractéristiques (item 3.2-03).**

| | Titres participatifs (TISSEVAL Coopération) | Prêt (Banque MARVEJAC) |
|---|---|---|
| Montant | 4,00 M€ au plus | jusqu'à 10,00 M€ |
| Remboursement | en une fois, à l'initiative d'ÉLEVORNE, pas avant 7 ans ; le fonds ne peut pas l'exiger | amortissement constant sur 7 ans dès l'année 1 |
| Rémunération | 3,50 % fixe + partie variable selon le résultat (plafond 6,50 % au total) | 4,40 % fixe |
| Garanties, rang | aucune ; remboursés après tous les créanciers | nantissement des actions des filiales |
| Pouvoir | aucun droit de vote, aucune part du capital | aucun, mais condition financière vérifiée chaque année |
| Lecture par la banque | comptés avec les fonds propres | dette |

Les titres participatifs sont des **quasi-fonds propres** : ils ne pèsent pas sur la trésorerie des premières années, leur coût s'ajuste au résultat (il baisse si l'année est mauvaise) et ils accroissent la capacité d'endettement. Le prêt est moins cher, mais il doit être remboursé rapidement, garanti, et il consomme la capacité d'emprunt.

**Rendement du fonds et rentabilité exigée (items 3.2-04 à 3.2-06).** Pour TISSEVAL Coopération, qui reçoit les frais et la rémunération, le rendement actuariel est le coût avant impôt des titres. Les rendements des scénarios pessimiste et optimiste sont donnés par l'annexe 3.2 (calculs du fonds) ; le tableau en rappelle l'origine, que le candidat n'a pas à refaire :

| Scénario de résultat | Partie variable | Rémunération | Flux du fonds | Rendement actuariel |
|---|---:|---:|---|---:|
| Pessimiste, 1,26 M€ | 1,50 % × 1,26 / 3,15 = 0,60 % | 4,10 % (164 k€) | − 3 920 ; + 164 ; … ; + 4 164 | **4,44 %** |
| Base, 3,15 M€ | 1,50 % | 5,00 % (200 k€) | − 3 920 ; + 200 ; … ; + 4 200 | **5,35 %** |
| Optimiste, 4,41 M€ | 1,50 % × 4,41 / 3,15 = 2,10 % | 5,60 % (224 k€) | − 3 920 ; + 224 ; … ; + 4 224 | **5,96 %** |

Rentabilité exigée par un investisseur en capital selon le MEDAF : 4,00 % + 1,10 × 5,00 % = **9,50 %**.

| | Taux sans risque | Prêt bancaire | Titres participatifs | Capital (MEDAF) |
|---|---:|---:|---:|---:|
| Rentabilité (avant impôt) | 4,00 % | 4,57 % | 5,35 % (4,44 % à 5,96 %) | 9,50 % |
| Prime au-dessus du taux sans risque | — | + 0,57 point | + 1,35 point | + 5,50 points |

Un investisseur n'accepte un actif plus incertain que s'il en espère une rentabilité plus élevée : la prime rémunère le risque qu'il ne peut pas éliminer. La banque est remboursée chaque année, garantie par le nantissement des actions des filiales et protégée par une condition financière : sa prime est faible. TISSEVAL Coopération ne peut pas exiger le remboursement, n'a aucune garantie, passe après tous les créanciers, et une partie de sa rémunération dépend du résultat : son rendement varie de 4,44 % à 5,96 % selon le scénario, et il serait encore plus faible en cas de difficultés graves. Il exige donc une prime plus élevée (1,35 point dans le scénario de base). Il prend pourtant beaucoup moins de risque qu'un actionnaire : la partie fixe de 3,50 % est due chaque année, il passe avant les associés, et les 20,58 M€ de réserves impartageables d'ÉLEVORNE amortissent les pertes avant de l'atteindre. Mme BRIZARDET a raison : le surcoût de 0,58 point après impôt est le prix du partage du risque.

**Réponses tolérées** : taux interpolés ou exacts à 0,01 point près (3,42 % ou 3,43 % pour le prêt après impôt ; écart de 0,57 ou 0,58 point) ; coût calculé en M€ (3,92 ; − 0,20 ; …) ; primes exprimées par rapport au coût du prêt plutôt qu'au taux sans risque, si l'échelle est cohérente ; rémunération du plafond de 6,50 % citée sans calcul.

**Erreurs fréquentes**
- Annuités constantes à la place d'un amortissement constant, ou intérêts calculés sur le capital initial chaque année (`JUR-T04`).
- Retenir 5,00 % comme coût des titres participatifs sans tenir compte des frais, ou comparer un coût après impôt à un coût avant impôt.
- Appliquer le MEDAF au fonds de titres participatifs comme à un actionnaire (`JUR-T14`).

**Références** : programme 7.2.a, guide p. 81-82 (taux actuariel, coût net d'IS, frais) [V] ; programme 5.2.a, guide p. 74-75 (lien entre incertitude et rentabilité exigée) [V] ; F01 (taux actuariel, interpolation) [S] ; F02 (MEDAF) [S] ; F05 (quasi-fonds propres : vocabulaire de place) [S].

---

### 3.3 Le choix du plan de financement (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Ratio de la banque, pro forma : plan A (6,40 + 10,00) / 25,20 = **0,65**, au-dessus de 0,60 ; plan B (6,40 + 6,00) / (25,20 + 4,00) = **0,42** ; sans titres participatifs, le prêt est limité à 8,72 M€ | 0,5 |
| 3.3-02 | Théories : financement hiérarchique de Myers et Majluf (1984), autofinancement puis dette puis actions, l'émission d'actions étant ici impossible ; théorie du compromis (Myers, 1977), endettement jusqu'au point où les coûts de difficultés financières dépassent l'économie d'impôt ; application à une coopérative | 0,5 |
| 3.3-03 | Recommandation : plan B, titres participatifs de 4,00 M€ et prêt de 6,00 M€, motivée (condition de la banque, marge de sécurité, souplesse, risque partagé) ; réponse à M. OCHANDRE | 0,5 |

**Ratio de la banque (item 3.3-01, M€).**

| | Dettes financières | Capitaux propres + titres participatifs | Ratio (≤ 0,60) |
|---|---:|---:|---:|
| Plan A : prêt de 10,00 | 6,40 + 10,00 = 16,40 | 25,20 | **0,65** : non respecté |
| Plan B : titres 4,00 et prêt 6,00 | 6,40 + 6,00 = 12,40 | 25,20 + 4,00 = 29,20 | **0,42** : respecté |

Sans titres participatifs, le prêt le plus élevé compatible avec la condition serait de 0,60 × 25,20 − 6,40 = 8,72 M€ ; avec les titres, il atteindrait 0,60 × 29,20 − 6,40 = 11,12 M€.

**Théories et recommandation (items 3.3-02 et 3.3-03).** Selon le **financement hiérarchique** de Myers et Majluf (1984), l'asymétrie d'information conduit l'entreprise à préférer l'autofinancement, puis la dette, et à n'émettre des actions qu'en dernier recours. ÉLEVORNE suit naturellement cet ordre : elle finance d'abord sa croissance par ses résultats mis en réserve (5,00 M€ d'autofinancement prévu, 20,58 M€ de réserves accumulées), et le dernier échelon lui est fermé, puisqu'elle ne peut ni émettre d'actions ni accueillir un investisseur extérieur. Les titres participatifs occupent une place intermédiaire : ils n'exigent ni droit de vote ni part du capital, ce qui respecte le principe « un associé, une voix », et ils ne donnent pas aux prêteurs et aux partenaires le signal défavorable d'une émission d'actions.

La **théorie du compromis** (Myers, 1977) justifie un endettement jusqu'au point où les coûts de difficultés financières (conditions bancaires, perte de souplesse, risque de défaut) compensent l'économie d'impôt sur les intérêts. ÉLEVORNE est peu endettée (autonomie financière de 79,75 %) et peut s'endetter davantage, mais pas sans limite : avec 10,00 M€ de prêt, elle dépasserait la condition de la banque (0,65) dès la mise en place, au moment où elle intègre une acquisition. Le plan B garde une marge importante (0,42), répartit le risque avec un apporteur qui accepte d'être rémunéré selon les résultats, et laisse une capacité d'emprunt pour les années suivantes.

Recommandation : retenir le **plan B**. Il coûte un peu plus (0,57 à 0,58 point après impôt sur 4,00 M€, environ 23 k€ par an), mais il est le seul compatible avec la condition de la banque, il allège les remboursements des premières années et il préserve l'indépendance de la SCOP. Réponse à M. OCHANDRE : « tout emprunter » n'est pas possible aux conditions de la banque et ferait porter tout le risque de la croissance sur les associés et les salariés ; le prêt reste la ressource principale (6,00 M€), au moindre coût.

**Réponses tolérées** : ratio calculé en tenant compte du remboursement des emprunts en cours, si l'hypothèse est écrite ; recommandation du plan A avec un prêt ramené à 8,72 M€ et un complément par la trésorerie, si la limite est vue et la contrainte de trésorerie discutée ; référence à Ross (1977) pour le signal donné par l'endettement.

**Erreurs fréquentes**
- Attribuer le financement hiérarchique à Modigliani et Miller, ou inverser l'ordre (actions avant dette) (`JUR-T14`).
- Recommander une augmentation de capital ou l'entrée d'un fonds au capital, impossibles dans le cas (`JUR-T13`).
- Développer les propositions de Modigliani et Miller au lieu de les appliquer au cas.

**Références** : programme 7.2.d (« financement hiérarchique de Myers et Majluf (1984) ; théorie du compromis (Myers, 1977) »), guide p. 82 : mobiliser les théories pour justifier une décision [V] ; F10 § 3 (Myers et Majluf, Myers, Ross) [S].

---

### 3.4 La flotte électrique et le dépôt (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Investissement net 2 400 − 300 = **2 100** ; dotation 480 ; flux net de trésorerie 520 × 0,75 + 480 × 0,25 = **510** (années 1 à 5), **870** l'année 5 avec la valeur résiduelle | 0,5 |
| 3.4-02 | VAN à 7,00 % **247,78 k€** ; TRI **10,97 %** ; indice de profitabilité **1,12** ; délai de récupération **4,07 ans** | 0,5 |
| 3.4-03 | Conclusion : projet créateur de valeur (VAN positive, TRI supérieur au taux du projet), mais récupéré tard, sur une durée de cinq ans ; sensibilité aux économies d'énergie et à la valeur de revente ; bénéfices extra-financiers (émissions des techniciens itinérants) | 0,5 |
| 3.4-04 | Vente : impôt sur la plus-value (1 240 − 440) × 25 % = 200 ; montant net **1 040** ; valeur actuelle des flux abandonnés 60 × 5,971299 + 1 040 × 0,582009 = **963,57** | 0,5 |
| 3.4-05 | Valeur créée par la vente **76,43 k€** (VAN de la conservation − 76,43) ; TRI de la conservation **5,77 %**, inférieur à 7,00 % | 0,5 |
| 3.4-06 | Recommandation : vendre ; réponse à M. OCHANDRE (la hausse attendue de la valeur est comprise dans les 1 040 de revente et ne rémunère pas assez l'immobilisation de 1 040 aujourd'hui) ; la vente apporte en outre de la trésorerie au moment où le groupe doit en trouver | 0,5 |

**Flotte (items 3.4-01 à 3.4-03, k€).** Dotation : 2 400 / 5 = 480 ; flux net = économies × (1 − 25 %) + dotation × 25 % = 390 + 120 = 510.

| Année | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Investissement net (2 160 + 240 − 300) | − 2 100 | | | | | |
| Flux net de trésorerie | | 510 | 510 | 510 | 510 | 510 |
| Valeur résiduelle nette d'impôt | | | | | | 360 |
| **Flux** | **− 2 100** | **510** | **510** | **510** | **510** | **870** |
| Flux actualisé à 7,00 % | − 2 100 | 476,64 | 445,45 | 416,31 | 389,08 | 620,30 |
| Cumul des flux non actualisés | | 510 | 1 020 | 1 530 | 2 040 | 2 910 |

VAN = 510 × 4,100197 + 360 × 0,712986 − 2 100 = 2 091,10 + 256,68 − 2 100 = **247,78 k€** ; TRI = **10,97 %** ; indice de profitabilité = 1 + 247,78 / 2 100 = **1,12** ; délai de récupération = 4 + (2 100 − 2 040) / 870 = **4,07 ans**.

Le projet crée de la valeur : il rapporte plus que le taux de 7,00 % fixé par le conseil d'administration, et 1,12 € de valeur actuelle pour 1 € investi. Sa marge reste modeste : il n'est récupéré qu'au bout de quatre ans, sur cinq, et repose sur l'économie de carburant (610 k€ par an), sensible au prix de l'énergie, et sur une valeur de revente incertaine (360 k€). Il réduit les émissions de 60 véhicules de techniciens itinérants, un argument pour les clients publics et les bailleurs sociaux. Il convient de le réaliser, en suivant les économies réelles avant d'étendre le remplacement au reste de la flotte.

**Dépôt (items 3.4-04 à 3.4-06, k€).** Montant net de la vente : 1 240 − (1 240 − 440) × 25 % = 1 240 − 200 = **1 040**.

Valeur actuelle des flux auxquels ÉLEVORNE renonce en vendant : loyers 60 × [1 − 1,07^(−8)] / 0,07 = 60 × 5,971299 = 358,28 ; revente 1 040 × 1,07^(−8) = 1 040 × 0,582009 = 605,29 ; total **963,57**.

Valeur créée par la vente = 1 040 − 963,57 = **76,43 k€**. Vue comme un projet, la conservation (renoncer à 1 040 aujourd'hui pour 60 par an et 1 040 dans huit ans) a une VAN de − 76,43 et un TRI de **5,77 %**, inférieur au taux de 7,00 % : garder le dépôt détruit de la valeur.

M. OCHANDRE confond la valeur future du dépôt et sa valeur aujourd'hui : la revente dans huit ans est déjà comptée (1 040 nets), mais ce montant, reçu tard, ne compense pas l'immobilisation de 1 040 dès aujourd'hui, ni des loyers qui ne rapportent que 5,77 % au total. Le dépôt n'a plus d'usage pour le métier du groupe : le louer, c'est exercer un métier de bailleur, avec un risque de vacance. Il faut le vendre ; le produit sert la réserve de liquidité de la question 3.5.

**Réponses tolérées** : VAN de la vente présentée directement (+ 76,43) avec les flux de signe inverse ; délai de récupération actualisé (4,60 ans environ) au lieu du délai simple, s'il est nommé ; délai de 4,12 ans (4 + 60 / 510) si la valeur de revente, reçue en fin d'année 5, est exclue du flux réparti dans l'année ; indice de profitabilité de 1,118.

**Erreurs fréquentes**
- Oublier l'économie d'impôt sur la dotation, ou actualiser l'investissement brut sans la reprise des véhicules thermiques (`JUR-T04`).
- Comparer le prix de vente brut (1 240) aux flux nets d'impôt de la conservation.
- Conclure sur le seul TRI de la flotte sans le comparer au taux du projet (`JUR-T04`).

**Références** : programme 7.1.a et 7.1.c, guide p. 80-81 (VAN, TRI, indice de profitabilité, délai de récupération ; arbitrage conserver ou vendre) [V] ; F01 (critères d'investissement) [S].

---

### 3.5 L'emprunt terme contre terme et la réserve de liquidité (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Montant emprunté 2 000 000 / (1 + 2,70 % × 6/12) = **1 973 359,64 €** ; remboursement le 17/05/2028 1 973 359,64 × 1,036 = **2 044 400,59 €** ; intérêts de la période **44 400,59 €** ; taux garanti **4,44 %** | 0,5 |
| 3.5-02 | Scénarios : à 3,50 %, intérêts sans couverture 35 000,00 €, **perte de 9 400,59 €** ; à 5,00 %, 50 000,00 €, **gain de 5 599,41 €** | 0,5 |
| 3.5-03 | Fonctionnement et limites : emprunter long et placer court fixe dès aujourd'hui le taux d'un crédit futur ; couverture ferme (pas de gain si les taux baissent), montant et dates figés, emprunt et placement inscrits au bilan dès aujourd'hui, risque de contrepartie sur le placement ; un FRA ferait la même chose sans mobiliser de fonds | 0,5 |
| 3.5-04 | Obligations : prix **985 342 €** ; duration **3,82 ans** ; sensibilité **− 3,68** | 0,5 |
| 3.5-05 | Hausse de 1,5 point : variation approchée **− 54 444 €** ; valeur exacte à 5,10 % **932 783 €**, soit **− 52 559 €** (− 5,33 %) | 0,5 |
| 3.5-06 | Relation inverse et usage : flux fixes actualisés à un taux plus élevé ; les titres devront être vendus avant l'échéance pour rembourser des parts dès 2028 : la perte deviendrait réelle ; une réserve destinée à des sorties connues doit être placée à des échéances qui leur correspondent (titres plus courts, échelonnés, ou dépôts à terme) | 0,5 |

**Emprunt terme contre terme (items 3.5-01 à 3.5-03).** Montant emprunté aujourd'hui, pour que le placement rende 2 000 000 € le 17 novembre 2027 : 2 000 000 / 1,0135 = **1 973 359,64 €**. Montant à rembourser le 17 mai 2028 : 1 973 359,64 × (1 + 3,60 %) = **2 044 400,59 €**. Intérêts de la période du crédit : **44 400,59 €**. Taux garanti : (1,036 / 1,0135 − 1) × 12/6 = **4,44 %**.

| Taux du crédit de six mois le 17/11/2027 | 3,50 % | 5,00 % |
|---|---:|---:|
| Intérêts sans couverture (2 000 000 × taux × 6/12) | 35 000,00 | 50 000,00 |
| Intérêts garantis par la couverture | 44 400,59 | 44 400,59 |
| **Gain (+) ou perte (−) de la couverture au 17/05/2028** | **− 9 400,59** | **+ 5 599,41** |

En empruntant pour un an et en plaçant pour six mois, ÉLEVORNE dispose de 2 000 000 € le 17 novembre 2027 et connaît dès aujourd'hui leur coût sur la seconde période : 4,44 %. Le taux garanti est supérieur au taux d'un an (3,60 %) parce que le placement des six premiers mois rapporte moins (2,70 %) que l'emprunt ne coûte : l'écart reflète la pente de la courbe des taux, presque plate ici (euro à 2,60 % à 92 jours et 2,70 % à 184 jours), mais surtout la marge de la banque entre le taux auquel elle prête et celui auquel elle rémunère les placements, qu'ÉLEVORNE paie ici sur un an pour un besoin de six mois. La couverture est ferme : elle protège contre une hausse (gain de 5 599,41 € à 5,00 %) mais fait perdre le bénéfice d'une baisse (perte de 9 400,59 € à 3,50 %). Ses limites : le montant et les dates sont figés (si la flotte est livrée en retard, le crédit court quand même) ; l'emprunt et le placement gonflent le bilan de mai à novembre 2027 ; le placement auprès de la banque crée un risque de contrepartie. Un FRA, qui ne règle que la différence de taux, obtiendrait le même résultat sans mouvement de fonds. Pour un crédit de six mois de 2 000 000 €, l'enjeu reste limité : M. CORBIGNAT peut couvrir s'il veut un coût certain pour un budget déjà serré, mais le risque d'une hausse est faible au regard du coût d'une couverture qui perd dès que le taux reste sous 4,44 %.

**Réserve de liquidité (items 3.5-04 à 3.5-06).** Coupon : 1 000 000 × 3,20 % = 32 000 €.

| Année | 1 | 2 | 3 | 4 | Total |
|---|---:|---:|---:|---:|---:|
| Flux (coupon ; coupon et remboursement) | 32 000 | 32 000 | 32 000 | 1 032 000 | |
| Flux actualisé à 3,60 % | 30 888 | 29 815 | 28 779 | 895 861 | **985 342** |
| t × flux actualisé | 30 888 | 59 629 | 86 336 | 3 583 444 | 3 760 298 |

Prix d'achat **985 342 €** (985,34 € par obligation) ; duration = 3 760 298 / 985 342 = **3,82 ans** ; sensibilité = − 3,8162 / 1,036 = **− 3,68**.

Hausse de 1,5 point : variation approchée = − 3,6836 × 0,015 × 985 342 = **− 54 444 €** ; valeur exacte à 5,10 % : **932 783 €**, soit **− 52 559 €** (− 5,33 %) ; l'écart de 1 885 € vient de la courbure de la relation prix-taux, que la sensibilité, linéaire, ignore.

Une obligation à taux fixe promet des flux fixes ; sa valeur est leur somme actualisée au taux du marché. Si le taux monte, ces flux valent moins, et le titre ne se vend qu'à un prix qui offre le nouveau rendement. Le risque n'existe pas si l'on garde le titre jusqu'à l'échéance : on reçoit alors 1 000 000 €. Mais la réserve doit servir à rembourser des parts **à partir de 2028**, avant le 30 juin 2031 : les obligations seront vendues au fil des besoins, au prix du marché du moment. Une hausse des taux transformerait alors la baisse de valeur en perte réelle, sur une somme qui doit être disponible. Le placement ne convient donc pas à cet usage : il vaut mieux faire correspondre les échéances aux sorties prévues (de 2028 à 2031), par des titres plus courts échelonnés ou des dépôts à terme, quitte à accepter un rendement un peu plus faible.

**Réponses tolérées** : taux garanti présenté à 4,4401 % ; gain et perte exprimés en taux (− 0,94 point et + 0,56 point) avec le sens correct ; duration de 3,8 ans et sensibilité de − 3,7 ; variation approchée calculée avec la sensibilité arrondie (− 54 391 €) ; sensibilité en valeur absolue si le sens de la variation est écrit.

**Erreurs fréquentes**
- Calculer le taux garanti comme la différence ou la moyenne des deux taux, ou inverser emprunt et placement.
- Lire le gain de la couverture comme un gain spéculatif au lieu d'un coût certain choisi à l'avance.
- Conclure qu'une hausse des taux augmente la valeur des obligations, ou confondre duration et durée de vie (`JUR-T14`).

**Références** : programme 6.2.a et 6.2.b, guide p. 78 (relation inverse, duration et sensibilité ; forward-forward, taux garanti) [V] ; F07 § 2 (forward-forward : emprunter long et placer court ; duration et sensibilité) [S].

---

### 3.6 Les achats en couronnes tchèques (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Position par échéance : − 9 840 000, − 12 300 000, − 14 760 000 CZK ; totale **− 36 900 000 CZK** ; position **courte**, ouverte, risque de **hausse** de la couronne ; la troisième échéance n'est qu'une commande prévue | 0,5 |
| 3.6-02 | Contre-valeur au comptant : − 400 000, − 500 000, − 600 000 €, total **− 1 500 000 €** ; hausse de 5 % de la couronne (cours 23,4286) : contre-valeur − 1 575 000 €, effet **− 75 000 €** | 0,5 |
| 3.6-03 | Cours à terme : 92 jours **24,6999** (+ 999 points), 184 jours **24,7984** (+ 1 984 points) ; coût des factures couvertes **398 382 €** et **496 000 €** | 0,5 |
| 3.6-04 | Déport de la couronne (report de l'euro) : il faut moins d'euros pour la même somme de couronnes à terme qu'au comptant, parce que le taux de la couronne dépasse celui de l'euro ; l'écart de 4 000 € reflète le différentiel de taux, ce n'est ni un gain spéculatif ni une prévision ; la commande de février n'est pas ferme : un terme ferme la couvrirait au risque de devoir livrer des couronnes inutiles | 0,5 |
| 3.6-05 | Facturation en euros à 24,20 : 406 612, 508 264 et 609 917 € ; surcoût de **1,65 %** sur le comptant, **8 230 €** et **12 264 €** de plus que le terme pour les deux premières factures | 0,5 |
| 3.6-06 | Paiement immédiat de la facture d'août : 9 840 000 × 0,99 / 24,60 = **396 000 €** ; au 17 août avec les intérêts perdus **398 631 €**, soit **249 €** de plus que le terme ; l'escompte devrait dépasser 1,06 % ; il consomme une trésorerie au plus bas | 0,5 |
| 3.6-07 | Comparaison et politique : compensation impossible (aucune recette en couronnes) ; achat à terme pour les deux factures fermes (le moins cher, simple, risque éliminé) ; facturation en euros envisageable pour la commande de février (le fournisseur porte le risque, surcoût connu) ou couverture à décider quand la commande sera passée ; négocier la monnaie de facturation pour l'avenir | 0,5 |

**Position de change (items 3.6-01 et 3.6-02).** Position = recettes − dépenses en couronnes ; ÉLEVORNE n'a que des dépenses.

| | 17/08/2027 | 17/11/2027 | 17/02/2028 | Total |
|---|---:|---:|---:|---:|
| Position (CZK) | − 9 840 000 | − 12 300 000 | − 14 760 000 | **− 36 900 000** |
| Contre-valeur au comptant de 24,6000 (€) | − 400 000 | − 500 000 | − 600 000 | **− 1 500 000** |

La position est **courte** et **ouverte** à chaque échéance : ÉLEVORNE doit des couronnes sans en détenir ; elle craint une **hausse** de la couronne, c'est-à-dire une baisse du cours au certain. Si la couronne s'apprécie de 5 %, le cours passe à 24,6000 / 1,05 = 23,4286 et la dette vaut 36 900 000 / 23,4286 = 1 575 000 € : **− 75 000 €**. La troisième échéance est une exposition prévisionnelle, qui n'existera que si la commande est passée.

**Cours à terme et déport (items 3.6-03 et 3.6-04).** F = comptant × (1 + taux de la couronne × j / 360) / (1 + taux de l'euro × j / 360).

| | 17/08/2027 (92 jours) | 17/11/2027 (184 jours) |
|---|---:|---:|
| Cours à terme | 24,6000 × (1 + 4,20 % × 92/360) / (1 + 2,60 % × 92/360) = **24,6999** | 24,6000 × (1 + 4,30 % × 184/360) / (1 + 2,70 % × 184/360) = **24,7984** |
| Points de terme | + 999 | + 1 984 |
| Coût en euros de l'achat à terme | 9 840 000 / 24,6999 = **398 382 €** | 12 300 000 / 24,7984 = **496 000 €** |
| Au comptant du jour (pour mémoire) | 400 000 € | 500 000 € |

Au certain, le cours à terme est supérieur au comptant : l'euro cote en **report**, la couronne en **déport**. Une banque qui vend des couronnes à terme les emprunte en euros, les change au comptant et les place en couronnes : elle gagne le taux de la couronne (4,30 %) et paie celui de l'euro (2,70 %), et rend ce différentiel au client par un cours plus favorable. Réponse à M. CORBIGNAT : les 4 000 € de la facture de novembre ne sont pas un gain sur le marché, mais le différentiel de taux d'intérêt ; le cours à terme ne prévoit pas le cours futur. L'achat à terme fixe un coût certain, même si la couronne monte ; il fait renoncer au gain si elle baisse. Pour la commande de février, qui n'est pas passée, un achat à terme ferme obligerait à acheter 14 760 000 CZK même si la commande était annulée : il faut attendre qu'elle soit ferme.

**Techniques internes (items 3.6-05 à 3.6-07).**

| € | Août | Novembre | Février |
|---|---:|---:|---:|
| Facturation en euros à 24,20 | 406 612 | 508 264 | 609 917 |
| Achat à terme | 398 382 | 496 000 | — |
| Surcoût de la facturation en euros sur le terme | 8 230 | 12 264 | — |

La facturation en euros supprime tout risque de change pour ÉLEVORNE, sans démarche bancaire, mais le cours de 24,20 lui coûte 24,6000 / 24,20 − 1 = **1,65 %** de plus que le comptant, et plus encore par rapport au terme : le fournisseur se fait payer le risque qu'il prend.

Paiement immédiat de la facture d'août (termaillage) : 9 840 000 × 0,99 / 24,6000 = **396 000 €** payés le 17 mai 2027 ; en ajoutant les intérêts perdus, 396 000 × (1 + 2,60 % × 92/360) = **398 631 €** au 17 août, soit **249 €** de plus que l'achat à terme (398 382 €). L'escompte de 1 % ne compense pas tout à fait le différentiel de taux : il faudrait un escompte d'au moins 1,06 %. Ce paiement consomme en outre 396 000 € de trésorerie à une période où elle est basse.

La **compensation** est impossible : ÉLEVORNE n'a aucune recette en couronnes, tous ses clients sont facturés en euros. Politique proposée : acheter à terme les couronnes des deux factures fermes (le moins cher, simple, risque éliminé) ; pour la commande de février, accepter la facturation en euros si le prix est acceptable, ou couvrir par un achat à terme dès que la commande sera passée ; pour l'avenir, négocier avec KORDALIX Kabiny une facturation en euros à un cours plus proche du marché, ou un partage du risque.

**Réponses tolérées** : effet de la hausse de 5 % calculé comme 5 % de la contre-valeur (− 75 000 €) ; points de terme exprimés en couronnes (+ 0,0999 et + 0,1984) ; comparaison du paiement immédiat faite au 17 mai (396 000 € contre la valeur actuelle du terme, 395 752 €) ; recommandation d'une option pour la commande de février, sans calcul de prime.

**Erreurs fréquentes**
- Qualifier la position de longue, ou dire que l'importateur craint une baisse de la couronne.
- Inverser les taux dans la parité, ou appeler « report de la couronne » un cours au certain plus élevé à terme.
- Présenter l'écart entre le terme et le comptant comme un gain certain ou comme une prévision du cours futur (`JUR-T14`).

**Références** : programme 6.3.a, 6.3.b et 6.3.c, guide p. 78-79 (position de change ; comptant, terme, report et déport, parité des taux ; termaillage, choix de la monnaie de facturation, compensation) [V] ; F07 § 3 (position, parité des taux, techniques internes) [S].
