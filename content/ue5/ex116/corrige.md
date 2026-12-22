# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 116 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire ; § 2 à 4, modèle conceptuel, cardinalités, règles de passage ; § 6, entrepôt, lac et référentiel de données maîtres ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie ; § 8.6, valeur des données et approche critique de la monétisation), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 4, qualité d'un extrait et nettoyage ; § 5, choix et critique d'un graphique, biais, corrélation et causalité), F09 performance du SI (§ 4.2, indicateurs à cinq champs ; § 4.3, revue et amélioration continue), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre des traitements ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle de données exécuté, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des données de la location | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 Une architecture orientée données pour les clients et la télématique | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 1,5 |
| 2.3 La chaîne de traitement et la lecture du taux d'utilisation du parc | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.4 La gouvernance des données télématiques | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2 |
| 2.5 La revue du reporting mensuel des agences | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2 |
| **Dossier 2 – Modéliser, analyser et gouverner les données et revoir le pilotage** |  | **12** |

Répartition indicative : connaissances (modèle conceptuel, cardinalités, règles de passage, modèle relationnel ; entrepôt, lac et référentiel de données maîtres ; chaîne de traitement et nettoyage ; biais de lecture d'un graphique, corrélation et causalité ; gouvernance des données, propriétaire et intendant, cycle de vie ; roue de Deming, indicateur à cinq champs) environ 3 points (la moitié des items 2.1-1, 2.1-2, 2.1-4, 2.2-1, 2.3-1, 2.4-1 et 2.5-2, le tiers des items 2.3-3 et 2.3-4) ; analyse des annexes et recommandations environ 9 points, soit 75 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Le modèle des données de la location (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle relationnel faits à la main à partir de six règles de gestion écrites (cinq entités, quatre associations hiérarchiques, une association plusieurs à plusieurs porteuse de cinq données). Limites : aucune requête ; modèle physique seulement nommé ; aucune normalisation au-delà de la troisième forme normale ; ni réseau, ni famille, ni constructeur, ni secteur en entités ; le choix du futur logiciel commun et son cahier des charges ne sont pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (trois logiciels qui numérotent chacun agences, clients, matériels et contrats ; règles de gestion RG1 à RG6 ; consignes) ; annexe 1.1 (trois réseaux, 150 000 matériels, 70 000 clients, 290 agences, objectif 1 de « ROVANDIS 2031 » : un service unique quel que soit le réseau).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Cinq entités avec leur identifiant et des attributs élémentaires tirés de RG1 à RG6, sans attribut calculé ; réseau, famille, constructeur et secteur en attributs | 0,5 |
| 2 | Quatre associations hiérarchiques (appartenir, rattacher, conclure, établir) avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles et le 1,n de l'agence pour les matériels | 0,5 |
| 3 | Association porter sur (contrat 1,n, matériel 0,n) porteuse des dates de départ et de retour, des heures relevées et du prix convenu ; place du prix convenu justifiée (il dépend du couple contrat – matériel, le prix de base reste dans le modèle) | 0,5 |
| 4 | Règles de passage énoncées ; modèle relationnel de six tables : clés primaires, clés étrangères (#), table Location à clé composée portant les cinq attributs de l'association | 1 |

**Réponse attendue**

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour l'association porter sur) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique et de tout logiciel (F07 § 1 et 2). C'est le bon niveau pour faire valider par les trois réseaux un modèle commun, avant tout choix de logiciel. Les identifiants sont soulignés.

Entités et attributs :
- **Agence** (<u>code_agence</u>, nom_agence, reseau, commune) (RG1) ;
- **Modèle** (<u>code_modele</u>, designation, famille, constructeur, prix_jour_base) (RG2) ;
- **Matériel** (<u>num_parc</u>, num_serie, annee_mise_service, equipe_boitier) (RG3) ;
- **Client** (<u>num_client</u>, raison_sociale, siren, adresse_facturation, secteur) (RG4) ;
- **Contrat** (<u>num_contrat</u>, date_contrat, adresse_chantier) (RG5).

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| appartenir | Matériel **1,1** — Modèle **0,n** | un matériel appartient à un seul modèle ; un modèle peut figurer au catalogue avant l'arrivée de son premier matériel (RG2, RG3) |
| rattacher | Matériel **1,1** — Agence **1,n** | un matériel est rattaché à une seule agence, celle qui en a la charge ; une agence a la charge d'au moins un matériel (RG3) |
| conclure | Contrat **1,1** — Client **0,n** | un contrat est conclu par un seul client ; un client qui vient d'ouvrir son compte n'en a conclu aucun (RG4, RG5) |
| établir | Contrat **1,1** — Agence **0,n** | un contrat est établi auprès d'une seule agence ; une agence qui vient d'ouvrir peut n'en avoir établi aucun (RG5) |
| porter sur (date_depart, date_retour, heures_depart, heures_retour, prix_jour_convenu) | Contrat **1,n** — Matériel **0,n** | un contrat porte sur au moins un matériel ; un matériel figure dans plusieurs contrats successifs, ou dans aucun s'il vient d'entrer dans le parc (RG6) |

Trois choix font la qualité du modèle :
- **les données de chaque matériel loué sont portées par l'association** porter sur : les dates de départ et de retour et les heures relevées n'existent que pour un couple (contrat, matériel). Placées dans le contrat, elles ne pourraient pas différer d'un matériel à l'autre d'un même contrat ; placées dans le matériel, elles seraient écrasées à chaque nouvelle location ;
- **le prix convenu par jour est un attribut de l'association**, car il se négocie pour un matériel dans un contrat (un grand compte comme le groupe TRAVESSOL obtient un prix propre) ; le **prix de base reste un attribut du modèle**, car il vaut pour tous les matériels du modèle (RG2). Le placer dans le matériel le répéterait sur chaque matériel du même modèle ;
- **aucune donnée calculée n'est stockée** : la durée d'une location (date de retour moins date de départ), les heures de fonctionnement d'une location (heures au retour moins heures au départ) et les montants facturés se déduisent des données enregistrées (consigne de l'annexe 2.1).

**Le modèle relationnel** (1 pt) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1, l'identifiant de l'entité de l'autre côté migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est obligatoire si la cardinalité est 1,1 : #code_modele et #code_agence dans Matériel, #num_client et #code_agence dans Contrat ;
3. pour une association dont les deux pattes ont une cardinalité maximale n, une table est créée ; sa clé primaire est composée des identifiants des deux entités, qui sont aussi des clés étrangères, et elle porte les attributs de l'association : c'est la table Location, dont la clé interdit d'enregistrer deux fois le même matériel dans le même contrat (RG6).

- Agence (<u>code_agence</u>, nom_agence, reseau, commune)
- Modele (<u>code_modele</u>, designation, famille, constructeur, prix_jour_base)
- Materiel (<u>num_parc</u>, num_serie, annee_mise_service, equipe_boitier, #code_modele, #code_agence)
- Client (<u>num_client</u>, raison_sociale, siren, adresse_facturation, secteur)
- Contrat (<u>num_contrat</u>, date_contrat, adresse_chantier, #num_client, #code_agence)
- Location (<u>#num_contrat, #num_parc</u>, date_depart, date_retour, heures_depart, heures_retour, prix_jour_convenu)

La table Materiel comporte deux clés étrangères distinctes vers deux tables différentes, et la table Contrat aussi : #code_agence désigne, dans Materiel, l'agence de rattachement, et, dans Contrat, l'agence qui a établi le contrat ; les deux peuvent différer quand un matériel est prêté à une autre agence. Le modèle physique (types des colonnes, index sur les clés étrangères de Location, date de retour vide tant que le matériel n'est pas rendu) se déduirait du modèle relationnel ; il n'est pas demandé.

Le modèle ne garantit pas à lui seul certaines règles, qui se contrôlent à l'enregistrement (valorisé dans l'item 4 s'il est signalé, sans être exigé) : un même matériel ne peut pas être loué dans deux contrats sur des périodes qui se chevauchent ; la date de retour suit la date de départ ; les heures au retour sont au moins égales aux heures au départ ; l'historique des rattachements n'est pas conservé (RG3), ce qui empêche de savoir quelle agence avait un matériel à une date passée.

**Réponses tolérées**
- Association rattacher notée 0,n du côté de l'agence, si le candidat le justifie (agence qui vient d'ouvrir) ; contraire à RG3 (pénalité légère).
- Entité « Ligne de location » identifiée par un numéro propre, reliée au contrat (1,1 – 1,n) et au matériel (1,1 – 0,n), si ses attributs sont les cinq données de RG6 et si le candidat signale qu'il faut alors une contrainte d'unicité sur le couple (contrat, matériel) ; le modèle compte alors six entités, au-delà des cinq de l'annexe (pénalité légère).
- Agence de rattachement et agence du contrat confondues en une seule association, si le candidat pose l'hypothèse qu'un matériel n'est loué que par son agence ; contraire à la réalité des prêts entre agences (pénalité légère).
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle relationnel confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle relationnel non dérivé du modèle conceptuel.
- *Dates, heures ou prix convenu placés dans le contrat ou dans le matériel* — ils dépendent du couple contrat – matériel (RG6).
- *Prix de base placé dans le matériel ou dans la location* — il dépend du seul modèle (RG2) ; le répéter crée des incohérences.
- *Réseau, famille, constructeur ou secteur modélisés en entités* — contraire à la consigne de l'annexe 2.1.
- *Durées, heures de fonctionnement d'une location ou montants stockés* — contraire à la consigne ; risque d'incohérence avec les données enregistrées.
- *Table Location oubliée* — l'association plusieurs à plusieurs ne se traduit pas par une clé étrangère.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle relationnel | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Association porteuse de données ; attributs calculés non stockés | méthode | F07 § 2 et 4 | notion de cours |

---

### 2.2 – Une architecture orientée données pour les clients et la télématique (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », comparaison de l'entrepôt de données, du lac de données et du référentiel de données maîtres pour unifier les clients de trois réseaux et exploiter des données télématiques volumineuses et continues, puis choix argumenté d'une architecture complémentaire. Limites : aucun nom de produit, aucun dimensionnement technique, aucun détail technique des échanges, aucun chiffrage du projet ; ni logiciel commun de gestion de la location, ni portail, ni contrat avec TRAMELYS (dossier 1).

**Annexes mobilisées** : annexe 2.2 (groupe TRAVESSOL : trois numéros, trois raisons sociales, deux adresses, 14 contacts dont 5 en double ; 79 000 fiches pour 70 000 clients, 7 000 clients dans au moins deux réseaux ; 18 % de doublons dans l'outil de relation client ; entrepôt alimenté par le seul réseau historique depuis 2015 ; 82 500 boîtiers, environ 12 millions de messages par jour, conservés sur la plateforme ; besoins ; trois idées entendues au comité exécutif) ; annexe 1.1 (SI en trois logiciels, entrepôt de données, plateforme télématique de TRAMELYS, objectifs 1 et 2 de « ROVANDIS 2031 »).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Entrepôt de données, lac de données et référentiel de données maîtres définis et comparés selon trois critères appliqués au cas (finalité, nature et volume des données, traitement des doublons, gouvernance requise, délai de valeur) | 1 |
| 2 | Architecture cible complémentaire et ordre de mise en place (référentiel des clients, puis entrepôt étendu aux filiales, lac gouverné pour la télématique) ; avis argumenté sur chacune des trois idées du comité | 0,5 |

**Réponse attendue**

**Trois architectures** (F07 § 1 et 6.2) :
- l'**entrepôt de données** est une base orientée sujet, intégrée, historisée et non volatile, structurée pour l'analyse (faits et dimensions) : il sert le pilotage par des indicateurs stables ;
- le **lac de données** stocke des données brutes et hétérogènes, dont la structure n'est définie qu'au moment de leur lecture : il sert l'exploration de gros volumes et de flux continus, mais devient un « marécage » sans gouvernance ;
- le **référentiel de données maîtres** (*Master Data Management*, gestion des données de référence, à ne pas confondre avec la gestion des terminaux mobiles) tient une version unique et contrôlée des données partagées et stables (clients, matériels, modèles, agences), avec des règles de rapprochement et des propriétaires, et la diffuse aux applications.

**Comparaison selon trois critères appliqués au cas** (1 pt avec les définitions), par exemple :

| Critère | Entrepôt de données | Lac de données | Référentiel de données maîtres |
|---|---|---|---|
| Finalité au regard des besoins | rapports par client sur les trois réseaux, taux d'utilisation : c'est son rôle, mais il ne reçoit aujourd'hui que le réseau historique | exploiter les 12 millions de messages quotidiens des boîtiers (positions, alertes) pour la maintenance et l'utilisation | une seule fiche de référence par client, partagée par les trois logiciels, l'outil de relation client et le portail |
| Nature et volume des données | données structurées, intégrées et nettoyées, au grain choisi | données brutes, variées, continues et volumineuses, comme celles de la télématique | données peu volumineuses mais critiques : 79 000 fiches pour 70 000 clients |
| Traitement des doublons | aucun par lui-même : sans identifiant commun, le groupe TRAVESSOL y resterait trois clients | aucun : il stocke tout, doublons compris | c'est sa raison d'être : rapprocher les fiches, désigner la fiche de référence, attribuer un identifiant groupe |
| Gouvernance requise | forte : règles de chargement, dictionnaire | indispensable : catalogue, finalités, accès, durées | propriétaire des données clients, règles de rapprochement, intendants |

**Recommandation** (0,5 pt) : ces architectures se **complètent** plus qu'elles ne s'opposent. Ordre de mise en place :
1. **d'abord le référentiel des clients** (puis celui des matériels) : rapprocher les 79 000 fiches en 70 000 clients, attribuer un identifiant groupe, désigner le directeur commercial comme propriétaire des données clients ; c'est la condition de la vision unique et du service unique de l'objectif 1 ;
2. **ensuite l'entrepôt de données étendu aux deux filiales**, alimenté chaque nuit par les trois logiciels et rapproché par les identifiants du référentiel : il produit les rapports par client sur les trois réseaux et le taux d'utilisation (question 2.3) ;
3. **enfin un lac de données gouverné pour la télématique** : les messages bruts y sont conservés pour l'exploration (maintenance, usages), et seules les données utiles et agrégées (heures par matériel et par jour, alertes) alimentent l'entrepôt ; catalogue, accès et durées de conservation sont fixés par la gouvernance (question 2.4).

Avis sur les trois idées :
- **« Branchons les filiales sur l'entrepôt »** (directeur financier) : nécessaire mais insuffisant ; sans référentiel, l'entrepôt additionnerait les doublons et le groupe TRAVESSOL y figurerait trois fois ;
- **« Versons tout dans un lac »** (consultant) : un lac sans finalité ni gouvernance devient un marécage et ne résout pas les doublons ; il ne convient qu'aux données télématiques, avec des usages définis ;
- **« D'abord un référentiel unique des clients »** (M. TALBRIER) : juste comme préalable, mais le référentiel ne produit ni historique ni analyse : il doit être suivi de l'extension de l'entrepôt.

**Réponses tolérées**
- Architecture en couches (sources, intégration, référentiel, entrepôt, restitution) présentée sous forme de schéma lisible (`JUR-T10`).
- Lac et entrepôt réunis dans une architecture hybride (*lakehouse*), si le référentiel des clients reste le préalable.
- Référentiel des matériels proposé en même temps que celui des clients (matériels prêtés d'un réseau à l'autre), si l'ordre est justifié.
- Autres critères (délai de valeur, compétences, coût relatif), s'ils sont appliqués aux données de l'annexe.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`) ou *présentés comme des substituts* — ils servent des besoins différents.
- *Référentiel de données maîtres confondu avec la gestion des terminaux mobiles* (`ET-13`) — le sigle doit être écrit en toutes lettres.
- *Recommandation d'un outil ou d'un produit* au lieu d'une architecture (`ET-05`, `JUR-D02`).
- *Critères génériques* sans les chiffres de l'annexe (79 000 fiches, 12 millions de messages) (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt de données, lac de données, référentiel de données maîtres | définitions et critères de choix | F07 § 1 et 6.2 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines « données de référence et données maîtres » et « entrepôts de données et informatique décisionnelle » | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.6 | en vigueur |

---

### 2.3 – La chaîne de traitement et la lecture du taux d'utilisation du parc (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », appliquée au taux d'utilisation d'un parc de 150 000 matériels suivis par trois logiciels de location, un logiciel des ateliers et une plateforme télématique, avec le traitement de défauts de données décrit et non exécuté ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », critique d'une jauge et de barres à l'axe tronqué, lecture critique d'une corrélation (effet de structure, biais de sélection, qualité des données) et représentation adaptée. Limites : aucun calcul statistique, aucun développement, aucune manipulation d'outil ; aucun calcul de rentabilité de l'équipement du parc ; la location connectée et la facturation à l'usage (dossier 1), les vols et la détection des vols (dossier 3) ne sont pas en cause.

**Annexes mobilisées** : annexe 2.3 (taux d'utilisation de 2025 à 2027 par réseau et par famille, de 49 % à 74 % en 2027 ; ensemble 60 %, 61 %, 62 % ; 67 % pour les matériels équipés et 55 % pour les autres, mais de 1 à 3 points d'écart à famille égale ; boîtiers posés d'abord sur les matériels neufs des familles demandées, âge moyen 3 ans contre 7 ans ; 5 000 boîtiers muets ; 7 000 matériels prêtés comptés deux fois ; jours d'atelier comptés comme disponibles dans les filiales ; 2 % de relevés d'heures aberrants ; jauge graduée de 55 % à 65 % et barres dont l'axe commence à 50 % ; déclaration de Mme VARNESSON) ; annexe 2.2 (entrepôt alimenté par le seul réseau historique) ; annexe 1.1 (55 % des matériels équipés, objectif 2 de « ROVANDIS 2031 » : augmenter le taux d'utilisation du parc).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | a) Chaîne de traitement définie (collecte, nettoyage, structuration, analyse, restitution) et appliquée : sources, entrepôt au grain du matériel et du jour, définition commune du taux, rôles et fréquence | 1 |
| 2 | a) Trois défauts traités, chacun avec son effet sur le taux et son traitement (matériels comptés deux fois, jours d'atelier, boîtiers muets, heures aberrantes) | 1 |
| 3 | b) Trois défauts du graphique (barres à l'axe tronqué, jauge à l'échelle étroite et aux seuils arbitraires, chiffre unique sans évolution ni détail, ni définition, source ou qualité) | 0,5 |
| 4 | b) Déclaration appréciée : corrélation et causalité, effet de structure (1 à 3 points à famille égale), biais de sélection (matériels récents et demandés équipés d'abord), qualité des données ; vérification proposée et conclusion nuancée | 1 |
| 5 | b) Représentation adaptée : taux par famille et par année, équipés et non équipés comparés à famille égale, axe depuis zéro, cible, définition, source et avertissement sur la qualité | 0,5 |

**Réponse attendue**

*2.3 a) – La chaîne de traitement du taux d'utilisation*

**La chaîne** (1 pt) : une chaîne de traitement transforme des données dispersées en information utile à la décision, en cinq étapes : collecte, nettoyage, structuration, analyse et restitution (F08 § 1 ; `JUR-D01`). Appliquée au taux d'utilisation (jours loués / jours disponibles) :
1. **collecte**, chaque nuit : les contrats des trois logiciels de gestion de la location (dates de départ et de retour de chaque matériel loué : les jours loués) ; les entrées et sorties d'atelier du logiciel de gestion des ateliers ; la liste des matériels et de leur agence de rattachement ; l'état et les relevés des boîtiers transmis par la plateforme de TRAMELYS ;
2. **nettoyage**, dans une couche d'intégration : règles écrites dans un dictionnaire de données, rapprochement des matériels par un identifiant unique, rejets consignés dans un journal plutôt que supprimés en silence ;
3. **structuration** dans l'entrepôt de données étendu aux trois réseaux (question 2.2) : une table de faits au grain « un matériel, un jour », qui porte le statut du jour (loué, disponible, à l'atelier) et les heures de fonctionnement, et des dimensions date, matériel (modèle, famille, âge, équipé ou non, boîtier actif ou muet) et agence (réseau) ;
4. **analyse** : taux par famille, réseau, agence, âge et équipement, évolution sur trois ans (analyse descriptive), puis recherche des causes des écarts (analyse exploratoire) ;
5. **restitution** : un tableau de bord mensuel pour le comité exécutif et un tableau par agence, qui affichent la définition, la source, la date de mise à jour et les réserves sur la qualité.

Rôles : le contrôle de gestion fixe la définition commune du taux, la directrice des opérations est propriétaire des données du parc, la DSI construit et exploite la chaîne. Aujourd'hui, le taux est calculé une fois par an par le contrôle de gestion, à partir de sources qui ne suivent pas les mêmes règles.

**Trois défauts traités** (1 pt), parmi :
- **les matériels comptés deux fois après un prêt** : leurs jours disponibles sont comptés dans les deux réseaux, mais leurs jours loués une seule fois ; le taux de ces matériels est sous-estimé, et le parc paraît plus grand qu'il n'est. Traitement : un identifiant unique du matériel dans le groupe (le numéro de parc de l'annexe 2.1, rapproché par le numéro de série) ; chaque matériel n'est compté qu'une fois par jour, dans l'agence qui en a la charge ce jour-là ;
- **les jours d'atelier comptés comme disponibles** dans les deux filiales, et non dans le réseau historique : le taux des filiales est sous-estimé et les réseaux ne sont pas comparables ; comme les matériels anciens passent plus de temps à l'atelier, et qu'ils sont surtout non équipés, l'écart entre équipés et non équipés en est gonflé. Traitement : une règle commune écrite dans le dictionnaire (les jours d'atelier sont exclus des jours disponibles), alimentée par le logiciel des ateliers, et un indicateur distinct des jours d'immobilisation ;
- **les boîtiers muets** : 5 000 matériels, environ 6 % des boîtiers, sont classés « équipés » alors qu'ils ne transmettent rien ; la comparaison entre équipés et non équipés repose donc sur un classement faux, et leurs heures de fonctionnement sont nulles. Traitement : distinguer le matériel équipé du matériel dont le boîtier est actif (au moins une transmission dans les sept derniers jours, seuil plus exigeant que les trente jours de l'annexe 2.3), signaler chaque boîtier muet aux ateliers pour réparation, et suivre leur part ;
- **les heures aberrantes** (2 % des relevés : plus de 24 heures en un jour, compteur qui recule) : elles faussent l'usage réel des matériels loués repris dans l'entrepôt. Traitement : règles de validité (entre 0 et 24 heures par jour, compteur croissant), relevés invalides mis à l'écart dans le journal des rejets et vérifiés, recalage du compteur après un remplacement de boîtier ; une valeur aberrante se vérifie avant d'être écartée (F08 § 4).

*2.3 b) – Le graphique, la déclaration et une représentation adaptée*

**Trois défauts du graphique** (0,5 pt) : une représentation doit montrer le message sans le déformer, avec sa référence (cible, évolution) (F08 § 5). Parmi :
- les **barres à l'axe tronqué** : l'axe commence à 50 %, si bien que 67 % et 55 % donnent des barres de 17 et 5 graduations ; un écart de 12 points paraît plus que tripler ;
- la **jauge à l'échelle étroite et aux seuils arbitraires** : graduée de 55 % à 65 %, elle grossit chaque point ; ses couleurs ne renvoient à aucune cible validée, et l'aiguille « à la limite du vert » suggère une réussite sans fondement ;
- un **chiffre unique sans évolution ni détail** : 62 % masque la progression (60 %, 61 %, 62 %) et la dispersion entre familles (de 49 % pour l'outillage à 74 % pour les nacelles) et entre réseaux ;
- ni **définition**, ni **source**, ni **réserve sur la qualité** : le comité exécutif ignore que les filiales comptent les jours d'atelier comme disponibles, que 7 000 matériels sont comptés deux fois et que 5 000 boîtiers sont muets.

**La déclaration de la directrice des opérations** (1 pt) : une corrélation n'est pas une causalité (F08 § 5 ; `ET-26`). Les matériels équipés sont plus utilisés, mais rien ne montre que le boîtier en soit la cause :
- **un effet de structure** : les boîtiers équipent surtout les familles les plus demandées (90 % des engins de terrassement, utilisés à 70 %, et des nacelles, à 74 %), alors que les matériels non équipés sont surtout de l'outillage (équipé à 20 %, utilisé à 49 %) et des bâtiments modulaires. À famille égale, l'écart n'est que de 1 à 3 points : les 12 points viennent surtout de la composition des deux groupes ;
- **un biais de sélection** : les boîtiers ont été posés d'abord sur les matériels neufs des familles les plus demandées ; les matériels équipés ont 3 ans en moyenne, les autres 7 ans. Un matériel récent est plus demandé et moins souvent à l'atelier, boîtier ou non : le sens de la relation peut même être inverse (on a équipé ce qui se louait le mieux) ;
- **des données fragiles** : les 5 000 boîtiers muets faussent le classement, et les jours d'atelier comptés comme disponibles dans les filiales pénalisent les matériels anciens, donc non équipés ;
- **un mécanisme possible, mais à démontrer** : le boîtier peut aider à localiser plus vite un matériel rendu ou à anticiper son entretien, donc à le relouer plus tôt ; c'est une hypothèse à vérifier.

Vérification, sans calcul statistique : comparer des matériels de même famille et de même âge, équipés et non équipés ; suivre le taux des mêmes matériels avant et après la pose d'un boîtier ; ou équiper, dans quelques agences, une partie des matériels d'une famille et les comparer pendant six mois à des matériels semblables non équipés. Conclusion : la décision d'équiper tout le parc, y compris l'outillage et les bâtiments modulaires, ne peut pas reposer sur ce graphique ; l'équipement se décide famille par famille, selon le service qu'il rend (localisation, entretien, location connectée), après vérification (`JUR-D06`).

**Une représentation adaptée** (0,5 pt), par exemple :
- des **barres groupées par famille** (équipés et non équipés côte à côte, axe de 0 à 100 %), qui montrent que l'écart est faible à famille égale ;
- des **courbes de 2025 à 2027 par famille ou par réseau**, avec la cible de chaque famille en pointillés, pour l'évolution ;
- au besoin une jauge par famille, graduée de 0 à 100 %, dont les seuils sont des cibles validées ;
- sur chaque page : la définition du taux, la source, la date de mise à jour et un avertissement sur la qualité (part des boîtiers muets, matériels comptés deux fois corrigés ou non).

**Réponses tolérées**
- Chaîne présentée sous forme de schéma (sources, intégration, entrepôt, restitution), si les cinq étapes y figurent (`JUR-T10`).
- Quatre défauts traités au lieu de trois, ou défaut supplémentaire pertinent (agences n'appliquant pas la même règle de comptage des jours de livraison), s'il est relié à l'annexe.
- Effet de structure présenté comme un effet de composition, s'il est expliqué par les familles. La mention du paradoxe de Simpson n'est pas pénalisée si le candidat précise qu'ici l'écart ne s'inverse pas à famille égale (il passe de 12 points à 1 à 3 points) ; présentée comme une inversion, c'est une erreur.
- Boîte à moustaches ou nuage de points par agence (taux d'utilisation et part du parc équipée), si le candidat en tire la même prudence.
- Recommandation d'équiper certaines familles sans attendre (engins de terrassement et nacelles déjà presque entièrement équipés, groupes électrogènes), si elle ne repose pas sur la seule corrélation.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`), *conclusion tirée d'un graphique sans examen critique* (`JUR-D06`).
- *Écart de 12 points présenté comme un paradoxe de Simpson* — l'écart garde le même sens à famille égale : il se réduit sans s'inverser (F08 § 5).
- *Valeurs aberrantes supprimées d'office* — elles se vérifient et se tracent (F08 § 4).
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`), *étape oubliée* (nettoyage ou structuration) (`JUR-D01`).
- *Calcul statistique développé* (corrélation, test) — exclu par l'énoncé : la démarche se décrit.
- *Défauts cités sans leur effet sur le taux* (sous-estimation, classement faussé) (`JUR-T03`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle : collecte, intégration et nettoyage, entrepôt, restitution | étapes, grain, dictionnaire, journal des rejets | F08 § 1 et 4 ; F07 § 6 | notion de cours |
| Choix et critique d'un graphique ; axe tronqué ; biais de sélection ; corrélation et causalité ; effet de structure (voisin du paradoxe de Simpson, sans inversion ici) | lecture critique | F08 § 5 | notion de cours |

---

### 2.4 – La gouvernance des données télématiques (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée aux données de 82 500 boîtiers télématiques convoitées par un constructeur, un client et un assureur ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) », rôles de propriétaire, d'intendant, de délégué à la protection des données et comité des données, d'après le DAMA-DMBOK. Limites : RGPD et Data Act en principe d'après l'annexe 2.6, sans fondement des traitements, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucune analyse juridique ; aucune clause contractuelle (le contrat avec TRAMELYS relève du dossier 1) ; aucune valorisation financière ; aucune architecture de sécurité ni risque éthique de la géolocalisation développé (dossier 3) ; organisation de la DSI non traitée (dossier 1).

**Annexes mobilisées** : annexe 2.4 (trois demandes : DRAMBERG Machines, constructeur devenu aussi loueur, contre 2 % de remise ; le groupe TRAVESSOL, client ; MURVALIS Assurances contre 10 % de prime ; aucun propriétaire, extractions en tableurs, 57 comptes dont 12 partagés et 6 de salariés partis ; aucune durée de conservation depuis 2022 ; positions qui renseignent sur les conducteurs, badges nominatifs sur les nacelles, registre incomplet ; aucun contrôle de qualité ; aucune règle de partage) ; annexe 2.6 (RGPD, Data Act, DAMA-DMBOK) ; annexe 2.3 (boîtiers muets, heures aberrantes) ; annexe 1.1 (plateforme télématique de TRAMELYS, objectifs 2 et 4 de « ROVANDIS 2031 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance des données définie (responsabilités, règles et décisions sur les données, au service de la stratégie) ; rôles appliqués au cas : propriétaire, intendant, délégué à la protection des données, DSI et responsable de la sécurité du SI, comité des données | 0,5 |
| 2 | Qualité, sécurité et cycle de vie : une mesure appliquée pour chacun (contrôles des boîtiers muets et des heures aberrantes ; comptes nominatifs et revue des accès ; durées de conservation par catégorie et purge) | 0,5 |
| 3 | Conformité et valorisation : registre complété, finalités et minimisation des positions, information des conducteurs ; politique de partage et approche critique de la monétisation | 0,5 |
| 4 | Réponse de principe à chacune des trois demandes : oui sous conditions (constructeur, sans position ni donnée commerciale) ; oui, limité à ses matériels et à ses locations (client) ; non en l'état, alternative agrégée (assureur) | 0,5 |

**Réponse attendue**

**La gouvernance des données et les rôles** (0,5 pt) : la gouvernance des données est l'organisation des **responsabilités, des règles et des décisions** qui font des données un actif maîtrisé au service de la stratégie : qui décide de leur définition, de leur qualité, de leurs usages, de leur partage, de leur protection et de leur durée de vie (F07 § 8 ; le DAMA-DMBOK la place au centre de ses onze domaines, annexe 2.6). Elle est stratégique ici : les données des boîtiers servent l'objectif 2 du plan (utilisation du parc, location connectée) et attirent des tiers, alors qu'« aucun propriétaire n'est désigné ». Rôles à attribuer (illustratifs, F07 § 8.1) :
- un **propriétaire des données télématiques** : la directrice des opérations, Mme VARNESSON, qui fixe leurs définitions, leurs usages autorisés et la qualité attendue ;
- un **intendant des données**, à la DSI (par exemple l'administrateur de la plateforme), qui tient le catalogue et le dictionnaire, les contrôles de qualité et les droits d'accès au quotidien ;
- le **délégué à la protection des données**, qui conseille sur les positions et les badges, et tient le registre avec les métiers (F15 § 1 et 2) ;
- la **DSI et le (la) responsable de la sécurité du SI**, qui mettent en œuvre les accès, la journalisation et les purges ;
- un **comité des données** réuni chaque trimestre (propriétaires, DSI, délégué, direction commerciale), qui adopte la politique de partage et arbitre les demandes comme celles de l'annexe 2.4.

**Une mesure par enjeu** :
- **Qualité** (0,5 pt avec la sécurité et le cycle de vie) : des **contrôles automatiques à la réception** des données (boîtier muet depuis plus de sept jours signalé aux ateliers, heures hors de 0 à 24 par jour ou compteur qui recule mis à l'écart), et la part des boîtiers actifs suivie chaque mois comme contrôle de qualité (environ 94 % fin 2027 au seuil de trente jours de l'annexe 2.3 ; le seuil de sept jours la fera baisser au départ) (F07 § 8.3).
- **Sécurité** : **comptes nominatifs** pour les 57 accès, suppression des 12 comptes partagés et des 6 comptes de salariés partis, droits limités au besoin de chaque fonction (positions détaillées réservées à quelques personnes), revue des droits chaque trimestre et journalisation des extractions ; les tableurs extraits par chaque direction sont remplacés par des accès contrôlés à l'entrepôt.
- **Cycle de vie** : les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4). Une **durée par catégorie**, fixée avec le délégué et le propriétaire, par exemple : positions détaillées conservées le temps de la location et du traitement des réclamations, puis agrégées ou supprimées ; heures et alertes historisées pendant la durée de vie du matériel, pour l'entretien ; **purges programmées** et tracées, sur la plateforme comme dans l'entrepôt, au lieu de tout garder depuis 2022.
- **Conformité** (0,5 pt avec la valorisation) : les positions d'un matériel en service et les badges nominatifs des nacelles renseignent sur des personnes, les conducteurs : ce sont des données personnelles protégées par le RGPD (annexe 2.6). Mesures : **compléter le registre** (géolocalisation, badges), fixer les **finalités** (entretien, suivi du parc, assistance aux clients), **limiter** les positions à ce qui est nécessaire (fréquence et précision utiles, aucun usage pour surveiller les conducteurs), informer les clients et, par eux, leurs conducteurs, et associer le délégué à tout nouvel usage dès sa conception (F15 § 4). Le Data Act prévoit, en principe, l'accès de l'utilisateur d'un produit connecté aux données de son utilisation (annexe 2.6) : la gouvernance doit l'organiser.
- **Valorisation** : un **catalogue** des données télématiques et une **politique de partage** (quelle donnée, à qui, sous quelle forme : brute, agrégée ou anonymisée, pour quelle finalité, avec quelle contrepartie). La valeur des données tient d'abord à leur usage interne (utilisation du parc, entretien) ; leur monétisation s'apprécie de façon critique : les taux d'utilisation sont une information concurrentielle, les données de position concernent des personnes, et la confiance des clients est un actif (F07 § 8.6).

**Les réponses aux trois demandes** (0,5 pt) :
1. **DRAMBERG Machines** : **oui, sous conditions** : les heures de fonctionnement et les alertes de ses seules machines, sans position ni identité des clients et des chantiers, et sans donnée qui permette de reconstituer l'utilisation par agence ou par client, car DRAMBERG Machines loue aussi ses engins à des entreprises de travaux publics et devient un concurrent ; finalité limitée à l'entretien et à la conception, sans revente ni réutilisation commerciale ; accès réciproque à ses diagnostics, durée limitée et décision du comité. La remise de 2 % n'est pas le seul critère.
2. **Le groupe TRAVESSOL** : **oui**, pour les seuls matériels qu'il loue et pendant ses seules locations, sans aucune donnée d'un autre client ni d'avant ou d'après la location, dans un format lisible ; c'est l'esprit du Data Act, qui ouvre en principe à l'utilisateur d'un produit connecté l'accès aux données de son utilisation (annexe 2.6), sans analyse juridique. Les positions renseignant sur ses conducteurs, l'accès se limite au suivi de ses chantiers et le client informe ses conducteurs. Cette réponse sert aussi le service unique de l'objectif 1.
3. **MURVALIS Assurances** : **non en l'état** : l'accès permanent aux positions et aux horaires détaillés de tous les matériels permettrait de suivre les conducteurs des clients, au-delà de ce que demande l'assurance des matériels ; les clients et leurs conducteurs n'en ont pas été informés et n'en tireraient aucun service, et la confiance du groupe est en jeu ; 10 % de prime ne le justifient pas. Alternative : des indicateurs agrégés et anonymisés par famille (heures moyennes, fréquence des alertes, sinistres), ou des données détaillées transmises seulement pour un sinistre déclaré.

**Réponses tolérées**
- Propriétaire des données télématiques confié au directeur des systèmes d'information ou à un responsable des données de l'entreprise (*Chief Data Officer*), présenté comme illustratif, si les usages restent décidés par les métiers.
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Demande de DRAMBERG Machines refusée, si le candidat la justifie par le risque concurrentiel et propose une alternative.
- Demande de MURVALIS Assurances acceptée sous une forme agrégée et anonymisée dès le départ, si les positions détaillées sont exclues.

**Erreurs fréquentes**
- *Gouvernance réduite à la conformité au RGPD*, ou *à un outil* — elle couvre aussi la qualité, la valeur et la durée de vie, et elle repose sur des rôles.
- *Délégué à la protection des données présenté comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Vente des données acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions, clauses) — hors du champ de l'UE 5 et exclue par l'énoncé.
- *Données télématiques présentées comme purement techniques* — les positions et les badges renseignent sur des personnes.
- *Mesures sans lien avec les chiffres de l'annexe* (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, exactitude, conservation limitée, sécurité, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.6 | en vigueur |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès de l'utilisateur d'un produit connecté aux données de son utilisation, en principe | `data_act` ; F07 § 8.5 ; annexe 2.6 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.6 | en vigueur |
| Qualité, cycle de vie ; valeur et monétisation critique | dimensions de la qualité ; création, stockage, usage, archivage, suppression | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.5 – La revue du reporting mensuel des agences (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », appliquée à la critique du reporting mensuel envoyé aux 290 agences, à sa revue selon la roue de Deming et à la revue des cibles, avec deux indicateurs à cinq champs. Limites : aucune analyse d'écarts, aucun calcul de coût ; pas de construction d'un tableau de bord complet ; ni tableau de bord du SI, ni données de durabilité (dossier 3).

**Annexes mobilisées** : annexe 2.5 (extrait de l'agence n° 112 : 8 des 60 indicateurs, cibles de 2022 ; 60 indicateurs sur neuf pages identiques pour 290 agences ; cible de 60 % dépassée chaque mois depuis 2025 par 160 agences ; cible de 10 réclamations pour toutes les agences ; 70 agences des filiales aux colonnes presque vides ; aucun responsable, commentaire, action ni réunion ; 7 responsables sur 10 pilotent avec leur tableur ; envoi le 20 du mois suivant après quatre jours de consolidation ; angles morts ; demande de Mme TARDAVEL) ; annexe 2.6 (roue de Deming) ; annexe 2.3 (taux d'utilisation par famille de 49 % à 74 % en 2027, boîtiers muets) ; annexe 1.1 (290 agences, trois réseaux, objectifs 1 et 2 de « ROVANDIS 2031 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois faiblesses tirées de l'annexe 2.5 (tableau chargé et uniforme ; cibles de 2022 qui ne discriminent plus ; filiales absentes ; aucune suite ; envoi tardif ; angles morts) | 0,5 |
| 2 | Roue de Deming définie et appliquée, une action par étape (planifier, faire, vérifier, agir) | 0,5 |
| 3 | Revue des cibles : annuelle, par réseau et par famille, fondée sur le réalisé et sur le plan, rapportée à la taille de l'agence, validée et assortie de seuils d'alerte et de responsables | 0,5 |
| 4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats | 0,5 |

**Réponse attendue**

**Trois faiblesses** (0,5 pt) parmi :
1. **Un tableau chargé et uniforme** : 60 indicateurs sur neuf pages, identiques pour les 290 agences des trois réseaux, mêlant l'essentiel et l'anecdotique (ramettes de papier) ; un tableau de bord est un ensemble restreint d'indicateurs choisis pour décider (F08 § 3).
2. **Des cibles qui ne servent plus** : fixées en 2022, avant les rachats, pour le seul réseau historique ; la cible de 60 % est dépassée chaque mois par les 160 agences les plus équipées depuis 2025 (66 % pour l'agence n° 112) : elle ne distingue plus rien ; la cible de 10 réclamations ignore la taille des agences.
3. **Des filiales absentes** : les 70 agences de SELMORAC Élévation et de MORLEVANT Modulaire reçoivent des colonnes presque vides, faute de données dans l'entrepôt, alors que le plan veut un service unique quel que soit le réseau.
4. **Un reporting sans suite** : ni responsable, ni commentaire, ni action, ni réunion ; 7 responsables sur 10 pilotent avec leur propre tableur.
5. **Un envoi tardif** : le 20 du mois suivant, après quatre jours de consolidation manuelle : trop tard pour agir sur le mois.
6. **Des angles morts** : rien sur les boîtiers muets, la qualité des données ni la satisfaction des clients.

**Une démarche de revue fondée sur la roue de Deming** (0,5 pt) : la roue de Deming est une boucle d'amélioration continue en quatre étapes : planifier, faire, vérifier, agir (annexe 2.6) ; appliquée à un dispositif de pilotage, elle revoit régulièrement ses indicateurs, ses cibles et son usage (F09 § 4.3). Une action par étape :
- **planifier** : avec des responsables d'agence des trois réseaux et la contrôleuse de gestion, partir des objectifs de « ROVANDIS 2031 » et des décisions prises en agence ; retenir une douzaine d'indicateurs au plus, communs aux trois réseaux, complétés de quelques indicateurs propres à chaque réseau, chacun avec sa définition, son responsable et sa cible ;
- **faire** : produire le tableau automatiquement à partir de l'entrepôt étendu aux filiales, le publier vers le 5 du mois, l'examiner dans une réunion mensuelle de chaque agence, qui note un commentaire et une action pour chaque indicateur hors cible ;
- **vérifier** : chaque trimestre, mesurer l'usage du tableau (indicateurs commentés, actions décidées et menées, consultations) et interroger les responsables d'agence ;
- **agir** : supprimer les indicateurs inutiles, en ajouter si un besoin apparaît (boîtiers muets, satisfaction des clients), revoir les définitions et les cibles ; une revue complète chaque année, en janvier, relance la boucle.

**La revue des cibles** (0,5 pt) : une cible se revoit **chaque année**, et non une fois pour toutes ; elle est fixée **par réseau et par famille de matériels**, car les taux vont de 49 % pour l'outillage à 74 % pour les nacelles en 2027 ; elle part du **réalisé de l'année précédente** et de la trajectoire du plan (augmenter le taux d'utilisation) ; elle est **rapportée à l'activité** de l'agence (réclamations pour 100 contrats plutôt qu'un nombre fixe) ; elle est **proposée par le directeur de réseau, consolidée par la contrôleuse de gestion et validée par la direction générale**, avec un seuil d'alerte et un responsable ; une cible atteinte par toutes les agences pendant un an est relevée ou remplacée.

**Deux indicateurs** (0,5 pt), chacun avec ses cinq champs :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| processus | Taux d'utilisation du parc de l'agence, hors jours d'atelier, par famille de matériels | jours loués / (jours de présence dans le parc de l'agence − jours à l'atelier) × 100, chaque matériel compté une seule fois par jour | entrepôt de données alimenté par les trois logiciels de gestion de la location et le logiciel de gestion des ateliers | mensuelle, publiée le 5 du mois suivant | cible annuelle par famille, fixée en janvier à partir du taux de l'année précédente recalculé selon cette définition, par exemple au moins 71 % pour les engins de terrassement du réseau historique en 2028 (70 % en 2027) | cible de 60 % dépassée par 160 agences ; définitions différentes selon les réseaux |
| client | Réclamations de clients pour 100 contrats | réclamations de clients reçues dans le mois / contrats ouverts dans le mois × 100 | outil de gestion de la relation client et logiciel de gestion de la location | mensuelle | au plus 2 réclamations pour 100 contrats en 2028 (environ 2,6 pour l'agence n° 112 en janvier 2028) | cible fixe de 10 réclamations, quelle que soit la taille de l'agence ; satisfaction des clients absente |

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : part des boîtiers actifs du parc de l'agence (processus), délai de publication du tableau (processus), part du parc en atelier (processus), chiffre d'affaires de location par matériel (financier).
- Axe « client » pour le taux d'utilisation, si le choix est justifié (disponibilité des matériels pour les clients).
- Revue complète semestrielle au lieu d'annuelle, si elle reste liée à une mesure de l'usage.
- Cycle d'amélioration continue présenté sous son sigle anglais, s'il comporte les quatre étapes appliquées.

**Erreurs fréquentes**
- *Indicateurs génériques* (`ET-18`), *sans les cinq champs* (`JUR-A02`).
- *Cibles conservées ou simplement relevées partout du même nombre de points*, sans distinction par réseau ni par famille.
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts budgétaires* — exclue par l'énoncé.
- *Faiblesses citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Roue de Deming : planifier, faire, vérifier, agir | amélioration continue d'un dispositif de pilotage | F09 § 4.3 ; annexe 2.6 | notion de cours |
| Tableau de bord, indicateurs à cinq champs, critique d'un reporting et plan de revue | structure, revue des cibles | F08 § 3 ; F09 § 4.2 et 4.3 | notion de cours |
