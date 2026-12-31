# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 154 — Dossier 3 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F06 pilotage des processus support (§ 0, compétences ; § 2, modèle de Wilson ; § 3, modèle avec pénurie et report des ventes ; § 5, stock de sécurité ; § 6, plannings d'approvisionnement ; § 8, pièges), F08 gestion des risques et contrôle interne (§ 1, typologie ; § 2, cartographie et criticité ; § 3, COSO et positionnement par rapport au contrôle de gestion ; § 4, formes d'audit ; § 6, pièges), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (quantité économique sans retard et avec retards admis, pénurie maximale, stock maximal, nombre de commandes, périodicité, taux de service et coûts annuels de gestion recalculés ; calendrier des trains complets et stocks du contrat cadre recalculés ; durée des retards, parts et rapports recalculés ; coût de pénurie reconstitué, décomposition du coût de gestion, comparaison avec le contrat cadre, cotation de criticité et coût des pistes de traitement en calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Choix de l'outil ; coût de pénurie reconstitué ; quantité par commande, pénurie maximale, stock maximal, commandes, périodicité et coût annuel de gestion avec retards admis ; comparaison avec la politique sans retard ; conditions d'acceptabilité pour les éleveurs | `2.3.b` Sélectionner des outils de gestion adaptés à l'organisation ; `2.3.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte | 1,5 |
| 3.2 Calendrier des commandes, des livraisons et des stocks de février à juillet 2029 ; comparaison avec le contrat cadre ; conséquences sur la trésorerie et le service aux éleveurs | `2.3.d` Mettre en œuvre ces outils ; `2.3.e` Évaluer les résultats obtenus | 1 |
| 3.3 Identification et typologie des risques d'achat ; cotation, criticité, matrice et hiérarchie | `2.5.a` Identifier les risques rencontrés par l'organisation ; `2.5.b` Analyser les risques rencontrés par l'organisation | 1,5 |
| 3.4 Contrôle interne du processus achats et place par rapport au contrôle de gestion ; faiblesses ; plan de traitement hiérarchisé et chiffré | `2.5.c` Mettre en œuvre les outils de gestion des risques ; `2.5.d` Élaborer des préconisations permettant de gérer les risques | 1,5 |
| 3.5 Note à Mme PERCHAMBAULT et à M. MARCHÉVAL (20 lignes au maximum) | `2.3.f` Élaborer des préconisations afin de mieux piloter la performance des activités hors production ; `2.3.g` Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support ; `2.5.e` Produire une synthèse rédigée et structurée sur la gestion des risques | 1,5 |
| **Dossier 3 – Sécuriser les achats de l'usine d'aliments : approvisionnement des tourteaux de soja, risques et contrôle interne** | | **7** |

---

## DOSSIER 3 – SÉCURISER LES ACHATS DE L'USINE D'ALIMENTS : APPROVISIONNEMENT DES TOURTEAUX DE SOJA, RISQUES ET CONTRÔLE INTERNE (7 points)

### 3.1 Choisir et mettre en œuvre un modèle d'approvisionnement des tourteaux de soja (1,5 pt)

**Compétences visées :**
- `2.3.b` — Sélectionner des outils de gestion adaptés à l'organisation
- `2.3.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Outil choisi et justifié : **quantité économique avec pénurie et report des livraisons** (consommation régulière, prix indépendant de la quantité, coûts de passation et de possession donnés, éleveurs qui acceptent d'attendre contre une remise sans vente perdue : proposition du responsable de l'usine) ; alternative citée. Coût de pénurie reconstitué : **r = 1,50 × 12 × 5 = 90 €** par tonne de tourteaux manquante et par an ; **p = 9 % × 440 = 39,60 €** | 0,5 |
| 3.1-02 | **Q\* = 1 440 t** (un train complet) ; **S\* = 440 t** ; **stock maximal 1 000 t** ; **11 commandes** par an, **une tous les 32,73 jours** ; coût annuel de gestion **39 600 €** (passation 19 800 €, possession 13 750 €, pénurie 6 050 €) | 0,5 |
| 3.1-03 | Comparaison : sans retard, **Q = 1 200 t**, 13,20 commandes, une tous les 27,27 jours, **47 520 €** (7 920 € de plus ; économie de 16,67 % avec les retards admis), et 1 200 t ne font pas un train complet ; conditions : retard de **10 jours** à chaque cycle (440 / 44), **dans la limite des 15 jours** acceptés et des trois semaines de stock des élevages, 2 200 t d'aliments en retard à chaque arrivée, taux de service **69,44 %** ; acceptable pour les bovins hors aléa, pas pour les volailles au printemps ni si un navire est en retard (10 + 7 à 12 jours > 15) ; remise faible au regard de la relation avec les éleveurs | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **modèle de Wilson avec pénurie et report des livraisons**. Il enrichit le modèle de Wilson, étudié au DCG, lorsque l'organisation accepte qu'une partie des besoins attende la commande suivante sans que la vente soit perdue : c'est exactement la proposition du responsable de l'usine (éleveurs livrés plus tard contre une remise, « aucune vente perdue »). La consommation est raisonnée comme régulière sur l'année et le prix ne dépend pas de la quantité : ni tarif dégressif ni planning ne sont nécessaires à ce stade (le planning sert à la question 3.2, pour le printemps).
- Le coût de pénurie n'est pas donné directement : il faut l'**adapter au cas**. Une tonne de tourteaux manquante retarde 5 tonnes d'aliments ; la remise est de 1,50 € par tonne d'aliment et par mois, soit 18 € par an ; r = 5 × 18 = 90 € par tonne de tourteaux et par an (0,25 € par jour).
- Alternative acceptée : le **modèle de Wilson sans rupture, complété par un stock de sécurité**, si le candidat le justifie par la fragilité de l'hypothèse de report (élevages de volailles, retards de navires) ; il doit alors calculer aussi la politique avec retards admis, que la question demande, pour la comparer.
- Non accepté : un outil de diagnostic stratégique ou une liste de risques à la place d'un outil de gestion des approvisionnements.

**Conventions rappelées** (annexes 3.1 et 3.5)

Année de 360 jours ; D = 15 840 t ; L = 1 800 € ; p = 9 % × 440 € = 39,60 € par tonne et par an ; r = 90 € par tonne manquante et par an ; coût annuel de gestion hors achats (prix de base constant) ; taux de service = (Q − S)/Q.

**Calculs détaillés**

*Politique avec retards admis*

| Grandeur | Formule | Résultat |
|---|---|---:|
| Quantité économique sans retard (rappel) | √(2 × 15 840 × 1 800 / 39,60) = √1 440 000 | 1 200 |
| Quantité par commande Q\* | 1 200 × √((39,60 + 90) / 90) = 1 200 × √1,44 = 1 200 × 1,2 | **1 440 t** |
| Pénurie maximale S\* | 1 440 × 39,60 / 129,60 | **440 t** |
| Stock maximal | 1 440 − 440 | **1 000 t** |
| Nombre de commandes | 15 840 / 1 440 | **11** |
| Périodicité | 360 / 11 | **32,73 jours** |
| Consommation journalière | 15 840 / 360 | 44 t |
| Durée du retard à chaque cycle | 440 / 44 | 10 jours (30,56 % du cycle) |
| Aliments en retard à l'arrivée d'un train | 440 × 5 | 2 200 t |
| Taux de service | 1 000 / 1 440 = 90 / 129,60 | 69,44 % |

| Coût annuel de gestion | Calcul | Montant (€) |
|---|---|---:|
| Passation | 11 × 1 800 | 19 800 |
| Possession | 39,60 × 1 000² / (2 × 1 440) | 13 750 |
| Pénurie | 90 × 440² / (2 × 1 440) | 6 050 |
| **Total** | contrôle : 47 520 × √(90 / 129,60) = 47 520 × 5/6 | **39 600** |

*Comparaison*

| | Retards admis | Sans retard |
|---|---:|---:|
| Quantité par commande (t) | 1 440 | 1 200 |
| Commandes par an | 11 | 13,20 |
| Périodicité (jours) | 32,73 | 27,27 |
| Stock maximal (t) | 1 000 | 1 200 |
| Pénurie maximale (t) | 440 | 0 |
| Passation (€) | 19 800 | 23 760 |
| Possession (€) | 13 750 | 23 760 |
| Pénurie (€) | 6 050 | 0 |
| **Coût annuel de gestion (€)** | **39 600** | **47 520** |
| Stock moyen (t) et trésorerie immobilisée au prix de base | 347,22 t, 152 778 € | 600 t, 264 000 € |

**Réponse attendue**

*Concepts.* Le **modèle de Wilson** détermine la quantité par commande qui minimise la somme des coûts de passation et de possession, pour une consommation régulière et un prix constant. Sa variante **avec pénurie et report des ventes** admet un manque en fin de cycle : les besoins non servis le sont à l'arrivée de la commande suivante, et chaque unité manquante coûte r par an, en proportion de la durée de l'attente. Le modèle arbitre entre le coût de détenir du stock et le coût de faire attendre les clients.

*Application.* Pour l'usine, le coût de l'attente est la remise accordée aux éleveurs : 90 € par tonne de tourteaux manquante et par an, plus du double du coût de possession (39,60 €). La coopérative commanderait 1 440 tonnes, exactement un train complet, onze fois par an, soit tous les 33 jours environ. À l'arrivée de chaque train, 440 tonnes de tourteaux manqueraient, soit dix jours de fabrication et 2 200 tonnes d'aliments livrées en retard ; le stock ne dépasserait jamais 1 000 tonnes. Le coût de gestion serait de 39 600 € par an, contre 47 520 € sans retard : 7 920 € d'économie (16,67 %), et 111 222 € de trésorerie en moins immobilisée dans le stock moyen. La quantité sans retard, 1 200 tonnes, ne correspond d'ailleurs pas à un train complet.

*Conditions d'acceptabilité.* Le modèle repose sur deux hypothèses fragiles. D'abord, que l'attente reste supportable : dix jours de retard tiennent dans les quinze jours acceptés par « la plupart » des éleveurs et dans leurs trois semaines de stock, mais pas pour les éleveurs de volailles au printemps, dont les lots ne peuvent pas être rationnés, ni pour ceux qui n'ont pas accepté. Ensuite, que le train arrive à la date prévue : un navire en retard de 7 à 12 jours (trois fois en 2027-2028) s'ajouterait aux dix jours prévus et dépasserait les quinze jours, au risque de vider les silos des élevages. Enfin, une remise de 1,50 € par tonne et par mois ne mesure pas la perte de confiance d'éleveurs de moins en moins nombreux, que des concurrents peuvent servir : le coût de pénurie est sans doute sous-estimé. Le modèle suppose aussi que l'usine fabrique et livre d'un coup, à l'arrivée du train, les 2 200 t d'aliments en retard après dix jours sans tourteaux, ce qui exige des capacités de fabrication et de transport suffisantes, et que l'arrêt partiel de l'usine (personnel inoccupé) ne coûte rien ; il fait attendre 30,56 % des livraisons.

**Conclusion** : la politique de retards admis (un train de 1 440 t tous les 33 jours) est la moins coûteuse sur le papier (39 600 € contre 47 520 €) et s'accorde avec la taille des trains ; elle ne convient qu'aux élevages qui peuvent attendre, hors période de forte consommation, et à condition de garder une marge contre les retards des navires.

**Réponses tolérées**
- Coût de possession présenté comme p × stock moyen, avec stock moyen = (Q − S)²/(2Q) = 347,22 t.
- Coût de pénurie exprimé par jour (0,25 € par tonne) puis annualisé, ou calculé sur 12 mois de 30 jours : même résultat.
- Choix initial du modèle sans rupture avec stock de sécurité, s'il est argumenté comme indiqué plus haut et si la politique avec retards admis est calculée.
- Toute autre mesure de l'attente (part du cycle en retard, tonnes d'aliments en retard), si elle est définie.
- Limites du modèle relevées en plus (capacités de fabrication et de transport pour rattraper 2 200 t d'aliments à l'arrivée du train, coût de l'arrêt partiel de l'usine non compté) : à créditer dans l'item 3.1-03.

**Erreurs fréquentes**
- `JUR-P02` — Prendre 1,50 € comme coût de pénurie, sans le convertir par tonne de tourteaux (× 5) ni par an (× 12).
- `JUR-T10` — Trouver une quantité avec pénurie inférieure à la quantité sans rupture, ou appliquer le taux de 9 % au coût de passation.
- `JUR-T07` — Appliquer la formule sans dire à quelles conditions le report des livraisons est acceptable pour des éleveurs.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3 (arrêté du 4/08/2025), annexe 2, partie 2.3 : outils classiques de gestion des approvisionnements avec prise en compte de la pénurie | choix de l'outil | [V] | F06 § 0 |
| Guide pédagogique CRCF (juillet 2026), p. 122 : enrichir le modèle de Wilson par la pénurie avec report des ventes | concept | [V] | F06 § 0, § 3 |
| `00_LISEZMOI.md`, convention « approvisionnements » : formules du modèle avec pénurie | calculs | [V] | F06 § 1, § 3 |
| Piège : la quantité avec pénurie est supérieure à celle de Wilson, et son coût inférieur | contrôle | [V] | F06 § 8 |
| Modèle de Wilson (attribution usuelle, sans date en copie) | concept | [S] | F13 ; F06 § 2 |

### 3.2 Construire le calendrier des commandes du printemps et comparer les politiques (1 pt)

**Compétences visées :**
- `2.3.d` — Mettre en œuvre ces outils
- `2.3.e` — Évaluer les résultats obtenus

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Calendrier des trains complets : commandes **début février (1 train), mars (1), avril (2), mai (1)**, soit 5 trains et 7 200 t ; livraisons en mars, avril, mai (2 trains) et juin ; stocks de fin **940, 1 000, 700, 1 780, 1 720, 520 t**, jamais sous 440 t ; stock de **3 580 t** début mai après livraison pour 3 600 t de capacité ; première commande à passer dès maintenant | 0,5 |
| 3.2-02 | Coûts de février à juillet : trains **45 630 €** (passation 9 000 €, possession 36 630 €) ; contrat cadre **47 874 €** (passation 1 500 €, possession 25 014 €, supplément 21 360 € sur 7 120 t) : **+ 2 244 € (4,92 %)** ; trésorerie : stock moyen **1 850 t (814 000 €) contre 1 263,33 t (555 867 €)**, soit **258 133 €** libérés, et pointe de 1 575 200 € ramenée à 985 600 € ; service : date garantie et troisième fournisseur, mais stock ramené chaque mois au seul stock de sécurité ; conclusion argumentée | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : un **planning d'approvisionnement à quantités constantes** (trains complets de 1 440 t, dates variables), mois par mois, avec stock de sécurité et délai d'un mois, comparé à un **planning à périodes constantes et quantités variables** (livraisons mensuelles du contrat cadre, qui ramènent le stock au stock de sécurité). Le modèle annuel de la question 3.1 ne convient pas : les consommations varient d'un mois à l'autre et aucun retard n'est admis au printemps.
- Alternative acceptée : comparaison limitée aux mois de mars à juillet (février est identique dans les deux politiques : même écart de 2 244 €), ou coût de possession calculé sur les stocks de fin de mois, si la convention est dite et appliquée aux deux politiques.

**Conventions rappelées** (annexes 3.2 et 3.5)

Livraison au début du mois ; stock de fin = stock de début + livraisons − consommation ; un train livré au début du premier mois dont le stock de fin passerait strictement sous 440 t, commandé un mois avant ; stock moyen d'un mois = (stock de début après livraison + stock de fin) / 2 ; possession mensuelle = stock moyen × 39,60 / 12 = 3,30 € par tonne ; prix de base non compté, stock de fin de juillet non valorisé.

**Calculs détaillés**

*Calendrier des trains complets*

| Mois | Commande passée au début du mois (t) | Stock de début (t) | Livraison (t) | Consommation (t) | Stock de fin (t) | Stock moyen (t) |
|---|---:|---:|---:|---:|---:|---:|
| Février | 1 440 | 2 200 | — | 1 260 | 940 | 1 570 |
| Mars | 1 440 | 940 | 1 440 | 1 380 | 1 000 | 1 690 |
| Avril | 2 880 | 1 000 | 1 440 | 1 740 | 700 | 1 570 |
| Mai | 1 440 | 700 | 2 880 | 1 800 | 1 780 | 2 680 |
| Juin | — | 1 780 | 1 440 | 1 500 | 1 720 | 2 470 |
| Juillet | — | 1 720 | — | 1 200 | 520 | 1 120 |
| **Total** | **7 200 (5 trains)** | | **7 200** | **8 880** | | **11 100** |

Lecture : sans livraison en mars, le stock de fin serait 940 − 1 380 < 0 ; en mai, un seul train donnerait 700 + 1 440 − 1 800 = 340 t < 440 t, d'où deux trains ; en juillet, 1 720 − 1 200 = 520 t ≥ 440 t, pas de train. Début mai, le stock atteint 3 580 t après livraison, soit 99,44 % de la capacité des cellules (3 600 t).

*Calendrier du contrat cadre*

| Mois | Stock de début (t) | Livraison (t) | Consommation (t) | Stock de fin (t) | Stock moyen (t) |
|---|---:|---:|---:|---:|---:|
| Février | 2 200 | — | 1 260 | 940 | 1 570 |
| Mars | 940 | 1 380 + 440 − 940 = 880 | 1 380 | 440 | 1 130 |
| Avril | 440 | 1 740 | 1 740 | 440 | 1 310 |
| Mai | 440 | 1 800 | 1 800 | 440 | 1 340 |
| Juin | 440 | 1 500 | 1 500 | 440 | 1 190 |
| Juillet | 440 | 1 200 | 1 200 | 440 | 1 040 |
| **Total** | | **7 120 (5 livraisons)** | **8 880** | | **7 580** |

*Comparaison des coûts de février à juillet 2029*

| | Trains complets | Contrat cadre |
|---|---:|---:|
| Passation | 5 × 1 800 = 9 000 | 5 × 300 = 1 500 |
| Possession | 11 100 × 3,30 = 36 630 | 7 580 × 3,30 = 25 014 |
| Supplément de prix | — | 7 120 × 3 = 21 360 |
| **Coût de la politique (€)** | **45 630** | **47 874** |
| Écart | | **+ 2 244 (+ 4,92 %)** |
| Stock moyen de la période | 11 100 / 6 = 1 850 t | 7 580 / 6 = 1 263,33 t |
| Trésorerie immobilisée en moyenne (× 440 €) | 814 000 € | 555 867 € (− 258 133 €) |
| Stock le plus élevé, après livraison | 3 580 t (1 575 200 €) | 2 240 t (985 600 €) |

**Réponse attendue**

*Concepts.* Un **planning d'approvisionnement** programme les commandes et les livraisons à partir des consommations prévues, du stock de sécurité et du délai de livraison. À **quantités constantes**, on livre un lot fixé chaque fois que le stock passerait sous le stock de sécurité ; à **périodes constantes**, on livre à dates fixes la quantité qui ramène le stock au niveau voulu. On compare ensuite les politiques par leur coût, la trésorerie immobilisée et le service rendu.

*Calendrier.* Avec les trains complets, la coopérative doit commander un train dès le début de février pour une livraison en mars, puis un en mars, deux en avril pour faire face au pic de mai, et un en mai : cinq trains pour le printemps. Le stock ne passe jamais sous 440 tonnes, mais il oscille fortement : 700 tonnes fin avril, 3 580 tonnes début mai, à 20 tonnes de la capacité des cellules. Le moindre écart de consommation ou un train avancé ne pourrait pas être stocké.

*Comparaison.* Le contrat cadre coûte 2 244 € de plus sur six mois (4,92 %) : le supplément de 3 € par tonne (21 360 €) dépasse l'économie de passation (7 500 €) et de possession (11 616 €). L'écart est minime au regard des 3,9 M€ de tourteaux consommés sur la période (8 880 t × 440 €). En contrepartie, le stock moyen baisse de 586,67 tonnes, ce qui libère 258 133 € de trésorerie en moyenne et ramène la pointe de 1 575 200 € à 985 600 € ; une partie de cet avantage figure déjà dans le coût de possession, qui comprend l'immobilisation des sommes.

*Service aux éleveurs.* Le contrat cadre apporte une date de livraison garantie, assortie d'une remise due par le négociant en cas de retard, et un troisième fournisseur régulier, qui réduit la dépendance aux fournisseurs A et B. Mais il ramène le stock au seul stock de sécurité à chaque fin de mois : au pic de mai, une consommation plus forte que prévu entamerait aussitôt cette réserve, alors que les trains complets laissent plus de 1 700 tonnes en stock à la fin de mai et de juin. Il repose aussi sur la solidité d'un négociant que la coopérative ne connaît pas encore.

**Conclusion** : les deux politiques servent les éleveurs sans retard et coûtent presque la même chose (45 630 € contre 47 874 €) ; le contrat cadre libère environ 258 000 € de trésorerie, évite la saturation des cellules en mai et diversifie les fournisseurs. Une solution mixte est défendable : confier au négociant une partie des volumes, par exemple le surplus du printemps, et garder les trains complets pour le reste.

**Réponses tolérées**
- Nombre de commandes compté par date (4 dates) ou par train (5) : le coût de passation se calcule par train (annexe 3.2).
- Stock moyen calculé sur les stocks de fin de mois (trains : 6 660 / 6 = 1 110 t ; contrat cadre : 3 140 / 6 = 523,33 t), si la même convention est appliquée aux deux politiques ; la conclusion ne change pas.
- Recommandation inverse (trains complets seuls, ou contrat cadre pour tous les volumes), si elle est argumentée par le coût, la trésorerie, la capacité des cellules et le risque fournisseur.

**Erreurs fréquentes**
- `JUR-P02` — Livrer le mois où le stock est déjà sous le stock de sécurité, ou oublier le délai d'un mois entre commande et livraison.
- `JUR-T03` — Recopier le calendrier sans en tirer la saturation des cellules en mai ni la première commande à passer en février.
- `JUR-T05` — Comparer les seuls coûts, sans la trésorerie, le service aux éleveurs ni la dépendance aux fournisseurs.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide pédagogique CRCF (juillet 2026), p. 122 : programmation des approvisionnements par des plannings | calendrier | [V] | F06 § 0, § 6 |
| Plannings à quantités constantes ou à périodes constantes | concepts | [S] | F06 § 6 |
| Comparer les politiques par leur coût, la trésorerie immobilisée et le service | évaluation | [V] | F06 § 0, § 8 |

### 3.3 Identifier les risques d'achat et mesurer leur criticité (1,5 pt)

**Compétences visées :**
- `2.5.a` — Identifier les risques rencontrés par l'organisation
- `2.5.b` — Analyser les risques rencontrés par l'organisation

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Sept risques formulés comme des événements (cause → conséquence → objectif menacé) et classés par type : prix (financier), dépendance aux fournisseurs A et B (stratégique), origine sans déforestation (de conformité aux exigences des clients et environnemental), retards des navires (opérationnel), avoirs détournés (opérationnel, fraude), quantités facturées (opérationnel), incendie (opérationnel, sinistre) | 0,5 |
| 3.3-02 | Cotations justifiées par les faits et les échelles : prix **4 × 3 = 12** ; dépendance **2 × 4 = 8** ; origine **3 × 4 = 12** ; navires **4 × 2 = 8** ; avoirs **4 × 2 = 8** ; quantités **4 × 1 = 4** ; incendie **1 × 4 = 4** | 0,5 |
| 3.3-03 | Matrice probabilité × gravité et hiérarchie : **critiques** origine (12, gravité 4) puis prix (12) ; **majeurs** dépendance (8, gravité 4), navires et avoirs (8, ex aequo) ; **mineurs** incendie (4, gravité 4) et quantités (4) ; lecture : risques d'amont et de marché en tête, faiblesses du processus achats ensuite ; l'incendie, rare mais très grave, ne peut pas être traité comme un risque mineur | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **cartographie des risques**, avec cotation de la probabilité et de la gravité sur les échelles de l'annexe 3.3, **criticité = probabilité × gravité**, classes de l'annexe 3.5 et **matrice** probabilité × gravité. Elle convient parce que les risques sont nombreux, de natures différentes et documentés par des faits datés : il faut les comparer sur une même échelle avant de choisir où porter les moyens.
- Alternatives acceptées : une cotation différente d'un point lorsque le fait s'y prête et que le candidat la justifie (prix : probabilité 3 si le candidat ne compte que les hausses d'une campagne à l'autre, deux en trois campagnes, criticité 9, toujours critique ; origine : probabilité 4, la non-conformité étant permanente, criticité 16 ; prix : gravité 4 si l'on retient la hausse sur une année entière, 1 045 440 €, criticité 16 ; navires : probabilité 3 si l'on ne compte que le retard qui a atteint les éleveurs, criticité 6 ; incendie : probabilité 2, le sinistre étant survenu dans la région, criticité 8) ; un autre classement par type (avoirs détournés en risque financier ; incendie en risque environnemental) s'il est justifié.
- Non accepté : une liste de risques génériques sans fait du cas, ou une criticité calculée sans les échelles de l'annexe.

**Conventions rappelées** (annexes 3.3 et 3.5)

Probabilité et gravité de 1 à 4 ; gravité = critère le plus défavorable (perte, retard de livraison, arrêt de l'usine, clients perdus) ; criticité = probabilité × gravité ; critique ≥ 9, majeur de 5 à 8, mineur ≤ 4 ; à criticité égale, le plus grave d'abord.

**Calculs détaillés**

| Risque (événement) | Type | Probabilité | Gravité | Criticité | Classe |
|---|---|---|---|---:|---|
| R1 Hausse du prix des tourteaux subie jusqu'à la révision trimestrielle des prix des aliments | financier | 4 : une hausse de plus de 15 % en moins d'un trimestre lors de chacune des trois dernières campagnes | 3 : 3 960 × 440 × 15 % = 261 360 € | **12** | critique |
| R2 Défaillance du fournisseur A ou B (85 % des volumes) | stratégique | 2 : un incident (B, 2024) depuis 2020 | 4 : arrêt de l'usine de plus de deux semaines si A cesse de livrer | **8** | majeur |
| R3 Tourteaux sans attestation d'origine, perte des éleveurs liés aux deux transformateurs | de conformité aux exigences des clients, environnemental | 3 : premier avertissement en 2028, 70 % des tonnes non attestées | 4 : 9,5 M€ d'aliments par an (22,09 % du chiffre d'affaires de la nutrition animale) | **12** | critique |
| R4 Retard d'un navire, rupture à l'usine et livraisons différées | opérationnel | 4 : trois retards en 2027-2028 | 2 : 64 000 €, six jours de retard | **8** | majeur |
| R5 Avoirs détournés par un acheteur | opérationnel (fraude) | 4 : trois avoirs en deux ans | 2 : 92 000 € | **8** | majeur |
| R6 Quantités facturées supérieures aux quantités pesées | opérationnel | 4 : 16 factures en un an | 1 : 38 000 € payés en trop, 14 000 € non récupérés | **4** | mineur |
| R7 Incendie d'une cellule de tourteaux | opérationnel (sinistre) | 1 : aucun incident depuis 1962 | 4 : usine arrêtée environ quatre semaines | **4** | mineur |

*Matrice des risques (gravité en lignes, probabilité en colonnes)*

| Gravité \ Probabilité | 1 Rare | 2 Possible | 3 Probable | 4 Fréquente |
|---|---|---|---|---|
| 4 Très forte | R7 (4) | R2 (8) | **R3 (12)** | |
| 3 Forte | | | | **R1 (12)** |
| 2 Moyenne | | | | R4 (8), R5 (8) |
| 1 Faible | | | | R6 (4) |

Hiérarchie : R3 (12, gravité 4), R1 (12, gravité 3), R2 (8, gravité 4), R4 et R5 (8, gravité 2, ex aequo), R7 (4, gravité 4), R6 (4, gravité 1).

**Réponse attendue**

*Concepts.* Un **risque** est un événement incertain qui, s'il survient, empêche d'atteindre un objectif ; on l'énonce par sa cause et sa conséquence. La **cartographie des risques** les recense, les classe par type, puis cote leur probabilité et leur gravité sur des échelles communes ; **la criticité, produit de la probabilité et de la gravité**, permet de les hiérarchiser et de les représenter sur une matrice.

*Identification.* Les achats de tourteaux exposent l'usine à trois familles de risques. Les risques de marché et d'amont touchent la stratégie de la nutrition animale : volatilité des prix (R1), concentration sur deux fournisseurs (R2), exigence nouvelle d'un soja sans déforestation (R3), qui est à la fois un risque de conformité aux cahiers des charges des clients et un enjeu environnemental. Les risques logistiques tiennent à l'importation (R4) et au stockage (R7). Les derniers naissent du processus achats lui-même (R5, R6) : ils révèlent des faiblesses du contrôle interne.

*Hiérarchie et lecture.* Deux risques sont critiques. L'origine du soja vient en tête : 9,5 M€ d'aliments, plus d'un cinquième de l'activité, dépendent de deux transformateurs qui ont déjà adressé un avertissement, alors que 70 % des tonnes ne sont pas attestées. La volatilité des prix suit : elle se réalise chaque campagne et coûte plus de 260 000 € par trimestre de décalage. Trois risques majeurs viennent ensuite : la dépendance au fournisseur A, rare mais capable d'arrêter l'usine, les retards des navires et les avoirs détournés, fréquents mais de gravité moyenne. La criticité a une limite : l'incendie (4) est classé mineur parce qu'il est rare, alors que sa gravité est maximale ; un tel risque ne s'accepte pas, il se prévient et se transfère. À l'inverse, les erreurs de quantités, fréquentes et peu coûteuses, signalent surtout un contrôle absent.

**Conclusion** : la cartographie place en tête les risques d'amont (origine, prix, dépendance), qui menacent la pérennité de la nutrition animale, puis les risques du processus achats (fraude, erreurs), moins graves mais révélateurs d'un contrôle interne défaillant ; l'incendie appelle un traitement malgré sa criticité faible.

**Réponses tolérées**
- Cotations différentes d'un point, justifiées par les faits (voir les alternatives) ; la hiérarchie est notée en cohérence.
- Risques supplémentaires tirés du cas (saturation des cellules en mai, solidité du négociant, perte des éleveurs mécontents des retards admis), s'ils sont cotés avec les mêmes échelles.
- Matrice présentée avec la probabilité en lignes et la gravité en colonnes, ou avec les zones critique, majeure et mineure colorées ou hachurées.

**Erreurs fréquentes**
- `JUR-T03` — Recopier les sept faits de l'annexe sans les formuler en événements ni les relier aux objectifs de l'usine.
- `JUR-P02` — Coter sans appliquer les échelles de l'annexe 3.3 (critère de gravité le plus défavorable) ou additionner probabilité et gravité.
- `JUR-T07` — Hiérarchiser par la seule criticité, sans relever qu'un risque rare et très grave (incendie) ne peut pas être accepté.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.5 : cartographie des risques, types de risques, notion de criticité | identification, criticité | [V] | F08 § 0, § 1, § 2 |
| Guide pédagogique CRCF (juillet 2026), p. 123 : notions de cartographie et de criticité ; lien avec les processus et les dysfonctionnements | démarche | [V] | F08 § 0, § 2 |
| Criticité = probabilité × gravité (pratique usuelle, sans auteur) | calcul | [S] | F13 ; F08 § 2.1 |

### 3.4 Analyser le contrôle interne du processus achats et proposer un plan de traitement (1,5 pt)

**Compétences visées :**
- `2.5.c` — Mettre en œuvre les outils de gestion des risques
- `2.5.d` — Élaborer des préconisations permettant de gérer les risques

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Contrôle interne défini (référentiel COSO 2013 : assurance raisonnable ; objectifs d'opérations, de reporting et de conformité ; cinq composantes) et situé par rapport au contrôle de gestion (maîtrise des processus contre pilotage de la performance ; le premier fiabilise les données du second, le second révèle par ses écarts les défaillances du premier) ; écart sur prix du contrôle de gestion aveugle aux avoirs et aux quantités ; formes d'audit au plus présentées | 0,5 |
| 3.4-02 | Faiblesses rattachées aux composantes et aux risques : **séparation des tâches** absente (un acheteur choisit, commande, valide la réception et suit les avoirs : R5) ; **aucun rapprochement** commande-ticket de pesée-facture (R6) ni des avoirs attendus et reçus ; **autorisations** : contrat signé sans plafond (un train = 633 600 €), virements jusqu'à 700 000 € par une seule personne, qui peut aussi modifier les coordonnées bancaires ; aucune procédure écrite ni évaluation du dispositif | 0,5 |
| 3.4-03 | Plan de traitement hiérarchisé et chiffré : R3 réduire (attestation de toutes les tonnes, **66 528 €**) puis éviter en partie (légumineuses des associés, **19 008 €** dès 2031) ; R1 réduire (prix fixé trois mois à l'avance sur la moitié des volumes, **31 680 €**, clause commerciale) ; R2 réduire (troisième fournisseur régulier) ; R4 réduire (stock de sécurité de 880 t, **17 424 €**) ; R5 et R6 réduire par la réorganisation du processus, sans recrutement ; R7 transférer (assurance, **18 000 €**) et réduire (sondes, 36 000 € une fois) ; risque résiduel accepté ; total **133 632 € par an (1,92 % des achats de tourteaux)**, à la mesure d'une coopérative de 760 salariés | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **référentiel COSO** du contrôle interne, révisé en 2013 (trois catégories d'objectifs, cinq composantes, dix-sept principes), appliqué au processus achats, avec le principe de **séparation des fonctions incompatibles** (autorisation, garde, enregistrement, contrôle) et les **contrôles de rapprochement** ; puis un **plan de traitement des risques** (éviter, réduire, transférer, accepter) qui suit l'ordre de criticité de la question 3.3 et compare le coût de chaque mesure à l'exposition.
- Alternatives acceptées : une analyse par étape du processus (demande, choix, commande, réception, facture, paiement) plutôt que par composante, si les faiblesses sont rattachées aux risques ; d'autres mesures chiffrées avec les données du cas (contrat cadre pour un tiers des volumes : 5 280 t × 3 € = 15 840 € par an ; rotation des fournisseurs consultés ; prix des aliments révisés chaque mois plutôt que chaque trimestre) ; le modèle des trois lignes, cité en complément sans être exigé.
- Non accepté : un développement relevant de l'UE 4 (organisation d'une mission d'évaluation) ; des instruments financiers de couverture du prix (UE 2) ; le renvoi à un texte réglementaire sur l'origine du soja ou la lutte contre la corruption.

**Calculs détaillés** (pistes de l'annexe 3.4)

| Piste | Calcul | Coût annuel (€) | Risques traités |
|---|---|---:|---|
| a. Prix fixé trois mois à l'avance, moitié des volumes | 7 920 t × 4 € | 31 680 | R1 |
| c. Stock de sécurité porté à 880 t | 440 t × 39,60 € | 17 424 | R4 (et R2 en partie) |
| d. Attestation exigée sur toutes les tonnes | 15 840 × 70 % = 11 088 t × 6 € | 66 528 | R3 |
| g. Assurance perte d'exploitation | prime | 18 000 | R7 |
| **Total annuel** | | **133 632** (1,92 % de 6 969 600 €) | |
| e. Légumineuses des associés, à partir de 2031 | 1 584 t × 12 € | 19 008 | R3, R2, R1 en partie |
| f. Sondes de température | dépense unique | 36 000 | R7 |
| b. Négociant comme troisième fournisseur | 3 € par tonne confiée (2 244 € de plus au printemps 2029, question 3.2) | selon les volumes | R2, R4 |
| h. Réorganisation du processus achats | sans recrutement | — | R5, R6 |

**Réponse attendue**

*Concepts.* Selon le référentiel COSO (2013), le contrôle interne est un processus mis en œuvre par la direction et le personnel pour donner une **assurance raisonnable** d'atteindre les objectifs liés aux **opérations**, au **reporting** et à la **conformité**. Il s'organise en cinq composantes : environnement de contrôle, évaluation des risques, activités de contrôle, information et communication, pilotage. Le **contrôle de gestion** poursuit une autre finalité : piloter la performance par la boucle objectifs, budgets, mesure des écarts et actions correctives. Les deux se complètent : le contrôle interne fiabilise les données que le contrôle de gestion exploite, et le contrôle de gestion révèle, par ses écarts, des défaillances de contrôle interne. L'audit interne évalue le dispositif, l'audit externe, dont l'audit légal, porte sur les comptes : ce sont des fonctions d'évaluation, pas de contrôle permanent.

*Faiblesses.* L'**environnement de contrôle** est faible : aucune procédure écrite, des pouvoirs sans limite (un acheteur signe seul un train de 633 600 € ; une comptable vire seule jusqu'à 700 000 €). L'**évaluation des risques** n'existait pas avant la cartographie de la question 3.3. Les **activités de contrôle** manquent là où les risques se sont réalisés : un même acheteur choisit le fournisseur, commande, valide la réception et suit les avoirs, ce qui lui a permis de détourner 92 000 € ; personne ne rapproche la commande, le ticket de pesée et la facture, d'où 16 factures surévaluées ; la personne qui paie peut aussi changer les coordonnées bancaires d'un fournisseur. L'**information** est lacunaire : les avoirs attendus ne sont enregistrés nulle part. Le **pilotage** est absent : personne n'évalue le processus, et le contrôle de gestion, qui suit l'écart sur prix par rapport au budget, ne pouvait voir ni un avoir jamais enregistré ni un écart de pesée, puisque la comptabilité ne vérifie que le prix du contrat.

*Plan de traitement, par ordre de criticité.*
1. **Origine du soja (R3, 12) : réduire, puis éviter en partie.** Exiger l'attestation pour toutes les tonnes achetées (66 528 € par an, 0,70 % des 9,5 M€ d'aliments en jeu) et suivre la part des tonnes attestées ; à partir de 2031, remplacer 10 % des tourteaux par des légumineuses des associés (19 008 € par an), ce qui supprime le risque sur ces volumes et ouvre un débouché aux associés.
2. **Prix (R1, 12) : réduire, accepter le reste.** Fixer le prix trois mois à l'avance pour la moitié des volumes, par une clause du contrat d'achat (31 680 € par an) : le décalage avec la révision trimestrielle des prix des aliments ne porte plus que sur l'autre moitié. Le risque résiduel est accepté et suivi ; aucun instrument financier n'est nécessaire.
3. **Dépendance (R2, 8, gravité 4) : réduire.** Faire du négociant un troisième fournisseur régulier, plafonner la part du fournisseur A, consulter plusieurs fournisseurs à chaque achat ; les légumineuses y contribuent aussi.
4. **Retards des navires (R4, 8) : réduire.** Porter le stock de sécurité à 880 tonnes (17 424 € par an, contre 64 000 € pour un seul incident en 2027-2028), en vérifiant la capacité des cellules (3 600 t, saturée en mai avec les trains complets), ou recourir au contrat cadre à date garantie.
5. **Avoirs détournés et quantités facturées (R5 et R6) : réduire par la réorganisation du processus, sans recrutement.** L'acheteur négocie et commande ; l'agent de réception valide seul la réception au pont-bascule ; la comptabilité rapproche systématiquement commande, ticket de pesée et facture avant tout paiement et enregistre les avoirs à partir d'un registre des réfactions tenu par le contrôle de qualité ; tout contrat au-delà d'un plafond est signé par Mme PERCHAMBAULT ; les virements importants exigent deux signatures, et les coordonnées bancaires sont modifiées par une autre personne que celle qui paie, après contre-appel du fournisseur. Ces mesures, presque sans coût, sont à mettre en œuvre en premier dans le temps.
6. **Incendie (R7) : transférer et réduire.** Assurer la perte d'exploitation (18 000 € par an) et équiper les cellules de sondes de température (36 000 € une fois) : un risque rare mais très grave ne s'accepte pas.

Le contrôle de gestion ajoute à son tableau de bord des achats quelques indicateurs de risque : part des tonnes attestées, part du premier fournisseur, avoirs attendus et reçus, écarts entre quantités pesées et facturées, jours de couverture du stock. Les pistes a, c, d et g coûtent 133 632 € par an, 1,92 % des achats de tourteaux ; s'y ajoutent les sondes (36 000 € une fois) et 3 € par tonne confiée au négociant. Pour une exposition de plusieurs millions d'euros : il est à la mesure d'une coopérative de 760 salariés.

**Conclusion** : le contrôle interne du processus achats repose sur la confiance accordée à un acheteur, sans séparation des tâches ni rapprochement ; sa réorganisation, presque gratuite, traite la fraude et les erreurs, tandis que les risques critiques d'amont (origine, prix) appellent des mesures payantes mais limitées (moins de 2 % des achats).

**Réponses tolérées**
- Autre ordre de mise en œuvre (réorganisation du processus d'abord, parce qu'elle est rapide et gratuite), s'il est justifié et si la hiérarchie par criticité est présentée.
- Total différent selon les pistes retenues (sondes comprises, contrat cadre pour un tiers des volumes : + 15 840 € par an…), si le périmètre est dit et rapporté aux achats ou à l'exposition.
- Autres contrôles compensatoires (revue mensuelle par Mme PERCHAMBAULT des contrats et des avoirs, rotation des acheteurs sur les fournisseurs), s'ils répondent aux faiblesses relevées.
- Principes du COSO cités (par exemple le principe 8, prise en compte du risque de fraude, ou les principes 10 à 12, activités de contrôle) au lieu des seules composantes, s'ils sont appliqués au cas.

**Erreurs fréquentes**
- `JUR-T01` — Réciter les composantes du COSO sans les appliquer au processus achats de l'usine.
- `JUR-T10` — Confondre contrôle interne et contrôle de gestion, ou contrôle interne et audit interne.
- `JUR-T02` — Proposer des contrôles sans coût ni lien avec la criticité, ou disproportionnés pour une coopérative de cette taille.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| COSO, *Internal Control—Integrated Framework*, 1992, révisé en 2013 (cinq composantes, dix-sept principes) | composantes | [V] | F13 ; F08 § 3.2 |
| Définition du contrôle interne (assurance raisonnable ; opérations, reporting, conformité) | concept | [S] | F08 § 3.1 |
| Positionnement du contrôle interne par rapport au contrôle de gestion | analyse | [S] | F08 § 3.4 |
| Programme UE 3, partie 2.5 : formes d'audit présentées, non développées ; guide p. 123 | limite | [V] | F08 § 0, § 4 |
| Plan de traitement : éviter, réduire, transférer, accepter | préconisations | [S] | F08 § 2.1, § 5 |

### 3.5 Note à Mme PERCHAMBAULT et à M. MARCHÉVAL (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.3.f` — Élaborer des préconisations afin de mieux piloter la performance des activités hors production
- `2.3.g` — Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support
- `2.5.e` — Produire une synthèse rédigée et structurée sur la gestion des risques

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui ne traite que l'approvisionnement ou que les risques, ou qui répète les calculs sans recommander, ou qui dépasse nettement les 20 lignes |
| 1 | Approvisionnement et risques présents, mais recommandation non arbitrée (pas de choix entre retards admis, trains complets et contrat cadre), ou plan de traitement sans priorité ni coût, ou lien avec le troisième axe absent |
| 1,5 | Six critères satisfaits : politique recommandée et justifiée par les chiffres (coût, trésorerie, service) ; cartographie résumée (deux risques critiques) ; plan de traitement hiérarchisé et chiffré ; lien explicite avec la qualité des aliments, les délais aux éleveurs et les coûts ; 20 lignes au maximum |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **synthèse et de recommandation** qui part de la décision à prendre (politique d'approvisionnement), l'éclaire par la cartographie des risques et en déduit un plan d'action hiérarchisé, relié aux trois objectifs du troisième axe. L'approvisionnement est un processus support de l'usine d'aliments : sa performance se mesure au service rendu aux éleveurs autant qu'au coût.
- Alternatives acceptées : une autre politique recommandée (trains complets seuls, contrat cadre pour tous les volumes, retards admis hors printemps), si elle est argumentée par les chiffres et les risques ; d'autres indicateurs de suivi (taux de service aux éleveurs, jours de couverture du stock, part du premier fournisseur), s'ils ont une cible et un sens.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

> **À Mme Anaïs PERCHAMBAULT et à M. Olivier MARCHÉVAL — Objet : sécuriser les achats de tourteaux de soja**
>
> **1. Approvisionnement.** Admettre des retards en fin de cycle (un train de 1 440 t tous les 33 jours) coûterait 39 600 € par an au lieu de 47 520 €, mais ferait attendre jusqu'à dix jours 2 200 t d'aliments à chaque cycle : je le réserve aux élevages de bovins qui l'acceptent, hors pointe. Au printemps, trains complets (45 630 €) et contrat cadre (47 874 €) se valent ; le contrat cadre libère 258 000 € de trésorerie et évite de saturer les cellules en mai : confions-lui le surplus du printemps.
>
> **2. Risques.** Deux risques sont critiques : l'origine du soja (9,5 M€ d'aliments menacés, 70 % des tonnes non attestées) et la volatilité des prix (261 360 € par trimestre de décalage). Suivent la dépendance au fournisseur A, les retards des navires et les avoirs détournés (92 000 €), révélateurs d'un contrôle interne fondé sur la seule confiance.
>
> **3. Plan d'action.** Immédiatement : séparer négociation, réception et paiement, rapprocher commande, pesée et facture, enregistrer les avoirs, limiter les signatures. En 2029 : attestation exigée pour toutes les tonnes, prix fixé trois mois à l'avance pour la moitié des volumes, stock de sécurité de 880 t, assurance : 133 632 € par an (1,92 % des achats), plus 36 000 € une fois pour les sondes et 3 € par tonne confiée au troisième fournisseur. À partir de 2031 : légumineuses des associés pour 10 % des volumes.
>
> **4. Troisième axe.** Ces choix garantissent la qualité des aliments attendue par les transformateurs, des délais tenus envers les éleveurs, et des coûts maîtrisés. Suivi mensuel : part des tonnes attestées (cible 100 %), part du premier fournisseur (cible 40 % au plus), écarts entre quantités pesées et facturées (cible zéro).

**Réponses tolérées**
- Autre structure (risques d'abord), si la recommandation d'approvisionnement est explicite.
- Autres cibles, si elles sont réalistes et fixées au regard des données de 2028 (30 % de tonnes attestées, 55 % pour le fournisseur A).
- Plan d'action plus court, limité aux risques critiques et au contrôle interne, s'il reste chiffré.

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans structure ni recommandation.
- `JUR-T05` — Traiter l'approvisionnement et les risques comme deux sujets séparés, sans les relier au troisième axe du plan.
- `JUR-T03` — Résumer les calculs sans arbitrer entre les politiques.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 : préconisations et synthèse sur les processus support | recommandation | [V] | F06 § 0 |
| Programme UE 3, partie 2.5 : synthèse sur la gestion des risques | plan d'action | [V] | F08 § 0, § 5 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |
