# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 143 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire ; § 2 à 4, modèle conceptuel, cardinalités, règles de passage ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.6, valeur des données et approche critique de la monétisation ; § 10, pièges), F08 décisionnel et visualisation (§ 1, chaîne de traitement ; § 2, méthodes d'analyse ; § 3, tableau de bord et indicateurs), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI ; § 4, indicateurs à cinq champs ; § 7, pièges), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle de données exécuté, référentiels datés, indicateurs, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des données de l'accompagnement des entreprises | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 4 |
| 2.2 Les indicateurs de résultats du CFA et de l'école | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | 4,5 |
| 2.3 Les fichiers de la chambre, un patrimoine à protéger | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques | 2,5 |
| 2.4 Les coûts du système d'information par activité | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2 |
| **Dossier 2 – Modéliser, traiter et valoriser les données et analyser les coûts du SI** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et modèle logique, règles de passage, chaîne de traitement des données, dimensions de la qualité des données, valeur d'usage, valeur d'échange et risques des actifs numériques, leviers d'une analyse fine des coûts du SI, indicateur à cinq champs) environ 3 points (les items 2.1-1, 2.2-1, 2.3-1 et 2.4-1, la moitié de l'item 2.1-4, et le quart des items 2.2-6 et 2.4-4) ; analyse des annexes et recommandations environ 10 points, soit environ 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, arrondies à 59 minutes.

---

### 2.1 – Le modèle des données de l'accompagnement des entreprises (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle relationnel faits à la main à partir de sept règles de gestion écrites (quatre entités, trois associations hiérarchiques dont une à cardinalité minimale nulle, deux associations plusieurs à plusieurs porteuses de données). Limites : aucune requête ; modèle physique seulement nommé ; aucune normalisation au-delà de la troisième forme normale ; aucune association ternaire ; ni secteur, ni domaine, ni site en entités ; le choix du futur logiciel unique de relation et son architecture ne sont pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (logiciels A et B qui enregistrent l'accompagnement différemment ; règles de gestion RG1 à RG7 ; consignes : secteurs, domaines et sites en attributs, participants non identifiés, nombres et durées non conservés) ; annexe 1.1 (38 conseillers répartis entre Arvelonne et Tréfanges, 9 500 entreprises accompagnées, logiciels A et B, objectif 1 d'« Entreprendre 2031 » : un guichet unique sur tout le territoire).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Modèle conceptuel et modèle logique distingués : le premier représente les objets de gestion, leurs propriétés et leurs liens avec des cardinalités, indépendamment de toute technique ; le second les traduit en tables reliées par des clés ; intérêt du modèle conceptuel pour faire valider les règles par les conseillers des deux sites avant le choix du logiciel | 0,5 |
| 2 | Quatre entités avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; secteur, domaine et site en attributs ; aucun attribut calculé ; participants non modélisés en entité | 1 |
| 3 | Cinq associations et leurs cardinalités lues dans les deux sens : être responsable (Dispositif 1,1 – Conseiller 0,n), être référent (Entreprise 0,1 – Conseiller 0,n), relever (Atelier 1,1 – Dispositif 0,n) ; suivre (Entreprise 0,n – Dispositif 0,n) porteuse de la date d'entrée, de l'étape et du résultat ; s'inscrire (Entreprise 0,n – Atelier 0,n) porteuse du nombre de participants (0,5 pour les trois associations hiérarchiques, 0,5 pour les deux associations porteuses) | 1 |
| 4 | Règles de passage explicitées et appliquées ; modèle relationnel de six tables : clés primaires, clés étrangères (#), dont la clé facultative du référent dans Entreprise et la clé obligatoire du responsable dans Dispositif ; tables Accompagnement et Inscription à clé composée portant les attributs de leur association | 1,5 |

**Réponse attendue**

**Modèle conceptuel et modèle logique** (0,5 pt) (F07 § 1). Le **modèle conceptuel des données** (MCD) représente les objets de gestion (entités), leurs propriétés (attributs, dont un identifiant) et leurs liens (associations), avec des **cardinalités** qui traduisent les règles de gestion, sans rien dire de la technique ni du logiciel. Le **modèle logique** (relationnel) traduit ce modèle en **tables** reliées par des **clés primaires** et des **clés étrangères**, selon des règles de passage, sans dépendre d'un système de gestion de bases de données ; le modèle physique (types, index) viendrait ensuite. Le modèle conceptuel est le bon niveau pour l'objectif de Mme BRAQUENEL : faire valider par les conseillers d'Arvelonne et de Tréfanges une seule façon d'enregistrer l'accompagnement, avant tout choix du logiciel unique, alors que le logiciel A raisonne par dossier et le logiciel B par contact.

**Les entités** (1 pt) (F07 § 2). Les identifiants sont soulignés :
- **Entreprise** (<u>siren</u>, raison_sociale, secteur, effectif) (RG1) ;
- **Conseiller** (<u>matricule</u>, nom_conseiller, site) (RG2) ;
- **Dispositif** (<u>code_dispositif</u>, intitule, domaine) (RG3) ;
- **Atelier** (<u>num_atelier</u>, date_atelier, theme, lieu) (RG6).

Le secteur, le domaine et le site sont des attributs, puisqu'ils ne portent pas de propriétés propres (consigne de l'annexe 2.1). Les participants ne sont pas une entité : ils ne sont pas identifiés, seul leur nombre est enregistré. Le nombre d'entreprises suivies par un conseiller, le nombre total de participants d'un atelier et la durée d'un accompagnement ne sont pas stockés : ils se déduisent des données enregistrées.

**Les associations et leurs cardinalités** (1 pt) (F07 § 2 et 3) :

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| être responsable | Dispositif **1,1** — Conseiller **0,n** | un dispositif a un seul conseiller responsable ; un conseiller est responsable de plusieurs dispositifs ou d'aucun (RG3) |
| être référent | Entreprise **0,1** — Conseiller **0,n** | une entreprise accompagnée a un seul référent, une entreprise jamais accompagnée n'en a pas ; un conseiller est le référent de plusieurs entreprises ou d'aucune (RG5) |
| relever | Atelier **1,1** — Dispositif **0,n** | un atelier relève d'un seul dispositif ; un dispositif peut ne proposer aucun atelier (RG6) |
| suivre (date_entree, etape, resultat) | Entreprise **0,n** — Dispositif **0,n** | une entreprise suit zéro, un ou plusieurs dispositifs ; un dispositif est suivi par plusieurs entreprises, ou par aucune s'il vient d'être ouvert (RG1, RG4) |
| s'inscrire (nb_participants) | Entreprise **0,n** — Atelier **0,n** | une entreprise s'inscrit à zéro, un ou plusieurs ateliers ; un atelier peut n'avoir reçu aucune inscription (RG7) |

Trois choix font la qualité du modèle :
- **la date d'entrée, l'étape et le résultat sont portés par l'association suivre** : ils n'existent que pour un couple (entreprise, dispositif). Placés dans l'entreprise, ils seraient écrasés au deuxième dispositif ; placés dans le dispositif, ils seraient les mêmes pour toutes les entreprises ;
- **le nombre de participants est porté par l'association s'inscrire** : il dépend à la fois de l'entreprise et de l'atelier ;
- **le conseiller référent et le conseiller responsable sont deux associations distinctes** vers la même entité Conseiller : le premier est l'interlocuteur de l'entreprise quel que soit le dispositif (RG5), le second répond du dispositif (RG3). Rattacher l'accompagnement à l'entreprise et à son référent, et non au contact du dirigeant comme dans le logiciel B, évite qu'un changement de dirigeant fasse perdre l'historique.

**Le modèle relationnel** (1,5 pt) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table ; son identifiant devient la clé primaire et ses attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (contrainte d'intégrité fonctionnelle), l'identifiant de l'entité de l'autre côté migre comme **clé étrangère** dans la table de l'entité du côté 1 : #matricule dans Dispositif (obligatoire, cardinalité 1,1), #code_dispositif dans Atelier (obligatoire), #matricule dans Entreprise (**facultative**, cardinalité 0,1 : elle reste vide pour une entreprise jamais accompagnée) ;
3. pour une association dont les deux pattes ont une cardinalité maximale n, une **table** est créée ; sa clé primaire est composée des identifiants des deux entités, qui sont aussi des clés étrangères, et elle porte les attributs de l'association : tables Accompagnement et Inscription.

- Conseiller (<u>matricule</u>, nom_conseiller, site)
- Entreprise (<u>siren</u>, raison_sociale, secteur, effectif, #matricule)
- Dispositif (<u>code_dispositif</u>, intitule, domaine, #matricule)
- Atelier (<u>num_atelier</u>, date_atelier, theme, lieu, #code_dispositif)
- Accompagnement (<u>#siren, #code_dispositif</u>, date_entree, etape, resultat)
- Inscription (<u>#siren, #num_atelier</u>, nb_participants)

Dans Entreprise, #matricule désigne le conseiller référent ; dans Dispositif, le conseiller responsable : la même clé étrangère vers Conseiller porte deux sens différents, que le dictionnaire de données doit préciser. La clé composée de la table Accompagnement interdit d'enregistrer deux fois le même dispositif pour une entreprise (RG4), celle de la table Inscription deux inscriptions d'une entreprise au même atelier (RG7) ; le résultat reste vide tant que l'accompagnement n'est pas clos. Le modèle physique (types des colonnes, index sur les clés étrangères) se déduirait du modèle relationnel ; il n'est pas demandé.

Le modèle ne garantit pas à lui seul certaines règles, qui se contrôlent à l'enregistrement (valorisé dans l'item 4 s'il est signalé, sans être exigé) : l'étape prend l'une des quatre valeurs prévues ; un résultat n'est saisi qu'à l'étape « clôture » ; seule une entreprise accompagnée a un référent ; l'historique des référents n'est pas conservé (RG5), ce qui empêche de savoir qui suivait une entreprise à une date passée.

**Réponses tolérées**
- Entité « Accompagnement » identifiée par un numéro propre, reliée à l'entreprise (1,1 – 0,n) et au dispositif (1,1 – 0,n), si ses attributs sont la date d'entrée, l'étape et le résultat et si le candidat signale la contrainte d'unicité du couple (entreprise, dispositif) de RG4 ; le modèle compte alors cinq entités (pénalité légère si la contrainte est omise).
- Être référent noté 1,1 du côté de l'entreprise, si le candidat pose l'hypothèse que le fichier ne contient que des entreprises accompagnées ; contraire à RG1 et RG5 (pénalité légère).
- Associations nommées autrement (« avoir pour référent », « animer », « participer »), si les cardinalités et les attributs sont justes.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle relationnel confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle relationnel non dérivé du modèle conceptuel.
- *Date d'entrée, étape ou résultat placés dans l'entreprise ou dans le dispositif* — ils dépendent du couple (RG4).
- *Nombre de participants placé dans l'atelier* — c'est alors un total à calculer, contraire à la consigne ; il dépend du couple entreprise – atelier (RG7).
- *Responsable et référent confondus en une seule association* — RG3 et RG5 décrivent deux rôles différents.
- *Secteur, domaine ou site modélisés en entités ; participants identifiés* — contraire à la consigne de l'annexe 2.1.
- *Association ternaire entre l'entreprise, le dispositif et le conseiller* — RG4 et RG5 décrivent deux associations binaires ; le référent ne dépend pas du dispositif.
- *Tables Accompagnement ou Inscription oubliées* — une association plusieurs à plusieurs ne se traduit pas par une clé étrangère.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle relationnel | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Association porteuse de données ; attributs calculés non stockés | méthode | F07 § 2 et 4 | notion de cours |

---

### 2.2 – Les indicateurs de résultats du CFA et de l'école (4,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », chaîne appliquée à deux indicateurs de résultats d'un CFA et d'une école, nettoyage décrit et non exécuté (doublons, valeurs manquantes, valeurs aberrantes, définitions divergentes), définitions communes écrites, restitution à trois publics, indicateur de qualité des données. Limites : aucun calcul statistique, aucune requête, aucun produit du marché ; aucune règle de l'apprentissage ni obligation de publication à analyser ; ni reprise des historiques dans le logiciel unique de gestion de la formation, ni recette (dossier 1).

**Annexes mobilisées** : annexe 2.2 (demande du bureau : deux indicateurs annuels pour le bureau, le portail et les entreprises d'accueil ; portail qui affiche les chiffres du seul campus d'Arvelonne ; sources : logiciels C et D, enquête en ligne à six mois, fichiers des campus et de l'école ; 400 et 300 apprentis en dernière année, 40 et 20 résultats non saisis, 324 et 240 admis, deux règles de calcul, 90 % et 80 % ; 160 et 180 réponses, soit 40 % et 60 %, deux définitions de l'insertion, 90 % et 70 % ; 30 apprentis dans les deux logiciels, 700 pour 670 personnes ; 25 dates de sortie aberrantes ; école : 95 % calculés sur 150 diplômés sur 350) ; annexe 2.5 (ISO/IEC 25012, DAMA-DMBOK, RGPD) ; annexe 1.1 (CFA de 1 400 apprentis, école de 1 100 étudiants, deux campus, logiciels C et D, objectif 2 d'« Entreprendre 2031 » : former aux métiers que recherchent les entreprises locales).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de traitement présentée comme une démarche : cinq étapes (collecte, nettoyage, structuration, analyse, restitution), règles écrites et responsables à chaque étape | 0,5 |
| 2 | Collecte appliquée au cas : logiciels C et D, relevés des résultats, enquête à six mois, fichier des diplômés de l'école ; même date d'extraction, mêmes règles, données nécessaires seulement | 0,5 |
| 3 | Nettoyage : quatre défauts de l'annexe 2.2, chacun avec son effet sur les taux et son traitement (0,5 par défaut) | 2 |
| 4 | Définitions communes écrites (population, réussite, insertion, date de la situation) et structuration (identifiant unique de l'apprenant, référentiel commun des formations, questionnaire commun, base commune historisée, propriétaire de l'indicateur) | 0,5 |
| 5 | Analyse (par campus, par formation, dans le temps, avec le taux de réponse) et restitution adaptée au bureau, au portail et aux entreprises d'accueil | 0,5 |
| 6 | Un indicateur de qualité des données, avec sa formule, sa source, sa fréquence, sa cible et son axe, relié à un défaut de l'annexe | 0,5 |

**Réponse attendue**

**La chaîne de traitement** (0,5 pt) (F08 § 1). La **chaîne de traitement des données** est la démarche qui transforme des données dispersées en une information fiable pour décider : **collecte** des données sources, **nettoyage** (doublons, valeurs manquantes, valeurs aberrantes, formats et définitions incohérents), **structuration** (rapprochement sous des identifiants communs et chargement dans une base organisée pour l'analyse), **analyse**, **restitution** aux décideurs. Ce n'est pas un outil : chaque étape a des règles écrites et un responsable. Ici, M. PELTRIAUX est le **propriétaire** des deux indicateurs (il en fixe la définition), les services de la formation des deux campus et le service des relations avec les entreprises de l'école en sont les **intendants** (saisie, contrôles, corrections), la DSI organise les extractions et la base commune (DAMA-DMBOK, annexe 2.5).

**La collecte** (0,5 pt). Extraire, à la même date et selon les mêmes règles, dans les **logiciels C et D** les apprentis inscrits en dernière année (identité, formation, campus, dates d'entrée et de sortie, résultat) ; reprendre les **relevés de résultats** reçus pour compléter les résultats manquants ; recueillir les réponses à une **enquête à six mois commune** aux deux campus et à l'école ; reprendre le **fichier des diplômés de l'école** pour l'ensemble des 350 diplômés, et non pour les seuls 150 qui ont mis leur profil à jour. Seules les données utiles aux deux indicateurs sont reprises, conformément au principe de minimisation du RGPD (annexe 2.5, en principe) ; les apprentis et les anciens élèves sont informés de l'usage de l'enquête.

**Le nettoyage : quatre défauts** (2 pts) (F08 § 1 ; F07 § 8.3 ; ISO/IEC 25012, annexe 2.5) :

| Défaut (annexe 2.2) | Dimension de qualité | Effet sur les taux | Traitement |
|---|---|---|---|
| **Apprentis comptés deux fois** : 30 apprentis dans les logiciels C et D, 700 inscrits additionnés pour 670 personnes | unicité | le total de la chambre est gonflé ; un même apprenti peut être « admis » sur un campus et sans résultat sur l'autre, et recevoir deux questionnaires | rapprocher les fiches (nom, prénom, date de naissance, formation), les **fusionner** sous un identifiant unique de l'apprenant et rattacher chacun au campus de sa dernière année ; corriger à la source, avec le logiciel unique de gestion de la formation en cours de mise en place |
| **Résultats non saisis** : 40 à Arvelonne, 20 à Tréfanges | complétude | deux biais opposés : Arvelonne retire les résultats manquants du calcul, ce qui **gonfle** son taux (90 % des résultats saisis, mais 81 % des inscrits, et 91 % au plus si tous les manquants étaient admis) ; Tréfanges les compte comme des échecs, ce qui **minore** le sien (80 %) | compléter les résultats à partir des relevés avant tout calcul, avec une date limite de saisie et un contrôle de complétude ; sortir de la population, en les signalant, les apprentis réorientés en cours d'année ; ne publier un taux qu'avec tous les résultats connus |
| **Dates de sortie aberrantes** : 25 dates dans le logiciel D antérieures à l'entrée ou au 1er janvier 1900, d'autres vides | exactitude, complétude | l'enquête part trop tôt, trop tard ou jamais : la situation n'est plus mesurée « à six mois », et des sortants échappent à l'enquête | contrôles de vraisemblance (sortie après l'entrée, pendant l'année de la session), correction à partir des dossiers de l'apprenti, date de sortie obligatoire ; mise à l'écart tracée des fiches non corrigées dans un journal des rejets |
| **Deux définitions de l'« insertion »** : emploi de toute durée ou poursuite d'études à Arvelonne, emploi d'au moins six mois à Tréfanges ; deux questionnaires | cohérence | 90 % et 70 % ne mesurent pas la même chose : l'écart ne dit rien de la qualité des deux campus ; une mission de quelques jours compte comme une insertion à Arvelonne | une **définition commune écrite** et un **questionnaire commun** ; publier séparément la part en emploi et la part en poursuite d'études |
| *Faible taux de réponse et population partielle* (40 % des anciens apprentis d'Arvelonne ; 150 diplômés sur 350 pour l'école) | représentativité | les répondants, et plus encore les diplômés qui mettent leur profil à jour, sont souvent ceux qui ont trouvé un emploi : le taux est **flatteur** (95 % pour l'école) | relances, enquête commune à toute la promotion, publication du taux de réponse avec chaque taux d'insertion |

**Définitions communes et structuration** (0,5 pt) :
- **définitions écrites** dans une fiche de chaque indicateur, validée par M. PELTRIAUX et connue des deux campus et de l'école : population (apprentis et étudiants inscrits en dernière année d'une formation menant à un examen, chaque personne comptée une seule fois, réorientés suivis à part) ; **taux de réussite** = admis / inscrits en dernière année, une fois tous les résultats saisis ; **taux d'insertion à six mois** = sortants en emploi ou en poursuite d'études à la date de l'enquête, six mois après une date de sortie fiable / sortants ayant répondu, avec le taux de réponse et la répartition entre emploi et poursuite d'études ;
- **structuration** : identifiant unique de l'apprenant (table de correspondance entre les logiciels C et D tant qu'ils coexistent), **référentiel commun des formations** pour que le même diplôme porte le même code dans les deux campus, **base commune des résultats** alimentée par les extractions et l'enquête, historisée chaque année pour suivre les évolutions, documentée dans un dictionnaire de données.

**Analyse et restitution aux trois publics** (0,5 pt) (F08 § 2 et 3). L'**analyse descriptive** présente les deux taux par campus, par formation et sur plusieurs années ; l'analyse exploratoire repère les formations dont l'insertion est faible ou qui débouchent rarement sur les entreprises du territoire. Les effectifs par formation sont petits : un écart de quelques points d'une année à l'autre ne suffit pas à conclure ; comparer deux campus suppose des formations comparables.

| Public | Ce qui lui est restitué | Forme |
|---|---|---|
| **Bureau de la chambre** | les deux taux de la chambre et de chaque campus et de l'école, leur évolution sur trois ans, le taux de réponse, les formations en difficulté et l'action décidée, rapportés à l'objectif 2 d'« Entreprendre 2031 » | tableau annuel d'une page, commenté, présenté par le directeur de la formation |
| **Portail (futurs apprentis et étudiants)** | pour chaque formation, les deux taux de la dernière promotion, la définition en clair, l'année, le nombre de répondants ; les mêmes chiffres pour les deux campus, et non les meilleurs | page publique simple et accessible, mise à jour une fois par an |
| **Entreprises qui accueillent des apprentis** | par métier et par formation, la réussite et l'insertion, la part des anciens apprentis restés dans leur entreprise d'accueil ou dans une entreprise du territoire (question à ajouter au questionnaire commun) | note annuelle remise par les conseillers et les chargés de relations avec les entreprises |

**Un indicateur de qualité des données** (0,5 pt) parmi (F07 § 8.3 ; F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de complétude des résultats aux examens | apprentis et étudiants inscrits en dernière année dont le résultat est saisi / apprentis et étudiants inscrits en dernière année, chaque personne comptée une seule fois | logiciels de gestion de la formation des deux campus (puis logiciel unique), rapprochés des relevés de résultats | mensuelle de juillet à octobre, puis annuelle à la clôture de la campagne le 31 octobre | 100 % au 31 octobre 2029 (90 % à Arvelonne, soit 360 sur 400, et environ 93 % à Tréfanges, soit 280 sur 300, pour 2028) | processus |
| Taux de réponse à l'enquête d'insertion à six mois | anciens apprentis et diplômés ayant répondu au questionnaire commun / sortants à interroger, par campus et par formation | outil d'enquête commun et liste des sortants issue des logiciels de gestion de la formation | annuelle, avec un point à la clôture de chaque vague | au moins 60 % partout pour les sortants de 2029 (40 % à Arvelonne et 60 % à Tréfanges en 2028 ; moins de la moitié des diplômés de l'école suivis) | processus |

**Réponses tolérées**
- Étapes nommées autrement (extraction, transformation et chargement ; entrepôt ou magasin de données de la formation), si les cinq fonctions de la chaîne y figurent.
- Taux de réussite rapporté aux candidats présentés à l'examen plutôt qu'aux inscrits, ou taux d'insertion limité à l'emploi, si la définition est écrite, commune et appliquée à tous.
- Faible taux de réponse ou population partielle de l'école retenu comme l'un des quatre défauts, s'il est relié à son effet et traité.
- Autre indicateur de qualité complet et relié au cas (taux d'apprentis en double, part des dates de sortie invalides : cible 0 %).

**Erreurs fréquentes**
- *Chaîne de traitement réduite à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'un outil de tableaux de bord ».
- *Comparer les campus sur les taux affichés* — 90 % contre 80 % et 90 % contre 70 % viennent surtout des règles de calcul ; lire l'écart comme une différence de qualité de la formation confond la mesure et la réalité (`ET-26`).
- *Défauts cités sans effet sur les taux ni traitement* (`JUR-T01`, `JUR-T03`).
- *Doublons supprimés au lieu d'être fusionnés* — on perd une partie du parcours de l'apprenti.
- *Calculer le taux sur les seuls résultats saisis ou les seuls répondants sans le dire* — c'est l'erreur qui produit les chiffres flatteurs du portail.
- *Une seule restitution pour les trois publics* — le bureau pilote, le portail informe, les entreprises recrutent.
- *Calcul statistique, requête ou analyse des règles de l'apprentissage* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | étapes, règles, responsables | F08 § 1 | notion de cours |
| ISO/IEC 25012 (2008), modèle de qualité des données | exactitude, complétude, cohérence ; indicateurs de qualité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | qualité des données, propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | minimisation des données des apprentis et des anciens élèves, en principe | `rgpd` ; annexe 2.5 | en vigueur |
| Analyse descriptive et exploratoire ; indicateur à cinq champs | restitution aux trois publics | F08 § 2 et 3 ; F09 § 4 | notion de cours |

---

### 2.3 – Les fichiers de la chambre, un patrimoine à protéger (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », données comme actif immatériel, valeur d'usage et valeur d'échange, risques de perte, de fuite et d'obsolescence, réponse à une offre d'achat d'un fichier, mesures de protection générales. Limites : aucune analyse juridique, aucune base légale à qualifier, aucune qualification des parties, aucune évaluation financière des fichiers, aucune règle comptable ; ni stratégie de gestion des connaissances des conseillers (dossier 1), ni politique de sécurité ni dispositif de détection des fuites (dossier 3).

**Annexes mobilisées** : annexe 2.3 (base des entreprises : 28 000 et 20 000 fiches, 6 000 en double, 60 000 contacts, historique depuis 2012, 30 % de contacts périmés en mars 2029 ; fichier du parc : 5 000 exposants, 200 000 visiteurs identifiés dont 80 000 ont accepté les informations du parc ; réseau de 9 000 anciens élèves depuis 1995, une seule sauvegarde au même endroit, jamais relue, export ouvert à cinq personnes ; conseiller parti avec 500 contacts jamais saisis ; offre d'un organisateur de salons concurrents ; avis de M. MARSANGIER et de Mme VALMESSAC) ; annexe 2.5 (RGPD, monétisation, DAMA-DMBOK) ; annexe 1.1 (« Entreprendre 2031 », parc des expositions de 120 manifestations et 12 M€ de ressources).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Notions présentées : donnée comme actif immatériel ; valeur d'usage (ce que la donnée permet à la chambre de faire) ; valeur d'échange (ce qu'un tiers en donnerait), limitée pour les données personnelles ; risques des actifs numériques (perte, fuite, obsolescence) ; valeur qui dépend de la qualité et qui se périme | 0,5 |
| 2 | Valeur et risques appréciés pour les trois fichiers à partir des faits de l'annexe 2.3 (1 pour les trois, 0,5 pour deux) | 1 |
| 3 | Réponse à l'organisateur de salons : refus de céder le fichier, justifié par la nature des données (repères de l'annexe 2.5, en principe) et par l'intérêt du parc (concurrence avec deux manifestations accueillies) ; valorisation indirecte possible sans transmettre le fichier | 0,5 |
| 4 | Trois mesures de protection appliquées au cas (inventaire et responsables, qualité et mise à jour ; maîtrise des accès, des exports et des contacts des conseillers ; sauvegardes hors du site et restaurations testées) | 0,5 |

**Réponse attendue**

**Valeur et risque des actifs numériques** (0,5 pt) (F07 § 8.6). Les données sont un **actif immatériel** : sans forme physique, accumulées dans le temps, elles procurent un avantage durable et forment un **patrimoine** qui s'inventorie, se confie à des responsables, s'entretient et se protège. Leur **valeur d'usage** est ce qu'elles permettent à la chambre de faire (accompagner, vendre ses services, piloter) ; leur **valeur d'échange** est ce qu'un tiers serait prêt à donner pour les obtenir. Pour des données personnelles, la valeur d'échange est limitée : elles ne sont pas une marchandise et ne s'emploient que pour des finalités déterminées (annexe 2.5). Cette valeur est **contextuelle et périssable** : elle dépend de la qualité et de l'actualité des données. Les **risques** propres à ces actifs sont la **perte** (destruction, absence de sauvegarde, départ d'une personne), la **fuite** (copie, export, cession non maîtrisée) et l'**obsolescence** (données périmées qui ne servent plus et trompent). L'approche reste de gestion : aucune évaluation financière ni règle comptable.

**Valeur et risques des trois fichiers** (1 pt) :

| Fichier | Valeur d'usage | Valeur d'échange, rareté | Risques (annexe 2.3) |
|---|---|---|---|
| **Base des entreprises** (42 000 entreprises, 60 000 contacts, historique depuis 2012) | la plus forte : c'est la matière du guichet unique d'« Entreprendre 2031 » (connaître l'entreprise et ce qu'elle a déjà fait, quel que soit le site), des invitations aux ateliers et des études présentées aux élus | rare : nul autre n'a l'historique des accompagnements ; elle intéresse des cabinets de conseil, comme le montre le départ du conseiller ; mais elle porte des données personnelles de dirigeants et sert une mission de la chambre : elle ne se vend pas | **obsolescence** : environ 30 % des contacts, soit près de 18 000, sont périmés ; **perte** : 500 contacts jamais saisis et des notes arrêtées en 2026 ; **fuite** : ces contacts sont partis avec le conseiller vers un cabinet concurrent ; 6 000 entreprises en double, avec des informations divergentes |
| **Fichier des exposants et des visiteurs** (5 000 exposants, 200 000 visiteurs) | commercialiser le parc auprès des organisateurs (fréquentation, profils des visiteurs), relancer les exposants, annoncer les manifestations aux 80 000 visiteurs qui l'ont accepté | apparente : un organisateur propose de l'acheter ; mais les données ont été collectées pour la billetterie, et 120 000 visiteurs n'ont même pas accepté les informations du parc ; cédé, il servirait un concurrent des manifestations accueillies | **fuite** par cession ou export ; perte de confiance des visiteurs et des organisateurs clients du parc ; **obsolescence** des courriels ; perte de l'avantage que le fichier donne au parc |
| **Réseau des anciens élèves** (9 000 diplômés depuis 1995) | trouver intervenants, parrains et entreprises d'accueil, suivre l'insertion des diplômés (question 2.2), faire vivre la réputation de l'école | faible en échange, mais **irremplaçable** : trente ans de liens qu'aucun tiers ne peut reconstituer ni fournir | **perte** : une seule sauvegarde, rangée à côté du serveur et jamais relue : un sinistre ou une panne détruirait l'original et la copie ; **fuite** : cinq personnes peuvent tout exporter ; **obsolescence** : profils rarement mis à jour (150 diplômés de 2028 sur 350) |

**La réponse à l'organisateur de salons** (0,5 pt). La chambre **refuse de céder le fichier des visiteurs** :
- **les données personnelles ne sont pas une marchandise** : les visiteurs les ont confiées pour acheter un billet et, pour 80 000 d'entre eux seulement, pour recevoir les informations du parc. Les remettre à un organisateur pour qu'il annonce ses propres salons servirait une autre finalité, que les visiteurs n'ont pas choisie (RGPD, en principe, annexe 2.5). L'autorité de contrôle rappelle en outre qu'on ne renonce pas à ses droits sur ses données : la chambre ne peut pas en disposer comme d'un bien qui lui appartiendrait (sans analyse juridique) ;
- **la vente desservirait le parc** : l'acheteur organise des salons concurrents de deux manifestations accueillies à Arvelonne ; les organisateurs clients du parc, qui font ses ressources, verraient leur public démarché par un concurrent, et les visiteurs perdraient confiance ;
- **une valorisation indirecte reste possible** sans transmettre le fichier : chiffres de fréquentation agrégés dans l'offre du parc aux organisateurs, annonce par la chambre elle-même des manifestations accueillies aux visiteurs qui l'ont accepté. La décision revient à la direction générale, avec l'avis de la personne chargée de la protection des données, et non au directeur du parc seul.

**Trois mesures de protection du patrimoine** (0,5 pt) (F07 § 8.1 et 8.6 ; DAMA-DMBOK, annexe 2.5) :
1. **Inventorier, classer et confier chaque fichier à un propriétaire** (la directrice de l'appui aux entreprises pour la base des entreprises, le directeur du parc pour le fichier des visiteurs, l'école pour le réseau des anciens élèves) et à un intendant chargé de sa **qualité** : traitement des retours de la lettre d'information, mise à jour ou suppression des contacts périmés, fusion des 6 000 entreprises en double, durées de conservation (contre l'obsolescence).
2. **Garder les contacts et les échanges dans les outils de la chambre et maîtriser les accès** : tout contact professionnel est saisi dans le logiciel de relation, sur un téléphone professionnel ; droits limités à la fonction ; exports massifs soumis à autorisation et tracés ; accès retirés et contacts restitués au départ d'une personne (contre la perte et la fuite).
3. **Sauvegarder hors du site et tester la restauration** : plusieurs copies régulières, dont une hors du bureau et du campus, et une restauration relue au moins une fois par an, en commençant par le réseau des anciens élèves (contre la perte).

**Réponses tolérées**
- « Capital informationnel » ou « actif informationnel » à la place de patrimoine immatériel, s'il est défini.
- Valeur appréciée selon d'autres critères (valeur stratégique, coût de reconstitution, rareté), s'ils sont appliqués aux trois fichiers.
- Réponse à l'organisateur qui propose seulement des statistiques anonymes et agrégées de fréquentation, si le refus de céder le fichier est clair et justifié.
- Comité ou responsable des données de la chambre proposé comme mesure, s'il est relié à l'inventaire et aux propriétaires.

**Erreurs fréquentes**
- *Évaluation financière des fichiers ou inscription au bilan* — hors programme de l'UE 5.
- *Fichier des visiteurs présenté comme une propriété de la chambre, libre de vente* (F07 § 10) — ce sont des données personnelles, protégées par le RGPD.
- *Affirmer qu'aucun fichier de données personnelles ne peut jamais être transmis* — ce n'est pas la question posée ; le refus repose ici sur la finalité, la confiance des visiteurs et l'intérêt du parc.
- *Accepter la vente parce que « le fichier dort »* — c'est ignorer la valeur d'usage pour le parc et la concurrence de l'acheteur.
- *Analyse juridique de la cession ou du départ du conseiller* — non demandée.
- *Mesures réduites à des outils techniques de sécurité* (F07 § 8.6) — la protection d'un patrimoine commence par l'inventaire, les responsables, la qualité et les règles d'accès.
- *Valeur affirmée sans application aux trois fichiers* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Donnée comme actif, valeur d'usage et valeur d'échange, risques | patrimoine immatériel, inventaire, propriétaire | F07 § 8.6 | notion de cours |
| Autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? » (17/11/2025) | on ne renonce pas à ses droits sur ses données personnelles ; une personne ne peut pas en céder la propriété | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.5 | publié |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités déterminées, exactitude, conservation limitée et sécurité, en principe | `rgpd` ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | gouvernance des données, propriétaire et intendant, qualité | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |

---

### 2.4 – Les coûts du système d'information par activité (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord », lecture d'une répartition des dépenses du SI par nature et par activité, dépenses rapportées à une unité d'œuvre et comparées à un panel, poids des doublons, leviers chiffrés par additions, indicateur de suivi. Limites : additions simples sur des sommes rondes ; aucune règle comptable, aucune analyse d'écarts, aucune refacturation, aucun coût complet de prestations, aucun coût total de possession ; ni tableau de bord du SI à quatre axes, ni pilotage du contrat d'infogérance (dossier 1).

**Annexes mobilisées** : annexe 2.4 (dépenses de 2028 : 3 600 k€, personnel 1 400, infogérance 900, licences et abonnements 800, matériels 300, télécommunications 200 ; formation 1 500, appui 950, parc 360, support 790 ; 600 € par étudiant ou apprenti contre 400 à 500 €, 100 € par entreprise accompagnée contre 60 à 80 €, 3 000 € par manifestation contre 2 500 à 3 500 €, support environ 22 % contre 15 à 20 %, environ 5,6 % des ressources contre 4 à 5 % ; doublons 120 + 80, 180 + 120, 180 + 120 ; abonnements 90 k€ contre 40 k€ ; postes 240 k€ contre 150 k€) ; annexe 1.1 (ressources de 64 M€, 2 500 étudiants et apprentis, 9 500 entreprises accompagnées, 120 manifestations, objectif 4 d'« Entreprendre 2031 » : maîtriser les coûts après la fusion).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Leviers d'une analyse fine des coûts du SI présentés : structure par nature, répartition par activité selon ce qu'elle consomme, rapport à une unité d'œuvre, comparaison à des repères, repérage des doublons et des coûts cachés, part des dépenses engagées ou pilotables | 0,5 |
| 2 | Analyse appliquée : formation et appui au-dessus du panel, parc dans la fourchette, support et ratio global au-dessus ; doublons 200 + 300 + 300 = 800 k€, environ 22 % des dépenses, un cinquième des dépenses de la formation et de l'appui ; prudences de lecture (clé de répartition, unité d'œuvre, comparabilité) | 0,5 |
| 3 | Trois leviers chiffrés par additions : convergence 80 + 120 + 120 = 320 k€ ; abonnements 90 − 40 = 50 k€ ; postes 240 − 150 = 90 k€ ; total 460 k€ (0,5 pour au moins deux leviers justes et chiffrés, dont celui des doublons) | 0,5 |
| 4 | Un indicateur de suivi des coûts du SI, avec sa formule, sa source, sa fréquence, sa cible et son axe, relié à un constat de l'annexe | 0,5 |

**Réponse attendue**

**Les leviers d'une analyse fine des coûts du SI** (0,5 pt) (F09 § 2). Une analyse fine rend lisible une dépense souvent jugée élevée et opaque, et la relie à l'activité : elle présente la **structure par nature** (personnel, prestations externes, licences, matériels, télécommunications) et distingue les dépenses **engagées** à court terme de celles qui se pilotent ; elle **répartit** les dépenses entre les activités selon ce qu'elles consomment (applications utilisées, postes) ; elle les **rapporte à une unité d'œuvre** propre à chaque activité (apprenant, entreprise accompagnée, manifestation) pour les rendre comparables dans le temps et avec des **repères** extérieurs ; elle repère les **doublons** et les **coûts cachés** (ressaisies, outils souscrits hors de la DSI). Elle éclaire une décision ; elle ne juge pas à elle seule la performance d'une direction.

**L'analyse de l'annexe 2.4** (0,5 pt) :
- **un niveau global au-dessus des repères** : environ 5,6 % des ressources contre 4 à 5 % pour le panel ; un ratio mesure un effort, pas une performance, mais l'écart rejoint l'objectif 4 d'« Entreprendre 2031 » ;
- **une structure rigide à court terme** : le personnel de la DSI (1 400 k€) et l'infogérance (900 k€) font 2 300 k€, près des deux tiers des dépenses ; les marges de court terme sont dans les licences et abonnements, les matériels et les télécommunications ;
- **par activité** : la **formation** (600 € par étudiant ou apprenti contre 400 à 500 €) et l'**appui aux entreprises** (100 € par entreprise accompagnée contre 60 à 80 €) sont au-dessus du panel ; le **parc** (3 000 € par manifestation, pour 2 500 à 3 500 €) est dans la fourchette et n'est pas prioritaire ; les **fonctions support** pèsent environ 22 % contre 15 à 20 % ;
- **les doublons de la fusion expliquent une large part de l'écart** : 200 + 300 + 300 = **800 k€**, environ 22 % des dépenses du SI ; les licences en double pèsent 300 k€ sur les 1 500 k€ de la formation, soit un cinquième, et 200 k€ sur les 950 k€ de l'appui, soit environ un cinquième aussi : ce sont précisément les deux activités au-dessus du panel. Seule une partie disparaîtra avec un seul outil par fonction (levier 1) ;
- **des prudences de lecture** : la répartition par activité repose sur une clé choisie par la DSI ; l'unité d'œuvre de la formation ignore les 6 000 stagiaires de formation continue, ce qui gonfle le coût par apprenant ; le panel ne tient compte ni des services en ligne propres à chaque chambre ni des deux campus.

**Trois leviers d'optimisation chiffrés** (0,5 pt) :

| Levier | Calcul (annexe 2.4) | Économie annuelle |
|---|---|---|
| Ne garder qu'un logiciel par fonction et un seul hébergement (le moins coûteux de chaque paire disparaît) | 80 + 120 + 120 | **320 k€**, à terme, une fois les migrations faites |
| Un seul outil par usage pour les enquêtes, les lettres d'information et la visioconférence, souscrit par la DSI pour toute la chambre | 90 − 40 | **50 k€** |
| Renouveler les postes de travail tous les cinq ans au lieu de trois | 240 − 150 | **90 k€** |
| **Total** | 320 + 50 + 90 | **460 k€**, soit des dépenses ramenées à environ 3 140 k€ (environ 4,9 % des ressources, dans la fourchette du panel) |

Les deux derniers leviers jouent dès 2030 ; le premier suppose que les logiciels uniques soient en place, ce qui en fait un gain de moyen terme. Allonger la durée d'usage des postes réduit aussi l'empreinte du SI.

**Un indicateur de suivi des coûts du SI** (0,5 pt) parmi (F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Dépenses du SI par étudiant ou apprenti | dépenses du SI réparties sur la formation / nombre d'étudiants et d'apprentis, comparé au repère du panel | suivi des dépenses du SI par nature et par activité tenu par la DSI et le service financier ; effectifs des logiciels de gestion de la formation | semestrielle, en cumul sur douze mois | 500 € au plus en 2031, haut de la fourchette du panel (600 € en 2028) | financier |
| Dépenses annuelles consacrées aux doublons hérités de la fusion | somme des licences, de la maintenance et de l'hébergement des applications et des salles en double | inventaire des applications de la DSI ; factures des éditeurs et de l'ESN infogérante | semestrielle | 0 k€ à la fin de 2031 (800 k€ en 2028) | financier |

**Réponses tolérées**
- Autre levier chiffré à partir de l'annexe (seul le logiciel de relation ou seul l'hébergement regroupé, par exemple), s'il est justifié.
- Économie des doublons estimée autrement (la totalité d'un des deux outils), si l'hypothèse est écrite ; la lecture de l'annexe donne 320 k€.
- Autre indicateur complet et relié au cas (dépenses du SI par entreprise accompagnée, part des dépenses du SI dans les ressources).
- Analyse de la structure en dépenses de fonctionnement courant et de projets, si elle est reliée au cas.

**Erreurs fréquentes**
- *Coût par unité d'œuvre lu comme une performance des directions* — il dépend de la clé de répartition, de l'unité choisie et des doublons hérités.
- *Ratio élevé présenté comme la preuve d'un SI inefficace* — il mesure un effort ; il faut en chercher les causes.
- *Additionner l'économie de la totalité des 800 k€ de doublons* — un logiciel et un hébergement par fonction restent nécessaires.
- *Analyse d'écarts budgétaires, refacturation aux directions ou coût complet des prestations* — hors du champ de la question (UE 3).
- *Indicateur sans source ni cible* (`ET-18`) ; *indicateurs de coûts dans une logique fermée* (`JUR-A03`).
- *Hors sujet vers le pilotage du contrat d'infogérance ou le tableau de bord du SI* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : structure des dépenses, répartition par activité, coûts cachés, ratio de cadrage | lecture et analyse | F09 § 2 | notion de cours |
| Indicateur à cinq champs (formule, source, fréquence, cible, axe) | indicateur de suivi des coûts | F09 § 4 | notion de cours |
