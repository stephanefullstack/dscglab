# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 73 — Dossier 3 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F04 pilotage des processus de production (§ 0, compétences 2.1.a à 2.1.f ; § 1, conventions ; § 4.1, sous-produits et déchets ; § 5, facteur rare et goulots ; § 8, coûts pertinents et approche marginale ; § 10, pièges), F11 pilotage stratégique de la durabilité (§ 0, compétences 3.2.a à 3.2.c ; § 1, conventions ; § 3.1, scopes ; § 3.4, bilan carbone simplifié, incertitude et plan de réduction ; § 6, pièges), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coût net du cuivre de chaque famille, chutes traitées en sous-produit, recalculé ; programme sous la contrainte du banc de test recalculé : marges unitaires et par minute, ordre, quantités, marge du semestre, valeur de la minute de banc, comparaison avec le classement par marge unitaire ; programme avec 20 samedis recalculé ; intérêt de la seconde équipe de test sur 24 et 20 samedis recalculé, avec la lecture au coût complet ; émissions des postes et parts recalculées ; total, incertitudes, émissions évitées et économie sur le cuivre recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Pertinence du coût de revient actuel pour décider du programme ; ressource rare identifiée ; approche des coûts adaptée | `2.1.b` Sélectionner des outils de gestion adaptés au contexte | 1 |
| 3.2 Coût net du cuivre après traitement des chutes, marge unitaire et par minute de banc, programme optimal comparé à celui du responsable du site, valeur de la minute de banc, seconde équipe de test et nombre de samedis | `2.1.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte ; `2.1.d` Évaluer les résultats obtenus | 1,5 |
| 3.3 Sélection des données selon le périmètre, classement par scope, bilan carbone de 2026 par poste et par scope, émissions évitées par la baisse des chutes, incertitude | `3.2.a` Sélectionner les données nécessaires au reporting en fonction du périmètre défini ; `3.2.b` Élaborer une matrice de double matérialité et un bilan carbone | 2 |
| 3.4 Note au responsable du site et au directeur administratif et financier (20 lignes au maximum) | `2.1.e` Élaborer des préconisations en matière de gestion des processus de production ; `3.2.b` Élaborer une matrice de double matérialité et un bilan carbone | 1,5 |
| **Dossier 3 – Mieux produire au câblage : programme sous la contrainte du banc de test, chutes de cuivre et bilan carbone de l'atelier** | | **6** |

---

## DOSSIER 3 – MIEUX PRODUIRE AU CÂBLAGE : PROGRAMME SOUS LA CONTRAINTE DU BANC DE TEST, CHUTES DE CUIVRE ET BILAN CARBONE DE L'ATELIER (6 points)

### 3.1 Le coût de revient actuel et l'approche adaptée à la décision de programme (1 pt)

**Compétence visée :**
- `2.1.b` — Sélectionner des outils de gestion adaptés au contexte (choix de la méthode de coût selon la décision, sans prescription)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | **Critique du coût de revient actuel pour cette décision** : les charges de l'atelier (salaires, y compris ceux des travailleurs reconnus handicapés, moniteurs, opérateurs de test, amortissements, locaux, chauffage) et l'aide de l'État ne changent pas avec le programme ; les répartir à 30 € par heure (15 € à 48 € par faisceau) les fait passer pour des coûts qui suivraient les faisceaux, et le taux dépend lui-même du volume d'heures retenu ; le cuivre est compté au prix d'achat, sans déduire la valeur des chutes reprises (0,32 € à 3,20 € par faisceau) ; surtout, le classement par marge par faisceau ignore la consommation de la ressource qui manque (6 minutes de banc pour C, 1 minute pour B) | 0,5 |
| 3.1-02 | **Ressource rare identifiée et approche justifiée** : banc de test, 109 200 minutes demandées pour 100 800 disponibles (8 400 minutes manquantes, 7,69 % de la demande), alors que la main-d'œuvre suffit (39 520 heures pour 42 000) ; approche retenue : **coûts partiels** (marge sur coûts variables, après déduction de la valeur nette des chutes) combinés au **raisonnement par facteur rare** (marge par minute de banc) ; conclusion : les charges fixes sont les mêmes quel que soit le programme, seule la marge sur coûts variables du semestre départage les programmes | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **méthode des coûts variables** (marge sur coûts variables par famille), complétée par le **classement des familles par marge sur coûts variables par unité de ressource rare**, ici la minute de banc de test. Elle convient parce que la décision porte sur le semestre, avec un effectif, des équipements et une aide de l'État donnés : seules les charges qui suivent le nombre de faisceaux (cuivre net des chutes, composants, énergie des machines, emballage, transport) varient d'un programme à l'autre, et une seule ressource limite la production.
- Alternatives acceptées : un raisonnement en **coûts pertinents** (charges qui varient avec la décision) ou en coûts spécifiques, qui donne ici le même résultat puisqu'aucune charge fixe n'est propre à une famille ; la mention d'une méthode par activités pour fixer les prix ou revoir les offres à plus long terme, si le candidat montre qu'elle ne répond pas à la décision du semestre. Non accepté : garder le coût de revient actuel pour classer les familles, ou classer par marge sur coûts variables unitaire sans tenir compte des minutes de banc.

**Calculs à l'appui** (annexes 3.2 et 3.3)

| Famille | Minutes de banc demandées | Heures de main-d'œuvre demandées | Charges réparties dans le coût actuel (€ par faisceau) | Valeur des chutes ignorée (€ par faisceau) |
|---|---:|---:|---:|---:|
| A – Fours | 24 000 × 1,5 = 36 000 | 24 000 × 0,50 = 12 000 | 0,50 × 30 = 15,00 | 1,20 × 20 % × 4,00 = 0,96 |
| B – Cellules | 36 000 × 1,0 = 36 000 | 36 000 × 0,45 = 16 200 | 0,45 × 30 = 13,50 | 0,80 × 10 % × 4,00 = 0,32 |
| C – Machines agricoles | 3 700 × 6,0 = 22 200 | 3 700 × 1,60 = 5 920 | 1,60 × 30 = 48,00 | 4,00 × 20 % × 4,00 = 3,20 |
| D – Tableaux de commande | 6 000 × 2,5 = 15 000 | 6 000 × 0,90 = 5 400 | 0,90 × 30 = 27,00 | 0,60 × 25 % × 4,00 = 0,60 |
| **Total** | **109 200** (capacité 120 × 2 × 7 × 60 = 100 800) | **39 520** (disponibles 42 000) | | |

Le banc manque de 8 400 minutes ; il reste 2 480 heures de main-d'œuvre. Contrôle : marge unitaire actuelle = marge sur coûts variables (question 3.2) − valeur des chutes − charges réparties, soit A 21 − 0,96 − 15 = 5,04 € ; B 18 − 0,32 − 13,50 = 4,18 € ; C 66 − 3,20 − 48 = 14,80 € ; D 40 − 0,60 − 27 = 12,40 €.

**Réponse attendue**

*Concepts.* Un **coût complet** (ou coût de revient) incorpore à chaque produit toutes les charges, y compris des charges fixes réparties par une clé (ici les heures de main-d'œuvre). Il sert à connaître ce que coûte un produit sur la durée et à fixer un prix plancher de long terme. Une décision de court terme se prend sur les **coûts qui varient avec elle** : la **marge sur coûts variables** (prix − charges variables) mesure ce que chaque faisceau apporte à la couverture des charges fixes. Quand une ressource ne permet pas de servir toute la demande (**facteur rare**, ou goulot d'étranglement), la contribution de chaque produit se mesure **par unité de la ressource rare** consommée, et non par unité de produit.

*Application.* Le coût de revient de l'atelier ne convient pas à la décision de programme, pour trois raisons. D'abord, les 30 € par heure répartissent des charges qui ne bougeront pas au semestre : les salaires des opérateurs, y compris ceux des travailleurs reconnus handicapés, des opérateurs de test et des moniteurs, l'amortissement du banc et des machines, les locaux et le chauffage, et l'aide de l'État, liée aux postes et non aux faisceaux. Ne plus servir 1 400 faisceaux de machines agricoles n'économise pas 48 € de charges par faisceau, puisque ces charges restent dues. Ensuite, le coût retient le cuivre au prix d'achat sans déduire la valeur des chutes que le récupérateur reprend, ce qui pénalise surtout C et D. Enfin, et c'est le défaut décisif, M. VERLIÈQUE classe les familles par marge par faisceau, comme si le nombre de faisceaux était la limite. Or la limite est le banc : il faudrait 109 200 minutes de test au semestre pour en avoir 100 800, alors que la main-d'œuvre de coupe, de sertissage et d'assemblage a de la marge (39 520 heures pour 42 000). Un faisceau de machines agricoles occupe le banc 6 minutes ; un faisceau de cellules, une minute. Sa comparaison de « 7,50 € la minute » avec « ce que rapporte un faisceau » mélange d'ailleurs deux unités.

**Conclusion** : la décision se prend avec les coûts partiels : marge sur coûts variables de chaque famille, chutes déduites, puis classement par marge par minute de banc de test. Les charges fixes et l'aide de l'État sont les mêmes quel que soit le programme ; elles ne départagent pas les programmes.

**Réponses tolérées**

- Approche présentée comme une démarche de coût pertinent ou d'approche marginale, si les charges fixes sont exclues et la minute de banc retenue comme unité de classement.
- Lecture du taux de 30 € comme une source d'erreur supplémentaire (il dépend des heures prévues : une baisse de volume relèverait le coût de chaque faisceau sans rien changer aux charges).

**Erreurs fréquentes**

- `JUR-V02` — Facteur rare non reconnu : le candidat garde le classement par marge unitaire, ou prend la main-d'œuvre pour la ressource rare sans comparer besoins et capacités.
- `JUR-T07` — Méthode de coût affirmée sans être justifiée par la nature de la décision (court terme, charges fixes données, une contrainte).
- `JUR-T02` — Critique générale du coût complet, sans les faits du cas (charges réparties à 30 € par heure, aide liée aux postes, chutes non déduites, minutes de banc).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, l. 687-688 (« mobiliser des techniques de calcul de coûts adaptées à la situation de gestion et adopter une approche marginale ») ; guide p. 114 et 120 (choix de la méthode de coût sans prescription) | choix de l'approche des coûts | [V] | F04 § 0 |
| Piège « coût complet pour décider » ; facteur rare classé par marge par unité de ressource (rapport du jury 2024 p. 26) | critique du classement actuel | [V] | F04 § 5, § 10 |
| Marge sur coûts variables, charges fixes et variables, coût complet | concepts de la réponse | [S] | F04 § 2, § 8 |

---

### 3.2 Le coût des faisceaux, les chutes de cuivre et le programme sous la contrainte du banc (1,5 pt)

**Compétences visées :**
- `2.1.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte (sous-produit dans le calcul du coût)
- `2.1.d` — Évaluer les résultats obtenus (facteur rare, goulot d'étranglement, valeur d'une capacité supplémentaire)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | **Valeur nette de reprise** 4,40 − 0,40 = 4,00 € le kg ; **coût net du cuivre** A 10,44 €, B 7,28 €, C 34,80 €, D 5,10 € ; coûts variables 27 / 22 / 84 / 50 € ; **marges sur coûts variables unitaires** A 21 €, B 18 €, C 66 €, D 40 € ; **marges par minute de banc** A 14 €, B 18 €, C 11 €, D 16 € | 0,5 |
| 3.2-02 | **Ordre B, D, A, C** ; **programme** B 36 000, D 6 000, A 24 000, C 2 300 faisceaux (100 800 minutes) ; **marge du semestre 1 543 800 €** ; programme de M. VERLIÈQUE (C 3 700, D 6 000, A 24 000, B 27 600) : 1 485 000 € ; **manque à gagner 58 800 €** (8 400 minutes × (18 − 11)) | 0,5 |
| 3.2-03 | **Valeur d'une minute de banc supplémentaire : 11 €** (marge par minute de C, servie en partie) ; seconde équipe : 7,50 € par minute ouverte, mais **8 400 minutes utiles** seulement (1 400 faisceaux C) sur 10 080 ; **24 samedis : 92 400 − 75 600 = 16 800 €** ; **20 samedis suffisent : 92 400 − 63 000 = 29 400 €** ; conclusion : ouvrir 20 samedis | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **classement par marge sur coûts variables par minute de banc**, puis le remplissage du banc dans cet ordre jusqu'à épuisement de la capacité ; une seule contrainte, donc aucune résolution algébrique n'est attendue. Les chutes sont traitées en **sous-produit** : leur valeur nette de reprise est déduite du coût du cuivre (annexe 3.3).
- Alternatives acceptées : un tableau qui calcule directement la marge du semestre pour chaque famille servie, si le classement par minute est justifié ; la seconde équipe raisonnée en marge par minute (11 − 7,50 = 3,50 € par minute utile, soit 3,50 × 420 = 1 470 € par samedi pleinement employé, × 20 = 29 400 €). Non accepté : la valeur de la minute appliquée aux 10 080 minutes proposées.

**Conventions rappelées** (annexe 3.3)

Coût net du cuivre = cuivre acheté × 9,50 − cuivre acheté × part des chutes × valeur nette de reprise ; faisceaux en nombre entier, chaque famille au plus à ses commandes ; charges fixes indépendantes du programme ; un samedi ouvert coûte 3 150 € même s'il n'est pas plein.

**Calculs détaillés**

*Coût net du cuivre, marges unitaires et par minute (€ par faisceau).*

| Famille | Cuivre acheté × 9,50 | Valeur nette des chutes | Coût net du cuivre | Autres charges variables | Coût variable | Prix | Marge sur coûts variables | Minutes de banc | Marge par minute |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A – Fours | 1,20 × 9,50 = 11,40 | 0,24 kg × 4,00 = 0,96 | 10,44 | 16,56 | 27,00 | 48,00 | **21,00** | 1,5 | **14,00** |
| B – Cellules | 0,80 × 9,50 = 7,60 | 0,08 kg × 4,00 = 0,32 | 7,28 | 14,72 | 22,00 | 40,00 | **18,00** | 1,0 | **18,00** |
| C – Machines agricoles | 4,00 × 9,50 = 38,00 | 0,80 kg × 4,00 = 3,20 | 34,80 | 49,20 | 84,00 | 150,00 | **66,00** | 6,0 | **11,00** |
| D – Tableaux de commande | 0,60 × 9,50 = 5,70 | 0,15 kg × 4,00 = 0,60 | 5,10 | 44,90 | 50,00 | 90,00 | **40,00** | 2,5 | **16,00** |

Valeur nette de reprise : 4,40 − 0,40 = 4,00 € le kg de chutes.

*Programme optimal du semestre (100 800 minutes).*

| Rang | Famille | Faisceaux servis | Minutes utilisées | Minutes restantes | Marge (€) |
|---:|---|---:|---:|---:|---:|
| 1 | B (18 €/min) | 36 000 (toutes les commandes) | 36 000 | 64 800 | 648 000 |
| 2 | D (16 €/min) | 6 000 (toutes) | 15 000 | 49 800 | 240 000 |
| 3 | A (14 €/min) | 24 000 (toutes) | 36 000 | 13 800 | 504 000 |
| 4 | C (11 €/min) | 13 800 / 6 = **2 300** sur 3 700 | 13 800 | 0 | 151 800 |
| | **Total** | | **100 800** | | **1 543 800** |

Chiffre d'affaires du programme : 3 477 000 €. 1 400 faisceaux C (37,84 % des commandes de C) ne sont pas servis.

*Programme de M. VERLIÈQUE (classement par marge par faisceau : C, D, A, B).*

| Famille | Faisceaux servis | Minutes | Marge (€) |
|---|---:|---:|---:|
| C | 3 700 | 22 200 | 244 200 |
| D | 6 000 | 15 000 | 240 000 |
| A | 24 000 | 36 000 | 504 000 |
| B | 100 800 − 73 200 = **27 600** sur 36 000 | 27 600 | 496 800 |
| **Total** | | **100 800** | **1 485 000** |

Manque à gagner : 1 543 800 − 1 485 000 = **58 800 €**. Lecture : les deux programmes servent entièrement A et D ; ils diffèrent par les 8 400 minutes données à 1 400 faisceaux C (11 € la minute) au lieu de 8 400 faisceaux B (18 € la minute) : 8 400 × 7 = 58 800 €. Le classement par marge unitaire place la famille C, la plus gourmande en temps de banc, en tête.

*Seconde équipe de test le samedi.*

| Élément | 24 samedis proposés | 20 samedis |
|---|---:|---:|
| Minutes ouvertes (× 420) | 10 080 | 8 400 |
| Minutes utiles (commandes non servies : 1 400 faisceaux C × 6) | 8 400 | 8 400 |
| Marge supplémentaire (1 400 × 66 = 8 400 × 11) | 92 400 | 92 400 |
| Coût des samedis (× 3 150) | 75 600 | 63 000 |
| **Intérêt de la seconde équipe** | **16 800** | **29 400** |
| Coût par minute utile | 9,00 € | 7,50 € |

La **valeur d'une minute de banc supplémentaire** est la marge par minute de la famille servie en partie, C : **11 €**. C'est le prix maximal qu'il vaut la peine de payer pour une minute de test en plus, tant que des faisceaux C restent à servir ; au-delà de 8 400 minutes, toutes les commandes sont servies et la minute ne vaut plus rien. Une équipe qui coûte 7,50 € par minute ouverte est donc intéressante, mais seulement pour les minutes employées : 8 400 / 420 = **20 samedis** suffisent. Les 1 400 faisceaux C demandent 2 240 heures de main-d'œuvre en semaine, qui restent disponibles (39 520 heures au total pour 42 000). Avec 20 samedis, toutes les commandes du semestre sont servies : la marge sur coûts variables atteint 1 636 200 €, et 1 573 200 € après le coût des samedis.

**Réponse attendue**

*Concepts.* Un **sous-produit** est une production secondaire, non recherchée, qui naît du processus et a une valeur de marché ; sa valeur nette (prix de reprise − frais de tri et de transport) est déduite du coût de la matière (annexe 3.3). Sous une **contrainte unique**, le programme qui maximise la marge sert les produits dans l'ordre décroissant de leur **marge par unité de ressource rare**. La **valeur marginale** de la ressource est la marge par unité de la dernière famille servie en partie : elle borne le coût acceptable d'une capacité supplémentaire, dans la limite de la demande non servie.

*Application.* Déduire les chutes ramène le coût du cuivre de 11,40 € à 10,44 € pour un faisceau de fours et de 38,00 € à 34,80 € pour un faisceau de machines agricoles. La famille C a la plus forte marge par faisceau (66 €), mais la plus faible par minute de banc (11 €), parce qu'un faisceau long occupe le banc six minutes ; la famille B, la moins bien classée par M. VERLIÈQUE, rapporte le plus par minute (18 €). Servir B, D, A puis C donne **1 543 800 €**, soit 58 800 € de plus que le programme du responsable du site. Une seconde équipe sur les 24 samedis rapporterait 16 800 € ; ouvrir seulement les 20 samedis nécessaires rapporte **29 400 €**, parce que les quatre derniers samedis n'auraient aucun faisceau à tester.

**Conclusion** : retenir le programme B, D, A, puis 2 300 faisceaux C, et ouvrir 20 samedis, qui permettent de servir aussi les 1 400 faisceaux C restants : la marge du semestre, coût des samedis déduit, atteint 1 573 200 €.

**Réponses tolérées**

- Seconde équipe raisonnée par samedi (420 × (11 − 7,50) = 1 470 € par samedi plein, × 20 = 29 400 €), ou à partir du programme de M. VERLIÈQUE, si la base de comparaison est dite : avec 20 samedis, toutes les commandes sont servies et l'ordre de service n'importe plus ; l'intérêt des samedis est de 29 400 € par rapport au programme optimal, et de 1 573 200 − 1 485 000 = 88 200 € par rapport au programme du responsable du site.
- Intérêt des 24 samedis calculé seul (16 800 €), si le candidat conclut qu'il est positif et relève que quatre samedis sont inutiles ; les 29 400 € sont alors attendus pour la note maximale de l'item.
- Mention que la décision engage les volontaires et suppose des commandes fermes de C, ou qu'elle protège les deux clients du matériel agricole (annexe 3.2).

**Erreurs fréquentes**

- `JUR-V02` — Programme établi par marge unitaire (C en premier) : 1 485 000 € au lieu de 1 543 800 €.
- `JUR-P02` — Valeur des chutes mal appliquée : prix de reprise brut de 4,40 € (A : 10,34 € au lieu de 10,44 €), chutes ajoutées au coût, ou part des chutes appliquée au prix du cuivre (9,50 €) au lieu de la valeur de reprise.
- `JUR-T10` — Valeur de la minute appliquée aux 10 080 minutes ouvertes (10 080 × 11 − 75 600 = 35 280 €), ou seconde équipe jugée au coût complet : avec 48 € de charges réparties par faisceau C, le résultat paraît négatif (− 37 800 € pour 20 samedis) et l'on renoncerait à 29 400 € de marge.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.1 (l. 776-778 : sous-produits et déchets dans le calcul des coûts ; l. 782-783 : goulots d'étranglement) ; guide p. 119-120 | chutes en sous-produit, facteur rare | [V] | F04 § 0, § 4.1, § 5 |
| Sous-produit évalué à sa valeur nette, déduite du coût (règle donnée par l'énoncé) | coût net du cuivre | [V] LISEZMOI ; [S] | F04 § 1, § 4.1 |
| Sujet 2024 Q 2.2 et rapport du jury 2024 p. 26 (facteur rare non reconnu) ; valeur marginale d'une capacité | programme optimal, seconde équipe | [V] ; [S] | F04 § 5, § 10 |

---

### 3.3 Le bilan carbone de 2026 de l'atelier de câblage (2 pts)

**Compétences visées :**
- `3.2.a` — Sélectionner les données nécessaires au reporting en fonction du périmètre défini
- `3.2.b` — Élaborer une matrice de double matérialité et un bilan carbone (ici, le bilan carbone)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | **Sélection justifiée** : données 1, 3, 6, 7, 9, 10 et 11 retenues ; 2 (bureaux du siège), 4 et 8 (site de Cleurvanne), 5 (espaces verts) et 12 (déplacements professionnels des commerciaux du siège) écartées, parce qu'elles ne relèvent pas de l'atelier ou des catégories retenues ; chutes non déduites du cuivre acheté ; **classement** : scope 1 gaz de l'atelier ; scope 2 électricité ; scope 3 cuivre, plastiques et composants, transport des marchandises, trajets en voiture, transport adapté (assuré par un transporteur, donc indirect) | 0,5 |
| 3.3-02 | **Émissions par poste** : gaz 150 t, électricité 50 t, cuivre 600 t, plastiques et composants 180 t, transport 140 t, voitures 110 t, transport adapté 20 t ; **total 1 250 t CO2e** ; **scopes** 150 / 50 / 1 050 t | 0,5 |
| 3.3-03 | **Parts** : cuivre 48 %, plastiques et composants 14,40 %, gaz 12 %, transport 11,20 %, voitures 8,80 %, électricité 4 %, transport adapté 1,60 % ; scopes 12 % / 4 % / 84 % ; lecture : les achats de matières font 62,40 % du bilan, un bilan limité aux scopes 1 et 2 en manquerait 84 % | 0,5 |
| 3.3-04 | **Émissions évitées** : cuivre incorporé 150 − 24 = 126 t ; cuivre à acheter 126 / 0,90 = 140 t ; **10 t de cuivre et 40 t CO2e évitées** (3,20 % du total, 6,67 % du poste cuivre) ; **incertitude 258 t, soit 20,64 %** (intervalle 992 à 1 508 t) ; la hiérarchie **résiste** pour le cuivre (au moins 480 t, contre 234 t au plus pour le deuxième poste), non pour les postes de 110 à 180 t, dont les intervalles se recouvrent | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : un **bilan carbone simplifié par poste**, sur le périmètre fixé par la direction, classé par scope, avec la part de chaque poste et une incertitude calculée selon la règle de l'annexe. Il convient parce que la direction veut savoir d'où viennent les émissions de l'atelier pour hiérarchiser ses actions : un bilan par poste, relié aux données d'activité, montre où agir.
- Alternatives acceptées : un classement par catégories d'émissions (directes, indirectes liées à l'énergie, transport, produits achetés, déplacements), si les catégories sont définies et si le total est le même ; la présentation des postes par ordre décroissant, à la manière d'un diagramme de Pareto. Non accepté : inclure des données hors du périmètre, déduire les chutes du cuivre acheté, ou ranger le transport adapté en scope 1.

**Conventions rappelées** (annexe 3.4)

Émissions (t CO2e) = quantité × facteur / 1 000 ; chutes non déduites ; incertitude du total = somme des incertitudes des postes ; cuivre à acheter = cuivre incorporé / (1 − part des chutes).

**Calculs détaillés**

*Sélection des données.*

| N° | Donnée | Décision | Justification |
|---|---|---|---|
| 1 | Gaz de la chaudière du bâtiment de câblage | retenue, scope 1 | combustion dans une installation de l'atelier |
| 2 | Gaz de la chaudière des bureaux du siège | écartée | bâtiment du siège, hors atelier (compteur distinct) |
| 3 | Électricité de l'atelier | retenue, scope 2 | électricité achetée pour l'atelier |
| 4 | Électricité de Cleurvanne | écartée | autre site |
| 5 | Gazole des espaces verts | écartée | autre activité (dépôt de Remiécourt-sur-Moselotte, mais hors atelier) |
| 6 | Fil de cuivre acheté par l'atelier | retenue, scope 3 | matière achetée ; les 24 t de chutes restent comptées |
| 7 | Plastiques et composants achetés par l'atelier | retenue, scope 3 | matières achetées |
| 8 | Coffrets, films et étiquettes de Cleurvanne | écartée | autre site |
| 9 | Transport des approvisionnements et des livraisons de l'atelier | retenue, scope 3 | transport des marchandises confié à des tiers |
| 10 | Trajets domicile-travail en voiture des salariés de l'atelier | retenue, scope 3 | déplacements des 104 salariés |
| 11 | Transport adapté des salariés de l'atelier | retenue, scope 3 | minibus d'un transporteur : émissions indirectes |
| 12 | Déplacements professionnels des commerciaux du siège | écartée | salariés du siège ; déplacements professionnels hors des catégories retenues |

*Bilan carbone de 2026 de l'atelier.*

| Poste | Scope | Calcul | t CO2e | Part | Incertitude (t) |
|---|---|---|---:|---:|---:|
| Fil de cuivre | 3 | 150 × 4 000 / 1 000 | **600** | 48,00 % | ± 20 % → 120,0 |
| Plastiques et composants | 3 | 60 × 3 000 / 1 000 | 180 | 14,40 % | ± 30 % → 54,0 |
| Gaz naturel de l'atelier | 1 | 750 000 × 0,20 / 1 000 | 150 | 12,00 % | ± 5 % → 7,5 |
| Transport des marchandises | 3 | 1 400 000 × 0,10 / 1 000 | 140 | 11,20 % | ± 20 % → 28,0 |
| Trajets domicile-travail en voiture | 3 | 550 000 × 0,20 / 1 000 | 110 | 8,80 % | ± 40 % → 44,0 |
| Électricité de l'atelier | 2 | 1 000 000 × 0,05 / 1 000 | 50 | 4,00 % | ± 5 % → 2,5 |
| Transport adapté | 3 | 80 000 × 0,25 / 1 000 | 20 | 1,60 % | ± 10 % → 2,0 |
| **Total** | | | **1 250** | **100 %** | **258,0 (20,64 %)** |

Par scope : scope 1 **150 t (12 %)** ; scope 2 **50 t (4 %)** ; scope 3 **1 050 t (84 %)**. Achats de matières : 780 t (62,40 %) ; trajets entre le domicile et le travail : 130 t (10,40 %). Intervalle du total : 1 250 ± 258, soit **992 à 1 508 t CO2e**.

*Émissions évitées par la baisse de la part des chutes.* Part des chutes en 2026 : 24 / 150 = 16 %. Cuivre incorporé : 150 − 24 = 126 t. Avec 10 % de chutes : cuivre à acheter = 126 / (1 − 0,10) = 140 t, dont 14 t de chutes. Cuivre économisé : **10 t** ; émissions évitées : 10 × 4 000 / 1 000 = **40 t CO2e**, soit 3,20 % du total et 6,67 % du poste cuivre ; le bilan passerait à 1 210 t.

*Robustesse de la hiérarchie.* Le cuivre vaut au moins 600 − 120 = 480 t ; le deuxième poste vaut au plus 180 + 54 = 234 t : le cuivre reste le premier poste dans tout l'intervalle. Les postes suivants (plastiques 126 à 234 t, gaz 142,5 à 157,5 t, transport 112 à 168 t, voitures 66 à 154 t) ont des intervalles qui se recouvrent : leur ordre est incertain. Les 40 t évitées sont inférieures à l'incertitude du poste cuivre (120 t), mais elles reposent sur une baisse mesurée du tonnage acheté, avec le même facteur d'émission : la réduction est réelle même si le niveau absolu du poste est incertain.

**Réponse attendue**

*Concepts.* Un **bilan carbone** recense les émissions de gaz à effet de serre d'une organisation sur un **périmètre** défini (entités, sites, année, catégories d'émissions), en multipliant chaque **donnée d'activité** (kWh, tonnes, tonnes-kilomètres, kilomètres) par un **facteur d'émission**, exprimé en équivalent CO2. Les émissions se classent en trois **scopes** : émissions directes (scope 1), indirectes liées à l'électricité achetée (scope 2), autres émissions indirectes de la chaîne de valeur (scope 3). L'**incertitude** rappelle que les facteurs sont des moyennes et que certaines données sont estimées.

*Application.* La sélection est la première étape : la note de la direction limite le bilan à l'atelier de câblage, alors que les relevés couvrent toute la société. Cinq données sur douze sont écartées : le gaz du siège, l'électricité et les achats de Cleurvanne, le gazole des espaces verts, situé pourtant sur le même site de Remiécourt-sur-Moselotte, et les déplacements professionnels des commerciaux. Le transport adapté, assuré par un transporteur pour le compte de la société, est une émission indirecte (scope 3), comme les trajets en voiture. Le bilan de l'atelier atteint **1 250 t CO2e**, dont **84 % en scope 3**. Le **cuivre** pèse à lui seul **48 %**, et les achats de matières 62,40 % : l'empreinte de l'atelier se joue d'abord chez ses fournisseurs de cuivre et de composants, puis dans le chauffage du bâtiment et le transport. L'électricité, que l'on cite souvent en premier, ne pèse que 4 %. Ramener la part des chutes de 16 % à 10 % évite 10 t de cuivre et **40 t CO2e**. Le total est connu à ± 20,64 % près, mais la place du cuivre ne fait aucun doute.

**Conclusion** : l'atelier émet 1 250 t CO2e (± 258 t), dont 84 % dans sa chaîne de valeur ; le cuivre est le premier levier, et la réduction des chutes agit à la fois sur ses émissions et sur son coût.

**Réponses tolérées**

- Incertitude calculée en plus selon une agrégation quadratique, si le candidat donne d'abord le résultat de la règle de l'annexe (258 t) et justifie l'écart.
- Postes regroupés (achats de matières 780 t ; trajets entre le domicile et le travail 130 t), si les parts sont justes.
- Donnée 5 discutée (dépôt situé sur le même site), si elle est finalement écartée parce qu'elle relève des espaces verts et non de l'atelier.

**Erreurs fréquentes**

- `JUR-T02` — Bilan établi sur toutes les données de l'annexe (1 779 t), sans tenir compte du périmètre fixé par la direction.
- `JUR-P02` — Formule mal appliquée : facteur en kg par tonne multiplié sans diviser par 1 000 (600 000 t de cuivre), ou chutes reprises déduites du cuivre (126 t × 4 = 504 t).
- `JUR-T10` — Scopes confondus : électricité en scope 1, transport adapté en scope 1, ou bilan limité aux scopes 1 et 2 ; incertitude ignorée.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 3.2 (l. 880-881 : « sélectionner les données nécessaires au reporting en fonction du périmètre défini », « élaborer […] un bilan carbone ») ; guide p. 126 | sélection des données, bilan carbone | [V] | F11 § 0 |
| GHG Protocol, *Corporate Accounting and Reporting Standard*, édition révisée (2004), chap. 4 : scopes 1, 2 et 3 | classement des postes | [V] | F11 § 3.1 |
| Calcul par poste (donnée d'activité × facteur fourni), incertitude, lecture des postes dominants | bilan et robustesse | [S] | F11 § 1, § 3.4, § 6 |

---

### 3.4 Note au responsable du site et au directeur administratif et financier (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.1.e` — Élaborer des préconisations en matière de gestion des processus de production
- `3.2.b` — Élaborer une matrice de double matérialité et un bilan carbone (plan de réduction tiré du bilan)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | **Programme et seconde équipe** : programme B, D, A puis C ; 58 800 € de marge de plus que le classement par faisceau ; 20 samedis (et non 24), 29 400 € de plus, toutes les commandes servies, dont celles des deux clients du matériel agricole, qui menacent de partir ; valeur de 11 € par minute de banc comme plafond de tout moyen supplémentaire de test | 0,5 |
| 3.4-02 | **Actions et plan de réduction** : actions sur le processus (chutes : regroupement des petites séries, réglages de coupe, contrôle du sertissage, suivi mensuel de la part des chutes par famille ; test : banc jamais arrêté, relève pendant les pauses, contrôle avant le banc pour éviter les nouveaux tests, changements de gabarit réduits) ; plan de réduction **hiérarchisé par poste** (cuivre, plastiques et composants, chauffage, transport, trajets, électricité en dernier) ; **lien chiffré du cuivre** : 10 t de cuivre en moins, 55 000 € par an d'économie nette et 40 t CO2e évitées | 0,5 |
| 3.4-03 | **Forme** : note structurée, adressée aux deux destinataires, 20 lignes au maximum, qui conclut par des décisions demandées ; pas de recopie des tableaux | 0,5 |

**Calcul à l'appui** (annexes 3.2 et 3.4) : achats de cuivre évités 10 000 kg × 9,50 € = 95 000 € ; reprise perdue (24 000 − 14 000 kg) × 4,00 € = 40 000 € ; **économie nette 55 000 € par an**. Relève pendant les pauses : 20 minutes × 2 postes × 120 jours = jusqu'à 4 800 minutes de banc, soit 8 400 − 4 800 = 3 600 minutes encore à trouver, c'est-à-dire 9 samedis au lieu de 20.

**Réponse attendue** (exemple de note, 20 lignes)

> **À M. VERLIÈQUE et à M. BRÉCHAMONT — Objet : programme du premier semestre, banc de test, cuivre et empreinte carbone de l'atelier**
>
> **1. Programme.** Le banc de test est la seule ressource qui manque : 8 400 minutes au semestre. Le programme doit donc se fonder sur la marge par minute de banc, et non sur le coût de revient, qui répartit des charges fixes. Je recommande de servir les cellules, les tableaux de commande, les fours, puis 2 300 faisceaux de machines agricoles sur 3 700 : 1 543 800 € de marge, 58 800 € de plus que le classement par faisceau.
>
> **2. Seconde équipe.** Une minute de banc en plus vaut 11 €. Je propose d'ouvrir 20 samedis, et non 24 : les quatre derniers n'auraient rien à tester. Gain : 29 400 € ; toutes les commandes sont servies, dont celles des deux clients du matériel agricole, qui menacent de partir en 2028.
>
> **3. Processus.** Faire tourner le banc sans arrêt : relève pendant les pauses (jusqu'à 4 800 minutes : si elle est en place dès le début du semestre, 9 samedis suffisent), contrôle des sertissages avant le banc pour éviter les nouveaux tests, regroupement des séries pour réduire les changements de gabarit. Réduire les chutes : séries regroupées, réglages de coupe, suivi mensuel par famille (25 % pour les tableaux de commande).
>
> **4. Carbone.** L'atelier a émis 1 250 t CO2e en 2026 (± 20,64 %), dont 84 % dans sa chaîne de valeur (scope 3). Priorités : cuivre (48 %), plastiques et composants (14,40 %), chauffage (12 %), transport (11,20 %), trajets (10,40 %, covoiturage et transport adapté mutualisé) ; l'électricité (4 %) vient en dernier.
>
> **5. Le cuivre relie marge et carbone.** Ramener les chutes de 16 % à 10 % évite d'acheter 10 t de cuivre : 55 000 € par an d'économie nette et 40 t CO2e en moins.
>
> **Décisions demandées** : programme proposé, 20 samedis, objectif de 10 % de chutes suivi chaque mois.

**Réponses tolérées**

- Note qui recommande de commencer par la relève pendant les pauses avant d'engager les samedis, si elle chiffre l'effet (jusqu'à 4 800 minutes, 9 samedis encore nécessaires) ou le présente comme une étape à vérifier.
- Plan de réduction qui propose aussi un fil de cuivre à plus forte teneur recyclée ou des achats de composants plus proches, si la hiérarchie reste fondée sur le bilan et si aucun chiffre réel n'est avancé.
- Indicateurs de suivi proposés (part des chutes par famille, minutes de banc perdues, émissions par faisceau), en nombre limité, reliés aux actions.

**Erreurs fréquentes**

- `JUR-T06` — Note de plus de 20 lignes, non structurée, ou sans décision demandée.
- `JUR-T05` — Note qui juxtapose le programme et le bilan carbone sans montrer que le cuivre relie la marge et l'empreinte de l'atelier.
- `JUR-T03` — Plan de réduction qui énumère des actions sans les hiérarchiser selon le poids des postes du bilan.
- `JUR-P02` — Économie limitée aux achats de cuivre évités (95 000 €), sans la reprise perdue sur les 10 t de chutes en moins (40 000 €), ou calculée sur le cuivre du programme du semestre au lieu des tonnages de 2026.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.1 ; guide p. 120 (préconisations : réorganiser un processus, adapter la capacité, réduire une externalité) | actions sur le processus et décision de capacité | [V] | F04 § 0 |
| Bilan carbone et plan de réduction hiérarchisé par poste ; guide p. 126 | plan de réduction | [V] guide ; [S] démarche | F11 § 0, § 3.4 |
