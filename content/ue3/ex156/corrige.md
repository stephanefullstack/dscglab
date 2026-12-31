# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 156 — Dossier 2 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 pilotage stratégique et gestion prévisionnelle (§ 0, compétences 3.1.a à 3.1.f ; § 1, conventions ; § 2, boucle du pilotage et ordre des budgets, ressource rare d'abord ; § 5, écarts sur chiffre d'affaires, volume global et composition), F04 pilotage des processus de production (§ 5, facteur rare et valeur marginale), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (écart sur le chiffre d'affaires de 2028 par marché et au total : prix, quantité, volume global, composition ; budget de la ressource rare de 2029 : marges par carte et par microcontrôleur, classement, engagements fermes, quantités, marge, chiffre d'affaires, valeur marginale, comparaison avec le classement par marge par carte ; microcontrôleurs disponibles, budget des ventes en valeur, budget des achats de composants, budget voté, demande non servie, prix moyens et chiffrage des positions recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Schéma d'analyse de l'écart sur le chiffre d'affaires de 2028 choisi et justifié ; écart total, écarts sur prix, sur quantité, sur volume global et sur composition des ventes, par marché et au total | `3.1.c` Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte | 1,5 |
| 2.2 Interprétation des écarts par marché (clients, concurrence, approvisionnements) ; ce que révèle l'écart sur composition ; leçons sur la construction du budget 2028 | `3.1.d` Interpréter les résultats obtenus | 1 |
| 2.3 Budget de la ressource rare (microcontrôleurs disponibles, engagements fermes, répartition par marge par microcontrôleur), budget des ventes en quantités et en valeur, budget des achats de composants ; écart avec le budget voté et demande non servie | `3.1.b` Élaborer des documents prévisionnels (budgets et états financiers prévisionnels) à partir de prévisions | 2 |
| 2.4 Note à Mme Céline BROUTAVIN (20 lignes au maximum) : boucle du pilotage, enseignements des écarts et du budget reconstruit, positions appréciées, préconisations reliées au deuxième axe du plan | `3.1.a` S'approprier la boucle du pilotage stratégique ; `3.1.e` Élaborer des préconisations ; `3.1.f` Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle | 1,5 |
| **Dossier 2 – Fiabiliser la gestion prévisionnelle : écarts sur le chiffre d'affaires de 2028 et budget 2029 sous la contrainte d'un composant** | | **6** |

---

## DOSSIER 2 – FIABILISER LA GESTION PRÉVISIONNELLE : ÉCARTS SUR LE CHIFFRE D'AFFAIRES DE 2028 ET BUDGET 2029 SOUS LA CONTRAINTE D'UN COMPOSANT (6 points)

### 2.1 Analyser l'écart sur le chiffre d'affaires de 2028 (1,5 pt)

**Compétence visée :**
- `3.1.c` — Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte (écarts sur chiffre d'affaires à plusieurs produits : prix, quantité, volume global, composition)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Schéma choisi et justifié : contrôle budgétaire du **chiffre d'affaires**, seule grandeur dont le budget et le réel sont donnés, décomposé **par marché** parce que les quatre marchés ont des prix très différents (70 € à 240 €) : un écart sur prix, puis un écart sur quantité scindé en **volume global** et **composition des ventes** ; convention de signe rappelée. CA budgété **101 825 k€**, réel **96 000 k€**, **écart total − 5 825 k€, défavorable** (énergie − 2 800 ; ferroviaire + 2 925 ; médical − 4 750 ; machinisme agricole − 1 200) | 0,5 |
| 2.1-02 | **Écart sur prix + 800 k€, favorable** (ferroviaire + 1 800 ; médical − 1 000 ; énergie et agricole 0) ; **écart sur quantité − 6 625 k€, défavorable** (énergie − 2 800 ; ferroviaire + 1 125 ; médical − 3 750 ; agricole − 1 200) ; contrôle : + 800 − 6 625 = − 5 825 | 0,5 |
| 2.1-03 | Quantités réelles à la composition budgétée (478 400 ; 105 800 ; 211 600 ; 124 200) ; **écart sur volume global − 8 146 k€** (= − 80 000 cartes × 101,8250 €), soit − 2 912 ; − 2 070 ; − 2 300 ; − 864 ; **écart sur composition + 1 521 k€, favorable** (énergie + 112 ; ferroviaire **+ 3 195** ; médical **− 1 450** ; agricole − 336) ; contrôle : − 8 146 + 1 521 = − 6 625 ; conclusion : le volume explique tout l'écart défavorable, que le prix et la composition atténuent | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **contrôle budgétaire du chiffre d'affaires**, qui compare le réel au budget et décompose l'écart selon ses causes. Comme ÉLIDRANE vend sur quatre marchés dont les prix moyens vont de 70 € (énergie) à 225 € ou 240 € (ferroviaire), l'écart sur quantité mélange deux phénomènes : l'entreprise a vendu **moins de cartes** au total (volume global) et elle a vendu un **autre assortiment** de cartes (composition des ventes). Le schéma retenu les sépare, marché par marché, comme le demandent les conventions de l'annexe 2.4.
- Alternatives acceptées : volume global et composition calculés au total seulement par les prix moyens (écart sur volume global = (920 000 − 1 000 000) × 101,8250 = − 8 146 k€ ; écart sur composition = (103,4783 − 101,8250) × 920 000 = + 1 521 k€), si la répartition par marché est ensuite donnée ou commentée ; présentation en euros. Un écart sur marge n'est pas exigible : les marges de 2028 ne sont pas fournies.

**Conventions rappelées** (annexe 2.4)

- Écart = réel − budget ; sur un chiffre d'affaires, positif = favorable. Prix : (prix réel − budgété) × quantité réelle ; quantité : (quantité réelle − budgétée) × prix budgété = volume global + composition ; k€ sans décimale, prix moyens à quatre décimales.

**Calculs détaillés**

*Chiffres d'affaires et quantités (k€)*

| Marché | CA budgété | CA réel | Part budgétée des quantités | Quantité réelle à la composition budgétée (920 000 × part) |
|---|---:|---:|---:|---:|
| Énergie | 520 000 × 70 = 36 400 | 480 000 × 70 = 33 600 | 52,00 % | 478 400 |
| Ferroviaire | 115 000 × 225 = 25 875 | 120 000 × 240 = 28 800 | 11,50 % | 105 800 |
| Médical | 230 000 × 125 = 28 750 | 200 000 × 120 = 24 000 | 23,00 % | 211 600 |
| Machinisme agricole | 135 000 × 80 = 10 800 | 120 000 × 80 = 9 600 | 13,50 % | 124 200 |
| **Total** | **101 825** | **96 000** | 100 % | 920 000 |

Prix moyen budgété = 101 825 000 / 1 000 000 = **101,8250 €** ; prix moyen réel = 96 000 000 / 920 000 = 104,3478 €. Taux de réalisation du budget : 96 000 / 101 825 = 94,28 %.

*Décomposition de l'écart (k€ ; F = favorable, D = défavorable)*

| Marché | Écart sur prix | Écart sur quantité | dont volume global | dont composition | Écart total |
|---|---:|---:|---:|---:|---:|
| Énergie | (70 − 70) × 480 000 = 0 | (480 000 − 520 000) × 70 = − 2 800 | (478 400 − 520 000) × 70 = − 2 912 | (480 000 − 478 400) × 70 = + 112 | − 2 800 D |
| Ferroviaire | (240 − 225) × 120 000 = + 1 800 | (120 000 − 115 000) × 225 = + 1 125 | (105 800 − 115 000) × 225 = − 2 070 | (120 000 − 105 800) × 225 = + 3 195 | + 2 925 F |
| Médical | (120 − 125) × 200 000 = − 1 000 | (200 000 − 230 000) × 125 = − 3 750 | (211 600 − 230 000) × 125 = − 2 300 | (200 000 − 211 600) × 125 = − 1 450 | − 4 750 D |
| Machinisme agricole | 0 | (120 000 − 135 000) × 80 = − 1 200 | (124 200 − 135 000) × 80 = − 864 | (120 000 − 124 200) × 80 = − 336 | − 1 200 D |
| **Total** | **+ 800 F** | **− 6 625 D** | **− 8 146 D** | **+ 1 521 F** | **− 5 825 D** |

Contrôles : 800 − 6 625 = − 5 825 = 96 000 − 101 825 ; − 8 146 + 1 521 = − 6 625. L'écart sur volume global de chaque marché est aussi égal à − 8 % (920 000 / 1 000 000 − 1) de son chiffre d'affaires budgété.

**Réponse attendue**

Le contrôle budgétaire compare les réalisations aux prévisions pour en expliquer les écarts et réagir. Sur un chiffre d'affaires vendu sur plusieurs marchés, l'écart se décompose en un effet du prix de vente, mesuré sur les quantités réellement vendues, et un effet des quantités, mesuré aux prix budgétés ; ce dernier sépare l'effet du **nombre total de cartes** (volume global, à la composition budgétée) et celui de leur **répartition entre les marchés** (composition des ventes), qui compte ici parce qu'une carte ferroviaire vaut plus de trois cartes d'énergie.

En l'espèce, le chiffre d'affaires de 2028 est inférieur de **5 825 k€** (5,72 %) au budget. Tout l'écart défavorable vient du **volume** : 80 000 cartes de moins que prévu coûtent **8 146 k€** au prix moyen budgété. Deux effets favorables l'atténuent : les **prix** (+ 800 k€), parce que la hausse ferroviaire (+ 1 800) a plus que compensé la baisse médicale (− 1 000), et la **composition** (+ 1 521 k€), parce que les ventes ont glissé vers le ferroviaire, le marché au prix le plus élevé (+ 3 195), au détriment du médical (− 1 450). Le marché médical est le plus défavorable (− 4 750 k€), le ferroviaire le seul favorable (+ 2 925 k€).

**Conclusion** : l'écart de − 5 825 k€ est un écart de volume (− 8 146 k€) que les prix et la composition des ventes réduisent de 2 321 k€ ; le médical et l'énergie portent l'essentiel de la perte, le ferroviaire progresse.

**Réponses tolérées**
- Écarts au total calculés par les prix moyens (variante ci-dessus), avec un écart sur composition de 1 521 k€ à quelques k€ près si le prix moyen est arrondi.
- Ordre de décomposition inverse (écart sur quantité aux prix réels, écart sur prix aux quantités budgétées), s'il est annoncé comme une hypothèse : prix + 575 k€ (15 × 115 000 − 5 × 230 000), quantité − 6 400 k€ ; la convention de l'annexe 2.4 reste la référence.
- Présentation en euros, en M€ à deux décimales ou en pourcentage du budget en complément.

**Erreurs fréquentes**
- `JUR-P03` — Décomposition mal maîtrisée : écart sur prix calculé sur les quantités budgétées, ou écart sur quantité aux prix réels, sans le dire ; somme des sous-écarts différente de l'écart total.
- `JUR-T07` — Calculer un seul écart sur quantité, sans séparer volume global et composition, alors que les prix des marchés sont très contrastés ; ou ne pas justifier le schéma.
- `JUR-P02` — Prendre la part du marché dans le chiffre d'affaires budgété (35,75 % pour l'énergie) au lieu de sa part dans les **quantités** budgétées (52 %) pour la quantité réelle à la composition budgétée.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 3.1 (l. 874 : « contrôle budgétaire : calculs et analyse d'écarts » ; l. 869-870 : techniques d'écarts « au profit de situations complexes ») ; guide p. 125 | schéma d'écart adapté | [V] | F10 § 0, § 5 |
| Écarts sur prix, quantité, volume global et composition (convention écrite dans l'annexe) ; présentation par produit de l'annexe 4 du sujet 2024 | décomposition | [V] LISEZMOI ; [S] sujet 2024 | F10 § 1, § 5 |

---

### 2.2 Interpréter les écarts de 2028 (1 pt)

**Compétence visée :**
- `3.1.d` — Interpréter les résultats obtenus (interpréter et non décrire les écarts, en les reliant au micro-environnement et au macro-environnement)

**Barème (1 pt)** — grille de notation d'une réponse rédigée

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Interprétation par marché reliée aux faits de l'annexe 2.2 et qualifiée (subi ou provoqué, durable ou ponctuel, pilotable ou non) : **énergie** − 2 800 k€ = pénurie de microcontrôleurs (25 000 cartes, **− 1 750 k€**, contrainte d'approvisionnement aggravée par un choix d'allocation interne) + commandes reportées (15 000 cartes, **− 1 050 k€**, simple décalage qui revient dans la demande de 2029) ; **ferroviaire** + 2 925 k€ = pouvoir de prix (+ 1 800 : clients qui acceptent la hausse, essais de qualification, délais) et relocalisation d'une série (+ 1 125) ; **médical** − 4 750 k€ = concurrence d'un assembleur à bas coûts (perte de 30 000 cartes, − 3 750) et concession de prix pour retenir les autres clients (− 1 000) ; **machinisme agricole** − 1 200 k€ = recul conjoncturel du marché, subi | 0,5 |
| 2.2-02 | Ce que révèle la composition (+ 1 521 k€) : glissement vers le **ferroviaire** (+ 3 195), marché exigeant où la qualité, la proximité et les qualifications protègent ÉLIDRANE des assembleurs à bas coûts, et recul du **médical** (− 1 450), où la concurrence par les prix mord ; composition en partie **subie** (pénurie, client perdu, recul agricole) et non voulue : le propos du directeur commercial (« nous avons gagné en valeur ») est à nuancer (80 000 cartes perdues, prix moyen réel 104,35 € contre 101,83 €) ; leçon sur le budget : l'écart sur volume global (− 8 146 k€) montre un budget construit sur les seules prévisions des clients, sans rapprochement avec les composants disponibles ni révision en cours d'année | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une **lecture des écarts par cause**, qui rattache chaque écart à un fait de l'annexe 2.2 et le qualifie : origine externe (marché, concurrence, fournisseur) ou interne (choix de prix, d'allocation des composants, méthode budgétaire), caractère durable ou ponctuel, possibilité d'agir. Le guide demande d'« interpréter » et non de décrire les écarts, en les reliant à l'environnement.
- Alternatives acceptées : lecture par les forces concurrentielles (pouvoir de négociation des clients, menace des concurrents à bas coûts, pouvoir du distributeur de composants), si elle débouche sur la stratégie ; tableau qui classe les écarts (subis ou pilotables) avec commentaire.

**Calculs détaillés**

Énergie : 25 000 cartes non livrées faute de microcontrôleurs × 70 € = **− 1 750 k€** ; 15 000 cartes reportées × 70 € = **− 1 050 k€** ; total − 2 800 k€ (aucun écart sur prix). Ferroviaire : + 15 € × 120 000 = + 1 800 k€ ; + 5 000 cartes × 225 € = + 1 125 k€. Médical : − 30 000 cartes × 125 € = − 3 750 k€ ; − 5 € × 200 000 = − 1 000 k€. Prix moyen réel 104,3478 € contre 101,8250 € budgété.

**Réponse attendue**

*Énergie : un écart d'approvisionnement plus que de marché.* Plus de 60 % de l'écart (− 1 750 k€ sur − 2 800 k€) viennent de la pénurie de microcontrôleurs, que l'entreprise a subie mais dont elle a choisi la répartition : elle a protégé les clients à qui elle avait promis des quantités. Le reste (− 1 050 k€) est un report : la demande n'est pas perdue, elle se retrouve dans la demande de 2029 (540 000 cartes). Le marché de l'énergie n'a donc pas reculé ; c'est la capacité d'ÉLIDRANE à le servir qui a manqué.

*Ferroviaire : un pouvoir de négociation.* Les clients ont accepté 15 € de plus par carte sans réduire leurs commandes et l'un d'eux a même rapatrié une série : ils paient la qualité, les essais de qualification et la proximité, et changer d'assembleur leur coûterait cher. C'est le marché où ÉLIDRANE détient un avantage concurrentiel.

*Médical : la menace des assembleurs à bas coûts.* La perte d'un client (− 3 750 k€) et la baisse consentie aux autres (− 1 000 k€) montrent que, sur des séries plus standard, les clients comparent les prix et que l'écart de coût avec l'Europe de l'Est pèse. La baisse de prix a été échangée contre des engagements fermes pour 2029 : elle protège le volume au prix de la marge.

*Machinisme agricole : un écart conjoncturel subi* (− 1 200 k€), sur lequel l'entreprise n'a pas de prise à court terme.

*Ce que révèle la composition.* L'écart sur composition favorable (+ 1 521 k€) traduit un **glissement vers le ferroviaire**, marché exigeant, à prix élevé, où ÉLIDRANE est protégée par sa qualité et sa proximité, et un recul du médical, exposé à la concurrence par les prix. C'est cohérent avec une stratégie de spécialisation sur des clients exigeants, peu sensibles au prix, plutôt qu'une concurrence frontale sur les coûts. Mais cette composition est en grande partie **subie** (pénurie, client perdu, recul agricole) : le directeur commercial a raison de dire que le prix moyen progresse (104,35 € contre 101,83 €), pas que l'entreprise a « gagné en valeur » volontairement. Elle a perdu 80 000 cartes.

*Ce qu'enseignent les écarts sur le budget.* L'écart principal est un écart de volume global (− 8 146 k€) : le budget reprenait les prévisions des clients sans les confronter aux composants disponibles ni à la concurrence, et n'a pas été révisé quand la pénurie est apparue au second semestre. Il était un objectif commercial, pas une prévision.

**Conclusion** : les écarts de 2028 désignent deux faiblesses à traiter (dépendance à un composant, vulnérabilité du médical face aux prix bas) et une force à exploiter (pouvoir de prix sur le ferroviaire) ; ils montrent qu'un budget qui ignore la contrainte d'approvisionnement n'est pas fiable.

**Réponses tolérées**
- Lecture qui considère la pénurie comme entièrement subie, si le choix d'allocation au profit du ferroviaire et du médical est cité.
- Qualification de la composition comme un choix stratégique, si le candidat montre qu'il faudrait le confirmer (le budget 2029 le dira).

**Erreurs fréquentes**
- `JUR-T03` — Paraphraser le tableau (« l'écart sur prix est favorable de 800 k€ ») sans expliquer pourquoi ni ce qu'il faut en faire.
- `JUR-G02` — Ne pas relier les écarts au marché et à la concurrence (assembleurs à bas coûts, clients ferroviaires qui relocalisent, distributeur qui rationne).
- `JUR-T02` — Lire une composition favorable comme une réussite sans voir qu'elle cache une perte de 80 000 cartes et un client perdu.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide p. 125 (« non pas décrire, ni commenter, mais interpréter ») ; programme UE 3, partie 3.1 (l. 875) | interprétation des écarts | [V] | F10 § 0 |
| Sujet 2024, question 2.1 (écarts fournis à interpréter au regard de l'environnement) | lien écarts – environnement | [S] | F10 § 0, § 5 |

---

### 2.3 Construire le budget 2029 à partir de la ressource rare (2 pts)

**Compétence visée :**
- `3.1.b` — Élaborer des documents prévisionnels à partir de prévisions (budgets opérationnels dans le bon ordre : en cas de pénurie, commencer par le budget de la ressource rare)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Méthode justifiée : en cas de pénurie, le **budget de la ressource rare** est établi en premier, car c'est lui qui fixe le niveau d'activité ; microcontrôleurs disponibles = 1 240 000 + 80 000 − 100 000 = **1 220 000** ; besoin pour toute la demande = 540 000 + 260 000 + 630 000 = **1 430 000** ; **pénurie 210 000** (14,69 % du besoin) ; engagements fermes = 300 000 + 200 000 + 450 000 = **950 000** microcontrôleurs ; reste **270 000** | 0,5 |
| 2.3-02 | Répartition par **marge sur coût des composants par microcontrôleur** (et non par carte) : énergie 30 / 1 = **30 €**, ferroviaire 90 / 2 = **45 €**, médical 60 / 3 = **20 €** ; cartes agricoles sans microcontrôleur servies en entier ; ordre ferroviaire, énergie, médical ; ferroviaire + 30 000 cartes (60 000 microcontrôleurs), énergie + 210 000 cartes (210 000), médical aucune carte au-delà de ses engagements ; budget des ventes en quantités : **510 000 ; 130 000 ; 150 000 ; 120 000**, soit **910 000 cartes** ; budget des microcontrôleurs : 80 000 + 1 240 000 − 1 220 000 = 100 000 (la comparaison avec un classement par marge par carte, 37 800 k€, est valorisée comme justification, sans être exigée) | 0,5 |
| 2.3-03 | Budget des ventes en valeur : **35 700 ; 31 200 ; 18 000 ; 9 600**, soit **94 500 k€** ; marge sur coût des composants **39 600 k€** ; budget des achats de composants : microcontrôleurs 1 240 000 × 8 € = **9 920 k€** + autres composants **45 140 k€** (16 320 ; 17 420 ; 5 400 ; 6 000) = **55 060 k€** (ou 54 900 k€ de composants consommés + 160 k€ de stock supplémentaire) | 0,5 |
| 2.3-04 | Écart avec le budget voté : CA 103 800 k€ → **− 9 300 k€** (− 8,96 %) ; marge 44 100 k€ → **− 4 500 k€** ; achats 59 860 k€ → **− 4 800 k€** (le budget voté supposait 1 450 000 microcontrôleurs achetés, 210 000 de plus que la quantité garantie) ; **demande non servie : 90 000 cartes** (énergie 30 000, médical 60 000 ; 9 300 k€ de chiffre d'affaires), taux de service 91 % ; commentaire : budget tenable, mais inférieur au réel de 2028 (910 000 cartes contre 920 000, 94 500 k€ contre 96 000 k€), et médical rationné | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **budget de la ressource rare**, construit avant le budget des ventes parce que les microcontrôleurs de la famille M, et non la demande des clients, limitent l'activité de 2029. Les microcontrôleurs sont répartis selon la méthode du **facteur rare** : après les engagements fermes, la priorité va au marché qui rapporte la plus grande marge sur coût des composants **par microcontrôleur consommé**, puisque c'est le microcontrôleur qui manque, et non la carte. La marge sur coût des composants est la marge pertinente : les autres charges ne varient pas avec la répartition (annexe 2.3). Le budget des ventes, puis celui des achats, en découlent.
- Alternatives acceptées : allocation présentée sous forme de tableau unique (besoin, priorité, quantités, microcontrôleurs) ; budget des achats limité aux microcontrôleurs si les autres composants sont mentionnés ; programme en quantités de microcontrôleurs puis converti en cartes.

**Conventions rappelées** (annexes 2.3 et 2.4)

- Microcontrôleurs disponibles = livraisons garanties + stock au 1er janvier − stock visé au 31 décembre ; engagements fermes servis d'abord ; reste réparti pour maximiser la marge, dans la limite de la demande ; production = ventes ; autres composants sans stock ; achats = coût des composants des cartes produites + variation du stock de microcontrôleurs × 8 €.

**Calculs détaillés**

*Budget de la ressource rare (microcontrôleurs de la famille M)*

| Marché | Demande (cartes) | Microcontrôleurs par carte | Besoin (demande) | Marge par carte (€) | Marge par microcontrôleur (€) | Rang | Engagements fermes (cartes) | Microcontrôleurs des engagements |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Énergie | 540 000 | 1 | 540 000 | 70 − 40 = 30 | 30 | 2 | 300 000 | 300 000 |
| Ferroviaire | 130 000 | 2 | 260 000 | 240 − 150 = 90 | 45 | 1 | 100 000 | 200 000 |
| Médical | 210 000 | 3 | 630 000 | 120 − 60 = 60 | 20 | 3 | 150 000 | 450 000 |
| Machinisme agricole | 120 000 | 0 | 0 | 80 − 50 = 30 | sans objet | servie en entier | — | 0 |
| **Total** | 1 000 000 | | **1 430 000** | | | | | **950 000** |

Disponibles : 1 240 000 + 80 000 − 100 000 = **1 220 000** ; pénurie : 1 430 000 − 1 220 000 = **210 000** (14,69 % du besoin ; couverture 85,31 %). Après les engagements : 1 220 000 − 950 000 = **270 000**. La marge retenue ne déduit que le coût des composants (hypothèse de l'annexe 2.3 : les autres charges ne varient pas avec la répartition) ; une marge sur l'ensemble des coûts variables, si elle était retenue ailleurs dans le sujet, serait plus faible, sans rien changer pour les cartes agricoles, hors contrainte.

Répartition du reste : (1) ferroviaire, demande restante 30 000 cartes × 2 = 60 000 microcontrôleurs → reste 210 000 ; (2) énergie, demande restante 240 000 cartes, 210 000 microcontrôleurs seulement → **+ 210 000 cartes** → reste 0 ; (3) médical : rien au-delà de 150 000 cartes. Contrôle : 510 000 + 260 000 + 450 000 = 1 220 000 consommés ; stock : 80 000 + 1 240 000 − 1 220 000 = **100 000** au 31 décembre.

*Budget des ventes et budget des achats de composants 2029 (k€)*

| Marché | Ventes (cartes) | Chiffre d'affaires | Marge sur coût des composants | Composants consommés | dont microcontrôleurs (8 €) | Autres composants achetés |
|---|---:|---:|---:|---:|---:|---:|
| Énergie | 510 000 | 35 700 | 15 300 | 20 400 | 4 080 | 16 320 |
| Ferroviaire | 130 000 | 31 200 | 11 700 | 19 500 | 2 080 | 17 420 |
| Médical | 150 000 | 18 000 | 9 000 | 9 000 | 3 600 | 5 400 |
| Machinisme agricole | 120 000 | 9 600 | 3 600 | 6 000 | 0 | 6 000 |
| **Total** | **910 000** | **94 500** | **39 600** | **54 900** | 9 760 | **45 140** |

Achats de microcontrôleurs : 1 240 000 × 8 € = **9 920 k€** (9 760 consommés + 20 000 × 8 € = 160 k€ de stock supplémentaire). Achats de composants : 9 920 + 45 140 = **55 060 k€** = 54 900 + 160.

*Comparaison avec le budget voté en décembre 2028 (k€)*

| Grandeur | Budget voté (toute la demande) | Budget reconstruit | Écart |
|---|---:|---:|---:|
| Cartes | 1 000 000 | 910 000 | − 90 000 |
| Chiffre d'affaires | 37 800 + 31 200 + 25 200 + 9 600 = 103 800 | 94 500 | **− 9 300** (− 8,96 %) |
| Marge sur coût des composants | 16 200 + 11 700 + 12 600 + 3 600 = 44 100 | 39 600 | **− 4 500** |
| Achats de composants | 59 700 + 160 = 59 860 | 55 060 | **− 4 800** |
| Microcontrôleurs à acheter | 1 430 000 + 20 000 = 1 450 000 | 1 240 000 | − 210 000 |

Demande non servie : énergie 30 000 cartes (2 100 k€), médical 60 000 cartes (7 200 k€), soit **90 000 cartes et 9 300 k€** de chiffre d'affaires, 4 500 k€ de marge (30 000 × 30 + 60 000 × 60). Taux de service : 910 000 / 1 000 000 = 91 %.

Classement par marge par carte (erreur type) : ferroviaire (90), médical (60), énergie (30) : médical servi en entier (+ 60 000 cartes, 180 000 microcontrôleurs), énergie limitée à 330 000 cartes ; marge **37 800 k€**, soit **1 800 k€ de moins** (180 000 microcontrôleurs × (30 − 20) €).

**Réponse attendue**

Quand une ressource manque, le budget ne peut pas partir de la demande : il part de la ressource rare, qui fixe le niveau d'activité, puis en déduit les ventes, la production et les achats. En 2029, ÉLIDRANE disposera de 1 220 000 microcontrôleurs pour en consommer, si toute la demande était servie, 1 430 000 : il en manque 210 000, près de 15 %. La contrainte ne touche pas les cartes agricoles, qui n'en utilisent pas.

Une fois les engagements fermes servis (950 000 microcontrôleurs), les 270 000 restants vont là où un microcontrôleur rapporte le plus : le **ferroviaire** (45 € par microcontrôleur), puis l'**énergie** (30 €). Le **médical**, qui consomme trois microcontrôleurs par carte, ne rapporte que 20 € par microcontrôleur malgré sa marge de 60 € par carte : il est limité à ses engagements. Classer les marchés par marge par carte aurait servi le médical en entier et coûté 1 800 k€ de marge.

Le budget reconstruit prévoit **910 000 cartes et 94 500 k€** de chiffre d'affaires, **9 300 k€ de moins** que le budget voté, pour une marge sur coût des composants de **39 600 k€** (− 4 500 k€) et des achats de composants de **55 060 k€**. Il est inférieur au réel de 2028 (96 000 k€) : la croissance attendue par les clients ne pourra pas être servie. Les 90 000 cartes non servies concernent l'énergie (30 000) et surtout le médical (60 000), marché où l'entreprise vient de perdre un client au profit d'un concurrent à bas coûts.

**Conclusion** : le budget de 2029 doit être reconstruit à 94 500 k€ ; il est tenable parce qu'il repose sur la quantité de composants garantie, mais il rationne le médical, ce qui pose un problème stratégique à traiter dans la note.

**Réponses tolérées**
- Calcul sans la variation de stock (1 240 000 disponibles), si l'hypothèse est écrite et le stock visé discuté : énergie 530 000 cartes, CA 95 900 k€ ; le barème ne sanctionne alors qu'une fois l'oubli.
- Répartition qui sert le médical avant l'énergie par choix stratégique, si le classement par marge par microcontrôleur est d'abord établi et le coût de ce choix (1 800 k€) chiffré.
- Montants en euros ou en M€ à deux décimales.

**Erreurs fréquentes**
- `JUR-V02` — Ne pas reconnaître le facteur rare, ou classer les marchés par marge par carte (médical avant énergie) : 37 800 k€ de marge au lieu de 39 600 k€.
- `JUR-T10` — Partir de la demande et réduire tous les marchés au prorata (85,31 %), sans engagements fermes ni classement ; oublier que les cartes agricoles n'utilisent pas le composant.
- `JUR-P02` — Oublier les stocks (disponibles = livraisons garanties + stock initial − stock final visé) ou les ajouter dans le mauvais sens ; oublier la variation de stock dans le budget des achats.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 3.1 (l. 870-871 : « budgets et plans prévisionnels opérationnels : ventes, achats ») ; guide p. 125 (en cas de pénurie, la ressource rare « définit le niveau d'activité ») | ordre des budgets, ressource rare d'abord | [V] | F10 § 0, § 2 |
| Méthode du facteur rare (marge par unité de ressource rare, minimums servis d'abord, valeur marginale) ; jury 2024 p. 26 | répartition des microcontrôleurs | [S] ; [V] jury | F04 § 5 |

---

### 2.4 Rédiger la note à Mme Céline BROUTAVIN (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `3.1.a` — S'approprier la boucle du pilotage stratégique
- `3.1.e` — Élaborer des préconisations
- `3.1.f` — Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | **Boucle du pilotage** présentée et appliquée : plan « ÉLIDRANE 2032 » → budget → écarts → adaptation ; en 2028 la boucle était rompue (budget tiré des prévisions des clients, sans contrainte d'approvisionnement, écarts examinés une fois, à la clôture) ; les écarts conduisent à revoir la méthode budgétaire elle-même, et non seulement à corriger l'action ; enseignements résumés : volume (− 8 146 k€) dû en partie à la pénurie, pouvoir de prix ferroviaire, vulnérabilité du médical, budget reconstruit à 94 500 k€ (− 9 300 k€ contre le budget voté) | 0,5 |
| 2.4-02 | **Positions appréciées et chiffrées** : directeur commercial : servir tout le médical coûte **1 800 k€** de marge (180 000 microcontrôleurs × 10 €), à mettre en regard du risque de perdre des clients médicaux ; distributeur : un supplément de **12 €** est inférieur à la valeur d'un microcontrôleur de plus (**30 €** sur l'énergie, **20 €** sur le médical) : acheter les lots proposés (+ 18 € et + 8 € par microcontrôleur, jusqu'à 540 k€ et 1 440 k€), mais hors budget faute de garantie, d'abord sur l'énergie selon la valeur marginale ; l'affectation des lots au médical avant l'énergie est acceptée si elle est justifiée par le risque client et chiffrée (300 k€ au plus) ; représentant de VAUBRIANT Capital : budget tenable fondé sur les 1 220 000 microcontrôleurs disponibles et point mensuel | 0,5 |
| 2.4-03 | **Préconisations** faisables et reliées au deuxième axe du plan : qualifier la famille N avec les clients de l'énergie (six mois : effet au second semestre) puis rechercher un second fournisseur ; réviser les prix au 1er juillet là où l'entreprise a un pouvoir de négociation (ferroviaire : hausse de 2028 acceptée sans baisse des commandes, annexe 2.4), sans toucher aux prix médicaux accordés contre les engagements fermes ; prévisions révisées en cours d'année intégrant les livraisons du distributeur ; suivi mensuel de l'allocation (microcontrôleurs reçus, consommés et alloués par marché, taux de service, marge par microcontrôleur) ; note structurée, 20 lignes au maximum, qui prend position | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une **note de synthèse de gestion prévisionnelle** qui part de la **boucle du pilotage** (stratégie, plans, budgets, écarts, adaptation), reprend les résultats des questions 2.1 à 2.3 sans les recalculer, chiffre les positions de l'annexe 2.4 par la **valeur marginale** d'un microcontrôleur (ce qu'une unité de plus rapporterait : 30 € tant que l'énergie n'est pas servie en entier, puis 20 €), et en tire des préconisations. Au sens d'Argyris et Schön (1978), réviser la méthode budgétaire et les choix de marché à partir des écarts relève de l'apprentissage en double boucle.
- Alternatives acceptées : plan différent (constat, budget, arbitrages, préconisations) ; arbitrage intermédiaire sur le médical (servir une partie de la demande non servie avec les premiers lots ponctuels, ou réserver une part des microcontrôleurs à un client médical stratégique), s'il est chiffré ; indicateurs de suivi différents s'ils portent sur l'allocation de la ressource rare et le service aux clients.

**Calculs détaillés**

Demande médicale servie en entier : 60 000 cartes × 3 = 180 000 microcontrôleurs pris à l'énergie (180 000 cartes) ; marge perdue 180 000 × 30 € = 5 400 k€, marge gagnée 60 000 × 60 € = 3 600 k€ : **− 1 800 k€** (= 180 000 × (30 − 20)). Lots ponctuels : gain net par microcontrôleur = 30 − 12 = **18 €** sur l'énergie (30 000 microcontrôleurs : **540 k€**), puis 20 − 12 = **8 €** sur le médical (180 000 microcontrôleurs : **1 440 k€**). Affecter les 30 000 premiers microcontrôleurs des lots au médical plutôt qu'à l'énergie coûte 30 000 × (30 − 20) = **300 k€** au plus.

**Réponse attendue** (exemple de note, 20 lignes environ)

> **Note à Mme Céline BROUTAVIN — budget 2029 et leçons de 2028 — mi-mars 2029**
>
> **1. Leçons de 2028.** Le budget reprenait les prévisions des clients sans les confronter aux composants et n'a été comparé au réel qu'à la clôture : la boucle plan, budget, écarts, adaptation était rompue. L'écart (− 5 825 k€) est tout en quantités (− 6 625 k€, dont 1 750 k€ dus à la pénurie ; volume global − 8 146 k€) ; le ferroviaire accepte nos hausses de prix, le médical cède aux assembleurs à bas coûts.
>
> **2. Budget 2029.** Bâti sur les 1 220 000 microcontrôleurs disponibles (− 210 000), engagements fermes d'abord, puis marge par microcontrôleur : 910 000 cartes, 94 500 k€ (− 9 300 k€ contre le budget voté), 55 060 k€ d'achats. Il est tenable.
>
> **3. Arbitrages.** Servir tout le médical coûterait 1 800 k€ de marge : je ne le propose pas dans le budget. Les lots ponctuels du distributeur restent rentables malgré le supplément de 12 € (18 € net par microcontrôleur sur l'énergie, 8 € sur le médical) : à acheter hors budget, faute de garantie, et à réserver d'abord au médical pour ne pas pousser ces clients vers l'assembleur à bas coûts, ce qui coûte au plus 300 k€ par rapport à l'ordre des marges.
>
> **4. Préconisations (deuxième axe).** Qualifier la famille N avec les clients de l'énergie d'ici septembre, puis un second fournisseur ; relever au 1er juillet les prix ferroviaires, sans toucher aux prix médicaux ; réviser les prévisions chaque trimestre ; suivre chaque mois, pour l'actionnaire principal, les microcontrôleurs reçus et alloués par marché, le taux de service et la marge par microcontrôleur.

**Grille** : critères 1 à 6 de la grille de notation (concept, mobilisation, faits du cas, analyse, préconisation, forme). La note doit situer le budget dans la boucle du pilotage, prendre position sur la demande du directeur commercial avec un chiffre, distinguer ce qui est budgété (quantité garantie) de ce qui ne l'est pas (lots ponctuels, famille N) et proposer des préconisations à la mesure d'une entreprise de 540 salariés.

**Réponses tolérées**
- Choix de servir le médical en entier, s'il est justifié par le risque de perdre des clients médicaux face aux assembleurs à bas coûts et si son coût (1 800 k€ de marge) est assumé.
- Inscription au budget d'une partie des lots ponctuels, si l'incertitude est signalée et traitée comme une hypothèse haute.
- Préconisations complémentaires argumentées : constitution d'un stock de sécurité plus élevé, dialogue avec les clients pour lisser les commandes, révision de la répartition à mi-année.

**Erreurs fréquentes**
- `JUR-T05` — Note purement technique, qui ne relie pas le budget à la stratégie (marchés à protéger, dépendance au distributeur, deuxième axe du plan).
- `JUR-T03` — Reprendre les calculs sans prendre position sur les demandes du directeur commercial et du représentant de VAUBRIANT Capital.
- `JUR-T06` — Longueur dépassée, absence de structure, préconisations non hiérarchisées.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 3.1 (l. 868-869 : « boucle du pilotage stratégique : articulation stratégie / plans / budgets / écarts / adaptation » ; l. 876-878 : préconisations, synthèse) ; guide p. 124-125 | boucle du pilotage, préconisations | [V] | F10 § 0, § 2 |
| Argyris et Schön, *Organizational Learning*, 1978 (apprentissage en simple et en double boucle) | réviser la méthode budgétaire à partir des écarts | [S] | F13 |
| Valeur marginale d'une unité de ressource rare (plafond d'un supplément de prix acceptable) | chiffrage des lots ponctuels | [S] | F04 § 5 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck` sur le dossier : 0 erreur, 0 avertissement ; écart sur le chiffre d'affaires de 2028 par marché et au total (prix, quantité, volume global, composition) et budget de la ressource rare de 2029 (marges par carte et par microcontrôleur, classement, engagements fermes, quantités, marge, chiffre d'affaires, valeur marginale, comparaison avec le classement par marge par carte) recalculés par l'outil ; microcontrôleurs disponibles, budget des ventes en valeur, budget des achats de composants, budget voté, demande non servie, prix moyens de 2028 et chiffrage des positions recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2317/donnees.py`).
- [x] Données partagées du sujet n° 53 respectées : présentation commune reprise mot pour mot ; réel 2028 par marché (920 000 cartes, 96 M€, parts 35 / 30 / 25 / 10 %) ; demande 2029 par marché (1 000 000 de cartes) ; deuxième axe du plan ; mi-mars 2029.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans les questions ; aucun budget de trésorerie ni compte de résultat prévisionnel ; aucune actualisation, aucun financement, aucun change ; aucune TVA, aucun impôt.
- [x] Conventions écrites dans les annexes : signes et décomposition des écarts, marge sur coût des composants, microcontrôleurs disponibles, priorité des engagements fermes et règle de répartition, achats de composants, arrondis ; budget voté déductible des données de l'annexe 2.3.
- [x] Entités et personnes fictives ; distributeur, clients, assembleur concurrent et familles de microcontrôleurs non nommés ou désignés par une lettre ; engagements fermes et conditions du distributeur présentés comme des faits du cas, sans règle réelle sur les contrats ; propos fictifs.
