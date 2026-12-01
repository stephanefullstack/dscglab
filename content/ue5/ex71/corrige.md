# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 71 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 8.1, rôles ; § 8.3, qualité ; § 8.4, cycle de vie ; § 8.5, souveraineté ; § 8.6, valeur des données), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, indicateurs ; § 5, représentations et biais ; § 6, outils décisionnels), F03 architecture et informatique en nuage (§ 5.3, réversibilité, souveraineté, SecNumCloud), F11 registres distribués et crypto-actifs (§ 1, fonctionnement ; § 2, usages, grille d'opportunité et limites ; § 3.1, MiCA ; § 3.4, ISO 22739), fiche commune `commun/fiches/sapin2_lcbft_mica.md` (§ 3, champ de MiCA et jetons de monnaie électronique), glossaire, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle logique exécuté, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 La traçabilité des pièces | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 La qualité des données techniques | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 1,5 |
| 2.3 L'analyse des rebuts de 2026 | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.4 Programmes, données des clients et hébergement | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques ; `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ; `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 3 |
| 2.5 Le registre des certificats d'AVERNYS | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 2 |
| **Dossier 2 – Organiser et exploiter les données de fabrication, de qualité et des clients** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, dimensions de la qualité et rôles de la gouvernance, analyses descriptive et exploratoire, outils décisionnels en libre-service, choix d'une représentation, valeur d'usage et valeur d'échange des données, souveraineté numérique et SecNumCloud, registre distribué à permission, vocabulaire de l'ISO 22739, champ de MiCA) environ 2,75 points (les items 2.1-1 et 2.1-4, et la moitié des items 2.2-1, 2.3 a, 2.3 c-1, 2.4 a-1, 2.4 b-1, 2.5 b-1 et 2.5 b-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10,25 points, soit près de 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – La traçabilité des pièces (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (huit entités, six associations hiérarchiques, une association plusieurs à plusieurs porteuse d'un attribut, des cardinalités minimales nulles à lire dans le texte), puis usage du modèle pour répondre à une demande de traçabilité. Aucune requête ; modèle physique seulement nommé ; ni fournisseur, ni usine, ni client, ni gamme théorique dans le modèle.

**Annexes mobilisées** : annexe 2.1 (lot de titane suspect, neuf jours de recherche, demande d'AVERNYS, sources actuelles ; règles de gestion RG1 à RG8) ; annexe 1.1 (quatre usines, MES à Valcor seulement, trois progiciels de gestion, projet FRAISURE) ; annexe 2.3 D (lot enregistré sur la fiche de rebut à Valcor seulement).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Huit entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG8, sans attribut répété ; indice de plan en vigueur dans la référence et indice appliqué dans l'ordre, usine en attribut de l'ordre, fournisseur en attribut du lot, version du programme dans l'opération | 0,5 |
| 2 | Six associations hiérarchiques (porter sur, appartenir, subir, réaliser sur la machine, contrôler, ouvrir), avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles | 0,5 |
| 3 | Association plusieurs à plusieurs consommer, porteuse de la quantité consommée, avec ses cardinalités | 0,5 |
| 4 | Règles de passage énoncées ; modèle logique de neuf tables : clés primaires, clés étrangères (#), table Consommation à clé composée | 0,5 |
| b | Chemin de la demande d'AVERNYS dans le modèle (lot, consommation, ordre, pièces expédiées) et chemin inverse ; une limite (pièces d'un ordre qui a consommé plusieurs lots) ; une condition (saisie à la source dans les quatre usines, numérotation commune des lots, base unique) | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour l'association plusieurs à plusieurs) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Référence** (<u>code_reference</u>, designation, famille, indice_plan_vigueur) (RG1) ;
- **Ordre de fabrication** (<u>num_of</u>, date_lancement, quantite_a_fabriquer, usine, indice_plan_applique) (RG2) ;
- **Pièce** (<u>num_serie</u>, date_fin_fabrication, date_expedition) (RG3) ;
- **Lot de matière** (<u>num_lot</u>, num_coulee, nuance, fournisseur, ref_certificat_matiere) (RG4) ;
- **Machine** (<u>num_machine</u>, designation_machine, nb_axes) (RG5) ;
- **Opération** (<u>num_operation</u>, libelle_operation, date_heure_operation, version_programme) (RG6) ;
- **Contrôle** (<u>num_controle</u>, caracteristique, valeur_mesuree, resultat, date_controle) (RG7) ;
- **Non-conformité** (<u>num_nc</u>, date_ouverture, cause, decision) (RG8).

Quatre choix font la qualité du modèle :
- l'**indice de plan** apparaît deux fois, sous deux noms et avec deux sens : l'indice en vigueur appartient à la référence, l'indice appliqué au lancement appartient à l'ordre ; c'est ce second attribut qui dira, pour une pièce livrée, selon quel plan elle a été faite ;
- la **version du programme** appartient à l'opération, et non à la machine ni à la référence : elle permet de retrouver les pièces usinées avec un programme périmé (annexe 2.2) ;
- l'**usine** et le **fournisseur** restent des attributs, de l'ordre et du lot, puisque l'annexe exclut de les modéliser ;
- la **quantité consommée** n'appartient ni à l'ordre ni au lot : elle dépend du couple ordre-lot, c'est un attribut d'association.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| porter_sur | Ordre **1,1** — Référence **0,n** | un ordre porte sur une seule référence ; une nouvelle référence peut n'avoir encore aucun ordre (RG2) |
| appartenir | Pièce **1,1** — Ordre **0,n** | une pièce appartient à un seul ordre ; un ordre qui vient d'être lancé peut n'avoir encore aucune pièce (RG3) |
| consommer (quantite_consommee) | Ordre **1,n** — Lot **0,n** | un ordre consomme au moins un lot ; un lot peut servir à plusieurs ordres, ou à aucun s'il est en stock ; la quantité dépend du couple ordre-lot (RG4) |
| subir | Opération **1,1** — Pièce **1,n** | une opération est réalisée sur une seule pièce ; toute pièce a subi au moins une opération (RG6) |
| realiser_sur | Opération **1,1** — Machine **0,n** | une opération est réalisée sur une seule machine ; une machine nouvellement installée peut n'en avoir réalisé aucune (RG6) |
| controler | Contrôle **1,1** — Pièce **0,n** | un contrôle porte sur une seule pièce ; une pièce en cours peut n'avoir encore subi aucun contrôle (RG7) |
| ouvrir_sur | Non-conformité **1,1** — Pièce **0,n** | une non-conformité est ouverte sur une seule pièce ; la plupart des pièces n'en ont aucune (RG8) |

**Le modèle logique** (0,5 pt pour les règles et les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (porter_sur, appartenir, subir, realiser_sur, controler, ouvrir_sur), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée, la cardinalité étant 1,1 ;
3. une association dont toutes les pattes ont une cardinalité maximale n (consommer) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; son attribut devient une colonne de cette table.

- Reference (<u>code_reference</u>, designation, famille, indice_plan_vigueur)
- OrdreFabrication (<u>num_of</u>, date_lancement, quantite_a_fabriquer, usine, indice_plan_applique, #code_reference)
- Piece (<u>num_serie</u>, date_fin_fabrication, date_expedition, #num_of)
- LotMatiere (<u>num_lot</u>, num_coulee, nuance, fournisseur, ref_certificat_matiere)
- Consommation (<u>#num_of, #num_lot</u>, quantite_consommee)
- Machine (<u>num_machine</u>, designation_machine, nb_axes)
- Operation (<u>num_operation</u>, libelle_operation, date_heure_operation, version_programme, #num_serie, #num_machine)
- Controle (<u>num_controle</u>, caracteristique, valeur_mesuree, resultat, date_controle, #num_serie)
- NonConformite (<u>num_nc</u>, date_ouverture, cause, decision, #num_serie)

Les cardinalités minimales 1 (un ordre consomme au moins un lot, une pièce a subi au moins une opération) ne se traduisent pas par une clé : elles se contrôlent à la saisie. La date d'expédition reste vide tant que la pièce n'est pas livrée. Le modèle physique (types, index sur les clés étrangères, dont #num_lot dans Consommation pour accélérer la recherche) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – La réponse à la demande d'AVERNYS*

**Le chemin** (0,5 pt avec la limite et la condition) : à partir du lot suspect, la table Consommation donne les ordres de fabrication qui l'ont consommé ; la table Piece donne les pièces de ces ordres (#num_of) ; celles dont la date d'expédition est renseignée sont les pièces livrées. Le chemin inverse part du numéro de série d'une pièce livrée, remonte à son ordre, puis aux lots consommés par cet ordre, avec leur numéro de coulée, leur fournisseur et leur certificat matière. Le même modèle répond à d'autres questions de traçabilité : pièces usinées avec une version périmée d'un programme (Operation), pièces d'un lot qui ont déjà eu une non-conformité.

**La limite** : le lien entre pièce et lot passe par l'ordre. Si un ordre a consommé deux lots, toutes ses pièces sont suspectes, même celles qui ont été usinées dans le lot sain : la réponse est sûre, mais plus large que nécessaire, et AVERNYS devra peut-être immobiliser plus de pièces. Deux remèdes possibles : une règle d'atelier (un seul lot par ordre) ou une association directe entre la pièce et le lot, à ajouter si le coût d'un rappel trop large le justifie.

**Une condition** parmi :
- les données doivent être **saisies à la source dans les quatre usines**, au moment de la fabrication, et non recopiées des dossiers papier : aujourd'hui, seul le MES de Valcor enregistre le lot (annexes 2.1 A et 2.3 D) ; le MES groupe en sera la source au fil de son déploiement ;
- une **numérotation commune des lots** de matière et des références dans les quatre usines et les trois progiciels de gestion, sans quoi la recherche s'arrête aux frontières de chaque usine ;
- une **base unique**, ou au moins consolidée chaque jour, plutôt que quatre jeux de tableurs : c'est elle qui fait passer de neuf jours à moins d'une heure ;
- la **reprise des historiques** des pièces encore en service chez les clients, au moins pour les lots récents.

**Réponses tolérées**
- Usine traitée en entité (Usine, reliée à l'ordre, et éventuellement à la machine), si l'attribut usine n'est plus répété ; neuf entités et dix tables.
- Fournisseur traité en entité reliée au lot, avec une justification (suivi des producteurs de métal mis en cause).
- Association directe entre la pièce et le lot proposée dès le modèle conceptuel, si elle est justifiée par la limite décrite en b).
- Indice de plan appliqué porté par la pièce plutôt que par l'ordre, avec une justification.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou table d'association oubliée pour consommer.
- *Quantité consommée placée dans l'ordre ou dans le lot* — elle ne peut alors prendre qu'une valeur, alors qu'elle dépend du couple ordre-lot.
- *Lot relié à l'ordre par une association un à plusieurs* — un lot ne pourrait servir qu'à un seul ordre, ce qui contredit RG4.
- *Version du programme placée dans la machine ou dans la référence* — on ne saurait plus avec quel programme chaque pièce a été usinée.
- *Requête écrite, fournisseurs, clients ou gammes modélisés* (`JUR-T07`) — aucune requête n'est demandée et l'annexe exclut ces objets.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |

---

### 2.2 – La qualité des données techniques (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », dimensions de la qualité, propriétaire et intendant, version de référence d'une donnée de référence, cycle de vie appliqué à des données techniques. Limites : aucun paramétrage de progiciel ni d'outil de gestion des programmes ; l'échange des indices avec les portails des clients n'est traité que comme une règle de gouvernance, sans analyse de l'interopérabilité.

**Annexes mobilisées** : annexe 2.2 (indices de plan, 60 000 fichiers de programmes dont environ 15 000 utiles, versions multiples, aucun responsable, aucune suppression, deux non-conformités de 2027) ; annexe 2.6 (dimensions de la qualité, propriétaire et intendant, donnée de référence, cycle de vie) ; annexe 1.1 (4 500 références actives, programmes sur les serveurs de chaque usine).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Premier défaut qualifié (indices de plan incohérents entre trois sources : cohérence et actualité), et règle désignant un propriétaire et une source de référence | 0,5 |
| 2 | Deuxième défaut qualifié (versions multiples sans version validée : unicité et exactitude, conséquences en non-conformités), et règle fixant une version de référence unique, validée et liée à l'indice | 0,5 |
| 3 | Troisième défaut qualifié (aucune suppression ni archivage : actualité, obsolescence), et règle organisant le cycle de vie avec durées et sort final | 0,5 |

**Réponse attendue**

La qualité d'une donnée s'apprécie selon plusieurs dimensions : exactitude, complétude, unicité, cohérence entre sources, actualité (annexe 2.6 ; F07 § 8.3). Elle ne se règle pas par un outil, mais par une gouvernance : un **propriétaire** métier qui fixe définitions, règles et qualité attendue, des **intendants** qui la tiennent au quotidien, une **source de référence** qui fait foi, un **cycle de vie** (F07 § 8.1 et 8.4). Pour SOLMÉRAC Industries, les données techniques sont des données de référence : chaque pièce est usinée selon un indice de plan et avec un programme ; une erreur se transforme directement en rebut ou en réclamation.

**1. Des indices de plan incohérents** (0,5 pt) — dimensions de **cohérence** entre sources et d'**actualité** : 15 % des références de l'échantillon (30 sur 200) n'ont pas le même indice sur le portail du client, dans le progiciel et à l'atelier ; le report dépend de la vigilance du service commercial de chaque usine. Extrapolé aux 4 500 références actives, c'est de l'ordre de 700 références exposées à une fabrication selon un plan périmé.
Règle de gouvernance — **un propriétaire et une source de référence** : la direction de la qualité est propriétaire de l'indice de plan (ou la direction commerciale et des programmes, si le candidat le justifie) ; la source qui fait foi est l'indice publié par le client ; un intendant par usine le reporte dans un délai fixé (par exemple 48 heures), et aucun ordre de fabrication n'est lancé tant que l'indice du dossier d'atelier n'est pas celui de la référence. Un contrôle mensuel des écarts mesure la règle.

**2. Plusieurs versions d'un même programme, sans version validée** (0,5 pt) — dimensions d'**unicité** et d'**exactitude** : jusqu'à cinq versions d'un programme dans des dossiers différents (« final », « final_v2 », « OK_nuit »), sans lien avec l'indice de plan, et des programmes modifiés séparément au Portugal et à Valcor pour la même pièce. Conséquence avérée : deux non-conformités en 2027, 60 pièces rebutées et une réclamation de TORSAVEN Moteurs. C'est aussi une piste pour les rebuts déclarés en « erreur de programme » (annexe 2.3 B).
Règle de gouvernance — **une version de référence unique** : pour chaque référence et chaque opération, une seule version a le statut « validée », liée à un indice de plan, validée par un responsable désigné (le service des méthodes, propriétaire des programmes, Mme MARGUESTE), et seule mise à disposition des machines ; toute modification crée une nouvelle version, tracée (auteur, date, motif), qui remplace la précédente dans toutes les usines qui fabriquent la pièce ; l'ordre de fabrication indique la version à utiliser.

**3. Aucun programme supprimé ni archivé depuis vingt ans** (0,5 pt) — dimension d'**actualité** et obsolescence : environ 60 000 fichiers, dont environ 15 000 servent aux références actives, soit trois fichiers sur quatre sans usage courant ; ces fichiers périmés restent à portée de main de l'atelier et alimentent l'erreur décrite au point 2 ; ils encombrent les serveurs et compliqueront toute migration.
Règle de gouvernance — **un cycle de vie** : création, validation, mise en service, retrait du service et **archivage** dès qu'un nouvel indice ou une nouvelle version les remplace ou que la référence est arrêtée (hors de portée des machines, mais consultables pour la traçabilité des pièces livrées), puis **suppression** au terme d'une durée de conservation fixée par la direction de la qualité selon les exigences des clients ; un inventaire initial trie les 60 000 fichiers.

Un indicateur peut suivre ces règles (valorisé, non exigé) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des programmes des références actives dotés d'une version de référence validée et d'un propriétaire | programmes des références actives ayant une seule version au statut « validée », liée à l'indice en vigueur et à un propriétaire désigné / programmes des références actives × 100 | inventaire des programmes, indices de plan des références | mensuelle | 100 % fin 2028, avant le déploiement du MES groupe dans la dernière usine | processus |

**Réponses tolérées**
- Autres dimensions citées (complétude des métadonnées des programmes, traçabilité), si elles sont reliées aux constats.
- Défaut « absence de propriétaire » présenté comme le premier défaut, avec la règle du propriétaire, puis l'incohérence des indices traitée par la règle de la version de référence : l'ordre des trois règles importe peu si chacune répond à un constat de l'annexe.
- Dictionnaire des données techniques ou catalogue des programmes proposé en complément.

**Erreurs fréquentes**
- *Réponse par l'outil* (`ET-05`) — « il suffit d'un logiciel de gestion des programmes » : sans propriétaire ni règle de validation, l'outil reproduirait les cinq versions.
- *Défaut sans dimension ou sans conséquence* (`JUR-T03`) — « les données sont de mauvaise qualité » sans dire en quoi, ni ce que cela coûte (non-conformités, réclamation).
- *Stockage et archivage confondus* — garder vingt ans de fichiers sur les serveurs de l'atelier n'est pas archiver : rien ne fixe leur statut, leur durée ni leur sort final.
- *Paramétrage de progiciel ou échanges techniques avec les portails détaillés* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Dimensions de la qualité, propriétaire et intendant, données de référence | définitions | F07 § 8.1 et 8.3 ; annexe 2.6 | notion de cours |
| Cycle de vie et archivage | définitions | F07 § 8.4 | notion de cours |
| Indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.3 – L'analyse des rebuts de 2026 (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model » ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », rôle et limites du tableur et d'un outil en libre-service, l'informatique décisionnelle comme démarche ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun algorithme, aucune approche prédictive à construire, aucun outil du marché à citer ; lecture critique des biais, reliée à l'objectif de « Cadences 2030 ».

**Annexes mobilisées** : annexe 2.3 (taux de rebut par usine et par famille, causes déclarées, lot de titane de mars 2026, rebuts par équipe, production des chiffres, affirmation de M. SAUVETERNE, positions sur les outils) ; annexe 2.2 (programmes périmés) ; annexe 2.6 (analyses, corrélation et causalité, outils en libre-service) ; annexe 1.1 (taux de rebut de 4 %, objectif de 2 %, MES à Valcor seulement, projet FRAISURE).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a | Analyses descriptive et exploratoire distinguées ; apport de l'exploratoire appliqué aux rebuts (croisements, concentrations, anomalies de mesure, pistes à vérifier) | 0,5 |
| b-1 | Premier constat argumenté par croisement (titane et Brassignac, effet de la famille et effet propre de l'usine) | 0,5 |
| b-2 | Deuxième constat argumenté par croisement (causes par famille, poids des causes internes, lot de mars 2026) | 0,5 |
| b-3 | Troisième constat argumenté par croisement (nuit, absence de régleur, causes non renseignées, prudence sur l'effet de l'usine) ou fragilité de la mesure | 0,5 |
| b-4 | Affirmation appréciée : vraie pour un épisode, fausse pour l'ensemble ; même matière, taux doublé ; biais de déclaration | 0,5 |
| c-1 | Tableurs et outil en libre-service comparés sur des critères tirés de l'annexe | 0,5 |
| c-2 | Recommandation motivée et trois conditions de réussite | 0,5 |
| d | Représentation choisie et justifiée ; diagnostic en cinq lignes au plus | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – Analyse descriptive et analyse exploratoire*

**L'analyse descriptive** (0,5 pt avec l'application) dit ce qui s'est passé : 50 000 pièces rebutées en 2026, soit 4 % des pièces fabriquées, deux fois la cible de « Cadences 2030 ». C'est ce que reçoit aujourd'hui le comité exécutif, sans détail. **L'analyse exploratoire** croise les données pour repérer des concentrations, des anomalies et des pistes d'explication, qu'il faudra ensuite vérifier ; elle ne prouve pas une cause (annexe 2.6 ; F08 § 2). Appliquée aux rebuts, elle :
- **croise** l'usine, la famille, la cause et l'équipe, pour savoir où agir : la cible de 2 % ne s'atteindra pas en demandant « moins de rebuts » partout, mais en traitant les quelques combinaisons qui concentrent les rebuts ;
- **repère les anomalies de la mesure** avant de conclure : trois définitions du rebut, un quart des causes non renseignées ;
- **met à l'épreuve les affirmations** (« nos rebuts viennent de la matière ») et fait naître des hypothèses (le travail de nuit sans régleur) que l'on vérifiera sur le terrain ou par un essai.

*2.3 b) – Trois constats et l'affirmation de M. SAUVETERNE*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations croisées, leur interprétation et leur portée) :

1. **Les rebuts se concentrent sur le titane et sur Brassignac, mais pas seulement pour une raison de famille.** Le titane fait 20 % des pièces fabriquées (250 000 sur 1 250 000) et 40 % des rebuts ; Brassignac, environ un sixième des pièces, fait 32 % des rebuts. Le croisement du tableau A montre que Brassignac usine surtout du titane (150 000 pièces sur 200 000) : une partie de son taux de 8 % vient de sa spécialité. Mais sur le titane lui-même, Brassignac rebute 10 % des pièces, Valcor 5 %, avec le même métal acheté aux deux mêmes producteurs : à métal égal, Brassignac rebute deux fois plus que Valcor : une part importante de l'écart tient donc à l'usine, à ses méthodes ou à sa façon de compter (D : Brassignac compte les pièces retouchées). Le titane de Brassignac est le premier gisement pour atteindre 2 %.

2. **Les causes internes l'emportent largement, et elles diffèrent selon la famille.** En croisant les causes et les familles (B) : sur le titane, l'usure d'outil explique 35 % des rebuts, deux fois plus que le défaut matière (15 %) ; sur l'aluminium et le moteur, le réglage et l'erreur de programme pèsent ensemble 45 % des rebuts, contre 5 à 10 % pour la matière. L'usure d'outil, le réglage et les programmes relèvent de l'organisation de l'atelier : changement d'outil, présence de régleurs, versions de programmes validées (annexe 2.2). Quant au défaut matière, la moitié des rebuts de titane qui lui sont attribués vient d'un seul lot, en mars 2026, à Brassignac : un problème ponctuel, traçable, que la traçabilité des lots (question 2.1) permet d'isoler.

3. **La nuit rebute deux fois plus que le matin, sans qu'on sache encore pourquoi.** La nuit fait 15 % des pièces et environ 26 % des rebuts, avec un taux de 7 %, contre 3 % le matin ; 40 % des rebuts de nuit n'ont pas de cause renseignée, deux fois plus que de jour. Le croisement avec C (aucun régleur, changements de série faits par les opérateurs) donne une piste plausible. Mais seules Valcor et Brassignac travaillent de nuit : la nuit pèse plus lourd à Brassignac et dans le titane, qui rebutent déjà davantage. Avant de conclure à un effet de l'équipe, il faut comparer le jour et la nuit dans une même usine et pour une même famille : c'est une corrélation, non une causalité.

4. **La mesure elle-même est fragile.** Les usines ne comptent pas toutes la même chose (D) : trois définitions pour quatre usines : Brassignac surestime ses rebuts en comptant des pièces retouchées et livrées, le Portugal les sous-estime en ignorant les pièces écartées en cours d'usinage. Le classement des usines est donc incertain : le Portugal (4 %) est peut-être au-dessus, Brassignac en dessous de ce qu'affiche le tableau. Un quart des rebuts n'a pas de cause, et le lot n'est connu qu'à Valcor.

**L'affirmation de M. SAUVETERNE** (0,5 pt) n'est vraie qu'en partie :
- elle est **fondée pour un épisode** : un lot de titane défectueux a causé environ 1 500 rebuts en mars 2026, et la matière est une cause réelle, surtout pour le titane (15 % de ses rebuts) ;
- elle est **fausse pour l'ensemble** : le défaut matière n'est déclaré que pour environ 10 % des rebuts (de l'ordre de 5 000 pièces sur 50 000) ; même si tous les rebuts sans cause venaient de la matière, elle n'en expliquerait qu'environ un tiers ; et à matière identique, Brassignac rebute deux fois plus de titane que Valcor ;
- la mesure porte un **biais** : la cause est choisie par le chef d'équipe, qui peut être tenté d'attribuer le rebut à l'extérieur, et le défaut matière n'est confirmé par une analyse que pour un rebut sur trois ; le chiffre de 10 % est donc plutôt un maximum. Retenir l'explication qui arrange, sans examiner les données, est un biais de confirmation (`ET-26`).

Conclusion : les rebuts viennent surtout de l'atelier (usure d'outil, réglage, programmes), dans le titane, à Brassignac et peut-être la nuit ; la matière est une cause ponctuelle, à traiter par la traçabilité des lots et le suivi des producteurs.

*2.3 c) – Tableurs ou outil de visualisation en libre-service*

**Comparaison** (0,5 pt) :

| Critère | Tableurs des ingénieurs qualité | Outil de visualisation en libre-service proposé par la DSI groupe |
|---|---|---|
| Autonomie et réactivité | totale : l'ingénieur de Brassignac modifie son graphique « en cinq minutes » | conservée si les ingénieurs composent eux-mêmes leurs tableaux de bord ; perdue si chaque demande passe par la DSI |
| Définitions | trois définitions du rebut ; « justes pour mon usine », mais non comparables | une définition commune, appliquée aux mêmes données, si elle est fixée avant l'outil |
| Croisements entre usines | impossibles sans consolidation manuelle | usines, familles, causes, équipes et lots croisés à la demande |
| Fraîcheur et effort | consolidation trimestrielle en trois jours | données mises à jour chaque jour, sans recopie |
| Fiabilité et traçabilité | ressaisies, formules fragiles, versions multiples, savoir concentré sur une personne | données reliées aux sources (MES, progiciels), règles documentées, historique |
| Limites | — | dépend des données du MES groupe, disponibles usine par usine au fil du déploiement ; risque de multiplier des tableaux de bord contradictoires si les données ne sont pas gouvernées ; compétences à acquérir |

L'informatique décisionnelle est une démarche : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Le choix d'un outil ne règle ni la définition du rebut ni la saisie des causes (`ET-05`).

**Recommandation** (0,5 pt avec les conditions) : adopter l'**outil en libre-service, mais encadré** : la direction de la qualité et la DSI groupe préparent un jeu de données commun et certifié des rebuts (définition, causes, lots, usines, équipes) et les quelques indicateurs de référence présentés au comité exécutif ; les ingénieurs qualité composent librement leurs analyses à partir de ces données. Le tableur reste permis pour une exploration ponctuelle, à partir d'un extrait des données certifiées, jamais comme source des chiffres du groupe. Trois conditions parmi :
1. **une définition commune du rebut et une liste des causes**, fixées par la direction de la qualité, propriétaire de la donnée, avant tout tableau de bord (par exemple : pièce dont la non-conformité s'est conclue par la décision « rebut », retouches exclues, quel que soit le moment de la détection) ;
2. **la saisie à la source**, cause et lot obligatoires sur la fiche de rebut, dans le MES groupe dès sa mise en service dans chaque usine et, d'ici là, dans un formulaire commun ;
3. **l'association des ingénieurs qualité** à la conception des tableaux de bord et leur **formation** à l'outil et à la lecture des données (corrélation et causalité), pour que l'outil soit le leur et non celui de la DSI ;
4. une **gouvernance des tableaux de bord** : les indicateurs de référence sont publiés par la qualité, les analyses personnelles restent signalées comme telles ;
5. un **déploiement progressif**, usine par usine, au rythme du MES groupe, avec une reprise des tableurs de 2026 recalculés selon la définition commune pour garder une base de comparaison.

Deux indicateurs peuvent accompagner la recommandation (valorisés, non exigés) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de rebut selon la définition commune, par usine et par famille | pièces dont la non-conformité s'est conclue par la décision « rebut » / pièces fabriquées × 100 | non-conformités et pièces fabriquées enregistrées dans le MES groupe (formulaire commun d'ici là) | hebdomadaire pour les usines, mensuelle pour le comité exécutif | 2 % en 2030, contre 4 % en 2026 (plan « Cadences 2030 ») | processus |
| Part des rebuts dont la cause et le lot de matière sont renseignés | rebuts avec une cause de la liste et un numéro de lot / rebuts × 100 | fiches de rebut (MES groupe ou formulaire commun) | mensuelle | au moins 95 % fin 2028, contre environ 75 % de causes renseignées en 2026 | processus |

*2.3 d) – La représentation et le diagnostic*

**La représentation** (0,5 pt avec le diagnostic) : des **barres groupées** du taux de rebut, un groupe par usine et une barre par famille, avec une **ligne horizontale à 2 %** (la cible) et le taux du groupe (4 %) ; chaque barre porte son taux et, en étiquette, le nombre de pièces fabriquées, pour ne pas confondre un taux élevé sur un petit volume et un gros gisement. Elles montrent d'un coup d'œil le titane de Brassignac (10 %) et l'écart avec celui de Valcor (5 %). Une note signale que les usines ne comptent pas le rebut de la même façon. Une **matrice colorée** usine × famille ou un **diagramme de Pareto** des causes (barres triées) sont acceptables en complément. À éviter : un secteur des causes seul, de la 3D, des volumes sans taux.

**Le diagnostic** (cinq lignes au plus) :

<!-- note -->
En 2026, 4 % des pièces ont été rebutées, deux fois la cible de 2030. Le titane fait 20 % des pièces et 40 % des rebuts ; Brassignac en rebute 10 %, Valcor 5 %, avec le même métal. La matière n'est déclarée que pour environ 10 % des rebuts : usure d'outil, réglage et programmes pèsent plus de la moitié. La nuit, sans régleur, le taux atteint 7 %, cause à vérifier. Unifier la mesure, puis agir sur le titane et sur la nuit.
<!-- /note -->

**Réponses tolérées**
- Analyse diagnostique nommée à la place d'exploratoire, si elle est distinguée de la description et appliquée aux croisements.
- Constats différents (part des causes non renseignées, aluminium du Portugal à 4 %, poids du moteur faible), s'ils croisent au moins deux informations et sont interprétés.
- Appréciation plus sévère ou plus indulgente de l'affirmation, si elle s'appuie sur les parts de l'annexe et sur le lot de mars 2026.
- Recommandation de garder les tableurs pendant une période de transition, si une définition commune et une source unique sont imposées et si le passage à l'outil est daté.
- Autre représentation (matrice colorée, Pareto, barres empilées), si son choix est justifié par le message et qu'elle montre la cible.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — « la nuit cause les rebuts » sans voir que Brassignac et le titane y pèsent plus lourd.
- *Chiffres lus sans leurs limites* (`JUR-D06`) — classement des usines pris tel quel malgré trois définitions du rebut.
- *Affirmation acceptée ou rejetée sans examen* — « la matière, c'est 10 %, donc c'est faux » sans voir l'épisode de mars 2026 ni le biais de déclaration.
- *Informatique décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`) — recommander un logiciel sans définition commune, sans saisie à la source ni appropriation par les ingénieurs.
- *Calcul statistique, algorithme ou approche prédictive* (`JUR-T07`) — hors attente ; outil du marché cité comme solution.
- *Parts de familles additionnées comme des parts du groupe* — les 35 % d'usure d'outil du titane ne valent pas pour tous les rebuts.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 ; annexe 2.6 | notion de cours |
| Chaîne décisionnelle, outils décisionnels et libre-service | définitions et méthode | F08 § 1 et 6 | notion de cours |
| Choix d'une représentation, corrélation et causalité, biais de confirmation | méthode | F08 § 5 | notion de cours |
| Indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.4 – Programmes, données des clients et hébergement (3 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques » ; `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique », SecNumCloud cité en principe ; `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ». Limites : aucun calcul de valeur ni traitement dans les comptes ; aucune analyse juridique ni droit de la propriété intellectuelle ; SecNumCloud en principe, sans démarche de qualification ; aucune expertise des infrastructures ; ni droits d'accès ni empreinte environnementale de l'hébergement (dossier 3).

**Annexes mobilisées** : annexe 2.4 (programmes, départ du régleur-programmeur, données des clients, projet d'hébergement, courrier de TORSAVEN Moteurs, offre de KESTRAVIA, positions du comité exécutif) ; annexe 2.2 (environ 15 000 programmes utiles sur 60 000, versions) ; annexe 2.6 (valeur d'usage et d'échange, risques, souveraineté, SecNumCloud) ; annexe 1.1 (70 % du chiffre d'affaires avec les deux premiers clients, hausse des cadences, programmes sur les serveurs des usines).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Patrimoine immatériel défini ; valeur d'usage et valeur d'échange des programmes et des données des clients appliquées au cas | 0,5 |
| a-2 | Risques identifiés (perte, fuite, altération, obsolescence, dépendance aux personnes) ; offre de KESTRAVIA appréciée et avis motivé | 0,5 |
| b-1 | Souveraineté numérique définie ; enjeux du projet (apports, droit applicable, dépendance, réversibilité) confrontés à l'exigence de TORSAVEN Moteurs | 0,5 |
| b-2 | Orientation recommandée et motivée (classement des données, offre qualifiée pour les données sensibles, réversibilité, tri préalable, échéance de 2029) | 0,5 |
| c-1 | Deux premiers principes de gouvernance, appliqués au cas | 0,5 |
| c-2 | Deux autres principes, l'ensemble couvrant qualité, conformité, sécurité, valorisation et cycle de vie | 0,5 |

**Réponse attendue**

*2.4 a) – Valeur et risques des programmes et des données des clients ; l'offre de KESTRAVIA*

**Le patrimoine immatériel** (0,5 pt avec la valeur) d'une organisation regroupe ses actifs non physiques — savoir-faire, données, marques, relations — qui contribuent durablement à sa création de valeur ; une donnée a une **valeur d'usage** (ce qu'elle permet de produire ou de décider) et une **valeur d'échange** (ce qu'un tiers donnerait pour l'obtenir) (annexe 2.6 ; F07 § 8.6).

- **Les programmes** sont le savoir-faire d'usinage du groupe, mis en fichiers. Leur **valeur d'usage** est directe : un programme optimisé usine une pièce de titane en deux fois moins de temps que sa première version, ce qui libère de la capacité pour suivre la hausse des cadences de 30 % en limitant les achats de machines ; leur mise au point coûte deux à trois semaines de programmeur et de machine par pièce de titane, et vingt ans de travail ne se reconstituent pas. Leur **valeur d'échange** est révélée par deux faits : un régleur-programmeur les copie avant de rejoindre un concurrent, un client offre un volume garanti pour les obtenir.
- **Les données techniques des clients** (plans, maquettes, spécifications) n'appartiennent pas au groupe : elles lui sont confiées. Leur valeur pour SOLMÉRAC Industries tient à la confiance des clients : sans elles, pas de pièces ; si TORSAVEN Moteurs cesse de les confier, le groupe perd l'accès à ses nouvelles références, alors que les deux premiers clients font 70 % du chiffre d'affaires.

**Les risques** (0,5 pt avec l'offre de KESTRAVIA), parmi :
- **perte** : aucun inventaire, sauvegardes selon des règles propres à chaque usine ;
- **fuite** : copie de plusieurs centaines de programmes de titane sur une clé personnelle ; données des clients mélangées aux programmes, donc exposées aux mêmes copies ;
- **altération et obsolescence** : versions multiples et programmes périmés, cause de non-conformités (annexe 2.2) ;
- **dépendance aux personnes** : le savoir qui permet de comprendre et de faire évoluer un programme reste dans la tête de quelques programmeurs ;
- **perte de confiance d'un client** en cas de fuite de ses données, avec des effets commerciaux bien plus lourds que le coût de la fuite elle-même.

**L'offre de KESTRAVIA** est une tentative de capter la valeur d'échange des programmes contre de la visibilité commerciale : 12 M€ par an pendant trois ans, pour un client qui représente environ 5 % du chiffre d'affaires. Mais :
- le volume « garanti » est inférieur à ce que KESTRAVIA achète déjà : environ 5 % de 290 M€, soit près de 15 M€ par an ; la garantie protège surtout KESTRAVIA ;
- KESTRAVIA pourrait confier les pièces à d'autres fournisseurs avec les programmes du groupe : il obtiendrait un second fournisseur au niveau de SOLMÉRAC Industries, sans en payer la mise au point, et le groupe perdrait sa position à la fin des trois ans ;
- les 40 programmes de titane sont les plus coûteux à mettre au point et les plus différenciants (« nos meilleurs programmes de titane ») ;
- une fois transmis, les programmes échappent au contrôle du groupe, et la garantie de volume ne dure que trois ans.
Avis : **refuser l'offre en l'état**. Proposer une autre réponse au besoin de KESTRAVIA (sécuriser ses approvisionnements en cas de pic) : capacité de secours dans une autre usine du groupe, engagement de délai, ou, au plus, mise à disposition limitée de programmes non stratégiques, sous conditions écrites (usage borné au cas de pic, rémunération, restitution), décidée par le comité exécutif.

*2.4 b) – Le projet d'hébergement et la souveraineté numérique*

**La souveraineté numérique** (0,5 pt avec les enjeux) est la maîtrise, par une organisation, de la localisation de ses données, du droit applicable à ceux qui les hébergent, y compris des lois extra-européennes qui peuvent contraindre un prestataire à communiquer des données, de sa dépendance envers un fournisseur et de sa capacité à reprendre ses données (réversibilité) (annexe 2.6 ; F07 § 8.5 ; F03 § 5.3). Le référentiel **SecNumCloud** (version 3.2, ANSSI) permet de qualifier des offres d'informatique en nuage, notamment au regard de leur protection contre ces lois (annexe 2.6).

Les enjeux du projet :
- **ses apports sont réels** : un stockage unique au lieu de quatre serveurs, des sauvegardes homogènes, un partage facilité entre les usines (pièces usinées au Portugal et finies à Valcor), un coût inférieur d'environ un tiers à celui des offres qualifiées ;
- **localisation n'est pas souveraineté** : des centres de données en Europe ne suffisent pas ; un fournisseur dont le siège est hors de l'Union peut être contraint par une législation extérieure de communiquer les données (`ET-37`) ;
- **l'exigence de TORSAVEN Moteurs** tombe précisément sur ce point : à partir du 1er janvier 2029, ses données devront être hébergées par une offre qualifiée SecNumCloud ou équivalente, à l'abri de telles législations ; l'offre envisagée n'est pas qualifiée ; la respecter conditionne l'accès aux nouvelles références d'un des deux premiers clients ;
- **les programmes**, savoir-faire stratégique du groupe, seraient exposés au même risque, sans exigence d'un client pour le rappeler ;
- **la dépendance et la réversibilité** : les fonctions de partage propres au fournisseur créent une adhérence ; il faut pouvoir reprendre les données et changer de prestataire ;
- **le mélange des données** : programmes, données des clients et fichiers courants sont aujourd'hui sur les mêmes serveurs ; on ne peut pas choisir un hébergement sans les avoir triés et classés.

**Orientation recommandée** (0,5 pt), parmi les formulations motivées :
- **classer d'abord les données** selon leur sensibilité : données techniques confiées par les clients, programmes stratégiques, données courantes ;
- héberger les **données des clients et les programmes** dans une **offre qualifiée SecNumCloud** (ou équivalent européen) d'un prestataire européen, avec des clauses de réversibilité ; le surcoût d'environ 50 % ne porte que sur ces données, et il est faible au regard du risque de perdre les nouvelles références de TORSAVEN Moteurs ;
- laisser, si l'on veut, les **données courantes** dans l'offre la moins chère ;
- **trier avant de migrer** : environ 45 000 fichiers de programmes sans usage courant sont à archiver ou à supprimer (annexe 2.2), ce qui réduit le volume et le coût ;
- tenir l'**échéance du 1er janvier 2029** et préparer la liste des hébergeurs que TORSAVEN Moteurs demande ; vérifier aussi les exigences des autres clients.

*2.4 c) – Quatre principes d'une gouvernance stratégique de ces données*

Une **gouvernance stratégique des données** fixe, au niveau de la direction, qui décide de quoi pour les données qui comptent : qualité, conformité, sécurité, valorisation et cycle de vie (F07 § 8). Quatre principes parmi (0,5 pt pour deux principes appliqués, 0,5 pt pour deux autres, l'ensemble couvrant les cinq enjeux) :

| Principe | Enjeu couvert | Application à SOLMÉRAC Industries |
|---|---|---|
| 1. Tout actif de données est inventorié, classé et confié à un propriétaire | qualité, sécurité | catalogue des programmes et des données confiées par chaque client ; trois niveaux de sensibilité ; propriétaires : le service des méthodes pour les programmes, la direction commerciale et des programmes pour les données des clients ; un intendant par usine |
| 2. Une seule version fait foi | qualité | version de référence validée et liée à l'indice de plan, seule utilisable par les machines (question 2.2) ; contrôle régulier des écarts |
| 3. Les exigences des clients et les textes applicables sont recensés et respectés par conception | conformité | exigences de chaque client recensées (hébergement qualifié de TORSAVEN Moteurs au 1er janvier 2029, confidentialité et usage limité de leurs données) ; hébergement choisi selon le classement ; preuves tenues à jour (liste des hébergeurs) |
| 4. La protection est proportionnée à la valeur | sécurité | les données les plus sensibles (données des clients, programmes de titane) reçoivent la protection la plus forte, définie avec le responsable de la sécurité des systèmes d'information ; aucune copie hors des espaces prévus ; séparation des données de chaque client |
| 5. La valeur est développée en interne et ne se cède que par décision du comité exécutif | valorisation | meilleurs programmes partagés entre les usines (titane de Valcor et de Brassignac) ; toute transmission à un tiers, comme l'offre de KESTRAVIA, décidée au comité exécutif avec ses conditions |
| 6. Chaque donnée a un cycle de vie | cycle de vie | création, validation, service, archivage, suppression, avec des durées fixées par la direction de la qualité ; données des clients restituées ou détruites à la fin de leur programme, selon les conditions à convenir avec chaque client |

Une instance porte ces principes : un comité des données, présidé par la direction de la transformation industrielle et numérique, avec les directions de la qualité, industrielle et commerciale et des programmes, qui arbitre et suit quelques indicateurs (illustratif).

**Réponses tolérées**
- Valeur des programmes illustrée par le coût de leur remplacement, en ordre de grandeur et sans calcul.
- Acceptation de l'offre de KESTRAVIA limitée aux programmes d'aluminium non stratégiques, avec des conditions précises et une décision du comité exécutif.
- Tout l'hébergement dans une offre qualifiée, si le candidat justifie la simplicité et le mélange actuel des données ; maintien temporaire des serveurs des usines jusqu'au choix, si l'échéance de 2029 est tenue.
- Principes formulés autrement (dictionnaire des données techniques, rôle d'un responsable des données), si les cinq enjeux sont couverts et appliqués au cas.

**Erreurs fréquentes**
- *Hébergement « souverain » réduit à la localisation* (`ET-37`) — « les données sont en Europe, donc tout va bien ».
- *Valeur des données chiffrée ou inscrite dans les comptes* — aucun calcul de valeur n'est demandé.
- *Données des clients présentées comme la propriété du groupe* — elles lui sont confiées, pour un usage limité.
- *Analyse juridique ou de la propriété intellectuelle* (`JUR-T07`) — droit d'auteur sur les programmes, secret des affaires, clauses à rédiger : non attendus.
- *Exigence du client présentée comme une obligation légale* — c'est une condition commerciale posée par TORSAVEN Moteurs.
- *Droits d'accès, authentification ou empreinte de l'hébergement détaillés* (`JUR-T07`) — relèvent du dossier 3.
- *SecNumCloud confondu avec une norme internationale* (`ET-01`) — c'est un référentiel de l'ANSSI qui sert à qualifier des offres d'informatique en nuage.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Valeur d'usage et d'échange, patrimoine immatériel, risques sur les actifs de données | définitions | F07 § 8.6 ; annexe 2.6 | notion de cours |
| Souveraineté numérique, réversibilité, dépendance | définitions | F07 § 8.5 ; F03 § 5.3 | notion de cours |
| SecNumCloud, version 3.2 (ANSSI), en principe | référentiel de qualification des offres d'informatique en nuage | `secnumcloud_3_2` / F03 § 5.3 | en vigueur depuis le 08/03/2022 |
| Gouvernance des données : rôles, qualité, cycle de vie | méthode | F07 § 8.1 à 8.4 | notion de cours |

---

### 2.5 – Le registre des certificats d'AVERNYS (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations », du point de vue d'un fournisseur invité à rejoindre un registre de consortium ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO », ISO 22739 comme vocabulaire et champ de MiCA en principe. Limites : ni développement ni contrat intelligent ; aucune analyse du fonctionnement technique du registre au-delà de son vocabulaire ; aucune analyse juridique ; aucune écriture, aucune fiscalité, aucun audit légal.

**Annexes mobilisées** : annexe 2.5 (courrier d'AVERNYS, coûts, gouvernance du consortium, seconde phase en jetons, réactions) ; annexe 2.6 (ISO 22739, MiCA) ; annexe 2.3 (lot de titane défectueux) ; annexe 1.1 (trois progiciels de gestion, projet FRAISURE, AVERNYS, l'un des deux premiers clients avec TORSAVEN Moteurs).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Première phase : opportunités (preuve d'authenticité, certificats matière des producteurs, position chez AVERNYS) et risques (coût et raccordement de trois progiciels, charge de la DSI, gouvernance fixée par AVERNYS, sortie, oracle) | 0,5 |
| a-2 | Seconde phase : opportunité (paiement à cinq jours) et risques (émetteur unique, conservation et remboursement par la même banque, frais de tenue, dépendance) ; recommandation motivée pour les deux phases | 0,5 |
| b-1 | ISO 22739 présentée comme norme de vocabulaire ; projet décrit avec ses termes (registre distribué à permission, nœud, consensus, empreinte, jeton) | 0,5 |
| b-2 | MiCA : la première phase n'en relève pas ; jeton de monnaie électronique ; la banque en relève comme émettrice et pour la conservation, le remboursement incombant à l'émetteur ; AVERNYS et SOLMÉRAC Industries, simples utilisateurs, n'en relèvent pas, sous réserve | 0,5 |

**Réponse attendue**

*2.5 a) – Opportunités, risques et recommandation*

**Première phase : le registre des empreintes de certificats** (0,5 pt).

Opportunités :
- **prouver l'authenticité** de ses certificats de conformité : une empreinte horodatée et signée par SOLMÉRAC Industries rend toute falsification visible à la réception, dans une filière où des certificats falsifiés ont imposé des rappels de pièces ;
- **sécuriser ses propres approvisionnements** : les certificats matière de ses producteurs de métal seraient eux aussi vérifiables, ce qui protège le groupe contre un lot douteux, comme celui de mars 2026 (annexe 2.3) ;
- **rester bien placé chez l'un de ses deux premiers clients** : les fournisseurs inscrits avant la fin de 2028 seront privilégiés pour les nouvelles références ;
- la **confidentialité** est préservée : seules les empreintes sont inscrites, les documents restent chez le groupe.

Risques :
- **le coût et la charge** : 20 k€ d'adhésion, 10 k€ par an, surtout trois raccordements d'environ 40 k€ chacun, soit environ 120 k€, à mener par une DSI déjà mobilisée par le projet FRAISURE ; chaque progiciel raccordé à part multiplie les liaisons ;
- **une gouvernance fixée par AVERNYS seul** : règles d'admission, évolutions, tarifs ; AVERNYS et deux laboratoires tiennent les nœuds : le registre est moins partagé qu'il n'y paraît, et le fournisseur subit les décisions de son client ;
- **la sortie** (Mme LESCOUBET) : que deviennent les preuves si le groupe quitte le consortium ? Les documents restent chez lui, mais la preuve d'antériorité est dans le registre ;
- **l'oracle** : le registre prouve qu'un certificat n'a pas été modifié depuis son inscription, non qu'il est exact ; un certificat faux inscrit par son émetteur reste faux ;
- la **multiplication des registres**, si chaque client crée le sien.

**Seconde phase : le règlement en jetons de monnaie électronique** (0,5 pt avec la recommandation).
- Opportunité : être payé cinq jours après la livraison au lieu de soixante, ce qui renforce la trésorerie sans en faire ici l'analyse financière.
- Risques : dépendance envers un **émetteur unique**, la Banque ORVELIS, partenaire d'AVERNYS ; jetons **conservés** par cette même banque et **remboursés** en euros par elle seule, avec des frais de tenue qu'elle fixe ; enfermement dans l'écosystème d'AVERNYS ; raccordement supplémentaire aux outils de trésorerie ; inquiétude du directeur administratif et financier, qui ne « connaît » pas ce jeton.

**Recommandation** : **rejoindre la première phase, sous conditions** : maintien d'un accès en lecture et d'un export des empreintes du groupe en cas de sortie ; voix des fournisseurs dans la gouvernance du consortium, ou au moins visibilité sur les tarifs ; raccordement par un seul point d'entrée, le futur MES groupe ou un service commun aux trois progiciels, plutôt que trois liaisons ; calendrier compatible avec le projet FRAISURE et l'échéance de la fin de 2028. **Différer la décision sur la seconde phase** : l'étudier lorsqu'elle sera précisée, en exigeant le statut de l'émetteur et du service de conservation au regard de MiCA, les frais de tenue et les conditions de remboursement, et le maintien du paiement en euros pour qui le préfère.

*2.5 b) – ISO 22739 et MiCA*

**ISO 22739:2024** (0,5 pt) est une **norme de vocabulaire** : elle définit les termes des chaînes de blocs et des registres distribués ; ce n'est ni une norme d'exigences, ni une certification, ni une solution (annexe 2.6 ; F11 § 3.4). Avec ses termes, le projet d'AVERNYS est :
- un **registre distribué à permission** : un registre partagé et synchronisé entre des participants identifiés, admis par le consortium ;
- dont les **nœuds** de validation sont tenus par AVERNYS et les deux laboratoires, qui s'accordent par un **consensus** sur les inscriptions ;
- qui enregistre des **empreintes** : un résumé numérique unique d'un document, qui permet de vérifier qu'il n'a pas changé sans permettre de le reconstituer ;
- et, dans la seconde phase, des **jetons** : la représentation numérique d'une valeur, ici un euro, inscrite dans le registre.
Ce n'est pas une base de données partagée administrée par un seul acteur (`ET-08`) ; mais, AVERNYS tenant des nœuds de validation avec deux laboratoires seulement et fixant seul les règles, l'écart avec une base qu'il administrerait se réduit.

**Le règlement MiCA** (0,5 pt), applicable depuis le 30/12/2024, et depuis le 30/06/2024 pour les jetons de monnaie électronique (annexe 2.6 ; F11 § 3.1) :
- la **première phase n'en relève pas** : une empreinte de certificat n'est pas un crypto-actif, elle ne représente aucune valeur transférable ;
- la **seconde phase en relève** : un jeton adossé à l'euro, qui vise une valeur stable en se référant à une seule monnaie officielle, est un **jeton de monnaie électronique** ;
- la **Banque ORVELIS**, en tant qu'**émettrice**, en relève : l'émetteur doit être agréé comme établissement de crédit, ce qu'elle est, ou comme établissement de monnaie électronique, et publier un livre blanc ;
- la **conservation des jetons pour le compte des fournisseurs** est un service sur crypto-actifs : un établissement de crédit comme la Banque ORVELIS peut le fournir après notification à son autorité, les autres prestataires doivent être agréés (seuls les prestataires autorisés peuvent exercer depuis le 02/07/2026) ; le remboursement des jetons en euros incombe à l'émetteur ;
- **AVERNYS**, s'il se contente de payer ses factures en jetons, n'est ni émetteur ni prestataire de services ; il en relèverait s'il émettait lui-même les jetons ou s'il les conservait ou les échangeait pour le compte de ses fournisseurs ;
- **SOLMÉRAC Industries**, qui recevrait des jetons en paiement et les ferait conserver et rembourser par la banque, n'est ni émetteur ni prestataire : elle n'a pas d'agrément à demander, mais elle doit vérifier le statut de l'émetteur et du prestataire, et l'existence du livre blanc, avant d'accepter.

Le règlement ne traite ni du registre des certificats, ni de la valeur probante des empreintes.

**Réponses tolérées**
- Recommandation de refuser la première phase pour l'instant, si le candidat la fonde sur la charge de la DSI et le coût des trois raccordements, et propose d'y revenir avec le MES groupe avant la fin de 2028.
- Recommandation d'un essai limité de la seconde phase sur une partie des factures, avec des conditions de sortie.
- Consensus nommé (preuve d'autorité, tolérance aux pannes byzantines) ou non, s'il est présenté comme l'accord des nœuds identifiés.
- Évocation de la grille d'opportunité (plusieurs acteurs, absence de tiers de confiance, besoin d'horodatage), si elle sert l'appréciation et non une analyse du choix technique d'AVERNYS.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (`ET-08`) — ou présentée comme garante de la vérité des certificats.
- *Opportunités sans risques* (`ET-19`) — « transparence et confiance » sans coût, gouvernance ni sortie.
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* (`ET-01`) — c'est un vocabulaire.
- *MiCA appliqué à la première phase*, ou SOLMÉRAC Industries présentée comme devant être agréée.
- *MiCA présenté comme fixant le traitement fiscal ou la présentation des jetons dans les comptes* (`ET-35`) — il n'en traite pas.
- *Contrat intelligent, développement ou analyse financière du paiement à cinq jours* (`JUR-T07`) — hors attente.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués : fonctionnement, usages, grille d'opportunité, limites (oracle, gouvernance du consortium) | définitions et méthode | F11 § 1 et 2 | notion de cours |
| ISO 22739:2024, vocabulaire des chaînes de blocs et des registres distribués | termes du domaine | `iso_22739_2024` / F11 § 3.4 | en vigueur (2e édition, 2024) |
| Règlement (UE) 2023/1114 (MiCA) : jetons de monnaie électronique, émetteur agréé, prestataires de services sur crypto-actifs, en principe | champ donné en annexe 2.6 | `mica` / F11 § 3.1 ; fiche commune § 3 | applicable depuis le 30/12/2024 ; jetons de monnaie électronique depuis le 30/06/2024 |

---
