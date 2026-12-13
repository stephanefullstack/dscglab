# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 92 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F03 architecture, urbanisation et informatique en nuage (§ 5.1, modèles de service et de déploiement ; § 5.2, responsabilité partagée ; § 5.3, réversibilité, portabilité et souveraineté), F07 données, modélisation et gouvernance (§ 1, dictionnaire de données ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie et archivage ; § 8.5, souveraineté et portabilité ; § 8.6, valeur des données), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 3, indicateurs ; § 5, choix des graphiques et biais de lecture ; § 6, outils décisionnels), F09 performance du SI (§ 2, coûts directs, indirects et cachés ; § 3, TCO, CAPEX et OPEX, ROI et délai de récupération), F15 RGPD opérationnel, `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, totaux de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 La gouvernance des données des exploitations, des parcelles et des lots | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 4 |
| 2.2 Le diagnostic de la qualité des blés et l'outil décisionnel | `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés ; `2.2.d` Outils décisionnels | 4 |
| 2.3 L'hébergement des données agronomiques | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique | 2,5 |
| 2.4 Le coût complet et le retour sur investissement du projet « Parcelles connectées » | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI | 2,5 |
| **Dossier 2 – Organiser, analyser et valoriser les données agronomiques et de collecte** |  | **13** |

Répartition indicative : connaissances (dimensions de la qualité des données, dictionnaire de données, cycle de vie, propriétaire et intendant des données, corrélation et causalité, biais de lecture, choix d'un graphique, informatique décisionnelle en libre-service, Big Data, modèles de l'informatique en nuage, souveraineté numérique, TCO, coûts directs, indirects et cachés, ROI et délai de récupération) environ 2,5 points (la moitié des items 2.1-1, 2.1-6, 2.1-7, 2.2 b-2, 2.2 c-1, 2.3-1, 2.3-2, 2.3-3, 2.4-1 et 2.4-4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10,5 points, soit plus de 80 %. Durée conseillée : 13 points × 4,5 minutes, soit environ 58 minutes.

Aucune règle de droit n'est attendue : les durées de conservation sont des règles internes données par l'annexe 2.1, et le droit applicable au groupe GRANOVELT est un fait donné par l'annexe 2.3. Aucun calcul statistique, aucun modèle de données, aucune requête, aucune expertise technique des infrastructures, aucun calcul actualisé, aucune analyse d'écarts et aucune règle comptable ne sont demandés ; aucune procédure de choix d'un prestataire n'est à organiser.

---

### 2.1 – La gouvernance des données des exploitations, des parcelles et des lots (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », appliquée aux données de référence d'une coopérative (exploitations, parcelles, cultures et variétés) et à la traçabilité des lots : défauts rattachés aux dimensions de la qualité, règles de qualité et indicateur, dictionnaire de données, cycle de vie avec les durées données par l'annexe, propriétaires et intendants. Limites : aucun modèle de données, aucun schéma de base, aucune requête ; le dictionnaire de données n'est pas un modèle de données ; ce n'est ni l'analyse du processus de collecte, ni le cycle de vie de données de navigation.

**Annexes mobilisées** : annexe 2.1 (trois sources non reliées ; 4 650 fiches actives pour 4 200 adhérents actuels ; s'y ajoutent 600 fiches d'anciens adhérents ; identifiants, surfaces et graphies différents ; lots sans lien avec leurs apports ; rien n'est supprimé ; personne ne répond des données ; demande des meuniers et des malteurs ; extraits B et C ; règles de conservation D) ; annexe 1.1 (organisation des directions, PGI, extranet, plan « ORGELANDE 2032 ») ; annexe 2.5 (RGPD, DAMA-DMBOK).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Qualité des données définie par son aptitude à l'usage et ses dimensions ; premier défaut rattaché à une dimension, chiffré et assorti de sa conséquence | 0,5 |
| 2 | Deuxième défaut rattaché à une autre dimension, avec sa conséquence | 0,5 |
| 3 | Troisième défaut rattaché à une autre dimension, avec sa conséquence | 0,5 |
| 4 | Trois règles de qualité tirées des défauts, appliquées à la saisie et à la source | 0,5 |
| 5 | Un indicateur de qualité précisé par sa formule, sa source, sa fréquence, sa cible et son axe | 0,5 |
| 6 | Dictionnaire de données défini et structuré (rubriques), illustré par quatre entrées du cas | 0,5 |
| 7 | Étapes du cycle de vie appliquées aux données du cas, stockage et archivage distingués, durées de l'annexe 2.1 reprises | 0,5 |
| 8 | Responsables : propriétaires, intendants, rôle de la DSI et instance d'arbitrage, nommés dans le cas | 0,5 |

**Réponse attendue**

**La qualité des données** (item 1) est leur aptitude à servir les usages qu'on en attend : préconiser, payer les adhérents, tracer un lot, analyser la qualité des blés. Elle s'apprécie selon plusieurs dimensions (F07 § 8.3) : l'**exactitude** (la valeur correspond à la réalité), la **complétude** (les données obligatoires sont renseignées), l'**unicité** (un objet n'est enregistré qu'une fois), la **cohérence** (une même donnée a la même valeur d'un outil à l'autre), l'**actualité** (la donnée est à jour), auxquelles on ajoute la **conformité** à un format ou à une liste de valeurs et la **traçabilité**.

**Trois défauts** (items 1 à 3, 0,5 pt chacun), parmi :
- **unicité** : 4 650 fiches d'exploitation actives pour 4 200 adhérents, soit environ 450 fiches en trop, une sur dix ; une société et ses associés ont chacun leur fiche (fiches 01842 « EARL DES TROIS NOYERS » et 03317 « M. Damien BARDELIN », à la même adresse), et les apports et les contrats sont répartis entre elles. Conséquence : la coopérative ne voit pas l'ensemble de la relation avec une exploitation (apports, contrats, conseil), les relevés et les statistiques par adhérent sont faussés ;
- **cohérence** : une même parcelle s'appelle 01842-07 dans le PGI, « Grand champ » dans l'outil de préconisation et P7 dans l'extranet, avec trois dates de mise à jour (2019, mars 2028, octobre 2027). Conséquence : on ne peut rapprocher ni les préconisations des apports, ni les surfaces d'un outil à l'autre, ni l'apport de la parcelle dont il provient ;
- **exactitude** : la même parcelle mesure 12,40 ha, 12,4 ha et 124 ha (virgule oubliée) ; certains adhérents décrivent dans l'extranet plus de surfaces que leur exploitation n'en compte. Conséquence : préconisations et besoins d'intrants calculés sur de fausses surfaces ;
- **complétude** : environ 3 % des parcelles du PGI sans surface ou à 0 ha ; le lot 28-V-115 sans tonnage ; surtout, aucun des quelque 1 200 lots vendus n'est relié à ses apports (« non renseigné »). Conséquence : la coopérative ne peut pas donner aux meuniers et aux malteurs la composition d'un lot, alors que les filières contractualisées sont le premier objectif d'« ORGELANDE 2032 » ;
- **conformité** : noms saisis librement, 14 graphies du blé tendre (« Blé tendre », « BLE », « blé t. »), une quarantaine de graphies pour 12 variétés (« GALVÉRINE », « Galverine », « galverine 2 »). Conséquence : aucune analyse fiable par culture ni par variété, ce qui empêche notamment le diagnostic de la qualité des blés ;
- **actualité** : environ 600 fiches d'adhérents sortis depuis plus de cinq ans jamais clôturées, rien n'est jamais supprimé. Conséquence : un fichier gonflé, et des données personnelles (nom, téléphone, coordonnées bancaires) conservées sans limite, contre le principe de conservation limitée du RGPD (annexe 2.5) et la règle interne de cinq ans (annexe 2.1 D).

Le défaut de fond est **organisationnel** : trois sources non reliées et personne qui réponde des données. Les corrections faites chacun dans son outil, sans prévenir les autres, entretiennent les incohérences.

**Trois règles de qualité** (item 4), parmi :
- **une saisie unique à la source** : chaque exploitation, chaque parcelle et chaque lot est créé une seule fois, dans le PGI, qui devient le référentiel ; l'outil de préconisation et l'extranet reprennent l'identifiant du PGI au lieu d'en créer un ;
- **une exploitation, une fiche** : avant toute création, recherche d'une fiche existante (nom, adresse, associés) ; les associés sont rattachés à la fiche de la société au lieu d'avoir chacun la leur ; fusion des 450 fiches en trop, contrôlée par le service des comptes des adhérents ;
- **des listes de valeurs** pour les cultures et les variétés (code et libellé, groupe « qualité » ou « rendement »), tenues par la direction agronomique, au lieu de la saisie libre ;
- **des contrôles de vraisemblance** : surface obligatoire, supérieure à zéro, au plus égale à la surface de l'exploitation, en hectares avec deux décimales ;
- **aucun lot sans apports** : un lot ne peut être enregistré que relié aux apports qui le composent, et le tonnage des apports doit correspondre à celui du lot ;
- **une correction à la source**, et non dans chaque outil, signalée à l'intendant des données.

**Un indicateur** (item 5), par exemple :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de lots tracés | lots vendus sous contrat de filière dont la composition (apports, adhérents, parcelles, variétés, analyses) est enregistrée dans le PGI / lots vendus sous contrat de filière × 100 | PGI (lots et apports) | hebdomadaire pendant la moisson, mensuelle ensuite | 100 % des lots sous contrat de filière dès la campagne 2029, contre aucun aujourd'hui | processus |

D'autres indicateurs sont acceptés s'ils portent les cinq rubriques et naissent d'un défaut relevé : taux de fiches en double (fiches rattachées à une même exploitation / fiches actives, environ 10 % aujourd'hui, cible inférieure à 1 %), taux de parcelles sans surface valide (environ 3 %, cible 0), part des variétés saisies dans la liste de valeurs (cible 100 %).

**Le dictionnaire de données** (item 6) est le référentiel qui décrit chaque donnée de façon partagée par tous les outils et toutes les directions (F07 § 1) ; il n'est pas un modèle de données. Ses rubriques : nom, définition métier, format et domaine de valeurs, règle de contrôle, source de référence (système maître), propriétaire, caractère personnel ou non, durée de conservation. Quatre entrées, par exemple :

| Donnée | Définition | Format et domaine de valeurs | Règle de contrôle | Source de référence | Propriétaire | Données personnelles | Conservation |
|---|---|---|---|---|---|---|---|
| Identifiant de la parcelle | code unique d'une parcelle exploitée par un adhérent | numéro de l'exploitation, tiret, numéro d'ordre (ex. 01842-07) | obligatoire, unique, jamais réutilisé ; repris par l'outil de préconisation et l'extranet | PGI | directrice agronomique | oui, rattaché à un exploitant identifié | cinq ans après la sortie de l'adhérent |
| Surface de la parcelle | surface cultivée de la parcelle | hectares, deux décimales | obligatoire, supérieure à 0, somme des parcelles au plus égale à la surface de l'exploitation | PGI | directrice agronomique | oui | idem |
| Variété semée | variété semée sur la parcelle pour une campagne | code et libellé de la liste des variétés ; groupe « qualité » ou « rendement » | choisie dans la liste, jamais en saisie libre | liste des variétés tenue dans le PGI | directrice agronomique | non en elle-même | idem |
| Composition du lot | liste des apports qui forment un lot vendu | identifiant du lot (ex. 28-V-114) relié aux identifiants des apports | au moins un apport ; tonnage des apports égal à celui du lot, à la tolérance près ; analyses renseignées | PGI | directeur de la collecte et des marchés | oui, par les adhérents et les parcelles d'origine | cinq ans après la livraison du lot |

Sont aussi acceptées les entrées « numéro d'exploitation », « culture », « tonnage du lot », « teneur en protéines ».

**Le cycle de vie** (item 7) suit les étapes du programme (F07 § 8.4) :
- **création** : une seule saisie, dans le PGI, par le service qui en a la charge (fiche à l'adhésion par le service des comptes des adhérents, parcelles et variétés au moment du plan de cultures, composition du lot dès sa constitution), avec les contrôles du dictionnaire ;
- **stockage** : dans le PGI, référentiel ; l'outil de préconisation et l'extranet en reçoivent une copie synchronisée, sans la modifier ; accès selon le rôle ;
- **usage** : préconisations, relevés d'apports, traçabilité des lots pour les meuniers et les malteurs (seulement ce que le contrat demande), analyses de la qualité des blés (question 2.2) ;
- **archivage** : à la sortie d'un adhérent ou après la livraison d'un lot, les données quittent l'usage courant ; elles sont conservées à part, en accès restreint, pendant les cinq ans fixés par le comité de direction. Archiver n'est pas stocker : c'est conserver hors usage courant, pour une durée et un motif définis ;
- **suppression** : au terme des cinq ans, suppression des données qui identifient l'ancien adhérent (seuls des chiffres agrégés par secteur et par culture sont gardés) et de la composition des lots ; purge immédiate des 600 fiches d'adhérents sortis depuis plus de cinq ans, après vérification, puis purge programmée chaque année et tracée.

**Les responsables** (item 8), à titre illustratif (le programme ne fixe pas une organisation normative) :
- **propriétaires des données** (responsables métier des définitions, des règles, des accès et de la qualité attendue) : M. Hervé LANGERAC, directeur de la collecte et des marchés, pour les apports, les analyses et les lots ; Mme Solène VAUDRIMONT, directrice agronomique, pour les parcelles, les cultures et les variétés ; M. Bruno ESCARVILLE, directeur administratif et financier, pour les fiches d'exploitation et les comptes des adhérents ;
- **intendante des données** : Mme Nadège ROUVERAIN, responsable des données, qui tient le dictionnaire, suit les indicateurs et anime les corrections, avec des correspondants dans les directions (un technicien-conseil référent, un responsable de silo, une personne du service des comptes des adhérents) ;
- **la DSI** met en œuvre les contrôles, la synchronisation entre le PGI, l'outil de préconisation et l'extranet, l'archivage et les purges ; elle n'est pas propriétaire du contenu ;
- **un comité des données**, réuni chaque trimestre par la directrice générale ou par le responsable de la transformation numérique avec les propriétaires, arbitre les règles et les priorités ; le DAMA-DMBOK (annexe 2.5) peut servir de référentiel pour organiser la démarche (gouvernance, qualité, données de référence, métadonnées).

**Réponses tolérées**
- Autres dimensions de la qualité (validité, intégrité, traçabilité, accessibilité) si elles sont définies et appliquées ; un même défaut rattaché à deux dimensions s'il est justifié (les 124 ha relèvent à la fois de l'exactitude et de la cohérence).
- Référentiel unique des exploitations et des parcelles tenu dans un outil de gestion des données de référence distinct du PGI, si le choix est justifié.
- Étapes du cycle de vie plus détaillées (collecte, traitement, partage, archivage, destruction), si les durées de l'annexe sont reprises et si stockage et archivage sont distingués.
- Responsable des données ou directeur des données (au sens de la gestion des données) placé auprès de la directrice générale, si les propriétaires restent dans les directions.
- Entrées du dictionnaire présentées en liste plutôt qu'en tableau.

**Erreurs fréquentes**
- *Défauts relevés sans dimension ni conséquence*, ou recopiés de l'annexe sans analyse (`JUR-T03`, `JUR-T01`).
- *Modèle de données ou requête à la place du dictionnaire* (`ET-23`, `JUR-T07`) — non demandés ; le dictionnaire n'est pas un modèle conceptuel.
- *Gouvernance réduite à un outil* ou à un nettoyage ponctuel des données, sans propriétaires ni règles à la source (`JUR-G10`, `ET-05`).
- *DSI désignée propriétaire du contenu des données*, alors que les définitions et la qualité attendue relèvent des directions.
- *Stockage et archivage confondus* ; durées de conservation inventées ou présentées comme légales, alors que l'annexe donne des règles internes.
- *Données personnelles des exploitants ignorées*, ou au contraire analyse juridique du RGPD (bases légales, droits des personnes), non demandée (`JUR-D04`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Dimensions de la qualité des données | définition et application | F07 § 8.3 | notion de cours |
| Dictionnaire de données, propriétaire et intendant | rubriques et rôles | F07 § 1 et 8.1 | notion de cours |
| Cycle de vie et archivage | création, stockage, usage, archivage, suppression | F07 § 8.4 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de gestion des données, onze domaines, dont la qualité et les données de référence | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |
| RGPD, règlement (UE) 2016/679 | finalités, minimisation, conservation limitée, en principe | `rgpd` ; F15 ; annexe 2.5 | en vigueur |

---

### 2.2 – Le diagnostic de la qualité des blés et l'outil décisionnel (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », appliquée à trois tableaux de chiffres ronds (constats, appréciation d'une affirmation, corrélation et causalité, biais, représentation par public) ; `2.2.d` « Outils décisionnels », appliquée à la critique d'une restitution annuelle par tableurs et à la recommandation d'un outil décisionnel en libre-service conçu sur papier (sources, pages, indicateur, conditions de réussite). Limites : aucun calcul statistique, aucun test, aucune manipulation d'outil, aucune marque imposée ; aucune expertise agronomique ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.2 (seuil de 11,5 % ; suivi parcellaire souscrit par un tiers des producteurs, qui livrent la moitié du blé, sur des surfaces deux fois plus grandes ; groupes de variétés ; récolte 2027 pluvieuse ; débat entre le directeur de la collecte et la directrice agronomique ; restitution annuelle de 40 pages ; attentes des techniciens, des adhérents et du président ; tableaux 1 à 3) ; annexe 2.1 (parcelles, graphies des variétés, lots non reliés) ; annexe 1.1 (55 % des adhérents utilisent l'extranet, tablettes des itinérants, plan « ORGELANDE 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Premier constat tiré du rapprochement d'au moins deux chiffres et interprété | 0,5 |
| a-2 | Deuxième constat argumenté de même | 0,5 |
| a-3 | Troisième constat argumenté de même | 0,5 |
| b-1 | Diagnostic : la météo explique les variations d'une récolte à l'autre, pas l'écart persistant entre adhérents suivis et non suivis d'un même secteur et d'une même année | 0,5 |
| b-2 | Limites de la lecture (corrélation et causalité, choix des variétés, biais de sélection, biais de confirmation des deux directeurs) et conclusion utile à la décision | 0,5 |
| b-3 | Représentation adaptée à chacun des trois publics, justifiée, avec un piège à éviter | 0,5 |
| c-1 | Restitution actuelle appréciée ; outil décisionnel en libre-service recommandé (sources, pages, indicateur principal à cinq champs), présenté comme une démarche et non comme un logiciel | 0,5 |
| c-2 | Deux conditions de réussite argumentées et tirées du cas | 0,5 |

**Réponse attendue**

**a) Trois constats** (0,5 pt chacun), parmi :
- **un écart stable d'environ 20 points en faveur du suivi parcellaire** : 72 % contre 52 % en 2026, 52 % contre 30 % en 2027, 68 % contre 48 % en 2028 ; le même écart de 20 points se retrouve dans chacun des six secteurs en 2028, y compris sur le plateau (56 % contre 36 %). L'écart ne dépend ni de l'année ni du secteur ;
- **une chute commune en 2027** : la part du blé au seuil recule d'environ 20 points pour tous (de 72 % à 52 % avec suivi, de 52 % à 30 % sans suivi, de 62 % à 41 % pour l'ensemble), l'année du printemps pluvieux et de la moisson retardée ; la remontée de 2028 reste incomplète (58 % contre 62 % en 2026). L'écart entre les deux groupes ne se réduit pas en 2027 (22 points) : le suivi protège au moins autant les mauvaises années ;
- **le poids des variétés** : les adhérents suivis livrent 60 % de variétés « qualité », contre 25 % pour les autres ; à groupe de variétés égal, l'écart n'est plus que de 10 points (80 % contre 70 %, 50 % contre 40 %). La moitié environ de l'écart de 20 points tient donc au choix des variétés, et l'écart entre les deux groupes de variétés (30 points) est plus grand que celui qui sépare suivis et non suivis ;
- **le poids des sols** : le plateau (sols superficiels) est à 46 %, contre 64 % pour la vallée (sols profonds), où la part du blé livrée par des adhérents suivis est la même (50 %) ; même parmi les adhérents suivis, le plateau reste à 56 % contre 74 % dans la vallée. L'écart lié aux sols (18 points) est presque aussi grand que l'écart lié au suivi.

**b) Le diagnostic** (b-1 et b-2) :
- **La directrice agronomique a raison sur un point** : la météo explique la variation d'une récolte à l'autre. En 2027, tous les groupes et tous les secteurs reculent ensemble d'environ 20 points ; le conseil n'a pas changé d'une année à l'autre, la météo si.
- **Elle a tort de dire que le conseil n'y est pour rien** : dans un même secteur et une même année, tous les adhérents ont eu la même météo ; l'écart de 20 points entre adhérents suivis et non suivis, constant dans les six secteurs et sur trois récoltes, ne peut donc pas venir de la météo. Le directeur de la collecte n'a pas davantage raison : les adhérents suivis ont mieux résisté en 2027 que les autres ; la mauvaise récolte 2027 ne prouve pas que le conseil soit insuffisant.
- **Mais une corrélation n'est pas une causalité** (b-2) : on ne peut pas attribuer tout l'écart au conseil.
  - La moitié de l'écart tient au **choix des variétés**, qui appartient à l'adhérent, même si le technicien en parle avant les semis : il peut être un effet du conseil ou du profil de l'adhérent.
  - **Biais de sélection** : les adhérents suivis ont choisi de souscrire le suivi ; leurs surfaces de blé sont deux fois plus grandes ; ils peuvent être plus techniques, mieux équipés, ou avoir de meilleures terres. Une partie de l'écart restant de 10 points peut venir de ces différences, et non du conseil.
  - Les tableaux donnent des parts de tonnage sur trois récoltes, sans le détail par exploitation ni par parcelle (les lots ne sont pas reliés aux parcelles, annexe 2.1).
  - Les deux directeurs lisent les chiffres à travers la défense de leur direction : **biais de confirmation** ; l'année 2027 sert d'**ancrage** au débat.
- **Conclusion pour la décision** : le conseil est associé à une meilleure qualité, la météo explique les années ; pour mesurer l'effet propre du suivi, il faut comparer des adhérents de même secteur, de même variété et de taille voisine, suivre ceux qui souscrivent avant et après leur souscription, et relier les apports aux parcelles. En attendant, la coopérative peut proposer le suivi parcellaire et les variétés « qualité » en priorité aux producteurs dont le blé est destiné aux contrats meuniers, et trancher le débat par les données plutôt que par les opinions.

**Les représentations par public** (b-3) :
- **conseil d'administration** : une page ; une courbe de la part du blé au seuil sur les trois récoltes, pour les adhérents suivis, non suivis et l'ensemble, avec une ligne pour la cible ; ou une jauge pour la dernière récolte ; deux ou trois phrases d'explication (« pourquoi »), comme le demande le président ;
- **techniciens-conseil** : des barres groupées par variété et par secteur, avec et sans suivi, et la liste de leurs adhérents triée par résultat, filtrable par parcelle et par récolte ; lisibles sur l'écran d'une tablette ;
- **adhérents** : des barres comparant « mon exploitation », la moyenne de mon secteur et la moyenne des adhérents suivis du secteur, pour chaque récolte, avec la ligne du seuil ; seuls des chiffres agrégés pour les autres adhérents.
- Pièges à éviter : un secteur (camembert) pour une évolution, un axe tronqué qui grossit les écarts, des tonnages au lieu de parts, qui avantagent les grands secteurs.

**c) La restitution actuelle** (c-1) est un rapport annuel, non un outil de décision : il arrive en décembre, après les semis et trop tard pour le conseil du printemps ; il demande trois semaines de retraitement manuel dans des tableurs (erreurs, dépendance envers le service de la collecte) ; ses 40 pages ne sont pas lues ; il ne descend ni à la parcelle ni à l'adhérent ; ses chiffres diffèrent de ceux du service commercial, faute de définition commune ; les adhérents en sont exclus.

**L'outil recommandé** (c-1) : une démarche d'informatique décisionnelle en libre-service, où chaque utilisateur consulte et filtre lui-même les résultats, sans demander une extraction :
- **sources** : analyses des apports enregistrées dans le PGI ; référentiel des exploitations, des parcelles et des variétés (question 2.1) ; souscriptions au suivi parcellaire et plans de fertilisation ; lots et contrats de filière ;
- **chaîne** : extraction automatique, nettoyage selon le dictionnaire de données (graphies des variétés, doublons), chargement dans un entrepôt de données (faits : apports analysés ; axes : adhérent, parcelle, variété, secteur, récolte, suivi), restitution ; rafraîchissement quotidien pendant la moisson ;
- **pages** : synthèse du conseil d'administration ; portefeuille du technicien (ses adhérents, filtres par secteur, variété, parcelle, récolte et suivi) sur sa tablette ; espace de l'adhérent sur « Mon ORGELANDE » (ses parcelles comparées à son secteur) ; droits d'accès : chaque adhérent ne voit que ses données, chaque technicien son portefeuille ;
- **indicateur principal** :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part du blé au seuil des contrats meuniers | tonnage de blé dont l'analyse atteint au moins 11,5 % de protéines / tonnage de blé collecté × 100, par adhérent, parcelle, variété, secteur et suivi | analyses des apports du PGI, rattachées aux parcelles et aux variétés par le référentiel | quotidienne pendant la moisson, puis comparée à chaque récolte | au moins 65 % à la récolte 2030, contre 58 % en 2028 | client |

**Deux conditions de réussite** (c-2), parmi :
- **des données fiables et des définitions communes** : référentiel des parcelles et des variétés, apports reliés aux parcelles, une seule définition de « blé au seuil » partagée par la collecte et le service commercial, un propriétaire de l'indicateur (question 2.1) ;
- **l'accompagnement et la culture de la donnée** : formation des techniciens à la lecture des pages et au diagnostic, soutien affiché de la directrice générale et des deux directeurs, qui acceptent de trancher leur débat par les chiffres ;
- **un accès pour tous** : consultation hors connexion sur les tablettes dans les zones mal couvertes ; pour les 45 % d'adhérents qui n'utilisent pas l'extranet, une restitution par le technicien ou sur papier, conformément au quatrième objectif d'« ORGELANDE 2032 » ;
- **la confiance des adhérents** : droits d'accès stricts, comparaisons seulement agrégées, données des exploitants protégées selon les principes du RGPD (annexe 2.5).

**Réponses tolérées**
- Autres constats exacts tirés des tableaux, par exemple la part de blé livré par les adhérents suivis, plus élevée dans le nord (60 %) que dans l'ouest (40 %).
- Nuage de points, carte des secteurs en parts ou petits graphiques répétés par secteur, s'ils sont justifiés par le message.
- Tableur avancé partagé à titre transitoire, si ses limites sont dites (volumes, versions, traçabilité) et si la cible reste un outil décisionnel alimenté automatiquement.
- Exemple d'outil cité comme illustration, sans en faire la solution.
- Autre indicateur principal (part des apports reliés à une parcelle, écart entre adhérents suivis et non suivis) s'il porte les cinq rubriques.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) : « le suivi fait gagner 20 points », sans voir le choix des variétés ni le biais de sélection.
- *Affirmation acceptée ou rejetée en bloc*, sans distinguer l'effet des années et l'écart entre groupes (`JUR-T03`).
- *Constats qui paraphrasent un seul chiffre*, sans rapprochement ni interprétation (`JUR-T08`).
- *Outil décisionnel réduit à un logiciel* (`ET-05`, `JUR-D02`), ou chaîne sans entrepôt ni nettoyage (`JUR-D01`).
- *Même graphique pour tous les publics*, ou camembert pour une évolution.
- *Calcul statistique ou test proposé* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Choix d'un graphique, biais de lecture, corrélation et causalité | méthode | F08 § 5 | notion de cours |
| Chaîne décisionnelle et outils en libre-service | méthode | F08 § 1 et 6 | notion de cours |
| Indicateur à cinq rubriques | formule, source, fréquence, cible, axe | F08 § 3 ; F09 § 4 | notion de cours |

---

### 2.3 – L'hébergement des données agronomiques (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique », appliquée à l'hébergement de données agronomiques massives et variées : caractéristiques du Big Data, modèles de l'informatique en nuage, limites d'une salle informatique interne, souveraineté au-delà de la localisation, dépendance envers un fournisseur non européen, SecNumCloud et Data Act cités en principe, choix argumenté. Limites : aucune expertise des serveurs et des réseaux, aucune analyse juridique, aucune sécurité de l'hébergement au-delà de la souveraineté, aucune valorisation financière des données, aucune comparaison chiffrée.

**Annexes mobilisées** : annexe 2.3 (nature, volumes et rythme des données ; salle du siège saturée ; trois solutions ; droit applicable au groupe GRANOVELT ; extraits de la proposition ; témoignages du président, d'une adhérente et de la directrice agronomique) ; annexe 2.5 (RGPD, Data Act, SecNumCloud) ; annexe 1.1 (projet coopératif, PGI au siège, DSI de 22 personnes).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Big Data défini par ses caractéristiques, appliquées aux données agronomiques (volume, variété, vélocité, véracité, valeur) | 0,5 |
| 2 | Informatique en nuage et centres de données : modèles de service, élasticité, limites de la salle du siège, appliqués aux trois solutions | 0,5 |
| 3 | Souveraineté numérique définie au-delà de la localisation (droit applicable, dépendance, maîtrise de l'usage des données) et appliquée à GRANOVELT | 0,5 |
| 4 | Trois solutions comparées sur des critères explicites | 0,5 |
| 5 | Solution recommandée de façon argumentée, avec deux conditions de mise en œuvre | 0,5 |

**Réponse attendue**

**Le Big Data** (item 1) désigne des données dont le volume, la variété et la vitesse de production dépassent les capacités des outils et des infrastructures habituels ; on y ajoute la véracité et la valeur (F07, tableau du § 0). Toutes ces caractéristiques se retrouvent dans le cas :
- **volume** : environ 5 To en 2026, 20 To en 2028, 60 To prévus en 2030, soit un volume multiplié par quatre en deux ans, puis par trois ;
- **variété** : images satellitaires, cartes de modulation, données de rendement, mesures de capteurs, à côté des données structurées du PGI ;
- **vélocité** : mesures toutes les quinze minutes ; cartes et alertes à traiter en quelques heures, utiles quelques jours seulement ;
- **véracité** : images rendues inutilisables par les nuages, capteurs à contrôler ;
- **valeur** : préconisations, conseil d'azote, qualité des blés ; une valeur qui suppose des outils d'analyse et des compétences.

Conséquence : il faut une capacité de stockage et de calcul qui suive la croissance et les pointes de la saison.

**L'informatique en nuage et les centres de données** (item 2) : l'informatique en nuage fournit à la demande, par le réseau, des ressources hébergées dans les centres de données d'un prestataire : infrastructure (IaaS), plateforme (PaaS) ou application complète (SaaS) (F03 § 5.1). Elle apporte l'élasticité et le paiement à l'usage, au prix d'une dépendance envers le prestataire et de coûts qui croissent avec le volume. Dans le cas :
- **la salle du siège** est un centre de données interne saturé (place, climatisation, alimentation électrique), sans compétences pour ces volumes ; l'étendre coûte environ 800 k€ pour quatre ans de capacité, alors que le volume triplera d'ici 2030 ;
- **OSMAREL** offre stockage et calcul à la demande (IaaS ou PaaS) : la coopérative garde le choix de ses outils d'analyse ;
- **GRANOVELT** offre un service complet (SaaS) : hébergement et outils prêts à l'emploi, mais la coopérative ne maîtrise plus ni les outils ni les règles d'usage.
Quel que soit le modèle, la coopérative reste responsable des données qu'elle confie (responsabilité partagée ; RGPD, annexe 2.5).

**La souveraineté numérique** (item 3) est la capacité d'une organisation à garder la maîtrise de ses données et de ses outils : où sont les données, quel droit s'applique au prestataire, qui peut les utiliser, et peut-on en sortir (F07 § 8.5). Elle ne se réduit pas à la localisation des serveurs. La proposition de GRANOVELT l'illustre :
- les centres de données sont dans l'Union européenne, mais **le droit du pays du siège** peut obliger le groupe à communiquer les données à ses autorités (annexe 2.3) : la localisation ne suffit pas ;
- **la gratuité se paie en données** : les données des parcelles serviraient à « développer de nouvelles offres » d'un groupe qui vend des semences et des produits de protection des plantes. Il en saurait davantage sur les pratiques des adhérents que la coopérative elle-même, ce que refuse le président. La forme « agrégée » n'est pas définie ;
- **la dépendance** : export « au format de la plateforme » seulement, conditions modifiables avec trois mois de préavis, et aucune garantie au-delà de cinq ans : une fois les données et les usages installés, la coopérative ne pourrait guère en sortir ;
- **la confiance des adhérents**, qui sont à la fois les propriétaires et les fournisseurs des données de la coopérative, est en jeu (question de l'adhérente : « qui les verra ? ») ; le Data Act (annexe 2.5) va dans le sens de l'accès des utilisateurs de produits connectés à leurs données, de leur partage et du changement de fournisseur de services en nuage. Les données des exploitants identifiés sont des données personnelles (RGPD, annexe 2.5).

**La comparaison** (item 4) :

| Critère | 1. GRANOVELT | 2. OSMAREL | 3. Extension de la salle |
|---|---|---|---|
| Capacité et élasticité | forte | forte, à la demande | limitée à environ quatre ans |
| Outils d'analyse | prêts à l'emploi | à choisir et à installer | à choisir et à installer |
| Souveraineté | faible : droit extra-européen, usage des données par un fournisseur d'intrants | forte si la qualification SecNumCloud est confirmée | forte |
| Dépendance et réversibilité | forte dépendance, format propriétaire, conditions modifiables | à négocier, changement de fournisseur facilité par le Data Act | aucune envers un tiers |
| Coût et compétences | aucun frais pendant cinq ans, mais payé en données | environ 100 k€ par an, croissant avec le volume ; compétences à acquérir | environ 800 k€ d'investissement et une à deux personnes de plus |

**La recommandation** (item 5) : **l'hébergement en nuage européen d'OSMAREL** pour les données agronomiques, le PGI restant pour l'instant au siège. C'est la seule solution qui concilie la croissance des volumes, l'élasticité et la maîtrise des données que demandent le président et les adhérents ; GRANOVELT sacrifie la souveraineté et la confiance au gain immédiat, et l'extension de la salle serait saturée avant 2032 et mobiliserait une DSI sans compétences pour ces volumes. Deux conditions, parmi :
- **vérifier que l'offre précise est qualifiée SecNumCloud par l'ANSSI** : une « conformité » annoncée n'est pas une qualification (annexe 2.5) ;
- **prévoir dès le contrat la réversibilité** : restitution des données dans des formats ouverts, localisation dans l'Union européenne, interdiction de tout usage des données par l'hébergeur ;
- **définir avec le conseil d'administration les règles d'usage et de partage des données agronomiques** : finalités, accès des adhérents à leurs données et récupération de celles-ci, aucune cession à un tiers sans accord, information des adhérents ;
- **acquérir rapidement les compétences et les outils d'analyse** (recrutement, formation, outil choisi par la coopérative), pour répondre vite au besoin d'outils d'analyse des techniciens ;
- **suivre les coûts**, qui croissent avec le volume (environ trois fois plus en 2030 si le volume triple).

**Réponses tolérées**
- Solution hybride : PGI et données de gestion au siège, données agronomiques chez OSMAREL, si elle est argumentée.
- Outils d'analyse de GRANOVELT utilisés sans lui confier le stockage, avec interdiction contractuelle de réutiliser les données, si les risques de souveraineté sont analysés.
- Extension de la salle recommandée à titre transitoire, si ses limites (capacité, compétences, croissance des volumes) sont reconnues.
- Les « 3 V » seulement, s'ils sont tous appliqués au cas.

**Erreurs fréquentes**
- *Souveraineté réduite à la localisation des serveurs* (`ET-37`) : « les serveurs de GRANOVELT sont en Europe, donc il n'y a pas de risque ».
- *Gratuité prise pour une absence de coût*, sans voir que les données servent de paiement.
- *Modèles de l'informatique en nuage confondus* (`ET-30`), ou nuage présenté comme une externalisation totale qui décharge la coopérative de sa responsabilité.
- *Conformité annoncée prise pour une qualification SecNumCloud* ; norme, référentiel et solution confondus (`ET-01`, `JUR-S06`).
- *Expertise technique des infrastructures* (serveurs, réseaux) ou analyse juridique du Data Act et du RGPD (`JUR-T12`) — exclues par l'énoncé.
- *Recommandation sans critères ni conditions* (`JUR-G11`, `JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Big Data | caractéristiques | F07 § 0 | notion de cours |
| Modèles de l'informatique en nuage, responsabilité partagée, réversibilité et souveraineté | définitions et application | F03 § 5 ; F07 § 8.5 | notion de cours |
| SecNumCloud, version 3.2 (8 mars 2022), ANSSI | qualification d'offres en nuage, protection contre les lois extra-européennes, en principe | `secnumcloud_3_2` ; F03 § 5.3 ; annexe 2.5 | en vigueur |
| Data Act, règlement (UE) 2023/2854 | accès et partage des données des produits connectés, changement de fournisseur de services en nuage, en principe | `data_act` ; F07 § 8.5 ; annexe 2.5 | en vigueur |
| RGPD, règlement (UE) 2016/679 | données des exploitants identifiés, responsabilité de l'organisation qui confie ses données, en principe | `rgpd` ; F15 ; annexe 2.5 | en vigueur |

---

### 2.4 – Le coût complet et le retour sur investissement du projet « Parcelles connectées » (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », appliquée à un projet de capteurs connectés : coût complet sur cinq ans reconstitué de tête à partir de sommes rondes, coûts directs, indirects et cachés distingués, dépenses d'investissement et de fonctionnement, retour sur investissement annoncé recalculé et critiqué. Limites : aucun calcul actualisé, aucun taux, aucune analyse d'écarts, aucune règle comptable ; ce n'est pas le coût complet d'un produit ; aucune procédure de choix d'un prestataire.

**Annexes mobilisées** : annexe 2.4 (coûts du fournisseur, 750 k€ ; économie annoncée de 375 k€ par an et remboursement en deux ans ; coûts omis estimés par le directeur administratif et financier ; dépenses d'investissement et de fonctionnement ; bénéficiaires des économies ; absence de mesure de référence ; position de la directrice générale) ; annexe 2.3 (hébergement commun des données) ; annexe 1.1 (45 techniciens-conseil, plan « ORGELANDE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | TCO défini (tous les coûts du cycle de vie, sans actualisation) et opposé au prix annoncé par le fournisseur | 0,5 |
| 2 | Coûts directs, indirects et cachés distingués et chiffrés à partir de l'annexe | 0,5 |
| 3 | Coût complet de 1 500 k€ sur cinq ans, double du coût annoncé, et lecture (dépenses d'investissement et de fonctionnement, coût par adhérent pilote, postes non chiffrés) | 0,5 |
| 4 | ROI et délai de récupération définis ; ROI recalculé de tête avec le coût complet (25 % au lieu de 150 %) ; délai lu de façon cohérente et méthode dite : le coût complet représente quatre années d'économies au lieu de deux, ou délai au sens strict (investissement / économie annuelle nette) d'un peu plus de deux ans et demi | 0,5 |
| 5 | Limites du retour annoncé (gains supposés, absence de mesure de référence, bénéficiaires, gains qualitatifs ignorés) et conclusion utile à la décision | 0,5 |

**Réponse attendue**

**Le coût complet de possession (TCO)** (item 1) est la somme de tous les coûts d'un actif ou d'un service de système d'information sur sa durée de vie : acquisition, mise en œuvre, exploitation, support, formation, renouvellement et sortie, y compris les coûts que personne ne facture (F09 § 3.1). Il ne s'actualise pas. SOLVINAR ne présente que son prix (750 k€) : ce n'est pas le coût complet pour la coopérative.

**Les trois catégories de coûts** (item 2), sur cinq ans :
- **coûts directs**, imputables au seul projet : matériel 300 k€, abonnements 300 k€, intégration au PGI et à l'extranet 100 k€, formation 50 k€, auxquels s'ajoutent deux postes omis par le fournisseur, le remplacement des capteurs (100 k€) et les relais radio des zones mal couvertes (50 k€) ; soit 900 k€ ;
- **coûts indirects**, ressources communes à plusieurs activités dont une part revient au projet : stockage et traitement des données sur l'hébergement commun des données agronomiques (100 k€, annexe 2.3) et assistance aux pilotes par le support de la DSI (100 k€) ; soit 200 k€ ;
- **coûts cachés**, qui n'apparaissent dans aucun budget : le temps des techniciens-conseil (400 k€), pris sur leur temps actuel, donc sur le conseil des autres adhérents.

**Le coût complet** (item 3) : 750 k€ annoncés + 750 k€ omis = **1 500 k€ sur cinq ans**, soit le double du prix du fournisseur, ou environ 1 000 € par adhérent pilote et par an (1 500 k€ pour 300 pilotes pendant cinq ans). Les dépenses d'investissement (matériel et intégration, 400 k€, la première année) ne représentent qu'un peu plus du quart du total : l'essentiel est fait de dépenses de fonctionnement (1 100 k€), qui continueront après cinq ans. Restent non chiffrés : la sortie (récupération des données de la plateforme du fournisseur), les capteurs au-delà de la garantie, et une éventuelle généralisation au-delà des 300 pilotes.

**Le retour sur investissement** (item 4) rapporte le gain net au coût : ROI = (gains − coûts) / coûts ; le délai de récupération est le temps nécessaire pour que les gains cumulés couvrent le coût (coût / gain annuel) (F09 § 3.3). Avec l'économie annoncée de 375 k€ par an :
- **chiffres du fournisseur** : 750 / 375 = deux ans ; sur cinq ans, 1 875 k€ de gains, soit un ROI de 150 % ;
- **avec le coût complet**, en reprenant la lecture du fournisseur, le coût de cinq ans représente 1 500 / 375 = **quatre années** d'économies, et non deux ; ROI sur cinq ans de (1 875 − 1 500) / 1 500 = **25 %** ;
- **au sens strict**, le délai de récupération rapporte l'investissement (400 k€) à l'économie annuelle nette des dépenses de fonctionnement (375 − 1 100 / 5 = 375 − 220 = 155 k€) : un peu plus de deux ans et demi, contre un peu plus d'un an avec les seuls chiffres du fournisseur (400 / (375 − 70) = 400 / 305). Le « deux ans » annoncé mélange donc l'investissement et les dépenses de fonctionnement de cinq ans ;
- si la première campagne ne produit aucune économie (installation, prise en main), les gains de quatre ans (1 500 k€) couvrent tout juste le coût complet : ROI nul.

**Les limites du retour annoncé** (item 5), parmi :
- **un dénominateur incomplet** : la moitié des coûts est omise ;
- **des gains supposés** : une moyenne mesurée chez d'autres clients, dans d'autres régions, sur deux campagnes seulement, que la météo peut faire varier ; aucune mesure de la consommation actuelle d'intrants des pilotes ne permettra de la vérifier ;
- **le bénéficiaire** : les économies d'intrants reviennent aux adhérents pilotes, alors que la coopérative supporte les coûts ; le retour pour la coopérative doit se mesurer autrement ;
- **des gains qualitatifs ignorés** : qualité des blés et accès aux contrats meuniers (question 2.2), fidélité des adhérents, données utiles au conseil, réponse au deuxième objectif d'« ORGELANDE 2032 » ; ils ne se chiffrent pas facilement mais comptent dans la décision ;
- **la durée de vie** : un tiers des capteurs à remplacer en cinq ans malgré la garantie annoncée ;
- **un ratio simple** qui ne tient pas compte du moment où gains et coûts surviennent.

**Conclusion** : présenter à la directrice générale un dossier de décision fondé sur le coût complet de 1 500 k€ et sur des gains à mesurer : établir une mesure de référence chez les pilotes avant l'installation, comparer avec des adhérents non équipés, faire le point après deux campagnes avant toute généralisation, et suivre des indicateurs d'usage et de résultat (économie d'intrants mesurée, part du blé au seuil, alertes suivies d'une action).

**Réponses tolérées**
- Autre classement justifié : assistance aux adhérents ou relais radio classés parmi les coûts cachés, temps des techniciens classé parmi les coûts indirects s'il est présenté comme une ressource partagée ; l'essentiel est le total de 1 500 k€ et la distinction argumentée.
- Coût ramené par adhérent pilote ou par an (300 k€ par an en moyenne).
- Mention du fait que le délai de récupération ne dit rien de ce qui se passe après le remboursement.
- Analyse fondée sur le seul délai de récupération, si le ROI est défini.
- Délai calculé au sens strict (environ deux ans et demi), si la méthode est dite.
- Critique de la surface retenue : 25 000 ha pour 300 pilotes, soit plus de 80 ha de blé et de maïs par pilote, alors qu'un adhérent exploite en moyenne environ 40 ha (170 000 ha pour 4 200 adhérents, annexe 2.1) : l'économie suppose de choisir les pilotes parmi les plus grandes exploitations, sinon elle est surestimée.

**Erreurs fréquentes**
- *TCO confondu avec le prix d'achat* ou avec le ROI (`ET-33`) ; coûts cachés oubliés.
- *Calcul actualisé* — non demandé ; calcul faux d'un total pourtant faisable de tête.
- *Économie annoncée acceptée sans critique*, ou rejetée sans argument (`JUR-T03`).
- *Projet jugé sur les seuls chiffres*, sans les gains qualitatifs ni la question du bénéficiaire (`JUR-A03`).
- *Coût complet d'un produit agricole ou analyse d'écarts* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TCO, coûts directs, indirects et cachés, dépenses d'investissement et de fonctionnement | définition, postes, horizon | F09 § 2 et 3.1 | notion de cours |
| ROI et délai de récupération | définitions, calcul de tête, limites | F09 § 3.3 | notion de cours |
