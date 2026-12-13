# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 111 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières, F02 coût du capital, F06 marchés financiers et finance comportementale, F07 risques de taux et de change, trésorerie, F10 auteurs et théories, F11 données de marché, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (portefeuilles de deux actifs, bêtas, ratios de Sharpe et de Treynor, corrélations de 1 et de − 1, décomposition du risque, alpha de Jensen ; MEDAF ; rentabilité sur une période et valeur théorique ; centralisation de trésorerie ; position de change, vente à terme, option de vente ; tunnel de taux et valeur temps du cap ; coût actuariel des deux financements, annuité ; barème, liste noire, hors-programme ; montants placés, frais de gestion, sensibilité, cours d'équivalence entre option et terme, intérêts et capital restant dû vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple une rentabilité espérée ou un bêta erronés à la question 3.1, repris dans les ratios de la question 3.3 ou dans la rentabilité nette de la question 3.5, ou un cours à terme erroné repris dans la comparaison de la question 3.8). Les questions 3.6 à 3.10 sont indépendantes des questions 3.1 à 3.5 et entre elles.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Montants placés, rentabilité espérée, écart-type et bêta du portefeuille 70/30 ; écart-type avec une corrélation de 1 (moyenne pondérée) et de − 1 ; rôle de la corrélation, diversification au sens de Markowitz, allocation et calendrier des chantiers | `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) | 2,5 |
| 3.2 Rentabilité exigée de MURANDIS selon le MEDAF ; risque systématique et spécifique de l'action ; seul le risque systématique est rémunéré ; lien avec l'activité du groupe | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.2.c` Maîtriser les principaux modèles d'évaluation du risque financier utilisés en finance | 1,5 |
| 3.3 Rentabilité espérée sur un an de MURANDIS (dividende et plus-value) et valeur théorique sur une période ; portefeuille obligations + MURANDIS ; ratios de Sharpe et de Treynor, choix du ratio | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 2 |
| 3.4 Écarts à la rationalité : biais de familiarité, d'excès de confiance et d'extrapolation ; encadrement des décisions de placement | `5.1.d` Maîtriser les grands enseignements de la finance comportementale | 1 |
| 3.5 Frais et rentabilité nette de la gestion bancaire et de la gestion pilotée par algorithme ; apport et limites de l'algorithme ; place des nouveaux acteurs | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1,5 |
| 3.6 Horizon moyen pondéré des décaissements et duration ; sensibilité de la poche obligataire, perte estimée pour une hausse de 1,20 point ; relation inverse ; risque principal d'un portefeuille adossé | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt | 1,5 |
| 3.7 Intérêts sans et avec centralisation, gain ; apport de ROUGISSAC ; conditions de mise en œuvre | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie | 1,5 |
| 3.8 Position en livres sterling, contre-valeur totale, baisse de 5 % ; cours à terme et report ; option de vente : prime, valeur intrinsèque et valeur temps, trois cas ; recommandation | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 2 |
| 3.9 Taux effectif du prêt couvert par le tunnel dans trois scénarios, bornes ; prime nulle, valeur temps du cap ; gré à gré ou marché organisé | `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 1,5 |
| 3.10 Annuité du prêt, taux actuariel avant impôt des deux financements et après impôt du placement privé ; financement direct et intermédié, rôle des banques | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle | 2 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 5.3 = 4,5 points (5.3.a = 1 avec 3.2-02 et 3.2-03 ; 5.3.b = 1,5 avec 3.1-03 et 3.1-04 ; 5.3.c = 2 avec 3.1-01, 3.1-02, 3.3-03 et 3.3-04), 5.2 = 1,5 point (5.2.b = 1 avec 3.3-01 et 3.3-02 ; 5.2.c = 0,5 avec 3.2-01), 5.1 = 2 points (5.1.d = 1 ; 5.1.a = 1 avec 3.10-03), 5.4 = 1,5 point (5.4.a = 1 avec 3.5-01 et 3.5-02 ; 5.4.b = 0,5 avec 3.5-03), 6.1 = 1,5 point (6.1.a), 6.2 = 3 points (6.2.a = 1,5 ; 6.2.b = 0,5 avec 3.9-01 ; 6.2.c = 1 avec 3.9-02 et 3.9-03), 6.3 = 2 points (6.3.a = 0,5 avec 3.8-01 ; 6.3.b = 0,5 avec 3.8-02 ; 6.3.d = 1 avec 3.8-03 et 3.8-04), 7.2 = 1 point (7.2.a avec 3.10-01 et 3.10-02). Part du calcul : environ 9,5 points. Part de l'analyse : environ 7,5 points. Les questions 3.6 à 3.10, indépendantes du portefeuille, rapportent 8,5 points : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les rentabilités espérées, les écarts-types, les bêtas et les coefficients de corrélation sont fournis (5.3.b, 5.3.c) : le candidat ne calcule aucune corrélation, ne combine jamais plus de deux actifs et ne cherche pas le portefeuille de variance minimale ni aucun portefeuille optimal. La duration de la poche obligataire, les primes des options et les cours sont donnés (6.2.a, 6.2.c, 6.3.d) : aucune option n'est valorisée. Les conditions de la convention de trésorerie, du placement privé, du prêt et de l'engagement de remise en état sont des faits d'énoncé : aucune règle de droit des sociétés, aucune imposition des opérations intragroupe et aucun traitement dans les comptes n'est attendu (exclusions de 6.1 et 7.2). Le dossier ne suppose aucun résultat des dossiers 1 et 2 : les montants du portefeuille et des deux financements sont posés en hypothèse.

---

### 3.1 Portefeuille de deux fonds et diversification (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Montants : fonds obligataire **4,20 M€**, fonds indiciel **1,80 M€** ; rentabilité espérée = 0,70 × 4,40 % + 0,30 × 9,00 % = **5,78 %** ; bêta = 0,70 × 0,06 + 0,30 × 1,00 = **0,34** (0,342) | 0,5 |
| 3.1-02 | Variance = 0,49 × 0,0025 + 0,09 × 0,0256 + 2 × 0,70 × 0,30 × (− 0,20) × 0,05 × 0,16 = **0,002857** ; écart-type **5,35 %** | 0,5 |
| 3.1-03 | Écart-type avec une corrélation de 1 = moyenne pondérée des écarts-types = **8,30 %** ; avec une corrélation de − 1 : \|3,50 − 4,80\| = **1,30 %** ; l'écart-type de 5,35 % se situe entre les deux : 2,95 points de risque en moins que sans diversification, pour la même rentabilité espérée de 5,78 % | 0,5 |
| 3.1-04 | Rôle de la corrélation et diversification au sens de Markowitz (1952) : le risque d'un portefeuille dépend des covariances ; une corrélation négative entre obligations et actions amortit les baisses ; la diversification élimine le risque spécifique, pas le risque de marché ; part de 70 % en obligations justifiée par le premier chantier, dans six ans, et par le second objectif ; réduction progressive de la part en actions à l'approche de chaque chantier | 1 |

**Calcul (items 3.1-01 et 3.1-02).**

| | Fonds obligataire | Fonds indiciel | Portefeuille 70/30 |
|---|---:|---:|---:|
| Poids | 70 % | 30 % | 100 % |
| Montant placé | 4,20 M€ | 1,80 M€ | 6,00 M€ |
| Rentabilité espérée | 4,40 % | 9,00 % | 3,08 % + 2,70 % = **5,78 %** |
| Écart-type | 5,00 % | 16,00 % | **5,35 %** |
| Bêta | 0,06 | 1,00 | 0,042 + 0,30 = **0,34** |

Variance : 0,49 × 0,0025 = 0,001225 ; 0,09 × 0,0256 = 0,002304 ; 2 × 0,70 × 0,30 × (− 0,20) × 0,05 × 0,16 = − 0,000672 ; total **0,002857**, d'où un écart-type de √0,002857 = **5,35 %**.

**Effet de la corrélation (item 3.1-03).** Si les deux fonds variaient exactement ensemble (corrélation de 1), l'écart-type du portefeuille serait la moyenne pondérée de leurs écarts-types : 0,70 × 5,00 % + 0,30 × 16,00 % = **8,30 %**. S'ils variaient exactement en sens inverse (corrélation de − 1), les variations se compenseraient et l'écart-type tomberait à |0,70 × 5,00 % − 0,30 × 16,00 %| = **1,30 %**. Avec la corrélation fournie de − 0,20, il vaut **5,35 %** : la diversification retire 2,95 points de risque par rapport à la moyenne pondérée, sans rien retirer à la rentabilité espérée de 5,78 %. L'écart-type du portefeuille est même à peine supérieur à celui du fonds obligataire seul (5,00 %), pour 1,38 point de rentabilité espérée en plus.

**Analyse (item 3.1-04).** Markowitz (1952) montre que le risque d'un portefeuille ne se résume pas à la moyenne des risques des titres : il dépend de la façon dont ils varient ensemble, mesurée par la covariance (ou la corrélation). Plus la corrélation est faible, plus la combinaison réduit le risque ; une corrélation négative, comme ici, signifie que les obligations ont tendance à monter quand les actions baissent, ce qui amortit les chocs. La diversification supprime le risque propre à chaque émetteur (risque spécifique), mais pas le risque commun à tous les actifs (risque de marché) : le fonds indiciel est déjà entièrement diversifié.

Pour SOLBRÈZE, le portefeuille doit payer 10,00 M€ de travaux à des dates connues. Le premier chantier (1,80 M€) a lieu dans six ans : une perte forte sur les actions juste avant ce paiement ne pourrait pas être rattrapée. La part de 70 % en obligations protège donc les premiers décaissements et répond au second objectif de Mme GALBRUN (fonds disponibles même si le groupe va mal) ; la part de 30 % en actions, dont l'horizon va jusqu'en 2042, porte une partie de la rentabilité. L'allocation ne doit pas rester figée : la part en actions peut être maintenue tant que les chantiers sont lointains, puis réduite à l'approche de chacun, pour que l'argent nécessaire soit placé en obligations quelques années avant d'être payé.

**Réponses tolérées** : bêta de 0,342 ; variance exprimée en %² (28,57) ; écart-type avec une corrélation nulle (5,94 %) présenté en complément ; montants placés oubliés si les poids sont appliqués correctement par la suite (0,25 point retiré sur l'item 3.1-01) ; part plus élevée en actions défendue par la longueur de l'horizon moyen, si le calendrier du premier chantier est discuté.

**Erreurs fréquentes**
- Oublier le terme de covariance (2 w₁ w₂ ρ σ₁ σ₂), ou son signe négatif.
- Additionner les écarts-types au lieu des variances, ou oublier d'élever les poids au carré.
- Recalculer une corrélation que l'énoncé fournit, ou chercher une allocation optimale que la question ne demande pas.
- Réponse de cours sans lien avec le calendrier des chantiers (`JUR-T13`) ; Markowitz non cité (`JUR-T14`).

**Références** : F10 (Markowitz, 1952) [V programme 5.3 ; S] ; F07 § 4.2 (supports de placement, horizon et couple rentabilité-risque) [S] ; programme 5.3.b et 5.3.c, guide p. 76-77 (rentabilité, variance et écart-type d'un portefeuille de deux titres ; rôle de la corrélation ; coefficients de corrélation fournis) [V].

---

### 3.2 MEDAF, risque systématique et risque spécifique de MURANDIS (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Rentabilité exigée de MURANDIS = 4,00 % + 1,30 × 5,00 % = **10,50 %** ; bêta supérieur à 1 : l'action amplifie les mouvements du marché, d'où une prime de risque de 6,50 points | 0,5 |
| 3.2-02 | Variance 0,30² = 0,090000 ; part liée au marché (systématique) 1,30² × 0,16² = **0,043264 (48,07 %)** ; part propre à MURANDIS (spécifique) **0,046736 (51,93 %)** ; écarts-types 20,80 % et 21,62 % | 0,5 |
| 3.2-03 | Seul le risque systématique est rémunéré, car le risque spécifique s'élimine sans coût par la diversification ; dans un portefeuille de deux lignes, l'action isolée apporte près de 52 % de risque non rémunéré ; la corrélation de 0,75 avec le chiffre d'affaires de SOLBRÈZE signifie que le portefeuille baisserait en même temps que l'activité du groupe, contre le second objectif | 0,5 |

**Rentabilité exigée (item 3.2-01).** k = 4,00 % + 1,30 × 5,00 % = **10,50 %**. Avec un bêta de 1,30, l'action varie en moyenne de 1,3 % quand l'indice varie de 1 % : le marché exige 6,50 points de prime au-dessus du taux sans risque, contre 5,00 points pour l'indice.

**Décomposition (item 3.2-02).**

| Action MURANDIS | Variance | Part | Écart-type |
|---|---:|---:|---:|
| Totale (0,30²) | 0,090000 | 100 % | 30,00 % |
| Liée au marché (1,30² × 0,16²) | 0,043264 | 48,07 % | 20,80 % |
| Propre à MURANDIS (différence) | 0,046736 | 51,93 % | 21,62 % |

**Analyse (item 3.2-03).** Le risque systématique vient des mouvements de l'ensemble du marché (conjoncture, taux d'intérêt, inflation) ; le risque spécifique, des événements propres à l'entreprise (perte d'un client, accident industriel, prix du ciment). Selon le MEDAF (Sharpe, 1964), tout investisseur peut éliminer le risque spécifique en diversifiant : le marché ne le rémunère pas et seul le bêta fixe la rentabilité exigée. Un fonds indiciel n'a plus de risque spécifique ; MURANDIS en garde 51,93 % de sa variance. Dans un portefeuille de deux lignes, ce risque n'est ni diversifié ni payé. Le cas aggrave ce défaut : la corrélation de 0,75 entre l'action et le chiffre d'affaires de SOLBRÈZE montre qu'elle baisserait en même temps que l'activité du groupe, c'est-à-dire au moment où le groupe aurait le plus besoin d'un portefeuille intact. Le MEDAF lui-même suppose un investisseur diversifié, ce que le portefeuille dédié ne serait plus.

**Réponses tolérées** : décomposition présentée sur les écarts-types si la méthode est annoncée (les parts ne s'additionnent alors pas) ; corrélation de MURANDIS avec l'indice (1,30 × 16 / 30 = 0,69) et part systématique égale à son carré (48,07 %) ; limite du MEDAF citée en complément (un seul facteur, Fama et French, 1993 ; bêta estimé sur le passé), sans bonification.

**Erreurs fréquentes**
- Écrire 4,00 % + 1,30 × 9,00 % (rentabilité du marché au lieu de la prime de risque).
- Affirmer que le risque spécifique est rémunéré parce que l'action est plus volatile.
- Calculer le risque systématique avec le bêta au lieu du bêta au carré, ou avec l'écart-type de l'action au lieu de celui de l'indice.

**Références** : F02 § 2 (MEDAF, interprétation du bêta, limites) [S] ; F10 (Sharpe, 1964 ; Markowitz, 1952) [V programme 5.2 et 5.3 ; S] ; programme 5.3.a et 5.2.c, guide p. 75-76 (risque spécifique et systématique ; MEDAF) [V].

---

### 3.3 Action MURANDIS sur un an, portefeuille du banquier, ratios de Sharpe et de Treynor (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Rentabilité espérée = (1,20 + 43,60 − 40,00) / 40,00 = **12,00 %**, dont rendement du dividende **3,00 %** et plus-value **9,00 %** | 0,5 |
| 3.3-02 | Valeur théorique = (1,20 + 43,60) / 1,105 = **40,54 €**, légèrement au-dessus du cours de 40,00 € ; cet écart repose entièrement sur la prévision de l'analyste de la banque | 0,5 |
| 3.3-03 | Portefeuille 70 % obligataire / 30 % MURANDIS : rentabilité espérée **6,68 %** ; variance 0,001225 + 0,008100 + 0,000630 = 0,009955, écart-type **9,98 %** ; bêta **0,43** (0,432) | 0,5 |
| 3.3-04 | Sharpe : banque **0,33**, banquier **0,27** ; Treynor : **5,20** et **6,20** points ; le ratio de Sharpe convient (portefeuille dédié isolé, risque total à supporter) et classe la proposition de la banque en tête ; conclusion : refuser MURANDIS | 0,5 |

**Action sur une période (items 3.3-01 et 3.3-02).** Rendement du dividende : 1,20 / 40,00 = **3,00 %** ; plus-value attendue : (43,60 − 40,00) / 40,00 = **9,00 %** ; rentabilité espérée sur un an : **12,00 %**. Valeur théorique sur une période au taux exigé : (1,20 + 43,60) / 1,105 = **40,54 €**. Selon l'analyste, l'action serait légèrement sous-évaluée (1,36 % au-dessus du cours). Mais cet écart repose entièrement sur un cours de 43,60 € prévu par l'analyste de la banque qui propose l'opération. Si le marché est efficient au sens semi-fort (Fama, 1970), une information publique sur le secteur est déjà dans le cours, et un écart aussi faible relève de l'erreur de prévision plutôt que d'une occasion durable.

**Portefeuille du banquier (item 3.3-03).**

| | Fonds obligataire | Action MURANDIS | Portefeuille 70/30 |
|---|---:|---:|---:|
| Rentabilité espérée | 4,40 % | 12,00 % | 3,08 % + 3,60 % = **6,68 %** |
| Écart-type | 5,00 % | 30,00 % | **9,98 %** |
| Bêta | 0,06 | 1,30 | 0,042 + 0,39 = **0,43** |

Variance : 0,49 × 0,0025 = 0,001225 ; 0,09 × 0,09 = 0,008100 ; 2 × 0,70 × 0,30 × 0,10 × 0,05 × 0,30 = 0,000630 ; total **0,009955**, écart-type **9,98 %**.

**Ratios (item 3.3-04).**

| | Proposition de la banque (obligataire + indiciel) | Proposition de M. FONTARIVE (obligataire + MURANDIS) |
|---|---:|---:|
| Prime de risque espérée | 5,78 % − 4,00 % = 1,78 point | 6,68 % − 4,00 % = 2,68 points |
| Ratio de Sharpe | 1,78 / 5,35 = **0,33** | 2,68 / 9,98 = **0,27** |
| Ratio de Treynor | 1,78 / 0,342 = **5,20** points | 2,68 / 0,432 = **6,20** points |

Le ratio de Sharpe rapporte la prime de risque au risque total (écart-type), le ratio de Treynor au seul risque systématique (bêta) : Treynor ne convient qu'à un portefeuille déjà diversifié, ou à une ligne d'un portefeuille plus large. Le portefeuille dédié est isolé : il doit payer seul les travaux et supporte tout son risque, spécifique compris. Le ratio de Sharpe est donc le bon critère, et il classe la proposition de la banque en tête (0,33 contre 0,27) : le banquier propose 0,90 point de rentabilité espérée en plus pour un écart-type presque doublé (9,98 % contre 5,35 %). La proposition de M. FONTARIVE doit être refusée, même si, nette des frais de la banque, sa rentabilité espérée (5,78 %) dépasserait l'objectif : ce surplus vient d'un risque non rémunéré et d'une prévision.

**Réponses tolérées** : rentabilité espérée calculée comme 3,00 % + 9,00 % ; ratios de Treynor exprimés en fraction (0,0520 et 0,0620), ou calculés avec les bêtas arrondis (5,24 et 6,23 points) ; ratio de Sharpe de 0,33 ou 0,34 selon l'arrondi de l'écart-type ; en complément valorisé dans l'item 3.3-02 ou 3.3-04 (sans dépasser leur barème) : alpha de Jensen de 1,50 point (12,00 % − 10,50 %), cours de 43,00 € dans un an qui suffirait à donner les 10,50 % exigés, ou ratios recalculés avec la rentabilité exigée (6,23 % ; Sharpe 0,22 ; Treynor 5,16 points, sous celui de la banque), qui montrent que l'avantage du banquier au ratio de Treynor vient de la prévision.

**Erreurs fréquentes**
- Oublier le dividende ou le compter deux fois dans la rentabilité sur un an.
- Actualiser le seul cours de 43,60 € sans le dividende, ou actualiser au taux sans risque.
- Retenir le ratio de Treynor pour un portefeuille non diversifié, ou classer par la rentabilité espérée seule.
- Prendre la prévision de l'analyste pour une certitude.

**Références** : F02 § 6 (valeur sur une période, rentabilité implicite) [S] ; F10 (Sharpe, 1964 ; Treynor, 1965 ; Fama, 1970) [V programme 5.1 à 5.3 ; S] ; programme 5.2.b et 5.3.c, guide p. 75-76 (rentabilité espérée et valeur théorique sur une période ; ratios de Sharpe et de Treynor et leur interprétation) [V].

---

### 3.4 Biais de comportement et règles de placement (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Biais de familiarité (« un secteur que vous connaissez ») chez M. FONTARIVE et M. SOLBRÈZE ; excès de confiance et illusion d'un avantage d'information de M. SOLBRÈZE (« nous le saurons avant tout le monde ») et du banquier (prévision jugée « prudente ») ; extrapolation de la hausse de 22 % (représentativité, Kahneman et Tversky, 1973) ; intérêt propre de la banque | 0,5 |
| 3.4-02 | Deux règles écrites et adoptées à froid : pas de titre d'une société dont l'activité dépend des mêmes marchés que le groupe, ni de ligne directe (supports diversifiés seulement) ; allocation cible avec rééquilibrage, réduite à l'approche des chantiers ; décisions par un comité sur des critères fixés d'avance (Sharpe, objectif net), sans référence à la performance récente | 0,5 |

**Biais (item 3.4-01).**
- **Familiarité** : M. FONTARIVE et M. SOLBRÈZE préfèrent ce qu'ils connaissent. Connaître le métier des matériaux ne dit rien du prix de l'action MURANDIS ; surtout, cette familiarité conduit le groupe à placer son épargne dans le secteur dont il dépend déjà, ce qui concentre le risque au lieu de le répartir (question 3.2).
- **Excès de confiance** : M. SOLBRÈZE croit pouvoir vendre « à temps » grâce aux commandes des négociants. Les tendances de la construction sont suivies par tous les analystes et les autres industriels : selon l'hypothèse d'efficience semi-forte (Fama, 1970), elles sont déjà dans le cours, et vendre avant les autres suppose une information que le marché n'a pas. M. FONTARIVE juge « prudente » une prévision qui fait tout l'écart avec le MEDAF (question 3.3).
- **Extrapolation** : la hausse de 22 % depuis janvier est prise pour une promesse ; c'est le biais de représentativité (Kahneman et Tversky, 1973), qui fait d'une série récente la règle.
- Le banquier n'est pas neutre : il gagne des frais et sa banque produit la prévision de l'analyste.
- Un investisseur rationnel au sens de la finance standard jugerait le placement sur sa rentabilité espérée et son risque total, dans le portefeuille, et ne tirerait aucun avantage d'une information déjà dans les prix : la proposition et la réaction s'écartent de ce modèle sur ces trois points.

**Encadrement (item 3.4-02).** Le comité financier devrait adopter, avant le placement et par écrit : une liste de supports autorisés, diversifiés (fonds ou fonds indiciels), excluant les actions isolées et les titres d'entreprises dont l'activité dépend de la construction ; une allocation cible avec des bornes et un rééquilibrage périodique, qui fait vendre ce qui a monté au lieu de le suivre, et une réduction programmée de la part en actions à l'approche de chaque chantier ; des critères de choix fixés d'avance (objectif net de 5,00 %, ratio de Sharpe), revus une fois par an et non après chaque mouvement de marché ; l'avis d'un conseil indépendant de la banque gérante. Des règles simples protègent mieux que l'intuition dans un environnement complexe (simplexité, Berthoz, 2009).

**Réponses tolérées** : biais de M. SOLBRÈZE qualifié d'illusion de contrôle ou de biais de confirmation, extrapolation qualifiée de mimétisme ou de biais de récence, s'ils sont reliés aux propos ; toute règle pertinente.

**Erreurs fréquentes**
- Réciter une liste de biais sans les rattacher aux propos de l'annexe 3.2 (`JUR-T13`), ou faire un exposé de psychologie.
- Attribuer les biais à Berthoz, ou le prix Nobel aux deux auteurs de 1973 (seul Kahneman l'a reçu) (`JUR-T14`).
- Oublier que le portefeuille dédié concentrerait le risque du groupe.

**Références** : F06 § 4.2 (biais à connaître : représentativité, excès de confiance, mimétisme) et § 3 (efficience) [S] ; F10 (Kahneman et Tversky, 1973 ; Fama, 1970 ; Berthoz, 2009) [V programme 5.1 ; S] ; programme 5.1.d, guide p. 74 (biais cognitifs et comportementaux des investisseurs, sans approfondissement psychologique) [V].

---

### 3.5 Gestion pilotée par algorithme et nouveaux acteurs (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Frais annuels : Banque VALCROIX 0,90 % × 6,00 M€ = **54 000 €** ; GÉRAXIA 0,35 % × 6,00 M€ = **21 000 €** ; économie **33 000 €** par an ; rentabilité espérée nette **4,88 %** avec la banque, **sous** l'objectif de 5,00 % (− 0,12 point), et **5,43 %** avec GÉRAXIA (+ 0,43 point) ; la banque devrait ramener ses frais à 0,78 % pour atteindre l'objectif | 0,5 |
| 3.5-02 | Apport de l'algorithme : coût, rééquilibrage automatique et discipline contre les biais, suivi quotidien ; limites : allocation fixée par un questionnaire conçu pour des particuliers, qui ne suit pas le calendrier des chantiers, méthode peu transparente (« boîte noire »), absence d'interlocuteur, jeune société (continuité), cyber-risque, comportements identiques de nombreux algorithmes | 0,5 |
| 3.5-03 | Nouveaux acteurs : entreprises de technologie financière qui prennent une partie du métier de gestion et de conseil des banques, à moindre coût ; elles restent dépendantes des banques (dépositaire) et sont agréées ; elles poussent les banques à baisser leurs frais ; recommandation argumentée (négocier les frais de la banque, ou confier la gestion à GÉRAXIA si l'allocation peut suivre le calendrier) | 0,5 |

**Calcul (item 3.5-01).**

| | Banque VALCROIX | GÉRAXIA |
|---|---:|---:|
| Rentabilité espérée avant frais | 5,78 % | 5,78 % |
| Frais de gestion | 0,90 % | 0,35 % |
| Rentabilité espérée nette | **4,88 %** | **5,43 %** |
| Écart avec l'objectif de 5,00 % | − 0,12 point | + 0,43 point |
| Frais annuels sur 6,00 M€ | **54 000 €** | **21 000 €** |

Avec la gestion de la banque, le portefeuille prudent de la question 3.1 n'atteint pas l'objectif : les frais de 0,90 % absorbent 0,12 point de trop. Pour l'atteindre, la banque devrait ramener ses frais à 5,78 % − 5,00 % = 0,78 % au plus. GÉRAXIA l'atteint avec 0,43 point de marge. Les 33 000 € d'économie annuelle s'accumulent sur quinze ans et pèsent davantage à mesure que le portefeuille grossit. Augmenter la part en actions pour atteindre l'objectif avec la banque irait contre le calendrier des chantiers (question 3.1).

**Apport et limites (item 3.5-02).** L'algorithme applique sans état d'âme une allocation et un rééquilibrage : il vend ce qui a monté et rachète ce qui a baissé, à l'inverse des biais repérés à la question 3.4 ; il utilise des fonds indiciels peu chers et rend compte chaque jour. Ses limites tiennent au cas : l'allocation est déduite d'un questionnaire pensé pour des particuliers (horizon, tolérance aux pertes), alors que le portefeuille de SOLBRÈZE doit payer des montants connus à des dates connues ; une allocation fixe à 70/30 ne réduit pas les actions à l'approche des chantiers, ce que la banque accepte de faire sur demande. La méthode de l'algorithme est peu transparente, la plateforme n'offre pas d'interlocuteur pour en discuter, et une jeune société peut disparaître ou changer d'offre (la conservation des titres par une banque dépositaire protège toutefois les actifs). Enfin, si de nombreux algorithmes suivent des règles proches, ils vendent ensemble dans les baisses et amplifient les mouvements de marché (mimétisme).

**Nouveaux acteurs (item 3.5-03).** GÉRAXIA est une entreprise de technologie financière qui automatise une partie du métier de gestion et de conseil, jusqu'ici réservée aux banques et à leurs sociétés de gestion. Ces acteurs abaissent les coûts et rendent l'offre plus transparente, mais ils restent liés aux banques (dépositaire, compte, fonds indiciels gérés par des grands gestionnaires) et doivent être agréés et contrôlés comme les autres gestionnaires. Leur arrivée pousse les banques à baisser leurs frais ou à proposer leur propre gestion automatisée. Recommandation : se servir de l'offre de GÉRAXIA pour obtenir de la Banque VALCROIX des frais d'au plus 0,78 %, la banque gardant l'avantage de pouvoir adapter l'allocation au calendrier des chantiers ; à défaut, confier le portefeuille à GÉRAXIA si elle peut programmer cette réduction progressive des actions.

**Réponses tolérées** : économie cumulée sur dix ou quinze ans, non actualisée ou actualisée, si l'hypothèse est écrite ; choix de GÉRAXIA ou de la banque s'il est argumenté par le coût et par l'adossement au calendrier ; mention de l'intelligence artificielle dans le conseil automatisé.

**Erreurs fréquentes**
- Comparer les frais sans les rapporter à l'objectif de rentabilité nette.
- Décrire la technique informatique de l'algorithme au lieu de son rôle, de ses avantages et de ses risques.
- Présenter la plateforme comme sans risque parce qu'elle est moins chère, ou la rejeter par principe.

**Références** : F06 § 6 (fintechs, IA en finance, conseil automatisé : rôle, avantages, risques) et § 4.2 (biais) [S] ; programme 5.4.a et 5.4.b, guide p. 51 (innovations financières, numérique, IA, fintechs, nouveaux acteurs) [V] ; synthèse du jury `JUR-M02` (nouveaux acteurs du financement) [V].

---

### 3.6 Horizon des décaissements et sensibilité de la poche obligataire (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Horizons depuis le 1er décembre 2027 : 6, 9, 12 et 15 ans ; horizon moyen pondéré = (1,80 × 6 + 2,40 × 9 + 2,20 × 12 + 3,60 × 15) / 10,00 = **11,28 ans**, soit 6,06 ans de plus que la duration de 5,22 ans ; même le premier chantier (6 ans) est un peu plus lointain que la duration | 0,5 |
| 3.6-02 | Poche de 4 200 000 € ; sensibilité = − 5,22 / 1,044 = **− 5,00** ; variation estimée = − 5,00 × 1,20 point = **− 6,00 %** ; perte **− 252 000 €** ; valeur estimée 3 948 000 € | 0,5 |
| 3.6-03 | Relation inverse : des coupons fixes valent moins quand le marché offre davantage, la valeur actuelle des flux baisse ; pour un portefeuille adossé à des décaissements situés en moyenne à 11 ans, la perte de prix est latente, et le réinvestissement des coupons et des remboursements à des taux plus élevés la compense puis la dépasse : le risque principal est une baisse des taux ; ne pas vendre après une hausse, rapprocher la duration de la poche de l'horizon des chantiers | 0,5 |

**Horizon des décaissements (item 3.6-01).**

| Chantier | Décaissement | Années depuis le 1er décembre 2027 | Montant × années |
|---|---:|---:|---:|
| Carrière A (2033) | 1,80 M€ | 6 | 10,80 |
| Carrière B (2036) | 2,40 M€ | 9 | 21,60 |
| Carrière C (2039) | 2,20 M€ | 12 | 26,40 |
| Carrière D (2042) | 3,60 M€ | 15 | 54,00 |
| **Total** | **10,00 M€** | | **112,80** |

Horizon moyen pondéré : 112,80 / 10,00 = **11,28 ans**, contre une duration de 5,22 ans pour la poche obligataire : l'écart est de 6,06 ans. Le premier chantier tombe peu après la duration ; les suivants sont bien plus lointains.

**Sensibilité (item 3.6-02).** La poche obligataire représente 70 % de 6,00 M€, soit 4 200 000 €. Sensibilité = − 5,22 / (1 + 0,044) = **− 5,00** : la valeur baisse d'environ 5 % pour une hausse d'un point des taux. Pour la hausse de 1,20 point envisagée par M. CAZALBOU : − 5,00 × 1,20 = **− 6,00 %**, soit **− 252 000 €** ; la poche vaudrait environ **3 948 000 €**.

**Analyse (item 3.6-03).** Une obligation à taux fixe verse des coupons figés. Quand les taux de marché montent, les nouvelles obligations rapportent davantage ; les anciennes ne trouvent preneur qu'à un prix plus bas, qui ramène leur rendement au niveau du marché : la valeur actuelle de leurs flux, actualisés à un taux plus élevé, diminue. La sensibilité mesure cette baisse, d'autant plus forte que la duration est longue.

Pour SOLBRÈZE, la perte de 252 000 € est une perte de valeur de marché, latente tant que les titres ne sont pas vendus. Le fonds réinvestit ses coupons et ses remboursements aux nouveaux taux ; comme il garde une duration à peu près constante, la compensation n'est qu'approchée, mais sur un horizon de plusieurs années, le supplément de revenus finit par compenser la perte de prix. Or l'argent ne sera payé qu'à partir de 2033, et en moyenne dans 11,28 ans : sur un tel horizon, une hausse des taux finit par profiter au portefeuille. Le risque principal d'un placement adossé à des décaissements lointains est plutôt une baisse des taux, qui réduirait les revenus réinvestis et la valeur acquise au moment des chantiers. Il ne faut donc pas vendre la poche après une hausse. On peut aussi rapprocher la duration de la poche de l'horizon des chantiers (obligations plus longues pour les carrières C et D), pour que les deux effets se compensent mieux.

**Réponses tolérées** : horizon moyen calculé en années civiles (2033 − 2027 = 6, etc.), qui donne le même résultat ; perte calculée sur 6,00 M€ par erreur de lecture (0,25 point au plus sur l'item 3.6-02) ; sensibilité présentée en valeur absolue avec le sens de la variation écrit ; horizon moyen actualisé, si la méthode est expliquée ; idée de l'adossement des durations exprimée sans le mot « immunisation ».

**Erreurs fréquentes**
- Confondre duration et sensibilité (perte de 5,22 × 1,20 = 6,26 %).
- Écrire qu'une hausse des taux augmente la valeur des obligations détenues.
- Oublier de pondérer l'horizon par les montants (moyenne simple de 10,5 ans).
- Conclure qu'il faut vendre la poche dès que les taux montent.

**Références** : F07 § 2.1 (relation inverse, duration, sensibilité) [S] ; programme 6.2.a, guide p. 78 (relation inverse valeur-taux ; logique de duration et de sensibilité ; diagnostic d'une exposition) [V].

---

### 3.7 Centralisation de la trésorerie (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.7-01 | Sans centralisation : intérêts payés au premier semestre (9,00 M€ de découverts × 5,40 % × 182 / 360 = 245 700,00 €), intérêts reçus 33 366,67 € puis 52 133,33 € ; total **− 160 200,00 €** | 0,5 |
| 3.7-02 | Avec la convention : soldes nets − 3,50 M€ puis + 8,50 M€ ; intérêts − 74 316,67 € et + 86 888,89 €, soit + 12 572,22 €, puis **+ 572,22 €** après 12 000 € de frais ; gain **160 772,22 €** par an | 0,5 |
| 3.7-03 | Apport de ROUGISSAC : ses excédents (4,00 M€ au premier semestre) financent les découverts saisonniers des tuileries et des briqueteries au lieu d'être placés à 1,20 % pendant que le groupe paie 5,40 % ; conditions : convention et taux interne, information quotidienne, autonomie et responsabilité des dirigeants de ROUGISSAC, risque concentré sur SOLBRÈZE SA, filiale britannique hors du dispositif, coût et dépendance envers la banque | 0,5 |

**Sans centralisation (item 3.7-01).** Intérêts = solde × taux × jours / 360.

| Société | 1er semestre (182 jours) | 2e semestre (184 jours) | Total |
|---|---:|---:|---:|
| SOLBRÈZE SA | − 6,00 M€ × 5,40 % : − 163 800,00 € | 2,00 M€ × 1,20 % : 12 266,67 € | − 151 533,33 € |
| SOLBRÈZE Briques | − 3,00 M€ × 5,40 % : − 81 900,00 € | 1,00 M€ × 1,20 % : 6 133,33 € | − 75 766,67 € |
| SOLBRÈZE Carrières | 1,50 M€ × 1,20 % : 9 100,00 € | 2,50 M€ × 1,20 % : 15 333,33 € | 24 433,33 € |
| ROUGISSAC | 4,00 M€ × 1,20 % : 24 266,67 € | 3,00 M€ × 1,20 % : 18 400,00 € | 42 666,67 € |
| **Total** | **− 212 333,33 €** | **52 133,33 €** | **− 160 200,00 €** |

**Avec la convention (item 3.7-02).** Solde net du compte centralisateur : − 6,00 − 3,00 + 1,50 + 4,00 = **− 3,50 M€** au premier semestre ; 2,00 + 1,00 + 2,50 + 3,00 = **+ 8,50 M€** au second. Intérêts : − 3 500 000 × 4,20 % × 182 / 360 = **− 74 316,67 €** ; 8 500 000 × 2,00 % × 184 / 360 = **+ 86 888,89 €** ; total + 12 572,22 €, puis **+ 572,22 €** après les 12 000 € de frais. Gain : 572,22 − (− 160 200,00) = **160 772,22 €** par an. Le groupe passe d'une charge nette d'intérêts à un résultat financier de trésorerie à peu près nul.

**Apport de ROUGISSAC et conditions (item 3.7-03).** Le gain vient surtout de la compensation : au premier semestre, les 5,50 M€ d'excédents de SOLBRÈZE Carrières et de ROUGISSAC réduisent de 9,00 à 3,50 M€ le découvert du groupe, au lieu de rapporter 1,20 % pendant que les tuileries et les briqueteries paient 5,40 %. ROUGISSAC, excédentaire aux deux semestres, apporte à elle seule 4,00 M€ d'excédents au moment où le groupe en a besoin : sans elle, le solde net du premier semestre serait de − 7,50 M€. La convention améliore aussi les taux (4,20 % au lieu de 5,40 % ; 2,00 % au lieu de 1,20 %), parce que la banque traite un montant plus important avec une seule société.

Conditions de mise en œuvre : une convention signée par chaque société, avec un taux interne proche des conditions du marché pour les avances entre sociétés ; un outil qui donne chaque jour la position de chaque compte ; l'adhésion des dirigeants de ROUGISSAC, qui perdent la libre disposition de leur trésorerie et dont la performance doit être mesurée en tenant compte des intérêts internes ; la solidité de SOLBRÈZE SA, qui concentre le risque de toutes les sociétés ; le maintien de SOLBRÈZE UK Ltd hors du dispositif (comptes en livres) ou un cash pooling notionnel plus tard ; enfin, la dépendance envers une seule banque pour un service quotidien. Les règles juridiques et fiscales de la convention ne sont pas attendues.

**Réponses tolérées** : intérêts à l'euro près ; gain calculé sans ROUGISSAC en complément (87 838,89 €), qui montre que ROUGISSAC apporte environ 73 000 € de gain supplémentaire ; présentation par la seule compensation (intérêts évités) si les taux de la convention sont aussi pris en compte ; mention d'un pool notionnel comme alternative.

**Erreurs fréquentes**
- Compter des intérêts débiteurs sur des soldes créditeurs, ou appliquer 365 jours au lieu de la base Exact/360.
- Oublier les frais de la convention, ou les intérêts reçus sans centralisation.
- Développer le droit de la convention de trésorerie (hors programme).

**Références** : F07 § 4.1 (cash pooling physique et notionnel, avantages, prérequis, aspects juridiques et fiscaux non développés) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.1.a, guide p. 77 (intérêt d'une centralisation, schémas usuels, prérequis et impacts sur le coût de financement ; taux et conditions bancaires fournis) [V].

---

### 3.8 Position en livres sterling, vente à terme et option de vente (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.8-01 | Position : **0,80**, **1,00** et **1,40 M GBP**, total **3,20 M GBP** ; position **longue** et **ouverte** : SOLBRÈZE perd si la livre baisse ; contre-valeur de la position totale **3 636 364 €** ; baisse de 5 % : cours 0,9263, effet **− 181 818 €** | 0,5 |
| 3.8-02 | Cours à terme = 0,8800 × (1 + 3,90 % × 92 / 360) / (1 + 2,65 % × 92 / 360) = **0,8828** ; 28 points ; l'euro est en **report** (la livre en déport), parce que le taux de la livre dépasse celui de l'euro ; montant garanti 1 400 000 / 0,8828 = **1 585 863 €** | 0,5 |
| 3.8-03 | Prime : 1,10 % × 1 400 000 = 15 400 GBP / 0,8800 = **17 500 €** ; valeur intrinsèque **nulle** (au comptant, la livre vaut 1 590 909 € contre 1 573 034 € au prix d'exercice), valeur temps **17 500 €** ; montants nets : 0,8400 : option abandonnée, 1 649 167 € ; 0,8800 : abandonnée, 1 573 409 € ; 0,9200 : exercée, 1 555 534 € ; terme 1 585 863 € dans les trois cas ; sans couverture 1 666 667 €, 1 590 909 € et 1 521 739 € | 0,5 |
| 3.8-04 | Recommandation : vente à terme pour une créance certaine (factures émises) ; l'option ne fait mieux que le terme que si le cours tombe sous 0,8732 ; au pire elle donne 30 329 € de moins ; réponse à M. CAZALBOU : l'option n'est pas gratuite, le « gain » est diminué de la prime, et le minimum garanti (1 555 534 €) est inférieur au terme ; l'option convient à des flux incertains (ventes prévues, offres en attente) ; couvrir la position nette (1 400 000 GBP) et non la seule créance | 0,5 |

**Position (item 3.8-01).**

| | Décembre 2027 | Janvier 2028 | 15 février 2028 | Total |
|---|---:|---:|---:|---:|
| Encaissements | 0,90 M GBP | 1,10 M GBP | 1,50 M GBP | 3,50 M GBP |
| Décaissements | 0,10 M GBP | 0,10 M GBP | 0,10 M GBP | 0,30 M GBP |
| Position | **0,80** | **1,00** | **1,40** | **3,20 M GBP** |
| Contre-valeur de la position totale (/ 0,8800) | | | | **3 636 364 €** |

La position est **longue** (SOLBRÈZE recevra plus de livres qu'elle n'en paiera) et **ouverte** (non couverte) : une baisse de la livre réduit les euros reçus. En cotation au certain, une baisse de 5 % de la livre porte le cours à 0,8800 / 0,95 = **0,9263** ; la position ne vaudrait plus que 3 454 545 €, soit **− 181 818 €**.

**Vente à terme (item 3.8-02).** 3,90 % × 92 / 360 = 0,9967 % ; 2,65 % × 92 / 360 = 0,6772 % ; F = 0,8800 × 1,009967 / 1,006772 = **0,8828**, soit 28 points au-dessus du comptant. Il faut plus de livres pour un euro à terme qu'au comptant : l'euro est en **report**, la livre en **déport**. Ce n'est pas une prévision de baisse de la livre : la banque qui achète les livres à terme les emprunte, les vend au comptant et place les euros ; elle paie 3,90 % sur les livres et ne reçoit que 2,65 % sur les euros, et répercute cet écart dans le cours (parité des taux d'intérêt). SOLBRÈZE recevra **1 585 863 €** quel que soit le cours du 15 février 2028.

**Option de vente (item 3.8-03).** Prime : 15 400 GBP, soit **17 500 €** au comptant. L'option donne le droit de vendre les livres au cours de 0,8900 ; elle est exercée si le cours constaté dépasse 0,8900 (la livre vaut alors moins que le prix garanti). Au 15 novembre 2027, vendre au comptant donne 1 590 909 €, plus que les 1 573 034 € du prix d'exercice : l'option est en dehors de la monnaie, sa valeur intrinsèque est **nulle** et sa prime est entièrement de la **valeur temps** (17 500 €), qui rémunère la possibilité d'une baisse de la livre d'ici l'échéance.

| Cours le 15 février 2028 | 0,8400 | 0,8800 | 0,9200 |
|---|---:|---:|---:|
| Sans couverture | 1 666 667 € | 1 590 909 € | 1 521 739 € |
| Vente à terme (0,8828) | 1 585 863 € | 1 585 863 € | 1 585 863 € |
| Option : exercice | non | non | oui (0,8900) |
| Option : montant avant prime | 1 666 667 € | 1 590 909 € | 1 573 034 € |
| Option : montant net de la prime | **1 649 167 €** | **1 573 409 €** | **1 555 534 €** |

**Recommandation (item 3.8-04).** L'option garantit au moins 1 555 534 € (1 573 034 € − 17 500 €), soit 30 329 € de moins que le terme ; elle ne fait mieux que le terme que si la livre s'apprécie sous 1 400 000 / (1 585 863 + 17 500) = **0,8732**. M. CAZALBOU a tort de la juger « forcément la meilleure » : elle laisse le gain d'une hausse de la livre, mais diminué de la prime, et sa protection commence plus bas que le cours à terme. Le terme n'« enferme » que dans un cours connu d'avance, ce qui est le but d'une couverture. Les créances sont certaines (factures émises) : la vente à terme est la couverture adaptée, d'autant que le groupe ne cherche pas à spéculer sur la livre. L'option convient à des flux incertains, par exemple les ventes britanniques encore à facturer pour 2028, où le terme deviendrait une position spéculative si la vente n'avait pas lieu. Le groupe couvre la position nette de 1 400 000 GBP : les 100 000 GBP de frais payés en livres se compensent d'eux-mêmes avec une partie de la créance. Les positions de décembre et de janvier appellent la même analyse.

**Réponses tolérées** : montants à l'euro près selon l'arrondi ; montant à terme calculé avec le cours non arrondi (1 585 877 €) ; prime convertie au cours à terme si l'hypothèse est écrite (0,25 point au plus sur l'item 3.8-03) ; vocabulaire « la livre est en déport » seul ; option recommandée pour une partie si l'argument d'un risque d'impayé ou d'un litige sur une facture est avancé.

**Erreurs fréquentes**
- Inverser la cotation (multiplier par le cours au lieu de diviser) ou confondre hausse du cours et hausse de la livre.
- Couvrir la créance brute de 1 500 000 GBP au lieu de la position nette.
- Croire que le cours à terme prévoit le cours futur.
- Exercer l'option de vente quand le cours est inférieur au prix d'exercice, ou oublier la prime dans le montant net.

**Références** : F07 § 3.1 (cotation, position, sens du risque) et § 3.3 (cours à terme par la parité des taux, report et déport ; options de change, prime donnée, valeur intrinsèque et valeur temps) [S] ; programme 6.3.a, 6.3.b et 6.3.d, guide p. 78-79 (position ouverte ou fermée, courte ou longue ; comptant et à terme ; résultat d'une option selon le cours à l'échéance, prime donnée) [V].

---

### 3.9 Tunnel à prime nulle sur le prêt à taux variable (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.9-01 | Euribor 1,75 % : intérêts 154 194,44 €, versement au titre du floor 25 277,78 €, coût net 179 472,22 €, taux effectif **3,55 %** (3,05 % sans couverture) ; 2,75 % : 204 750,00 €, **4,05 %** (4,05 %) ; 3,75 % : intérêts 255 305,56 €, versement reçu du cap 25 277,78 €, coût net 230 027,78 €, **4,55 %** (5,05 %) ; bornes **3,55 %** et **4,55 %** | 0,5 |
| 3.9-02 | Prime nulle : la prime du cap acheté (0,30 % par an) est payée par la prime du floor vendu (0,30 %) ; en échange, le groupe renonce à la baisse de l'Euribor sous 2,25 % ; à l'Euribor du jour (2,65 %), le cap est en dehors de la monnaie : valeur intrinsèque nulle, prime du premier trimestre de 2028 de 15 166,67 € entièrement en valeur temps (de même pour le floor) | 0,5 |
| 3.9-03 | Gré à gré : nominal, durée et dates sur mesure (20 M€, sept ans, Euribor du prêt), pas d'appel de marge, mais risque de contrepartie sur la banque et sortie coûteuse ; marché organisé : contrats standardisés de 1 M€, échéances fixes et courtes (risque de base et de date, renouvellements sur sept ans), chambre de compensation, dépôt de garantie, liquidité ; conclusion : le tunnel convient à un groupe qui veut borner son coût de financement | 0,5 |

**Calcul (item 3.9-01).** Fraction du trimestre : 91 / 360.

| Euribor 3 mois | 1,75 % | 2,75 % | 3,75 % |
|---|---:|---:|---:|
| Intérêts du prêt (Euribor + 1,30 %) | 154 194,44 € | 204 750,00 € | 255 305,56 € |
| Versement reçu du cap (au-delà de 3,25 %) | 0 | 0 | − 25 277,78 € |
| Versement payé au titre du floor (sous 2,25 %) | + 25 277,78 € | 0 | 0 |
| Coût net | 179 472,22 € | 204 750,00 € | 230 027,78 € |
| Taux effectif avec le tunnel | **3,55 %** | **4,05 %** | **4,55 %** |
| Taux sans couverture | 3,05 % | 4,05 % | 5,05 % |

Le taux effectif est borné entre 2,25 % + 1,30 % = **3,55 %** et 3,25 % + 1,30 % = **4,55 %**. Entre 2,25 % et 3,25 % d'Euribor, aucune option n'est exercée et le groupe paie le taux du marché. Exposition sans couverture : chaque point d'Euribor coûte 200 000 € par an sur 20 M€ (150 000 € après impôt).

**Prime nulle et valeur de la prime (item 3.9-02).** Le groupe achète un cap, qui lui verse la différence quand l'Euribor dépasse 3,25 %, et vend un floor, qui l'oblige à verser la différence quand l'Euribor tombe sous 2,25 %. Les deux primes, de 0,30 % par an chacune, se compensent : le groupe ne décaisse rien, mais il paie sa protection en renonçant à profiter d'une baisse de l'Euribor sous 2,25 % (dans le premier scénario, il paie 3,55 % au lieu de 3,05 %). Les primes sont données. À l'Euribor du jour de 2,65 %, le cap n'aurait rien à verser (2,65 % < 3,25 %) : sa valeur intrinsèque est nulle et sa prime du trimestre, 20 000 000 × 0,30 % × 91 / 360 = **15 166,67 €**, est entièrement de la valeur temps, qui rémunère la possibilité d'une hausse d'ici l'échéance. Il en va de même du floor (2,65 % > 2,25 %).

**Gré à gré ou marché organisé (item 3.9-03).** Le cap et le floor de la banque sont des options de gré à gré : leur nominal, leur durée et leurs dates suivent exactement le prêt (20 M€, sept ans, Euribor constaté au début de chaque trimestre), sans appel de marge ni dépôt de garantie ; en contrepartie, le groupe dépend de la solidité de la banque et ne peut sortir du contrat qu'en négociant avec elle. Les options sur contrats Euribor d'un marché organisé sont standardisées (contrats de 1 000 000 €, échéances trimestrielles fixes) : le nominal et les dates ne coïncident pas exactement avec le prêt (risque de base), elles portent sur des échéances proches, ce qui impose de les renouveler pendant sept ans, et elles exigent un dépôt de garantie et un suivi quotidien ; elles offrent en revanche la sécurité de la chambre de compensation, la liquidité et la transparence des prix. Pour une ETI sans salle des marchés, le tunnel de gré à gré est plus simple. Il convient à un groupe dont le chiffre d'affaires recule et qui préfère un coût de financement prévisible, borné entre 3,55 % et 4,55 %, à l'espoir d'une forte baisse des taux.

**Réponses tolérées** : versements présentés du point de vue de la banque avec le sens écrit ; taux effectif obtenu directement par le plancher ou le plafond augmenté de la marge, s'il est vérifié sur un scénario ; mention d'un cap seul comme alternative (prime de 15 166,67 € par trimestre, baisse conservée) ; décomposition faite sur la prime annuelle (60 000 €, entièrement en valeur temps) si la période est précisée.

**Erreurs fréquentes**
- Faire recevoir le versement du floor par l'emprunteur, ou oublier la marge de 1,30 %.
- Croire que le tunnel à prime nulle ne coûte rien : son coût est la baisse abandonnée.
- Calculer les intérêts sur 90 jours ou sur une base 365.
- Chercher à valoriser les options au lieu d'utiliser les primes données.

**Références** : F07 § 2.3 (cap, floor, collar, prime donnée, valeur intrinsèque et valeur temps) et § 2.4 (grille de choix : coût, protection, souplesse, marché, risque résiduel) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.2.b et 6.2.c, guide p. 78 (résultat d'un cap, d'un floor ou d'un collar, prime donnée ; contrats à terme et optionnels sur marchés organisés et de gré à gré ; décomposition de la valeur de l'option) [V].

---

### 3.10 Placement privé ou prêt bancaire, rôle des banques (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.10-01 | Placement privé : flux 14,775 M€ en date 0, − 0,75 M€ des années 1 à 6, − 15,75 M€ en année 7 ; taux actuariel **5,26 %** avant impôt ; après impôt (14,83125 ; − 0,5625 ; … ; − 15,5625) **3,94 %** | 0,5 |
| 3.10-02 | Prêt : annuité 15,00 × 0,046 / (1 − 1,046⁻⁷) = **2,5548 M€** ; flux 14,925 M€ puis − 2,5548 M€ ; taux actuariel **4,74 %** avant impôt (3,55 % après impôt, donné) ; le prêt coûte 0,52 point de moins avant impôt (0,39 après) ; mais le placement privé garde les 15,00 M€ pendant sept ans (le prêt rembourse 1,86 M€ dès l'année 1, capital restant dû 9,14 M€ après trois ans), sans garantie, avec un engagement moins contraignant ; risque de refinancement de 15,00 M€ en 2035 | 0,5 |
| 3.10-03 | Financement direct et intermédié : la banque produit de l'information privée sur un groupe non noté (relation de trente ans, asymétrie d'information, Akerlof, 1970), le surveille et lui rend d'autres services (centralisation, couvertures, lignes à court terme) ; le placement privé est un financement direct, mais organisé par un arrangeur, réservé à quelques investisseurs professionnels, avec une information exigeante ; pour un groupe de cette taille, coté sur Euronext Growth, il complète la banque sans la remplacer ; recommandation argumentée | 1 |

**Placement privé (item 3.10-01).** Frais : 1,50 % × 15,00 = 0,225 M€ ; montant reçu 14,775 M€ ; coupons de 0,75 M€.

| Année | 0 | 1 à 6 | 7 |
|---|---:|---:|---:|
| Flux avant impôt | 14,775 | − 0,75 | − 15,75 |
| Flux après impôt | 14,775 + 0,225 × 0,25 = 14,83125 | − 0,75 × 0,75 = − 0,5625 | − 15,5625 |

Taux actuariel : **5,26 %** avant impôt (VAN au taux t nulle : 14,775 = 0,75 × [1 − (1 + t)⁻⁷] / t + 15 × (1 + t)⁻⁷) et **3,94 %** après impôt.

**Prêt bancaire (item 3.10-02).** Frais 0,075 M€ ; montant reçu 14,925 M€ ; annuité **2,5548 M€**. Intérêts de l'année 1 : 0,69 M€, amortissement 1,86 M€. Taux actuariel avant impôt : **4,74 %** (14,925 = 2,5548 × [1 − (1 + t)⁻⁷] / t). Le taux après impôt de **3,55 %** est donné par l'annexe 3.7 : l'économie d'impôt diminue chaque année avec les intérêts, ce qui demanderait un tableau d'amortissement complet.

| | Placement privé | Prêt bancaire |
|---|---:|---:|
| Taux actuariel avant impôt | 5,26 % | 4,74 % |
| Taux actuariel après impôt | 3,94 % | 3,55 % (donné) |
| Intérêts de l'année 1 | 0,75 M€ | 0,69 M€ |
| Capital restant dû après trois ans | 15,00 M€ | 9,14 M€ |
| Garantie | aucune | nantissement des actions de ROUGISSAC |
| Engagement financier | DFN / EBE ≤ 3,0, une fois par an | DFN / EBE ≤ 2,5, chaque semestre |

Le prêt bancaire est moins cher (0,52 point avant impôt, 0,39 point après) : son taux est plus bas, ses frais trois fois plus faibles. Le placement privé achète autre chose : 15,00 M€ disponibles pendant sept ans pour des investissements dont les premiers flux sont attendus en 2029 (annexe 3.7), aucune garantie sur ROUGISSAC, un engagement moins contraignant et de nouveaux prêteurs. En contrepartie, il faudra rembourser 15,00 M€ d'un coup en 2035, à un moment où le marché du crédit sera peut-être moins favorable (risque de refinancement), et il ne peut pas être remboursé par avance si la trésorerie du groupe le permet.

**Rôle des banques et financement direct (item 3.10-03).** Le financement indirect passe par une banque qui collecte des ressources, prête, porte le risque de crédit et produit sur l'emprunteur une information privée accumulée au fil de la relation ; le financement direct met l'entreprise en relation avec les investisseurs, qui exigent une information régulière et standardisée. Pour un groupe de taille moyenne, non noté, l'asymétrie d'information est forte (Akerlof, 1970) : la relation de trente ans avec la Banque VALCROIX réduit cette asymétrie et permet d'obtenir un taux plus bas qu'auprès d'investisseurs qui découvrent le groupe et demandent une prime. M. CAZALBOU se trompe sur trois points : le placement privé n'est pas un appel au marché, il est organisé par un arrangeur, souvent bancaire, et réservé à quelques investisseurs professionnels ; il ne supprime pas l'engagement financier ni l'obligation d'informer les prêteurs ; il ne remplace pas les services quotidiens de la banque (centralisation, couvertures de change et de taux, lignes de trésorerie pour financer les stocks d'hiver), sans lesquels le reste du dossier ne fonctionnerait pas. Mme GALBRUN a raison de ménager la relation, mais elle ne doit pas en devenir dépendante.

Recommandation : pour 15,00 M€, le prêt bancaire, moins cher et dont la durée de sept ans correspond au bas de la durée d'amortissement des investissements (sept à dix ans), peut être retenu, en négociant la levée du nantissement grâce à l'offre concurrente ; le placement privé reste une solution à garder pour un besoin plus important, pour allonger la dette et diversifier les prêteurs. Une solution mixte, ou le choix du placement privé, est acceptée si elle est argumentée par la trésorerie disponible, le calendrier des investissements et le risque de refinancement.

**Réponses tolérées** : taux actuariels de 5,3 % et 4,7 % (interpolation linéaire), 3,9 % après impôt pour le placement privé ; tableau d'amortissement du prêt présenté en complément, sans bonification ; économie d'impôt sur les frais étalée sur la durée si l'hypothèse est écrite ; tout choix argumenté ; mention de la théorie du financement hiérarchique (Myers et Majluf, 1984) pour expliquer la préférence pour la dette bancaire.

**Erreurs fréquentes**
- Comparer les taux nominaux (5,00 % et 4,60 %) sans les frais, ou les coûts totaux d'intérêts sans tenir compte des profils de remboursement différents.
- Calculer l'annuité comme capital / durée, ou appliquer l'économie d'impôt au remboursement du capital (`JUR-I01`).
- Opposer le placement privé et la banque comme si l'un remplaçait l'autre ; oublier les services rendus par la banque dans le reste du dossier.
- Réponse générale sur le financement direct sans lien avec la taille et la cotation de SOLBRÈZE (`JUR-T13`).

**Références** : F01 § 3 (annuités constantes) [S] ; F06 § 1 (financement direct et indirect, choix selon la taille et la notation) et § 2 (asymétries d'information) [S] ; F07 § 4.2 (financements à moyen et long terme, emprunt obligataire et placement privé, critères de choix) [S] ; F10 (Akerlof, 1970 ; Myers et Majluf, 1984) [V programme 5.1 et 7.2 ; S] ; programme 7.2.a et 5.1.a, guide p. 72 et 81-82 (comparaison des financements par leur coût, taux actuariel avant et après impôt ; financement direct et indirect, rôle des banques) [V] ; synthèse du jury `JUR-I01` [V].
