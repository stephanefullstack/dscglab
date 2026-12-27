# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 122 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F03 architecture, urbanisation et informatique en nuage (§ 1, règles d'urbanisme et référentiels uniques ; § 5.1, modèles de service et de déploiement ; § 5.2, responsabilité partagée ; § 5.3, réversibilité, portabilité et souveraineté), F07 données et gouvernance (§ 1, vocabulaire : données de référence, entrepôt, lac ; § 6.2, choisir entre entrepôt, lac et référentiel de données maîtres ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.5, souveraineté et portabilité), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, indicateurs ; § 4, qualité d'un extrait ; § 5, choix des graphiques et biais de lecture), F09 performance du SI (§ 2, coûts directs, indirects et cachés ; § 3, TCO, ROI et délai de récupération), F15 RGPD opérationnel (§ 7, transferts hors de l'Union, en principe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, totaux de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le projet de lac de données et l'architecture des données des publics | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 4 |
| 2.2 La chaîne de valeur des données au service de la question du conseil | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation | 4 |
| 2.3 Les captations, l'informatique en nuage et la souveraineté | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique | 2,5 |
| 2.4 Le coût total de possession des deux options de billetterie | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI | 2,5 |
| **Dossier 2 – Organiser, analyser et héberger les données et maîtriser les coûts du SI** |  | **13** |

---

### 2.1 – Le projet de lac de données et l'architecture des données des publics (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », appliquée au choix d'une architecture des données des publics proportionnée aux besoins et aux moyens d'une association. Limites : aucun modèle de données, aucune requête, aucun dimensionnement technique, aucun choix d'éditeur.

**Annexes mobilisées** : annexe 2.1 (note du responsable de la communication : lac « pour tout garder », sans tri ni limite de durée, captations comprises, analyses « ensuite » ; inventaire de sept sources sans identifiant commun ; acheteur seul enregistré, date de naissance renseignée par un acheteur sur trois ; quatre besoins des services ; pôle SI de cinq personnes sans spécialiste des données) ; annexe 2.5 (RGPD, DAMA-DMBOK) ; annexe 1.1 (objectifs 1 et 2 de « Lirandel 2032 », SI et pôle SI).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Entrepôt de données, lac de données et référentiel de données maîtres définis et distingués (finalité, état des données, moment où leur structure est fixée), présentés comme complémentaires | 1 |
| 2 | Projet de lac apprécié au regard de trois besoins de l'annexe 2.1 : pour chacun, ce dont il a besoin et ce que le lac n'apporte pas | 1 |
| 3 | Projet apprécié au regard des moyens et des principes : pôle SI sans spécialiste, risque de « marécage », outil qui ne « trouve » rien seul, « tout garder » contraire à la minimisation et à la conservation limitée | 0,5 |
| 4 | Architecture proportionnée : référentiel unique des publics, alimentation et nettoyage, entrepôt (ou magasin de données) des publics, restitution, avec le rôle de chaque composant et une gouvernance (propriétaire, dictionnaire) | 1 |
| 5 | Deux données à ne pas verser, justifiées (journaux de connexion bruts, montants nominatifs des dons, captations vidéo, commentaires libres nominatifs) | 0,5 |

**Réponse attendue**

**Les architectures orientées données** (item 1) organisent le stockage des données selon l'usage qu'on veut en faire (F07 § 1 et § 6.2) :
- l'**entrepôt de données** est une base orientée sujet, intégrée, historisée et non volatile : les données y arrivent nettoyées et rapprochées, selon une structure fixée à l'avance (des faits mesurés, comme les billets vendus, analysés selon des axes, comme la date, le tarif, la représentation, la personne). Il sert le pilotage : des indicateurs stables, calculés toujours de la même façon ;
- le **lac de données** stocke des données brutes et variées (tables, textes, journaux, images, vidéos), sans structure imposée à l'entrée : la structure est définie au moment de la lecture. Il sert l'exploration de grands volumes hétérogènes ; sans gouvernance (catalogue, propriétaires, règles), il devient un « marécage » de données inexploitables ;
- le **référentiel de données maîtres** (*Master Data Management*, à ne pas confondre avec la gestion des terminaux mobiles) gère dans un lieu unique les données de référence partagées par plusieurs applications, ici la **personne** (spectateur, acheteur, client de la boutique, abonné, donateur) : un identifiant unique, des règles de rapprochement des fiches, un propriétaire, une diffusion aux autres outils.

Ces architectures ne sont pas des substituts : le référentiel fournit l'identifiant commun que l'entrepôt utilise ; un lac peut alimenter un entrepôt. Le DAMA-DMBOK, référentiel de bonnes pratiques et non norme, en fait des domaines distincts de la gestion des données : architecture, données de référence et données maîtres, entrepôts et informatique décisionnelle, métadonnées, qualité (annexe 2.5).

**Le projet de lac au regard de trois besoins** (item 2), parmi :
- **compter les personnes différentes, leur âge et leur fidélité** (billetterie et publics) : le problème n'est pas de stocker, mais de **rapprocher** des fiches sans identifiant commun et de **collecter** une donnée absente (l'âge des spectateurs, la billetterie n'enregistrant que l'acheteur et une date de naissance sur trois). Un lac copierait les doublons tels quels, chaque nuit ; il ne crée ni l'identifiant ni la donnée manquante. Le besoin relève d'un référentiel de données maîtres ;
- **repérer les spectateurs fidèles qui ne sont pas donateurs** (mécénat) : c'est un croisement entre la billetterie et l'outil des donateurs, qui suppose de savoir qu'une fiche d'acheteur et une fiche de donateur désignent la même personne : de nouveau le référentiel. Verser les montants nominatifs des dons dans un lac ouvert à tous lèverait l'accès réservé au service du mécénat ;
- **présenter chaque mois les mêmes indicateurs, calculés de la même façon** (directeur général) : c'est exactement la fonction d'un **entrepôt**, où les définitions sont fixées une fois (dictionnaire) et l'historique conservé ; dans un lac, chaque analyse redéfinit ses calculs, et les chiffres changent d'une présentation à l'autre, ce qu'on cherche à éviter ;
- **segmenter la lettre d'information** (communication) : les centres d'intérêt se déduisent de l'historique d'achats et d'abonnements rattaché à une personne unique, avec son accord pour recevoir la lettre : référentiel et entrepôt, pas un stockage brut.

Ces besoins portent sur des données **structurées et peu volumineuses** (quelques dizaines de milliers de fiches) qu'il faut rapprocher et fiabiliser ; les seuls gros volumes (journaux du site, vidéos) ne répondent à aucun des besoins exprimés.

**Le projet au regard des moyens et des principes** (item 3) :
- le pôle SI compte cinq personnes, sans spécialiste des données, et son temps va au fonctionnement courant ; M. TERNAVAUX dit lui-même que personne ne saurait exploiter un lac de données brutes : sans catalogue, sans propriétaire ni règles, le lac deviendrait un marécage coûteux ;
- « un outil d'analyse trouvera seul ce qui fait venir les jeunes » : un outil ne remplace ni les questions, ni la qualité des données, ni les compétences ; l'informatique décisionnelle est une démarche, pas un outil (ET-05) ;
- « tout garder, sans limite de durée » se heurte aux principes du RGPD rappelés à l'annexe 2.5 (finalités déterminées, données limitées au nécessaire, conservation limitée) et multiplie les copies de données personnelles, donc les risques ; les données de la plateforme vidéo ne sont d'ailleurs pas exportables au-delà de la liste des abonnés ;
- y verser les captations ferait croître le stockage de plusieurs dizaines de téraoctets par an pour des données qui ne servent pas à connaître les publics.

**Une architecture proportionnée** (item 4), décrite par composant et par rôle :

| Composant | Rôle pour le Festival |
|---|---|
| **Référentiel unique des publics** (données maîtres) | une fiche par personne et un identifiant unique, rapprochant les fiches de la billetterie, de la boutique, de la liste des abonnés de la plateforme, de l'outil des donateurs et de la lettre d'information ; règles de rapprochement (nom, adresse postale, adresses de messagerie) avec validation des cas douteux ; renvoi de l'identifiant aux outils |
| **Alimentation et nettoyage** | extractions planifiées depuis les outils existants (chaque nuit ou chaque semaine), contrôles et dédoublonnage, journal des rejets ; collecte nouvelle de l'année de naissance du bénéficiaire du tarif jeune |
| **Entrepôt (ou magasin de données) des publics** | historique des billets, tarifs, représentations, achats de la boutique, abonnements et dons sous forme agrégée, rattachés à l'identifiant ; indicateurs définis une fois dans un dictionnaire (part des jeunes, renouvellement, primo-acheteurs, dons) |
| **Restitution** | tableau de bord mensuel du conseil d'administration, analyses ponctuelles (tarif jeunes), listes ciblées pour la lettre et le mécénat, dans le respect des accords donnés |
| **Gouvernance** | propriétaire des données des publics : la responsable de la billetterie et des publics ; un intendant des données (au pôle SI ou au service des publics) qui tient le dictionnaire et suit la qualité (taux de doublons) ; domaines prioritaires du DAMA-DMBOK : données de référence, qualité, entrepôts et informatique décisionnelle, métadonnées |

Le lac est écarté à ce stade ; une zone de stockage de données brutes pourra se discuter plus tard si un besoin d'exploration apparaît (par exemple les commentaires des questionnaires), avec un catalogue et des durées de conservation.

**Deux données à ne pas verser** (item 5), parmi :
- les **journaux de connexion bruts du site** : aucun besoin exprimé, des identifiants techniques rattachables à des personnes, 20 Go par an conservés depuis 2019 sans usage ; il faut plutôt en fixer la durée de conservation et les purger (minimisation, conservation limitée) ;
- les **montants nominatifs des dons** : ils restent dans l'outil des donateurs, à l'accès réservé ; l'entrepôt ne reçoit qu'une indication (donateur ou non) ou des totaux ;
- les **captations vidéo** : ce ne sont pas des données sur les publics ; leur conservation relève de l'archivage (question 2.3) ;
- les **commentaires libres nominatifs des questionnaires** : seules les notes, ou des commentaires dont les noms ont été retirés, sont utiles à l'analyse.

**Réponses tolérées**
- Architecture qui combine un petit lac (zone brute) et l'entrepôt, si le lac est gouverné, limité à des sources utiles et ne reçoit pas les données écartées ; mention d'une architecture qui réunit lac et entrepôt (*lakehouse*), si elle est jugée disproportionnée pour le Festival.
- Entrepôt fourni en service par un prestataire plutôt qu'hébergé par l'ESN, sans nommer de produit.
- Toute autre donnée écartée, si le refus est justifié par l'absence de besoin, la minimisation ou la confidentialité.
- Schéma de l'architecture à la place du tableau, s'il est légendé et commenté.

**Erreurs fréquentes**
- *Entrepôt et lac confondus, ou lac présenté comme un « entrepôt moderne » qui le remplace* (ET-24).
- *Sigle MDM non développé, ou confondu avec la gestion des terminaux mobiles* (ET-13).
- *Informatique décisionnelle réduite à un outil qui « trouverait seul »* (ET-05 ; `JUR-D02`).
- *Définitions récitées sans application aux besoins et aux moyens du Festival* (`JUR-T01`) ; modèle de données ou requêtes — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt, lac, référentiel de données maîtres | définitions, comparaison, complémentarité | F07 § 1 et § 6.2 ; F03 § 1 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision 2024 | référentiel, onze domaines dont architecture, données maîtres, entrepôts, métadonnées, qualité | `dama_dmbok2` / F07 § 8.2 | en vigueur [V] |
| RGPD | finalités, minimisation, conservation limitée, en principe | `rgpd` / F15 | en vigueur [V] |

---

### 2.2 – La chaîne de valeur des données au service de la question du conseil (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ». Limites : « le développement d'algorithmes de machine learning n'est pas attendu » ; l'usage des outils ne dispense pas d'une lecture critique des corrélations et des biais ; l'interprétation est reliée à la stratégie. Aucun calcul statistique.

**Annexes mobilisées** : annexe 2.2 (tarif élèves et étudiants jusqu'en 2026, tarif « moins de 28 ans » depuis 2027 ; âge déclaré et contrôlé mais non enregistré, acheteur seul enregistré ; conventions scolaires ; concerts de musiques de films en 2028 ; tableau 2026-2028 : parts des billets jeunes, des achats en groupe, des achats par des adultes, des primo-acheteurs, taux de retour ; graphique décrit ; décision de juin 2029) ; annexe 2.1 (fiches en double, date de naissance renseignée par un acheteur sur trois) ; annexe 1.1 (objectif 1 de « Lirandel 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de valeur des données définie (de la question à la décision) ; trois questions précises qui traduisent celle du conseil (personnes et non billets, renouvellement, part du tarif dans la hausse) | 0,5 |
| 2 | Données à mobiliser, dont celles qui manquent (âge du bénéficiaire, âge des spectateurs par une enquête annuelle), et nettoyage : doublons d'acheteurs, rupture de définition de 2026, groupes séparés des individuels, billets achetés par des adultes, dates de naissance manquantes | 1 |
| 3 | Analyses descriptives et exploratoires appliquées au tableau ; corrélation distinguée de la causalité (conventions scolaires, concerts de musiques de films, deux années seulement) ; conclusion prudente | 0,5 |
| 4 | Trois défauts du graphique, chacun expliqué (axe tronqué, billets présentés comme des spectateurs, rupture de définition, titre causal, contexte absent) | 1 |
| 5 | Deux visualisations adaptées et justifiées ; restitution au conseil (message, limites, proposition avant juin 2029) | 0,5 |
| 6 | Indicateur principal complet : formule, source, fréquence, cible, axe | 0,5 |

**Réponse attendue**

**La chaîne de valeur des données** (item 1) mène de la question posée à la décision : formuler les questions, collecter les données, les nettoyer et les préparer, les stocker, les analyser, les restituer (visualisations, note), puis décider et suivre (F08 § 1). Chaque maillon ajoute de la valeur ou en perd : des données mal préparées donnent une réponse fausse, même avec un bel outil. La question du conseil se traduit en trois questions précises :
- la **part des moins de 28 ans parmi les spectateurs**, comptés en personnes et non en billets, a-t-elle augmenté depuis la création du tarif en 2027 ?
- les jeunes venus grâce au tarif sont-ils **nouveaux**, et **reviennent-ils** l'année suivante ? (« rajeunir » suppose un renouvellement durable) ;
- quelle part de la hausse revient au **tarif**, et quelle part à d'autres causes : achats en groupe des établissements scolaires et des conservatoires, concerts de musiques de films de 2028 ?

**Les données et le nettoyage** (item 2) :
- **données** : billets par tarif, représentation, type de spectacle et canal (groupe ou individuel) ; acheteurs et leur historique (premier achat, retour) ; liste des conventions scolaires ; programme ; et une donnée **à créer** : l'année de naissance du bénéficiaire du tarif jeune, déjà déclarée et contrôlée à l'entrée mais non enregistrée (minimisation : l'année ou la tranche d'âge suffit). Pour compter les spectateurs, et non les acheteurs, une **enquête annuelle** auprès d'un échantillon de spectateurs, à l'entrée de représentations de chaque type (opéra, concert symphonique, auditorium), donne la part des moins de 28 ans dans le public ; sa représentativité (choix des représentations, taux de réponse) est à discuter ;
- **dédoublonner les acheteurs** : une personne qui achète sous plusieurs adresses compte pour plusieurs acheteurs, ce qui gonfle la part des primo-acheteurs et réduit le taux de retour (annexes 2.1 et 2.2) ;
- **traiter la rupture de définition** : 2026 mesure un tarif réservé aux élèves et aux étudiants de moins de 26 ans, 2027 et 2028 un tarif ouvert à tous les moins de 28 ans ; on compare 2027 et 2028 entre eux, ou l'on reconstitue une mesure comparable ;
- **séparer les groupes** (30 % à 40 % des billets jeunes) des achats individuels, car ils relèvent des conventions et non du tarif ;
- **traiter les billets achetés par des adultes** (25 % puis 30 %) : le bénéficiaire est jeune, mais l'acheteur enregistré ne l'est pas ; cette part repose elle-même sur l'âge déclaré par l'acheteur et sur des fiches en double, elle est donc incertaine ; et les **dates de naissance manquantes** (un acheteur sur trois seulement) : un âge moyen calculé sur ce tiers ne représente pas le public.

**Les analyses** (item 3) sont descriptives et exploratoires, sans calcul statistique (F08 § 2) :
- la part des billets jeunes passe de 10 % à 12 % entre 2027 et 2028, mais la part des achats en groupe passe de 35 % à 40 % : la part des billets jeunes achetés individuellement progresse beaucoup moins (de l'ordre de 6 à 7 % des billets) ; une partie de la hausse vient des conventions et des deux concerts de musiques de films, à isoler par type de spectacle ;
- le tarif **attire** des nouveaux venus (55 % à 60 % de primo-acheteurs, contre 25 % pour l'ensemble des acheteurs) mais **retient peu** : 20 % des acheteurs individuels de billets jeunes de 2027 sont revenus en 2028, contre 45 % de l'ensemble ;
- **corrélation n'est pas causalité** : le tarif, les conventions et la programmation de 2028 sont arrivés en même temps ; deux années ne suffisent pas à établir une tendance ; on ne peut attribuer la hausse au tarif qu'en comparant des représentations et des publics comparables, et en suivant les mêmes personnes d'une année à l'autre ;
- **conclusion prudente** : le nombre de billets vendus à des jeunes a augmenté ; le rajeunissement du public, compté en personnes, n'est pas démontré, faute de connaître l'âge des spectateurs ; la fidélisation des jeunes reste faible.

**Trois défauts du graphique** (item 4), parmi :
- **axe vertical tronqué** à 5 % : la part double (6 % à 12 %), mais la barre de 2028 paraît sept fois plus haute que celle de 2026 ; l'axe doit partir de zéro pour des barres ;
- **billets présentés comme des spectateurs** : la légende parle de « jeunes spectateurs », alors que la billetterie compte des billets, achetés par un acheteur qui n'est pas toujours le spectateur ; une même personne peut acheter plusieurs billets ;
- **rupture de définition masquée** : la barre de 2026 mesure un autre tarif, réservé aux élèves et aux étudiants de moins de 26 ans ; la comparaison avec 2027 et 2028 n'est pas homogène ;
- **titre causal** : « le tarif jeunes a doublé » attribue toute la hausse au tarif, sans tenir compte des groupes scolaires et des concerts de musiques de films ;
- **contexte absent** : ni le nombre total de billets, ni la part des groupes, ni les billets achetés par des adultes ne figurent.

**Deux visualisations adaptées** (item 5), parmi :
- des **barres empilées** pour 2026, 2027 et 2028, axe partant de zéro, décomposant la part des billets jeunes en achats en groupe et achats individuels, avec une note marquant le changement de tarif entre 2026 et 2027 : elles montrent d'où vient la hausse ;
- des **barres groupées** comparant, pour les jeunes et pour l'ensemble des acheteurs, la part des primo-acheteurs et le taux de retour l'année suivante : elles montrent que le tarif recrute mais fidélise peu ;
- à partir de 2029, une **courbe** de la part des moins de 28 ans parmi les spectateurs, mesurée par l'enquête annuelle, avec la cible, pour suivre l'indicateur dans le temps.

**La restitution** au conseil d'administration : une note courte, construite autour d'un message (« le tarif a fait venir de nouveaux jeunes, mais ils reviennent peu ; l'effet sur l'âge du public n'est pas encore mesurable »), avec les deux visualisations, les limites des données dites clairement, et une proposition pour la décision de juin 2029 : maintenir le tarif pour le festival 2029 en enregistrant l'âge du bénéficiaire et en suivant les mêmes personnes, puis décider sur des données fiables ; agir aussi sur la fidélisation des jeunes (objectif 1 de « Lirandel 2032 »).

**L'indicateur principal** (item 6) :

| Champ | Contenu |
|---|---|
| Nom | part des moins de 28 ans parmi les spectateurs |
| Formule | spectateurs de moins de 28 ans / ensemble des spectateurs interrogés × 100, hors groupes scolaires et conservatoires (suivis à part) |
| Source | enquête annuelle auprès d'un échantillon de spectateurs, à l'entrée de représentations de chaque type (opéra, concert symphonique, auditorium), complétée par les billets individuels au tarif « moins de 28 ans » de la billetterie |
| Fréquence | annuelle pour le conseil, après le festival ; suivi mensuel des ventes pendant la saison |
| Cible | fixée par le conseil après la première mesure de 2029, par exemple un point de plus chaque année jusqu'en 2032, avec au moins 30 % de ces jeunes revenus l'année suivante |
| Axe | client (BSC) |

**Réponses tolérées**
- Indicateur principal fondé sur le taux de retour des jeunes l'année suivante, s'il porte ses cinq champs et s'il est relié à « rajeunir » le public.
- Autres visualisations pertinentes (courbe, barres séparées par type de spectacle), si le choix est justifié par le message à porter.
- Lecture de tête des billets jeunes individuels (environ 4 %, 6,5 % et 7 % des billets), ou simple constat qualitatif que les groupes expliquent une part croissante de la hausse.
- Indicateur en personnes distinctes, si le candidat prévoit expressément une donnée à créer (billet nominatif avec l'année de naissance de chaque spectateur, rapproché par le référentiel des publics) et en discute la charge aux guichets et la minimisation.

**Erreurs fréquentes**
- *Conclure que le tarif a rajeuni le public parce que la part des billets jeunes a doublé* : corrélation prise pour une causalité (ET-26).
- *Chaîne réduite à l'outil de visualisation, sans nettoyage ni restitution* (ET-05 ; `JUR-D01`).
- *Comparer 2026 à 2028 sans signaler le changement de tarif, ou extrapoler deux années* (`JUR-D06`).
- *Indicateur sans formule, source, fréquence, cible ou axe* (ET-18) ; calcul statistique — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle | collecte, nettoyage, stockage, analyse, restitution, décision | F08 § 1 | notion de cours |
| Méthodes d'analyse | descriptive, exploratoire | F08 § 2 | notion de cours |
| Qualité d'un extrait | doublons, valeurs manquantes, ruptures de définition | F08 § 4 ; F07 § 8.3 | notion de cours |
| Visualisation et biais | axe tronqué, choix du graphique, corrélation et causalité | F08 § 5 | notion de cours |
| Indicateur à cinq champs | formule, source, fréquence, cible, axe | F08 § 3 | notion de cours |

---

### 2.3 – Les captations, l'informatique en nuage et la souveraineté (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ». Limites : « L'expertise technique des infrastructures (serveurs, réseaux) n'est pas attendue. » Aucune analyse juridique ; l'impact environnemental des captations n'est pas traité dans ce dossier.

**Annexes mobilisées** : annexe 2.3 (vingt spectacles filmés par an, environ 4 To chacun, 80 To par an ; 150 To sur des disques sans copie, deux disques illisibles ; 400 To chez un hébergeur établi en France ; plateforme fournie par une société établie hors de l'Union, centres de données inconnus, 3 000 personnes simultanées, 9 000 abonnés dans une quarantaine de pays, conditions modifiables, commission portée de 15 % à 20 %, données de visionnage réutilisables, export limité à la liste des abonnés ; offre d'une société européenne) ; annexe 2.5 (RGPD, SecNumCloud, Data Act) ; annexe 1.1 (diffusion numérique, objectif 2 de « Lirandel 2032 », pôle SI).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Enjeux de volume (Big Data) appliqués : 550 To en 2028, environ 80 To de plus par an, vidéos non structurées, direct, valeur patrimoniale et économique, archives sans copie | 0,5 |
| 2 | Informatique en nuage et centres de données : trois modes de stockage et de service distingués (disques sur place, stockage loué, plateforme fournie en service), apports et limites, responsabilité partagée | 0,5 |
| 3 | Souveraineté numérique définie et appliquée : fournisseur établi hors de l'Union, centres de données inconnus, conditions modifiables, données des abonnés, export limité ; repères de l'annexe 2.5 en principe | 0,5 |
| 4 | Trois critères de décision précis, justifiés par le cas (réversibilité, localisation et droit applicable, capacité du direct, conservation des archives, stabilité des conditions) | 1 |

**Réponse attendue**

**Les enjeux de volume** (item 1) : le Big Data se caractérise par le volume, la vitesse, la variété, auxquels on ajoute la véracité et la valeur (F07 § 0). Les captations en présentent plusieurs traits :
- **volume** : environ 550 To à la fin de 2028 (150 To sur disques et 400 To chez l'hébergeur), et environ 80 To de plus chaque année (vingt spectacles de 4 To) : de l'ordre de 950 To en 2033 si rien ne change ;
- **variété** : vidéos (données non structurées), données des abonnés, historiques de visionnage, paiements ;
- **vitesse** : le direct, jusqu'à 3 000 personnes en même temps ;
- **valeur** : un patrimoine artistique (rediffusions, expositions) et une ressource (diffusion numérique, objectif 2 de « Lirandel 2032 ») ;
- **véracité et intégrité** : deux disques de 2016 déjà illisibles, aucune copie de sauvegarde des archives de 2015 à 2023 : une partie du patrimoine peut être perdue à tout moment.

Le volume impose une politique de conservation : ce qu'on garde (versions montées, sélection de prises brutes), combien de copies, où, combien de temps.

**L'informatique en nuage et les centres de données** (item 2) : trois modes coexistent (F03 § 5.1) :
- des **disques sur place** (dans la réserve de l'auditorium) : aucune infrastructure louée, mais aucune copie, aucun contrôle, un risque de perte totale ;
- un **stockage loué** chez un hébergeur, dans son centre de données en France : capacité extensible, mais coût qui croît avec le volume, contrat annuel ;
- une **plateforme fournie en service** (SaaS) : le fournisseur exploite tout (diffusion, abonnés, paiements), ce qui convient à un pôle SI de cinq personnes et absorbe les pics du direct ; mais le Festival dépend d'un seul fournisseur et ignore où sont ses données.

Même en service, la **responsabilité est partagée** : le Festival reste responsable de ses vidéos, des données de ses abonnés et de l'usage qui en est fait, y compris quand il les confie à un prestataire (F03 § 5.2 ; RGPD, annexe 2.5, en principe).

**La souveraineté numérique** (item 3) est la capacité à garder la maîtrise de ses données : savoir où elles sont, quel droit s'applique à ceux qui les hébergent, qui peut y accéder et les utiliser, et pouvoir les récupérer ou changer de prestataire (F07 § 8.5). Elle ne se réduit pas à la localisation (ET-37). Pour le Festival :
- le fournisseur de la plateforme est établi hors de l'Union et les centres de données sont inconnus : le droit qui s'applique au fournisseur peut ne pas être celui de l'Union ; les données des 9 000 abonnés, dont beaucoup résident hors de France, sont des données personnelles dont le transfert hors de l'Union est encadré (annexe 2.5, en principe) ;
- le fournisseur fixe seul les règles : commission portée de 15 % à 20 %, réutilisation annoncée des données de visionnage ;
- l'export se limite à la liste des abonnés : sans abonnements ni historiques, changer de plateforme reviendrait à perdre la relation avec les abonnés (dépendance) ;
- repères (annexe 2.5) : une offre **qualifiée SecNumCloud** par l'ANSSI est protégée contre l'application de lois extra-européennes ; ce niveau n'est pas indispensable pour des captations et des abonnés, mais ses critères éclairent le choix ; le **Data Act** facilite le changement de fournisseur de services en nuage et la récupération des données par le client (en principe, sans analyse juridique).

**Trois critères de décision** (item 4), parmi :
- **réversibilité et portabilité** : pouvoir récupérer à tout moment, sans frais et dans des formats ouverts, les vidéos, les abonnés, leurs abonnements et leurs historiques ; c'est le critère qui manque aujourd'hui et qui conditionne tout changement futur ;
- **localisation et droit applicable** : centres de données connus et situés dans l'Union, prestataire soumis au droit de l'Union, engagement de ne pas réutiliser les données des abonnés pour ses propres besoins ;
- **capacité et continuité de la diffusion** : tenir un direct à 3 000 personnes simultanées, avec un engagement de disponibilité pendant le festival ; la société européenne n'a jamais dépassé 2 000 personnes : un essai sur des diffusions en différé, puis sur un direct de l'auditorium, s'impose avant de lui confier le festival ;
- **conservation des archives** : au moins deux copies dans des lieux distincts, contrôle régulier de leur lisibilité, contrat de stockage pluriannuel ; mettre d'abord à l'abri les 150 To sans copie, quelle que soit la décision sur la plateforme ;
- **stabilité des conditions et du coût** : conditions négociées et non modifiables unilatéralement, commission et prix du stockage encadrés sur plusieurs années.

**Réponses tolérées**
- Proposition de séparer les décisions : archives confiées à l'hébergeur établi en France (avec une seconde copie), plateforme gardée sous conditions ou changée après essai.
- Critère de coût total (commission, stockage), s'il est relié à la dépendance et à la croissance des volumes.
- Mention des modèles IaaS, PaaS et SaaS au-delà du cas, si le stockage loué est correctement situé.

**Erreurs fréquentes**
- *Souveraineté réduite à la localisation des serveurs* (ET-37).
- *« En SaaS, la responsabilité est celle du fournisseur »* (ET-30 ; `JUR-G11`).
- *SecNumCloud présenté comme une norme, un produit ou une obligation du Festival* (ET-01 ; `JUR-S06`).
- *Analyse juridique du transfert, des droits des artistes filmés ou de l'impact environnemental* — non demandée (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Big Data | volume, vitesse, variété, véracité, valeur | F07 § 0 | notion de cours |
| Informatique en nuage | modèles de service, responsabilité partagée, réversibilité | F03 § 5 | notion de cours |
| Souveraineté et portabilité | localisation, droit applicable, dépendance, récupération des données | F07 § 8.5 ; F03 § 5.3 | notion de cours |
| RGPD | responsabilité envers les prestataires, transferts hors de l'Union encadrés, en principe | `rgpd` / F15 § 7 | en vigueur [V] |
| SecNumCloud 3.2 | qualification d'une offre, protection contre les lois extra-européennes | `secnumcloud_3_2` / F03 § 5.3 | en vigueur [S] |
| Data Act | changement de fournisseur de services en nuage, en principe | `data_act` / F07 § 8.5 | en vigueur [V] |

---

### 2.4 – Le coût total de possession des deux options de billetterie (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », appliquée à la comparaison de deux options de billetterie : coûts sur cinq ans additionnés de tête, coûts directs, indirects et cachés distingués, retour annoncé apprécié. Limites : aucun calcul actualisé, aucune analyse d'écarts, aucune règle comptable ; ce n'est pas le coût complet d'un produit au sens du contrôle de gestion.

**Annexes mobilisées** : annexe 2.4 (option A : commission de 1 € par billet, frais de paiement, modules ; option B : licence, mise en place, maintenance, hébergement par l'ESN, formation ; argumentaire de KALVIRE Logiciels ; remarques de la comptable : frais de paiement, temps du pôle SI, évolutions hors contrat, reprise des données, double fonctionnement, renfort de l'ouverture des ventes, sensibilité au nombre de billets ; position du directeur général) ; annexe 1.1 (120 000 billets, dépenses du SI d'environ 1,4 M€, pôle SI de cinq personnes).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | TCO défini (tous les coûts sur la durée, y compris ceux que personne ne facture, sans actualisation) et opposé au prix des offres (750 et 580 k€) | 0,5 |
| 2 | Coûts directs, indirects et cachés distingués pour les deux options, avec les montants : A 825 k€ (750, 50, 25) ; B 950 k€ (680, 150, 120) | 1 |
| 3 | ROI et délai de récupération définis ; retour « en moins de deux ans » apprécié : coûts récurrents de l'option B oubliés, frais de paiement omis, coûts de départ réels de 300 k€ pour 35 k€ d'économies par an | 0,5 |
| 4 | Option recommandée et justifiée, avec ses conditions (négociation de la commission, sensibilité au nombre de billets, au-delà de cinq ans, risque de la bascule) | 0,5 |

**Réponse attendue**

**Le coût total de possession (TCO)** (item 1) est la somme de tous les coûts d'un logiciel ou d'un service sur sa durée d'utilisation : acquisition ou abonnement, mise en place, exploitation, maintenance, support, formation, évolutions, reprise des données et sortie, y compris les coûts que personne ne facture, comme le temps des équipes internes (F09 § 3.1). Il ne s'actualise pas ; il se compare entre options sur un même horizon, ici cinq ans. Les offres ne donnent que leur prix (750 k€ pour SCÉNALYS, 580 k€ pour KALVIRE Logiciels) : ce n'est pas ce que chaque option coûtera au Festival.

**Les trois catégories de coûts** (item 2), sur cinq ans, en milliers d'euros :

| Catégorie | Option A : renouveler SCÉNALYS | Option B : licence de KALVIRE Logiciels |
|---|---|---|
| **Coûts directs**, facturés pour la seule billetterie | commission 1 € × 120 000 × 5 = 600, frais de paiement 20 × 5 = 100, modules 10 × 5 = 50 : **750** | licence 150, mise en place 60, maintenance 30 × 5 = 150, hébergement et exploitation par l'ESN 40 × 5 = 200, formation 20, frais de paiement 20 × 5 = 100 : **680** |
| **Coûts indirects**, ressources partagées dont une part revient à la billetterie | temps du pôle SI 10 × 5 : **50** | temps du pôle SI 30 × 5 : **150** |
| **Coûts cachés**, absents des offres | évolutions hors contrat 5 × 5 : **25** | reprise des données 40, double fonctionnement 30, renfort de l'ouverture des ventes 10 × 5 = 50 : **120** |
| **Coût total sur cinq ans** | **825**, soit 165 par an | **950**, soit 190 par an |

Lecture : l'offre de KALVIRE Logiciels affiche 170 k€ de moins, mais l'option B coûte **125 k€ de plus** sur cinq ans. Elle omet les frais de paiement, qui restent dus (100), et reporte sur le Festival du temps du pôle SI (150, déjà très pris) et des coûts de bascule et de pointe (120). L'option A coûte environ 165 k€ par an, soit environ 12 % des dépenses du SI de 2028 (1,4 M€) : la décision relève du directeur général et du conseil.

**Le retour sur investissement** (item 3) rapporte le gain net au coût : ROI = (gains − coûts) / coûts ; le délai de récupération est le temps nécessaire pour que les économies cumulées couvrent les coûts de départ (F09 § 3.3). L'argumentaire de KALVIRE Logiciels ne résiste pas à l'examen :
- **il compte toute la commission comme une économie** (120 k€ par an), alors que l'option B crée ses propres coûts récurrents : maintenance 30, hébergement 40, frais de paiement 20, temps du pôle SI 30, renfort 10, soit 130 k€ par an, contre 165 k€ par an pour l'option A : l'économie réelle est de **35 k€ par an** ;
- **il sous-estime les coûts de départ** : 210 k€ annoncés, mais 300 k€ avec la formation (20), la reprise des données (40) et le double fonctionnement (30) ;
- en cinq ans, les économies (35 × 5 = 175 k€) ne couvrent pas les coûts de départ (300 k€) : le délai de récupération dépasse l'horizon de comparaison (plus de huit ans), au lieu de « moins de deux ans » ;
- **les risques ne sont pas chiffrés** : une bascule de billetterie à préparer en dehors de la période d'ouverture des ventes, la tenue de la charge de la mi-janvier par les serveurs de l'ESN, que SCÉNALYS absorbe aujourd'hui sur son infrastructure.

**La recommandation** (item 4) : **l'option A**, renouveler SCÉNALYS, sur l'horizon de cinq ans, parce qu'elle coûte 125 k€ de moins, sans coût de départ ni bascule, et qu'elle laisse la charge de l'ouverture des ventes à l'éditeur. Conditions :
- **négocier la commission**, que le conseil juge élevée, en s'appuyant sur l'offre de KALVIRE Logiciels : un tarif dégressif au-delà de 120 000 billets, des modules inclus ;
- **suivre le nombre de billets** : chaque tranche de 10 000 billets de plus par an coûte 10 k€ de commission par an dans l'option A ; l'écart de 125 k€ (25 k€ par an) disparaîtrait avec environ 25 000 billets de plus par an en moyenne, si « Lirandel 2032 » fait fortement croître les ventes ;
- **préparer la réversibilité** : export complet des acheteurs, de leur historique et des abonnements, pour garder la possibilité de changer en 2035 ; au-delà de cinq ans, l'option B, dont la licence est payée, économiserait environ 35 k€ par an.

**Réponses tolérées**
- Autre classement justifié : hébergement par l'ESN parmi les coûts indirects (ESN partagée), frais de paiement de l'option B parmi les coûts cachés (omis par l'offre), renfort de l'ouverture des ventes parmi les coûts indirects ; l'essentiel est le total de chaque option et la distinction argumentée.
- Recommandation de l'option B, si elle s'appuie sur une hypothèse explicite de forte croissance des billets ou sur un horizon plus long, et sur des conditions qui réduisent ses coûts cachés.
- Délai de récupération exprimé de façon approchée (« au-delà de cinq ans »), sans calcul exact.
- Mention qu'un ratio simple ne tient pas compte du moment où les coûts et les économies surviennent.

**Erreurs fréquentes**
- *TCO confondu avec le prix des offres* (ET-33) ; coûts cachés ou temps interne oubliés.
- *Retour annoncé par le vendeur accepté sans critique, ou commission comptée comme une économie nette* (`JUR-T03` ; F09 § 3.3).
- *Choix fondé sur le seul total, sans sensibilité au nombre de billets, sans horizon ni risque de bascule* (`JUR-A03`).
- *Calcul actualisé, analyse d'écarts ou traitement comptable de la licence* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TCO, coûts directs, indirects et cachés | définition, postes, horizon | F09 § 2 et § 3.1 | notion de cours |
| ROI et délai de récupération | définitions, calcul de tête, limites | F09 § 3.3 | notion de cours |
