# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 113 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire : dictionnaire de données, données de référence, métadonnées ; § 6.2, référentiel de données de référence ; § 7, interopérabilité ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie et archivage ; § 8.5, souveraineté, portabilité et Data Act ; § 8.6, valeur des données et donnée comme actif), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, tableau de bord et indicateurs ; § 5, biais et corrélation ; § 6, outils décisionnels et libre-service ; § 7, pièges), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI, structure des dépenses, coûts cachés, ratio de cadrage ; § 4, tableau de bord et indicateurs à cinq champs ; § 7, benchmark fictif), F15 RGPD opérationnel (§ 4, protection des données dès la conception), `erreurs_types.md`, le glossaire et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données de référence du patrimoine | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 4 |
| 2.2 La vacance et l'outil décisionnel en libre-service | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.3 Le patrimoine immatériel des données du patrimoine | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques | 2,5 |
| 2.4 Le pilotage des coûts du système d'information | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2,5 |
| **Dossier 2 – Organiser, analyser et valoriser les données et piloter les coûts du système d'information** |  | **13** |

Répartition indicative : connaissances (dimensions de la qualité des données, données de référence, propriétaire et intendant, dictionnaire de données, cycle de vie, informatique décisionnelle en libre-service, corrélation et causalité, patrimoine immatériel, valeur d'usage et valeur d'échange, structure des dépenses du SI, indicateur à cinq champs) environ 3,5 points (la moitié des items 2.1-2, 2.1-4 et 2.1-5, l'item 2.2-3, la moitié des items 2.3-1 et 2.3-2, et la part de définition des items 2.2-2, 2.4-1 et 2.4-3) ; analyse des annexes et recommandations environ 9,5 points, soit 73 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les données de référence du patrimoine (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », et `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », appliqués aux données du patrimoine (résidences, logements, équipements) tenues dans quatre sources qui se contredisent. Limites : aucun modèle de données (ni modèle conceptuel, ni modèle relationnel), aucune requête, aucun schéma XML ni détail technique des échanges ; l'architecture cible en zones n'est pas en cause (dossier 1) : la question organise les données de référence, pas les applications ; aucun droit de la construction ni des diagnostics : l'étiquette énergétique n'est qu'une donnée à gérer.

**Annexes mobilisées** : annexe 2.1 (11 000, 11 150 et 11 300 logements actifs selon la source ; 150 logements démolis ou vendus encore actifs ; quatre identifiants sans table de correspondance ; environ 150 logements en double dans le logiciel des interventions ; surfaces différentes pour environ 600 logements rénovés depuis 2025 ; étiquettes d'avant travaux pour les 350 logements rénovés en 2027 ; 300 chaudières et 20 ascenseurs de plus dans le logiciel des interventions ; aucun responsable ; maquettes et capteurs envisagés ; conclusion de Mme TORVESSAC) ; annexe 1.1 (11 000 logements dans 380 résidences, applications de l'office, BAILORNE, plan « Talmarène Habitat 2032 ») ; annexe 2.5 (ISO/IEC 25012, DAMA-DMBOK, RGPD).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois défauts tirés de l'annexe 2.1, chacun rattaché à une dimension de la qualité et assorti de sa conséquence (logements sortis encore actifs : exactitude et actualité ; identifiants différents et doublons : unicité et cohérence ; surfaces et étiquettes divergentes ou périmées : cohérence, actualité, complétude ; équipements comptés deux fois : unicité ; aucun responsable) ; 0,5 pt par défaut | 1,5 |
| 2 | Données de référence définies et organisation proposée : identifiant unique du logement (et de la résidence, de l'équipement), attribué une fois, jamais réutilisé, avec table de correspondance des anciens identifiants ; outil de gestion du patrimoine comme application maîtresse | 0,5 |
| 3 | Circulation vers les autres applications sans ressaisie (progiciel, logiciel des interventions, maquettes, capteurs) et mise à jour après rénovation par un circuit validé ; responsables : propriétaire (direction du patrimoine) et intendant des données, rôle de la DSI | 0,5 |
| 4 | Dictionnaire de données défini et quatre entrées complètes pour l'objet « logement » (définition, format, règle de contrôle, source, propriétaire) ; 0,5 pt pour deux entrées complètes et appliquées au cas, 1 pt pour quatre | 1 |
| 5 | Cycle de vie de l'objet « logement » de la création à la sortie et à l'archivage, avec les statuts, les événements qui les déclenchent et la règle de clôture dans toutes les applications | 0,5 |

**Réponse attendue**

**Trois défauts** (1,5 pt, 0,5 par défaut rattaché à une dimension de la qualité et appliqué) parmi :
1. **Des logements sortis du patrimoine encore actifs** (*exactitude* et *actualité*) : les 120 logements de la résidence démolie en 2026 et les 30 logements vendus restent actifs dans le progiciel et dans le logiciel des interventions ; le progiciel compte 11 150 logements, le logiciel des interventions 11 300, pour 11 000 réels. *Conséquence* : le rapport d'activité de 2026 a annoncé un chiffre faux au conseil d'administration, et tout ratio rapporté au logement (coût de gestion, taux de vacance) varie selon la source.
2. **Des identifiants différents et des doublons** (*unicité* et *cohérence*) : code de douze caractères, numéro de lot, adresse et étage, nom de la résidence et numéro de porte ; aucune table de correspondance ; environ 150 logements rénovés figurent deux fois dans le logiciel des interventions, et les techniciens créent un équipement à chaque remplacement (300 chaudières et 20 ascenseurs de trop). *Conséquence* : impossible de rapprocher les applications ou de suivre un logement de bout en bout ; l'historique d'un logement ou d'un équipement est éclaté.
3. **Des surfaces et des étiquettes divergentes ou périmées** (*cohérence*, *actualité*, *complétude*) : pour environ 600 logements rénovés, la surface diffère entre l'outil de gestion du patrimoine et le progiciel ; les 350 logements rénovés en 2027 portent encore leur étiquette d'avant travaux ; l'étiquette manque pour 2 000 logements dans l'outil de gestion du patrimoine et pour environ 4 000 dans le progiciel. *Conséquence* : la part des logements rénovés et les priorités du programme de rénovation (objectif 1 du plan) reposent sur des données fausses.
4. **Aucun responsable des données** (dimension transversale : sans propriétaire, aucune qualité ne se maintient) : chaque direction corrige « ses » données dans « son » application ; aucune ne dit quelle valeur fait foi ; aucune règle n'est écrite. *Conséquence* : les écarts se reproduisent après chaque correction, et les projets de maquettes et de capteurs, qui devront rattacher chaque mesure à un logement, hériteraient de ces défauts.

Les dimensions de la qualité (ISO/IEC 25012, annexe 2.5 ; F07 § 8.3) : l'**exactitude** (la valeur correspond au réel), la **complétude** (la donnée est renseignée), la **cohérence** (même valeur partout), l'**actualité** (la valeur est à jour), l'**accessibilité** ; les démarches de qualité des données y ajoutent l'**unicité** (un objet n'est décrit qu'une fois, F07 § 8.3).

**Les données de référence du patrimoine** (items 2 et 3) : les **données de référence** (données maîtres) sont des données partagées et stables qui décrivent les objets dont se servent plusieurs applications (ici les résidences, les logements, les équipements) ; elles sont tenues en un seul point qui fait foi, gouvernées et diffusées aux autres applications (F07 § 1 et 6.2 ; domaine « données de référence et données maîtres » du DAMA-DMBOK, annexe 2.5).
- **Un identifiant unique** (item 2) : chaque résidence, chaque logement et chaque équipement reçoit un identifiant attribué une seule fois par le référentiel, à la création, jamais modifié ni réutilisé, même après une rénovation, une vente ou une démolition ; le code de douze caractères de l'outil de gestion du patrimoine peut servir de base. Une **table de correspondance** relie cet identifiant au numéro de lot du progiciel, à l'adresse du logiciel des interventions et aux références des tableurs, le temps de reprendre l'existant ; les 150 doublons et les équipements remplacés sont fusionnés ou clôturés.
- **Une application maîtresse** (item 2) : l'**outil de gestion du patrimoine**, où les logements sont déjà saisis à l'origine et qui seul a clôturé les 150 logements sortis, devient le référentiel du patrimoine : seul point de création, de modification et de clôture d'une résidence, d'un logement ou d'un équipement. Les tableurs de la maîtrise d'ouvrage disparaissent comme source : la surface remesurée et l'étiquette après travaux sont saisies dans le référentiel.
- **La circulation** (item 3) : le progiciel de gestion locative, le logiciel des interventions, la plateforme des maquettes et la future plateforme des capteurs **reçoivent** les données de référence du référentiel, sans ressaisie, à chaque création ou modification, et les désignent par l'identifiant unique ; ils ne peuvent plus créer un logement ni un équipement. Après une rénovation, la maîtrise d'ouvrage transmet la surface et l'étiquette ; l'intendant les valide et les enregistre dans le référentiel, qui les diffuse. Un contrôle périodique compare le nombre de logements actifs des applications à celui du référentiel (11 000) et signale tout écart. Aucun détail technique des échanges n'est attendu.
- **Les responsables** (item 3) : un **propriétaire** des données du patrimoine, le directeur du patrimoine, fixe les définitions, les règles et la qualité attendue et arbitre en cas de désaccord ; un **intendant** des données dans sa direction tient le référentiel au quotidien (créations, clôtures, contrôles, corrections) ; des **correspondants** dans les agences et à la maîtrise d'ouvrage signalent les changements ; la **DSI** assure les outils, les échanges et les contrôles automatiques (rôles décrits par le DAMA-DMBOK : annexe 2.5 ; F07 § 8.1). La contrôleuse de gestion est la première utilisatrice : le chiffre présenté au conseil vient du référentiel.

**Le dictionnaire de données** (item 4 : 0,5 pt pour deux entrées complètes, 1 pt pour quatre) : le **dictionnaire de données** décrit chaque donnée de façon que tous l'entendent de la même manière : nom, définition, format, domaine de valeurs, règle de contrôle, source et propriétaire (F07 § 1 ; il ne se confond pas avec un modèle de données). Quatre entrées possibles pour l'objet « logement » :

| Donnée | Définition | Format | Règle de contrôle | Source (application maîtresse) | Propriétaire |
|---|---|---|---|---|---|
| Identifiant du logement | code qui désigne un logement de façon unique et permanente dans toutes les applications | 12 caractères (résidence, bâtiment, escalier, logement) | obligatoire, unique, attribué par le référentiel, jamais modifié ni réutilisé | outil de gestion du patrimoine | directeur du patrimoine |
| Statut du logement | situation du logement dans son cycle de vie | liste fermée : en projet, en service, sorti (vendu ou démoli) ; situation locative en service : occupé, vacant, en travaux | obligatoire ; « sorti » ferme le logement dans toutes les applications à la date de la vente ou de la démolition | outil de gestion du patrimoine (situation locative : progiciel de gestion locative) | directeur du patrimoine (situation locative : directrice de la clientèle) |
| Surface habitable | surface habitable du logement, en mètres carrés, mesurée et datée | nombre décimal à une décimale, en m², avec la date du mesurage | obligatoire ; comprise dans une fourchette plausible pour le type de logement ; toute modification après une rénovation est justifiée par un mesurage et validée par l'intendant | outil de gestion du patrimoine, à partir du mesurage transmis par la maîtrise d'ouvrage | directeur du patrimoine |
| Étiquette énergétique | classe de performance énergétique du logement en vigueur, avec la date du diagnostic | liste fermée de A à G et date | obligatoire pour un logement en service ; mise à jour dans le mois qui suit la fin d'une rénovation ; une étiquette antérieure à la dernière rénovation est signalée | outil de gestion du patrimoine | directeur du patrimoine, sur proposition de la maîtrise d'ouvrage |

Autres entrées admises : résidence de rattachement, type de logement (nombre de pièces), date de mise en service, date de la dernière rénovation, agence de rattachement, équipement (chaudière individuelle) relié au logement.

**Le cycle de vie de l'objet « logement »** (item 5) : le cycle de vie décrit les états successifs d'une donnée ou d'un objet, de sa création à sa suppression, avec les événements qui les déclenchent et le responsable de chaque étape (F07 § 8.4 : création, stockage, usage, archivage, suppression). Pour le logement :
1. **Création** : le logement est créé dans le référentiel, avec son identifiant, à la livraison d'une construction ou à l'acquisition (statut « en projet » puis « en service ») ; il est diffusé aux autres applications.
2. **Vie en service** : il alterne entre « occupé », « vacant » et « en travaux » au gré des départs, des remises en état et des nouvelles locations (progiciel) ; à chaque **rénovation**, la surface, l'étiquette et les équipements sont mis à jour dans le référentiel, avec leur date, sans création d'un nouveau logement ; les équipements remplacés sont clôturés.
3. **Sortie** : à la vente ou à la démolition, le statut « sorti » est saisi dans le référentiel à la date de l'acte ou de la fin de la démolition et le logement est **fermé dans toutes les applications** : la faille qui a laissé 150 logements actifs disparaît.
4. **Archivage** : l'historique du logement (interventions, travaux, étiquettes successives) est conservé, consultable mais non modifiable, pour l'analyse et le patrimoine de données (question 2.3).
5. **Suppression** : les données personnelles liées au logement (occupants, candidats) ne sont conservées que le temps nécessaire, conformément au RGPD (annexe 2.5) ; les données techniques du logement, qui ne sont pas personnelles, peuvent être conservées plus longtemps selon une durée fixée par le propriétaire.

**Réponses tolérées**
- Progiciel de gestion locative retenu comme application maîtresse pour la situation locative (occupé, vacant), si l'outil de gestion du patrimoine reste maître de l'existence et des caractéristiques du logement.
- Référentiel du patrimoine distinct des applications existantes (outil de gestion des données de référence), s'il est justifié et gouverné, et si les applications ne créent plus de logements.
- Directeur de la maîtrise d'ouvrage propriétaire des données de surface et d'étiquette après rénovation, si un seul propriétaire arbitre en dernier ressort.
- Cycle de vie présenté selon les cinq étapes de la fiche (création, stockage, usage, archivage, suppression) appliquées au logement, ou selon un schéma d'états, s'il traite la sortie du patrimoine.
- Défaut « absence de responsable » retenu comme l'un des trois défauts, s'il est relié à ses effets sur la qualité.

**Erreurs fréquentes**
- *Modèle conceptuel ou relationnel construit* (`ET-23`, `JUR-T07` répondre à la seule question posée) — non demandé : l'organisation et le dictionnaire se décrivent.
- *Dictionnaire de données réduit à une liste de noms de champs*, sans définition, format, règle, source ni propriétaire, ou confondu avec un modèle de données.
- *Défauts cités sans dimension de la qualité ni chiffre de l'annexe* (`JUR-T01` contextualiser chaque notion, `JUR-T08` exploiter toutes les annexes).
- *Référentiel de données maîtres évoqué sous son sigle* sans le développer (`ET-13`) — il se confond avec la gestion des terminaux mobiles.
- *Solution réduite à un outil à acheter* (`JUR-S06` confondre référentiels, normes et solutions) — sans identifiant, sans règles ni responsables, le nouvel outil hériterait des mêmes défauts.
- *Architecture cible en zones décrite* — objet du dossier 1 ; la question porte sur l'organisation des données de référence.
- *Responsable des données confié à la seule DSI* — la propriété des données est métier ; la DSI fournit les outils et les contrôles.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012 (2008), modèle de qualité des données | exactitude, complétude, cohérence, actualité, accessibilité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance des données, données de référence, rôles de propriétaire et d'intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | conservation limitée des données personnelles liées au logement, en principe | `rgpd` ; annexe 2.5 | en vigueur |
| Données de référence, dictionnaire de données, cycle de vie | définitions | F07 § 1, 6.2 et 8.4 | notion de cours |

---

### 2.2 – La vacance et l'outil décisionnel en libre-service (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », appliquée à la lecture critique d'un tableau de vacance par agence et d'une affirmation de direction ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », appliqués à un outil en libre-service pour les agences, présenté comme une démarche et non comme un produit. Limites : aucun calcul statistique, aucune requête, aucune manipulation d'outil, aucun produit à choisir ; aucune réglementation des attributions ni des loyers : les refus de propositions sont des faits ; RGPD en principe.

**Annexes mobilisées** : annexe 2.2 (logements, vacants, taux de vacance 2025 et 2027, délais de relocation, part des vacants en travaux, durée des travaux, part des propositions refusées, relocations par agence ; extraction manuelle mensuelle, quatre tableurs, deux jours de consolidation ; délais comptés de deux façons ; motifs de refus en texte libre ; quatre résidences des années 1960 classées E ou F ; positions de Mme ORDANCHE, de Mme ROUQUEVILLE, du responsable de l'agence des Rives et de Mme TORVESSAC) ; annexe 1.1 (quatre agences, 1 100 ménages relogés, objectifs 1 et 2 du plan) ; annexe 2.1 (étiquettes énergétiques incomplètes ou périmées, nombres de logements divergents) ; annexe 2.5 (RGPD).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois constats chiffrés tirés du tableau (vacance concentrée et en hausse aux Rives ; délai de relocation qui s'y allonge ; refus élevés et faible part de travaux aux Rives ; amélioration ou stabilité ailleurs ; données peu comparables) ; 0,5 pt par constat | 1,5 |
| 2 | Affirmation appréciée avec prudence : non confirmée là où la vacance augmente (Rives : 20 % des vacants en travaux, travaux de 15 jours, 45 % de refus), plausible ailleurs ; corrélation et causalité, définitions différentes du délai, données manuelles ; vérifications à mener (motifs de refus codés, délais harmonisés, lien avec les étiquettes) | 1 |
| 3 | Outil décisionnel en libre-service défini comme démarche (données préparées et gouvernées, indicateurs communs, exploration autonome) et apports appliqués aux agences (suivi quotidien des vacants, détail par résidence et par motif, fin des extractions manuelles) | 0,5 |
| 4 | Deux conditions de réussite appliquées (données fiables et définitions communes certifiées ; gouvernance, droits d'accès et RGPD ; formation et culture de la donnée) | 0,5 |
| 5 | Deux limites appliquées (multiplication de tableaux divergents ; dépendance à la qualité des données ; décrit sans expliquer ; risque d'interprétation hâtive ; coût et sous-utilisation) | 0,5 |

**Réponse attendue**

**Trois constats** (1,5 pt, 0,5 par constat chiffré et interprété) parmi :
1. **Une vacance concentrée et en hausse dans une agence** : l'agence des Rives gère environ un quart des logements (2 800 sur 11 000) mais près de la moitié des logements vacants (196 sur 434) ; son taux passe de 4 % à 7 % en deux ans, quand les trois autres agences restent stables (2 %, 3 %, 4 %). La hausse du taux de l'office, de 3 % à environ 4 %, vient presque entièrement des Rives.
2. **Un délai de relocation qui s'allonge fortement aux Rives** : 70 jours contre 45 deux ans plus tôt ; il augmente un peu aux Forges (de 40 à 45) et baisse aux Coteaux (de 35 à 30) et au Plateau (de 40 à 35) ; le délai de l'office passe de 40 à 45 jours. Chaque jour de vacance est un loyer perdu et un ménage qui attend un logement.
3. **Des refus élevés là où les travaux pèsent le moins** : aux Rives, 45 % des propositions sont refusées (15 % à 20 % ailleurs), alors que seuls 20 % des logements vacants y sont en travaux (45 % à 50 % ailleurs) et que les travaux y durent le moins (15 jours, contre 20 à 25). Les trois quarts des vacants des Rives se trouvent dans quatre résidences non rénovées classées E ou F, et les candidats invoquent les charges de chauffage.
4. **Des données peu comparables et produites à la main** : extraction manuelle de deux applications par chaque agence, quatre tableurs, un mois et demi de décalage, deux jours de consolidation ; délai compté depuis la fin des travaux aux Coteaux et au Plateau, depuis le départ du locataire aux Rives et aux Forges ; motifs de refus en texte libre ; nombre de logements dépendant de l'application (annexe 2.1).

**L'affirmation de la directrice de la clientèle** (1 pt) : « la vacance vient des travaux trop longs » n'est **pas confirmée** par les données, et il faut la nuancer.
- *Là où la vacance augmente, les travaux pèsent le moins* : aux Rives, seuls 20 % des vacants sont en travaux, les travaux durent 15 jours, le plus court des quatre agences ; même compté depuis le départ, le délai de 70 jours laisse environ 55 jours hors travaux. De plus, le délai moyen ne porte que sur les logements reloués : aux Rives, on compte presque autant de logements vacants au 31 décembre (196) que de relocations dans l'année (280), signe d'une vacance durable de logements qui ne trouvent pas preneur, que le délai ne mesure pas. Les données orientent plutôt vers les **refus** (45 %), liés selon l'agence aux charges de chauffage et à l'image de quatre résidences non rénovées : la vacance des Rives paraît tenir à l'**attractivité** des logements, donc au programme de rénovation (objectif 1 du plan), plus qu'aux entreprises de remise en état.
- *Ailleurs, l'affirmation peut contenir une part de vérité* : aux Coteaux, au Plateau et aux Forges, la moitié environ des vacants sont en travaux, pour 20 à 25 jours ; réduire ces délais réduirait la vacance, mais ces agences ont des taux faibles et stables.
- *Prudence d'interprétation* (`JUR-D06` ; F08 § 5) : une coïncidence entre deux chiffres n'est pas une cause (corrélation et causalité) ; les délais ne sont pas comptés de la même façon (ceux des Coteaux et du Plateau, comptés depuis la fin des travaux, sont sous-estimés par rapport aux autres) ; les motifs de refus ne sont pas codés ; les étiquettes énergétiques sont incomplètes ou périmées (annexe 2.1) ; les moyennes par agence masquent la dispersion entre résidences. Une affirmation générale, qui ne distingue pas les agences, relève du biais de confirmation.
- *Vérifications à mener avant de décider* : harmoniser la définition du délai (depuis le départ du locataire, en distinguant la durée des travaux et la durée de commercialisation) ; coder les motifs de refus dans une liste fermée ; analyser la vacance par résidence, en la croisant avec l'étiquette fiabilisée et l'année de construction. Conclusion : presser les entreprises de remise en état ne réglerait pas l'essentiel du problème des Rives.

**L'outil décisionnel en libre-service** (item 3, 0,5 pt) : l'informatique décisionnelle est une **démarche** qui collecte les données des applications, les nettoie et les rapproche, les historise et les restitue pour décider (F08 § 1) ; en **libre-service**, les utilisateurs métier explorent eux-mêmes, sans passer par la DSI ni par un tableur, des données **préparées et gouvernées** et des indicateurs **définis en commun**, avec des filtres et un forage du plus agrégé au plus détaillé (F08 § 6 ; un tableur avancé ou un outil de visualisation n'en est que le support). **Apports** pour les agences :
- les responsables voient chaque matin leurs logements vacants, depuis quand, à quelle étape (travaux, commercialisation, proposition refusée), par résidence et par motif, comme le demande Mme ROUQUEVILLE, au lieu d'un fichier mensuel reçu jusqu'à six semaines plus tard ;
- les données viennent directement du progiciel, du logiciel des interventions et du référentiel du patrimoine (question 2.1) : fin des extractions manuelles, des quatre tableurs et des deux jours de consolidation ;
- les mêmes indicateurs servent aux agences, à la direction de la clientèle et à la contrôleuse de gestion : un seul taux de vacance ;
- le siège peut comparer les agences et les résidences et orienter le programme de rénovation vers les résidences où la vacance et les refus se concentrent.

**Deux conditions** (item 4, 0,5 pt) parmi :
- **Des données fiables et des définitions communes** : le nombre de logements vient du référentiel du patrimoine ; le taux de vacance, le délai de relocation (compté depuis le départ, détaillé en durée des travaux et durée de commercialisation) et les motifs de refus (liste fermée) sont définis une fois, documentés dans un dictionnaire et **certifiés** par leur propriétaire (directrice de la clientèle) : les agences construisent leurs vues sur ces indicateurs certifiés, ce qui répond à la crainte de Mme TORVESSAC.
- **Une gouvernance et des droits d'accès** : un responsable de l'outil à la direction de la clientèle, la DSI pour les flux et la sécurité ; chaque agence voit ses données ; les données personnelles des candidats et des locataires (identité, motif du refus) sont limitées à ce qui est nécessaire et protégées, conformément au RGPD (annexe 2.5) : les vues de pilotage restent agrégées, sans nom, les listes nominatives réservées à l'agence concernée.
- **Une formation et une culture de la donnée** : apprendre aux responsables d'agence à lire un taux, à se méfier d'une moyenne et d'une corrélation, à partir d'un cas réel ; un référent par agence ; une revue mensuelle de la vacance qui s'appuie sur l'outil.

**Deux limites** (item 5, 0,5 pt) parmi :
- **Des tableaux qui se multiplient et se contredisent** si chacun construit ses propres indicateurs, comme le demande le responsable des Rives : quatre taux de vacance au lieu d'un.
- **Une dépendance à la qualité des données** : l'outil montre plus vite des données fausses si le référentiel n'est pas fiabilisé (11 000, 11 150 ou 11 300 logements).
- **Il décrit sans expliquer** : il montre où et depuis quand les logements sont vacants, pas pourquoi les candidats refusent ; les motifs exigent un codage et une analyse humaine, voire une enquête auprès des candidats.
- **Un risque d'interprétation hâtive** : un utilisateur peut conclure trop vite d'une coïncidence (l'affirmation de la directrice en est l'exemple).
- **Un coût et un risque de sous-utilisation** : licences, préparation des données, formation ; un outil que les agences n'ouvrent pas n'apporte rien.

**Réponses tolérées**
- Constat sur les agences qui s'améliorent (Coteaux, Plateau) retenu comme l'un des trois constats, s'il est chiffré et interprété.
- Affirmation jugée « partiellement fondée », si la réponse distingue les Rives des autres agences et appelle à vérifier.
- Outil cité en exemple (tableur avancé, outil de visualisation du marché), s'il ne remplace pas la démarche, les définitions et la gouvernance.
- Tableau de bord de la vacance commun à toutes les agences, avec exploration libre limitée, présenté comme une forme maîtrisée de libre-service.
- Condition « appui de la direction et utilisation dans les réunions de pilotage » ou limite « charge de maintenance pour la DSI », si elles sont appliquées au cas.

**Erreurs fréquentes**
- *Affirmation acceptée ou rejetée sans les chiffres de l'annexe* (`JUR-T03` analyser et argumenter, ne pas décrire).
- *Corrélation présentée comme causalité*, *moyenne de l'office lue sans le détail par agence* (`ET-26`, `JUR-D06` prudence d'interprétation).
- *Définitions différentes du délai ignorées* — les délais des Coteaux et du Plateau ne se comparent pas directement à ceux des Rives et des Forges.
- *Informatique décisionnelle réduite à un produit* (`ET-05`, `JUR-D02` BI réduite à un simple outil) — sans données préparées, définitions communes ni gouvernance.
- *Calcul statistique, requête ou manipulation d'un outil* — non demandés.
- *Liste nominative des candidats diffusée à toutes les agences* — contraire aux principes du RGPD (annexe 2.5).
- *Réglementation des attributions discutée* — hors du sujet : les refus sont des faits.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle, outils décisionnels et libre-service | définitions, rôle et limites des outils | F08 § 1 et 6 | notion de cours |
| Méthodes d'analyse, biais, corrélation et causalité | prudence d'interprétation | F08 § 2, 5 et 7 | notion de cours |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | minimisation et protection des données des candidats et des locataires, en principe | `rgpd` ; F15 § 4 ; annexe 2.5 | en vigueur |

---

### 2.3 – Le patrimoine immatériel des données du patrimoine (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », appliquées aux maquettes numériques de 40 résidences, à vingt ans d'historique des interventions et aux données de consommation de 120 chaufferies, détenues en partie par des tiers et convoitées par un énergéticien. Limites : aucune analyse juridique des contrats ni de la propriété des données, aucune valorisation chiffrée, aucun traitement comptable ; Data Act et RGPD en principe ; la confidentialité des plans est un risque pour le patrimoine, pas l'objet d'une politique de sécurité (dossier 3) ; la maquette comme technologie et composant d'architecture relève du dossier 1 ; aucune certification des données (dossier 3).

**Annexes mobilisées** : annexe 2.3 (40 maquettes, plateforme d'un éditeur, format propre, export en images et PDF seulement, abonnement jusqu'en décembre 2028, aucune mise à jour ; relevés évités en 2027 ; environ 2 000 logements à rénover d'ici 2032 ; 700 000 interventions sur vingt ans, celles de 2008 à 2014 sans équipement ; données horaires de 120 chaufferies chez l'exploitant, bilan annuel en PDF ; proposition de THERMAVIGE ; 25 entreprises ayant accès aux plans des locaux techniques ; extraits de trois contrats ; inquiétude de M. LACHAUVIER) ; annexe 1.1 (plan « Talmarène Habitat 2032 », objectifs 1 et 3) ; annexe 2.1 (projets d'extension des maquettes et de capteurs) ; annexe 2.5 (Data Act, DAMA-DMBOK, RGPD).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Patrimoine immatériel défini (actif non physique qui a une valeur, un coût, des risques, à inventorier et gouverner) et appliqué aux trois ensembles de données | 0,5 |
| 2 | Valeur appréciée : valeur d'usage (rénovation de 2 000 logements, maintenance, charges des locataires) et valeur d'échange (intérêt de THERMAVIGE et de l'exploitant), toutes deux amoindries par la dépendance et l'absence de mise à jour | 0,5 |
| 3 | Trois risques appliqués aux faits (dépendance et perte en fin d'abonnement ou de contrat ; obsolescence ; fuite et confidentialité des plans ; captation de la valeur par des tiers) | 0,5 |
| 4 | Trois mesures de protection et de valorisation appliquées, avec une position argumentée sur la proposition de THERMAVIGE | 1 |

**Réponse attendue**

**Un patrimoine immatériel** (0,5 pt) : un **patrimoine immatériel** est un ensemble d'actifs non physiques que l'organisation détient ou contrôle, qui ont une **valeur** parce qu'ils servent ses activités ou intéressent des tiers, qui ont un **coût** de production et d'entretien et qui portent des **risques** ; ils doivent être inventoriés, classés, protégés et gouvernés comme les autres actifs (F07 § 8.6 ; sans traitement comptable). Les trois ensembles de l'annexe en relèvent :
- les **maquettes numériques** des 40 résidences rénovées décrivent le bâti, les réseaux et les équipements : un savoir sur le patrimoine physique que l'office a payé dans le prix des opérations ;
- l'**historique des interventions** (700 000 interventions sur vingt ans) est la mémoire technique de l'office : pannes, équipements, entreprises, délais, coûts ;
- les **données de consommation de chauffage** (relevés horaires de 120 chaufferies) mesurent la performance énergétique réelle des résidences.
Ce sont des actifs **stratégiques** : ils servent directement le premier objectif du plan (rénover et réduire les charges des locataires) et le troisième (maîtriser les coûts, sécuriser les données). Mais l'office ne les inventorie pas, ne les exploite pas et n'en détient pas toujours l'usage (« je ne sais dire ni à qui elles appartiennent, ni comment les récupérer, ni ce qu'elles valent »).

**Leur valeur** (0,5 pt) :
- *Valeur d'usage*, celle que l'office tire de ses propres données : les maquettes ont déjà évité des relevés lors des études de 2027 et peuvent accélérer la rénovation d'environ 2 000 logements d'ici 2032 ; croisés, l'historique des interventions et les consommations permettraient de classer les résidences selon leur état et leur performance réelle, donc d'**ordonner le programme de rénovation**, de prévoir les remplacements d'équipements et de réduire les charges de chauffage des locataires (objectif 1), ce qui agit aussi sur l'attractivité des logements. Cette valeur reste **largement inexploitée** (aucune analyse de l'historique, un bilan annuel en PDF pour les consommations) et **amoindrie** par l'absence de mise à jour des maquettes et par la reprise de l'historique de 2008 à 2014 sans les équipements.
- *Valeur d'échange*, celle que des tiers y voient : THERMAVIGE est prêt à fournir gratuitement une étude en échange du droit de réutiliser les données sans limite de durée, et l'exploitant s'en sert déjà pour préparer ses offres. Ces données ont donc une valeur marchande, que l'office ne capte pas aujourd'hui ; aucune valorisation chiffrée n'est attendue (F07 § 8.6, approche critique).

**Trois risques** (0,5 pt) parmi :
1. **Dépendance et perte** : les maquettes sont dans un format propre à l'éditeur, exportables seulement en images et en PDF, et l'abonnement s'achève en décembre 2028 sans clause de restitution ; les données détaillées de consommation restent sur la plateforme de l'exploitant, sans clause d'accès ni de restitution, jusqu'à la fin du contrat en 2029. L'office peut perdre l'usage de données qu'il a payées, ou devoir payer pour les récupérer.
2. **Obsolescence** : aucune maquette n'a été mise à jour après les interventions réalisées depuis la livraison ; l'historique de 2008 à 2014 a perdu le lien avec les équipements ; un format propriétaire peut ne plus être lisible si l'éditeur disparaît. Une donnée périmée perd sa valeur et peut induire en erreur.
3. **Fuite et atteinte à la confidentialité** : les plans des locaux techniques sont consultables par toute personne disposant du lien, et 25 entreprises y ont encore accès, y compris pour des chantiers terminés ; ces plans faciliteraient une intrusion ou une malveillance dans les chaufferies et les locaux des compteurs, au détriment des habitants. C'est un risque pour le patrimoine de données ; la politique de sécurité n'est pas l'objet de la question.
4. **Captation de la valeur par des tiers** : l'exploitant utilise les données pour ses propres offres ; THERMAVIGE demande un droit de réutilisation illimité pour vendre ses services à d'autres bailleurs. L'office fournirait la matière première d'une valeur dont il ne profiterait qu'une fois.

**Trois mesures de protection et de valorisation** (1 pt) parmi, avec une position sur THERMAVIGE :
1. **Inventorier, classer et confier** : établir un inventaire de ces données (contenu, lieu de conservation, format, détenteur, sensibilité, mise à jour) et leur désigner un propriétaire (directeur de la maîtrise d'ouvrage pour les maquettes, directeur du patrimoine pour l'historique et les consommations) et un intendant, dans la gouvernance des données décrite par le DAMA-DMBOK (annexe 2.5 ; F07 § 8.1 et 8.2) ; classer les plans des locaux techniques comme données sensibles.
2. **Récupérer et sécuriser l'usage des données détenues par des tiers** : avant décembre 2028, obtenir de l'éditeur la restitution des 40 maquettes dans un format ouvert et documenté, réutilisable par un autre outil ; obtenir de l'exploitant un accès régulier aux données détaillées de consommation, dans un format exploitable, et leur restitution en fin de contrat ; inscrire ces exigences (format ouvert, restitution, usage par l'office, mise à jour) dans les futurs contrats des architectes, des bureaux d'études, de la plateforme et de l'exploitation. Le Data Act va dans ce sens, en principe, pour l'accès aux données des équipements connectés et le changement de fournisseur de services en nuage (annexe 2.5 ; F07 § 8.5), sans analyse juridique.
3. **Mettre à jour et protéger** : faire mettre à jour les maquettes après chaque intervention importante et les rattacher à l'identifiant unique des résidences et des équipements (question 2.1) ; restreindre l'accès aux plans aux seules entreprises intervenant sur un chantier en cours, pour la durée du chantier, avec des comptes nominatifs et non un lien ouvert ; fermer les accès des chantiers terminés.
4. **Valoriser d'abord par l'usage interne** : réunir maquettes, historique et consommations pour ordonner le programme de rénovation et suivre les charges, avec la direction du patrimoine et la maîtrise d'ouvrage ; ces données nourrissent les décisions du plan.
5. **Encadrer la proposition de THERMAVIGE** : ne pas l'accepter en l'état, car un droit de réutilisation illimité céderait durablement la valeur d'échange pour une étude ponctuelle, et l'office ne peut céder des données dont il n'a pas encore la maîtrise (maquettes, consommations). Une position argumentée : accepter un partage **limité** (données nécessaires à l'étude, durée et usage définis par une convention, pas de réutilisation commerciale ou une contrepartie pour l'office, résultats et données enrichies remis à l'office), après avoir récupéré les données et **sans les plans des locaux techniques** ; les données de consommation par chaufferie ne sont pas des données personnelles, mais des données détaillées par logement le deviendraient (RGPD en principe, annexe 2.5).

**Réponses tolérées**
- Refus de la proposition de THERMAVIGE, ou acceptation sous conditions, si la position est argumentée par la valeur, les risques et la maîtrise des données.
- Responsable des données de l'office (administrateur des données) proposé pour porter l'inventaire, si le rôle est défini et articulé avec les propriétaires métier.
- Risque « données inexploitées » (valeur perdue faute d'usage) retenu comme l'un des trois risques, s'il est appliqué aux faits.
- Mesure « faire réaliser l'étude par l'office lui-même ou avec l'exploitant, à partir des données récupérées », si elle est reliée à la valorisation.

**Erreurs fréquentes**
- *Patrimoine immatériel défini sans application* aux maquettes, à l'historique et aux consommations (`JUR-T01` contextualiser chaque notion).
- *Valeur chiffrée*, *données présentées comme un actif à inscrire dans les comptes* — aucune valorisation chiffrée ni aucun traitement comptable ne sont demandés.
- *Analyse juridique de la propriété des maquettes ou des contrats* — exclue par l'énoncé ; les contrats montrent seulement ce qui n'est pas prévu.
- *Proposition de THERMAVIGE acceptée sans regard critique*, parce qu'elle est gratuite — la contrepartie est un droit illimité sur les données.
- *Mesures purement techniques* sans inventaire ni responsables (`JUR-T03` analyser et argumenter) ; *politique de sécurité développée* — objet du dossier 3.
- *Data Act présenté comme réglant à lui seul la récupération des données*, ou cité sans l'entrée datée (`ET-41`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Donnée comme actif, patrimoine immatériel, valeur d'usage et valeur d'échange, approche critique de la valorisation | définitions | F07 § 8.6 | notion de cours |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès aux données des objets connectés, changement de fournisseur de services en nuage, en principe | `data_act` ; F07 § 8.5 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance des données, rôles | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | données détaillées par logement : données personnelles, en principe | `rgpd` ; annexe 2.5 | en vigueur |
| Souveraineté, portabilité, réversibilité | notions | F07 § 8.5 | notion de cours |

---

### 2.4 – Le pilotage des coûts du système d'information (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord », appliqué aux dépenses du SI d'un office (3,3 M€ en 2027) suivies facture par facture. Limites : additions simples ; aucune analyse d'écarts, aucun coût complet au sens du contrôle de gestion (UE 3), aucune règle comptable, aucun calcul actualisé, aucun coût total de possession ; aucune procédure de choix d'un prestataire ; la relation avec BAILORNE et TRÉVANSYS et le tableau de bord du conseil d'administration relèvent du dossier 1 ; les impressions comme pratique de numérique responsable relèvent du dossier 3 : la question traite leur coût.

**Annexes mobilisées** : annexe 2.4 (dépenses 2025 à 2027 par nature, de 2 980 à 3 300 k€ ; coût par logement de 271 à 300 € contre un repère fictif de 280 € ; 240 comptes payés pour 190 utilisateurs actifs, environ 1 k€ par compte ; 290 comptes de messagerie pour 260 collaborateurs ; 40 % des ménages recevant un avis papier malgré un compte en ligne ; 330 lignes mobiles, trois contrats, une quarantaine de lignes inactives ; dépenses engagées hors de la DSI ; aucun tableau de bord ; demande de Mme VALPRÉAU) ; annexe 1.1 (11 000 logements, 260 collaborateurs dont 70 gardiens, DSI de 9 personnes, TRÉVANSYS, objectif 3 du plan) ; annexe 2.1 (nombre de logements différent selon la source).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois constats sur les coûts (hausse de 11 % en deux ans, dont la moitié par les abonnements SaaS ; coût par logement passé au-dessus du repère, à lire avec prudence ; dépenses subies et coûts cachés : comptes inutiles, avis papier, lignes dormantes ; pilotage par facture, dépenses hors DSI) | 0,5 |
| 2 | Trois leviers d'optimisation appliqués, chacun avec son responsable (comptes et licences ajustés à l'usage ; avis papier supprimé pour les ménages qui ont un compte ; téléphonie mobile regroupée ; dépenses du SI centralisées et suivies par nature), coupe uniforme écartée ; 0,5 pt pour deux leviers, 1 pt pour trois | 1 |
| 3 | Deux indicateurs complets (formule, source, fréquence, cible, axe) reliés à un constat de l'annexe : un de coût, un d'optimisation ; 0,5 pt par indicateur complet | 1 |

**Réponse attendue**

**Trois constats** (0,5 pt) parmi :
1. **Des dépenses en hausse, tirées par les abonnements** : de 2 980 k€ en 2025 à 3 300 k€ en 2027, soit 320 k€ de plus (environ 11 % en deux ans) ; les abonnements SaaS en expliquent la moitié (de 700 à 860 k€). Les abonnements et l'ESN représentent ensemble 1 800 k€, plus de la moitié des dépenses : l'essentiel est fait de dépenses récurrentes, qui reviennent chaque année si on ne les pilote pas.
2. **Un coût par logement passé au-dessus du repère, à lire avec prudence** : 271 € en 2025, 285 € en 2026, 300 € en 2027, contre 280 € pour des bailleurs comparables (valeur fictive), soit environ 20 € ou 7 % de plus. Un repère se lit avec prudence : il dépend du périmètre compté et du nombre de logements retenu (11 000 ici, mais 11 150 ou 11 300 selon l'application : annexe 2.1) ; un écart n'est pas mauvais en soi s'il finance des services utiles. Ce qui doit alerter, c'est la tendance et la part des dépenses qui ne servent à rien (F09 § 2 et 7).
3. **Des dépenses subies et des coûts cachés** : 50 comptes du progiciel payés pour rien (240 pour 190 utilisateurs actifs, environ 50 k€ par an), 30 comptes de messagerie de trop ; 40 % des ménages reçoivent un avis papier alors qu'ils ont un compte en ligne, soit au moins 100 k€ par an sur 250 (le montant exclut les ménages qui ont déjà refusé le papier) ; une quarantaine de lignes mobiles dormantes et trois contrats négociés séparément. Personne ne ferme les comptes des partants ni ne vérifie l'usage.
4. **Un pilotage par facture, sans vue d'ensemble** : la direction administrative et financière suit les factures fournisseur par fournisseur ; personne ne suit les dépenses par nature ni l'usage ; une partie des dépenses (plateforme des maquettes, deux contrats de téléphonie) est engagée hors de la DSI, qui ne les voit pas ; aucun tableau de bord des coûts. On ne peut donc ni expliquer la hausse ni dire « où agir ».

**Trois leviers d'optimisation, avec leur responsable** (1 pt) parmi, en écartant une coupe uniforme, que refuse d'ailleurs Mme VALPRÉAU (« je ne veux pas couper au hasard ») et qui risquerait de dégrader le service rendu (objectif 2) :
1. **Ajuster les comptes et les licences à l'usage** : revue trimestrielle des comptes du progiciel, de la messagerie et des autres logiciels ; fermeture des comptes à chaque départ, intégrée à la procédure de sortie des salariés, des stagiaires et des intérimaires ; renégociation du nombre de comptes à l'échéance. Gain de l'ordre de 50 k€ par an sur le seul progiciel. *Responsable* : la DSI (gestion des comptes), avec la direction des ressources humaines pour signaler les départs.
2. **Supprimer l'avis papier pour les ménages qui ont un compte en ligne** : recueillir en ligne l'accord des ménages qui ont un compte pour ne plus recevoir le papier (campagne d'information, demande à la connexion sur l'extranet et l'application), et maintenir l'avis papier pour les locataires éloignés du numérique (objectif 2). Gain d'au moins 100 k€ par an si tous ces ménages y renoncent. *Responsable* : la directrice de la clientèle, avec la DSI pour le paramétrage du progiciel et de l'extranet.
3. **Regrouper la téléphonie mobile** : un seul contrat, renégocié pour les 330 lignes, et résiliation de la quarantaine de lignes dormantes ; un inventaire des lignes par utilisateur. *Responsable* : la DSI, avec la direction administrative et financière pour la négociation (aucune procédure de choix d'un prestataire n'est à organiser).
4. **Centraliser et suivre les dépenses du SI** : toute dépense numérique, y compris celles des directions (plateforme des maquettes, téléphonie), est validée et suivie par la DSI, classée par nature et rapportée à son usage ; un tableau de bord des coûts est présenté chaque trimestre au comité de direction. *Responsable* : le DSI, avec la directrice administrative et financière.

**Deux indicateurs complets** (1 pt, 0,5 par indicateur complet et relié à un constat de l'annexe) : un **indicateur** de pilotage se définit par sa formule, sa source, sa fréquence, sa cible et son axe, et se relie à une décision ; l'un suit le niveau des coûts, l'autre leur optimisation (F09 § 4 ; F08 § 3) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Coût du système d'information par logement géré** (coût) | dépenses du SI de l'année, toutes natures, y compris celles engagées hors de la DSI / nombre de logements en service au 31 décembre, tiré du référentiel du patrimoine | PGI (factures classées par nature, direction administrative et financière) ; outil de gestion du patrimoine (référentiel, question 2.1) | trimestrielle, en cumul annuel | revenir à 280 € au plus d'ici 2030 (repère fictif ; 300 € en 2027), sans baisse de la satisfaction des locataires | financier |
| **Taux d'utilisation des comptes payés** (optimisation) | comptes utilisés au moins une fois dans les 90 derniers jours / comptes payés × 100, pour le progiciel, la messagerie et les autres logiciels facturés par utilisateur | consoles d'administration des applications ; annuaire des salariés ; factures | mensuelle | au moins 95 % fin 2028 (190 comptes actifs pour 240 payés, environ 80 %, pour le progiciel en 2027) | processus |

Ces indicateurs se lisent ensemble : le coût par logement suit le niveau des dépenses, le taux d'utilisation montre si la baisse vient de la suppression du gaspillage plutôt que d'une réduction du service. Chacun a un responsable (directrice administrative et financière pour le premier, DSI pour le second) et un seuil d'alerte.

**Réponses tolérées**
- Indicateur « part des ménages ayant un compte en ligne qui reçoivent encore un avis papier » (ménages avec compte recevant un avis papier / ménages avec compte × 100 ; progiciel ; mensuelle ; au plus 10 % fin 2029 contre 40 % des ménages en 2027 ; axe financier, ou environnement s'il est justifié), s'il porte ses cinq champs.
- Indicateur « part des dépenses du SI suivies par la DSI » ou « dépenses du SI par nature, en évolution », s'il porte ses cinq champs et une cible.
- Avis dématérialisé par défaut pour les ménages qui ont un compte, avec information préalable et maintien du papier sur demande, comme variante du levier 2.
- Coût du SI rapporté aux loyers quittancés (3,3 M€ sur 58 M€, un peu moins de 6 %), s'il est accompagné d'un indicateur d'usage ou d'optimisation.
- Axe « financier » pour le taux d'utilisation des comptes, s'il est justifié.
- Levier « rationaliser les abonnements SaaS » (doublons entre outils, niveaux de service souscrits), s'il est appliqué aux faits et assorti d'un responsable.

**Erreurs fréquentes**
- *Indicateurs génériques, sans formule, source, fréquence ou cible* (`ET-18`, `JUR-A02` distinguer performance et qualité et justifier chaque choix).
- *Repère lu comme une norme* — il est fictif, dépend du périmètre et du nombre de logements retenu (F09 § 7).
- *Coupe uniforme proposée*, ou leviers sans responsable (`JUR-T03` analyser et argumenter).
- *Analyse d'écarts, coût complet d'un service, coût total de possession ou calcul actualisé* — exclus par l'énoncé.
- *Indicateurs de coûts limités au montant total* (`JUR-A03` indicateurs de coûts dans une logique ouverte) — sans rapport à l'usage ni au logement, ils ne disent pas où agir.
- *Suppression de l'avis papier pour tous* — elle laisserait de côté les locataires éloignés du numérique (objectif 2 du plan).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué aux SI : structure des dépenses, dépenses récurrentes, coûts cachés, ratio de cadrage, benchmark fictif | méthode | F09 § 2 et 7 | notion de cours |
| Tableau de bord SI, indicateur à cinq champs | définitions et méthode | F09 § 4 ; F08 § 3 | notion de cours |
