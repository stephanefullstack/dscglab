# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 95 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F04 diagnostic financier consolidé, F05 ingénierie financière, F07 risques de taux et de change, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (valeur, duration et sensibilité du portefeuille nanti ; coût actuariel avant et après impôt des deux offres ; FRA et options sur contrats Euribor dans trois scénarios ; position en lei, cours à terme à 214 et 366 jours ; garantie de change, option de vente de lei et vente à terme, appel d'offres gagné ou perdu ; BPA après le rachat et après le dividende ; barème, liste noire, hors-programme ; complément du nantissement, interpolations, termaillage, marges de l'appel d'offres, dette, ratios et répartition du capital vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un cours à terme erroné à la question 2.4, repris dans la vente à terme de l'appel d'offres, ou une DFN erronée reprise dans les ratios de la question 2.6).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Valeur, duration et sensibilité du portefeuille nanti, hausse d'un point, complément du nantissement, relation inverse | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt | 1,5 |
| 2.2 Coût actuariel avant et après impôt du prêt unitranche et du placement privé, autres caractéristiques, conditions du choix | `7.2.a` Comparer les sources de financement et notamment leurs coûts | 2 |
| 2.3 FRA dans trois scénarios ; puts sur contrats Euribor 3 mois : contrats, prime, valeur intrinsèque et valeur temps, trois scénarios ; comparaison et recommandation | `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3,5 |
| 2.4 Position en lei par échéance, sens, contre-valeur, baisse du leu de 5 % ; cours à terme du dividende, déport du leu | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) | 2,5 |
| 2.5 Termaillage de la facture interne et limites ; appel d'offres : garantie de l'assureur public, option de vente, vente à terme, gagné ou perdu ; recommandation | `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| 2.6 Dividende exceptionnel et rachat d'actions : DFN, ratio de la clause financière, gearing, BPA, répartition du capital ; gestion du capital et structure financière | `4.2.a` Repérer les stratégies des groupes dans la gestion de leur capital ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants | 3,5 |
| 2.7 Discipline par la dette et théorie du compromis | `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 1 |
| **Total** | | **17** |

Répartition par sous-partie : 6.2 : 5 points (6.2.a 1,5, 6.2.b 2, 6.2.c 1,5) ; 6.3 : 5,5 points (6.3.a 1,5, 6.3.b 1, 6.3.c 1,5, 6.3.d 1,5) ; 7.2 : 4 points (7.2.a 2, 7.2.b 1, 7.2.d 1) ; 4.2 : 2,5 points (4.2.a). Part du calcul : environ 11 points (2.1-01, 2.1-02, 2.2-01, 2.2-02, 2.3-02, 2.3-03, 2.3-05, 2.3-06, 2.4-01, 2.4-03, 2.4-04, 2.5-01, 2.5-03 à 2.5-05, 2.6-01 à 2.6-05, en partie). Part de l'analyse : environ 6 points. Les questions 2.4 à 2.7 se traitent sans les résultats des questions 2.1 à 2.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 2.1 Le portefeuille d'obligations nanti (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Valeur au taux de marché de 3,20 % : **3 872 497 €** (96,81 % du nominal) ; duration **4,76 ans** ; sensibilité **− 4,61** | 0,5 |
| 2.1-02 | Hausse d'un point : variation approchée − 4,61 % × 3 872 497 = **− 178 518 €** (valeur 3 693 979 €) ; valeur exacte à 4,20 % **3 698 969 €** (− 173 528 €, − 4,48 %) ; sous le minimum de 3 750 000 € : compléter de **51 031 €** en espèces ou de **56 obligations** (51 031 / 924,74 = 55,18, arrondi au-dessus) | 0,5 |
| 2.1-03 | Relation inverse : les flux sont fixés ; un taux de marché plus élevé les actualise davantage, et un acheteur n'achète un coupon de 2,50 % que si son prix baisse jusqu'à offrir le rendement du marché ; réponse à M. TALIGNAC : le risque de défaut de l'État n'est pas le risque de taux ; la marge actuelle (122 497 €) ne couvre qu'une hausse d'environ 0,69 point (taux de 3,90 %) | 0,5 |

**Valeur, duration et sensibilité (item 2.1-01).** Coupon annuel : 4 000 000 × 2,50 % = 100 000 €.

| Année | 2028 | 2029 | 2030 | 2031 | 2032 | Total |
|---|---:|---:|---:|---:|---:|---:|
| t | 1 | 2 | 3 | 4 | 5 | |
| Flux (coupon, remboursement) | 100 000 | 100 000 | 100 000 | 100 000 | 4 100 000 | |
| Flux actualisé à 3,20 % | 96 899 | 93 895 | 90 983 | 88 162 | 3 502 558 | **3 872 497** |
| t × flux actualisé | 96 899 | 187 789 | 272 949 | 352 648 | 17 512 791 | 18 423 076 |

Valeur **3 872 497 €**, soit 968,12 € par obligation ; duration = 18 423 076 / 3 872 497 = **4,76 ans** ; sensibilité = − 4,7574 / 1,032 = **− 4,61** : une hausse d'un point du taux fait perdre environ 4,61 % de valeur.

**Hausse d'un point (item 2.1-02).** Approximation par la sensibilité : − 4,61 % × 3 872 497 = **− 178 518 €**, valeur estimée 3 693 979 €. Valeur exacte à 4,20 % : **3 698 969 €**, soit − 173 528 € (− 4,48 %) ; l'écart de 4 990 € avec l'approximation vient de la courbure de la relation prix-taux, que la sensibilité, linéaire, ignore. Le minimum exigé par la Banque ROSTIVEL est de 3 750 000 € : il manque **51 031 €**. CASSIVÈNE Valeurs devrait déposer 51 031 € d'espèces ou nantir 56 obligations de plus, valant chacune 3 698 969 / 4 000 = 924,74 € (55,18 arrondi au nombre entier supérieur, soit 51 785 €).

**Relation inverse et lecture (item 2.1-03).** Une obligation à taux fixe promet des flux fixes ; sa valeur est leur somme actualisée au taux du marché. Quand le taux de marché monte, ces flux valent moins, et l'obligation ne trouve preneur qu'à un prix qui offre le nouveau rendement. M. TALIGNAC confond deux risques : la signature de l'État limite le risque de défaut, pas le risque de taux. La duration de 4,76 ans, proche de l'échéance parce que le coupon est faible et le remboursement in fine, mesure cette exposition. Aujourd'hui, la marge au-dessus du minimum n'est que de 122 497 € : elle couvre une hausse d'environ 0,69 point (la valeur tombe au minimum vers 3,90 %). CASSIVÈNE Valeurs doit donc prévoir une réserve de trésorerie ou d'obligations pour les compléments, ou proposer à la banque des titres plus courts, moins sensibles.

**Réponses tolérées** : duration de 4,8 ans et sensibilité de − 4,6 ; sensibilité présentée en valeur absolue si le sens de la variation est écrit ; complément calculé à partir de la valeur approchée (56 021 €, soit 61 obligations) si le candidat l'indique ; valeur par obligation (968,12 € et 924,74 €) au lieu de la valeur du portefeuille.

**Erreurs fréquentes**
- Actualiser au taux du coupon (valeur égale au nominal) ou conclure qu'une hausse des taux augmente la valeur (`JUR-T14`).
- Confondre duration et durée de vie (5 ans), ou présenter une sensibilité positive.
- Arrondir le nombre d'obligations à ajouter au nombre inférieur (55), ce qui laisse le portefeuille sous le minimum.

**Références** : F07 § 2.1 (relation inverse, duration de Macaulay, sensibilité, exemple vérifié) [S] ; programme 6.2.a, guide p. 78 (relation inverse valeur-taux, duration et sensibilité ; caractéristiques de l'instrument fournies) [V].

---

### 2.2 Les deux offres de refinancement (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Prêt unitranche : taux nominal 2,75 % + 3,75 % = 6,50 % ; flux après impôt 68,95 ; − 3,4125 (années 1 à 5) ; − 73,4125 (année 6) : **5,17 %** | 0,5 |
| 2.2-02 | Placement privé : flux après impôt 69,475 ; − 3,0975 (années 1 à 6) ; − 73,0975 (année 7) : **4,55 %** ; écart **0,62 point**, environ **0,43 M€** par an | 0,5 |
| 2.2-03 | Autres caractéristiques : taux variable de l'offre A (une hausse d'un point de l'Euribor coûte 0,70 M€ par an avant impôt ; le coût calculé dépend de l'Euribor anticipé) contre taux fixe de l'offre B (coût certain, mais manque à gagner si les taux baissent) ; clause financière de 4,75 contre 4,25 avec interdiction des distributions exceptionnelles et des rachats au-dessus de 3,50 ; montant extensible à 85,00 M€ ; remboursement anticipé sans indemnité contre 3 % ; durée de 6 contre 7 ans ; nantissement des actions des filiales pour l'offre A | 0,5 |
| 2.2-04 | Conditions du choix : l'offre B convient si le comité refuse le dividende et le rachat et veut un coût bas et certain (ratio actuel 3,64, sous 4,25 mais au-dessus de 3,50 : distribution bloquée) ; l'offre A n'est justifiée que si le groupe veut distribuer, garder la possibilité de rembourser sans indemnité, et accepte de payer 0,62 point de plus et de couvrir le taux (question 2.3) ; réponse aux deux citations | 0,5 |

**Coût actuariel (items 2.2-01 et 2.2-02, M€).** Le coût est le taux qui égalise le montant reçu net des frais (et, après impôt, de l'économie d'impôt sur les frais à la date 0) et la valeur actuelle des décaissements.

| M€ | Offre A – prêt unitranche | Offre B – placement privé |
|---|---:|---:|
| Montant | 70,00 | 70,00 |
| Frais (2,00 % ; 1,00 %) | 1,40 | 0,70 |
| Intérêts annuels (6,50 % ; 5,90 %) | 4,55 | 4,13 |
| Flux 0 avant impôt | 68,60 | 69,30 |
| Flux 0 après impôt (+ 25 % des frais) | 68,95 | 69,475 |
| Intérêts après impôt (années 1 à n) | − 3,4125 | − 3,0975 |
| Dernière année après impôt | − 73,4125 (année 6) | − 73,0975 (année 7) |
| Coût avant impôt (pour information, non exigé) | 6,92 % | 6,08 % |
| **Coût après impôt** | **5,17 %** | **4,55 %** |

Interpolation, après impôt, pour l'offre A : valeur actuelle nette des flux de l'emprunteur − 0,6059 à 5,00 % et + 1,1355 à 5,50 %, d'où 5,00 % + 0,50 % × 0,6059 / 1,7414 = **5,17 %** . Offre B : − 0,2156 à 4,50 % et + 1,8040 à 5,00 %, d'où **4,55 %**. Pour information (non exigé), les coûts avant impôt sont de 6,92 % et 6,08 % : les frais majorent le taux nominal de 0,42 point pour l'offre A et de 0,18 point pour l'offre B. Après impôt, l'offre A coûte 0,62 point de plus, environ 0,43 M€ par an sur 70,00 M€.

**Autres caractéristiques et choix (items 2.2-03 et 2.2-04).**

| Critère | Offre A – prêt unitranche | Offre B – placement privé |
|---|---|---|
| Coût après impôt | 5,17 % avec l'hypothèse de la direction, variable | 4,55 %, certain |
| Risque de taux | + 0,70 M€ d'intérêts par an (0,525 M€ après impôt) par point d'Euribor : à couvrir | intérêts certains ; risque d'opportunité si les taux baissent, rendu coûteux à corriger par l'indemnité de 3 % (le prêteur porte le risque de valeur, question 2.1) |
| Clause financière | 4,75 : marge plus large | 4,25 et aucune distribution exceptionnelle ni rachat tant que le ratio dépasse 3,50 (3,64 au 31/12/2026) |
| Souplesse | jusqu'à 85,00 M€ ; remboursement anticipé sans indemnité | 70,00 M€ ; indemnité de 3 % (2,10 M€ sur 70,00 M€) |
| Durée, garanties | 6 ans ; nantissement des actions des filiales | 7 ans ; aucune garantie ; prêteurs diversifiés |

Le choix dépend de la politique du capital (question 2.6). Si le comité refuse le dividende exceptionnel et le rachat, l'offre B est la meilleure : moins chère, à taux fixe, plus longue et sans garantie ; sa contrainte (aucune distribution au-dessus d'un ratio de 3,50) protège la solidité du groupe que défend Mme LEPRÉVOST. L'offre A achète de la liberté : distribuer, augmenter le prêt, rembourser sans indemnité si le groupe change d'actionnaire, mais au prix de 0,62 point, d'un taux variable à couvrir et d'un nantissement des filiales. La phrase de M. VERNISSAC est juste sur la souplesse, celle de Mme LEPRÉVOST sur le coût et la certitude : ce qui les sépare n'est pas le financement, mais la décision de distribuer.

**Réponses tolérées** : coûts de 5,2 % et 4,6 % selon les interpolations ; coûts avant impôt calculés en plus, sans bonification ; coût après impôt approché par le taux avant impôt × 0,75 (5,19 % et 4,56 %) si la méthode est écrite (0,25 point au plus sur les items 2.2-01 et 2.2-02) ; économie d'impôt sur les frais étalée sur la durée si l'hypothèse est écrite.

**Erreurs fréquentes**
- Comparer les taux nominaux (6,50 % et 5,90 %) sans les frais ni l'impôt (`JUR-T04`).
- Retrancher les frais du remboursement final ou les ajouter au montant reçu.
- Conclure sur le seul coût sans parler du risque de taux, de la clause financière ni de la souplesse (`JUR-T13`).

**Références** : F01 § 2 et § 4.2 (actualisation, taux actuariel, interpolation) [S] ; programme 7.2.a, guide p. 81-82 (comparaison de financements par le taux actuariel, coût net d'impôt, frais ; comparaison structurée et argumentée) [V] ; F07 § 2.1 (emprunteur à taux variable) [S].

---

### 2.3 FRA et options sur contrats Euribor 3 mois (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Mécanisme du FRA : contrat de gré à gré, sans échange de capital ; l'emprunteur qui craint une hausse **achète** un FRA 4 × 7 (période commençant dans 4 mois, finissant dans 7) ; le 30 septembre, la banque lui verse la différence si l'Euribor dépasse 2,85 %, il la verse si l'Euribor est inférieur ; règlement au début de la période, donc actualisé ; aucune prime | 0,5 |
| 2.3-02 | Intérêts du prêt (70 000 000 × (Euribor + 3,75 %) × 3/12) : **1 076 250,00 €**, **1 190 000,00 €**, **1 286 250,00 €** ; règlement du FRA le 30 septembre : **− 78 280,32 €** (versé), **+ 34 735,14 €**, **+ 130 079,29 €** (reçus) | 0,5 |
| 2.3-03 | Coût net au 31 décembre (règlement capitalisé : − 78 750, + 35 000, + 131 250 €) : **1 155 000,00 €** dans les trois scénarios ; taux effectif **6,60 %** = 2,85 % + 3,75 % | 0,5 |
| 2.3-04 | Lecture et limites du FRA : taux certain, mais renonciation à une baisse (78 280,32 € versés si l'Euribor tombe à 2,40 %) ; marge non couverte ; une seule période : les suivantes restent exposées ; risque de contrepartie sur la Banque SÉLARVE ; aucune somme payée d'avance | 0,5 |
| 2.3-05 | Puts : **70 contrats** (70 000 000 / 1 000 000) ; valeur du point 25 € ; prime totale 70 × 10 × 25 = **17 500 €** ; valeur intrinsèque **nulle** (97,00 < 97,12 : option hors de la monnaie), valeur temps **0,10 point** (17 500 €) | 0,5 |
| 2.3-06 | Par scénario : 2,40 % (cours 97,60) put abandonné, résultat − 17 500 €, coût **1 093 750 €**, **6,25 %** ; 3,05 % (96,95) exercé, gain 8 750 €, résultat − 8 750 €, coût **1 198 750 €**, **6,85 %** ; 3,60 % (96,40) exercé, gain 105 000 €, résultat + 87 500 €, coût **1 198 750 €**, **6,85 %** | 0,5 |
| 2.3-07 | Comparaison : les puts plafonnent le taux à **6,85 %** (3,00 % + 3,75 % + 0,10 %) et gardent la baisse ; ils coûtent moins que le FRA si l'Euribor constaté est inférieur à **2,75 %**, plus au-delà ; recommandation argumentée (par exemple le FRA, l'Euribor du jour étant déjà de 2,65 % et la courbe montante, ou les puts si la direction veut garder une baisse et accepte 0,25 point de plus au pire) ; marché organisé : standardisation, chambre de compensation, risque de base de l'échéance | 0,5 |

**Le FRA (items 2.3-01 à 2.3-04).** Le FRA garantit l'Euribor de la période du 30 septembre au 31 décembre 2027 sans toucher au prêt : seul le différentiel entre le taux constaté et le taux garanti est réglé. Il est réglé dès le 30 septembre, donc actualisé au taux constaté : règlement = 70 000 000 × (Euribor − 2,85 %) × 3/12 / (1 + Euribor × 3/12).

| € | Euribor 2,40 % | Euribor 3,05 % | Euribor 3,60 % |
|---|---:|---:|---:|
| Intérêts du prêt (Euribor + 3,75 %) × 3/12 | 1 076 250,00 | 1 190 000,00 | 1 286 250,00 |
| Différentiel en fin de période : 70 000 000 × (Euribor − 2,85 %) × 3/12 | − 78 750,00 | + 35 000,00 | + 131 250,00 |
| Règlement du FRA le 30 septembre (actualisé) | − 78 280,32 | + 34 735,14 | + 130 079,29 |
| **Coût net au 31 décembre** (intérêts − règlement capitalisé) | **1 155 000,00** | **1 155 000,00** | **1 155 000,00** |
| Taux effectif (coût net / (70 000 000 × 3/12)) | 6,60 % | 6,60 % | 6,60 % |

Le FRA fixe le taux de la période à 6,60 %, quel que soit l'Euribor. C'est un engagement ferme : si l'Euribor baisse à 2,40 %, CASSIVÈNE verse 78 280,32 € et paie 6,60 % au lieu de 6,15 %. Il ne coûte rien au départ, mais expose au risque de défaut de la Banque SÉLARVE, ne couvre que la première période (les périodes suivantes, sur six ans, restent à taux variable) et ne couvre pas la marge de 3,75 %, fixée par le contrat de prêt.

**Les puts sur contrats Euribor (items 2.3-05 et 2.3-06).** Le contrat est coté 100 − taux : quand le taux monte, son cours baisse. L'emprunteur achète donc des options de vente : si le cours final est inférieur à 97,00 (Euribor supérieur à 3,00 %), il les exerce et gagne la baisse du cours. Nombre de contrats : 70 000 000 / 1 000 000 = **70** ; une variation de 0,01 point vaut 25 € (1 000 000 × 0,01 % × 3/12) ; prime totale 70 × 0,10 × 100 × 25 = **17 500 €**. Au cours du jour de 97,12, exercer un put de prix d'exercice 97,00 ne rapporterait rien : valeur intrinsèque **nulle**, la prime est tout entière de la valeur temps (0,10 point), prix de la protection contre une hausse d'ici le 30 septembre. La prime est donnée ; elle n'a pas à être calculée.

| € | Euribor 2,40 % | Euribor 3,05 % | Euribor 3,60 % |
|---|---:|---:|---:|
| Cours final du contrat (100 − Euribor) | 97,60 | 96,95 | 96,40 |
| Exercice des puts (cours < 97,00) | non | oui | oui |
| Gain brut : 70 × (97,00 − cours) × 100 × 25 | 0 | 8 750 | 105 000 |
| Résultat des options (gain − prime de 17 500) | − 17 500 | − 8 750 | + 87 500 |
| Intérêts du prêt | 1 076 250 | 1 190 000 | 1 286 250 |
| **Coût net** | **1 093 750** | **1 198 750** | **1 198 750** |
| **Taux effectif** | **6,25 %** | **6,85 %** | **6,85 %** |
| Rappel : FRA | 6,60 % | 6,60 % | 6,60 % |

**Comparaison et recommandation (item 2.3-07).** Les puts plafonnent le taux de la période à 3,00 % + 3,75 % + 0,10 % = **6,85 %** et laissent profiter d'une baisse (6,25 % à 2,40 %), contre une prime de 17 500 € payée d'avance et perdue si l'option n'est pas exercée. Ils sont moins chers que le FRA si le taux constaté le 30 septembre est inférieur à **2,75 %** (soit 6,60 % − 3,75 % − 0,10 %), plus chers au-delà. Avec un Euribor de 2,65 % le 31 mai et un taux garanti de 2,85 % qui traduit une courbe montante, la protection contre la hausse prime : le FRA, sans prime et 0,25 point moins cher au pire, est le choix logique pour un groupe endetté dont le résultat est faible (4,20 M€ en 2026). Les puts se défendent si la direction parie sur une baisse de l'Euribor et accepte 0,25 point de plus au pire ; ils sont négociés sur un marché organisé (contrats standardisés, chambre de compensation qui supprime le risque de contrepartie, liquidité), mais l'échéance du contrat ne coïncide pas exactement avec la date de fixation du prêt (risque de base, neutralisé ici par l'hypothèse de l'annexe). Dans les deux cas, il faudra organiser la couverture des périodes suivantes.

**Réponses tolérées** : règlement du FRA présenté en fin de période (− 78 750, + 35 000, + 131 250 €) si le candidat écrit que le règlement réel au 30 septembre est actualisé (0,25 point au plus sur l'item 2.3-02) ; taux effectif des puts calculé directement (taux constaté, plus la marge et la prime annualisée, plafonné à 6,85 %) s'il est justifié sur un scénario ; toute recommandation argumentée par le coût, la souplesse et le risque résiduel.

**Erreurs fréquentes**
- Vendre un FRA ou acheter des calls : l'emprunteur qui craint la hausse achète le FRA et achète des puts sur le contrat coté 100 − taux.
- Inverser le sens du règlement du FRA, ou oublier l'actualisation alors que l'annexe fixe un règlement au début de la période.
- Calculer la prime en multipliant 0,10 % par le nominal annuel (70 000 €) au lieu de la valeur du point sur trois mois, ou chercher à valoriser l'option (hors programme : la prime est donnée).
- Comparer les couvertures sans le taux plafond ni le seuil d'indifférence (`JUR-T13`).

**Références** : F07 § 2.2 (FRA : différentiel, règlement au début actualisé, acheteur = emprunteur futur) et § 2.3 (options sur futures : l'emprunteur achète un put ; décomposition en valeur intrinsèque et valeur temps) et § 2.4 (grille de choix) [S] ; programme 6.2.b et 6.2.c, guide p. 78 (calculs des opérations, différentiel d'un FRA ; mécanismes des futures et options de taux ; prime donnée, aucun modèle de valorisation) [V].

---

### 2.4 Position en lei et cours à terme (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Positions (k RON) : **+ 8 600** (31/12/2027), **+ 1 100** (30/06/2028), **+ 9 600** (29/12/2028) ; total **+ 19 300 k RON** (encaissements 20 500, décaissements 1 200) | 0,5 |
| 2.4-02 | Position **longue** à chaque échéance et **ouverte** ; risque : une **baisse du leu** (hausse du cours au certain) réduit les euros reçus ; CASSIVÈNE România, qui doit 3 000 000 € et encaisse des lei, est **courte en euros** : elle craint aussi la baisse du leu ; l'appel d'offres (20 000 k RON le 31/05/2028) est une position **conditionnelle** (40 %), hors de la position ferme | 0,5 |
| 2.4-03 | Contre-valeur au comptant : 1 693 ; 217 ; 1 890 k€, total **3 799 k€** ; baisse du leu de 5 % : cours 5,0800 / 0,95 = **5,3474**, contre-valeur 3 609 k€, effet **− 190 k€** | 0,5 |
| 2.4-04 | Cours à terme à 214 jours : 5,0800 × (1 + 6,00 % × 214 / 360) / (1 + 2,60 % × 214 / 360) = **5,1811** ; points de terme **+ 1 011** ; vente à terme du dividende : 7 500 000 / 5,1811 = **1 447 569 €** (1 476 378 € au comptant du jour) | 0,5 |
| 2.4-05 | F > S : l'euro est en **report**, le leu en **déport**, parce que le taux du leu (6,00 %) dépasse celui de l'euro (2,60 %) : celui qui vend des lei à terme reçoit moins d'euros qu'au comptant, en contrepartie de la rémunération plus élevée du leu ; le cours à terme n'est pas une prévision : il est supérieur au comptant mais inférieur au cours anticipé par Mme ORTOLAN (5,3000), qui donnerait 1 415 094 € | 0,5 |

**Position de change de CASSIVÈNE Groupe SAS (items 2.4-01 à 2.4-03).**

| k RON | 31/12/2027 | 30/06/2028 | 29/12/2028 | Total |
|---|---:|---:|---:|---:|
| Encaissements (dividende, redevances) | 9 000 | 1 500 | 10 000 | 20 500 |
| Décaissements (cadres détachés) | 400 | 400 | 400 | 1 200 |
| **Position** | **+ 8 600** | **+ 1 100** | **+ 9 600** | **+ 19 300** |
| Contre-valeur au comptant de 5,0800 (k€) | 1 693 | 217 | 1 890 | 3 799 |

La holding est **longue** en lei à chaque échéance : elle recevra plus de lei qu'elle n'en paiera. La position est **ouverte** : aucune couverture n'est en place. Elle craint une baisse du leu, c'est-à-dire, en cotation au certain, une hausse du cours EUR/RON. Une baisse de 5 % porte le cours à 5,3474 : la contre-valeur de la position totale tombe à 3 609 k€, soit **190 k€** de moins, l'équivalent de 4,5 % du résultat net consolidé de 2026. Le risque tient surtout aux deux dividendes (16 000 k RON sur 20 500).

CASSIVÈNE România, de son côté, doit 3 000 000 € à CASSIVÈNE Valeurs le 31 décembre 2027 et encaisse des lei : elle est **courte en euros** et craint aussi la baisse du leu (sa facture coûterait plus de lei). Pour le groupe, les deux expositions vont dans le même sens. L'appel d'offres de l'annexe 2.5 n'entre pas dans la position ferme : les 20 000 k RON ne seront encaissés que si CASSIVÈNE Valeurs gagne (40 %) ; c'est une exposition conditionnelle, qui appelle une couverture adaptée (question 2.5).

**Cours à terme (items 2.4-04 et 2.4-05).** 6,00 % × 214 / 360 = 3,5667 % ; 2,60 % × 214 / 360 = 1,5456 % ; F = 5,0800 × 1,035667 / 1,015456 = **5,1811**, soit **1 011 points** de report de l'euro. La vente à terme garantit **1 447 569 €** pour le dividende du 31 décembre 2027, quel que soit le cours ce jour-là. C'est 28 809 € de moins que la contre-valeur au comptant du jour (1 476 378 €), sans que ce soit une perte : la banque achète les lei à terme, emprunte des lei à 6,00 % pour les vendre au comptant et place les euros à 2,60 % ; l'écart de taux se retrouve dans le cours. Le leu, mieux rémunéré, cote en déport. Le cours à terme n'est pas une prévision : Mme ORTOLAN anticipe 5,3000, qui ne donnerait que 1 415 094 € ; si elle a raison, la vente à terme protège 32 475 € ; si le leu se maintient, elle prive du cours au comptant.

**Réponses tolérées** : contre-valeurs en M€ ; effet de la baisse calculé avec un cours de 5,0800 × 1,05 = 5,3340 (effet − 181 k€) si l'hypothèse est écrite (0,25 point au plus sur l'item 2.4-03) ; vocabulaire « l'euro est en report » ; montant à terme calculé avec le cours non arrondi (1 447 566 €).

**Erreurs fréquentes**
- Qualifier la position de courte parce que les lei « sortent » de Roumanie, ou inverser le sens du risque en cotation au certain.
- Additionner encaissements et décaissements, ou ajouter les 20 000 k RON de l'appel d'offres à la position ferme.
- Inverser les taux dans la formule (F = 4,9809) ou lire le déport comme une prévision de baisse du leu (`JUR-T14`).

**Références** : F07 § 3.1 (position longue ou courte, ouverte ou fermée, cotation au certain) et § 3.3 (cours à terme par la parité des taux, report et déport, le terme n'est pas une prévision) [S] ; programme 6.3.a et 6.3.b, guide p. 78-79 (exposition à partir de flux en devises ; cours comptant et à terme, report et déport) [V].

---

### 2.5 Termaillage et couverture de l'appel d'offres (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Termaillage : payer le 31 mai coûte 3 000 000 × 5,0800 = 15 240 000 RON, contre 15 900 000 RON au cours anticipé : économie **660 000 RON** ; financement 15 240 000 × 6,00 % × 214 / 360 = **543 560 RON** ; gain de la filiale 116 440 RON, soit **21 970 €** ; intérêts de CASSIVÈNE Valeurs 3 000 000 × 2,60 % × 214 / 360 = **46 367 €** ; gain du groupe **68 336 €** ; il devient une perte si le cours du 31 décembre est inférieur à **5,1811**, le cours à terme (− 60 633 € si le leu reste à 5,0800) | 0,5 |
| 2.5-02 | Limites : le gain repose sur une anticipation ; le seuil est le cours à terme : avancer le paiement équivaut à un achat à terme d'euros, et ne rapporte que si la baisse du leu dépasse le différentiel de taux ; trésorerie et ligne de crédit de la filiale ; conditions de paiement internes fixées par la direction, sans développement de leurs règles ; ne réduit pas l'exposition de la holding au dividende ; les redevances peuvent être avancées de la même façon | 0,5 |
| 2.5-03 | Garantie de l'assureur public (appel d'offres gagné) : contre-valeur garantie 20 000 000 / 5,2500 = **3 809 524 €** ; primes 36 000 € ; A (4,9500) : 4 040 404 − reversement 115 440 − 36 000 = **3 888 964 €** ; B (5,2500) : **3 773 524 €** ; C (5,6500) : 3 539 823 + indemnité 256 216 − 36 000 = **3 760 039 €** ; mécanisme : garantie d'un cours pendant la négociation, quotité de 95 %, gain partagé | 0,5 |
| 2.5-04 | Appel d'offres gagné : sans couverture 4 040 404 ; 3 809 524 ; 3 539 823 € ; vente à terme (F = **5,2559**, 1 759 points) **3 805 247 €** dans tous les cas ; option (prime 300 000 RON = **59 055 €**) : A abandonnée **3 981 349 €**, B abandonnée **3 750 469 €**, C exercée à 5,3000 **3 714 530 €** ; marges sur les 3 400 000 € de coûts (par exemple 139 823 € sans couverture en C contre 405 247 € à terme) | 0,5 |
| 2.5-05 | Appel d'offres perdu : vente à terme dénouée **− 235 157 €** (A), **− 4 276 €** (B), **+ 265 424 €** (C) ; option **− 59 055 €** (A et B), **+ 174 707 €** (C, exercée : 233 762 − 59 055) ; garantie **− 12 000 €** dans tous les cas | 0,5 |
| 2.5-06 | Recommandation : la garantie pendant la négociation (perte limitée à 12 000 € si l'appel d'offres est perdu, probabilité 60 % ; montant protégé à 95 % et moitié du gain conservée s'il est gagné) ; réponse à M. TALIGNAC : la vente à terme n'a pas de prime mais crée une position spéculative si l'appel d'offres est perdu ; l'option protège dans les deux cas mais coûte 59 055 € et réduit la marge au pire à 314 530 € | 0,5 |

**Termaillage (items 2.5-01 et 2.5-02).** Le termaillage consiste à avancer ou retarder un paiement interne selon l'évolution attendue de la devise. Ici, la filiale, courte en euros, paierait sa facture dès le 31 mai, au cours de 5,0800, plutôt qu'au 31 décembre, au cours anticipé de 5,3000.

| Au 31 décembre 2027 | Montant |
|---|---:|
| Lei nécessaires à l'échéance au cours anticipé : 3 000 000 × 5,3000 | 15 900 000 RON |
| Lei payés par avance : 3 000 000 × 5,0800 | 15 240 000 RON |
| Économie de change | 660 000 RON |
| − intérêts de la ligne de crédit : 15 240 000 × 6,00 % × 214 / 360 | − 543 560 RON |
| = gain de la filiale | 116 440 RON, soit **21 970 €** au cours de 5,3000 |
| + intérêts des euros placés par CASSIVÈNE Valeurs : 3 000 000 × 2,60 % × 214 / 360 | **46 367 €** |
| **Gain attendu du groupe** | **68 336 €** |

Le gain disparaît si le cours du 31 décembre est inférieur à **5,1811** : c'est exactement le cours à terme de la question 2.4. Payer d'avance revient en effet, pour le groupe, à emprunter des lei, les convertir au comptant et placer les euros : c'est un achat à terme d'euros fabriqué en interne. Le termaillage ne rapporte que si le leu baisse plus que ne l'annonce le différentiel de taux ; si le leu se maintient à 5,0800, le groupe perd 60 633 €. Ses autres limites : la filiale doit disposer de la ligne de crédit ; les conditions de paiement entre sociétés du groupe sont fixées par la direction (faits d'énoncé, sans développement de leurs règles) et ne peuvent pas être modifiées à chaque anticipation ; le termaillage ne traite que les flux internes et ne couvre pas les dividendes de la holding. Les redevances de 2028 pourraient être payées par avance de la même façon, avec le même raisonnement.

**Appel d'offres gagné (items 2.5-03 et 2.5-04).** CASSIVÈNE Valeurs recevra 20 000 000 RON le 31 mai 2028 si elle gagne ; ses coûts sont en euros (3 400 000 €) ; le prix a été calculé au cours de 5,2500, soit une marge prévue de 409 524 €.
- **Garantie de l'assureur public** : elle garantit dès la remise de l'offre le cours de 5,2500 (3 809 524 €). Si le leu baisse, l'assureur indemnise 95 % de la perte ; s'il monte, CASSIVÈNE Valeurs reverse la moitié du gain. Les primes sont de 12 000 € à la remise de l'offre et de 24 000 € à la signature.
- **Option de vente de lei** : prime 1,50 % × 20 000 000 = 300 000 RON, soit 300 000 / 5,0800 = **59 055 €** ; elle est exercée si le cours dépasse 5,3000 (le leu vaut moins que le prix d'exercice). Au cours du jour (5,0800), elle est hors de la monnaie : valeur intrinsèque nulle, la prime est de la valeur temps.
- **Vente à terme** : 6,20 % × 366 / 360 = 6,3033 % ; 2,70 % × 366 / 360 = 2,7450 % ; F = 5,0800 × 1,063033 / 1,027450 = **5,2559** ; montant garanti **3 805 247 €**.

| Montant reçu en euros, appel d'offres gagné | A – 4,9500 | B – 5,2500 | C – 5,6500 |
|---|---:|---:|---:|
| Sans couverture | 4 040 404 | 3 809 524 | 3 539 823 |
| Vente à terme (5,2559) | 3 805 247 | 3 805 247 | 3 805 247 |
| Garantie : reversement (−) ou indemnité (+) | − 115 440 | 0 | + 256 216 |
| **Garantie, primes de 36 000 € déduites** | **3 888 964** | **3 773 524** | **3 760 039** |
| Option : cours appliqué | 4,9500 (abandon) | 5,2500 (abandon) | 5,3000 (exercice) |
| **Option, prime de 59 055 € déduite** | **3 981 349** | **3 750 469** | **3 714 530** |
| Marge sur 3 400 000 € : sans couverture / terme / garantie / option | 640 404 / 405 247 / 488 964 / 581 349 | 409 524 / 405 247 / 373 524 / 350 469 | 139 823 / 405 247 / 360 039 / 314 530 |

**Appel d'offres perdu (item 2.5-05).** Les lei n'arrivent pas.

| Résultat en euros, appel d'offres perdu | A – 4,9500 | B – 5,2500 | C – 5,6500 |
|---|---:|---:|---:|
| Vente à terme dénouée : 20 000 000 × (1 / 5,2559 − 1 / cours) | − 235 157 | − 4 276 | + 265 424 |
| Option : gain d'exercice − prime | − 59 055 | − 59 055 | + 174 707 (233 762 − 59 055) |
| Garantie : première prime seulement | − 12 000 | − 12 000 | − 12 000 |

**Recommandation (item 2.5-06).** La difficulté est que le flux n'existera que si l'appel d'offres est gagné, soit dans 40 % des cas selon M. TALIGNAC. La vente à terme, « gratuite », est un engagement ferme : si l'appel d'offres est perdu, CASSIVÈNE Valeurs doit acheter 20 000 000 RON au comptant pour les livrer, et perd 235 157 € si le leu s'est apprécié ; elle prend alors une position spéculative. L'option protège dans tous les cas et garde le gain, mais sa prime de 59 055 € est la plus coûteuse et elle n'assure qu'un cours de 5,3000, moins bon que le prix calculé à 5,2500. La garantie de l'assureur public est faite pour cette situation : elle ne coûte que 12 000 € si l'appel d'offres est perdu, elle protège 95 % de la perte s'il est gagné, et elle laisse la moitié du gain ; son risque résiduel est la quotité de 5 % et le partage du gain. Elle est recommandée pour la négociation ; une fois le contrat signé, le 30 novembre 2027, le flux devient certain et le groupe pourrait aussi le couvrir à terme. Pour l'entretien facturé ensuite en lei pendant cinq ans, il faudra une autre solution (indexation du prix sur le cours, coûts locaux en lei).

**Réponses tolérées** : marges non calculées si les montants le sont (l'item 2.5-04 porte sur les montants) ; espérance des résultats selon la probabilité de 40 %, non exigée ; recommandation de l'option si elle est argumentée par la conservation du gain et la protection dans les deux cas ; prime de l'option exprimée en lei avec sa contre-valeur.

**Erreurs fréquentes**
- Présenter le termaillage comme un gain certain, sans le coût du financement ni le lien avec le cours à terme (`JUR-T14`).
- Appliquer la quotité de 95 % au gain, ou oublier que la garantie reverse la moitié du gain.
- Pour l'option de vente de lei en cotation au certain, l'exercer quand le cours est inférieur au prix d'exercice.
- Oublier que la vente à terme doit être exécutée même si l'appel d'offres est perdu.

**Références** : F07 § 3.2 (termaillage ; garanties publiques de change d'un assureur public, prime, variantes avec partage de l'évolution favorable) et § 3.3 (option de change, vente à terme, grille de choix : coût, souplesse, simplicité, risque résiduel) [S] ; programme 6.3.c et 6.3.d, guide p. 79 (stratégie mobilisant techniques internes et garanties externes ; résultat selon le cours, prime donnée ; conditions des garanties fournies) [V].

---

### 2.6 Dividende exceptionnel ou rachat des actions de la famille (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Dividende : DFN 72,00 + 15,00 = **87,00 M€** ; DFN / EBITDA **4,39** : au-dessus de 4,25 (prêt actuel et offre B), sous 4,75 (offre A : marge de 7,05 M€, l'EBITDA ne peut baisser que jusqu'à 18,32 M€, soit − 7,5 %) ; capitaux propres **81,00 M€** ; DFN / capitaux propres **1,07** (0,75 avant) | 0,5 |
| 2.6-02 | Dividende : résultat net 4,20 − 15,00 × 6,50 % × 0,75 = **3,47 M€** ; BPA **0,58 €** (0,70 avant) ; 2,50 € par action : KERDALIS 10,20 M€, famille 3,90 M€, cadres 0,90 M€ ; nombre d'actions et répartition du capital inchangés (68 / 26 / 6 %) | 0,5 |
| 2.6-03 | Rachat : 300 000 × 18,00 = **5,40 M€** ; DFN **77,40 M€** ; DFN / EBITDA **3,91** ; capitaux propres **90,60 M€** ; DFN / capitaux propres **0,85** | 0,5 |
| 2.6-04 | Rachat : résultat net 4,20 − 5,40 × 6,50 % × 0,75 = 3,94 M€ ; 5 700 000 actions ; BPA **0,69 €** : légère baisse, car le coût après impôt de la dette (4,88 %) dépasse le rapport bénéfice / prix (0,70 / 18,00 = 3,89 %) | 0,5 |
| 2.6-05 | Répartition après le rachat : KERDALIS **71,58 %**, famille **22,11 %**, cadres **6,32 %** | 0,5 |
| 2.6-06 | Gestion du capital : le dividende financé par la dette rend 10,20 M€ au fonds avant sa sortie, augmente son rendement et le levier, sans changer le capital ; le rachat donne de la liquidité au seul actionnaire qui la demande, réduit le nombre d'actions, renforce KERDALIS et réduit la famille ; prix de 18,00 € supérieur aux capitaux propres par action (16,00 €) : transfert de valeur possible ; signaux envoyés aux prêteurs et aux futurs acquéreurs | 0,5 |
| 2.6-07 | Structure financière et avis : le dividende n'est possible qu'avec l'offre A et ne laisse que 7,05 M€ de marge sur la clause financière, alors que l'activité française recule et que le prêt est variable ; le rachat reste sous 4,25 mais rend aussi l'offre B impossible ; les deux ensemble porteraient le ratio à 4,67 ; avis argumenté (par exemple : rachat limité accepté ou étalé, dividende réduit ou reporté, ou refus des deux et choix de l'offre B) | 0,5 |

**Les effets chiffrés (items 2.6-01 à 2.6-05, M€ sauf mention).**

| | Avant (31/12/2026) | Dividende exceptionnel | Rachat de 300 000 actions |
|---|---:|---:|---:|
| Montant versé | | 15,00 | 5,40 |
| Dette financière nette hors location | 72,00 | 87,00 | 77,40 |
| DFN / EBITDA (19,80) | 3,64 | **4,39** | **3,91** |
| Capitaux propres | 96,00 | 81,00 | 90,60 |
| DFN / capitaux propres | 0,75 | **1,07** | **0,85** |
| Intérêts supplémentaires après impôt (6,50 % × 0,75) | | − 0,73 | − 0,26 |
| Résultat net pro forma | 4,20 | 3,47 | 3,94 |
| Nombre d'actions | 6 000 000 | 6 000 000 | 5 700 000 |
| **BPA (€)** | **0,70** | **0,58** | **0,69** |
| KERDALIS / famille / cadres | 68 / 26 / 6 % | 68 / 26 / 6 % | **71,58 / 22,11 / 6,32 %** |

Dividende : intérêts 15,00 × 6,50 % = 0,975 M€, soit 0,73125 M€ après impôt ; résultat 3,46875 M€ ; BPA 3 468 750 / 6 000 000 = **0,58 €**. Le seuil de 4,25 permettrait une DFN de 84,15 M€ : le dividende le dépasse de 2,85 M€. Avec la clause de 4,75 de l'offre A, la DFN pourrait atteindre 94,05 M€ : marge de **7,05 M€**, et l'EBITDA ne pourrait baisser que jusqu'à 87,00 / 4,75 = 18,32 M€ (− 7,5 %).

Rachat : intérêts 5,40 × 6,50 % × 0,75 = 0,26325 M€ ; résultat 3 936 750 € ; BPA 3 936 750 / 5 700 000 = **0,69 €**. Un rachat financé par dette n'accroît le BPA que si le coût après impôt de la dette est inférieur au rapport bénéfice / prix : ici 4,875 % contre 0,70 / 18,00 = 3,89 % (le prix représente 25,7 fois le BPA), d'où une légère baisse. Répartition : KERDALIS 4 080 000 / 5 700 000 = **71,58 %**, famille 1 260 000 / 5 700 000 = **22,11 %**, cadres 360 000 / 5 700 000 = **6,32 %**.

**Ce que révèlent les deux opérations (item 2.6-06).** La gestion du capital est un levier de politique financière : distribuer, racheter ou garder les fonds modifie la structure financière, les indicateurs par action et le partage de la valeur entre associés.
- Le **dividende exceptionnel** est une recapitalisation par la dette : le groupe s'endette de 15,00 M€ pour les rendre aux associés. KERDALIS reçoit 10,20 M€ un an avant sa sortie prévue : son rendement s'améliore, car il récupère une partie de sa mise plus tôt, et le risque est reporté sur le groupe et ses prêteurs. Le capital ne change pas, mais les capitaux propres baissent de 15,6 % et le BPA de 17 %. La demande révèle l'horizon du fonds, qui n'est pas celui de la famille.
- Le **rachat** répond à un besoin de liquidité d'un actionnaire minoritaire d'une société non cotée, qui n'a pas de marché pour vendre. Il réduit le nombre d'actions et fait passer KERDALIS de 68 % à 71,58 % sans qu'il débourse rien, tandis que la famille descend à 22,11 %. Son prix (18,00 €) dépasse les capitaux propres par action (16,00 €) : si la valeur réelle de l'action est inférieure, les associés restants transfèrent de la valeur à la famille ; si elle est supérieure, c'est l'inverse. Rachat et dividende sont deux façons de rendre de la trésorerie aux associés : le dividende traite tous les associés de la même façon, le rachat seulement ceux qui vendent.
- Les deux opérations envoient un signal aux prêteurs et aux futurs acquéreurs : une distribution financée par la dette juste avant une cession peut être lue comme la volonté du vendeur de récupérer sa mise avant de transmettre un groupe plus endetté.

**Structure financière et avis (item 2.6-07).** Le dividende porte l'endettement à 4,39 fois l'EBITDA et à 1,07 fois les capitaux propres ; il impose l'offre A, plus chère (question 2.2), à taux variable (question 2.3), et ne laisse que 7,05 M€ de marge alors que l'activité française recule et que le leu baisse (question 2.4). Le rachat est modeste (5,40 M€, ratio de 3,91), mais il interdit lui aussi l'offre B (ratio au-dessus de 3,50). Les deux ensemble porteraient le ratio à 4,67, presque au plafond de 4,75, et la dette à 90,40 M€, au-delà des 85,00 M€ que permet le prêt unitranche. Avis possible : accepter le rachat, éventuellement en deux fois, parce qu'il règle un besoin réel de liquidité de la famille pour un montant que le groupe peut porter ; refuser ou réduire le dividende exceptionnel, ou le subordonner à une marge minimale sur la clause financière. Toute recommandation cohérente avec les chiffres est acceptée.

**Réponses tolérées** : BPA du dividende calculé sans le coût de la dette (0,70 €) si le candidat écrit que le résultat est supposé inchangé (0,25 point au plus sur l'item 2.6-02) ; ratios avec dettes de location (96,00 / 19,80 = 4,85 pour le dividende) si le candidat le justifie et rappelle que la clause financière les exclut ; capitaux propres non diminués du rachat si l'hypothèse de conservation des titres est écrite (l'annexe prévoit leur annulation : 0,25 point au plus sur l'item 2.6-03).

**Erreurs fréquentes**
- Annoncer une hausse du BPA après le rachat sans compter le coût de la dette (oubli courant : 4,20 / 5,70 = 0,74 €).
- Oublier que le dividende et le rachat réduisent les capitaux propres et augmentent la dette nette (`JUR-I04`).
- Développer les conditions juridiques ou fiscales du rachat (hors programme : les conditions sont des faits d'énoncé).
- Répartir le capital après le rachat sur 6 000 000 d'actions.

**Références** : F05 § 2.1 (théories de la distribution, agence, signal) et § 3 (rachat d'actions : BPA après rachat, condition de relution, transfert de richesse, annulation) [S] ; F04 § 4 (DFN / EBITDA, gearing, seuils des prêteurs) [S] ; programme 4.2.a et 7.2.b, guide p. 68-69 (rachats d'actions : effets sur le nombre d'actions, le BPA, les capitaux propres, la perception des investisseurs ; rachat comme alternative au dividende) et p. 82 (effets sur le levier, l'autonomie financière, la capacité de remboursement) [V] ; synthèse du jury `JUR-I04` [V].

---

### 2.7 La dette discipline-t-elle la direction ? (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.7-01 | Argument de M. VERNISSAC : théorie de l'agence (Jensen et Meckling, 1976) et flux de trésorerie disponibles (Jensen, 1986) : la dette oblige à verser chaque année des intérêts et à rembourser, ce qui retire aux dirigeants la trésorerie qu'ils pourraient consacrer à des projets peu rentables ; application : un groupe mûr en France, qui dégage des flux réguliers ; limites : la discipline vaut pour un métier sans besoin d'investir, pas pour la Roumanie en croissance, et la dette crée un conflit entre associés et prêteurs (distribuer avant la sortie) | 0,5 |
| 2.7-02 | Théorie du compromis (Myers, 1977) : l'endettement optimal équilibre l'économie d'impôt (15,00 × 6,50 % × 25 % = **0,24 M€** par an pour le dividende) et les coûts de difficultés financières (clause financière, taux variable, volumes en recul, leu en baisse, perte de clients bancaires) ; craintes de Mme LEPRÉVOST fondées : marge de 7,05 M€ seulement ; le financement hiérarchique (Myers et Majluf, 1984) peut être cité ; conclusion argumentée | 0,5 |

**L'argument de la discipline (item 2.7-01).** Pour Jensen et Meckling (1976), les dirigeants, mandataires des actionnaires, peuvent poursuivre leurs propres objectifs ; la dette est l'un des mécanismes qui alignent leurs intérêts sur ceux des actionnaires. Jensen (1986) l'applique aux entreprises qui dégagent plus de trésorerie qu'elles n'ont de projets rentables : en les endettant, on les oblige à verser cette trésorerie aux prêteurs plutôt qu'à la gaspiller. L'argument de M. VERNISSAC vaut pour le transport de fonds en France, métier mûr qui dégage des flux réguliers (EBITDA de 19,80 M€) et n'a plus de grands projets. Il vaut moins pour le groupe entier : la Roumanie progresse de 20 % et l'appel d'offres de la Banca MIRELVA demande de la trésorerie ; une dette trop lourde peut faire renoncer à des projets rentables. Et la dette crée d'autres coûts d'agence : un fonds qui distribue avant de vendre transfère du risque aux prêteurs, aux autres associés et au futur acquéreur.

**Le compromis et les craintes de Mme LEPRÉVOST (item 2.7-02).** Selon la théorie du compromis (Myers, 1977), l'endettement est utile tant que l'économie d'impôt sur les intérêts dépasse les coûts de difficultés financières. Le dividende financé par la dette apporte une économie d'impôt d'environ 0,24 M€ par an ; il rapproche le groupe de sa clause financière (marge de 7,05 M€, baisse de l'EBITDA tolérée de 7,5 %), dans un métier dont les volumes reculent, avec un taux variable et un leu qui baisse. Un dépassement de la clause obligerait à renégocier, à payer des commissions ou à céder des actifs dans de mauvaises conditions, et pourrait inquiéter les banques clientes, qui confient leurs fonds au groupe (le nantissement de la question 2.1 montre qu'elles surveillent sa solidité). Les craintes de Mme LEPRÉVOST sont donc fondées. On peut aussi relever que le financement hiérarchique (Myers et Majluf, 1984) place la dette après l'autofinancement : ici, la dette ne finance pas un investissement, mais une distribution. Conclusion possible : un endettement modéré discipline la direction, mais le niveau visé par le dividende dépasse ce que le métier peut porter sans risque ; un rachat limité et le choix de l'offre la moins chère sont plus cohérents avec la théorie du compromis.

**Réponses tolérées** : toute conclusion argumentée et chiffrée, y compris en faveur du dividende si le candidat discute la marge sur la clause financière et propose une couverture du taux ; mention de la neutralité de Modigliani et Miller comme point de départ ; référence à la seule théorie de l'agence (Jensen et Meckling) sans Jensen (1986).

**Erreurs fréquentes**
- Mal attribuer les théories : le compromis est attribué par le programme à Myers (1977), le financement hiérarchique à Myers et Majluf (1984) (`JUR-T14`).
- Exposer les théories sans les relier aux chiffres du cas (ratio de 4,39, marge de 7,05 M€) (`JUR-T13`).
- Confondre la théorie de l'agence, centrée sur la relation entre actionnaires et dirigeants (et entre actionnaires et prêteurs), avec l'approche de toutes les parties prenantes (Freeman).

**Références** : F10 (Jensen et Meckling, 1976 : agence, la dette comme mécanisme d'alignement ; Jensen, 1986, flux de trésorerie disponibles, référence associée ; Myers, 1977 : théorie du compromis, attribution du programme ; Myers et Majluf, 1984 : financement hiérarchique) [V programme 2.1 et 7.2 ; S] ; F05 § 2.1 (agence et distribution) [S] ; programme 7.2.d, guide p. 82 (mobiliser les théories du choix de financement pour justifier une décision, sans les démontrer) [V].
