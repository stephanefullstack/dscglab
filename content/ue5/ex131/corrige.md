# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 131 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire ; § 6.2, entrepôt, lac et référentiel de données maîtres ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie ; § 8.6, valeur des données et approche critique de la monétisation), F08 décisionnel et visualisation (§ 3, tableau de bord et indicateurs ; § 5, choix et critique d'un graphique, biais, corrélation et causalité), F09 performance du SI (§ 4.1, structure d'un tableau de bord du SI ; § 4.2, indicateurs à cinq champs ; § 4.3, revue et amélioration continue), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre des traitements ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 L'architecture des données des sites | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 4,5 |
| 2.2 Les graphiques et les conclusions du comité qualité | `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.3 La gouvernance stratégique de la donnée | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 2 |
| 2.4 La revue du reporting de la DSI | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2,5 |
| **Dossier 2 – Organiser, gouverner et restituer les données et le pilotage du SI** |  | **13** |

Répartition indicative : connaissances (entrepôt, lac, architecture hybride et référentiel de données maîtres ; règles de construction d'un graphique, biais d'ancrage, de sélection et de confirmation ; gouvernance des données, propriétaire et intendant, enjeux de la gouvernance ; roue de Deming, indicateur à cinq champs) environ 3,3 points (la moitié des items 2.1-1, 2.2-1, 2.2-2, 2.2-3, 2.3-1, 2.4-2 et 2.4-4, le quart de l'item 2.1-2) ; analyse des annexes et recommandations environ 9,7 points, soit 75 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, arrondies à 59 minutes.

---

### 2.1 – L'architecture des données des sites (4,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », entrepôt de données, lac de données, architecture hybride (*lakehouse*) et référentiel de données maîtres définis, puis trois propositions comparées selon quatre critères imposés et deux projets choisis et ordonnés sous contrainte de budget. Limites : aucun nom de produit, aucun modèle de données, aucune requête, aucun dimensionnement technique, aucun détail technique des échanges, aucun chiffrage du projet ; ni les technologies émergentes, ni le nettoyage à la demande vu du côté des métiers, ni le cahier des charges de l'application des agents, ni la gouvernance des consignes des sites (dossier 1).

**Annexes mobilisées** : annexe 2.1 (un site décrit dans quatre applications, sans identifiant commun ; 6 300 fiches de planification dont environ 500 sites fermés ou en double ; contrôle de 200 sites : 30 % d'adresses et 20 % de surfaces divergentes ; rapprochement manuel de cinq jours par mois ; 2 800 capteurs, environ deux millions de mesures par jour, environ vingt millions si les 2 600 sites des 300 grands clients étaient équipés ; zones nommées différemment ; trois besoins ; trois propositions ; deux projets seulement en 2029-2030) ; annexe 1.1 (5 800 sites, 2 300 clients, quarante clients pilotes équipés de capteurs, SI en quelques lignes, objectifs 1 et 3 de « CLAIRVESSE 2032 »).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Quatre architectures définies et rattachées au cas : entrepôt (orienté sujet, intégré, historisé, non volatile, pour l'analyse), lac (données brutes et variées, structure définie à la lecture, risque de « marécage »), architecture hybride (lac doté d'une couche structurée et gouvernée, interrogeable comme un entrepôt), référentiel de données maîtres (version unique et contrôlée des données partagées, identifiant, propriétaire, diffusion aux applications) | 1 |
| 2 | Comparaison des trois propositions selon les quatre critères imposés, chacun appliqué aux chiffres de l'annexe 2.1 (0,5 par critère : besoins servis, nature des données, qualité des données des sites, évolutivité) | 2 |
| 3 | Deux projets et leur ordre, justifiés : référentiel des sites et des clients en 2029, puis entrepôt de données en 2030, conçu pour évoluer vers une architecture hybride ; lac de données seul différé | 1 |
| 4 | Deux conditions de réussite appliquées au cas | 0,5 |

**Réponse attendue**

**Quatre architectures orientées données** (1 pt) (F07 § 1 et 6.2) :
- l'**entrepôt de données** est une base **orientée sujet, intégrée, historisée et non volatile**, alimentée à intervalles réguliers par les applications de gestion et organisée pour l'analyse (des faits mesurés, comme les heures ou les réclamations, analysés selon des axes, comme le site, le client ou le mois) : il sert le pilotage par des indicateurs stables et comparables dans le temps ;
- le **lac de données** stocke des données **brutes et hétérogènes** (mesures de capteurs, documents, photos), sans les retraiter, et ne leur donne une structure qu'au moment de leur lecture : il sert l'exploration et les analyses prédictives sur de gros volumes ; sans gouvernance (catalogue, finalités, responsables), il devient un « marécage » où personne ne retrouve ni ne croit les données ;
- l'**architecture hybride** (*lakehouse*) ajoute à un lac une couche de données **structurées, contrôlées et historisées**, interrogeable comme un entrepôt : sur une même plateforme, elle conserve les données brutes pour l'exploration et sert des indicateurs fiables pour le pilotage ;
- le **référentiel de données maîtres** (*Master Data Management*, gestion des données de référence, à ne pas confondre avec la gestion des terminaux mobiles) tient une **version unique et contrôlée** des données partagées et stables (ici les sites et les clients), avec un **identifiant commun** au groupe, des règles de rapprochement et un **propriétaire** qui la valide, et la **diffuse** à toutes les applications qui l'utilisent. Il ne produit ni historique ni analyse : il rend les autres architectures possibles.

**Comparaison des trois propositions selon les quatre critères** (2 pts, 0,5 par critère) :

| Critère | 1. Entrepôt de données | 2. Lac de données | 3. Référentiel des sites et des clients |
|---|---|---|---|
| **Besoins servis** | le tableau de bord mensuel des contrats et de la qualité (besoin 1) : c'est son rôle, et il supprimerait les cinq jours de rapprochement manuel ; il peut alimenter la vue unique du portail (besoin 3) ; il ne convient pas aux prévisions de passages, qui demandent les mesures fines | les prévisions de passages (besoin 2), par l'exploration des mesures brutes des capteurs ; il ne produit pas, à lui seul, un tableau de bord fiable ni une vue unique du site | aucun besoin directement, mais il conditionne la vue unique (besoin 3) et le rapprochement des contrats, des heures, des réclamations et des contrôles (besoin 1) : sans identifiant commun du site, aucune des deux autres propositions ne sait qu'il s'agit du même site |
| **Nature des données** | données structurées, nettoyées et agrégées : contrats, heures, réclamations, contrôles ; les passages y entreraient agrégés par zone et par jour | données brutes, continues et volumineuses (environ deux millions de mesures par jour), et hétérogènes (photos des contrôles) | données peu volumineuses mais critiques et partagées par quatre applications : 5 800 sites et 2 300 clients, avec leur adresse, leurs surfaces et leurs zones |
| **Qualité des données des sites** | ne la règle pas : il chargerait quatre descriptions divergentes (30 % d'adresses, 20 % de surfaces) ou reproduirait le rapprochement manuel du contrôleur de gestion dans ses règles de chargement | l'aggrave : il versera toutes les versions d'un même site et des zones aux noms différents, sans dire laquelle est juste | c'est sa raison d'être : une description de référence validée par un responsable, les 500 sites fermés ou en double écartés, les zones nommées comme dans les consignes, la correction faite une fois et diffusée partout |
| **Évolutivité** | s'étend à de nouvelles sources structurées et aux passages agrégés, mais n'est pas fait pour stocker vingt millions de mesures brutes par jour | absorbe la croissance des capteurs (de deux à vingt millions de mesures par jour) si le nettoyage à la demande s'étend aux 300 grands clients ; sans référentiel ni gouvernance, plus il grossit, moins il est exploitable | indispensable quel que soit l'avenir : chaque nouveau site, chaque zone et chaque capteur s'y rattachent ; il sert de socle à un entrepôt, à un lac ou à une architecture hybride |

**Recommandation : deux projets, dans cet ordre** (1 pt) :
1. **En 2029, le référentiel des sites et des clients** : c'est le préalable des trois besoins. Il attribue un identifiant unique à chacun des 5 800 sites et des 2 300 clients, fixe une description de référence (adresse d'intervention, surfaces, zones, client, contrat) et la diffuse au PGI, au logiciel de planification, au portail et à la plateforme des capteurs. Il porte peu de volume, il fait vite gagner en qualité (les écarts d'adresses et de surfaces faussent les plannings et les contrats) et il prépare l'extension du nettoyage à la demande : chaque capteur sera rattaché à une zone d'un site de référence.
2. **En 2030, l'entrepôt de données**, alimenté chaque nuit par les applications à partir des identifiants du référentiel : il produit le tableau de bord mensuel des contrats et de la qualité (besoin 1) et alimente, avec le référentiel, la vue unique du site dans le portail (besoin 3) ; il reçoit les passages agrégés par zone et par jour. Il est conçu pour **évoluer vers une architecture hybride** : quand le nettoyage à la demande s'étendra aux grands clients (environ vingt millions de mesures par jour), une zone de données brutes gouvernée s'y ajoutera pour les prévisions.
3. **Le lac de données seul est différé** : avec quarante clients pilotes, les mesures restent gérables, et le pilote peut continuer avec la plateforme de la jeune entreprise ; un lac lancé avant le référentiel et sans gouvernance empilerait des données que personne ne sait rapprocher. Les architectures se complètent plus qu'elles ne s'opposent : c'est l'ordre qui fait la valeur.

**Deux conditions de réussite** (0,5 pt), parmi :
- des **propriétaires des données des sites et des clients nommés dans les métiers** (par exemple la directrice des opérations pour la description des sites, le directeur commercial pour les clients et les contrats), et une règle simple : un site est créé d'abord dans le référentiel, qui lui donne son identifiant, puis dans les autres applications, y compris les deux outils de planification régionaux ;
- une **reprise initiale** des 6 300 fiches de planification et des contrats du PGI, avec une description validée sur le terrain par les chefs d'équipe (adresse, surfaces, zones) et les sites fermés ou en double écartés ;
- la **maîtrise des données brutes des capteurs** : un accès garanti, dans un format exploitable, aux mesures conservées sur la plateforme de la jeune entreprise, pour préparer l'architecture hybride ;
- une **gouvernance des données** (rôles, règles de qualité, catalogue : question 2.3) et des utilisateurs (contrôleur de gestion, responsable de la qualité) associés à la définition des indicateurs du tableau de bord.

**Réponses tolérées**
- Second projet présenté directement comme une architecture hybride (*lakehouse*), si le référentiel reste le premier projet et si le candidat justifie ce choix par l'extension du nettoyage à la demande et prévoit sa gouvernance.
- Référentiel en 2029, puis lac de données gouverné (catalogue, responsables, rattachement de chaque mesure à une zone d'un site de référence) en 2030, si le candidat le justifie par l'objectif 1 du plan et le besoin 2, et indique comment le tableau de bord mensuel sera produit entre-temps : 0,5 point sur 1 pour l'item 3 (1 point si le lac est conçu pour recevoir une couche structurée qui produira ce tableau de bord).
- Référentiel limité d'abord aux sites, les clients venant ensuite, si l'ordre est justifié.
- Comparaison présentée en texte plutôt qu'en tableau, ou schéma en couches (sources, référentiel, entrepôt, restitution) lisible (`JUR-T10`), si les quatre critères sont appliqués aux trois propositions.
- Autres conditions de réussite pertinentes (sponsor de la direction générale, essai sur une agence avant la généralisation), si elles sont appliquées au cas.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`), ou *présentés comme des substituts* : ils servent des besoins différents.
- *Référentiel de données maîtres confondu avec la gestion des terminaux mobiles* (`ET-13`) : le sigle s'écrit en toutes lettres.
- *Recommandation d'un outil ou d'un produit* au lieu d'une architecture (`ET-05`, `JUR-D02`).
- *Lac de données recommandé en premier* « parce qu'il peut tout recevoir », sans traiter les écarts d'adresses et de surfaces : il aggrave le problème.
- *Critères génériques* sans les chiffres de l'annexe (30 % et 20 % d'écarts, deux puis vingt millions de mesures par jour, 5 800 sites) (`JUR-T03`, `JUR-T08`).
- *Modèle de données ou dimensionnement technique développés* : exclus par l'énoncé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt de données, lac de données, architecture hybride, référentiel de données maîtres | définitions et critères de choix | F07 § 1 et 6.2 ; périmètre `2.1.c` | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines « données de référence et données maîtres » et « entrepôts de données et informatique décisionnelle » | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |

---

### 2.2 – Les graphiques et les conclusions du comité qualité (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », critique d'un camembert en trois dimensions, de barres à l'axe tronqué et d'une courbe à deux échelles, choix de représentations adaptées, biais d'ancrage, de sélection et de confirmation, diagnostic relié aux décisions du comité. Limites : aucun calcul statistique, aucune requête, aucune manipulation d'outil ; ni chaîne de traitement d'un taux, ni outil décisionnel ; les indicateurs de la qualité ne sont pas des données de durabilité (dossier 3).

**Annexes mobilisées** : annexe 2.2 (trois graphiques ; heures facturées 3,45 puis 3,55 millions, + 3 % ; réclamations 1 000 puis 1 200, + 20 %, dont 200 signalements par code depuis octobre 2028 ; réclamations pour 10 000 heures environ 2,9 puis 3,4 ; conformité des contrôles réguliers 92 % aux deux trimestres ; par direction : 35 %, 25 %, 20 % et 20 % des réclamations, mais 3, 4, 3 et 4 réclamations pour 10 000 heures ; série de la direction Sud-Est de 91 % à 92 % sauf 94 % au deuxième trimestre 2027, trimestre de contrôles annoncés ; 150 contrôles inopinés sur des sites choisis parmi les 600 sites signalés, 80 % ; trois conclusions du comité) ; annexe 1.1 (5 800 sites, quatre directions régionales, objectif 1 de « CLAIRVESSE 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Une critique par graphique : camembert en trois dimensions (perspective, valeurs non rapportées à l'activité, aucune évolution) ; barres à l'axe tronqué (écart grossi, deux trimestres choisis) ; courbe à deux échelles (échelles arbitraires, relation suggérée, rupture de série cachée) | 1 |
| 2 | Une représentation adaptée par graphique : barres triées du taux de réclamations pour 10 000 heures par direction ; courbe de la série trimestrielle de la direction Sud-Est avec le groupe ; courbe unique du taux pour 10 000 heures, axe à zéro, rupture d'octobre 2028 signalée et canaux distingués | 1 |
| 3 | Deux biais nommés et expliqués avec les chiffres : ancrage sur le trimestre exceptionnel de 2027 (direction Sud-Est) ; biais de sélection des contrôles inopinés, qui nourrit un biais de confirmation | 1 |
| 4 | Diagnostic argumenté : qualité stable (92 %, Sud-Est dans sa plage habituelle) ; hausse des réclamations due au nouveau canal ; Sud-Est et Nord-Est à 4 pour 10 000 heures contre 3, à analyser ; conséquences pour les décisions du comité | 1 |

**Réponse attendue**

Une représentation visuelle doit **montrer le message sans le déformer**, avec sa référence (évolution, cible, comparaison à l'activité) ; le diagnostic, lui, se fonde sur toutes les données disponibles et se relie aux décisions à prendre (F08 § 5).

**Critique et représentation adaptée de chaque graphique** (1 pt pour les critiques, 1 pt pour les représentations) :

| Graphique | Critique | Représentation adaptée |
|---|---|---|
| **1. Camembert en trois dimensions des réclamations par direction** | la perspective et l'inclinaison grossissent la part placée au premier plan, en rouge vif, celle du Sud-Ouest ; un camembert compare mal quatre catégories ; surtout, les parts sont des **valeurs absolues non rapportées à l'activité** : la direction Sud-Ouest a le plus de réclamations (35 %) parce qu'elle a le plus de sites (2 000) et d'heures (1,40 million) ; rapportée aux heures, elle est à 3 réclamations pour 10 000 heures, comme l'Ouest, contre 4 pour le Sud-Est et le Nord-Est ; aucune évolution n'est montrée | des **barres horizontales triées** du nombre de réclamations pour 10 000 heures facturées par direction, à plat, axe partant de zéro, avec le même trimestre de 2028 en barre voisine et la moyenne du groupe (environ 3,4) en repère |
| **2. Barres à l'axe tronqué de la direction Sud-Est** | l'axe commence à 90 % : un écart de 3 points donne une barre quatre fois plus haute que l'autre ; **deux trimestres seulement**, dont le meilleur de la série, sont choisis parmi neuf ; ni le nombre de contrôles, ni le taux du groupe, ni la cible ne sont montrés | une **courbe des neuf trimestres** de 2027 à 2029 de la direction Sud-Est, avec la courbe du groupe et la cible, valeurs affichées ; un axe resserré est admis pour une courbe s'il est signalé et identique pour les quatre directions (des barres, elles, partent de zéro) ; le deuxième trimestre 2027 est annoté (contrôles annoncés) |
| **3. Courbe à deux échelles** | chaque axe a une échelle choisie librement (320 à 410 pour les réclamations, 0 à 1,5 million pour les heures) : l'axe de gauche, resserré, fait traverser presque tout le cadre à une hausse de 20 %, tandis que l'axe de droite, partant de zéro, rend plate une hausse de 3 % ; les deux pentes ne sont pas comparables ; le titre (« explosent ») et la superposition suggèrent une relation entre les deux courbes, ce qui n'est pas démontré ; la **rupture de série** d'octobre 2028 (ouverture des signalements par code dans les sanitaires) est cachée, alors que la hausse part de là | une **seule courbe mensuelle** du nombre de réclamations pour 10 000 heures facturées, axe partant de zéro, avec un trait vertical en octobre 2028 et les réclamations **séparées par canal** (portail et clients d'un côté, signalements par code de l'autre) ; à défaut, deux graphiques distincts sur le même axe des temps, ou deux séries en base 100 |

**Les deux biais des conclusions du comité** (1 pt) :
- **un biais d'ancrage** (« la direction Sud-Est s'effondre ») : le comité juge le taux de 2029 par rapport au premier chiffre retenu, les 94 % du deuxième trimestre 2027, un trimestre **exceptionnel**, le seul de la série au-dessus de 92 %, où les contrôles avaient été annoncés à l'avance. La série complète montre 91 % ou 92 % chaque trimestre : 91 % au premier trimestre 2029 est le niveau habituel de la direction (déjà 91 % aux premiers trimestres 2027 et 2028). Rien ne justifie un « plan de redressement » fondé sur la perte de 94 % ;
- **un biais de sélection qui nourrit un biais de confirmation** (« les nouveaux contrôles confirment ce que nous pensions ») : les 150 contrôles inopinés n'ont porté que sur des sites choisis parmi les 600 sites qui avaient reçu au moins trois réclamations en 2028, donc sur les sites déjà connus pour leurs difficultés. Leur taux de 80 % décrit ces sites, pas le groupe : l'extrapoler « partout » revient à ne retenir que ce qui conforte l'idée de départ. L'écart avec les 92 % des contrôles réguliers peut aussi tenir à la méthode (inopinés par l'équipe qualité contre contrôles des chefs d'équipe sur leurs propres sites) ; on ne peut pas faire la part des deux sans tirer des sites au hasard.

**Un diagnostic argumenté de la qualité au premier trimestre 2029** (1 pt) :
- **la qualité mesurée par les contrôles est stable** : 92 % de conformité au groupe, comme au premier trimestre 2028 ; la direction Sud-Est reste dans sa plage habituelle (91 % à 92 %), un point sous le groupe ;
- **la hausse des réclamations vient surtout d'un nouveau canal** : de 1 000 à 1 200 (+ 20 %), mais les 200 réclamations supplémentaires sont exactement les signalements par code ouverts en octobre 2028 ; hors ce canal, on compte 1 000 réclamations, comme un an plus tôt, pour 3 % d'heures facturées en plus. La série a changé de définition : la hausse traduit d'abord une meilleure écoute des occupants, et ces signalements sont une information utile, pas une dégradation prouvée ;
- **rapportées à l'activité, deux directions se distinguent** : le Sud-Est et le Nord-Est comptent 4 réclamations pour 10 000 heures, contre 3 pour le Sud-Ouest et l'Ouest. C'est un signal à analyser (types de sites, nature des réclamations, part des signalements par code), sans conclure à une cause : une corrélation n'est pas une causalité (`ET-26`) ;
- **les 600 sites signalés posent un vrai problème** : 80 % de conformité sur ceux qui ont été contrôlés justifie un plan d'action ciblé sur ces sites, et une vérification de la fiabilité des contrôles réguliers ;
- **conséquences pour le comité** : ne pas demander de plan de redressement à la direction Sud-Est sur la base de 94 % ; ne pas doubler les contrôles partout, mais faire des contrôles inopinés sur des sites **tirés au hasard** dans les quatre directions, à côté du plan d'action sur les sites signalés ; suivre les réclamations pour 10 000 heures par canal. Une mesure fiable de la qualité est la condition pour proposer le nettoyage à la demande à tous les grands clients (objectif 1 du plan) : il faudra montrer que l'ajustement à l'usage ne dégrade pas le service (`JUR-D06`).

**Réponses tolérées**
- Biais d'ancrage présenté aussi comme une sélection du point de comparaison (« le meilleur trimestre choisi comme référence »), s'il est relié au trimestre exceptionnel de 2027.
- Biais de confirmation présenté seul, si le candidat explique que l'échantillon des contrôles inopinés n'est pas représentatif.
- Pour le graphique 1, carte des quatre directions en taux pour 10 000 heures (et non en valeurs absolues), ou barres groupées 2028 et 2029.
- Pour le graphique 3, réclamations rapportées au nombre de sites plutôt qu'aux heures, si le choix est justifié.
- Diagnostic qui retient aussi une légère dégradation à surveiller (réclamations pour 10 000 heures de 2,9 à 3,4), si le candidat montre qu'elle tient au nouveau canal.

**Erreurs fréquentes**
- *Graphique lu sans ses biais*, *corrélation présentée comme causalité* entre heures et réclamations (`ET-26`).
- *Conclusion du comité reprise sans examen* (« la qualité se dégrade partout ») (`JUR-D06`).
- *Critique de forme seule* (couleurs, trois dimensions) sans le défaut de fond : valeurs absolues non rapportées à l'activité, rupture de série, trimestre de référence exceptionnel.
- *Calcul statistique développé* (test, intervalle de confiance) : exclu par l'énoncé ; la démarche se décrit.
- *Diagnostic sans les chiffres de l'annexe* ou sans conséquence pour la décision (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Choix et critique d'un graphique ; axe tronqué ; double axe ; trois dimensions ; valeurs absolues et taux | règles de représentation | F08 § 5 | notion de cours |
| Biais d'ancrage, de sélection, de confirmation ; corrélation et causalité | lecture critique et diagnostic | F08 § 5 ; périmètre `2.2.e` | notion de cours |

---

### 2.3 – La gouvernance stratégique de la donnée (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée à un projet de charte de la donnée insuffisant : instances, rôles (propriétaire, intendant), puis un principe par enjeu. Limites : RGPD et Data Act en principe d'après l'annexe 2.5, sans base légale à déterminer, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucune analyse juridique ; aucune évaluation financière des données ; rôles illustratifs, non normatifs ; aucune mesure technique de sécurité ni audit de la chaîne pointage – paie (dossier 3) ; ni organisation de la DSI, ni gouvernance des consignes des sites (dossier 1).

**Annexes mobilisées** : annexe 2.3 (projet de charte en cinq articles : données qui « appartiennent à la DSI », usage libre, conservation sans limite, protection par des moyens techniques, demandes extérieures soumises à la présidente ; aucun responsable métier ; rien sur la qualité ; pointages géolocalisés conservés depuis 2025 et demande d'un chef d'équipe ; trois clients qui veulent acheter des tableaux de bord d'occupation, comparaison demandée avec les autres clients, petits bureaux ; 140 tableurs régionaux sans sauvegarde et planning perdu en février 2029) ; annexe 2.5 (RGPD, Data Act, DAMA-DMBOK) ; annexe 2.1 (écarts d'adresses et de surfaces) ; annexe 1.1 (application de pointage, capteurs des quarante clients pilotes, objectif 3 de « CLAIRVESSE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance stratégique de la donnée définie et distinguée de la gestion technique ; article 1 critiqué ; instances et rôles appliqués : comité de la donnée, propriétaires dans les métiers, intendants, DSI dépositaire, délégué à la protection des données | 0,5 |
| 2 | Qualité et sécurité : un principe appliqué pour chacune (description de référence, règles et mesure de la qualité, correction à la source ; classement, accès selon le besoin décidé par le propriétaire, tableurs régionaux sauvegardés) | 0,5 |
| 3 | Conformité et cycle de vie : un principe appliqué pour chacune (finalité des positions de pointage, demande du chef d'équipe écartée, registre, petits bureaux ; durées par catégorie au lieu de « sans limite », archivage, suppression) | 0,5 |
| 4 | Valorisation : principe de partage appliqué aux trois clients (données de leurs seuls locaux, agrégées, aucune donnée d'un autre client identifiable, décision du comité), avec un regard critique | 0,5 |

**Réponse attendue**

**La gouvernance, les instances et les rôles** (0,5 pt) : la gouvernance stratégique de la donnée est l'ensemble des **instances, des rôles, des règles et des décisions** qui font des données un actif maîtrisé au service de la stratégie : qui définit une donnée, en garantit la qualité, en autorise l'usage et le partage, la protège et décide de sa durée de vie (F07 § 8 ; le DAMA-DMBOK place la gouvernance au centre de ses onze domaines, annexe 2.5). Elle ne se confond pas avec la **gestion technique** des données (stockage, sauvegarde, exploitation), qui revient à la DSI. L'article 1 du projet (« les données appartiennent à la DSI ») fait cette confusion : la DSI est **dépositaire** des données, pas leur responsable ; le sens et la qualité d'une donnée relèvent du métier qui la produit et l'utilise ; et les données personnelles des agents ne sont la « propriété » de personne. L'article 5, qui renvoie toute demande à la présidente, crée un goulet sans critère. Instances et rôles (illustratifs, F07 § 8.1) :
- un **comité de la donnée**, réuni chaque trimestre et présidé par le directeur général adjoint chargé des fonctions support, sponsor de la démarche, avec les propriétaires, le directeur des systèmes d'information, la responsable de la qualité et le délégué à la protection des données : il adopte la charte et les politiques (qualité, accès, partage, conservation), arbitre les conflits (quelle surface fait foi ?) et les demandes extérieures (les trois clients), et suit des indicateurs de qualité des données ;
- des **propriétaires des données dans les métiers** : la directrice des opérations pour la description des sites et les données des capteurs, le directeur commercial pour les clients et les contrats, la responsable de la qualité pour les contrôles et les réclamations, le directeur des ressources humaines pour les données des agents (plannings, pointages) ; chacun fixe les définitions, les règles de qualité et les droits d'accès de son domaine ;
- des **intendants des données** : par exemple un planificateur référent par direction régionale pour les données des sites, et un intendant à l'équipe qualité ; ils tiennent la description de référence, contrôlent, corrigent et forment au quotidien ;
- le **directeur des systèmes d'information**, dépositaire : outils, référentiel, sauvegardes, mise en œuvre des droits décidés par les propriétaires ;
- le **délégué à la protection des données** (ou, à défaut, un référent des données personnelles), qui conseille sur les données personnelles et aide les métiers à tenir le registre des traitements (F15 § 1 et 2).

**Un principe de la charte par enjeu, appliqué au cas** :
- **Qualité** (0,5 pt avec la sécurité) : « chaque donnée partagée a une **description de référence et un propriétaire** ; elle est corrigée à la source et sa qualité est mesurée ». Appliqué aux sites : l'adresse et les surfaces de référence sont validées par le propriétaire dans le référentiel (question 2.1) et diffusées partout ; des règles fixent quand une donnée est complète, exacte, unique et à jour (F07 § 8.3) ; la part des sites dont l'adresse et la surface concordent entre applications (70 % et 80 % dans l'échantillon de l'annexe 2.1) est suivie par le comité.
- **Sécurité** : « chaque donnée est **classée selon sa sensibilité** ; son accès est accordé selon le besoin par son propriétaire, et toute donnée utile est sauvegardée ». L'article 2 (« chaque salarié peut utiliser les données dont il a besoin ») ne dit pas qui en juge ; l'article 4 réduit la sécurité à des moyens techniques de la DSI, alors qu'elle commence par des règles et des responsabilités. Appliqué au cas : les 140 tableurs régionaux sont recensés, puis rapatriés dans un espace partagé et sauvegardé ou dans le logiciel de planification ; les droits sont revus chaque année par les propriétaires.
- **Conformité** (0,5 pt avec le cycle de vie) : « une donnée personnelle n'est collectée et utilisée que pour une **finalité déterminée**, limitée au nécessaire et inscrite au **registre** des traitements » (RGPD, en principe, annexe 2.5). Appliqué au cas : les positions enregistrées au pointage servent à attester l'arrivée et le départ sur le site pour la paie, pas à suivre les trajets d'une agente ; la demande du chef d'équipe relève d'une autre finalité, la surveillance, et ne peut pas être satisfaite sans décision du propriétaire et avis du délégué ; l'accès aux positions est réservé à quelques personnes. Les capteurs comptent des passages sans identifier personne, mais dans un bureau d'une ou deux personnes, le comptage révèle la présence d'une personne : ces zones sont regroupées ou exclues des restitutions (protection dès la conception, F15 § 4).
- **Cycle de vie** : « chaque catégorie de données a une **durée de conservation**, fixée par son propriétaire avec le délégué, au terme de laquelle elle est archivée ou supprimée ». L'article 3 (« sans limite de durée ») contredit le principe de conservation limitée de l'annexe 2.5. Les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4) : les positions de pointage sont conservées le temps d'établir la paie et de traiter les contestations, puis supprimées (seules les heures restent) ; les mesures brutes des capteurs sont agrégées par zone et par jour au bout de quelques mois ; les fiches des 500 sites fermés ou en double sont archivées ; les purges sont programmées et tracées.
- **Valorisation** (0,5 pt) : « les données servent d'abord le **service rendu aux clients** et l'organisation ; tout partage extérieur suit une **politique adoptée par le comité de la donnée** ». Appliqué aux trois clients : un tableau de bord de l'occupation peut devenir un service, mais chaque client ne voit **que les données de ses propres locaux**, agrégées par zone et par jour, sans les petits bureaux ; la comparaison avec « les autres clients équipés » n'est possible que sous la forme de moyennes anonymes, avec l'accord des clients concernés, sinon elle est refusée : les données d'occupation d'un client renseignent sur son activité. Le Data Act prévoit, en principe, l'accès de l'utilisateur d'un produit connecté aux données générées par son utilisation (annexe 2.5) : la charte prévoit de préciser avec chaque client, dans son contrat, l'accès aux données de ses locaux, sans analyse juridique. La valorisation s'apprécie de façon critique : la valeur première des capteurs est interne (plannings du nettoyage à la demande), et la confiance des clients vaut plus que la vente de quelques tableaux de bord (F07 § 8.6).

**Réponses tolérées**
- Propriétaire des données des sites confié au directeur commercial, ou propriétaire des pointages confié au responsable de la paie, si le choix est justifié et reste dans les métiers.
- Comité de la donnée présidé par la présidente-directrice générale, ou responsable des données (*Chief Data Officer*) proposé, présenté comme illustratif et non obligatoire.
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Demande des trois clients refusée en l'état, si le candidat propose un cadre de partage pour la suite et le justifie par l'immaturité de la gouvernance.

**Erreurs fréquentes**
- *Gouvernance confondue avec la gestion courante du service des SI*, ou *réduite à la conformité au RGPD* ou *à un outil* : elle couvre aussi la qualité, la valeur et la durée de vie, et elle repose sur des rôles dans les métiers (`JUR-G10`).
- *Délégué à la protection des données présenté comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Sécurité réduite à une liste d'outils techniques* : la charte fixe des principes et des responsabilités, pas des mesures techniques.
- *Vente des données acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions, clauses) : hors du champ de l'UE 5 et exclue par l'énoncé.
- *Principes génériques* sans les situations de l'annexe 2.3 (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, conservation limitée, sécurité, registre des traitements, délégué à la protection des données, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès de l'utilisateur d'un produit connecté aux données générées par son utilisation, en principe | `data_act` ; F07 § 8.5 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Qualité, cycle de vie ; valeur et monétisation critique | dimensions de la qualité ; création, stockage, usage, archivage, suppression | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.4 – La revue du reporting de la DSI (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », critique du reporting mensuel de la DSI au comité exécutif, revue selon la roue de Deming, revue des cibles et un indicateur à cinq champs. Limites : aucune analyse d'écarts, aucun calcul de coût ; pas de construction d'un tableau de bord complet ; ni l'organisation de la DSI, ni les engagements contractuels de l'éditeur de planification et de paie (dossier 1) ; ni l'audit de la chaîne pointage – paie, ni les données de durabilité (dossier 3).

**Annexes mobilisées** : annexe 2.4 (extrait de 6 des 25 indicateurs : tickets, disponibilité des serveurs du siège 99,8 %, stockage, postes, pages imprimées ; indicateurs inchangés depuis 2022, sans cible, commentaire ni responsable ; douze pages ; envoi le 15 du mois suivant, aucune réunion, deux lecteurs sur neuf ; interruption de dix heures du service en ligne le 27 mars et paie versée avec deux jours de retard, absentes du reporting ; rien sur les projets, les utilisateurs, la qualité des données ni l'impact environnemental ; remarques de la présidente, du directeur financier, de la directrice des opérations et du DSI) ; annexe 2.5 (roue de Deming) ; annexe 1.1 (SI en quelques lignes, objectifs de « CLAIRVESSE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois faiblesses tirées de l'annexe 2.4, chacune avec ses chiffres (indicateurs techniques figés sans lien avec le plan ; ni cible, ni commentaire, ni responsable ; mesure de l'infrastructure et non du service rendu ; aucun usage) | 1 |
| 2 | Roue de Deming définie et appliquée, une action par étape (planifier, faire, vérifier, agir) | 0,5 |
| 3 | Revue des cibles : fixées avec chaque indicateur, à partir du réalisé et du plan, validées par le comité exécutif, assorties de seuils d'alerte et de responsables, revues chaque année et quand le contexte change | 0,5 |
| 4 | Un indicateur complet (formule, source, fréquence, cible, axe), relié aux constats | 0,5 |

**Réponse attendue**

**Trois faiblesses** (1 pt) parmi :
1. **Des indicateurs techniques, figés et sans lien avec la stratégie** : les 25 indicateurs, choisis en 2022 par le service des systèmes d'information et jamais revus, décrivent ses outils (tickets, serveurs, stockage, pages imprimées) ; rien ne dit si le SI sert les objectifs de « CLAIRVESSE 2032 » : aucun indicateur sur l'avancement des projets du plan, la satisfaction des utilisateurs, la qualité des données ou l'impact environnemental du SI (F09 § 4.1 ; `ET-18`).
2. **Des chiffres sans repère** : ni cible, ni commentaire, ni responsable, ni évolution ; douze pages de tableaux où l'on ne sait « jamais si c'est bien ou mal » (le directeur financier). Un tableau de bord est un ensemble restreint d'indicateurs choisis pour décider, avec des cibles et des commentaires (F08 § 3).
3. **Une mesure de l'infrastructure, pas du service rendu** : le reporting affiche 99,8 % de disponibilité des serveurs du siège le mois où le service en ligne de planification et de paie a été interrompu dix heures et où la paie a été versée avec deux jours de retard ; il ne mesure que ce que la DSI héberge, pas ce que vivent les utilisateurs.
4. **Un reporting sans usage** : envoyé par courriel le 15 du mois suivant, il n'est examiné dans aucune réunion et deux membres sur neuf seulement le lisent ; aucune décision n'en sort, et personne n'a dit à la DSI ce que le comité attendait.

**Une démarche d'amélioration continue fondée sur la roue de Deming** (0,5 pt) : la roue de Deming est une boucle d'amélioration continue en quatre étapes, planifier, faire, vérifier, agir (annexe 2.5) ; appliquée à un dispositif de pilotage, elle revoit régulièrement ses indicateurs, ses cibles et leur usage (F09 § 4.3). Une action par étape :
- **planifier** : avec les membres du comité exécutif, partir des quatre objectifs du plan et des décisions que le comité doit prendre ; retenir une dizaine d'indicateurs au plus, répartis entre les axes d'un tableau de bord du SI (utilisateurs, processus, projets et apprentissage, finances, avec des indicateurs environnementaux et sociaux intégrés), chacun avec sa définition, sa source, son responsable et sa cible ; deux pages au plus, avec des graphiques d'évolution ;
- **faire** : produire le tableau de bord chaque mois, avec un commentaire du directeur des systèmes d'information sur chaque indicateur hors cible et les incidents majeurs du mois (comme celui du 27 mars) ; l'inscrire à l'ordre du jour du comité exécutif, quinze minutes par mois, où des actions sont décidées et suivies ;
- **vérifier** : chaque trimestre, mesurer l'usage du tableau de bord (indicateurs discutés, décisions prises, actions menées) et la fiabilité de ses données, et interroger les membres du comité ;
- **agir** : supprimer les indicateurs qui ne servent à aucune décision, en ajouter si un besoin apparaît, revoir les définitions et les cibles ; une revue complète chaque année, en janvier, avec les priorités du plan, relance la boucle.

**La revue des cibles** (0,5 pt) : chaque indicateur reçoit une **cible datée**, proposée par son responsable (la DSI avec le métier concerné) et **validée par le comité exécutif**, avec un **seuil d'alerte** ; elle part du **réalisé de l'année précédente**, du **besoin des utilisateurs** (par exemple, aucune interruption pendant les jours de calcul de la paie) et de la **trajectoire du plan** (jalons des projets) ; elle est différenciée selon la criticité des applications plutôt qu'uniforme ; elle est **revue chaque année** et aussi quand le contexte change (nouveau service en ligne, extension du nettoyage à la demande) ; une cible toujours atteinte est relevée ou remplacée, une cible jamais atteinte est réexaminée avec ses causes.

**Un indicateur complet** (0,5 pt), par exemple :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| processus | Disponibilité des applications critiques vue par les utilisateurs | heures de disponibilité des applications critiques (planification et paie, PGI, application de pointage, portail des clients) pendant leurs plages d'utilisation / heures d'utilisation prévues × 100, chaque interruption comptée de son début à son rétablissement pour les utilisateurs, quel que soit l'hébergement | supervision des applications, y compris les services en ligne, et tickets d'incident de l'assistance | mensuelle, présentée au comité exécutif avec les incidents majeurs du mois | au moins 99,5 % par application et par mois, et aucune interruption de plus d'une heure pendant les jours de calcul de la paie ; cible revue chaque année | 99,8 % de disponibilité des serveurs affichés le mois d'une interruption de dix heures du service de paie |

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : part des jalons des projets du plan tenus à la date prévue (apprentissage) ; satisfaction des utilisateurs des agences et des chefs d'équipe, note moyenne d'une enquête trimestrielle (client) ; part des sites dont l'adresse et la surface concordent entre applications (processus) ; délai moyen de résolution des incidents des agences (client).
- Axe « client » ou « utilisateurs » pour la disponibilité vue par les utilisateurs, si le choix est justifié.
- Revue complète semestrielle au lieu d'annuelle, si elle reste liée à une mesure de l'usage.
- Cycle d'amélioration continue présenté sous son sigle anglais, s'il comporte les quatre étapes appliquées.

**Erreurs fréquentes**
- *Indicateurs génériques* ou *tableau de bord limité aux indicateurs techniques* (`ET-18`), *sans les cinq champs* ni justification (`JUR-A02`).
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts développée* : exclue par l'énoncé.
- *Question traitée comme une réorganisation de la DSI* : le reporting est un outil de pilotage.
- *Faiblesses citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Roue de Deming : planifier, faire, vérifier, agir | amélioration continue d'un dispositif de pilotage | F09 § 4.3 ; annexe 2.5 | notion de cours |
| Tableau de bord du SI, axes, indicateurs à cinq champs, critique d'un reporting et revue des cibles | structure, revue | F08 § 3 ; F09 § 4.1 à 4.3 | notion de cours |
