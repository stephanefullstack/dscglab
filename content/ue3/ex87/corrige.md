# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 87 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F06 pilotage des processus support et approvisionnements (§ 0, compétences 2.3.a à 2.3.g ; § 1, conventions ; § 2, modèle de Wilson ; § 5, stock de sécurité ; § 6, plannings d'approvisionnement ; § 7, processus support ; § 8, pièges), F08 gestion des risques et contrôle interne (§ 0 ; § 1, typologie ; § 2.1, cartographie, criticité et traitement ; § 3, COSO et positionnement par rapport au contrôle de gestion ; § 5, gabarit de réponse ; § 6, pièges), F09 ressources humaines (GEPP), F12 performance globale (§ 3, tableaux de bord), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (planning de juillet 2027 à janvier 2028 recalculé par la règle de commande, avec les livraisons fixes de la coopérative ; planning de la livraison retardée de décembre recalculé ; consommations, mois déclencheurs, capacité de la chambre froide, coûts du planning et des deux solutions, cotations, criticités, coûts attendus avant et après les mesures recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Choix de l'outil, planning des commandes aux négociants, des livraisons et des stocks de juillet 2027 à janvier 2028, mois déclencheurs et dépassements de la capacité de la chambre froide | `2.3.b` Sélectionner des outils de gestion adaptés à l'organisation ; `2.3.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte ; `2.3.d` Mettre en œuvre ces outils | 2 |
| 2.2 Coût du planning, coût des deux solutions qui respectent la capacité, choix, organisation des approvisionnements adaptée à la saisonnalité | `2.3.e` Évaluer les résultats obtenus ; `2.3.f` Élaborer des préconisations afin de mieux piloter la performance des activités hors production | 1 |
| 2.3 Identification, classement, cotation et cartographie des sept risques ; coût annuel attendu avant et après chaque mesure, seule et combinée ; intérêt des mesures et mode de traitement | `2.5.a` Identifier les risques rencontrés par l'organisation ; `2.5.b` Analyser les risques rencontrés par l'organisation ; `2.5.c` Mettre en œuvre les outils de gestion des risques | 2 |
| 2.4 Note au comité de direction (20 lignes au maximum) | `2.3.g` Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support ; `2.5.d` Élaborer des préconisations permettant de gérer les risques ; `2.5.e` Produire une synthèse rédigée et structurée sur la gestion des risques | 2 |
| **Dossier 2 – Sécuriser le beurre et la chaîne du froid : planning d'approvisionnement saisonnier, capacité de stockage, cartographie et coût attendu des risques** | | **7** |

---

## DOSSIER 2 – SÉCURISER LE BEURRE ET LA CHAÎNE DU FROID : PLANNING D'APPROVISIONNEMENT SAISONNIER, CAPACITÉ DE STOCKAGE, CARTOGRAPHIE ET COÛT ATTENDU DES RISQUES (7 points)

### 2.1 L'outil adapté et le planning du beurre de juillet 2027 à janvier 2028 (2 pts)

**Compétences visées :**
- `2.3.b` — Sélectionner des outils de gestion adaptés à l'organisation (planning d'approvisionnement plutôt qu'une quantité économique)
- `2.3.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte (planning qui intègre les livraisons fixes de la coopérative, les lots des négociants, la capacité et la conservation)
- `2.3.d` — Mettre en œuvre ces outils (commandes, livraisons, stocks, mois déclencheurs, capacité)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Outil justifié : **planning d'approvisionnement** mensuel (programmation des commandes, des livraisons et des stocks), parce que la consommation est **prévue mais saisonnière** (de 270 t en août à 480 t en décembre, avec 280 t de produits de fête de novembre à janvier), que la coopérative livre un **volume fixe** (190 t par mois) et que les négociants complètent par **lots** de 120 t avec un **délai** d'un mois, sous une **capacité** de 600 t et une conservation de trois mois ; logique « quantités constantes, dates variables » ; limites de la quantité économique de Wilson (demande supposée régulière, ni capacité, ni lot imposé, ni livraisons fixes d'un fournisseur) et du modèle avec pénurie (une rupture arrête les galettes, elle n'est pas admise) | 0,5 |
| 2.1-02 | Consommations **300, 270, 330, 360, 450, 480 et 410 t** (2 600 t) ; stocks de fin sans la commande déclenchée pour le mois : juillet 210 et août 130 (couverts par les livraisons prévues), puis **septembre − 10, octobre 60, novembre − 80, décembre − 130, janvier 10**, tous sous 120 t : ce sont les mois qui déclenchent une commande le mois précédent | 0,5 |
| 2.1-03 | Commandes aux négociants : **août 240 t (2 lots), septembre 120 t, octobre 240 t, novembre 360 t (3 lots), décembre 120 t** : 5 commandes, 9 lots, 1 080 t ; livraisons 310, 190, 430, 310, 430, 550, 310 t ; stocks de fin **210, 130, 230, 180, 160, 230, 130 t** ; aucun mois sous le stock de sécurité ni en rupture | 0,5 |
| 2.1-04 | Capacité : stock après la livraison du début de mois 510, 400, 560, 540, **610, 710**, 540 t : dépassement de **10 t en novembre** et de **110 t en décembre** (118,33 % de la capacité) ; conservation respectée (chaque stock de fin est consommé le mois suivant) ; lecture : la capacité est saturée au moment même où la dépendance aux négociants est la plus forte (360 t livrées par eux en décembre). Lecture valorisée, non exigée : le stock de sécurité constant protège moins pendant la pointe (environ 7,5 jours de consommation en décembre contre 13,33 en août avec des mois de 30 jours ; tout autre nombre de jours accepté) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **planning d'approvisionnement**, c'est-à-dire la programmation, mois par mois, des besoins, des livraisons déjà prévues, des commandes à passer et des stocks, avec un stock de sécurité, un délai de livraison, une capacité de stockage et une durée de conservation. Il convient parce que la consommation est connue à l'avance mais irrégulière, et parce qu'une partie des livraisons (la coopérative) est fixée d'avance : seules les commandes aux négociants sont à programmer, par lots entiers.
- Alternatives acceptées : un raisonnement sur les **besoins nets** (consommation − livraisons de la coopérative : 110, 80, 140, 170, 260, 290, 220 t), puis un planning des seuls achats aux négociants ; un tableau qui fait apparaître, pour chaque mois, le stock de fin « sans commande » avant le nombre de lots. Non accepté : une quantité économique annuelle présentée comme la règle de commande ; une livraison placée le mois de la commande (délai ignoré) ; un nombre de lots fractionnaire.

**Conventions rappelées** (annexes 2.1 et 2.2)

Livraisons au début du mois ; stock de fin = stock de début + livraisons − consommation ; coopérative : 190 t au début de chaque mois ; lot de 120 t d'un négociant déjà confirmé pour juillet ; commande passée au début du mois qui précède le premier mois dont le stock de fin, sans elle, passerait strictement sous 120 t, avec le nombre de lots juste nécessaire ; capacité : stock de début + livraisons du début du mois ≤ 600 t.

**Calculs détaillés** (tonnes)

*Consommations.* Fabrications courantes + produits de fête : 300, 270, 330, 360, 360 + 90 = 450, 360 + 120 = 480, 340 + 70 = 410 ; total **2 600 t**, dont 280 t de galettes et de brioches de fête.

*Mois déclencheurs et nombre de lots.*
- Juillet : 200 + 190 + 120 − 300 = 210 ≥ 120 ; août : 210 + 190 − 270 = 130 ≥ 120 : aucune commande en juillet.
- Septembre sans commande : 130 + 190 − 330 = **− 10** < 120 ; un lot donne 110, encore sous 120 : **2 lots** commandés début août, stock de fin 230.
- Octobre : 230 + 190 − 360 = **60** : **1 lot** commandé début septembre, stock de fin 180.
- Novembre : 180 + 190 − 450 = **− 80** : 2 lots donnent 160 : **2 lots** commandés début octobre.
- Décembre : 160 + 190 − 480 = **− 130** : 3 lots donnent 230 : **3 lots** commandés début novembre.
- Janvier : 230 + 190 − 410 = **10** : **1 lot** commandé début décembre, stock de fin 130.

*Planning retenu*

| | juil. | août | sept. | oct. | nov. | déc. | janv. |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stock de début | 200 | 210 | 130 | 230 | 180 | 160 | 230 |
| Livraison de la coopérative | 190 | 190 | 190 | 190 | 190 | 190 | 190 |
| Livraison des négociants | 120 (confirmée) | – | 240 | 120 | 240 | 360 | 120 |
| Stock après livraison (capacité 600) | 510 | 400 | 560 | 540 | **610** | **710** | 540 |
| Consommation | 300 | 270 | 330 | 360 | 450 | 480 | 410 |
| **Stock de fin** | **210** | **130** | **230** | **180** | **160** | **230** | **130** |
| Commande aux négociants (livrée le mois suivant) | – | 240 | 120 | 240 | 360 | 120 | – |
| Lecture | | | | | capacité dépassée de 10 | capacité dépassée de 110 | |

Sur la période, la coopérative livre 7 × 190 = 1 330 t et les négociants 120 + 1 080 = 1 200 t ; 200 + 2 530 − 2 600 = 130 t en stock à la fin de janvier. Le stock de sécurité de 120 t représente 120 / (270 / 30) = **13,33 jours** de consommation en août, mais 120 / (480 / 30) = **7,5 jours** en décembre (lecture valorisée, avec des mois de 30 jours ; avec 31 jours : 13,78 et 7,75 jours).

**Réponse attendue**

*Concepts.* La gestion des approvisionnements arbitre entre le coût de passation des commandes, le coût de possession du stock et le risque de rupture. Le modèle de Wilson donne une quantité économique pour une demande **régulière et certaine**, sans contrainte de capacité ni de lot. Le **planning d'approvisionnement** programme, période par période, les besoins, les livraisons et les stocks, avec un stock de sécurité, un délai et des contraintes de stockage. Deux logiques existent : des quantités constantes commandées à des dates variables, ou des dates fixes avec des quantités variables (recomplètement).

*Application.* Pour DORNAVAL, l'approvisionnement en beurre est un processus support dont dépend toute la production : sans beurre, ni croissant, ni galette. La consommation passe de 270 t en août à 480 t en décembre, soit 77,78 % de plus, et les produits de fête y ajoutent 280 t en trois mois. Une quantité économique calculée sur une année régulière n'a pas de sens ici. La coopérative livre un volume fixe, les négociants livrent par lots entiers de six camions, le délai est d'un mois, et la chambre froide plafonne à 600 t. Le planning à **lots constants déclenchés par le stock prévisionnel** est donc l'outil adapté : il programme seulement la part variable, celle des négociants.

Le planning conduit à **cinq commandes** (9 lots, 1 080 t) et garde chaque stock de fin au-dessus de 120 t. Mais il fait apparaître un **dépassement de la capacité** en novembre (610 t, + 10) et surtout en décembre (710 t, + 110), quand il faut à la fois livrer les 190 t de la coopérative et trois lots de négociants pour la consommation la plus forte de l'année. La conservation de trois mois n'est pas en cause, car chaque stock de fin est inférieur à la consommation du mois suivant. En revanche, la même contrainte de capacité interdit de constituer en été un stock d'avance pour les fêtes.

**Conclusion** : le planning sécurise la quantité de beurre, mais la saison des fêtes heurte la capacité de la chambre froide. De plus, le stock de sécurité fixé en tonnes protège deux fois moins en décembre qu'en août, alors que c'est en décembre qu'une rupture coûterait le plus.

**Réponses tolérées**
- Planning présenté sur les besoins nets des négociants (consommation − 190 t), s'il conduit aux mêmes commandes.
- Capacité contrôlée aussi en fin de mois, si le candidat retient bien le contrôle après la livraison du début de mois que prévoit l'annexe.
- Lecture du stock de sécurité en jours de consommation prévue ou de consommation moyenne, avec des mois de 30 ou de 31 jours, si la conclusion relève sa baisse pendant la pointe.
- Stocks calculés sans aucune commande depuis juillet (− 10, − 180, − 440, − 730, − 950 t de septembre à janvier), si les mois repérés sont les mêmes (septembre à janvier).

**Erreurs fréquentes**
- `JUR-T07` — Appliquer le modèle de Wilson à la consommation annuelle parce que la question porte sur des approvisionnements, sans voir la saisonnalité, les lots et la capacité.
- `JUR-P02` — Ne pas appliquer la règle de l'annexe : commande placée le mois du besoin, un seul lot quand il en faut deux ou trois, ou livraisons de la coopérative oubliées.
- `JUR-T03` — Dresser le tableau sans repérer les dépassements de capacité ni en tirer de lecture.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 (l. 808-810 : outils classiques de gestion des approvisionnements, plannings) ; guide p. 122 (programmation des approvisionnements à travers l'élaboration de plannings) | choix et construction du planning | [V] | F06 § 0, § 6 |
| Modèle de Wilson (DCG) et stock de sécurité | hypothèses du modèle, limites | [S] | F06 § 1, § 2, § 5 ; F13 |

---

### 2.2 Coût du planning, solutions qui respectent la capacité et organisation des approvisionnements (1 pt)

**Compétences visées :**
- `2.3.e` — Évaluer les résultats obtenus (coût du planning, coût des deux solutions, choix)
- `2.3.f` — Élaborer des préconisations afin de mieux piloter la performance des activités hors production (organisation des approvisionnements selon la saison)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Coût du planning : passation 5 × 400 = **2 000 €** ; possession 1 270 t-mois × 30 = **38 100 €** ; **40 100 €**. Solution 1 : novembre 10 × 65 + 1 000 = 1 650 € ; décembre 110 × 65 + 1 000 = 8 150 € ; **9 800 €** (49 900 € au total). Solution 2 : un lot livré au milieu du mois en novembre (490 t puis 385 t) et en décembre (590 t puis 470 t) ; **5 200 €** (45 300 € au total) ; solution 2 moins chère de **4 600 €**, retenue, avec ses limites (une livraison de plus en pleine pointe, dont le retard serait grave : lien avec R7 ; dépendance accrue aux négociants) | 0,5 |
| 2.2-02 | Organisation préconisée : la coopérative comme **socle** régulier, les négociants comme **ajustement** saisonnier ; livraisons **plus fréquentes** pendant la pointe, en priorité celles de la coopérative, voisine de 35 km (livraisons hebdomadaires pendant la pointe, à inscrire dans le programme 2028 fixé en décembre 2027, puisque celui de 2027 ne peut plus être modifié) ; programme annuel de la coopérative **modulé** selon la saison à volume constant, à négocier pour 2028 (plus en novembre et décembre, moins en été), ce qui réduit la part des négociants au moment le plus risqué ; stock de sécurité exprimé en **jours de consommation** et revu pour la pointe ; part du beurre des négociants achetée à prix fixé (question 2.3) ; programme revu chaque mois avec la production | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : un **coût complet du planning** (passation + possession) auquel s'ajoute le coût propre de chaque solution, puis une comparaison qui ne retient que les coûts qui changent d'une solution à l'autre.
- Alternatives acceptées : comparer directement les coûts propres des solutions (9 800 € contre 5 200 €), puisque la passation et la possession sont les mêmes ; un coût rapporté à la tonne consommée (17,42 € par tonne avec la solution 2 contre 19,19 € avec la solution 1). Non accepté : le prix d'achat du beurre ajouté à la comparaison ; une solution 2 avec deux lots livrés au milieu de décembre alors qu'un seul suffit.

**Calculs détaillés** (€)

*Coût du planning.* Commandes comptées : août, septembre, octobre, novembre et décembre, soit 5 × 400 = **2 000 €** (le lot de juillet n'est pas compté). Stock de fin cumulé : 210 + 130 + 230 + 180 + 160 + 230 + 130 = 1 270 t-mois, soit 1 270 × 30 = **38 100 €**. Total **40 100 €**.

*Solution 1 – entreposage extérieur.* Novembre : 10 t × (45 + 20) + 1 000 = **1 650 €** ; décembre : 110 t × 65 + 1 000 = **8 150 €** ; total **9 800 €**, soit 49 900 € avec le planning.

*Solution 2 – un lot livré au milieu du mois.*

| | Stock après livraison du début de mois | Stock juste avant la livraison du milieu du mois | Stock après livraison du milieu du mois | Capacité respectée |
|---|---:|---:|---:|---|
| Novembre (1 lot au milieu du mois) | 180 + 190 + 120 = **490** | 490 − 450 / 2 = 265 | 265 + 120 = **385** | oui |
| Décembre (1 lot au milieu du mois) | 160 + 190 + 240 = **590** | 590 − 480 / 2 = 350 | 350 + 120 = **470** | oui |

Sans lot au milieu du mois, le stock dépasserait 600 t (610 et 710) : un lot suffit chaque mois. Coût : 2 × 2 600 = **5 200 €**, soit 45 300 € avec le planning. Économie de la solution 2 : 9 800 − 5 200 = **4 600 €**. Le stock de fin moyen de la période est de 1 270 / 7 = 181,43 t.

**Réponse attendue**

*Concepts.* Évaluer un planning, c'est en mesurer le coût (passation, possession, coût des contraintes non respectées) et le service rendu à la production. Un processus support se pilote aussi par sa fiabilité : pour DORNAVAL, la continuité de la fabrication des produits de fête compte davantage que quelques milliers d'euros de stock.

*Application.* Le planning coûte 40 100 € sur sept mois, dont 95,01 % de possession. Pour respecter la capacité, faire livrer un lot au milieu du mois en novembre et en décembre coûte **5 200 €**, contre 9 800 € pour l'entreposage extérieur. La solution 2 est retenue. Elle a cependant ses limites. Elle ajoute une livraison en pleine pointe, dont le retard arrêterait les galettes, et elle accroît la dépendance aux négociants au moment où leur part est la plus forte. La solution 1 sécurise mieux le stock, mais multiplie les navettes, donc les ruptures possibles de la chaîne du froid.

L'organisation des approvisionnements doit être conçue pour la saison des fêtes :
- **La coopérative comme socle.** Elle est proche (35 km) et régulière. Son programme de 2027 ne peut plus être modifié ; mais des livraisons hebdomadaires pendant la pointe, inscrites dans le programme 2028 fixé en décembre 2027, abaisseraient le stock de début de mois sans surcoût de négociant : c'est à chiffrer avec elle.
- **Un programme de la coopérative modulé.** À volume annuel constant, le programme fixé en décembre 2027 pour 2028 devrait prévoir plus de beurre en novembre et en décembre et moins en été. La part des négociants baisserait alors au moment le plus risqué.
- **Les négociants comme ajustement.** Leurs lots se programment chaque mois sur le planning, en partie à prix fixé (question 2.3).
- **Un stock de sécurité en jours.** Dix jours de consommation représenteraient 160 t en décembre : ce stock se finance par la réduction des stocks de l'été et se loge grâce aux livraisons fractionnées.

**Conclusion** : la solution 2 respecte la capacité au moindre coût. À plus long terme, c'est la fréquence et le partage des livraisons entre la coopérative et les négociants qui doivent épouser la saison.

**Réponses tolérées**
- Solution 1 retenue, si le candidat la justifie par la sécurité du stock pendant la pointe (aucune livraison supplémentaire à attendre) et accepte le surcoût de 4 600 €.
- Coûts présentés sans le coût commun du planning, si la comparaison est juste.
- Autres préconisations cohérentes : agrandir la chambre froide (à chiffrer, hors de la question), décaler une part de la fabrication des produits de fête, en surgelant plus tôt des pâtons dans l'entrepôt des produits finis, si le candidat en relève les contraintes.

**Erreurs fréquentes**
- `JUR-T05` — Comparer des coûts sans relier la décision à la fiabilité attendue pendant la saison des fêtes.
- `JUR-P02` — Oublier le forfait mensuel de l'entreposeur ou la navette, ou contrôler la capacité de la solution 2 au seul début du mois.
- `JUR-T02` — Préconisations génériques (« mieux négocier avec les fournisseurs ») sans les faits du cas : coopérative à 35 km, programme fixé en décembre, stock de sécurité constant en tonnes.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 (l. 814-816 : évaluation des résultats, pilotage des activités hors production) | coût du planning, comparaison des solutions, préconisations | [V] | F06 § 0, § 7, § 8 |

---

### 2.3 Les risques du beurre et du froid : cartographie, coût attendu et mesures (2 pts)

**Compétences visées :**
- `2.5.a` — Identifier les risques rencontrés par l'organisation (événements, typologie)
- `2.5.b` — Analyser les risques rencontrés par l'organisation (cotation, criticité, cartographie, coût attendu)
- `2.5.c` — Mettre en œuvre les outils de gestion des risques (mesures, modes de traitement, contrôle interne)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Risques présentés comme des **événements** (cause → conséquence) qui menacent les objectifs du deuxième axe du plan, et classés : **opérationnels** (R1 panne de froid, R4 chaîne du froid chez un transporteur, R6 départ d'un frigoriste, aussi risque humain), **d'approvisionnement** (R2 coopérative, R7 négociant en pointe), **financier** (R3 prix du beurre), **de réputation** (R5 contamination et rappel ; R4 touche aussi la réputation) ; lien avec le planning valorisé : stock de fin de décembre de **− 130 t** si les 360 t des négociants attendues début décembre sont retardées | 0,5 |
| 2.3-02 | Cotation et cartographie : impact de R3 = 1 000 € × 960 t = **960 k€** ; criticités **R1 12, R3 12 (critiques), R2 6, R6 6, R7 6 (majeurs), R4 3, R5 4 (mineurs)** ; matrice probabilité × gravité ; lecture : R5 est mineur par le produit mais de gravité maximale (1 500 k€, 35,71 % du résultat d'exploitation de 2026) | 0,5 |
| 2.3-03 | Coût attendu avant mesures : **R1 180, R2 40, R3 240, R4 32, R5 75, R6 60, R7 70 ; 697 k€** ; ordre R3, R1, R5, R7, R6, R2, R4 ; après chaque mesure : **M1 45 (gain net + 75), M2 60 (+ 80), M1 et M2 15 (+ 65), M3 15 et 20 (+ 40), M4 120 (coût 144 k€ ; − 24), M5 15 (+ 30), M6 25 (− 5), M5 et M6 5 (− 15)** | 0,5 |
| 2.3-04 | Appréciation : M2 (prévention) préférable à M1 pour R1, M1 n'apportant plus que 45 k€ pour 60 une fois M2 engagée ; M3 rentable et utile à deux risques ; M5 rentable, **activité de contrôle** au sens du COSO ; M6 (transfert) non rentable, et inutile en coût attendu après M5 (10 k€ de baisse pour 55) ; M4 coûte 24 k€ de plus qu'elle ne rapporte en moyenne mais divise par deux une perte possible de 960 k€ (22,86 % du résultat d'exploitation), sans être une opération sur un marché ; modes de traitement (réduire la probabilité : M2, M5 ; réduire l'impact : M1, M3, M4 ; transférer : M6 ; accepter : R4, R6) ; limites (estimations, une survenance par an, coût attendu qui ignore l'aversion pour les pertes graves) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : une **cartographie des risques** (tableau des événements cotés en probabilité et en gravité selon les échelles de l'annexe, criticité, classes, matrice), complétée par le **coût annuel attendu** de chaque risque, qui permet de comparer chaque mesure à son coût.
- Alternatives acceptées : une matrice sans criticité, si les classes sont lues sur les échelles ; une comparaison par le rapport baisse du coût attendu / coût de la mesure (M2 3 ; M1 2,25 ; M3 2,14 ; M5 2 ; M6 0,91 ; M4 0,83) au lieu du gain net ; R4 classé parmi les risques de réputation ou R6 parmi les risques humains, si le classement est justifié. Non accepté : un coût attendu calculé avec les cotations (3 × 4 au lieu de 30 % × 600 k€) ; une simulation ou une loi de probabilité.

**Conventions rappelées** (annexe 2.5)

Coût attendu = probabilité × impact, une survenance au plus par an ; effets de deux mesures sur un même risque cumulés ; échelles de 1 à 4 ; criticité = P × G ; critique ≥ 12, majeur de 6 à 9, mineur ≤ 4 ; k€.

**Calculs détaillés** (k€)

*Impact de R3.* Achats annuels aux négociants : 1 920 t ; six mois : 1 920 / 2 = 960 t ; impact = 960 t × 1 000 € = **960 k€**.

*Cartographie avant mesures*

| Risque | Famille | Probabilité | P | Impact | G | Criticité | Classe | Coût attendu |
|---|---|---:|---:|---:|---:|---:|---|---:|
| R1 Panne d'une centrale de froid | opérationnel | 30 % | 3 | 600 | 4 | **12** | critique | **180** |
| R2 Interruption des livraisons de la coopérative | approvisionnement | 10 % | 2 | 400 | 3 | **6** | majeur | **40** |
| R3 Hausse brutale du prix du beurre | financier | 25 % | 3 | 960 | 4 | **12** | critique | **240** |
| R4 Rupture de la chaîne du froid chez un transporteur | opérationnel (réputation) | 40 % | 3 | 80 | 1 | **3** | mineur | **32** |
| R5 Lot de beurre contaminé, rappel | réputation (qualité) | 5 % | 1 | 1 500 | 4 | **4** | mineur | **75** |
| R6 Départ d'un frigoriste | opérationnel (humain) | 30 % | 3 | 200 | 2 | **6** | majeur | **60** |
| R7 Livraison d'un négociant retardée en pointe | approvisionnement | 20 % | 2 | 350 | 3 | **6** | majeur | **70** |
| **Total** | | | | | | | | **697** |

*Matrice* (probabilité en lignes, gravité en colonnes)

| P \ G | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 4 | | | | |
| 3 | R4 (3) | R6 (6) | | R1 (12), R3 (12) |
| 2 | | | R2 (6), R7 (6) | |
| 1 | | | | R5 (4) |

*Lien avec le planning.* Si les 360 t de négociants attendues début décembre arrivaient début janvier : stock de fin de décembre = 160 + 190 − 480 = **− 130 t** de beurre manquant, au moment des galettes.

*Coût attendu après chaque mesure*

| Mesure | Risque | Après mesure | Baisse | Coût de la mesure | Gain net | Criticité après |
|---|---|---:|---:|---:|---:|---|
| M1 seule | R1 : 30 % × 150 | 45 | 135 | 60 | **+ 75** | 3 × 2 = 6 (majeur) |
| M2 seule | R1 : 10 % × 600 | 60 | 120 | 40 | **+ 80** | 2 × 4 = 8 (majeur) |
| M1 et M2 | R1 : 10 % × 150 | 15 | 165 | 100 | **+ 65** | 2 × 2 = 4 (mineur) |
| M3 | R2 : 10 % × 150 ; R7 : 20 % × 100 | 15 ; 20 | 25 + 50 = 75 | 35 | **+ 40** | R2 4 ; R7 4 (mineurs) |
| M4 | R3 : 25 % × 480 | 120 | 120 | 960 × 150 € = **144** | **− 24** | 3 × 3 = 9 (majeur) |
| M5 seule | R5 : 1 % × 1 500 | 15 | 60 | 30 | **+ 30** | 1 × 4 = 4 (mineur) |
| M6 seule | R5 : 5 % × (100 + 400) | 25 | 50 | 55 | **− 5** | 1 × 3 = 3 (mineur) |
| M5 et M6 | R5 : 1 % × 500 | 5 | 70 | 85 | **− 15** | 3 (mineur) |

Mesures marginales : M1 après M2, baisse 60 − 15 = 45 pour 60 de coût (**− 15**) ; M6 après M5, baisse 15 − 5 = 10 pour 55 (**− 45**). Avec M4, le beurre acheté pendant les six mois de hausse est pour moitié à prix fixé : 480 t restent exposées, soit 480 k€.

**Réponse attendue**

*Concepts.* Un risque est un événement incertain qui, s'il survient, compromet l'atteinte d'un objectif ; il s'énonce par sa cause et sa conséquence. La **cartographie** recense les risques, les cote en probabilité et en gravité sur des échelles définies, et les hiérarchise par leur **criticité** (probabilité × gravité). Le **coût attendu** (probabilité × impact) donne une mesure monétaire du risque, comparable au coût d'une mesure. Le traitement d'un risque consiste à l'éviter, à le réduire (prévention, qui agit sur la probabilité ; protection, qui agit sur l'impact), à le transférer ou à l'accepter. Le contrôle interne, au sens du référentiel COSO (2013), organise cette maîtrise en cinq composantes : environnement de contrôle, évaluation des risques, activités de contrôle, information et communication, pilotage. Il vise la maîtrise des processus, quand le contrôle de gestion pilote la performance ; les deux se complètent.

*Identification.* Les sept événements menacent les objectifs du deuxième axe du plan : continuité de la fabrication, maîtrise du coût du beurre, confiance des clients. Ils relèvent de quatre familles :
- **opérationnels** : panne d'une centrale (R1), rupture de la chaîne du froid chez un transporteur (R4), départ d'un frigoriste (R6), qui est aussi un risque humain ;
- **d'approvisionnement** : coopérative (R2), négociant en pointe (R7) ;
- **financier** : hausse du prix du beurre (R3) ;
- **de réputation** : contamination d'un lot et rappel (R5).

*Analyse.* Deux risques sont **critiques** : la panne de froid (12) et la hausse du prix du beurre (12). Ce sont aussi les deux premiers par le coût attendu (180 et 240 k€, sur 697). Trois sont majeurs. R7 rappelle le planning : si les lots des négociants attendus début décembre arrivaient en janvier, il manquerait 130 t de beurre en pleine pointe. La criticité et le coût attendu ne classent pas les risques de la même façon. R5 est mineur par le produit (4), mais il est troisième par le coût attendu (75 k€), et sa survenance coûterait 1 500 k€, soit 35,71 % du résultat d'exploitation de 2026. Un risque rare et très grave ne se lit pas comme un risque fréquent et bénin.

*Appréciation des mesures.*
- **R1 – M2, puis M1.** La maintenance préventive (M2, prévention) est la meilleure mesure (+ 80 k€) : elle réduit aussi les arrêts et les retards de livraison. La centrale de secours (M1, protection) est rentable seule (+ 75), mais, une fois M2 engagée, elle ne réduit plus le coût attendu que de 45 k€ pour 60. On ne la retient que si l'on veut ramener la gravité sous 300 k€ (criticité 4).
- **R2 et R7 – M3.** Le troisième fournisseur traite deux risques d'approvisionnement à la fois (+ 40) et donne une solution de repli à la livraison du milieu du mois retenue en 2.2.
- **R5 – M5, pas M6.** Le contrôle de chaque lot à la réception (M5, + 30) est une **activité de contrôle** au sens du COSO : il bloque le lot douteux avant la fabrication, alors qu'aujourd'hui « on le découvre quand le client se plaint ». L'assurance (M6) transfère une partie de l'impact, mais coûte plus qu'elle ne rapporte (− 5), et presque rien ne reste à assurer après M5 (− 45). Elle ne couvre pas la marge perdue sur les clients, c'est-à-dire la réputation.
- **R3 – M4, à discuter.** L'achat à prix fixé coûte 144 k€ pour réduire le coût attendu de 120 k€ (− 24). Il divise cependant par deux une perte possible de 960 k€, soit 22,86 % du résultat d'exploitation. Il coûte aussi plus cher si les prix baissent, puisque le prix est fixé dans les deux sens. Il s'agit d'une décision d'achat, qui stabilise le coût de la moitié du beurre des négociants, et non d'une opération sur un marché. Sa justification n'est pas le coût attendu, mais la stabilité de la marge, face à des supermarchés qui ne renégocient leurs prix qu'une fois par an.
- **R4 et R6 : aucune mesure proposée.** Ces risques sont acceptés en l'état, ou appellent des actions peu coûteuses : exigences de suivi des températures envers les transporteurs pour R4 ; formation d'un troisième frigoriste et description écrite des installations pour R6, qui relèvent de l'environnement de contrôle (compétences).

*Limites.* Les probabilités et les impacts sont des estimations. L'hypothèse d'une survenance au plus par an sous-estime sans doute les pannes. Le coût attendu traite de la même façon une perte certaine de 75 k€ et une chance sur vingt d'en perdre 1 500. Enfin, les mesures interagissent : leurs gains ne s'additionnent pas.

**Conclusion** : M2, M3 et M5 sont rentables et prioritaires. M4 se décide sur la gravité plus que sur la moyenne. M1 et M6 ne se justifient qu'en complément, si DORNAVAL refuse de garder une perte possible de 600 k€ ou de 1 500 k€.

**Réponses tolérées**
- M1 retenue avec M2, si le candidat assume un coût net de 15 k€ par an pour ramener la gravité de R1 sous 300 k€ (criticité 4), en relevant les délais de dépannage de février.
- M4 écartée, si le candidat relève son gain net négatif et propose une part à prix fixé plus faible, ou M4 retenue sur le seul argument de la gravité.
- M6 retenue sans M5, si le candidat choisit de transférer plutôt que de prévenir, en relevant qu'elle ne protège pas la réputation.
- Criticités après mesures non calculées, si le coût attendu après chaque mesure est complet.

**Erreurs fréquentes**
- `JUR-T03` — Recopier le tableau de l'annexe sans classer les risques, ou classer sans lire la différence entre criticité et coût attendu (R5).
- `JUR-P02` — Coût attendu calculé avec les cotations, impact de R3 non calculé, ou effets de deux mesures additionnés au lieu d'être cumulés (M1 et M2 : 180 − 135 − 120 donnerait un coût négatif).
- `JUR-T02` — Risques génériques (« risque fournisseur ») sans les faits du cas : centrales de quinze ans, contrôle sur certificat, dépendance aux négociants en décembre.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.5 (l. 835-841 : cartographie et types de risques, criticité, contrôle interne, principes du COSO) ; guide p. 123 | identification, cotation, cartographie, traitement | [V] | F08 § 0, § 1, § 2.1 |
| COSO, *Internal Control—Integrated Framework*, 2013 | cinq composantes, activités de contrôle, environnement de contrôle | [V] (composantes) ; [S] (définition) | F08 § 3 ; F13 |
| Positionnement du contrôle interne par rapport au contrôle de gestion | maîtrise des processus et pilotage de la performance | [S] | F08 § 3.4 |

---

### 2.4 Note au comité de direction (20 lignes au maximum) (2 pts)

**Compétences visées :**
- `2.3.g` — Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support (programme d'achats, solution de capacité, organisation)
- `2.5.d` — Élaborer des préconisations permettant de gérer les risques (mesures, risques acceptés, indicateurs, responsables)
- `2.5.e` — Produire une synthèse rédigée et structurée sur la gestion des risques

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Programme d'achats retenu (5 commandes, 9 lots de 120 t, aucun mois sous le stock de sécurité), solution de capacité (un lot au milieu du mois en novembre et en décembre, 5 200 €) et coût total (**45 300 €**) ; lien avec la stratégie : la saison des fêtes concentre les risques, et la fiabilité des livraisons et la qualité pur beurre fondent la relation avec les boulangeries et les grossistes | 0,5 |
| 2.4-02 | Organisation recommandée : coopérative comme socle, avec des livraisons plus fréquentes et un programme modulé pour 2028 ; négociants en ajustement, en partie à prix fixé ; stock de sécurité exprimé en jours de consommation ; programme revu chaque mois avec la production | 0,5 |
| 2.4-03 | Dispositif de maîtrise des risques : mesures retenues et motivées (M2, M3, M5 ; M4 sur la gravité), coût (**249 k€** avec M4, ou 105 k€ sans), effet (coût attendu ramené de **697 à 322 k€**, gain net de 126 k€, ou 150 k€ sans M4) ; risques acceptés (R4, R6, avec des actions peu coûteuses ; reste de R1 et de R5 si M1 et M6 ne sont pas retenues) ; articulation du contrôle interne (activités de contrôle, environnement de contrôle) et du contrôle de gestion | 0,5 |
| 2.4-04 | Indicateurs avec formule, cible et sens, et responsables (par exemple : occupation maximale de la chambre froide, M. TASSILLON et la logistique ; couverture du stock en jours, achats ; taux de lots analysés à la réception, Mme MARQUENAC ; nombre de pannes et heures d'arrêt des centrales, responsable de la maintenance et du froid ; part du beurre des négociants à prix fixé et écart de prix au budget, contrôle de gestion) ; note structurée, qui prend position, 20 lignes au maximum | 0,5 |

**Calculs détaillés** (k€)

Dispositif M2, M3, M4 et M5 : coût 40 + 35 + 144 + 30 = **249** ; coûts attendus après mesures R1 60, R2 15, R3 120, R4 32, R5 15, R6 60, R7 20, soit **322** ; baisse 697 − 322 = **375** ; gain net 375 − 249 = **126**. Sans M4 : coût 105, baisse 255, gain net 150. Coût de M4 rapporté au résultat d'exploitation de 2026 : 144 / 4 200 = 3,43 %.

**Réponse attendue** (exemple de note, 20 lignes)

> **Au comité de direction — Objet : le beurre et le froid pour la saison des fêtes 2027 et le dispositif de maîtrise des risques**
>
> **1. Le programme d'achats.** De juillet à janvier, nous consommerons 2 600 t de beurre, dont 480 t en décembre. En plus des 190 t mensuelles de la coopérative, cinq commandes aux négociants (neuf lots de 120 t) maintiennent le stock au-dessus de 120 t. La chambre froide serait dépassée en novembre et en décembre : je retiens un lot livré au milieu de ces deux mois (5 200 €) plutôt qu'un entrepôt extérieur (9 800 €). Coût : 45 300 €, pour une saison où un manque de beurre arrêterait les galettes.
>
> **2. L'organisation.** La coopérative est notre socle : demandons-lui, pour son programme 2028 fixé en décembre, des livraisons hebdomadaires et plus de beurre pendant la pointe. Les négociants ajustent, mois par mois. Le stock de sécurité doit s'exprimer en jours de consommation.
>
> **3. Les risques.** La panne de froid et la hausse du prix du beurre sont critiques. Je propose la maintenance préventive des centrales (40 k€), un troisième fournisseur avec réserve (35 k€), l'analyse de chaque lot de beurre à la réception (30 k€) et l'achat à prix fixé de la moitié du beurre des négociants (144 k€), qui divise par deux une perte possible de 960 k€. Ces mesures (249 k€) ramènent le coût attendu des risques de 697 à 322 k€ par an. Nous acceptons le risque restant de panne et de rappel, ainsi que R4 et R6, avec la formation d'un troisième frigoriste.
>
> **4. Le suivi.** Occupation maximale de la chambre froide = stock après livraison / 600 t × 100, cible ≤ 100 % (M. TASSILLON) ; taux de lots analysés à la réception, cible 100 % (Mme MARQUENAC) ; heures d'arrêt des centrales de froid, à la baisse (responsable de la maintenance et du froid) ; écart du prix moyen du beurre au budget, chaque mois (contrôle de gestion).

**Réponses tolérées**
- Dispositif sans M4, avec un gain net de 150 k€, si le candidat assume l'exposition au prix du beurre et propose de la suivre par un indicateur.
- M1 ou M6 ajoutées au dispositif, si le choix de réduire la gravité malgré un gain net négatif est expliqué.
- Autres indicateurs pertinents (couverture du stock en jours de consommation prévue, taux de livraisons des négociants à la date prévue, part du beurre livré par la coopérative pendant la pointe), avec une formule, une cible et un sens.
- Note en trois parties (approvisionnements, risques, suivi), si tous les éléments demandés y figurent.

**Erreurs fréquentes**
- `JUR-T05` — Note qui présente le planning et les risques sans les relier à la stratégie (deuxième axe du plan, saison des fêtes, exigences des clients).
- `JUR-T06` — Note de plus de 20 lignes, non structurée, ou indicateurs sans formule, cible ni responsable.
- `JUR-T01` — Réciter les composantes du COSO sans les appliquer aux mesures du cas.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 (l. 817-820 : synthèse sur les processus support) | décision argumentée sur les approvisionnements | [V] | F06 § 0, § 8 |
| Programme UE 3, partie 2.5 (l. 839-844 : organisation du contrôle interne, synthèse sur la gestion des risques) ; guide p. 123 | dispositif de maîtrise, responsables, indicateurs de risque | [V] | F08 § 0, § 2.1, § 5 |
| GEPP (transmission des compétences avant un départ) | départ d'un frigoriste | [S] | F09 |
| Indicateurs de tableau de bord (formule, cible, sens) | indicateurs de suivi | [S] | F12 § 3 |
