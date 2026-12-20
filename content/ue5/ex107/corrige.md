# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 107 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F03 architecture, urbanisation et informatique en nuage (§ 5.1, modèles de service et de déploiement ; § 5.2, responsabilité partagée ; § 5.3, réversibilité, portabilité et souveraineté), F07 données et gouvernance (§ 1, données de référence, dictionnaire, métadonnées ; § 7, interopérabilité ; § 8.1, rôles ; § 8.3, qualité ; § 8.4, cycle de vie ; § 8.5, souveraineté et portabilité), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, indicateurs ; § 5, choix des graphiques et biais de lecture ; § 6, outils décisionnels), F09 performance du SI (§ 2, coûts directs, indirects et cachés ; § 3, TCO, CAPEX et OPEX, ROI et délai de récupération), F15 RGPD opérationnel, `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, totaux de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données de référence de l'offre | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes | 2 |
| 2.2 La qualité et le cycle de vie des données de fréquentation et de ponctualité | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 2,5 |
| 2.3 La démarche d'analyse pour les quatre lignes les moins fréquentées | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation | 2,5 |
| 2.4 Le classeur de suivi et l'outil de visualisation des données | `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 1,5 |
| 2.5 L'hébergement des données du futur SAE | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique | 2 |
| 2.6 Le coût total de possession des deux options d'équipement des conducteurs | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI | 2,5 |
| **Dossier 2 – Organiser et analyser les données et maîtriser les coûts du système d'information** |  | **13** |

Répartition indicative : connaissances (données de référence, dimensions de la qualité des données, dictionnaire, cycle de vie, chaîne de valeur des données, choix d'un graphique et biais de lecture, informatique décisionnelle, Big Data, modèles de l'informatique en nuage, souveraineté numérique, TCO, coûts directs, indirects et cachés, ROI et délai de récupération) environ 3 points (la moitié des items 2.1-1, 2.2-1, 2.2-3, 2.2-4, 2.3-1, 2.4-2, 2.5-1, 2.5-2, 2.5-3, 2.6-1 et 2.6-4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10 points, soit plus de 75 %. Durée conseillée : 13 points × 4,5 minutes, soit environ 58 minutes.

Aucune règle de droit n'est attendue : le droit applicable au fournisseur de nuage est un fait donné par l'annexe 2.3, l'offre des lignes est décidée par la région (fait donné, sans négociation à analyser) et les textes de l'annexe 2.5 ne se citent qu'en principe. Aucun modèle de données, aucune requête, aucun détail technique des échanges, aucun calcul statistique, aucune expertise technique des infrastructures, aucun calcul actualisé, aucune analyse d'écarts et aucune règle comptable ne sont demandés.

---

### 2.1 – Les données de référence de l'offre (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ». Limites : aucun détail technique des échanges ; « L'interopérabilité doit être abordée à la fois sur le plan technique et sur le plan organisationnel. »

**Annexes mobilisées** : annexe 2.1 (données de l'offre décrites dans le logiciel d'exploitation, le SAE, le site de réservation, le tableur des circuits et par la région ; un même arrêt sous quatre désignations ; arrêt déplacé mis à jour dans le seul SAE ; horaires publiés décalés ; 250 arrêts sans code régional connu ; douze autocars inconnus du SAE ; responsabilités dispersées ; fichier unique demandé par la région) ; annexe 1.1 (applications, données partagées avec la région, plan « ESTRALVE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Données de référence définies (stables, partagées par plusieurs applications, un seul propriétaire, saisies une fois) et diagnostic appliqué : quatre descriptions de l'offre, codes différents, conséquences de 2027 | 0,5 |
| 2 | Référentiel unique de l'offre et identifiants : système maître désigné, identifiant unique et stable par objet, code régional porté par chaque arrêt, dates de validité | 0,5 |
| 3 | Responsabilités de mise à jour : propriétaire par domaine, intendant du référentiel, circuit de modification des arrêts provisoires et des horaires | 0,5 |
| 4 | Diffusion aux logiciels (saisie unique, interfaces, fin des ressaisies) et interopérabilité avec la région sur les plans technique, sémantique et organisationnel (fichier unique produit par le référentiel, contrôle avant envoi, calendrier, interlocuteur) | 0,5 |

**Réponse attendue**

**Les données de référence** (item 1) sont les données stables et partagées par plusieurs applications et plusieurs services, qui décrivent les objets de base de l'activité : ici les lignes, les arrêts, les horaires théoriques, les circuits scolaires et les autocars. Elles se gèrent dans un **référentiel unique** : chaque donnée a un seul propriétaire, elle est saisie une seule fois, puis diffusée aux applications qui l'utilisent (F07 § 1). Elles se distinguent des données de mouvement (validations, positions, courses réalisées), qui s'y rattachent.

Diagnostic : l'offre d'ESTRALVE est décrite quatre fois, plus une cinquième par la région, avec des identifiants différents (« COLL-L6 », arrêt n° 2215, « parking du collège », « R06-0412 » pour un même arrêt). Les conséquences sont visibles : un arrêt déplacé pendant six semaines sans que la région le sache, des fiches horaires fausses pendant deux mois, 250 arrêts du SAE impossibles à relier aux validations, douze autocars inconnus du SAE. La région rejettera en 2029 tout fichier qui contiendrait un arrêt inconnu.

**L'organisation proposée**, en quatre éléments :

1. **Le référentiel unique de l'offre** (item 2) : le logiciel d'exploitation, où le service des méthodes construit déjà les lignes, les horaires et les circuits, devient le **système maître** de l'offre ; les arrêts y sont complétés de leur position et les circuits y sont décrits avec leurs arrêts (le tableur des circuits disparaît pour la description de l'offre ; les élèves restent hors de ce référentiel). Si le logiciel ne le permet pas, un référentiel dédié des données de l'offre joue ce rôle. Les autres outils (SAE, site de réservation, logiciel de l'atelier) deviennent **consommateurs** : ils ne créent plus d'arrêt ni d'horaire.
2. **Les identifiants** (item 2) : un identifiant unique et stable par objet, jamais réutilisé. Chaque arrêt porte son **code régional** comme identifiant d'échange (la table de correspondance tenue à la main disparaît ; les 250 arrêts sans code sont rapprochés une fois pour toutes avec la région) ; chaque autocar a un identifiant unique (le numéro de parc, par exemple), avec l'immatriculation et le numéro de boîtier comme attributs, ce qui fait entrer les douze autocars du tourisme dans le SAE ; chaque ligne, course et circuit a un code commun à tous les outils. Les objets portent des **dates de début et de fin de validité** : un arrêt provisoire pour travaux est créé avec sa date de fin, au lieu d'écraser l'arrêt habituel.
3. **Les responsabilités de mise à jour** (item 3), à titre illustratif : le **service des méthodes**, propriétaire des lignes, des horaires et des arrêts ; le **service du transport scolaire**, propriétaire des circuits ; l'**atelier**, propriétaire des autocars ; un **intendant des données de l'offre** au service des méthodes (Mme DOUVRESSAC ou une personne de son service) tient le référentiel au quotidien et contrôle sa qualité. Le poste de commandement ne modifie plus le SAE : il **demande** un arrêt provisoire, que l'intendant crée dans le référentiel et qui est diffusé partout. La DSI fournit les outils et les interfaces ; elle n'est pas propriétaire du contenu.
4. **La diffusion et l'interopérabilité** (item 4) : à l'intérieur, chaque modification saisie dans le référentiel est diffusée automatiquement, par des interfaces, au SAE, au site de réservation et au logiciel de l'atelier : les ressaisies des 1 200 modifications annuelles d'horaires disparaissent. Vers la région :
   - plan **technique et syntaxique** : le fichier unique de l'offre est produit par le référentiel, dans le format d'échange publié par la région, et non plus par des tableurs envoyés par courriel ;
   - plan **sémantique** : les codes d'arrêts de la région et des définitions partagées (ligne, course, circuit, arrêt provisoire) ;
   - plan **organisationnel** : contrôle de cohérence avant chaque envoi (aucun arrêt inconnu, horaires identiques à ceux du SAE), envoi chaque trimestre et à chaque modification, un interlocuteur désigné de part et d'autre, un traitement des rejets dans un délai convenu.

Ce référentiel sert aussi les questions suivantes : sans codes d'arrêts communs, les validations ne se rattachent ni aux arrêts ni aux courses.

**Réponses tolérées**
- Référentiel de données maîtres dédié, distinct du logiciel d'exploitation, si le système maître et le sens des échanges sont clairs.
- Référentiel des arrêts tenu en commun avec la région (la région maître des codes, ESTRALVE maître des positions et des arrêts provisoires), si les responsabilités sont réparties sans ambiguïté.
- Proposition d'un comité des données de l'offre réunissant les propriétaires, si ce n'est pas la seule réponse sur les responsabilités.
- Mention des API comme moyen de diffusion, sans détail technique.

**Erreurs fréquentes**
- *Interopérabilité traitée sur le seul plan technique* (ET-36 ; limite du programme).
- *Réponse réduite à « acheter un outil »*, sans propriétaire ni règle de mise à jour (`JUR-T03` analyser et argumenter ; ET-01).
- *Modèle de données ou détail technique des échanges*, non demandés (`JUR-T07`).
- *Référentiel unique proposé sans traiter le cas réel de l'arrêt provisoire ni la demande de la région* (`JUR-T08` exploiter toutes les annexes).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données de référence, référentiel unique | définition, système maître, diffusion | F07 § 1 et § 6.2 | notion de cours |
| Interopérabilité | niveaux technique, syntaxique, sémantique, organisationnel | F07 § 7 ; F03 § 3 | notion de cours |
| Propriétaire et intendant des données | rôles illustratifs | F07 § 8.1 | notion de cours |

---

### 2.2 – La qualité et le cycle de vie des données de fréquentation et de ponctualité (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données ». Limite : aucune durée légale de conservation à rechercher ; aucun modèle de données.

**Annexes mobilisées** : annexe 2.2 (sources : validations, comptages, ponctualité calculée par le SAE ; défauts relevés : validations sans arrêt, autocars sans boîtier actif, doublons, autocars sans valideur sur la ligne 13 ; tableaux 1 à 3) ; annexe 2.5 (ISO/IEC 25012, RGPD) ; annexe 1.1 (valideurs de la région, SAE, plan « ESTRALVE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Qualité des données définie ; trois défauts tirés de l'annexe 2.2, chacun rattaché à une dimension de la qualité et assorti de sa conséquence pour l'analyse (1 pt pour trois défauts complets, 0,5 pour deux) | 1 |
| 2 | Trois règles de qualité précises et contrôlables, reliées aux défauts relevés | 0,5 |
| 3 | Dictionnaire de données défini (rubriques) et trois entrées, dont la ponctualité d'une course précisée comme indicateur à cinq champs (formule, source, fréquence, cible, axe) | 0,5 |
| 4 | Étapes du cycle de vie appliquées aux données de fréquentation et de ponctualité, avec les données personnelles en principe | 0,5 |

**Réponse attendue**

**La qualité des données** (item 1) est leur aptitude à servir l'usage qu'on en attend, ici décider de l'offre des lignes et suivre la ponctualité. ISO/IEC 25012 la décrit par des caractéristiques (annexe 2.5 ; F07 § 8.3) : exactitude, complétude, cohérence, actualité, accessibilité, auxquelles on ajoute l'unicité. Trois défauts, parmi :

| Défaut (annexe 2.2) | Dimension | Conséquence pour l'analyse |
|---|---|---|
| 6 % des validations sans arrêt identifié, 15 % au dépôt D ; 5 % des courses sans mesure de ponctualité, 25 % sur la ligne 13 | **complétude** | la fréquentation par arrêt est inconnue pour une part des voyages ; la ponctualité de la ligne 13 (86 %) ne porte que sur trois courses sur quatre, peut-être les moins perturbées |
| environ 30 000 validations reçues deux fois en mars et en avril 2027, jamais retirées | **unicité** | fréquentation surestimée sur ces deux mois et évolutions faussées (de l'ordre de 1 % du total annuel, mais davantage sur une ligne ou un mois) |
| retard mesuré au départ (Tarvenne, B) ou à chaque arrêt (C, D, E) ; seuil de 3 ou de 5 minutes selon le document ; avances non comptées | **cohérence** | les taux ne sont pas comparables : 92 à 95 % au départ contre 78 à 86 % à chaque arrêt ; deux chiffres différents pour une même course ; un autocar en avance, qui fait manquer l'arrêt, est compté « à l'heure » |
| les validations ne comptent qu'environ trois voyages sur quatre, de 60 % à 85 % selon la ligne ; tickets vendus à bord sur la ligne 13 pendant quatre mois | **exactitude** | la fréquentation est sous-estimée, et inégalement d'une ligne à l'autre : le classement des lignes et la baisse de la ligne 13 sont faussés |
| validations reçues une fois par mois ; comptages un seul jour par an | **actualité** | pas de suivi réactif, comptages peu représentatifs d'une année |

**Trois règles de qualité** (item 2), parmi :
- **rattachement** : toute validation porte un code d'arrêt connu du référentiel de l'offre ; à défaut, elle est rattachée à la course par la ligne et l'heure, et signalée ; le taux de validations rattachées est suivi par dépôt ;
- **unicité** : chaque envoi de la région porte un numéro de lot, et un lot ou une ligne identique en tous points déjà reçus sont rejetés à la réception ; les doublons de 2027 sont retirés et inscrits dans un journal des rejets ;
- **définition unique de la ponctualité** : une seule mesure pour les cinq dépôts (à chaque arrêt, seuil unique, avances comptées), et aucun taux publié sans la part des courses mesurées ;
- **complétude de la mesure** : un autocar ne part pas sans boîtier actif, contrôlé à la sortie du dépôt, et les autocars de remplacement sont équipés ;
- **fréquentation corrigée** : toute comparaison entre lignes utilise les validations corrigées par la part des voyageurs qui valident, mesurée par les comptages.

**Le dictionnaire de données** (item 3) est le référentiel qui décrit chaque donnée de façon partagée : nom, définition, format et domaine de valeurs, règle de calcul ou de contrôle, source (système maître), propriétaire, fréquence de mise à jour, caractère personnel ou non (F07 § 1). Ce n'est pas un modèle de données. Trois entrées, par exemple :

| Donnée | Définition et règle | Format | Source | Propriétaire | Caractère personnel |
|---|---|---|---|---|---|
| Validation | passage d'un titre de transport sur un valideur, rattaché à une course et à un arrêt ; jamais enregistrée deux fois | date, heure, valideur, code régional de l'arrêt, ligne, course, type de titre | fichier mensuel de la région | service des méthodes (propriétaire) ; intendant des données de l'offre | non : le fichier ne comporte aucun identifiant de voyageur |
| Voyageurs comptés | montées comptées sur une course un jour donné | nombre entier par course et par arrêt | comptages manuels | service des méthodes | non |
| Ponctualité d'une course | voir l'indicateur ci-dessous | pourcentage | horaires réalisés du SAE | direction de l'exploitation | non dans l'indicateur ; les positions détaillées sont rattachées au conducteur |

**L'indicateur de ponctualité**, dans le dictionnaire :

| Champ | Contenu |
|---|---|
| Formule | courses parties de chaque arrêt avec moins de 5 minutes de retard et sans avance / courses dont la ponctualité est mesurée × 100, par ligne, dépôt, tranche horaire et mois, publié avec le taux de courses mesurées |
| Source | horaires réalisés du SAE, rapprochés des horaires théoriques du référentiel de l'offre |
| Fréquence | quotidienne pour l'exploitation, mensuelle pour le comité de direction et la région |
| Cible | au moins 90 % des courses mesurées à l'heure en 2029 sur chaque ligne, avec au moins 98 % des courses mesurées |
| Axe | client (BSC) ; il sert l'objectif 2 d'« ESTRALVE 2032 » |

**Le cycle de vie** (item 4) des données de fréquentation et de ponctualité (F07 § 8.4) :
- **création et collecte** : validations par les valideurs de la région, positions et horaires réalisés par les boîtiers, comptages par les agents ;
- **contrôle et stockage** : à la réception, dédoublonnage, rattachement aux arrêts et aux courses du référentiel, puis stockage dans une base unique et historisée (et non dans des classeurs) ;
- **usage et partage** : analyses des lignes, tableau de bord de ponctualité, rapport à la région, chiffres des chefs de dépôt ;
- **archivage** : conservation des agrégats par ligne, course et mois, qui suffisent aux comparaisons sur plusieurs années ;
- **suppression** : purge des données détaillées au terme d'une durée fixée par une règle interne, selon la finalité. Les positions rattachées aux conducteurs sont des données personnelles protégées par le RGPD : seules les données nécessaires sont conservées, pour une durée limitée (annexe 2.5, en principe).

**Réponses tolérées**
- Autres dimensions (traçabilité, conformité, représentativité des comptages rattachée à l'exactitude), si le rattachement est justifié.
- Défaut « codes d'arrêts différents de ceux de la région » (annexe 2.1) rattaché à la cohérence, s'il est relié aux données de validation.
- Autre cible justifiée (par exemple 95 % au départ du terminus, si la définition retenue est la mesure au départ), ou axe processus.
- Seuil de 3 minutes retenu dans la définition unique, si le choix est expliqué.
- Cycle de vie en sept étapes du guide (collecte, stockage, traitement, partage, archivage, destruction…), si les étapes sont appliquées au cas.

**Erreurs fréquentes**
- *Défauts cités sans dimension ni conséquence, ou dimensions récitées sans les annexes* (`JUR-T01` ; ET-39).
- *Dictionnaire de données confondu avec un modèle de données* (ET-23) ; indicateur sans cible ni source (ET-18).
- *Suppression proposée des courses sans mesure ou des valeurs gênantes, sans les tracer* (F08 § 7).
- *Durées légales de conservation recherchées ou analyse juridique* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012:2008 | modèle de qualité des données, en principe | `iso_iec_25012` / F07 § 8.3 | en vigueur [S] |
| Dictionnaire de données, cycle de vie | rubriques, étapes | F07 § 1 et § 8.4 | notion de cours |
| Indicateur à cinq champs | formule, source, fréquence, cible, axe | F08 § 3 ; F09 § 4 | notion de cours |
| RGPD | minimisation et conservation limitée des positions rattachées aux conducteurs, en principe | `rgpd` / F15 | en vigueur [V] |

---

### 2.3 – La démarche d'analyse pour les quatre lignes les moins fréquentées (2,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ». Limites : « L'usage des outils ne dispense pas d'une lecture critique des corrélations et biais. » « L'interprétation doit être reliée à la stratégie globale, non isolée de son contexte. »

**Annexes mobilisées** : annexe 2.2 (question de la gérante ; comité de suivi de juin 2028 ; offre décidée par la région ; transport à la demande dans les communautés de communes A et B, une demande sur cinq refusée, huit places ; tableaux 1 à 3 ; défauts relevés) ; annexe 1.1 (objectifs 1 et 2 d'« ESTRALVE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de valeur des données présentée et appliquée : trois questions à traiter et données à mobiliser, tirées de l'annexe 2.2 | 0,5 |
| 2 | Analyses adaptées (description par ligne et par tranche horaire, correction des validations par les comptages, offre rapportée à la fréquentation, capacité du transport à la demande, scénarios) | 0,5 |
| 3 | Deux visualisations construites sur les données de l'annexe (type, axes, message, piège de lecture évité) | 0,5 |
| 4 | Restitution au comité de suivi : support court, message, limites, scénarios et recommandation, décision laissée à la région | 0,5 |
| 5 | Ce que les données permettent de conclure et ce qu'elles ne permettent pas, argumenté par les chiffres de l'annexe (biais de mesure, artefact de la ligne 13, comparabilité, données manquantes) | 0,5 |

**Réponse attendue**

**La chaîne de valeur des données** (item 1) conduit de la donnée brute à la décision : collecte, préparation et contrôle de la qualité, stockage, analyse, visualisation et restitution, puis décision et suivi (F08 § 1). Chaque maillon ajoute de la valeur ou en perd : une analyse sur des données biaisées conduit à une mauvaise décision. Appliquée à la question de la gérante :

- **trois questions à traiter**, parmi : quelle est la fréquentation réelle de chacune des quatre lignes, par tranche horaire, et son évolution ? Quelles courses pourraient être assurées par le transport à la demande sans dégrader le service (capacité de huit places, demandes déjà refusées) ? Quel rôle ces lignes jouent-elles dans le réseau (déplacements domicile-travail et domicile-études aux heures de pointe, communes sans transport à la demande, ponctualité) ?
- **données à mobiliser** : validations dédoublonnées et rattachées aux courses (question 2.2) ; comptages manuels, pour corriger les validations ; courses et kilomètres du logiciel d'exploitation ; ponctualité recalculée selon une définition unique ; réservations et demandes refusées du transport à la demande ; périmètre du transport à la demande (communauté de communes A pour les lignes 13 et 14).

**Les analyses** (item 2) sont descriptives et exploratoires, sans calcul statistique (F08 § 2) :
- fréquentation par ligne et par tranche horaire, et évolution depuis 2025 ;
- correction des validations par la part des voyageurs qui valident (comptages) avant de classer les lignes ;
- offre rapportée à la fréquentation : les quatre lignes représentent 16 % des kilomètres pour 6 % des validations ;
- comparaison des validations par course de chaque tranche à la capacité d'un véhicule du transport à la demande (huit places) ;
- examen des anomalies avant toute conclusion (ligne 13 sans valideur l'été, courses sans mesure) ;
- construction de scénarios gradués (maintien des pointes, transport à la demande aux heures creuses là où il existe) et de leurs effets sur les voyageurs.

**Deux visualisations** (item 3), parmi :
- **barres groupées** des validations par course des quatre lignes, par tranche horaire (tableau 2), avec une ligne horizontale à huit places : elles montrent que la journée, la soirée et le week-end comptent 2 à 8 validations par course, de l'ordre de la capacité d'un véhicule du transport à la demande, alors que les pointes la dépassent nettement (14 à 22, sauf la ligne 13 : 8 et 9). Une fois corrigées par la part des voyageurs qui valident, les courses de journée de la ligne 12 dépassent toutefois dix voyageurs (8 / 0,7) et celles de la ligne 11 atteignent huit (7 / 0,85) : seules les heures creuses des lignes 13 et 14 restent nettement sous huit places (5 environ en journée, 3 en soirée) ;
- **barres côte à côte** de la part des kilomètres et de la part des validations des quatorze lignes (tableau 1), triées par validations : l'écart des lignes 11 à 14 (16 % de l'offre pour 6 % des validations) apparaît, ainsi que celui de la ligne 13 (5 % des kilomètres pour 1 % des validations) ;
- **barres comparant validations et voyageurs comptés** pour les quatre lignes (tableaux 1 et 3) : à validations égales, la ligne 12 transporte plus de voyageurs (230 par jour) que la ligne 11 (190), et la ligne 13 plus que la ligne 14.

Pièges à éviter : axe tronqué qui exagère les écarts, valeurs absolues au lieu de valeurs par course, ponctualité de dépôts différents présentée sur un même graphique sans avertissement (F08 § 5).

**La restitution au comité de suivi** (item 4) : une note d'une ou deux pages, construite autour d'un message (« les heures creuses des lignes 13 et 14, même corrigées des voyageurs qui ne valident pas, transportent moins de voyageurs qu'un véhicule du transport à la demande ne peut en prendre ; les pointes des quatre lignes doivent être maintenues »), des deux visualisations, des limites des données dites clairement, et de scénarios gradués : par exemple, transport à la demande aux heures creuses des lignes 13 et 14, où il existe déjà, en renforçant sa capacité ; maintien de la ligne 11, en croissance ; amélioration de la ponctualité de la ligne 12 avant toute décision ; nouveaux comptages avant de trancher. Elle sert l'objectif 1 d'« ESTRALVE 2032 » (développer le transport à la demande sans dégrader le service rendu pour la région). La décision appartient à la région : la note l'éclaire, elle ne la prend pas.

**Ce que les données permettent et ne permettent pas de conclure** (item 5) :
- **elles permettent** de dire que les heures creuses des quatre lignes sont très peu fréquentées (2 à 8 validations par course), que les pointes concentrent 65 à 80 % de leurs validations, que l'offre de ces lignes est forte au regard de leur fréquentation (16 % des kilomètres, 6 % des validations), et que la ligne 11 progresse (+ 20 % de validations, + 19 % de voyageurs comptés) : la réduire irait à contre-courant ;
- **elles ne permettent pas** :
  - de **classer** sûrement les quatre lignes : les validations ne couvrent que 60 % à 85 % des voyageurs selon la ligne ; d'après les comptages, la ligne 12 transporte plus que la ligne 11, la ligne 13 plus que la ligne 14 ;
  - de conclure à l'**effondrement de la ligne 13** : sa baisse de 20 % des validations vient en partie des autocars sans valideur de l'été ; les comptages ne baissent que de 7 % ; et un quart de ses courses n'a aucune mesure de ponctualité ;
  - de **comparer la ponctualité** des lignes : la ligne 12 (78 %, mesurée à chaque arrêt) n'est pas forcément moins ponctuelle que la ligne 11 (92 %, mesurée au départ). Le recul de la ligne 12 (− 10 %) va avec une ponctualité faible, mais une corrélation ne prouve pas que les retards font fuir les voyageurs ;
  - de connaître les **trajets** (montées seulement, aucune descente, aucune correspondance), les voyageurs qui ne prennent pas l'autocar faute d'horaire adapté, ni la capacité du transport à la demande à absorber des voyageurs nouveaux, alors qu'il refuse déjà une demande sur cinq ; les lignes 11 et 12 desservent d'ailleurs des communes où il n'existe pas ;
  - d'extrapoler à l'année un comptage d'un seul jour de novembre.

**Réponses tolérées**
- Autres questions, données ou visualisations (carte de chaleur des validations par course, ligne × tranche ; nuage de points kilomètres et validations), si elles s'appuient sur les tableaux de l'annexe et portent un message.
- Proposition de comptages complémentaires ou d'une enquête auprès des voyageurs avant la décision.
- Restitution sous forme de tableau de bord commenté, si le message et les limites y figurent.
- Recommandation différente (expérimentation sur une seule ligne), si elle découle des données et de leurs limites.
- Remarque que les validations comptent des montées et non la charge du véhicule (les voyageurs descendent en route) : la comparaison à huit places est un ordre de grandeur.

**Erreurs fréquentes**
- *Validations prises pour la fréquentation, classement des lignes accepté sans critique* (ET-26 ; `JUR-D06` prudence d'interprétation).
- *Corrélation entre ponctualité et baisse de fréquentation présentée comme une causalité* (ET-26).
- *Visualisation citée sans données de l'annexe ni message* (`JUR-T01`).
- *Analyse prédictive, calcul statistique ou négociation avec la région* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de valeur des données, chaîne décisionnelle | collecte, préparation, stockage, analyse, restitution, décision | F08 § 1 | notion de cours |
| Analyses descriptive et exploratoire | méthodes, sans calcul statistique | F08 § 2 | notion de cours |
| Choix d'un graphique, biais de lecture, corrélation et causalité | barres, axes, biais de sélection | F08 § 5 | notion de cours |

---

### 2.4 – Le classeur de suivi et l'outil de visualisation des données (1,5 point)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. ». Limite : aucune manipulation d'un outil n'est demandée ; aucun produit du marché n'est à choisir.

**Annexes mobilisées** : annexe 2.2 (classeur de suivi des lignes : quatre extractions fusionnées à la main en trois jours, macros d'un salarié parti, graphiques recopiés, aucune mise à jour automatique, quatre versions aux totaux différents, chefs de dépôt sans chiffres ; doublons jamais retirés) ; annexe 2.1 (table de correspondance des arrêts non mise à jour depuis 2025).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois limites du classeur tirées de l'annexe et argumentées (fiabilité, dépendance et maintenance, absence de version unique, délai et diffusion) | 0,5 |
| 2 | Apports d'un outil de visualisation des données appliqués au cas, présenté comme l'outil d'une démarche décisionnelle et non comme une solution en soi | 0,5 |
| 3 | Conditions : données sources, droits d'accès, compétences, gouvernance des rapports, appliquées au cas | 0,5 |

**Réponse attendue**

**Trois limites du classeur** (item 1), parmi :
- **fiabilité** : quatre extractions fusionnées à la main chaque mois, des arrêts rapprochés par une table de correspondance de 2025, des doublons jamais retirés : chaque mois peut introduire des erreurs, que personne ne voit ;
- **dépendance et maintenance** : des macros écrites par un salarié parti, que personne ne sait modifier ; le contrôleur de gestion y passe trois jours par mois ; une seule personne sait produire les chiffres ;
- **absence de version unique** : quatre versions aux totaux différents en janvier 2028 ; des graphiques recopiés dans une présentation, figés et sans lien avec les données : le comité de direction peut décider sur des chiffres faux ;
- **délai et diffusion** : des chiffres mensuels, tardifs, sans détail par tranche horaire ni possibilité d'approfondir ; les chefs de dépôt, qui pourraient agir sur la ponctualité, ne reçoivent rien.

**Ce qu'apporterait un outil de visualisation des données** (item 2) : un outil de visualisation se connecte directement aux sources, prépare les données selon des règles écrites, les réunit dans un modèle unique et publie des tableaux de bord interactifs, rafraîchis automatiquement (F08 § 6). Pour ESTRALVE : la fin des fusions manuelles et des macros ; une **version unique** des chiffres, fondée sur les définitions du dictionnaire (question 2.2) ; des filtres par ligne, dépôt, tranche horaire et mois, avec la possibilité d'approfondir d'un total à une course ; des tableaux publiés en ligne pour le comité de direction et les chefs de dépôt, et des visualisations prêtes pour le comité de suivi avec la région. Mais l'outil ne vaut que dans une démarche décisionnelle : collecte, préparation, stockage, restitution, décision (ET-05).

**Les conditions** (item 3) :
- **données sources** : des données fiabilisées à la source et préparées automatiquement (dédoublonnage, rattachement aux arrêts par le référentiel de l'offre de la question 2.1, définition unique de la ponctualité), stockées dans une base historisée ; sinon, l'outil diffusera plus vite des chiffres faux ;
- **droits d'accès** : des droits par rôle (chaque chef de dépôt voit son dépôt ; le comité de direction voit tout ; la région ne reçoit que les données de son réseau) ; aucune donnée rattachée à un conducteur dans les tableaux de suivi des lignes (RGPD, en principe) ;
- **compétences** : un référent de l'outil (à la DSI ou au contrôle de gestion), qui ne soit plus une seule personne irremplaçable ; une formation des utilisateurs à la lecture des tableaux et à leurs limites ; une culture de la donnée au comité de direction ;
- **gouvernance des rapports** : un propriétaire pour chaque tableau de bord, un catalogue des rapports qui distingue les rapports validés des analyses personnelles, un circuit de demande d'évolution, et l'abandon du classeur à une date annoncée, pour qu'aucune version parallèle ne survive.

**Réponses tolérées**
- Mention d'un tableur avancé connecté aux sources comme étape transitoire, si ses limites sont dites.
- Conditions de coût et d'hébergement de l'outil, en plus des quatre demandées.
- Autres limites tirées de l'annexe (aucune mise à jour automatique, aucun détail par tranche horaire).

**Erreurs fréquentes**
- *Informatique décisionnelle réduite à un outil ou à un produit du marché* (ET-05 ; `JUR-D02`).
- *Limites génériques des tableurs, sans les faits de l'annexe* (`JUR-T01`).
- *Conditions oubliées : un outil branché sur des données non fiabilisées* (`JUR-D03` culture de la donnée et gouvernance).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Outils décisionnels | tableur avancé, outils de visualisation : fonctions, limites, critères | F08 § 6 | notion de cours |
| Démarche décisionnelle | collecte, préparation, stockage, restitution | F08 § 1 | notion de cours |
| RGPD | données rattachées aux conducteurs exclues des tableaux, en principe | `rgpd` | en vigueur [V] |

---

### 2.5 – L'hébergement des données du futur SAE (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ». Limites : « L'expertise technique des infrastructures (serveurs, réseaux) n'est pas attendue. »

**Annexes mobilisées** : annexe 2.3 (données produites, volumes, temps réel, historique sans limite, rattachement aux conducteurs, hébergement chez un fournisseur de nuage établi hors de l'Union européenne, sauvegardes non localisées, support depuis plusieurs pays, droit applicable signalé par la région, exigences de la région, point de vue du directeur de l'exploitation) ; annexe 2.5 (RGPD, Data Act, SecNumCloud, référentiel du Cigref) ; annexe 1.1 (DSI de sept personnes, données partagées avec la région).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Big Data défini (volume, vitesse, variété, véracité, valeur) et appliqué aux données du futur SAE ; « tout conserver » discuté (valeur, coût, minimisation) | 0,5 |
| 2 | Informatique en nuage et centres de données : modèle SaaS sur nuage public, apports et dépendances (éditeur et fournisseur de nuage, continuité du temps réel, responsabilité partagée) appliqués au cas | 0,5 |
| 3 | Souveraineté numérique définie (localisation, droit applicable, dépendance, maîtrise des données) et appliquée : fournisseur établi hors de l'Union, sauvegardes non localisées, exigences de la région, repères de l'annexe 2.5 | 0,5 |
| 4 | Trois conditions précises à poser à MOBIRANDE Systèmes, reliées aux enjeux | 0,5 |

**Réponse attendue**

**Le Big Data** (item 1) désigne des données dont le volume, la vitesse de production et la variété dépassent les outils habituels ; on y ajoute la véracité et la valeur (F07). Le futur SAE en présente tous les traits :
- **volume** : jusqu'à 1,3 million de positions par jour, de l'ordre de 300 millions par an, un demi-téraoctet par an, soit environ 5 téraoctets en dix ans d'historique ;
- **vitesse** : une position toutes les dix secondes, une information des voyageurs mise à jour toutes les trente secondes ;
- **variété** : positions, événements de conduite et d'ouverture des portes, horaires réalisés, messages, et demain les validations rattachées aux courses ;
- **véracité** : des autocars sans boîtier actif certains jours (annexe 2.2) ;
- **valeur** : ponctualité, information des voyageurs, analyse des lignes (question 2.3).

La valeur ne vient pas de la quantité : « tout conserver sans limite » (l'éditeur, M. ORBEZAC) accroît les coûts de stockage et les risques, et se heurte au RGPD pour les positions et les événements rattachés aux conducteurs : finalités déterminées, données limitées au nécessaire, conservation limitée (annexe 2.5, en principe). Des agrégats par course et par ligne suffisent pour les analyses de plusieurs années.

**L'informatique en nuage et les centres de données** (item 2) : le futur SAE est fourni en **SaaS** par MOBIRANDE Systèmes, sur l'infrastructure d'un **nuage public**, c'est-à-dire des ressources mutualisées dans les centres de données d'un grand fournisseur (F03 § 5.1). Apports : capacité qui suit les volumes, disponibilité, aucune infrastructure à exploiter pour une DSI de sept personnes. Limites : une **double dépendance**, envers l'éditeur et envers son fournisseur de nuage, que l'entreprise ne choisit pas ; un service temps réel, qui conditionne la régulation et l'information des voyageurs de 5 h 30 à 21 h 30, dépendant du réseau et de ces deux prestataires ; des coûts qui croissent avec l'historique. Le modèle de **responsabilité partagée** s'applique : même en SaaS, ESTRALVE reste responsable de ses données et de leur usage (F03 § 5.2 ; RGPD, en principe).

**La souveraineté numérique** (item 3) est la capacité à garder la maîtrise de ses données : savoir où elles sont, quel droit s'applique à ceux qui les hébergent, qui peut y accéder, et pouvoir les récupérer ou changer de prestataire (F07 § 8.5). Elle ne se réduit pas à la localisation (ET-37) :
- les données de production sont dans l'Union, mais le fournisseur a son siège hors de l'Union : selon la région, le droit de son pays peut l'obliger à communiquer des données, où qu'elles soient stockées ;
- les sauvegardes ne sont pas localisées, et le support intervient depuis plusieurs pays ;
- les données sont en partie celles du réseau de la région, qui exige de les récupérer à tout moment, dans un format ouvert, et de connaître leur lieu de stockage ;
- repères (annexe 2.5) : une offre **qualifiée SecNumCloud** par l'ANSSI est protégée contre les lois extra-européennes ; le **référentiel du Cigref** permet d'apprécier une offre selon la sécurité, l'immunité aux lois extra-européennes et la maîtrise de la dépendance ; le **Data Act** facilite le changement de fournisseur de services en nuage et l'accès aux données des produits connectés, comme les boîtiers (en principe).

**Trois conditions à poser à MOBIRANDE Systèmes** (item 4), parmi :
- **localisation et droit applicable** : toutes les données, sauvegardes comprises, stockées dans l'Union européenne, avec la liste des prestataires et des lieux d'accès du support ; pour les données du réseau, une offre qualifiée SecNumCloud ou qui réponde aux critères d'immunité du référentiel du Cigref, ou, à défaut, une évaluation écrite du risque présentée à la gérante et à la région ;
- **récupération des données** : un export régulier et à la demande des données du réseau (horaires réalisés, positions, ponctualité), sans frais, dans un format ouvert, à ESTRALVE et à la région, et la possibilité de changer de prestataire sans perte ;
- **conservation et minimisation** : des durées de conservation fixées par ESTRALVE selon la finalité (positions détaillées pendant une durée courte, puis agrégats par course), des données de conduite rattachées aux conducteurs limitées à une finalité définie et à quelques personnes, et une purge effective ;
- **continuité du temps réel** : un engagement mesurable de disponibilité aux heures d'exploitation, sept jours sur sept, et un fonctionnement dégradé connu en cas de coupure.

**Réponses tolérées**
- Proposition d'un hébergement de l'éditeur chez un prestataire européen, si elle est présentée comme une condition et non comme un choix entre plusieurs hébergements.
- Mention des cinq V réduite à trois (volume, vitesse, variété), si la valeur est discutée.
- Mention, en principe, de l'encadrement des transferts de données hors de l'Union par le RGPD, sans analyse juridique.

**Erreurs fréquentes**
- *Hébergement « souverain » réduit à la localisation des serveurs* (ET-37).
- *Confusion entre SaaS, PaaS et IaaS, ou « le nuage, c'est la sécurité du fournisseur »* (ET-30 ; `JUR-G11`).
- *Analyse juridique du transfert ou des droits des conducteurs* (`JUR-T07`) — non demandée.
- *Conditions générales, sans lien avec les volumes, la région ou les conducteurs* (`JUR-N01` diagnostiquer puis proposer).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Big Data | volume, vitesse, variété, véracité, valeur | F07 § 0 | notion de cours |
| Informatique en nuage | SaaS, nuage public, responsabilité partagée, réversibilité | F03 § 5 | notion de cours |
| RGPD | finalités, minimisation, conservation limitée, responsabilité envers les prestataires, en principe | `rgpd` / F15 | en vigueur [V] |
| Data Act | changement de fournisseur en nuage, accès aux données des produits connectés, en principe | `data_act` / F07 § 8.5 | en vigueur [V] |
| SecNumCloud 3.2 | qualification d'une offre, protection contre les lois extra-européennes | `secnumcloud_3_2` / F03 § 5.3 | en vigueur [S] |
| Référentiel du cloud de confiance du Cigref | sécurité, immunité, maîtrise de la dépendance ; ni label ni certification | `cigref_cloud_confiance` / F03 § 5.3 | publié [V] |

---

### 2.6 – Le coût total de possession des deux options d'équipement des conducteurs (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », appliquée à la comparaison de deux options d'équipement : coûts sur cinq ans additionnés de tête, coûts directs, indirects et cachés distingués, retour annoncé apprécié. Limites : aucun calcul actualisé, aucune analyse d'écarts, aucune règle comptable ; ce n'est pas le coût complet d'un produit au sens du contrôle de gestion.

**Annexes mobilisées** : annexe 2.4 (deux options ; coûts des offres et coûts non mentionnés ; garantie et durée d'usage des tablettes ; loyer et renouvellement des smartphones ; argumentaire de QUENDRALE Mobilité ; remarques de la directrice administrative et financière ; position de la gérante) ; annexe 1.1 (250 conducteurs, 220 autocars, dépenses du SI d'environ 1,5 M€).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | TCO défini (tous les coûts du cycle de vie, y compris ceux que personne ne facture, sans actualisation) et opposé au prix des offres | 0,5 |
| 2 | Coûts directs, indirects et cachés distingués pour les deux options, avec les montants de l'annexe | 0,5 |
| 3 | Comparaison : 1 000 k€ contre 1 050 k€ (offre B moins chère de 180 k€ mais coût total supérieur de 50 k€), lecture (par an, investissement et fonctionnement, au-delà de cinq ans, postes non chiffrés) | 0,5 |
| 4 | ROI et délai de récupération définis ; retour « en un an » apprécié (prix de l'offre au lieu du coût total, gains non monétaires, première année incomplète, gains identiques pour les deux options) | 0,5 |
| 5 | Option recommandée et justifiée, avec une condition | 0,5 |

**Réponse attendue**

**Le coût total de possession (TCO)** (item 1) est la somme de tous les coûts d'un équipement ou d'un service sur sa durée de vie : acquisition ou loyer, mise en œuvre, exploitation, support, formation, remplacements et sortie, y compris les coûts que personne ne facture (F09 § 3.1). Il ne s'actualise pas ; il se compare entre options sur un même horizon. Les offres ne donnent que leur prix (780 k€ et 600 k€) : ce n'est pas ce que chaque option coûtera à ESTRALVE.

**Les trois catégories de coûts** (item 2), sur cinq ans, en milliers d'euros :

| Catégorie | Option A : tablettes achetées | Option B : smartphones loués |
|---|---|---|
| **Coûts directs**, imputables au seul projet | tablettes 330, installation 50, licence 120, maintenance du logiciel 100, formation 30, données mobiles 120 : **750** | loyer 400, déploiement 20, abonnement 150, formation 30 : **600** |
| **Coûts indirects**, ressources partagées dont une part revient au projet | support par l'ESN, qui gère déjà le réseau et les postes : **150** | assistance aux conducteurs par la DSI : **100** |
| **Coûts cachés**, absents de tout budget | remplacements après casse ou vol 60, temps des chefs de dépôt 40 : **100** | remplacements après casse ou vol 150, temps des chefs de dépôt 200 : **350** |
| **Coût total sur cinq ans** | **1 000**, soit 200 par an | **1 050**, soit 210 par an |

**La comparaison** (item 3) :
- le prix affiché de l'option B est inférieur de 180 k€, mais son coût total est **supérieur de 50 k€** : ses coûts non mentionnés (450 k€) représentent les trois quarts de son offre, contre 220 k€ pour l'option A. Les smartphones confiés à chaque conducteur se perdent, se cassent, s'oublient, et doivent être remis et repris à chaque arrivée de saisonnier ; les tablettes restent dans l'autocar ;
- chaque option coûte environ 200 k€ par an, soit plus du huitième des dépenses du SI de 2027 (1,5 M€) : c'est une décision de comité de direction ;
- **investissement et fonctionnement** : l'option A demande 500 k€ la première année (tablettes, installation, licence), la moitié de son coût, puis des dépenses de fonctionnement ; l'option B n'est faite que de dépenses de fonctionnement, plus souples, sans immobiliser de capitaux ;
- **au-delà de cinq ans** : les tablettes, d'une durée d'usage estimée à sept ans, restent utilisables (seuls la maintenance, le support et les données continuent) ; le loyer de l'option B continue et les appareils sont rendus ;
- **postes non chiffrés** : la sortie (récupérer les données de l'application de QUENDRALE en fin d'abonnement), le renouvellement des tablettes après sept ans, les interfaces avec le logiciel d'exploitation et la paie si elles ne sont pas comprises.

**Le retour sur investissement** (item 4) rapporte le gain net au coût : ROI = (gains − coûts) / coûts ; le délai de récupération est le temps nécessaire pour que les gains cumulés couvrent le coût (F09 § 3.3). L'argumentaire de QUENDRALE Mobilité ne résiste pas à l'examen :
- **le mauvais coût** : il rapporte son prix (600 k€ sur cinq ans) à 500 k€ de gains annuels, soit un peu plus d'un an ; avec le coût total de l'option B (1 050 k€), il faut un peu plus de deux années de gains annoncés ;
- **des gains qui ne sont pas des économies** : les 10 minutes des conducteurs (300 k€) ne réduisent la paie que si les services sont replanifiés, ce qui n'est pas prévu ; les deux agents (100 k€) ne sont pas remplacés mais affectés au standard du transport à la demande ; les erreurs de paie évitées (60 k€) sont une estimation du fournisseur. Seuls le papier, l'impression et l'archivage (40 k€ par an, 200 k€ sur cinq ans) sont une économie certaine, soit le cinquième du coût total ; même en y ajoutant les erreurs de paie, les économies monétaires (500 k€ sur cinq ans) ne couvrent que la moitié du coût ;
- **une première année incomplète** : six mois de déploiement pendant lesquels le papier et le numérique coexistent ;
- **des gains qui ne départagent pas les options** : ils viennent de la fin du papier, que les deux options procurent ; le retour annoncé ne justifie pas le choix de l'option B ;
- **ce que le calcul oublie** : la valeur des données (heures fiables pour la paie, incidents saisis à la source, données pour la ponctualité), le renfort du standard du transport à la demande, qui refuse une demande sur cinq (objectif 1 d'« ESTRALVE 2032 »). Le projet se justifie par ces gains, plus que par un retour financier en un an.

**La recommandation** (item 5) : **l'option A**, tablettes durcies achetées. Elle a le coût total le plus faible sur cinq ans (1 000 k€ contre 1 050 k€), des coûts cachés plus faibles et plus prévisibles (100 k€ contre 350 k€), un appareil qui reste dans l'autocar (aucune remise ni reprise par les chefs de dépôt), une durée d'usage qui dépasse l'horizon de comparaison, et un support par l'ESN déjà en place. Condition : financer 500 k€ la première année et vérifier que les interfaces avec le logiciel d'exploitation et la paie sont comprises. L'option B se défend si QUENDRALE Mobilité inclut dans son loyer la casse, le vol et le support, et si la souplesse des dépenses de fonctionnement est jugée prioritaire.

**Réponses tolérées**
- Autre classement justifié : support de l'ESN classé parmi les coûts directs (contrat propre au projet), données mobiles parmi les coûts cachés (non mentionnées par l'offre), assistance de la DSI parmi les coûts cachés ; l'essentiel est le total de chaque option et la distinction argumentée.
- Recommandation de l'option B, si elle s'appuie sur la souplesse des dépenses de fonctionnement et sur des conditions qui réduisent ses coûts cachés.
- Proposition d'équiper les téléphones professionnels existants, écartée si le candidat relève qu'ils ne permettent pas d'installer l'application (annexe 2.4).
- Coût ramené par appareil ou par conducteur, si la différence entre 220 tablettes et 250 smartphones est expliquée.
- Mention qu'un ratio simple ne tient pas compte du moment où gains et coûts surviennent.

**Erreurs fréquentes**
- *TCO confondu avec le prix de l'offre* (ET-33) ; coûts cachés oubliés.
- *Retour du fournisseur accepté sans critique, ou gains de temps traités comme des économies de trésorerie* (`JUR-T03` ; F09 § 3.3).
- *Choix fondé sur le seul total, sans investissement, fonctionnement ni durée de vie* (`JUR-A03`).
- *Calcul actualisé, analyse d'écarts ou traitement comptable de l'achat* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TCO, coûts directs, indirects et cachés, dépenses d'investissement et de fonctionnement | définition, postes, horizon | F09 § 2 et 3.1 | notion de cours |
| ROI et délai de récupération | définitions, calcul de tête, limites | F09 § 3.3 | notion de cours |
