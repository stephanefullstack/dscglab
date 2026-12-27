# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 136 — Dossier 3 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 pilotage stratégique et gestion prévisionnelle (§ 2, boucle du pilotage et ordre des budgets ; § 6, écarts sur coûts et budget flexible ; § 8, coefficients saisonniers), F07 accompagnement du changement (§ 1, types, leviers et freins ; § 2, modèles d'accompagnement ; § 3, apprentissage organisationnel ; § 5, pièges), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (stocks de fin de trimestre du budget de production, avant et après ajustement à la capacité, recalculés comme un planning ; écart global du centre de sciage, somme et sens des écarts sur budget, sur activité et sur rendement, décomposition de l'écart sur budget par nature et de l'écart sur rendement par cause, décomposition admise à quatre écarts ; rapports et coefficients saisonniers, prévisions de ventes, production, besoins en grumes, coût standard de l'heure, budget flexible et coût préétabli en calculs divers recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Prévisions trimestrielles des ventes de lames de terrasse pour 2028 ; budget de production ; ajustement à la capacité de la profileuse ; besoins trimestriels en grumes et commentaire du profil | `3.1.b` Élaborer des documents prévisionnels (budgets et états financiers prévisionnels) à partir de prévisions | 1,5 |
| 3.2 Centre de sciage en 2027 : coût préétabli de la production réelle, écart global, écarts sur budget, sur activité et sur rendement ; interprétation et responsabilités | `3.1.c` Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte ; `3.1.d` Interpréter les résultats obtenus | 1,5 |
| 3.3 Type de changement et leviers ; conséquences sur les comportements, la culture de gestion, la charge de travail et les relations entre les deux sociétés | `2.4.a` Identifier le type de changement observé et ses leviers ; `2.4.c` Apprécier les conséquences du changement | 1,5 |
| 3.4 Note à Mme DUBRANCQ (20 lignes au maximum) | `3.1.e` Élaborer des préconisations ; `3.1.f` Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle ; `2.4.e` Produire une synthèse rédigée et structurée relative à l'accompagnement du changement | 1,5 |
| **Dossier 3 – Refonder la démarche budgétaire : prévisions des ventes, budget de production, budget flexible du sciage et changement** | | **6** |

---

## DOSSIER 3 – REFONDER LA DÉMARCHE BUDGÉTAIRE : PRÉVISIONS DES VENTES, BUDGET DE PRODUCTION, BUDGET FLEXIBLE DU SCIAGE ET CHANGEMENT (6 points)

### 3.1 Établir les prévisions et le budget de production des lames de terrasse pour 2028 (1,5 pt)

**Compétence visée :**
- `3.1.b` — Élaborer des documents prévisionnels (budgets et états financiers prévisionnels) à partir de prévisions

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Rapports à la moyenne trimestrielle (2025 : 0,62 / 1,66 / 1,27 / 0,45 ; 2026 : 0,58 / 1,71 / 1,25 / 0,46 ; 2027 : 0,60 / 1,73 / 1,23 / 0,44) ; coefficients saisonniers **0,60 / 1,70 / 1,25 / 0,45** (somme 4) ; tendance 2028 : 400 × 4 + 2 800 = **4 400 m³**, moyenne trimestrielle 1 100 ; ventes prévues **660 / 1 870 / 1 375 / 495 m³** ; 1er trimestre 2029 : 1 200 × 0,60 = **720 m³** | 0,5 |
| 3.1-02 | Stocks de fin de trimestre **748 / 550 / 198 / 288 m³** ; production **1 108 / 1 672 / 1 023 / 585 m³** (total **4 388 m³** = 4 400 + 288 − 300) ; présentation dans l'ordre ventes → production → grumes | 0,5 |
| 3.1-03 | Capacité de 1 500 m³ dépassée au 2e trimestre de **172 m³** : production anticipée au 1er trimestre (**1 280 / 1 500 / 1 023 / 585 m³**, stock de fin du 1er trimestre **920 m³**) ; besoins en grumes **2 560 / 3 000 / 2 046 / 1 170 m³** (total **8 776 m³**, 63,35 % au premier semestre) ; commentaire : la production précède la saison, les achats de grumes et la profileuse sont tendus au premier semestre, sous-utilisés à l'automne | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **démarche budgétaire en cascade** du programme, qui part du budget des ventes, budget déterminant, puis en déduit le budget de production (ventes et variation des stocks voulue) et le budget des approvisionnements en matière (production × rendement matière). La prévision des ventes, obtenue par la tendance fournie et les coefficients saisonniers de l'annexe 3.5, n'est qu'un moyen. La capacité de la profileuse est une contrainte : le budget de production doit la respecter, quitte à constituer du stock par avance.
- Alternatives acceptées pour l'ajustement : répartir l'anticipation autrement (par exemple produire 1 500 m³ au 1er trimestre et 1 280 au 2e), si toutes les ventes sont servies, si aucun trimestre ne dépasse 1 500 m³ et si le stock de fin de 2028 reste de 288 m³ ; le candidat montre alors le coût de stockage supplémentaire. Présentation des besoins en grumes avant ajustement (2 216 / 3 344 / 2 046 / 1 170), si l'ajustement est ensuite répercuté.
- Non accepté : réduire les ventes du 2e trimestre à la capacité (l'annexe impose de servir toutes les ventes prévues), ou appliquer les coefficients à la moyenne trimestrielle de 2027 au lieu de celle de la tendance de 2028.

**Conventions rappelées** (annexes 3.1 et 3.5)

Tendance Y = 400 x + 2 800 (x = 1 pour 2025) ; rapport = ventes du trimestre / (ventes de l'année / 4) ; coefficient = moyenne des trois rapports ; ventes prévues = tendance de l'année / 4 × coefficient ; stock de fin = 40 % des ventes prévues du trimestre suivant ; stock au 31/12/2027 = 300 m³ ; production = ventes + stock de fin − stock de début ; capacité 1 500 m³ par trimestre ; 2 m³ de grumes par m³ de lames ; volumes au m³, coefficients à deux décimales.

**Calculs détaillés**

*Coefficients saisonniers*

| | 1er trimestre | 2e trimestre | 3e trimestre | 4e trimestre | Somme |
|---|---:|---:|---:|---:|---:|
| Rapports 2025 (moyenne 800) | 496 / 800 = 0,62 | 1,66 | 1,27 | 0,45 | 4,00 |
| Rapports 2026 (moyenne 900) | 522 / 900 = 0,58 | 1,71 | 1,25 | 0,46 | 4,00 |
| Rapports 2027 (moyenne 1 000) | 600 / 1 000 = 0,60 | 1,73 | 1,23 | 0,44 | 4,00 |
| **Coefficient saisonnier** | **0,60** | **1,70** | **1,25** | **0,45** | **4,00** |

*Prévisions et budget de production de 2028 (m³)*

| | 1er trimestre | 2e trimestre | 3e trimestre | 4e trimestre | Année |
|---|---:|---:|---:|---:|---:|
| Ventes prévues (1 100 × coefficient) | 660 | 1 870 | 1 375 | 495 | 4 400 |
| Stock de fin (40 % des ventes du trimestre suivant) | 0,4 × 1 870 = 748 | 0,4 × 1 375 = 550 | 0,4 × 495 = 198 | 0,4 × 720 = 288 | |
| Stock de début | 300 | 748 | 550 | 198 | |
| **Production** | **1 108** | **1 672** | **1 023** | **585** | **4 388** |
| Capacité de la profileuse | 1 500 | 1 500 | 1 500 | 1 500 | 6 000 |
| Dépassement | — | **172** | — | — | |

*Budget ajusté à la capacité et besoins en grumes (m³)*

| | 1er trimestre | 2e trimestre | 3e trimestre | 4e trimestre | Année |
|---|---:|---:|---:|---:|---:|
| **Production ajustée** | 1 108 + 172 = **1 280** | **1 500** | **1 023** | **585** | **4 388** |
| Stock de fin | 300 + 1 280 − 660 = **920** | 920 + 1 500 − 1 870 = 550 | 198 | 288 | |
| Utilisation de la profileuse | 85,33 % | 100,00 % | 68,20 % | 39,00 % | 73,13 % |
| **Besoins en grumes (× 2)** | **2 560** | **3 000** | **2 046** | **1 170** | **8 776** |

Le premier semestre concentre 5 560 m³ de grumes, soit 63,35 % des besoins de l'année pour ce produit ; les 8 776 m³ représentent environ 14 % des 62 000 m³ de grumes sciés par an.

**Réponse attendue**

*Concepts.* Un **budget** chiffre, pour une période et un centre de responsabilité, les objectifs et les moyens qui déclinent la stratégie. Les budgets opérationnels s'enchaînent : le **budget des ventes**, budget déterminant, fixe le volume à produire ; le **budget de production** en découle, compte tenu de la politique de stock et des capacités (une ressource rare impose de commencer par elle) ; le **budget des approvisionnements** traduit la production en besoins de matière. La prévision des ventes d'un produit saisonnier combine une **tendance** et des **coefficients saisonniers**, qui mesurent l'écart de chaque trimestre à la moyenne.

*Application.* Les coefficients (0,60 ; 1,70 ; 1,25 ; 0,45) montrent un produit très saisonnier : le 2e trimestre vend presque quatre fois plus que le 4e. Appliqués à la tendance de 2028 (4 400 m³), ils donnent 660, 1 870, 1 375 et 495 m³. Avec un stock de fin égal à 40 % des ventes du trimestre suivant, la production nécessaire est de 1 108, 1 672, 1 023 et 585 m³. Le 2e trimestre dépasse de 172 m³ la capacité de la profileuse : il faut produire ces 172 m³ par avance au 1er trimestre, ce qui porte le stock de fin de mars à 920 m³. Les besoins en grumes s'en déduisent : 2 560, 3 000, 2 046 et 1 170 m³.

*Commentaire.* Le budget fait apparaître ce que la démarche de la famille ne montrait pas : la saison des lames se prépare dès l'hiver. La profileuse est saturée au 2e trimestre et utilisée à 39 % au 4e ; les achats de grumes destinées aux lames sont concentrés aux deux premiers trimestres (63 % de l'année), ce que le service des achats doit anticiper auprès des propriétaires forestiers. Établi en mars, alors que les deux tiers du 1er trimestre sont écoulés, ce budget arrive tard : avec la nouvelle démarche, arrêtée en décembre, l'anticipation sera décidée avant la saison. Si la croissance se poursuit (4 800 m³ en 2029, dont 2 040 m³ au 2e trimestre), les deux premiers trimestres de 2029 demanderont 3 072 m³ de lames pour 3 000 m³ de capacité : il faudra produire par avance dès le 4e trimestre de 2028, ce que le budget de 2028 ne prévoit pas. Le budget de production doit donc regarder au-delà de l'année civile et devient un outil de décision sur la capacité. Enfin, la prévision repose sur une tendance linéaire et sur trois années seulement ; elle doit être confrontée aux intentions d'achat des négociants recueillies par les commerciaux.

**Conclusion** : la Scierie doit produire 4 388 m³ de lames en 2028, en anticipant 172 m³ au 1er trimestre pour respecter la capacité de la profileuse, et acheter 8 776 m³ de grumes pour ce produit, dont près des deux tiers au premier semestre.

**Réponses tolérées**
- Coefficients calculés par une autre méthode (rapports à une tendance trimestrielle, moyennes mobiles), si le candidat le signale : l'annexe 3.5 fixe la méthode, la réponse attendue la suit ; la suite est notée en cohérence.
- Ventes prévues arrondies autrement (aucun arrondi n'est nécessaire avec les données du cas).
- Anticipation répartie autrement, si les conditions indiquées dans les alternatives sont respectées.
- Proposition de relever la production du 4e trimestre de 2028 pour préparer la saison de 2029, au titre du commentaire, sans modifier le budget établi selon les règles de l'annexe.
- Stock de fin de 2028 fixé sans calculer les ventes du 1er trimestre 2029, s'il est justifié par une hypothèse explicite (par exemple, stock égal à celui du 31/12/2027) ; l'item 3.1-02 est alors noté pour moitié sur ce point.

**Erreurs fréquentes**
- `JUR-P02` — Appliquer mal les conventions de l'annexe 3.5 : coefficients appliqués aux ventes de 2027, stock de fin calculé sur les ventes du trimestre lui-même, rendement matière divisé au lieu de multiplié.
- `JUR-T10` — Confondre budget des ventes et budget de production : oublier la variation des stocks, ou ne pas vérifier la capacité.
- `JUR-T03` — Présenter les tableaux sans commenter la saisonnalité ni ses conséquences pour les achats de grumes et la capacité.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3 (arrêté du 4/08/2025), annexe 2, partie 3.1 : budgets et plans prévisionnels opérationnels (ventes, achats…) ; « les techniques de prévisions étudiées en DCG permettront de construire des budgets » | concept et limites | [V] | F10 § 0 |
| Guide pédagogique CRCF (juillet 2026), p. 125 : construire les budgets opérationnels dans l'ordre ; en cas de pénurie, commencer par la ressource rare | ordre des budgets, capacité | [V] | F10 § 2 |
| Coefficients saisonniers et tendance (rappel DCG ; méthode fixée par l'énoncé) | calculs | [S] | F10 § 8 |

### 3.2 Exercer le contrôle budgétaire du centre de sciage (1,5 pt)

**Compétences visées :**
- `3.1.c` — Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte
- `3.1.d` — Interpréter les résultats obtenus

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Coût standard de l'heure 1 760 000 / 3 200 = **550 €** (dont 200 € variables et 350 € fixes) ; heures standard de la production réelle 62 000 × 0,05 = **3 100 h** ; coût préétabli de la production réelle **1 705 000 €** ; charges réelles **1 812 960 €** ; écart global **+ 107 960 € (défavorable)** | 0,5 |
| 3.2-02 | Budget flexible de l'activité réelle 200 × 3 280 + 1 120 000 = **1 776 000 €** ; écart sur budget **+ 36 960 € (D)** ; écart sur activité **− 28 000 € (F)** ; écart sur rendement (3 280 − 3 100) × 550 = **+ 99 000 € (D)** ; contrôle de la somme : 36 960 − 28 000 + 99 000 = 107 960 | 0,5 |
| 3.2-03 | Interprétation et responsabilités : écart sur budget par nature (énergie **+ 19 680**, prix négocié par la direction ; outils de coupe **+ 16 400**, petits bois ; entretien **− 13 120**, faux favorable, entretien reporté ; personnel **+ 14 000**, heures supplémentaires) ; rendement : **120 h** dues aux grumes de petit diamètre (**66 000 €**, service des achats) et **60 h** de pannes (**33 000 €**, entretien reporté : directeur de la Scierie) ; activité favorable trompeuse (heures consommées et non production : 62 000 m³ au lieu de 64 000) ; les chefs d'équipe du sciage ne contrôlent presque rien de l'écart | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **budget flexible** des charges du centre d'analyse et la décomposition de l'écart global en **trois écarts** (budget, activité, rendement) définie à l'annexe 3.5. Le budget flexible ajuste la référence au niveau d'activité réel, ce que le budget initial (statique) ne fait pas ; la décomposition sépare la dépense (budget), l'absorption des charges fixes (activité) et l'efficacité de l'usage de la ligne (rendement). L'analyse est ensuite **adaptée au cas** : décomposition de l'écart sur budget par nature de charge et de l'écart sur rendement par cause, pour rattacher chaque part à son responsable.
- Alternative acceptée : décomposition en écart sur budget (36 960), écart sur activité mesuré aux heures standard de la production réelle (1 740 000 − 1 705 000 = **35 000 €, défavorable**, sous-activité) et écart sur rendement valorisé au seul coût variable (180 × 200 = **36 000 €**), si elle est définie ; la somme est la même (107 960 €) et elle fait mieux apparaître la sous-activité réelle.
- Non accepté : une comparaison au seul budget initial (1 812 960 − 1 760 000 = 52 960 €), sans budget flexible ni coût préétabli : elle mêle l'effet du volume et celui de l'efficacité.

**Conventions rappelées** (annexes 3.2 et 3.5)

Écart = charges réelles − référence ; positif défavorable, négatif favorable ; coût standard de l'heure = charges budgétées / 3 200 h ; heures standard = m³ réellement sciés × 0,05 ; budget flexible = 200 € × heures réelles + 1 120 000 € ; montants à l'euro.

**Calculs détaillés**

*Références et écart global*

| Grandeur | Calcul | Résultat |
|---|---|---:|
| Coût standard de l'heure | 1 760 000 / 3 200 | 550,00 € |
| dont part variable / part fixe | 640 000 / 3 200 ; 1 120 000 / 3 200 | 200,00 € / 350,00 € |
| Heures standard de la production réelle | 62 000 × 0,05 | 3 100 h |
| **Coût préétabli de la production réelle** | 3 100 × 550 | **1 705 000 €** |
| Charges réelles | 380 480 + 180 400 + 118 080 + 734 000 + 300 000 + 100 000 | 1 812 960 € |
| **Écart global** | 1 812 960 − 1 705 000 | **+ 107 960 € (D)** |
| Rendement réel | 3 280 / 62 000 | 0,0529 h par m³ (52,9 h pour 1 000 m³ contre 50) |
| Coût réel de l'heure | 1 812 960 / 3 280 | 552,73 € |

*Décomposition*

| Écart | Calcul | Montant (€) | Sens |
|---|---|---:|---|
| Budget flexible de l'activité réelle | 200 × 3 280 + 1 120 000 | 1 776 000 | |
| **Écart sur budget** | 1 812 960 − 1 776 000 | **+ 36 960** | défavorable |
| **Écart sur activité** | 1 776 000 − 3 280 × 550 = 1 776 000 − 1 804 000 | **− 28 000** | favorable |
| **Écart sur rendement** | (3 280 − 3 100) × 550 | **+ 99 000** | défavorable |
| **Total** | | **+ 107 960** | défavorable |

L'écart sur activité est aussi l'imputation rationnelle des charges fixes : − 350 × (3 280 − 3 200) = − 28 000 €.

*Écart sur budget par nature*

| Charge | Calcul | Écart (€) | Cause relevée à l'annexe 3.2 |
|---|---|---:|---|
| Énergie | (116 − 110) × 3 280 | + 19 680 | prix du nouveau contrat, négocié par la direction |
| Outils de coupe | (55 − 50) × 3 280 | + 16 400 | usure plus rapide des lames sur les grumes de petit diamètre |
| Entretien courant | (36 − 40) × 3 280 | − 13 120 | entretien préventif reporté |
| Personnel de la ligne | 734 000 − 720 000 | + 14 000 | heures supplémentaires pour tenir les livraisons |
| Amortissements, autres charges fixes | | 0 | |
| **Total** | | **+ 36 960** | |

Coûts variables réels par heure : 380 480 / 3 280 = 116 € ; 180 400 / 3 280 = 55 € ; 118 080 / 3 280 = 36 €.

*Écart sur rendement par cause*

| Cause | Heures | Montant (€) |
|---|---:|---:|
| Grumes de petit diamètre : 15 000 × (0,058 − 0,05) | 120 | 66 000 |
| Arrêts pour pannes | 60 | 33 000 |
| **Total** | **180** | **99 000** |

*Décomposition admise (activité mesurée aux heures standard)*

| Écart | Calcul | Montant (€) |
|---|---|---:|
| Budget | 1 812 960 − 1 776 000 | + 36 960 |
| Rendement au coût variable | (3 280 − 3 100) × 200 | + 36 000 |
| Activité (sous-activité) | (200 × 3 100 + 1 120 000) − 3 100 × 550 = 1 740 000 − 1 705 000 | + 35 000 |
| **Total** | | **+ 107 960** |

**Réponse attendue**

*Concepts.* Le **contrôle budgétaire** compare les réalisations à une référence pour expliquer les écarts, en identifier les responsables et décider des actions correctives. Pour un centre dont les charges sont en partie fixes, la bonne référence est le **coût préétabli de la production réelle** (ce que la production obtenue aurait dû coûter), et le **budget flexible** isole ce qui relève de la dépense à activité donnée. L'écart global se décompose en **écart sur budget** (dépense), **écart sur activité** (absorption des charges fixes selon le niveau d'activité) et **écart sur rendement** (heures consommées au-delà du standard). Un écart n'a de sens de gestion que s'il est rattaché à la personne qui en contrôle la cause.

*Résultats.* Le sciage de 62 000 m³ a coûté 1 812 960 €, soit 107 960 € de plus que le coût préétabli (6,33 %). Plus de 90 % de cet écart vient du rendement : 180 heures de plus que le standard, valorisées 99 000 €. L'écart sur budget (36 960 €) est la somme de quatre effets de sens contraires, et l'écart sur activité, favorable, est trompeur : les 3 280 heures dépassent l'activité normale parce que la ligne a mal travaillé, non parce qu'elle a produit davantage ; en volume, la Scierie a scié 62 000 m³ au lieu des 64 000 prévus, et la sous-activité mesurée aux heures standard est de 35 000 €.

*Interprétation et responsabilités.* Les 120 heures dues aux grumes de petit diamètre (66 000 €) et l'usure des outils de coupe qu'elles provoquent (16 400 €) relèvent du **service des achats** : l'économie réalisée sur le prix des grumes doit être comparée à ces 82 400 € de surcoût au sciage, ce que personne n'a fait. Les 60 heures de pannes (33 000 €) sont vraisemblablement liées à l'entretien préventif reporté à la demande du directeur de la Scierie, qui fait apparaître un écart favorable de 13 120 € sur l'entretien : économie apparente, surcoût réel, décision qui relève du **directeur de la Scierie** et du chef d'équipe de la maintenance. Le prix de l'énergie (19 680 €) relève de la **direction**, qui a négocié le contrat. Les heures supplémentaires (14 000 €) sont la conséquence des heures perdues. Les **chefs d'équipe du sciage** ne contrôlent qu'une faible part de l'écart : les juger sur le rendement global de 2027 serait injuste, comme le craint le chef d'équipe du sciage (annexe 3.4).

**Conclusion** : l'écart défavorable de 107 960 € tient surtout à des décisions prises hors du centre de sciage (achat de petits bois, entretien reporté, contrat d'énergie) ; le contrôle budgétaire n'est utile que s'il décompose les écarts jusqu'à leurs causes et les rattache à ceux qui les maîtrisent, et les standards de rendement doivent tenir compte du diamètre des grumes.

**Réponses tolérées**
- Décomposition admise (activité aux heures standard, rendement au coût variable), si elle est définie (voir les alternatives).
- Écart sur rendement non ventilé par cause, si l'interprétation rattache clairement les grumes de petit diamètre aux achats et les pannes à l'entretien.
- Comparaison complémentaire au budget initial (52 960 €), si le candidat montre qu'elle ne suffit pas.
- Rendement exprimé en m³ par heure (20 m³ standard contre 18,90 m³ réels).
- Lien entre les pannes et l'entretien reporté présenté comme une hypothèse, ou part des 33 000 € attribuée au chef d'équipe de la maintenance, si le rôle du directeur dans le report est relevé.

**Erreurs fréquentes**
- `JUR-P03` — Décomposition non maîtrisée : budget flexible calculé aux heures standard dans l'écart sur budget, ou écart sur activité calculé sur le coût total au lieu des seules charges fixes.
- `JUR-T03` — Décrire les écarts (« l'écart sur budget est défavorable ») sans les relier aux faits de l'annexe 3.2 ni aux responsables.
- `JUR-T07` — Lire l'écart favorable sur activité ou sur l'entretien comme une bonne nouvelle, sans adapter la lecture de l'outil au contexte.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 3.1 : contrôle budgétaire, calculs et analyse d'écarts ; « les techniques de calcul d'écarts seront utilisées au profit de situations complexes et adaptées à des contextes variés » | concept | [V] | F10 § 0 |
| Guide pédagogique CRCF (juillet 2026), p. 125 : « non pas décrire, ni commenter, mais interpréter » les écarts | interprétation | [V] | F10 § 0 |
| Coût préétabli, budget flexible, écarts sur budget, sur activité et sur rendement (définitions de l'annexe 3.5) | calculs | [S] | F10 § 6 |

### 3.3 Analyser le changement de la démarche budgétaire (1,5 pt)

**Compétences visées :**
- `2.4.a` — Identifier le type de changement observé et ses leviers
- `2.4.c` — Apprécier les conséquences du changement

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Type de changement justifié par les faits : **changement radical** de la culture de gestion (objectifs annuels imposés, aucun découpage, aucun suivi en cours d'année, contrôle direct par les dirigeants → budgets construits avec les équipes, trimestriels, contrôle mensuel, responsabilités et primes individualisées), décidé par le repreneur après la reprise mais **participatif** dans sa mise en œuvre ; activité et structure inchangées : la rupture porte sur la manière de piloter ; phase de dégel en cours (essai de 2028) | 0,5 |
| 3.3-02 | Leviers classés : **matériels** (arrêté mensuel des comptes, tableaux de budget et d'écarts, temps de réunion), **immatériels** (procédure et calendrier budgétaires, centres de responsabilité, budget flexible, primes liées aux objectifs, sens donné par le plan « TALBASTRE 2030 »), **humains** (participation des chefs d'équipe, formation de deux jours, contrôleur de gestion comme relais, réunions mensuelles) | 0,5 |
| 3.3-03 | Conséquences appréciées avec les réactions : **comportements** (implication et appropriation, mais marges de sécurité dans les budgets, recherche de l'indicateur au détriment de l'entretien ou de la qualité, sentiment d'injustice si la prime porte sur des écarts non maîtrisés : 3.2) ; **culture** (confiance et présence des dirigeants → mesure et formalisation, vécues comme une surveillance ; crainte de suppressions de postes) ; **charge de travail** (arrêté mensuel à deux personnes, tableaux des chefs d'équipe) ; **relations entre les deux sociétés** (budget de production de la Scierie et besoins de TALBASTRE Construction à coordonner, arbitrage en saison) ; bilan : changement utile mais risqué s'il n'est pas accompagné | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **typologie du programme** (changement incrémental ou radical ; leviers matériels, immatériels et humains), complétée par l'appréciation des conséquences humaines, organisationnelles et financières. Le changement est lu à partir des faits des annexes 3.3 et 3.4, et relié au contrôle budgétaire de la question 3.2, qui montre ce que la nouvelle démarche peut apporter et ce qu'elle peut coûter en équité.
- Alternatives acceptées : qualifier le changement d'**incrémental** pour la Scierie, dont les métiers et la structure ne changent pas, à condition de reconnaître la rupture dans la culture de gestion ; lecture complémentaire **imposé ou négocié, prescrit ou construit** (prescrit par le repreneur, construit avec les équipes) ; analyse des freins par niveau (individuels, collectifs, culturels) en appui des conséquences.
- Non accepté : une récitation des modèles d'accompagnement sans qualification ni conséquences ; une analyse des règles du dialogue social, hors du sujet de l'UE 3.

**Réponse attendue**

*Concepts.* Le programme distingue le **changement incrémental**, ajustement progressif dans le cadre existant, et le **changement radical**, qui rompt avec le modèle, la structure ou la culture. Le guide renvoie au changement radical défini par Richard Soparnot. Les **leviers** du changement sont matériels (outils, moyens, temps), immatériels (procédures, structure, système de contrôle et d'incitation, culture, sens) et humains (formation, participation, relais). Apprécier les **conséquences** d'un changement, c'est mesurer ses effets sur les comportements, l'organisation, les coûts et la performance.

*Type de changement.* Les métiers, les produits et la structure en deux centres de profit ne changent pas : la Scierie continue de scier, sécher, raboter et profiler. Mais la manière de piloter est entièrement renversée : on passe d'objectifs annuels fixés par la famille, sans découpage ni suivi, et d'un contrôle par la présence quotidienne des dirigeants, à des budgets trimestriels construits par les équipes, à un contrôle mensuel et à des responsabilités et des primes individualisées. C'est un **changement radical de la culture de gestion**, voulu par le repreneur dans la suite de la reprise : il est prescrit dans son principe et participatif dans sa mise en œuvre. Selon Lewin (1947), le changement passe par le dégel, le changement et la cristallisation. L'essai de 2028 à la Scierie correspond au dégel : il doit faire admettre que l'ancienne démarche ne suffit plus, ce que montrent les écarts non expliqués de 2027.

*Leviers.* Matériels : arrêté mensuel des comptes, tableaux de budget flexible et d'écarts, temps libéré pour les réunions. Immatériels : calendrier budgétaire, découpage en centres et en trimestres, responsabilités écrites, prime des chefs d'équipe, et le sens donné par le troisième axe du plan « TALBASTRE 2030 ». Humains : participation des chefs d'équipe à la construction de leur budget, deux jours de formation, rôle de relais du contrôleur de gestion et des réunions mensuelles.

*Conséquences.* Sur les **comportements**, la participation peut impliquer les chefs d'équipe (la cheffe d'équipe du profilage « connaît ses machines mieux que personne ») et améliorer la qualité des prévisions. Mais un budget lié à une prime incite à se ménager des marges de sécurité, à préférer l'indicateur à l'intérêt de l'entreprise (reporter l'entretien pour tenir le budget, comme en 2027) et crée un sentiment d'injustice si la prime porte sur des écarts que l'équipe ne maîtrise pas (petits bois, énergie). Sur la **culture**, la mesure et la formalisation remplacent la confiance et la présence des dirigeants : les anciens peuvent y voir une défiance (« une affaire de bureau »), et les salariés craignent que les budgets servent à supprimer des postes ; à l'inverse, la culture de la famille n'expliquait rien, puisque les écarts de 2027 seraient restés invisibles. Sur la **charge de travail**, l'arrêté mensuel double le travail d'une comptabilité de deux personnes, et les chefs d'équipe redoutent les tableaux : le coût du changement doit être mesuré. Sur les **relations entre les deux sociétés**, des budgets construits séparément peuvent raviver la concurrence pour le bois en saison ; la démarche n'est cohérente que si le budget de production de la Scierie intègre les besoins prévus des chantiers et si la direction fixe à l'avance les règles d'arbitrage.

**Conclusion** : le passage à une démarche budgétaire participative est un changement radical de culture de gestion pour une ancienne entreprise familiale ; il peut responsabiliser et rendre visibles des pertes jusqu'ici ignorées, à condition que les objectifs portent sur ce que chacun maîtrise, que la charge de travail soit proportionnée à une PME et que la coordination entre la Scierie et TALBASTRE Construction soit organisée.

**Réponses tolérées**
- Changement qualifié d'incrémental, s'il est argumenté comme indiqué dans les alternatives.
- Référence aux huit étapes de Kotter (1996), si elle sert l'analyse.
- Référence à la courbe du deuil de Kübler-Ross (1969), adaptée au changement en sept phases, pour situer les réactions recueillies.
- Lecture de l'apprentissage en simple ou double boucle (Argyris et Schön, 1978) pour qualifier ce que le contrôle budgétaire peut apporter.

**Erreurs fréquentes**
- `JUR-T01` — Réciter les modèles du changement sans les appliquer à TALBASTRE.
- `JUR-T03` — Paraphraser les réactions de l'annexe 3.4 sans les relier à un type de conséquence.
- `JUR-T05` — Traiter le changement sans lien avec le contrôle de gestion (écarts non maîtrisés, coût de l'arrêté mensuel, primes).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.4 : types de changement (incrémental, radical) et leviers (matériels, immatériels, humains) | qualification | [V] | F07 § 0, § 1.1, § 1.2 |
| Guide pédagogique CRCF (juillet 2026), p. 122 : « le changement radical défini par Richard Soparnot » | qualification du changement | [V] | F07 § 2.6 ; F13 |
| Guide pédagogique CRCF (juillet 2026), p. 122 : « les trois phases du changement identifiées par Kurt Lewin (dégel, changement et cristallisation) » | phase de dégel | [V] | F07 § 2.1 ; F13 |
| Conséquences du changement sur l'organisation, les coûts et la performance | analyse | [V] | F07 § 0 |

### 3.4 Note à Mme Claire DUBRANCQ (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `3.1.e` — Élaborer des préconisations
- `3.1.f` — Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle
- `2.4.e` — Produire une synthèse rédigée et structurée relative à l'accompagnement du changement

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui ne traite que la démarche budgétaire ou que l'accompagnement du changement, ou qui répète les calculs sans préconiser, ou qui dépasse nettement les 20 lignes |
| 1 | Démarche et accompagnement présents, mais enseignements du contrôle du sciage absents ou non reliés aux responsabilités, ou préconisations générales sans lien avec les réactions recueillies |
| 1,5 | Six critères satisfaits : démarche budgétaire présentée (prévisions, budgets en cascade, budget flexible, contrôle mensuel, responsabilités) ; enseignements chiffrés du contrôle du sciage ; améliorations précises (standards par diamètre de grumes, objectifs sur ce qui est maîtrisé, coordination avec TALBASTRE Construction) ; accompagnement structuré, à la mesure d'une PME ; 20 lignes au maximum |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **synthèse et de préconisation** qui relie la gestion prévisionnelle (budgets, contrôle) et l'accompagnement du changement : la démarche budgétaire n'est acceptée que si elle est juste (objectifs maîtrisables) et proportionnée (charge de travail), et elle s'installe en trois temps (dégel, changement, cristallisation) avec des leviers humains.
- Alternative acceptée : plan d'accompagnement structuré par les huit étapes de Kotter (1996).
- Alternative acceptée : plan structuré selon Autissier et Moutot (2007), en diagnostic, accompagnement et pilotage.
- Alternatives acceptées : arrêté trimestriel complet et suivi mensuel de quelques indicateurs physiques à la place d'un arrêté mensuel complet ; prime fondée sur plusieurs indicateurs maîtrisés plutôt que sur le respect global du budget.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

> **À Mme Claire DUBRANCQ — Objet : refonder la démarche budgétaire de la Scierie**
>
> **1. Une démarche en cascade.** Les budgets partent des prévisions de ventes par produit, puis fixent la production, les achats de grumes et les charges de chaque centre, par trimestre. Pour les lames de terrasse, 4 400 m³ de ventes en 2028 imposent de produire 172 m³ par avance au 1er trimestre (profileuse saturée au 2e) et d'acheter 8 776 m³ de grumes, dont 63 % au premier semestre. Les charges des centres sont suivies en budget flexible, chaque mois, avec le directeur de la Scierie et les chefs d'équipe.
>
> **2. Ce que montre le sciage en 2027.** L'écart global est défavorable de 107 960 €, dont 99 000 € de rendement : 120 heures dues aux grumes de petit diamètre achetées par les achats (66 000 €, plus 16 400 € d'outils de coupe) et 60 heures de pannes liées à l'entretien reporté (33 000 €). L'écart favorable sur activité est trompeur. Les chefs d'équipe ne maîtrisent qu'une faible part de l'écart.
>
> **3. Améliorations.** Fixer des standards de rendement par classe de diamètre ; rattacher chaque écart à celui qui en maîtrise la cause (achats, direction, maintenance) ; fonder la prime des chefs d'équipe sur des indicateurs qu'ils maîtrisent, sans récompenser le report de l'entretien ; construire le budget de production de la Scierie avec les besoins prévus de TALBASTRE Construction et une règle d'arbitrage fixée à l'avance.
>
> **4. Accompagner le changement.** Dégel : présenter à toutes les équipes les écarts de 2027 et dire que les budgets servent à piloter, non à supprimer des postes. Changement : construire les budgets de 2029 avec les chefs d'équipe, en commençant par les volontaires (profilage) ; former, et limiter les tableaux à quelques indicateurs. Cristallisation : prime en 2029 seulement, arrêté mensuel simplifié pour une comptabilité de deux personnes, bilan de l'essai fin 2028.

**Réponses tolérées**
- Autre ordre (accompagnement d'abord), si la démarche et les enseignements du sciage sont présents.
- Arrêté trimestriel avec indicateurs mensuels de quantités et d'heures, s'il est justifié par la taille des services communs.
- Préconisation de réviser les standards de 2028 dès maintenant, si elle est reliée à l'achat de grumes de petit diamètre.

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans structure ni recommandation.
- `JUR-T09` — Préconiser un dispositif hors d'échelle pour une PME (direction de la transformation, comités multiples, arrêté hebdomadaire).
- `JUR-T05` — Séparer la démarche budgétaire et l'accompagnement du changement, sans relier l'équité des objectifs à l'adhésion des chefs d'équipe.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide pédagogique CRCF (juillet 2026), p. 125 : le contrôle budgétaire doit permettre de confirmer ou de réorienter les choix | préconisations | [V] | F10 § 2 |
| Lewin (1947) : dégel, changement, cristallisation | plan d'accompagnement | [V guide p. 122] | F07 § 2.1 ; F13 |
| Kotter (1996) : huit étapes de la conduite du changement | plan d'accompagnement (alternative) | [S] | F07 § 2.2 ; F13 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |
