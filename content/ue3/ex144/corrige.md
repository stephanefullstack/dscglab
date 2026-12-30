# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 144 — Dossier 2 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F04 pilotage des processus de production (§ 5, goulots et facteur rare ; § 6, yield management des services non stockables ; § 8, coûts pertinents et approche marginale), F06 pilotage des processus support (§ 1, conventions ; § 2, modèle de Wilson ; § 4, tarifs dégressifs ; § 6, plannings d'approvisionnement ; § 8, pièges), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (résultat marginal du bloc de 40 chambres nuit par nuit et prix plancher du jeudi recalculés par le modèle des coûts pertinents ; taux d'occupation recalculés ; quantité économique de chaque tranche, quantité ramenée au seuil, coût total par tranche, nombre de commandes et périodicité recalculés ; coût des achats de 2027 recalculé ; planning selon la règle et planning adapté à la capacité recalculés ; contributions des quatre réponses, demande du jeudi qui renverse la décision et prix plancher d'une chambre : calculs divers recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Service non stockable et démarche de yield management par l'approche marginale ; contribution et taux d'occupation des quatre réponses ; réponse retenue ; demande du jeudi qui renverse la décision, prix plancher du jeudi, risques | `2.1.d` Évaluer les résultats obtenus ; `2.1.b` Sélectionner des outils de gestion adaptés au contexte | 2 |
| 2.2 Outil d'approvisionnement choisi et justifié ; quantité économique par tranche, quantité ramenée au seuil, coût total par tranche ; politique retenue, nombre de commandes, périodicité ; comparaison avec 2027 et intérêt de la centralisation | `2.3.b` Sélectionner des outils de gestion adaptés à l'organisation ; `2.3.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte | 1,5 |
| 2.3 Planning d'approvisionnement d'avril à septembre 2028 selon la règle ; mois où le stock de sécurité et la capacité imposent d'adapter la quantité ; planning adapté | `2.3.d` Mettre en œuvre ces outils | 1 |
| 2.4 Note à M. Théo SALDEBRUNE (20 lignes au maximum) : réponse à l'organisateur, politique d'approvisionnement, effets sur la contribution et sur les clients, préconisations pour la saison | `2.1.e` Élaborer des préconisations en matière de gestion des processus de production ; `2.1.f` Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production | 1,5 |
| **Dossier 2 – Remplir les chambres et approvisionner la saison : yield management, commande à tarifs dégressifs et planning d'approvisionnement** | | **6** |

---

## DOSSIER 2 – REMPLIR LES CHAMBRES ET APPROVISIONNER LA SAISON : YIELD MANAGEMENT, COMMANDE À TARIFS DÉGRESSIFS ET PLANNING D'APPROVISIONNEMENT (6 points)

### 2.1 Répartir les chambres de l'hôtel Océan entre le groupe et les clients individuels (2 pts)

**Compétences visées :**
- `2.1.d` — Évaluer les résultats obtenus
- `2.1.b` — Sélectionner des outils de gestion adaptés au contexte

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Concepts et choix de la démarche : la nuitée de chambre est un **service non stockable** (une chambre non vendue un soir est perdue), produit avec une **capacité fixe** (72 chambres), des coûts surtout fixes et un coût variable faible (35 €), pour une demande **segmentée** (clients individuels au prix public, groupe au prix négocié) qui réserve à des dates différentes ; d'où le **yield management** : répartir la capacité entre segments pour maximiser la contribution, et non le taux d'occupation. Décision par l'**approche marginale** et les **coûts pertinents** : coûts variables, coût propre au séminaire et **coût d'opportunité** des clients individuels évincés ; les coûts fixes de l'hôtel ne sont pas pertinents ; le coût complet et le seul taux d'occupation sont écartés | 0,5 |
| 2.1-02 | Contributions unitaires : nuitée individuelle **220 €** (225 − 35 + 30) ; groupe **6 800 €** par nuit avec 40 chambres (40 × 115 + 40 × 70 − 600), **5 650 €** avec 30 chambres et 40 forfaits ; contributions des nuits du lundi au jeudi : A **40 040 €**, B **54 920 €**, C **56 920 €**, D **55 600 €** ; clients individuels évincés : B **56**, C **16**, D **32** (le jeudi, 40 évincés avec B et non 46 : sans le groupe, l'hôtel n'en aurait accueilli que 72 sur 78) | 0,5 |
| 2.1-03 | Taux d'occupation : A **63,19 %**, B et C **99,31 %**, D **93,75 %** ; réponse retenue : **C** (trois nuits), qui rapporte **16 880 €** de plus que le refus, **2 000 €** de plus que B et **1 320 €** de plus que D ; B et C ont le même taux d'occupation mais pas la même contribution : le taux d'occupation ne suffit pas à décider ; lecture nuit par nuit : le bloc rapporte 6 800 €, 5 920 € et 4 160 € du lundi au mercredi, mais fait perdre **2 000 €** le jeudi | 0,5 |
| 2.1-04 | Sensibilité et risques : accueillir le groupe le jeudi devient avantageux si la demande individuelle attendue ce soir-là est de **62 chambres ou moins** (32 + 6 800 / 220 = 62,91) ; **prix plancher** d'une chambre du groupe le jeudi **200 €** (coût pertinent de 320 € par participant, forfait compris) ; risques : prévision individuelle incertaine (25 % seulement des nuitées réservées au 1er mars, réservations tardives par les plateformes), mais la fête de la mer a rempli l'hôtel le jeudi trois années de suite ; risque que l'organisateur refuse C et parte : B reste préférable au refus (+ 14 880 €), d'où une négociation qui garde B en repli ; 16 clients individuels évincés du mardi au mercredi et relation avec une entreprise, cliente possible des séminaires d'hiver | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **yield management** (gestion de la capacité d'un service non stockable entre segments de clientèle et dans le temps), mis en œuvre par l'**approche marginale** : contribution de chaque réponse sur les nuits concernées, ou, ce qui revient au même, résultat marginal du bloc de chambres nuit par nuit, coût d'opportunité des clients individuels évincés compris. La capacité de 72 chambres est une **ressource rare** certaines nuits seulement (mardi à jeudi), ce qui relie la décision à la gestion des goulots d'étranglement.
- Alternative acceptée : la présentation **nuit par nuit** (résultat marginal du bloc de 40 chambres : + 6 800, + 5 920, + 4 160, − 2 000 €) puis l'addition des nuits retenues par chaque réponse, au lieu du calcul des contributions totales ; seule la contribution de D impose un calcul à part.
- Alternative acceptée : une présentation en **gain par rapport au refus** (B + 14 880, C + 16 880, D + 15 560 €), si les contributions des clients individuels évincés sont bien déduites.
- Alternative acceptée : le raisonnement en **contribution par chambre et par nuit** (220 € pour un client individuel, 185 € pour une chambre du groupe avant le coût propre du séminaire) pour expliquer que le groupe ne doit avoir que les nuits où les chambres resteraient vides.
- Non accepté : décider sur le chiffre d'affaires ou sur le taux d'occupation (B « remplit l'hôtel ») ; comparer au coût complet d'une nuitée ; oublier le forfait séminaire, le coût propre de 600 € par nuit ou les clients individuels évincés ; compter les évincés du jeudi sur la demande de 78 au lieu des 72 chambres que l'hôtel aurait vendues ; une modélisation probabiliste de la demande (seule la prévision donnée est à utiliser).

**Conventions rappelées** (annexe 2.4)

Contribution d'une nuitée individuelle = prix public × (1 − taux de commission) − coût variable de la chambre + dépense de restauration × (1 − taux de coûts variables) ; contribution du groupe pour une nuit = chambres × (prix négocié − coût variable de la chambre) + participants × (forfait − coûts variables du forfait) − coût propre de la nuit ; chambres individuelles = la plus petite des valeurs « demande » et « 72 − chambres du groupe » ; taux d'occupation = nuitées vendues / 288 × 100.

**Calculs détaillés** (€, nuits du lundi 15 au jeudi 18 mai 2028)

*Contributions unitaires*

| | Calcul | Contribution |
|---|---|---:|
| Nuitée individuelle | 250 × 90 % − 35 + 50 × 60 % = 225 − 35 + 30 | **220** |
| Chambre du groupe | 150 − 35 | 115 |
| Forfait séminaire d'un participant | 120 − 50 | 70 |
| Groupe, une nuit, 40 chambres et 40 participants (B, C) | 40 × 115 + 40 × 70 − 600 = 4 600 + 2 800 − 600 | **6 800** |
| Groupe, une nuit, 30 chambres et 40 participants (D) | 30 × 115 + 40 × 70 − 600 = 3 450 + 2 800 − 600 | **5 650** |

*Chambres vendues aux clients individuels et clients évincés*

| Nuit | Demande | A : refus | B : 40 ch. 4 nuits | C : 40 ch. 3 nuits | D : 30 ch. 4 nuits |
|---|---:|---:|---:|---:|---:|
| Lundi | 30 | 30 | 30 (0 évincé) | 30 (0) | 30 (0) |
| Mardi | 36 | 36 | 32 (4) | 32 (4) | 36 (0) |
| Mercredi | 44 | 44 | 32 (12) | 32 (12) | 42 (2) |
| Jeudi | 78 | 72 | 32 (40) | 72 (0) | 42 (30) |
| **Total** | | **182** | **126 (56)** | **166 (16)** | **150 (32)** |

*Contribution et taux d'occupation de chaque réponse*

| | A : refus | B : demande entière | C : trois nuits | D : 30 chambres |
|---|---:|---:|---:|---:|
| Clients individuels (× 220) | 182 × 220 = 40 040 | 126 × 220 = 27 720 | 166 × 220 = 36 520 | 150 × 220 = 33 000 |
| Groupe | 0 | 4 × 6 800 = 27 200 | 3 × 6 800 = 20 400 | 4 × 5 650 = 22 600 |
| **Contribution des quatre nuits** | **40 040** | **54 920** | **56 920** | **55 600** |
| Gain par rapport au refus | — | + 14 880 | **+ 16 880** | + 15 560 |
| Nuitées vendues | 182 | 70 + 72 + 72 + 72 = 286 | 70 + 72 + 72 + 72 = 286 | 60 + 66 + 72 + 72 = 270 |
| **Taux d'occupation** | **63,19 %** | **99,31 %** | **99,31 %** | **93,75 %** |

*Lecture nuit par nuit du bloc de 40 chambres* (par participant : prix 150 + 120 = 270 € ; coûts pertinents 35 + 50 + 600 / 40 = 100 €, plus la contribution des clients évincés répartie sur les 40 chambres)

| Nuit | Clients évincés | Coût d'opportunité par chambre | Coût pertinent | Résultat marginal par chambre | Bloc de 40 chambres |
|---|---:|---:|---:|---:|---:|
| Lundi | 0 | 0 | 100 | 170 | **+ 6 800** |
| Mardi | 4 | 4 × 220 / 40 = 22 | 122 | 148 | **+ 5 920** |
| Mercredi | 12 | 12 × 220 / 40 = 66 | 166 | 104 | **+ 4 160** |
| Jeudi | 40 | 40 × 220 / 40 = 220 | 320 | − 50 | **− 2 000** |

B = 6 800 + 5 920 + 4 160 − 2 000 = 14 880 ; C = 6 800 + 5 920 + 4 160 = 16 880. Avec D, la nuit du jeudi rapporte encore 5 650 − 30 × 220 = − 950 € : D fait mieux que B parce qu'il réduit le nombre d'évincés du jeudi, mais moins bien que C, qui les supprime.

*Seuil du jeudi et prix plancher*

- Le bloc est indifférent le jeudi quand les évincés valent 6 800 / 220 = **30,91** chambres, soit une demande individuelle de 32 + 30,91 = **62,91** : avec une demande attendue de **62 chambres ou moins**, B deviendrait préférable à C.
- Prix plancher d'une chambre du groupe le jeudi : le bloc doit couvrir 40 × 220 + 600 = 9 400 € ; par participant 9 400 / 40 = 235 € = prix de la chambre − 35 + 70, d'où un prix de chambre de **200 €** (soit 320 € par participant, forfait de 120 € compris).

**Réponse attendue**

*Concepts.* Une nuitée de chambre est un **service non stockable** : produite chaque soir avec une capacité fixe, elle est perdue si elle n'est pas vendue. Les coûts de l'hôtel sont surtout fixes (personnel permanent, entretien), le coût variable d'une nuitée faible (35 €) ; la demande se compose de segments qui paient des prix différents et réservent à des moments différents : le groupe demande une réponse en mars, les clients individuels réservent tard. Le **yield management** consiste à répartir la capacité entre ces segments et dans le temps pour maximiser la contribution : vendre au groupe les nuits où les chambres resteraient vides, garder pour les clients individuels les nuits où ils rempliraient l'hôtel. La décision repose sur l'**approche marginale** : seuls comptent les coûts qui varient avec la réponse (coûts variables, coût propre au séminaire) et le **coût d'opportunité** des clients individuels évincés. Les coûts fixes de l'hôtel n'interviennent pas.

*Application.* Une chambre du groupe rapporte 185 € avant le coût propre du séminaire, moins qu'une nuitée individuelle (220 €) : le groupe n'est intéressant que là où il occupe des chambres qui resteraient libres. C'est le cas du lundi au mercredi (30 à 44 chambres individuelles attendues sur 72) ; ce n'est pas le cas le jeudi, où la fête de la mer remplirait l'hôtel de clients individuels : chaque chambre du groupe y évince un client qui rapporte 220 €. La demande entière (B) remplit l'hôtel à 99,31 %, mais la réponse C atteint le même taux d'occupation avec une contribution supérieure de 2 000 €, parce qu'elle laisse le jeudi aux clients individuels. Réduire le bloc à 30 chambres (D) limite les évictions sans les supprimer.

*Risques.* La prévision du jeudi est fragile : trois quarts des nuitées individuelles ne sont pas encore réservées et arrivent tard, souvent par les plateformes ; mais le jeudi est demandé à 78 chambres, loin du seuil de 62, et l'hôtel a été plein ce soir-là trois années de suite. Le second risque est commercial : l'organisateur peut refuser trois nuits et partir. La réponse B reste alors très supérieure au refus (+ 14 880 €) : il faut proposer C en gardant B en repli, ou proposer le jeudi au prix plancher de 200 € la chambre. Enfin, 16 clients individuels sont évincés le mardi et le mercredi : ils peuvent être orientés vers l'hôtel des Lacs, et l'entreprise du séminaire est une cliente possible des séminaires d'hiver.

**Conclusion** : proposer à l'organisateur un séminaire de trois nuits, du lundi au mercredi, au prix demandé ; à défaut, accepter les quatre nuits, de préférence avec un prix de chambre d'au moins 200 € le jeudi. Le critère de décision est la contribution des nuits concernées, clients évincés compris, et non le taux d'occupation.

**Réponses tolérées**
- Contribution des clients individuels calculée sans la marge de restauration (190 € par nuitée), si elle est appliquée de façon cohérente : A 34 580, B 51 140, C 51 940, D 51 100 € ; C reste la réponse retenue.
- Gain par rapport au refus présenté sans calculer les contributions totales, si les évincés sont déduits.
- Seuil du jeudi exprimé en clients évincés (30,91, soit 30 évincés au plus) plutôt qu'en demande, s'il est relié à la demande.
- Réponse D retenue comme compromis commercial, si le candidat montre qu'elle rapporte 1 320 € de moins que C et la justifie par le risque de perdre le groupe.

**Erreurs fréquentes**
- `JUR-T07` — Appliquer une technique sans justifier le choix de l'approche marginale, ou décider sur le taux d'occupation.
- `JUR-V02` — Ne pas reconnaître que la capacité de 72 chambres n'est rare que certaines nuits, et traiter les quatre nuits en bloc.
- `JUR-T09` — Raisonner comme dans une usine (coût complet d'une nuitée, stockage possible) en oubliant les spécificités d'un service non stockable.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, annexe 2, l. 782-783, et guide pédagogique CRCF (juillet 2026), p. 120 : optimisation des capacités, goulots d'étranglement et yield management, spécificités des services non stockables | démarche | [V] | F04 § 0, § 5, § 6 |
| Guide p. 120 : approche marginale « qui devra servir à l'ensemble de l'UE », coûts pertinents | coût d'opportunité, prix plancher | [V] | F04 § 8 |
| Sujet 2024, q. 2.2, et rapport du jury 2024, p. 26 : résultat marginal d'une offre sous une ressource rare | rareté de la capacité | [S] | F04 § 5 |
| Conditions du yield management (capacité fixe et périssable, coût marginal faible, demande segmentable, réservation anticipée) et limites (cannibalisation, image) | analyse des risques | [S] | F04 § 6 |

### 2.2 Choisir la politique de commande des produits d'accueil (1,5 pt)

**Compétences visées :**
- `2.3.b` — Sélectionner des outils de gestion adaptés à l'organisation
- `2.3.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Choix de l'outil : **modèle de Wilson enrichi des tarifs dégressifs** (le prix d'achat dépend de la quantité commandée et le coût de possession dépend du prix : les achats entrent dans le coût total) ; hypothèses rappelées (consommation régulière, délai connu, livraison en une fois) et discutées (activité saisonnière) ; pas de modèle avec pénurie (aucun coût de pénurie, un stock de sécurité est fixé) ; demande annuelle **1 630 cartons** (32 600 / 20) | 0,5 |
| 2.2-02 | Quantité économique par tranche : **139,86** (40 €), 144,44 (37,50 €) ramenée au seuil de **200**, 145,42 (37 €) ramenée au seuil de **500** ; coûts totaux **66 598,57 €**, **62 551,50 €**, **62 818,10 €** ; politique retenue : **200 cartons** par commande au prix de 37,50 € | 0,5 |
| 2.2-03 | **8,15 commandes** par an, une tous les **44,17 jours** ; coût des achats de 2027 **67 073,46 €** (65 200 + 1 560 + 313,46), économie **4 521,96 €** (6,74 %), surtout sur le prix (4 075 €) ; intérêt de la centralisation : regrouper les volumes des trois hôtels donne accès à la deuxième tranche, réduit le nombre de commandes et renforce le pouvoir de négociation face au fournisseur ; limites : coût de possession plus élevé, place dans la réserve, dépendance à un fournisseur unique, directeurs d'hôtel dessaisis d'une décision | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **modèle de Wilson avec tarifs dégressifs**. Le barème du fournisseur fait varier le prix avec la quantité commandée ; il faut donc recalculer la quantité économique avec le coût de possession de chaque tranche, la ramener au seuil de la tranche si elle est en dessous, puis comparer des coûts totaux **achats compris**.
- Alternative acceptée : écarter d'emblée la tranche à 40 € (son coût d'achat dépasse de 4 075 € celui de la tranche à 37,50 €, plus que toute économie de gestion possible), si l'argument est chiffré.
- Alternative acceptée : discuter, en complément, une gestion à **période fixe** pendant l'été (une livraison par mois) au vu de la saisonnalité : elle prépare la question 2.3.
- Non accepté : le modèle avec pénurie (aucune rupture n'est admise et aucun coût de pénurie n'est donné) ; comparer des coûts de gestion hors achats entre les tranches ; appliquer le taux de 25 % au coût de passation ; garder la quantité économique de 144,44 cartons au prix de 37,50 € (elle n'y donne pas droit).

**Conventions rappelées** (annexes 2.2 et 2.4)

D = 1 630 cartons ; L = 60 € ; coût de possession = 25 % × prix de la tranche × Q / 2 (stock de sécurité exclu) ; coût total annuel = D × prix + D / Q × L + Q / 2 × 25 % × prix ; année de 360 jours.

**Calculs détaillés** (€ par an)

Demande annuelle : 32 600 nuitées / 20 = **1 630 cartons**.

| Tranche | Coût de possession d'un carton | Q* = √(2 × 1 630 × 60 / p) | Quantité retenue | Achats | Passation | Possession | **Coût total** |
|---|---:|---:|---:|---:|---:|---:|---:|
| 40,00 € (moins de 200) | 10,00 | 139,86 | 139,86 | 65 200,00 | 699,29 | 699,29 | **66 598,57** |
| 37,50 € (200 à 499) | 9,375 | 144,44 | **200** (seuil) | 61 125,00 | 8,15 × 60 = 489,00 | 100 × 9,375 = 937,50 | **62 551,50** |
| 37,00 € (500 et plus) | 9,25 | 145,42 | 500 (seuil) | 60 310,00 | 3,26 × 60 = 195,60 | 250 × 9,25 = 2 312,50 | **62 818,10** |

Politique retenue : **200 cartons** par commande ; 1 630 / 200 = **8,15 commandes** par an ; périodicité 360 / 8,15 = **44,17 jours**. La tranche à 37 € économise 815 € d'achats et 293,40 € de passation, mais coûte 1 375 € de possession de plus : elle revient 266,60 € plus cher par an. Elle immobiliserait aussi un stock moyen de 9 250 € (250 × 37) au lieu de 3 750 € (100 × 37,50), et une livraison de 500 cartons ne tiendrait jamais dans une réserve de 450 cartons.

*Achats de 2027* : 26 commandes de 1 630 / 26 = 62,69 cartons à 40 € : achats 65 200 ; passation 26 × 60 = 1 560 ; possession (1 630 / 26) / 2 × 10 = 313,46 (313,45 avec la quantité arrondie à 62,69) ; coût total **67 073,46 €**. Économie de la politique retenue : **4 521,96 €** par an, soit **6,74 %** (achats − 4 075 ; passation − 1 071 ; possession + 624,04).

**Réponse attendue**

*Concepts.* Le **modèle de Wilson** détermine la quantité par commande qui minimise la somme des coûts de passation, qui baissent quand on commande moins souvent, et des coûts de possession, qui montent avec la taille des commandes ; il suppose une consommation régulière et un prix constant. Quand le fournisseur accorde des **tarifs dégressifs**, le prix dépend de la quantité : le coût de possession change d'une tranche à l'autre et les achats doivent entrer dans le coût total. Pour chaque tranche, on calcule la quantité économique, on la ramène au seuil de la tranche si elle est en dessous, puis on retient la tranche au coût total minimal.

*Application.* Aucune quantité économique n'atteint le seuil des tranches à 37,50 € et à 37 € : l'écart de prix l'emporte pourtant sur le surcoût de possession pour la deuxième tranche, pas pour la troisième. Commander 200 cartons, soit à peu près un mois et demi de consommation moyenne, coûte 62 551,50 € par an. Par rapport aux achats de 2027, hôtel par hôtel, la société économise 4 521,96 € par an, dont 4 075 € sur le prix : c'est l'effet du regroupement des volumes, que chaque hôtel, avec des commandes de 63 cartons en moyenne, ne pouvait pas obtenir. La centralisation renforce donc le pouvoir de négociation d'une PME face à ses fournisseurs. L'économie reste modeste à l'échelle d'un chiffre d'affaires de 13,6 M€, mais elle s'étendra aux autres familles d'achats (produits d'entretien) et permet de suivre les consommations par nuitée. Ses limites tiennent à la dépendance à un fournisseur unique, à la place disponible dans la réserve, aux tournées vers les deux autres hôtels et à l'autonomie retirée aux directeurs d'hôtel, qu'il faut associer au choix des produits.

**Conclusion** : commander 200 cartons au prix de 37,50 €, 8,15 fois par an en moyenne, pour un coût annuel de 62 551,50 € ; la consommation n'étant pas régulière, la périodicité moyenne de 44 jours ne vaut pas calendrier : la question 2.3 fixe les dates de la saison.

**Réponses tolérées**
- Nombre de commandes arrondi à 8 ou à 9 par an pour la périodicité, si le candidat le signale ; périodicité calculée sur 365 jours (44,79 jours) si l'hypothèse est écrite.
- Possession de 2027 calculée sur la quantité arrondie à 62,69 cartons : 313,45 €, coût total 67 073,45 €, économie 4 521,95 € (6,74 %).
- Coût de 2027 calculé avec des commandes de 62,69 cartons arrondies à 63 (coût de possession 315 €), si la démarche est juste.
- Lecture qui relève que l'économie dépend aussi du fournisseur retenu après consultation, et pas seulement de la taille des commandes.

**Erreurs fréquentes**
- `JUR-T11` — Ne pas maîtriser le modèle de Wilson, acquis du DCG, avant de l'enrichir des tarifs dégressifs.
- `JUR-V05` — Oublier qu'une entreprise de services a des fournisseurs et des achats à piloter.
- `JUR-T07` — Prescrire ou appliquer une formule sans dire pourquoi le modèle avec tarifs dégressifs s'impose ici.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, annexe 2, l. 808-810, et guide pédagogique CRCF (juillet 2026), p. 122 : outils classiques de gestion des approvisionnements enrichis (pénurie, tarifs dégressifs) | choix de l'outil | [V] | F06 § 0, § 1 |
| Modèle de Wilson, cité sans date (guide p. 122) | quantité économique | [V] | F06 § 2 ; F13 § 8 |
| Algorithme des tarifs dégressifs (quantité recalculée par tranche, ramenée au seuil, coût total achats compris) | calcul | [V] | F06 § 4, § 8 |

### 2.3 Établir le planning d'approvisionnement de la saison 2028 (1 pt)

**Compétences visées :**
- `2.3.d` — Mettre en œuvre ces outils

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Consommations tirées des nuitées : **120, 150, 225, 250, 250, 220** cartons ; planning selon la règle, lots de 200 : commandes début **avril, mai, juin** (200), **juillet (400)**, **août** (200) ; livraisons début mai, juin, juillet (200), août (400), septembre (200) ; stocks de début 240, 120, 170, 145, 95, 245 et de fin 120, 170, 145, 95, 245, 225 | 0,5 |
| 2.3-02 | Mois à adapter : **août** : un lot ne suffit pas (95 + 200 − 250 = 45 < 60), deux lots dépassent la capacité (95 + 400 = 495 > 450) ; livraison ramenée à **355 cartons** (prix de 37,50 €), commandée début juillet ; planning adapté : stock de fin d'août **200**, livraison de 200 début septembre (400 ≤ 450), stock de fin de septembre **180** ; aucun autre mois ne bute sur la capacité (au plus 400) ; remarque : 5 livraisons en 5 mois l'été contre une tous les 44 jours en moyenne annuelle | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : un **planning d'approvisionnement** à quantité constante (lots de 200 cartons, la quantité de la question 2.2), calé sur les consommations prévues de la saison et non sur la consommation moyenne de l'année, avec stock de sécurité, délai d'un mois et contrôle de la capacité.
- Alternative acceptée : le candidat qui a retenu une autre quantité à la question 2.2 est noté sur un planning cohérent avec sa quantité et la règle.
- Alternative acceptée : proposer, en plus du planning adapté de la règle, une autre solution pour août (deux livraisons dans le mois, si le fournisseur l'accepte, ou une livraison de 215 à 355 cartons), si elle respecte le stock de sécurité et la capacité ; la règle de l'annexe impose 355.
- Non accepté : un planning qui livre le mois même de la commande ; un stock de fin sous 60 cartons ; une livraison qui porte le stock au-delà de 450 cartons ; des consommations calculées sur la moyenne annuelle (1 630 / 12).

**Conventions rappelées** (annexe 2.3)

Livraison au début du mois ; stock de fin = stock de début + livraison − consommation ; commande passée un mois avant le premier mois dont le stock de fin, sans livraison, passerait strictement sous 60 cartons ; nombre de lots juste nécessaire ; stock de début + livraison ≤ 450, sinon livraison ramenée à 450 − stock de début.

**Calculs détaillés** (cartons)

Consommations : 2 400 / 20 = 120 ; 3 000 / 20 = 150 ; 4 500 / 20 = 225 ; 5 000 / 20 = 250 ; 5 000 / 20 = 250 ; 4 400 / 20 = 220 (total 1 215).

*Planning selon la règle, sans contrôle de la capacité*

| Mois | Stock de début | Stock de fin sans livraison | Livraison (début du mois) | Stock après livraison | Consommation | Stock de fin | Commande passée début du mois |
|---|---:|---:|---:|---:|---:|---:|---:|
| Avril | 240 | 120 | — | 240 | 120 | 120 | 200 |
| Mai | 120 | − 30 | 200 | 320 | 150 | 170 | 200 |
| Juin | 170 | − 55 | 200 | 370 | 225 | 145 | 200 |
| Juillet | 145 | − 105 | 200 | 345 | 250 | 95 | 400 |
| Août | 95 | − 155 | 400 | **495 > 450** | 250 | 245 | 200 |
| Septembre | 245 | 25 | 200 | 445 | 220 | 225 | — |

*Planning adapté à la capacité*

| Mois | Stock de début | Livraison | Stock après livraison | Consommation | Stock de fin | Commande passée début du mois |
|---|---:|---:|---:|---:|---:|---:|
| Avril | 240 | — | 240 | 120 | 120 | 200 |
| Mai | 120 | 200 | 320 | 150 | 170 | 200 |
| Juin | 170 | 200 | 370 | 225 | 145 | 200 |
| Juillet | 145 | 200 | 345 | 250 | 95 | **355** |
| Août | 95 | **355** | 450 | 250 | **200** | 200 |
| Septembre | 200 | 200 | 400 | 220 | **180** | — |

Au total, 1 155 cartons livrés de mai à septembre, en cinq livraisons ; la commande de 355 cartons reste dans la tranche à 37,50 €.

**Réponse attendue**

*Concept.* Le **planning d'approvisionnement** traduit la politique de commande en calendrier : à partir des consommations prévues, il fixe la date de chaque commande, compte tenu du délai de livraison, pour que le stock ne passe jamais sous le stock de sécurité, et il vérifie que la réserve peut recevoir chaque livraison.

*Application.* Le stock du 1er avril couvre avril ; il faut ensuite une livraison chaque mois, de mai à septembre, parce qu'un lot de 200 cartons couvre moins d'un mois de consommation en juin, juillet et août. En août, la règle demande deux lots (un seul laisserait 45 cartons, sous les 60 du stock de sécurité), mais la réserve ne peut en recevoir que 355. La livraison d'août, commandée début juillet, est donc ramenée à 355 cartons ; le planning reprend ensuite normalement. La périodicité moyenne de 44 jours calculée à la question 2.2 suppose une consommation régulière : en saison, la société commande tous les mois, et hors saison beaucoup moins souvent.

**Conclusion** : commandes début avril, mai et juin (200 cartons), début juillet (355) et début août (200) ; seul août impose d'adapter la quantité, à cause du stock de sécurité et de la capacité de la réserve.

**Réponses tolérées**
- Planning présenté avec les seules colonnes demandées (consommation, commande, livraison, stocks de début et de fin), si les dates de commande sont lisibles.
- Stock de début présenté après livraison, si le choix est dit et appliqué de façon constante.
- Planning unique établi en appliquant directement la règle de capacité, si le candidat montre qu'août exige deux lots (95 + 200 − 250 = 45 < 60) et que deux lots dépasseraient la réserve (95 + 400 = 495 > 450) : les items 2.3-01 et 2.3-02 sont accordés.

**Erreurs fréquentes**
- `JUR-P02` — Ne pas appliquer la règle et les conventions données en annexe (livraison en début de mois, délai d'un mois, capacité).
- `JUR-T02` — Bâtir le planning sur la consommation moyenne de l'année au lieu des nuitées prévues mois par mois.
- `JUR-T03` — Recopier le tableau sans signaler le mois qui impose d'adapter la quantité ni dire pourquoi.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide pédagogique CRCF (juillet 2026), p. 122, et programme, l. 808-810 : programmation des approvisionnements à travers l'élaboration de plannings | planning | [V] | F06 § 0, § 6 |
| Pièges du planning : la commande précède la livraison du délai ; stock de fin au moins égal au stock de sécurité | contrôle du planning | [V] | F06 § 8 |

### 2.4 Note à M. Théo SALDEBRUNE (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.1.e` — Élaborer des préconisations en matière de gestion des processus de production
- `2.1.f` — Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui ne traite que les chambres ou que les approvisionnements, ou qui reprend les calculs sans décision, ou qui dépasse nettement les 20 lignes |
| 1 | Note qui décide sur le groupe et sur les commandes, chiffres à l'appui, mais sans effet sur les clients ou sans préconisations pour la saison |
| 1,5 | Six critères satisfaits : réponse C proposée, B en repli ou jeudi à 200 € au moins (+ 16 880 € contre + 14 880 €) ; contribution plutôt que taux d'occupation ; effets sur les clients (16 clients évincés, jeudi laissé aux clients individuels, relation avec l'entreprise) ; commandes de 200 cartons (62 551,50 €, économie de 4 521,96 €) et livraison d'août ramenée à 355 cartons ; préconisations faisables pour une PME familiale (règle de répartition par nuit, prix plancher, prévisions par nuit, orientation vers l'hôtel des Lacs, suivi de la contribution par nuit) ; 20 lignes au maximum, réponse aux réactions du directeur et de la chef de réception |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **décision et de préconisations** (constat, décisions chiffrées, effets sur les clients, préconisations pour la saison), qui reprend les résultats des questions 2.1 à 2.3 sans refaire les calculs.
- Alternatives acceptées : retenir D comme compromis si la perte de 1 320 € par rapport à C est assumée et justifiée par la relation avec l'entreprise ; préconiser un relèvement du stock de sécurité d'été ou une seconde livraison mensuelle en août, si l'argument tient à la capacité de la réserve.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

> **À M. Théo SALDEBRUNE — Objet : séminaire de mai et produits d'accueil (mars 2028)**
>
> **1. Le séminaire du 15 mai.** Une chambre vide ne se stocke pas : la bonne réponse est celle qui rapporte le plus sur les nuits concernées, pas celle qui remplit l'hôtel. Le groupe rapporte 6 800 € par nuit, mais le jeudi il évincerait 40 clients de la fête de la mer qui rapportent 8 800 €. Je propose donc un séminaire de trois nuits, du lundi au mercredi : + 16 880 € par rapport au refus, 2 000 € de plus que la demande entière, pour la même occupation (99,31 %). Si l'organisateur tient au jeudi, acceptons plutôt que de le perdre (+ 14 880 €), en demandant au moins 200 € la chambre ce soir-là, et orientons les 16 clients évincés du mardi et du mercredi vers l'hôtel des Lacs.
>
> **2. Les produits d'accueil.** Les commandes de 200 cartons à 37,50 € coûtent 62 551,50 € par an, 4 521,96 € de moins que les achats hôtel par hôtel de 2027. En saison, il faut une livraison par mois ; celle d'août sera ramenée à 355 cartons, faute de place dans la réserve.
>
> **3. Pour la saison.** Fixer pour chaque nuit d'été un nombre maximal de chambres vendues aux groupes et un prix plancher selon la demande attendue ; réserver les groupes aux nuits creuses (début de semaine, avril et mai) ; suivre chaque semaine les réservations et la contribution par nuit, pas seulement le chiffre d'affaires de la veille ; confier ces règles au service de réservation et au directeur de l'hôtel Océan, qui garde la relation avec les groupes.

**Réponses tolérées**
- Autre plan (approvisionnements d'abord), si chaque décision est argumentée.
- Note qui relie la répartition des chambres au premier axe du plan (vente directe aux entreprises hors saison) ou au troisième (indicateurs de contribution par nuit confiés aux directeurs d'hôtel).

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans structure ni décision.
- `JUR-T05` — Séparer la décision de gestion de ses effets sur les clients et sur la relation avec l'entreprise du séminaire.
- `JUR-T13` — Oublier que la note s'adresse au directeur commercial, qui fixe les prix et négocie avec les groupes : elle doit lui donner une position de négociation (réponse proposée, repli, prix plancher).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Sujet 2025, q. 1.5 : note de synthèse bornée à 20 lignes sur une décision de gestion de la production et ses effets sur les parties prenantes | forme de la note | [S] | F04 § 0 |
| Guide p. 120 : préconisations opérationnelles (adapter la capacité, lancer ou non une offre) | préconisations | [V] | F04 § 6, § 8 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex144_hotels_familiaux_yield_management_approvisionnement_consommables/corrige.yaml` : 0 erreur, 0 avertissement ; résultat marginal du bloc de 40 chambres nuit par nuit et prix plancher du jeudi recalculés par le modèle des coûts pertinents ; taux d'occupation recalculés ; quantités économiques, quantités ramenées au seuil, coûts totaux par tranche, nombre de commandes et périodicité recalculés ; coût des achats de 2027 recalculé ; planning selon la règle et planning adapté recalculés ; contributions des quatre réponses, seuil du jeudi et prix plancher d'une chambre : calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2225/calculs.py`) ; barème partiel sur 6 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 49 respectées : présentation commune reprise mot pour mot ; hôtel Océan de 72 chambres ouvert toute l'année ; demande annuelle de produits d'accueil tirée des 32 600 nuitées de 2027 (un carton pour 20 nuitées) ; deuxième axe du plan ; début mars 2028 ; coût variable de 35 € par nuitée commun avec le dossier 1 ; nuitées de juin à septembre prévues (18 900) cohérentes avec la concentration estivale du dossier 1 ; semaine du séminaire placée en mai (3 000 nuitées prévues pour les trois hôtels, 59 % de leur capacité), compatible avec la demande de 30 à 44 chambres sur 72 du lundi au mercredi à l'hôtel Océan.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans les questions ; demande individuelle donnée comme une prévision unique, sans loi de probabilité ; aucune question sur le régime juridique de la société, la gérance ou les associés ; ni TVA, ni impôt, ni actualisation ; aucun outil numérique de réservation ou de gestion des stocks à choisir.
- [x] Conventions écrites dans les annexes 2.3 et 2.4 : contributions, clients évincés, taux d'occupation, coût total d'approvisionnement, règle et capacité du planning, arrondis ; prévision de la demande individuelle déclarée « à utiliser telle quelle » ; consommation annuelle et mensuelle déductibles des nuitées.
- [x] Entités et personnes fictives (M. Yannick BRASSOLIER, Mme Coralie THENDEAU, fête de la mer de Sablevert-Océan) ; entreprise du séminaire, fournisseur et plateformes non nommés ; aucun prix, taux de commission, tarif de fournisseur ou statistique réels ; aucune règle réelle sur les produits d'accueil, l'hygiène ou l'étiquetage ; propos fictifs.
