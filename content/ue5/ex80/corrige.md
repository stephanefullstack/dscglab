# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 80 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données et gouvernance (§ 1, vocabulaire ; § 6.2, entrepôt, lac et données de référence ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie ; § 8.5, souveraineté et portabilité ; § 8.6, donnée comme actif), F08 décisionnel (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 5, biais et corrélation ; § 6, outils décisionnels), F03 architecture et cloud (§ 5.1, modèles de service ; § 5.2, responsabilité partagée ; § 5.3, réversibilité, portabilité, souveraineté, SecNumCloud), F09 performance du SI (§ 2, contrôle de gestion du SI et refacturation ; § 3.1, TCO ; § 4, indicateurs à cinq champs), F15 RGPD opérationnel (§ 7, transferts hors de l'Union, en principe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 L'architecture et la gouvernance des données du réseau | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) ; `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 4 |
| 2.2 Les invendus et l'outil décisionnel des franchisés | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.3 L'hébergement des données et le patrimoine numérique | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ; `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques | 2,5 |
| 2.4 Les coûts du système d'information et la redevance informatique | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI ; `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2,5 |
| **Dossier 2 – Organiser, analyser et valoriser les données du réseau** |  | **13** |

Répartition indicative : connaissances (entrepôt et lac de données, gouvernance et qualité des données, cycle de vie, dictionnaire, chaîne de traitement, informatique décisionnelle, souveraineté numérique, patrimoine numérique, coûts directs, indirects et cachés) environ 3,5 points (items 2.1 a-1, b-1, 2.2 b-1, c-1, 2.3 a-1, b-1, 2.4 a-1, pour la part de définition qu'ils contiennent) ; analyse des annexes et recommandations environ 9,5 points, soit plus de 70 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

Aucun calcul statistique, aucune requête, aucun modèle de données, aucune analyse juridique, aucune règle comptable, aucune analyse d'écarts et aucun droit de la franchise ne sont attendus : les lectures de chiffres se font de tête sur des parts et des montants ronds donnés par les annexes. La chaîne de valeur, la gouvernance du SI, le processus de commande, la négociation avec l'ESN et le partage des recettes relèvent du dossier 1 ; l'audit de la fidélité, la fiabilité du chiffre d'affaires déclaré par les caisses, la sécurité, les identités et la démarche responsable relèvent du dossier 3.

---

### 2.1 – L'architecture et la gouvernance des données du réseau (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) » ; `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données ».

**Annexes mobilisées** : annexes 2.1 (sources, libellés de la baguette de tradition, constats de la DSI, demandes du marketing et du contrôle de gestion), 1.1 (caisses, fours connectés, application de fidélité, extranet) et 2.5 (entrepôt et lac de données, gouvernance des données, DAMA-DMBOK, RGPD, règlement sur les données).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Entrepôt et lac de données définis et distingués (données intégrées et structurées à l'avance pour le pilotage / données brutes structurées à la lecture pour l'exploration) | 0,5 |
| a-2 | Comparaison appliquée aux sources et aux usages du réseau, et aux deux demandes de l'annexe 2.1 D (limites du « tout garder » et de l'entrepôt seul) | 0,5 |
| a-3 | Architecture recommandée et justifiée : référentiel des articles et des magasins, entrepôt au cœur pour les ventes, la production et les invendus, espace d'exploration limité et gouverné pour les fours et la météo, restitution aux franchisés ; priorités | 1 |
| b-1 | Trois règles de qualité, chacune reliée à un constat de l'annexe 2.1 et à une dimension de la qualité | 0,5 |
| b-2 | Cycle de vie des données des ventes : création, stockage, usage, archivage, suppression, avec une durée et un responsable ; principe de conservation limitée pour les données reliées à un client | 0,5 |
| b-3 | Ébauche du dictionnaire des articles : cinq données au moins, chacune avec définition, format ou valeurs, règle, source et responsable (1 pt pour cinq données complètes, 0,5 pour trois ou quatre) | 1 |

**Réponse attendue**

*2.1 a) – Entrepôt ou lac de données : une architecture pour le réseau*

Un **entrepôt de données** est une base orientée sujet, **intégrée, historisée et non volatile**, dont la structure (faits mesurés et axes d'analyse) est définie à l'avance ; les données y entrent après nettoyage et mise en cohérence, pour produire des indicateurs stables et comparables dans le temps. Un **lac de données** stocke des données **brutes, de toutes formes** (tableaux, textes, relevés de capteurs), dont la structure n'est définie qu'au moment de leur utilisation ; il sert l'exploration, mais devient un « marécage » sans gouvernance. Les deux ne s'opposent pas : ils répondent à des usages différents et se complètent (annexe 2.5 ; F07 § 1 et § 6.2) (0,5 pt).

Comparaison appliquée au réseau (0,5 pt) :

| Critère | Entrepôt de données | Lac de données |
|---|---|---|
| Sources du réseau qui s'y prêtent | ventes des caisses (tickets de la caisse commune, fichiers des autres caisses), production et invendus, commandes de l'extranet : données structurées, à rendre comparables | relevés de température des fours (une mesure par minute), navigation dans l'application, avis en ligne, météo : données volumineuses ou peu structurées, à explorer |
| Usages servis | chiffres « justes, définis une fois pour toutes, par magasin, par produit et par jour » (Mme LOUVERCHE) ; chiffres de chaque soir pour les franchisés (annexe 2.2) ; suivi de l'objectif des invendus | recherche des causes des invendus (fournées, météo), idées du marketing encore floues |
| Condition | un référentiel des articles : sans lui, la tradition reste six produits différents et l'entrepôt agrège des libellés | une gouvernance forte : sans elle, le « on garde tout » devient un marécage coûteux, inexploitable et contraire au RGPD |
| Limite dans le cas | ne sait pas accueillir sans effort les relevés des fours ou des textes ; ne corrige pas seul les défauts des sources | ne produit pas de chiffres fiables pour les franchisés ; « tout garder, sans limite de durée » contredit la limitation des finalités et de la conservation des données des clients (annexe 2.5) |

Les deux demandes ont chacune une part de vérité : le contrôle de gestion a raison sur le cœur du besoin (des chiffres fiables et comparables), le marketing sur l'intérêt de croiser des données nouvelles (fours, météo) que l'entrepôt seul ignorerait. Mais ni l'un ni l'autre ne règle le problème premier du réseau : des **données de référence** incohérentes (1 900 libellés pour environ 180 produits).

**Architecture recommandée** (1 pt) : une architecture **centrée sur un entrepôt, alimentée par un référentiel unique et complétée par un espace d'exploration limité** :
1. **Un référentiel des données de référence** (gestion des données de référence) : le catalogue des articles (un code national par produit, auquel sont rattachés tous les libellés locaux des caisses) et la liste des magasins (type, équipement, date d'ouverture). C'est la condition de tout le reste.
2. **Un entrepôt de données au cœur**, pour les ventes (au ticket pour la caisse commune, au jour pour les autres caisses en attendant leur bascule), la production et les invendus, les commandes de l'extranet ; historisé, au grain « magasin × article × jour », et « × créneau » quand l'heure est connue ; c'est lui qui alimente le contrôle de gestion et les tableaux de bord des franchisés.
3. **Un espace d'exploration limité et gouverné** (un petit lac, ou une zone de données brutes de l'entrepôt), pour les fournées et les températures des fours, la météo et, plus tard, d'autres sources : chaque source y entre pour une **finalité écrite** (expliquer les invendus), avec un responsable et une durée de conservation ; les données utiles passent ensuite dans l'entrepôt (par exemple la fournée par produit et par heure). Les données des fours sont à récupérer auprès du fabricant avant leur effacement à 90 jours ; les franchisés, qui ont acheté les fours et en sont les utilisateurs, peuvent en principe obtenir ces données au titre du règlement sur les données et les confier au réseau (annexe 2.5).
4. **Une restitution unique** : tableaux de bord des franchisés et du siège tirés de l'entrepôt (question 2.2).

Priorités : d'abord le référentiel des articles et la remontée quotidienne des ventes, de la production et des invendus (objectif 3), ensuite l'espace d'exploration ; les données personnelles des clients n'entrent dans l'entrepôt que si une finalité le justifie, de préférence sans l'identité du client. Une seule plateforme, adaptée à une DSI de 14 personnes (remarque de M. BERTHEVAL), est préférable à deux systèmes qui s'ignorent.

*2.1 b) – La gouvernance des données correspondante*

La **gouvernance des données** fixe les règles, les rôles et les instances qui assurent la qualité, la conformité, la sécurité, la valorisation et la maîtrise du cycle de vie des données ; le DAMA-DMBOK est un **référentiel** (et non une norme) qui en organise les domaines, dont la qualité, les métadonnées et les données de référence (annexe 2.5 ; F07 § 8.2).

**Trois règles de qualité** (0,5 pt ; F07 § 8.3) :

| Règle | Dimension de la qualité | Constat de l'annexe 2.1 |
|---|---|---|
| **Un produit, un code** : toute vente est rattachée à un code article du référentiel ; un libellé créé en magasin n'est accepté qu'une fois rattaché à un code national (ou déclaré produit local) ; les ventes non rattachées sont rejetées dans un journal et corrigées à la source | unicité, cohérence | la tradition sous six libellés ; 1 900 libellés pour environ 180 produits |
| **Une modification de recette met d'abord à jour le référentiel**, avec une date d'effet, puis est diffusée aux caisses ; l'ancien nom reste rattaché au même code | exactitude, actualité | 25 produits renommés en 2026 sans mise à jour des caisses |
| **Une définition et une unité par donnée** : les invendus sont déclarés en pièces et valorisés au prix de vente ; un produit donné à une association est déclaré comme invendu, jamais comme vendu ; une fiche d'invendus incomplète est signalée le lendemain | cohérence, complétude | invendus en pièces ou en kilos ; dons comptés comme ventes ; 20 magasins sans fiches complètes (annexe 2.2) |

**Le cycle de vie des données des ventes** (0,5 pt ; F07 § 8.4) :

| Étape | Données des ventes du réseau | Responsable |
|---|---|---|
| Création | ticket enregistré par la caisse du magasin, avec un code article du référentiel | franchisé (saisie), DSI (paramétrage des caisses) |
| Stockage | chargement chaque nuit dans l'entrepôt d'ORBANELLE, et non plus seulement chez l'éditeur ou dans des fichiers mensuels | DSI |
| Usage | tableaux de bord des franchisés (chaque soir), analyses des invendus, suivi du siège ; détail au ticket sur trois années glissantes, pour comparer les saisons | propriétaire des données des ventes (direction du développement du réseau) |
| Archivage | au-delà de trois ans, conservation des seuls agrégats par magasin, article et jour, dans un espace séparé, pour les comparaisons longues | DSI, sur décision du propriétaire |
| Suppression | suppression du détail au ticket au-delà de la durée fixée ; le lien avec un client fidèle n'est gardé que le temps nécessaire à la finalité de la fidélité, puis supprimé ou rendu anonyme | DSI ; délégué à la protection des données s'il en existe un, en conseil |

Les durées sont des choix d'ORBANELLE fondés sur ses besoins d'analyse ; d'autres durées justifiées sont acceptées. Les obligations de conservation propres à chaque franchisé ne sont pas à traiter.

**Ébauche du dictionnaire des articles** (1 pt) :

| Donnée | Définition | Format ou valeurs | Règle | Source | Responsable |
|---|---|---|---|---|---|
| Code article national | identifiant unique d'un produit du réseau | code alphanumérique de six caractères, unique, jamais réutilisé | obligatoire pour toute vente ; un produit renommé garde son code | référentiel des articles | direction des produits (propriétaire), intendant des données à la DSI |
| Libellé national | nom officiel du produit | texte de 40 caractères au plus | identique dans toutes les caisses ; modifié seulement avec une date d'effet | fiche technique du laboratoire | direction des produits |
| Gamme | famille d'analyse du produit | pains, viennoiseries, pâtisseries, snacking | une seule gamme par produit | référentiel des articles | direction des produits |
| Fiche technique de référence | recette dont le produit est issu | numéro de fiche et version | toute modification de la fiche crée une version datée | laboratoire de recettes | direction des produits |
| Statut et date d'effet | situation du produit dans le catalogue | actif, local, retiré ; date de début et de fin | un produit retiré ne peut plus être vendu sous ce code | référentiel des articles | direction des produits |
| Libellés locaux rattachés | noms du produit dans chaque caisse | liste de couples « caisse ou magasin, libellé local » | tout libellé local est rattaché à un seul code national | caisses, rapprochement par la DSI | intendant des données à la DSI |
| Unité de vente et de mesure des invendus | unité dans laquelle le produit est vendu et déclaré invendu | pièce ou kilo | une seule unité par produit, la même pour les ventes et les invendus | référentiel des articles | direction des produits et contrôle de gestion |

Un tableau sans phrases suffit pour le dictionnaire comme pour le cycle de vie. Ce dictionnaire n'est pas un modèle de données : il décrit le sens et les règles de chaque donnée, et désigne son responsable ; il est la base du référentiel des articles recommandé en a).

**Réponses tolérées**
- Architecture « lakehouse » (une seule plateforme qui stocke les données brutes et les sert structurées), si le référentiel des articles, la gouvernance et la restitution aux franchisés sont présents.
- Entrepôt seul, sans espace d'exploration, si le choix est justifié par la taille de la DSI et si l'intérêt des données des fours est traité autrement (par exemple en reprenant seulement les fournées).
- Rôles nommés en anglais (*data owner*, *data steward*) ou chef des données (*Chief Data Officer*) cité à titre illustratif.
- Autres règles de qualité (fraîcheur : ventes de la veille disponibles à 6 h ; complétude des fiches d'invendus), autres durées de conservation, si elles sont reliées aux constats et justifiées.
- Autres données du dictionnaire (prix de vente de référence, allergènes de la fiche technique, date de création), si chacune est décrite par ses cinq éléments.

**Erreurs fréquentes**
- *Entrepôt et lac de données confondus*, ou lac présenté comme un « entrepôt moderne » qui le remplace (ET-24).
- *Accepter le « tout garder, sans limite de durée »* sans relever la contradiction avec la limitation des finalités et de la conservation des données des clients ; ou, à l'inverse, *développer les bases légales et les droits des personnes* (UE 1) (`JUR-T07` répondre à la seule question posée).
- *Architecture purement technique* (serveurs, outils, formats) sans référentiel des articles ni lien avec les usages (`JUR-T01` contextualiser chaque notion).
- *Modèle conceptuel, schéma en étoile détaillé ou requête* fournis à la place du dictionnaire (ET-23) — non demandés.
- *Règles de qualité génériques*, sans lien avec les six libellés, les recettes renommées ou les unités des invendus (`JUR-T08` exploiter toutes les annexes).
- *DAMA-DMBOK présenté comme une norme* (ET-01 ; `JUR-S06`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt, lac et données de référence | définitions, comparaison et choix | F07 § 1 et § 6.2 ; ET-24 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de gestion des données ; qualité, métadonnées, données de référence | `dama_dmbok2` / F07 § 8.2 | en vigueur [V] |
| Qualité et cycle de vie des données | dimensions de la qualité ; création, stockage, usage, archivage, suppression | F07 § 8.3 et § 8.4 | notion de cours |
| RGPD | limitation des finalités et de la conservation, en principe | `rgpd` / F15 | en vigueur [V] |
| Règlement sur les données (Data Act) | accès aux données des produits connectés, en principe | `data_act` / F07 § 8.5 | en vigueur [V] |

---

### 2.2 – Les invendus et l'outil décisionnel des franchisés (4 points)

**Référence au programme**
- §2.2 – Exploiter et analyser les données : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation » ; `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model » ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. ».

**Annexes mobilisées** : annexes 2.2 (tableaux des invendus, note de M. DAVERNAY, avis de Mme MONTRIVEL et de M. GRESSOUD), 2.1 (sources et remontées des données), 1.1 (objectif 3, caisses et fours connectés) et 2.5 (chaîne de traitement et outils décisionnels).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois constats tirés des tableaux, chacun chiffré et interprété (créneau de fin de journée, gammes à durée de vie courte, centres commerciaux, fours connectés) (1 pt pour trois, 0,5 pour deux) | 1 |
| a-2 | Affirmation appréciée : écart faible, plus de la moitié des invendus dans les magasins à caisse commune, même taux sans four connecté, données incomplètes, facteurs communs ; corrélation et causalité distinguées | 0,5 |
| b-1 | Collecte et nettoyage décrits et appliqués (remontée quotidienne de toutes les caisses, fiche des invendus dans la caisse ou sur tablette, fours ; rapprochement par le référentiel, rejets), avec leurs responsables | 0,5 |
| b-2 | Structuration et analyse décrites et appliquées (entrepôt au grain magasin × article × jour × créneau ; analyses descriptive et exploratoire des invendus), avec leurs responsables | 0,5 |
| b-3 | Restitution chaque soir aux franchisés et chaque mois au siège ; droits d'accès par franchisé ; boucle vers la décision des fournées | 0,5 |
| c-1 | Type d'outil recommandé (tableaux de bord prêts à l'emploi, consultables sur téléphone ou tablette, alimentés par l'entrepôt, plutôt que tableur ou libre-service complet) et justifié par les besoins des franchisés | 0,5 |
| c-2 | Deux limites de l'outil (dépendance à la qualité des données, appropriation et culture de la donnée, lecture causale abusive, coût et dépendance), chacune appliquée au cas | 0,5 |

**Réponse attendue**

*2.2 a) – Trois constats et l'affirmation de Mme MONTRIVEL*

Trois constats parmi les suivants (1 pt) :
1. **La fin de journée concentre les invendus** : les fournées sorties après 17 h représentent 15 % de la production mais 18 % d'entre elles ne sont pas vendues, plus de quatre fois le taux des fournées du matin (4 %) ; elles font à elles seules environ un tiers des invendus des magasins à caisse commune (sur un relevé de quatre semaines) (15 % × 18 %, soit près de 3 points sur 8). Cause probable : la volonté d'avoir « des vitrines pleines jusqu'à la fermeture » et des fournées décidées de tête. Levier : produire l'après-midi et le soir au plus près des ventes horaires.
2. **Les gammes à durée de vie courte pèsent le plus** : viennoiseries (12 %) et snacking (11 %) dépassent nettement les pains (7 %) ; ce sont des produits qui ne se vendent pas le lendemain. Levier : ajuster ces gammes d'abord, par créneau.
3. **Les centres commerciaux sont les plus touchés** : 12 % contre 7 % en centre-ville ; longues heures d'ouverture et vitrines pleines jusqu'à 20 h. Levier : règles de production propres à ce type de magasin.
4. **Les magasins équipés d'un four connecté font mieux** : 7 % contre 10 % pour les autres magasins à caisse commune, mais ces fours sont dans des magasins récents et leurs fournées ne sont rapprochées ni des ventes ni des invendus : l'écart ne prouve pas que le four en est la cause.

Admis aussi : un tiers seulement des invendus est donné, la moitié est jetée ; l'objectif de 5 % est déjà atteint par les fournées du matin et approché par les magasins à four connecté, ce qui montre qu'il est accessible.

**L'affirmation de Mme MONTRIVEL** (0,5 pt ; F08 § 5) : « les invendus viennent des magasins qui n'ont pas la caisse commune » ne résiste pas à la lecture des tableaux.
- **L'écart est faible** : 8 % pour les magasins à caisse commune, 10 % pour les autres ; et **plus de la moitié des invendus du réseau vient des magasins à caisse commune**, qui font 60 % de la production (60 % × 8 % ≈ 4,8 points contre 40 % × 10 % = 4 points).
- **À équipement comparable, la caisse ne fait pas la différence** : les magasins à caisse commune sans four connecté ont le même taux (10 %) que les magasins aux autres caisses ; l'écart vient des 40 magasins à four connecté (7 %).
- **Les données sont incomplètes** : la ligne « Autres caisses » ne porte que sur 30 des 50 magasins ; les 20 qui n'ont pas transmis leurs fiches ne sont pas forcément comparables (biais de sélection).
- **D'autres facteurs jouent** : ancienneté des magasins, type d'emplacement, pratiques des franchisés ; une corrélation n'est pas une causalité.
- **Une caisse ne produit pas moins** : elle enregistre les ventes. Elle réduit les invendus seulement si ses données servent à décider les fournées, ce qui n'est le cas nulle part aujourd'hui.

Conclusion : généraliser la caisse commune est utile pour disposer de données homogènes, mais ne réglera pas « le problème » ; les invendus se jouent dans la décision des fournées, surtout en fin de journée, pour les gammes fragiles et dans les centres commerciaux.

*2.2 b) – La chaîne de traitement des données, de la caisse au franchisé*

| Étape | Contenu dans le réseau | Responsable |
|---|---|---|
| **Collecte** (0,5 pt avec le nettoyage) | ventes extraites chaque nuit de toutes les caisses : caisse commune au ticket ; autres caisses par un export quotidien au lieu du fichier mensuel envoyé par courriel, jusqu'à leur bascule ; fiche des invendus saisie à la fermeture dans la caisse ou sur la tablette du fournil, à la place du tableur ; fournées récupérées chaque jour sur la plateforme du fabricant des fours ; météo quotidienne | DSI (extractions, interfaces) ; franchisés (saisie des invendus) |
| **Nettoyage** | rapprochement de chaque libellé local avec le code national du référentiel des articles ; contrôle des valeurs manquantes (fiche d'invendus absente), des doublons (fichier reçu deux fois) et des valeurs aberrantes (invendus supérieurs à la production), vérifiées avant d'être corrigées ; journal des rejets renvoyé au magasin pour correction à la source | intendant des données à la DSI ; franchisé pour les corrections |
| **Structuration** (0,5 pt avec l'analyse) | chargement dans l'entrepôt : ventes, production et invendus par magasin, article, jour et créneau, avec les axes d'analyse (magasin et son type, gamme, créneau, équipement, météo) ; indicateurs définis une fois (part des invendus dans la production) | DSI ; contrôle de gestion pour les définitions |
| **Analyse** | **descriptive** : invendus de la veille par produit et par créneau, comparaison avec les magasins du même type ; **exploratoire** : causes des invendus (fournées tardives, gammes, météo, jour de la semaine), conduite par le siège et testée dans des magasins volontaires avant d'être généralisée | responsable des opérations du réseau et contrôle de gestion |
| **Restitution** (0,5 pt) | chaque soir, pour chaque franchisé, ses magasins seulement : ventes par produit et par heure, invendus par créneau, écart avec l'objectif de 5 % ; chaque mois, pour le siège et les animateurs de secteur, la synthèse du réseau ; accès limité aux données de ses magasins | DSI (accès), opérations du réseau (contenu) |

La boucle se ferme par la **décision** : le chef boulanger décide les fournées du lendemain à partir de ces chiffres, et non plus de tête ; l'animateur de secteur suit les progrès en visite. La chaîne remplace le rapport mensuel en PDF établi à la main par le contrôle de gestion.

*2.2 c) – L'outil décisionnel des franchisés*

**Type d'outil recommandé** (0,5 pt ; F08 § 6) : des **tableaux de bord prêts à l'emploi**, conçus par le siège et alimentés chaque nuit par l'entrepôt, **consultables sur téléphone et sur la tablette du fournil**, avec quelques filtres simples (magasin, jour, gamme, créneau) et des alertes (fournée de fin de journée trop invendue). Justification : M. GRESSOUD veut « ses chiffres chaque soir, produit par produit et heure par heure, sur son téléphone », mais « ne veut pas devenir informaticien » ; un **tableur avancé** (tableaux croisés, filtres) reproduirait les 120 tableurs, leurs versions et leurs erreurs ; un **outil de libre-service complet**, où chacun construit ses analyses, conviendrait aux analystes du siège, pas à des franchisés et à des chefs boulangers peu équipés. Le libre-service peut être réservé au contrôle de gestion et aux opérations.

**Deux limites** (0,5 pt) :
1. **L'outil ne vaut que ce que valent les données** : tant que les 50 magasins aux autres caisses ne transmettent pas l'heure des ventes et que les libellés ne sont pas rapprochés, leurs tableaux de bord resteront partiels ; l'outil ne corrige pas les sources (ET-05).
2. **L'appropriation n'est pas acquise** : sans formation, sans accompagnement des animateurs de secteur et sans culture de la donnée, les chiffres ne changeront pas les fournées ; l'informatique décisionnelle est une démarche, pas un outil (`JUR-D02`).

Admises aussi : risque de lecture causale abusive des écarts entre magasins ; coût des droits d'accès pour 120 magasins et plus, et dépendance à l'éditeur de l'outil ; risque de surcharge d'indicateurs.

**Réponses tolérées**
- Autres constats tirés des tableaux, s'ils sont chiffrés et interprétés (part des invendus jetés ; magasins périurbains dans la moyenne).
- Chaîne en quatre ou six étapes (collecte, intégration par extraction, transformation et chargement, stockage, analyse, restitution, décision), si le contenu est appliqué au réseau et si les responsables sont précisés.
- Méthode prédictive citée comme perspective (prévoir les ventes du lendemain à partir de l'historique et de la météo), si elle n'est ni construite ni présentée comme la seule réponse.
- Outil intégré à la caisse commune (tableaux de bord de l'éditeur), si sa limite (les 50 autres magasins, la dépendance à l'éditeur) est relevée.

**Erreurs fréquentes**
- *Valider l'affirmation de Mme MONTRIVEL* sur la seule comparaison 8 % contre 10 %, sans relever le poids des magasins à caisse commune, les données manquantes ni les autres facteurs (ET-26 corrélation et causalité ; `JUR-D06` prudence d'interprétation).
- *Constats sans chiffres ou sans interprétation* (`JUR-T03` analyser et argumenter, ne pas décrire).
- *Calculs statistiques, algorithme de prévision ou modèle d'apprentissage automatique construits* — hors programme et non demandés.
- *Informatique décisionnelle réduite à un outil*, ou chaîne sans étape de nettoyage ni de structuration (ET-05 ; `JUR-D01` chaîne collecte, ETL, entrepôt, restitution ; `JUR-D02`).
- *Recommander un produit du marché nommé* comme réponse (ET-01).
- *Règles d'hygiène ou de sécurité alimentaire* sur les invendus donnés — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle | collecte, nettoyage, structuration, analyse, restitution | F08 § 1 ; ET-05 | notion de cours |
| Méthodes d'analyse | descriptive, exploratoire, prédictive en principe | F08 § 2 | notion de cours |
| Biais de lecture | corrélation et causalité, biais de sélection, facteurs communs | F08 § 5 ; ET-26 | notion de cours |
| Outils décisionnels | tableur avancé, tableaux de bord, libre-service : fonctions et limites | F08 § 6 | notion de cours |

---

### 2.3 – L'hébergement des données et le patrimoine numérique (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique » ; `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques ».

**Annexes mobilisées** : annexes 2.3 (hébergement, échanges avec OPALDIS Logiciels, patrimoine numérique, inquiétudes), 1.1 (caisse commune en ligne sur abonnement, salle informatique), 2.1 (lieux de conservation des données) et 2.5 (informatique en nuage et souveraineté, référentiel du cloud de confiance, SecNumCloud, RGPD, règlement sur les données, patrimoine numérique).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Souveraineté numérique définie (localisation, droit applicable au prestataire, dépendance, réversibilité) et enjeux de l'hébergement des données du réseau analysés à partir de l'annexe 2.3 | 0,5 |
| a-2 | Solution argumentée pour la caisse commune : hébergement dans l'Union, garanties exigibles, récupération régulière des données, réversibilité ; offre de confiance proportionnée à la sensibilité des données | 0,5 |
| a-3 | Solution argumentée pour la salle informatique du siège (ne pas la renouveler, hébergement externe dans l'Union, réversibilité) | 0,5 |
| b-1 | Valeur d'usage (et d'échange) et risques (perte, fuite, obsolescence, dépendance) appréciés pour les recettes, les données des clients et l'historique des ventes | 0,5 |
| b-2 | Deux mesures de protection appliquées au cas (inventaire et responsables, copie hors du siège, récupération de l'historique, accès limités) | 0,5 |

**Réponse attendue**

*2.3 a) – L'hébergement des données du réseau et la souveraineté numérique*

La **souveraineté numérique** est la capacité d'une organisation à garder la maîtrise de ses données et de ses outils : le **lieu d'hébergement**, le **droit auquel le prestataire est soumis**, la **dépendance** envers lui et la **capacité à changer de prestataire** (réversibilité, portabilité) (annexe 2.5 ; F03 § 5.3 ; F07 § 8.5). Elle ne se réduit pas au lieu d'hébergement (ET-37).

Enjeux de l'hébergement des données du réseau (0,5 pt avec la définition) :
- **La caisse commune est un logiciel en ligne sur abonnement** : ORBANELLE n'en maîtrise ni l'hébergement ni les évolutions, mais elle reste responsable de ses données et des données de ses clients (responsabilité partagée : F03 § 5.2).
- **Les données ont quitté l'Union sans décision d'ORBANELLE** : le transfert hors de l'Union de données personnelles (numéros des clients fidèles) n'est possible, en principe, que vers un pays reconnu par une décision d'adéquation ou avec des garanties appropriées (annexe 2.5) ; la réponse « prévus par nos conditions générales » ne permet pas de le vérifier. Aucune analyse juridique n'est attendue : l'enjeu est de savoir et de choisir.
- **L'hébergement dans l'Union ne suffit pas** : l'offre européenne reste chez un centre de données du **même groupe**, soumis au droit de son pays d'origine (réponse évasive sur les autorités) ; la localisation dans l'Union évite le stockage hors de l'Union, mais ni l'exposition au droit du pays d'origine du groupe, ni les accès depuis ce pays (immunité aux lois extra-européennes du référentiel du cloud de confiance).
- **La dépendance s'accroît** : historique des ventes récupérable « sur devis, au format de notre logiciel », nouvelle grille tarifaire annoncée, généralisation prévue aux 120 magasins ; les franchisés s'en inquiètent.
- **La salle informatique du siège est fragile** : installée en 2012, deux pannes de climatisation en 2027, serveurs en fin de garantie, copie dans la même salle ; elle porte l'ERP, l'extranet et les recettes.

**Solution recommandée pour la caisse commune** (0,5 pt) :
1. **Retenir l'offre d'hébergement dans l'Union** : 20 % de plus sur l'abonnement (100 € par mois et par magasin), coût modéré au regard de l'enjeu pour les données des clients et de la confiance des franchisés.
2. **La compléter par des garanties exigibles** : engagement écrit sur le lieu d'hébergement et sur l'information d'ORBANELLE en cas de demande d'accès d'une autorité ou de changement d'hébergement ; **récupération de toutes les données chaque nuit** dans l'entrepôt d'ORBANELLE (question 2.1), ce qui réduit la dépendance ; **réversibilité** organisée (export complet dans un format exploitable, assistance au changement), que le règlement sur les données facilite en principe.
3. **Proportionner** : des données de ventes de boulangerie et une base de fidélité ne sont pas des données « d'une sensibilité particulière » ; une offre qualifiée SecNumCloud n'est pas indispensable aujourd'hui, mais les critères du cloud de confiance (sécurité, immunité, maîtrise de la dépendance) entrent dans le choix des futurs prestataires.

**Solution recommandée pour la salle informatique du siège** (0,5 pt) : **ne pas la renouveler** ; profiter de la fin de garantie de 2028 pour héberger l'ERP, l'extranet (en attendant son remplacement, traité par ailleurs) et les fiches techniques chez un hébergeur établi dans l'Union, en infrastructure ou en logiciel fourni comme un service, avec sauvegardes dans un autre lieu, réversibilité prévue dès la signature et engagement de disponibilité. ORBANELLE n'a ni la taille ni les compétences pour exploiter seule une salle sûre ; le choix réduit aussi la dépendance à un seul local.

*2.3 b) – La valeur et les risques du patrimoine numérique*

Les données, les recettes numérisées et les applications sont des **actifs immatériels** : elles ont une **valeur d'usage** (ce qu'elles permettent de faire) et parfois une **valeur d'échange**, et sont exposées à des risques de **perte**, de **fuite**, d'**obsolescence** et de **dépendance** (annexe 2.5 ; F07 § 8.6). Aucune valorisation chiffrée ni règle comptable n'est attendue.

Appréciation (0,5 pt) :

| Actif | Valeur | Risques tirés de l'annexe 2.3 |
|---|---|---|
| **Recettes** (350 fiches techniques et photos) | cœur du concept vendu aux franchisés et de l'identité de l'enseigne (« c'est ce que nous vendons ») ; condition des ouvertures d'« Orbanelle 2031 » | **perte** : un seul serveur dans une salle fragile, copie dans la même salle (l'incident du concurrent) ; **fuite** : lisibles depuis tous les postes du siège ; **obsolescence** : versions et noms qui changent sans mise à jour |
| **Données des clients** (260 000 inscrits) | relation directe avec les clients, condition de l'objectif de 15 % des ventes par la commande en ligne et l'application | **fuite** : atteinte aux clients et à la réputation, données protégées par le RGPD ; **dépendance** au prestataire de l'application |
| **Historique des ventes** | base de la décision des fournées et de la baisse des invendus ; mémoire du réseau pour comparer les saisons | **dépendance** : chez un éditeur racheté, récupérable « sur devis » ; **perte** : fichiers mensuels dispersés au siège ; **obsolescence** : formats propres à chaque éditeur |

Ces actifs n'ont ni inventaire, ni responsable, ni évaluation : leur valeur n'est pas pilotée et leurs risques ne sont pas traités.

**Deux mesures de protection** (0,5 pt) :
1. **Inventorier et classer le patrimoine numérique**, avec un responsable par actif (direction des produits pour les recettes, direction du marketing pour les données des clients, direction du développement du réseau pour les ventes), sa valeur d'usage et sa criticité ; revoir l'inventaire chaque année.
2. **Garder la maîtrise d'une copie de chaque actif** : sauvegarde des fiches techniques hors du siège, testée régulièrement ; récupération quotidienne de l'historique des ventes dans l'entrepôt d'ORBANELLE ; export régulier de la base des clients auprès du prestataire de l'application.

Admises aussi : accès aux fiches techniques limité aux personnes qui en ont besoin et tracé ; versions des recettes gérées (une version de référence datée) ; clauses de restitution des données dans les contrats des prestataires.

**Réponses tolérées**
- Maintien provisoire de l'hébergement hors de l'Union, si le candidat exige d'abord de connaître le pays et les garanties et prévoit une décision à court terme.
- Offre qualifiée SecNumCloud ou recherche d'un autre éditeur proposée à moyen terme, si elle est argumentée (dépendance, généralisation à 120 puis 160 magasins) et proportionnée.
- Hébergement de l'ERP chez son éditeur en logiciel fourni comme un service, ou hébergement privé chez un hébergeur de l'Union, si la réversibilité et les sauvegardes sont traitées.
- Distinction valeur d'usage, valeur d'échange et valeur de réputation, ou référence à la donnée comme « actif partagé ».

**Erreurs fréquentes**
- *Souveraineté confondue avec la seule localisation en France ou dans l'Union* (ET-37) ; *offre européenne du même groupe présentée comme souveraine sans réserve*.
- *Analyse juridique des transferts* (outils de transfert, décisions de justice, contrats) ou *de la propriété intellectuelle des recettes* — non demandées (`JUR-T07`).
- *SaaS présenté comme déchargeant ORBANELLE de toute responsabilité* sur ses données (ET-30 ; F03 § 7).
- *Valorisation financière du patrimoine* ou *traitement comptable* des données — non demandés ; *monétisation des données des clients* proposée comme solution — hors de la question.
- *Mesures de sécurité techniques détaillées* (outils, paramétrages) à la place de mesures de protection du patrimoine (`JUR-T12` management plutôt que technique).
- *Enjeux sans recommandation*, ou recommandation sans argument de coût, de risque ou de dépendance (`JUR-N01` diagnostiquer, évaluer, se positionner, proposer ; `JUR-G11`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Informatique en nuage, responsabilité partagée, réversibilité | modèles de service ; le client reste responsable de ses données | F03 § 5 ; ET-30 | notion de cours |
| Souveraineté numérique | localisation, droit applicable, dépendance | F07 § 8.5 ; F03 § 5.3 ; ET-37 | notion de cours |
| Référentiel du cloud de confiance (Cigref, V1 du 27/05/2021) | sécurité, immunité aux lois extra-européennes, maîtrise de la dépendance | `cigref_cloud_confiance` / F03, F07 | publié [V] |
| SecNumCloud 3.2 (ANSSI, 08/03/2022) | qualification d'offres de confiance, critères d'immunité, en principe | `secnumcloud_3_2` / F03 § 5.3 | en vigueur [S] |
| Doctrine d'utilisation de l'informatique en nuage par l'État (DINUM) | SecNumCloud exigé pour les données d'une sensibilité particulière de l'État : repère de proportionnalité | `doctrine_cloud_etat` / F03 § 5.3 | en vigueur [V] |
| RGPD | transferts hors de l'Union en principe ; données des clients protégées | `rgpd` / F15 § 7 | en vigueur [V] |
| Règlement sur les données (Data Act) | changement de fournisseur de services en nuage, en principe | `data_act` / F07 § 8.5 | en vigueur [V] |
| Donnée comme actif | valeur d'usage, risques de perte, de fuite, d'obsolescence | F07 § 8.6 | notion de cours |

---

### 2.4 – Les coûts du système d'information et la redevance informatique (2,5 points)

**Référence au programme**
- §3.1 – Mesurer et piloter la performance des SI : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI » ; `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord ».

**Annexes mobilisées** : annexes 2.4 (dépenses du SI du réseau, coûts non suivis, redevance informatique), 2.1 et 2.3 (données météorologiques, salle informatique, abonnement de la caisse), 1.1 (dépenses du SI, 160 boulangeries en 2031) et 2.5 (coûts du SI, TCO, refacturation interne).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Coûts directs, indirects et cachés distingués et appliqués aux coûts du SI du réseau (2 400 k€ par nature, coûts indirects et cachés hors du tableau, aucun suivi par service ni par magasin) | 0,5 |
| a-2 | Limites de la redevance informatique : uniforme et sans lien avec l'usage, subvention entre magasins, couverture partielle, contestation, pas de lien avec la valeur rendue | 0,5 |
| b-1 | Trois leviers d'optimisation, chacun relié à un constat des annexes | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats (0,5 par indicateur complet) | 1 |

**Réponse attendue**

*2.4 a) – Les coûts du SI du réseau et la redevance informatique*

Les **coûts directs** se rattachent sans ambiguïté à un service (l'abonnement de la caisse commune) ; les **coûts indirects** sont partagés entre plusieurs services et doivent être répartis (personnel de la DSI, salle informatique) ; les **coûts cachés** ne sont pas suivis (temps passé, ressaisies, interruptions, formation). Le **coût total de possession** les additionne sur la durée de vie (annexe 2.5 ; F09 § 2 et § 3.1).

Application (0,5 pt) :
- **Ce que l'on voit** : 2 400 k€ en 2027, soit 20 k€ par magasin, suivis **par nature** (abonnements, salaires, matériel) et non par service ni par magasin. Les coûts **directs** des services aux magasins sont identifiables (caisse commune 420 k€ pour 70 magasins ; application et commande en ligne 300 k€ ; extranet 160 k€ ; assistance 150 k€) ; les coûts **indirects** (950 k€ de personnel de la DSI, 180 k€ de salle informatique) ne sont répartis entre aucun service : on ignore par exemple ce que coûte la reprise des fichiers des autres caisses (deux personnes à mi-temps).
- **Ce que l'on ne voit pas** (coûts cachés) : un jour par semaine de chacun des six animateurs de secteur passé à dépanner ; une demi-journée par mois de préparation du fichier des ventes dans 50 magasins ; 15 minutes chaque soir de saisie des invendus dans tous les magasins ; la formation aux outils ; les matériels des magasins achetés par les franchisés. Le coût réel du SI du réseau dépasse donc les 2 400 k€, et une partie est supportée par les franchisés.
- **Des dépenses sans usage** : 20 k€ de données météorologiques jamais exploitées.

**Les limites de la redevance informatique** (0,5 pt) :
1. **Elle est uniforme et sans lien avec l'usage** : 1 250 € par mois pour tous, alors que l'abonnement de la caisse commune (500 € par mois) ne profite qu'à 70 magasins et que la fidélité ne fonctionne qu'avec elle ; les 50 autres magasins financent un service qu'ils n'ont pas et paient en plus leur propre caisse (environ 300 € par mois).
2. **Elle ne couvre qu'une partie des coûts et ne les explique pas** : 1 800 k€, soit 75 % des dépenses ; ORBANELLE ne peut justifier ni le montant ni l'écart, faute de coûts par service. Une partie des 25 % non couverts correspond à des dépenses propres au siège (ERP, messagerie et bureautique, matériel : 220 k€), que la redevance n'a pas vocation à couvrir : la limite n'appelle pas une hausse, mais une explication par service.
3. **Elle est contestée** : 12 franchisés, à la tête de 20 magasins, ne la paient plus (100 k€ impayés à la fin de 2027) ; la contestation se nourrit de l'absence de lien visible entre le prix et le service rendu.
4. **Elle ne prépare pas la croissance** : à 160 magasins, une redevance fixe sans connaissance des coûts par service ne permet ni de répercuter les économies d'échelle ni de financer les nouveaux services.

Admise aussi : les coûts des 50 autres magasins existent bel et bien (reprise des fichiers, assistance), ce qui interdit de conclure qu'ils ne devraient rien payer pour la caisse sans examiner ce qu'ils consomment.

*2.4 b) – Un dispositif de pilotage des coûts du SI*

**Trois leviers d'optimisation** (0,5 pt) :
1. **Connaître les coûts par service, puis les refacturer selon l'usage** : construire un catalogue des services du SI (caisse, fidélité et commande en ligne, extranet, assistance, chiffres des magasins), y rattacher les coûts directs et répartir les coûts indirects (temps de la DSI) ; relier la redevance, dans son principe, à un socle commun payé par tous et à des services payés selon leur usage, présenté au comité des franchisés. Constat : redevance uniforme contestée, dépenses suivies par nature.
2. **Mutualiser et standardiser pour faire baisser le coût par magasin** : la généralisation de la caisse commune supprime la reprise des fichiers de trois autres éditeurs (deux personnes à mi-temps) et la préparation des fichiers mensuels par les franchisés ; elle permet de négocier un abonnement dégressif à 120 puis 160 magasins. Constat : 420 k€ pour 70 magasins, coûts de reprise et de ressaisie.
3. **Rationaliser l'hébergement et le portefeuille** : ne pas renouveler la salle informatique (180 k€ par an) au profit d'un hébergement externe (question 2.3) ; arrêter ou exploiter les achats sans usage (données météorologiques, 20 k€) ; réduire le temps de dépannage des animateurs par une assistance mieux organisée. Constats : salle vieillissante, météo jamais exploitée, un jour par semaine de chaque animateur.

Admis aussi : comparer les scénarios d'hébergement en coût total de possession sur trois ans, coûts cachés et réversibilité compris ; suivre les coûts du SI dans un tableau de bord présenté chaque trimestre au comité de direction et une fois par an au comité des franchisés.

**Deux indicateurs** (1 pt ; F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Coût complet annuel du SI par magasin | (dépenses du SI du réseau + coûts cachés évalués : temps des animateurs consacré au dépannage, formation aux outils) / nombre de magasins du réseau | suivi des coûts par service tenu par le contrôle de gestion avec la DSI ; temps déclarés par les animateurs de secteur | annuelle, avec un point trimestriel | coût par magasin ramené de 20 k€ (dépenses de 2027) à 15 k€ au plus en 2031, malgré les nouveaux services ; mesure de référence du coût complet en 2028 | financier |
| Part des coûts du SI rattachés à un service du catalogue | coûts du SI affectés à un service du catalogue (directement ou par une clé de répartition) / dépenses totales du SI du réseau × 100 | suivi des coûts par service tenu par le contrôle de gestion avec la DSI | trimestrielle | 90 % au moins à la fin de 2028, contre aucun aujourd'hui (suivi par nature) | processus |

Le premier mesure l'effet de la mutualisation à mesure que le réseau grandit ; le second conditionne une redevance explicable aux franchisés.

**Réponses tolérées**
- Autres indicateurs complets et reliés aux constats : taux de couverture des coûts des services aux magasins par la redevance (recettes de la redevance / coûts des services rendus aux magasins × 100 ; 75 % de l'ensemble des dépenses du SI en 2027, davantage pour les seuls services rendus aux magasins, à mesurer) ; coût de l'assistance par ticket (assistance téléphonique, temps de la DSI et des animateurs / tickets traités) ; part des dépenses sans usage constaté.
- Leviers formulés autrement (renégociation des abonnements, suppression des tableurs par la remontée automatique), s'ils sont reliés à un constat.
- Référence à la refacturation interne selon des inducteurs (nombre de magasins équipés, tickets d'assistance), en principe.

**Erreurs fréquentes**
- *Coût du SI réduit aux 2 400 k€ du tableau*, sans les coûts cachés supportés par les animateurs et les franchisés (ET-33 ; `JUR-A03` indicateurs de coûts dans une logique ouverte).
- *Fixer un nouveau montant de redevance ou analyser le contrat de franchise* — non demandé (`JUR-T07`).
- *Analyse d'écarts budgétaires, calcul actualisé ou retour sur investissement chiffré* — hors de la question.
- *Indicateurs sans formule, source, fréquence, cible ou axe*, ou génériques (ET-18 ; `JUR-A02`).
- *Leviers sans lien avec les annexes* (« réduire les coûts », « passer au cloud ») (`JUR-T01`).
- *Conclure que les 50 magasins aux autres caisses ne coûtent rien* au SI.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion du SI | coûts directs, indirects, cachés ; refacturation selon l'usage | F09 § 2 | notion de cours |
| Coût total de possession (TCO, Gartner) | coût complet sur la durée de vie | F09 § 3.1 ; ET-33 | notion de cours |
| Tableau de bord du SI | indicateurs à cinq champs, axes du Balanced Scorecard | F09 § 4 ; ET-18 | notion de cours |
