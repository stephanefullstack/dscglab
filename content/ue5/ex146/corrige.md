# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 146 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire ; § 6.2, entrepôt, lac et référentiel de données maîtres ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie ; § 8.6, valeur des données et approche critique de la monétisation), F08 décisionnel et visualisation (§ 3, tableau de bord et indicateurs ; § 5, choix d'une représentation, biais, corrélation et causalité), F09 performance du SI (§ 4.1, structure d'un tableau de bord ; § 4.2, indicateurs à cinq champs ; § 4.3, revue et amélioration continue), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre des traitements ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les architectures des données du groupe | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 4 |
| 2.2 Le diagnostic du pilote d'agences | `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 3,5 |
| 2.3 La gouvernance stratégique de la donnée | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 2 |
| 2.4 La revue du tableau de bord de la logistique | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2,5 |
| **Dossier 2 – Architecturer, analyser et gouverner les données et piloter la performance logistique** |  | **12** |

Répartition indicative : connaissances (quatre architectures orientées données comparées selon quatre critères ; règles de choix d'une représentation et biais ; composantes d'une gouvernance stratégique de la donnée ; revue d'un dispositif de pilotage et roue de Deming) environ 2,75 points (les items 2.1-1, 2.2-1 et 2.4-1, la moitié de l'item 2.3-1) ; analyse des annexes et recommandations environ 9,25 points, soit 77 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les architectures des données du groupe (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », entrepôt de données, lac de données, architecture hybride (*lakehouse*) et référentiel de données maîtres définis et comparés selon quatre critères imposés, une architecture retenue pour chacun de trois besoins (référentiel des produits, analyse des ventes et des marges sur cinq ans, données des opérations logistiques), articulation et ordre de mise en place. Limites : aucun nom de produit ni de logiciel, aucun modèle de données, aucune requête, aucun détail technique des échanges, aucune option d'hébergement, aucun chiffrage du projet ; ni l'alignement du portefeuille, ni l'organisation de la DSI, ni l'outil de dimensionnement (dossier 1) ; ni l'audit des stocks, ni l'hébergement (dossier 3).

**Annexes mobilisées** : annexe 2.1 (140 000 références dans le progiciel de négoce ; 45 000 chez HALDREVIN, dont 36 000, soit 80 %, communes sous d'autres codes et 9 000, soit 20 %, arrêtées ; 650 fabricants, dont 150 dans un format commun et 500 en tableurs ou catalogues ; 8 000 fiches créées ou modifiées par mois ; 42 000 fiches, soit 30 %, sans poids ni dimensions ; 6 millions de lignes de vente par an, 30 millions sur cinq ans ; outil décisionnel limité à deux mois et au seul progiciel de négoce ; huit jours d'extractions par mois ; 3 millions d'événements des automates, environ 150 000 positions, 1 500 preuves de livraison et 2 000 photos de chantier par jour ; analyses encore inconnues) ; annexe 1.1 (deux progiciels, outil décisionnel, plateforme automatisée depuis 2026, objectifs 2 et 3 de « Cap Chantier 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Quatre architectures définies et comparées selon les quatre critères imposés (finalité, nature des données, moment où la structure est définie, exigences de gouvernance) | 1,5 |
| 2 | Une architecture retenue pour chaque besoin, justifiée par les chiffres de l'annexe 2.1 (0,5 par besoin) : référentiel de données maîtres des produits ; entrepôt de données ; lac de données gouverné (ou architecture hybride) | 1,5 |
| 3 | Articulation des architectures (identifiant commun, alimentation de l'entrepôt et du lac, agrégats du lac vers l'entrepôt, évolution vers une architecture hybride) et ordre de mise en place justifié (référentiel en premier) | 1 |

**Réponse attendue**

**Quatre architectures orientées données, comparées selon quatre critères** (1,5 pt) (F07 § 1 et 6.2) :

| Critère | Entrepôt de données | Lac de données | Architecture hybride (*lakehouse*) | Référentiel de données maîtres |
|---|---|---|---|---|
| **Finalité** | piloter et analyser : indicateurs stables, comparables dans le temps, historiques | explorer : conserver des données brutes pour des analyses encore inconnues, y compris prédictives | servir sur une même plateforme l'exploration des données brutes et le pilotage par des indicateurs fiables | tenir une **version unique et contrôlée** des données partagées et stables (produits, clients, fournisseurs) et la diffuser à toutes les applications ; il ne produit ni historique ni analyse |
| **Nature des données** | données **structurées**, intégrées depuis plusieurs applications, nettoyées et historisées (des faits mesurés, comme les ventes, analysés selon des axes : agence, produit, client, mois) | données **brutes, hétérogènes et volumineuses** : journaux d'automates, positions, photos, documents | les deux : une zone de données brutes et une couche de données structurées et contrôlées | données de référence peu volumineuses mais **critiques**, partagées par de nombreuses applications |
| **Moment où la structure est définie** | **à l'écriture** : les données sont mises en forme avant d'être chargées | **à la lecture** : la structure est donnée au moment de l'analyse | à la lecture pour la zone brute, à l'écriture pour la couche structurée | à l'écriture, selon un **modèle de référence gouverné** et des règles de rapprochement |
| **Exigences de gouvernance** | fortes : règles de chargement, définitions communes des indicateurs, dictionnaire | **indispensables** : catalogue, finalités, responsables, durées de conservation ; sinon le lac devient un « marécage » où personne ne retrouve ni ne croit les données | celles de l'entrepôt et celles du lac, sur une même plateforme | maximales : un **propriétaire** par domaine, des **règles de qualité** et de rapprochement, un identifiant commun ; le référentiel n'a de valeur que s'il fait foi |

Le référentiel de données maîtres s'écrit en toutes lettres (*Master Data Management*), pour ne pas le confondre avec la gestion des terminaux mobiles. Ces architectures ne sont pas des substituts : elles servent des besoins différents et se complètent.

**Une architecture pour chaque besoin** (1,5 pt, 0,5 par besoin) :
- **Besoin 1 – un référentiel de données maîtres des produits.** Le problème n'est ni le volume ni l'analyse, mais l'**unicité et la qualité** d'une donnée partagée : le même produit porte deux codes et deux libellés dans les deux progiciels (36 000 références communes, 80 % du catalogue d'HALDREVIN), 9 000 références arrêtées restent actives, 42 000 fiches (30 %) n'ont ni poids ni dimensions, et 500 des 650 fabricants envoient leurs données dans des formats divers. Le référentiel attribue à chaque produit un **identifiant unique du groupe**, rapproche les deux codes, fixe une fiche de référence complète (caractéristiques techniques, poids, dimensions, famille commune) validée par un propriétaire, et la **diffuse** aux deux progiciels, au logiciel des tournées, au site de commande en ligne et à l'outil décisionnel. Il intègre les données des fabricants une fois, au lieu de les ressaisir dans chaque application, et sa charge (8 000 fiches par mois) reste modeste.
- **Besoin 2 – un entrepôt de données.** L'analyse des ventes et des marges par agence, famille de produits, client et mois sur cinq ans est un besoin de **pilotage** sur des données **structurées**, à **historiser** (30 millions de lignes sur cinq ans) et à **intégrer** depuis deux progiciels. L'outil décisionnel actuel ne lit que deux mois et un seul progiciel ; les extractions coûtent huit jours par mois et produisent des chiffres divergents. L'entrepôt, alimenté chaque nuit par les deux progiciels, donne des définitions communes (chiffre d'affaires, marge commerciale, famille) et des chiffres que toutes les directions partagent ; l'outil décisionnel s'appuie sur lui pour la restitution.
- **Besoin 3 – un lac de données gouverné.** Les données des opérations sont **brutes, hétérogènes et massives** (3 millions d'événements des automates, environ 150 000 positions, 1 500 preuves de livraison et 2 000 photos par jour, en hausse), et les **usages sont encore inconnus** (« elle ne sait pas encore quelles analyses seront utiles ») : c'est la définition d'un lac, où la structure est donnée à la lecture. Il doit être gouverné dès le départ : catalogue des données versées, finalité de chaque source, responsable, durée de conservation (les positions des chauffeurs et les photos de chantier sont des données personnelles : question 2.3).

**Articulation et ordre de mise en place** (1 pt) :
- **Le référentiel des produits fait le lien** : son identifiant commun est la clé qui permet à l'entrepôt de comparer les agences d'HALDREVIN et de DORMENAC Distribution par famille de produits, et au lac de rattacher une pesée, une livraison ou un chargement à un produit. Les données de référence circulent du référentiel vers les applications, l'entrepôt et le lac ; en sens inverse, les pesées des automates peuvent aider à compléter les poids manquants, validés par le propriétaire des fiches.
- **Le lac alimente l'entrepôt** : les données brutes restent dans le lac pour l'exploration, mais leurs agrégats utiles au pilotage (heure d'arrivée réelle des livraisons, retards par agglomération) sont chargés dans l'entrepôt, où ils rejoignent les ventes et nourrissent le tableau de bord de la logistique (question 2.4).
- **À terme, une architecture hybride** : quand les analyses logistiques se seront stabilisées, l'entrepôt et le lac pourront être réunis dans une architecture hybride, qui sert sur une même plateforme l'exploration et le pilotage.
- **Le référentiel en premier** : il conditionne les deux autres (sans identifiant commun, l'entrepôt reproduirait dans ses règles de chargement les rapprochements manuels des contrôleurs de gestion, et le lac empilerait des données impossibles à relier aux produits) ; il porte peu de volume ; il apporte des gains immédiats (les fiches sans poids ni dimensions faussent le chargement des camions : annexe 2.3) et prépare l'intégration d'HALDREVIN (objectif 3 du plan). L'entrepôt suit, puis le lac, dont les usages se préciseront avec la livraison en moins de trois heures.

**Réponses tolérées**
- Besoin 3 confié directement à une architecture hybride (*lakehouse*), si le candidat justifie ce choix par la nécessité de produire aussi des indicateurs de livraison fiables et prévoit sa gouvernance.
- Entrepôt mis en place en premier, si le candidat prévoit un rapprochement préalable des deux catalogues (table de correspondance des codes) et justifie l'ordre par l'urgence de l'analyse des ventes : 0,5 point sur 1 pour l'item 3 si le référentiel n'est pas présenté comme la clé de l'articulation.
- Référentiel élargi aux clients (4 000 clients communs aux deux sociétés, annexe 2.3), si le référentiel des produits reste au cœur de la réponse.
- Comparaison en texte plutôt qu'en tableau, ou schéma en couches (sources, référentiel, lac, entrepôt, restitution) lisible (`JUR-T10`), si les quatre critères sont traités.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`), ou *architectures présentées comme des substituts* : elles se complètent.
- *Référentiel de données maîtres confondu avec la gestion des terminaux mobiles* (`ET-13`).
- *Recommandation d'un outil ou d'un produit* au lieu d'une architecture, ou *informatique décisionnelle réduite à l'outil décisionnel* (`ET-05`, `JUR-D02`).
- *Un lac unique « qui reçoit tout »*, y compris les fiches de produits : il ne règle ni les doublons ni les fiches incomplètes.
- *Choix non justifiés par les chiffres de l'annexe* (80 % de références communes, 30 % de fiches incomplètes, 30 millions de lignes, 3 millions d'événements par jour) (`JUR-T03`, `JUR-T08`).
- *Modèle de données, requête ou dimensionnement technique développés* : exclus par l'énoncé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt de données, lac de données, architecture hybride, référentiel de données maîtres | définitions et critères de choix | F07 § 1 et 6.2 ; périmètre `2.1.c` (guide p. 260) | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines « données de référence et données maîtres » et « entrepôts de données et informatique décisionnelle » | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |

---

### 2.2 – Le diagnostic du pilote d'agences (3,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », règles de choix d'une représentation selon le message, biais d'ancrage, de sélection et de confirmation, corrélation et causalité, diagnostic d'un pilote d'agences relié à la décision de généralisation. Limites : aucun calcul statistique, aucune requête, aucune manipulation d'outil, aucune tarification, aucun calcul de rentabilité ; aucune analyse stratégique générale du marché.

**Annexes mobilisées** : annexe 2.2 (20 agences pilotes sur 88 depuis octobre 2027, choisies parmi des volontaires ; 16 en grande agglomération contre 15 des 50 autres ; 12 ouvertes ou rénovées entre 2024 et 2026 contre 5 des 50 autres ; chiffre d'affaires + 14 % contre + 6 %, mais + 15 % contre + 12 % en grande agglomération et + 10 % contre + 3 % ailleurs ; clients + 12 % contre + 3 % ; panier moyen + 2 % contre + 3 % ; retrait en casiers 9 % en 2028, de 3 % à 13 % par trimestre ; 35 % des retraits avant 7 h, 40 % pendant les heures d'ouverture, 25 % après 18 h, le samedi après-midi et le dimanche ; « + 40 % » à Vernistal-Est ; 12 agences présentées sur 20 ; « huit points de croissance » ; généralisation proposée aux 88 agences en 2030) ; annexe 1.1 (88 agences ouvertes de 7 h à 18 h du lundi au samedi midi, dont 18 d'HALDREVIN ; objectif 2 de « Cap Chantier 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Règles de choix d'une représentation (partir du message ; type de graphique selon le message ; référence ; axes et échelles honnêtes) et biais d'un diagnostic définis (ancrage, sélection, confirmation, confusion entre corrélation et causalité) | 0,5 |
| 2 | Une représentation justifiée pour chacun des trois messages : barres groupées par type d'agence ; courbe trimestrielle ; barre empilée à 100 % | 1 |
| 3 | Deux biais de la présentation, chacun expliqué avec les chiffres de l'annexe : ancrage sur les + 40 % de Vernistal-Est ; sélection des 12 agences favorables, qui nourrit un biais de confirmation | 1 |
| 4 | Corrélation et causalité distinguées (agences urbaines, récentes et volontaires) ; diagnostic argumenté (écart réduit à trois points à type d'agence comparable, croissance par les clients et non par le panier, casiers utilisés hors des heures d'ouverture) et conclusion sur la généralisation | 1 |

**Réponse attendue**

**Règles de choix et biais** (0,5 pt) (F08 § 5) : une représentation part du **message** à transmettre et de son destinataire : une **évolution** dans le temps se montre par une courbe, une **comparaison** entre catégories par des barres, de préférence triées, la **part d'un tout** par une barre empilée à 100 % (un secteur à la rigueur, pour deux à cinq parts), un **écart à une cible** par des barres avec une ligne de cible. Elle donne une **référence** (période précédente, groupe témoin, cible), utilise des axes qui partent de zéro pour des barres et des échelles identiques entre graphiques comparés, et évite la troisième dimension et les couleurs non signifiantes. Un diagnostic est menacé par des **biais** : l'**ancrage** (le premier chiffre vu sert de référence), la **sélection** (un échantillon non représentatif), la **confirmation** (ne retenir que ce qui conforte l'idée de départ) et la confusion entre **corrélation et causalité** (deux variables évoluent ensemble sans que l'une cause l'autre, par exemple parce qu'un facteur commun les explique).

**Trois représentations pour le comité de direction** (1 pt) :

| Message | Représentation | Justification |
|---|---|---|
| **1. Croissance du chiffre d'affaires des agences pilotes comparée à celle des autres, à type d'agence comparable** | **barres groupées** : pour les agences de grande agglomération, puis pour les autres agences, une barre pour les pilotes et une barre pour les autres agences (+ 15 % et + 12 % ; + 10 % et + 3 %), axe partant de zéro, valeurs et nombre d'agences affichés (16 et 15 ; 4 et 35) | une comparaison entre catégories ; la comparaison globale (+ 14 % contre + 6 %) mélange des agences qui ne se ressemblent pas : la grouper par type d'agence montre l'écart réel et la fragilité du groupe de quatre agences |
| **2. Montée du retrait en casiers depuis le lancement** | **courbe trimestrielle** de la part des commandes des agences pilotes retirées en casiers, du quatrième trimestre 2027 (3 %) au premier trimestre 2029 (13 %), axe partant de zéro | une évolution dans le temps ; la courbe montre une adoption régulière, qui ralentit au dernier trimestre (de 12 % à 13 %) |
| **3. Répartition des retraits en casiers selon le moment de la journée** | **barre empilée à 100 %** en trois segments (pendant les heures d'ouverture : 40 % ; avant 7 h : 35 % ; après 18 h, le samedi après-midi et le dimanche : 25 %), les deux segments hors des heures d'ouverture regroupés visuellement | la part d'un tout en trois parts ; le message clé, 60 % des retraits hors des heures d'ouverture, se lit d'un coup d'œil |

**Deux biais de la présentation du directeur commercial** (1 pt) :
- **Un biais d'ancrage** : la présentation s'ouvre sur « + 40 % à l'agence pilote de Vernistal-Est », le meilleur résultat d'une seule agence. Ce premier chiffre sert ensuite de référence au comité, alors que l'ensemble des 20 agences pilotes progresse de 14 %, et de 15 % ou 10 % selon leur type.
- **Un biais de sélection, qui nourrit un biais de confirmation** : M. CORVALEC ne présente que les 12 agences pilotes dont le chiffre d'affaires a progressé de plus de 10 % et écarte les 8 autres comme des cas particuliers (« difficultés locales ») ; il retient ce qui conforte son idée et explique ce qui la contredit par des causes extérieures. Les résultats défavorables font pourtant partie du résultat du pilote : un diagnostic porte sur les 20 agences.

On accepte aussi le **biais de sélection dans le choix des agences pilotes** (volontaires, urbaines, récentes), développé ci-dessous.

**Corrélation, causalité et diagnostic** (1 pt) :
- **Corrélation n'est pas causalité** (`ET-26`). Les agences pilotes ont progressé plus vite (+ 14 % contre + 6 %), mais elles ne ressemblent pas aux autres : 16 sur 20 sont dans une grande agglomération (contre 15 sur 50), 12 sur 20 ont été ouvertes ou rénovées entre 2024 et 2026 (contre 5 sur 50), et toutes étaient volontaires. Or les agences de grande agglomération progressent plus vite sans le pilote (+ 12 %), et une agence neuve ou rénovée attire de nouveaux clients pendant ses premières années : ces **facteurs communs** expliquent une grande partie de l'écart. Les « huit points de croissance » attribués au pilote ne sont pas démontrés.
- **À type d'agence comparable, l'écart se réduit** : trois points en grande agglomération (+ 15 % contre + 12 %) ; sept points ailleurs (+ 10 % contre + 3 %), mais sur quatre agences pilotes seulement, ce qui ne permet pas de conclure. Une partie de ces écarts peut encore tenir à l'ancienneté des agences.
- **La croissance vient des clients, pas du panier** : le nombre de clients progresse de 12 % (contre 3 %), le panier moyen de 2 % (contre 3 %). Le libre-service élargi ne fait pas acheter davantage ; les casiers, eux, offrent un **service nouveau** : 60 % des retraits ont lieu hors des heures d'ouverture (avant 7 h, ou après 18 h, le samedi après-midi et le dimanche), quand l'agence est fermée, et leur part monte régulièrement (de 3 % à 13 %). C'est un mécanisme plausible, cohérent avec un gain de clients, mais l'annexe ne permet pas d'en mesurer l'effet propre.
- **Conclusion sur la généralisation** : le pilote a probablement un effet positif, mais bien inférieur aux huit points annoncés, et l'annexe ne l'établit pas. Une généralisation aux 88 agences en 2030 n'est pas justifiée en l'état. Il est préférable d'**étendre le pilote de façon contrôlée** : une nouvelle vague de quelques agences, comparée à des agences de même type (agglomération, ancienneté) restées hors du pilote, sur au moins un an ; de **distinguer les deux leviers** (les casiers, dont l'usage hors des heures d'ouverture est le résultat le plus net, et le libre-service élargi) ; d'**inclure des agences d'HALDREVIN** une fois leurs ventes comparables (ce qui suppose le référentiel et l'entrepôt de la question 2.1) ; et de présenter les résultats de toutes les agences concernées. Le coût du dispositif, absent de l'annexe, devra aussi éclairer la décision (`JUR-D06`).

**Réponses tolérées**
- Pour le message 1, tableau de quatre valeurs ou barres horizontales triées, si la comparaison se fait à type d'agence comparable ; pour le message 3, secteur à trois parts, s'il est plat et que les deux parts hors des heures d'ouverture sont mises en évidence.
- Biais du survivant ou de sélection présenté seul pour les 12 agences retenues, s'il est expliqué avec les chiffres.
- Extension limitée aux seules agences de grande agglomération, si elle est présentée comme une étape mesurée et justifiée par l'écart de trois points et par l'usage des casiers.
- Diagnostic qui retient un effet propre du pilote « de l'ordre de quelques points », sans chiffre précis, si la démarche est argumentée.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* : « les agences pilotes progressent plus, donc le pilote marche » (`ET-26`).
- *Conclusion du directeur commercial reprise sans examen*, ou au contraire *pilote rejeté en bloc* malgré l'usage des casiers (`JUR-D06`).
- *Représentation choisie sans lien avec le message* (secteur pour une évolution, courbe pour des catégories) ou *axe tronqué* pour des barres.
- *Calcul statistique développé* (test, intervalle de confiance) : exclu par l'énoncé ; la démarche se décrit.
- *Diagnostic sans les chiffres de l'annexe* ou sans conséquence pour la décision (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Choix d'une représentation selon le message ; axes, échelles et référence | règles de représentation | F08 § 5 | notion de cours |
| Biais d'ancrage, de sélection, de confirmation ; corrélation et causalité ; facteur commun | lecture critique et diagnostic | F08 § 5 ; périmètre `2.2.e` | notion de cours |

---

### 2.3 – La gouvernance stratégique de la donnée (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée à cinq situations d'un distributeur sans instance de gouvernance : principes, instances, rôles (propriétaire, intendant), une mesure par enjeu. Limites : RGPD et publication de l'autorité de contrôle en principe d'après l'annexe 2.5, sans base légale à déterminer, sans droits des personnes, sans qualification des parties au-delà du principe, sans formalité ni sanction ; aucune analyse juridique, aucun droit de la concurrence ; aucune évaluation financière des données ; rôles illustratifs, non normatifs ; ni l'organisation de la DSI (dossier 1) ; ni les mesures techniques de sécurité, ni la cartographie des risques, ni le registre partagé avec les fabricants (dossier 3).

**Annexes mobilisées** : annexe 2.3 (400 livraisons reportées au premier trimestre 2029 faute de poids et de dimensions ; acheteurs et logistique sans responsabilité sur les fiches ; positions des chauffeurs conservées depuis 2026 sans durée, consultables par la plateforme et les 70 agences ; export par un technico-commercial des prix nets de 250 clients, prix de tous les clients ouverts aux 140 technico-commerciaux ; deux fabricants qui veulent payer les ventes par client installateur, artisans en nom propre ; données d'HALDREVIN sans responsable, 4 000 clients communs ; aucune instance) ; annexe 2.5 (RGPD, publication de l'autorité de contrôle sur la monétisation, ISO/IEC 25012, DAMA-DMBOK) ; annexe 2.1 (42 000 fiches sans poids ni dimensions, référentiel des produits) ; annexe 1.1 (agences, technico-commerciaux, chauffeurs, HALDREVIN, objectif 3 de « Cap Chantier 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Composantes de la gouvernance stratégique de la donnée (principes, instances, rôles, politiques, indicateurs), distinguée de la gestion technique ; principes, instances et rôles proposés pour le groupe, dont les propriétaires des données d'HALDREVIN | 0,5 |
| 2 | Qualité et sécurité : une mesure appliquée pour chacune (fiches de produits complètes à la création, sous la responsabilité d'un propriétaire ; prix nets classés confidentiels, accès selon le besoin décidé par le propriétaire, exports encadrés) | 0,5 |
| 3 | Conformité et cycle de vie : une mesure appliquée pour chacune (finalité et accès des positions des chauffeurs, registre ; durées de conservation par catégorie, archivage des références arrêtées, purges tracées) | 0,5 |
| 4 | Valorisation : réponse aux deux fabricants avec un regard critique (pas de détail par client installateur, éventuellement des agrégats, décision de l'instance de gouvernance) | 0,5 |

**Réponse attendue**

**Composantes, principes, instances et rôles** (0,5 pt) : la gouvernance stratégique de la donnée est l'ensemble des **principes, des instances, des rôles, des politiques et des indicateurs** qui font des données un **actif** maîtrisé au service de la stratégie : qui définit une donnée, en garantit la qualité, en autorise l'usage et le partage, la protège et décide de sa durée de vie (F07 § 8 ; le DAMA-DMBOK place la gouvernance au centre de ses onze domaines, annexe 2.5). Elle ne se confond ni avec la gestion technique des données par la DSI (stockage, sauvegarde, exploitation), ni avec la seule conformité au RGPD. Au groupe DORMENAC, où « chaque direction décide seule », elle comprendrait :
- des **principes**, peu nombreux, adoptés par la direction générale : chaque domaine de données a un propriétaire dans les métiers ; une donnée partagée est créée complète et corrigée à la source ; l'accès est accordé selon le besoin ; une donnée personnelle sert une finalité déterminée et a une durée de conservation ; tout partage extérieur est décidé par l'instance de gouvernance ; les mêmes règles valent pour HALDREVIN ;
- une **instance** : un **comité de la donnée** trimestriel, présidé par le directeur (la directrice) administratif et financier, sponsor de la démarche par délégation de la directrice générale, avec les propriétaires, le directeur des systèmes d'information, un représentant d'HALDREVIN et la personne chargée de la protection des données (à désigner si le groupe n'en a pas) ; il adopte les politiques (qualité, accès, partage, conservation), arbitre les conflits et les demandes extérieures, et suit des indicateurs de qualité des données ;
- des **rôles** (illustratifs, F07 § 8.1) : des **propriétaires** par domaine, et non par application ni par société : la direction de l'offre pour les produits, M. Stéphane CORVALEC, directeur commercial, pour les clients et les prix nets, Mme Laure ABRESSAC pour les données de la logistique et des livraisons, le directeur (la directrice) administratif et financier pour les ventes et les marges ; les données d'HALDREVIN sont rattachées à ces mêmes propriétaires, ce qui règle la situation 5 ; des **intendants** qui tiennent les données au quotidien (par exemple un acheteur référent par famille de produits, un intendant dans l'équipe d'HALDREVIN) ; le **directeur des systèmes d'information**, dépositaire, qui met en œuvre les règles ; la **personne chargée de la protection des données**, qui conseille et aide à tenir le registre des traitements (F15 § 1 et 2). Un responsable des données peut animer la démarche.

**Une mesure par enjeu, appliquée au cas** :
- **Qualité** (0,5 pt avec la sécurité) : une fiche de produit ne peut être activée sans poids, dimensions et caractéristiques techniques de base ; la direction de l'offre, propriétaire, fixe ces règles et ses intendants complètent les 42 000 fiches incomplètes en commençant par les produits les plus livrés, à partir des données des fabricants et, à défaut, des pesées des automates ; la complétude et l'exactitude des fiches (critères d'ISO/IEC 25012, annexe 2.5) sont suivies par le comité. Les 400 livraisons reportées montrent que la qualité d'une donnée créée aux achats se paie à la logistique : la responsabilité doit être fixée à la source.
- **Sécurité** : les données sont **classées selon leur sensibilité** ; les prix nets négociés sont **confidentiels**. Le directeur commercial, propriétaire, décide des accès selon le besoin : chaque technico-commercial voit les prix de ses clients, pas ceux des 31 000 clients du groupe ; les exports massifs sont réservés à quelques fonctions et tracés ; les accès sont revus à chaque départ et chaque année. La mesure est une règle de gouvernance, mise en œuvre ensuite par la DSI.
- **Conformité** (0,5 pt avec le cycle de vie) : les positions des chauffeurs sont des données personnelles (RGPD, en principe, annexe 2.5) : elles ne servent qu'aux **finalités déterminées** (annoncer l'heure d'arrivée, prouver la livraison), elles ne sont consultables que par les personnes qui en ont besoin (et non par les 70 agences), et le traitement est inscrit au **registre** avec l'aide de la personne chargée de la protection des données ; la même démarche vaut pour les photos de chantier des particuliers (protection des données dès la conception, F15 § 4).
- **Cycle de vie** : chaque catégorie de données reçoit une **durée de conservation**, fixée par son propriétaire avec la personne chargée de la protection des données, au terme de laquelle elle est archivée ou supprimée ; les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4). Appliqué au cas : les positions conservées depuis 2026 sont purgées au-delà du temps nécessaire à la livraison et au traitement des réclamations ; les 9 000 références arrêtées d'HALDREVIN sont archivées ; les 4 000 clients communs sont rapprochés avant la reprise des données de la filiale ; les purges sont programmées et tracées.
- **Valorisation** (0,5 pt) : les données de vente ont une valeur, mais la proposition des deux fabricants ne peut pas être acceptée en l'état. Le détail par client installateur porte des **données personnelles** (beaucoup d'installateurs sont des artisans en nom propre) et une donnée personnelle n'est pas une marchandise (publication de l'autorité de contrôle, annexe 2.5) ; il livre aussi aux fabricants la liste des clients du groupe, ce qui menace la confiance des installateurs et la relation du distributeur avec eux. La politique de partage, adoptée par le comité de la donnée, peut prévoir des **données agrégées** (ventes par famille, par zone et par trimestre, sans aucun client identifiable), encadrées par un contrat qui en fixe l'usage. La valorisation s'apprécie de façon critique (F07 § 8.6) : la valeur première de ces données est interne (analyse des ventes et des marges, question 2.1), et la « recette facile » ne doit pas coûter la confiance des clients.

**Réponses tolérées**
- Propriétaire des produits confié à la direction des achats, ou comité de la donnée présidé par la directrice générale, si le choix est justifié et que les rôles restent dans les métiers.
- Responsable des données (*Chief Data Officer*) proposé, présenté comme illustratif et non obligatoire.
- Proposition des fabricants refusée sans alternative, si le refus est argumenté (données personnelles, confiance des installateurs, immaturité de la gouvernance).
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Copie qui relève que l'énoncé ne dit pas si le groupe a désigné une personne chargée de la protection des données, et qui en propose la désignation.

**Erreurs fréquentes**
- *Gouvernance réduite à la conformité au RGPD, à un outil ou à la DSI* : elle couvre la qualité, la valeur et la durée de vie, et repose sur des rôles dans les métiers (`JUR-G10`).
- *Personne chargée de la protection des données présentée comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Sécurité réduite à des mesures techniques* : la gouvernance fixe des règles et des responsabilités.
- *Vente des données par client acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions, droit de la concurrence) : hors du champ de l'UE 5 et exclue par l'énoncé.
- *Mesures génériques* sans les situations de l'annexe 2.3 (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, conservation limitée, sécurité, registre des traitements, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.5 | en vigueur |
| Publication de l'autorité de contrôle française du 17/11/2025 sur la monétisation des données personnelles | une donnée personnelle n'est pas une marchandise, en principe | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.5 | publié |
| ISO/IEC 25012 (2008) | critères de qualité des données | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Qualité, cycle de vie ; valeur et monétisation critique | création, stockage, usage, archivage, suppression | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.4 – La revue du tableau de bord de la logistique (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », revue du tableau de bord mensuel de la logistique et des livraisons créé en 2024, roue de Deming, révision des cibles et un nouvel indicateur à cinq champs. Limites : aucune analyse d'écarts, aucune refacturation, aucun calcul de coût ; pas de construction d'un tableau de bord complet ; ni l'alignement du portefeuille de la DSI (dossier 1) ; ni la sécurité des terminaux des chauffeurs, ni l'empreinte du SI (dossier 3).

**Annexes mobilisées** : annexe 2.4 (cinq indicateurs ; cibles de 2024 jamais revues ; moyennes de 2028 : 97 % pour 95 %, 96 % pour 90 %, 93 % pour 92 %, 58 € pour 60 €, 12 réclamations pour 1 000 livraisons pour 10 ; HALDREVIN absente ; « à l'heure » mesuré au départ du camion ; environ 1 500 livraisons par jour, la moitié des réclamations sur des retards d'arrivée ; 80 % des camions arrivés dans le créneau annoncé au relevé de mars 2029 ; livraison en moins de trois heures à l'essai dans deux agglomérations, non mesurée ; rien sur l'empreinte environnementale ; envoi par courriel le 10 du mois, aucune réunion ni action) ; annexe 2.5 (roue de Deming) ; annexe 2.1 (preuves de livraison horodatées des terminaux) ; annexe 1.1 (objectifs 2, 3 et 4 de « Cap Chantier 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Revue d'un dispositif de pilotage et roue de Deming définies | 0,5 |
| 2 | Quatre faiblesses tirées de l'annexe 2.4, chacune avec ses chiffres | 1 |
| 3 | Étapes de la revue selon la roue de Deming (une action par étape) et révision des cibles | 0,5 |
| 4 | Un nouvel indicateur complet (formule, source, fréquence, cible, axe), relié aux constats | 0,5 |

**Réponse attendue**

**La revue d'un dispositif de pilotage et la roue de Deming** (0,5 pt) : un tableau de bord est un ensemble restreint d'indicateurs choisis pour décider, avec des cibles, des responsables et des commentaires (F08 § 3). Sa **revue** vérifie périodiquement qu'il mesure encore ce qui compte : que ses indicateurs servent les objectifs actuels, que leurs définitions mesurent ce qu'elles prétendent mesurer, que son périmètre est complet, que ses cibles restent pertinentes et qu'il sert à décider ; elle conduit à supprimer, regrouper, ajouter des indicateurs et à fixer cibles et responsables (F09 § 4.3). La **roue de Deming** est une boucle d'amélioration continue en quatre étapes, planifier, faire, vérifier, agir, qui se répète (annexe 2.5).

**Quatre faiblesses** (1 pt) parmi :
1. **Des indicateurs et des cibles figés** : créés en 2024, avant l'automatisation de la plateforme, jamais revus ; quatre cibles sur cinq sont atteintes (97 % pour 95 %, 96 % pour 90 %, 93 % pour 92 %, 58 € pour 60 €) : le tableau ne signale plus rien, sauf les réclamations (12 pour 1 000 livraisons, au-dessus de la cible de 10).
2. **Une définition qui mesure le point de vue interne, pas celui du client** : « à l'heure » est mesuré au départ du camion de la plateforme ; l'indicateur affiche 96 % ; mesurée à l'arrivée, la ponctualité n'est que de 80 % (relevé de mars 2029), et la moitié des réclamations porte sur un camion arrivé en retard sur le chantier. Ce que vit l'installateur, c'est l'heure d'arrivée.
3. **Un périmètre incomplet** : l'entrepôt et les livraisons d'HALDREVIN (18 agences) n'y figurent pas, alors que l'intégration de la filiale est un objectif du plan.
4. **Des objectifs du plan non mesurés** : la livraison en moins de trois heures, à l'essai dans deux agglomérations, n'a aucun indicateur ; l'empreinte environnementale des livraisons non plus, alors que les terminaux enregistrent les tournées (objectifs 2 et 4 de « Cap Chantier 2032 »).
5. **Un tableau sans usage** : envoyé par courriel le 10 du mois, il n'est examiné dans aucune réunion ; aucune action n'en sort ; aucun responsable ni commentaire n'est prévu.

**Les étapes de la revue selon la roue de Deming et la révision des cibles** (0,5 pt) :
- **planifier** : avec Mme ABRESSAC, les responsables d'agence et la direction commerciale, partir des objectifs du plan et des attentes des installateurs ; redéfinir les indicateurs (heure d'arrivée sur le chantier plutôt que départ du camion, livraison en moins de trois heures, kilomètres par livraison), étendre le périmètre à HALDREVIN, nommer un responsable par indicateur ;
- **faire** : produire le nouveau tableau chaque mois à partir des données des terminaux et des logiciels, commenté, et l'examiner dans une **revue mensuelle de la performance logistique** où des actions sont décidées et suivies ;
- **vérifier** : chaque trimestre, confronter les indicateurs à ce que vivent les installateurs (réclamations, retours des agences), contrôler la fiabilité des données et mesurer l'usage du tableau (actions décidées et menées) ;
- **agir** : ajuster les définitions et les cibles, supprimer ou ramener à un simple seuil d'alerte les indicateurs toujours atteints (le taux de service à 97 %), puis relancer la boucle chaque année.

**La révision des cibles** : chaque cible est **datée**, proposée par le responsable de l'indicateur et **validée par le comité de direction**, avec un **seuil d'alerte** ; elle part du **réalisé** (une cible toujours dépassée est relevée ou remplacée, une cible jamais atteinte est réexaminée avec ses causes), des **attentes des installateurs** et de la **trajectoire du plan** (montée de la livraison en moins de trois heures) ; elle peut être **différenciée** (agglomérations livrées en moins de trois heures, autres zones) ; pour un indicateur nouveau, elle est fixée après quelques mois de mesure ; elle est revue chaque année et à chaque changement du contexte (intégration d'HALDREVIN, extension de la livraison rapide).

**Un nouvel indicateur complet** (0,5 pt), par exemple :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| client | Taux de livraisons arrivées sur le chantier dans le créneau annoncé | livraisons dont l'heure d'arrivée enregistrée par le terminal du chauffeur se situe dans le créneau annoncé à l'installateur / livraisons du mois × 100, pour tout le groupe, HALDREVIN comprise | preuves de livraison horodatées des terminaux des chauffeurs et créneaux annoncés dans le logiciel de gestion des tournées | mensuelle, examinée lors de la revue mensuelle de la performance logistique | au moins 85 % fin 2029 puis 90 % en 2030, à partir des 80 % relevés en mars 2029, avec un seuil d'alerte à 80 %, puis revue chaque année | 96 % de « livraisons à l'heure » mesurées au départ du camion, contre 80 % d'arrivées dans le créneau annoncé en mars 2029 ; la moitié des réclamations porte sur des retards d'arrivée |

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : part des livraisons en moins de trois heures tenues dans les agglomérations de l'essai (client) ; kilomètres parcourus par livraison (environnement) ; réclamations pour 1 000 livraisons, par motif et par société (client).
- Axe « processus » pour le taux de livraisons arrivées dans le créneau, si le choix est justifié.
- Revue complète semestrielle au lieu d'annuelle, si elle reste liée à une mesure de l'usage.
- Cycle d'amélioration continue présenté sous son sigle anglais, s'il comporte les quatre étapes appliquées.

**Erreurs fréquentes**
- *Indicateurs génériques*, *sans les cinq champs* ni justification par un constat (`ET-18`, `JUR-A02`).
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts développée* ou *calcul de coût* : exclus par l'énoncé.
- *Cibles atteintes lues comme une bonne performance*, sans voir que la définition de l'indicateur est en cause.
- *Faiblesses citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Roue de Deming : planifier, faire, vérifier, agir | amélioration continue d'un dispositif de pilotage | F09 § 4.3 ; périmètre `3.1.e` (guide p. 265-266) ; annexe 2.5 | notion de cours |
| Tableau de bord, indicateurs à cinq champs, revue d'un dispositif et des cibles | structure, revue | F08 § 3 ; F09 § 4.1 à 4.3 | notion de cours |
