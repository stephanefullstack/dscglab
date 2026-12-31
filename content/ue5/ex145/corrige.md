# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 145 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et SAM ; § 3, schéma directeur et portefeuille ; § 4, organisation de la DSI et rôle du DSI ; § 8, pièges), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 3, COBIT 2019 ; § 5, ITIL ; § 6, comitologie), F03 architecture et cloud (§ 5.2, responsabilité partagée ; § 5.3, réversibilité et portabilité), F04 ESN et contrats (§ 3, SLA et OLA ; § 4, clauses critiques ; § 6, risques de la relation ; § 7, pièges), F05 projets et changement (§ 1, acteurs ; § 3, cahier des charges ; § 7, conduite du changement), F06 connaissances (§ 1, modèle SECI ; § 2.2, gouvernance ; § 2.3, appropriation ; § 6, pièges), F13 intelligence artificielle (§ 1, typologie ; § 2, effets métiers ; § 3, risques ; § 4, gouvernance ; § 5, AI Act), F15 RGPD opérationnel (§ 4, protection des données dès la conception ; § 5, contrat avec un prestataire ; § 7, transferts hors de l'Union européenne), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La stratégie du système d'information au service de « Cap Chantier 2032 » | `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3,5 |
| 1.2 L'organisation de l'informatique du groupe | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) | 3 |
| 1.3 Les impacts du traitement automatisé des factures des fournisseurs | `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 2,5 |
| 1.4 Le contrat de la plateforme de commerce en ligne | `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD | 1,5 |
| 1.5 Le cahier des charges de l'outil de dimensionnement | `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique | 2 |
| 1.6 La gouvernance des fiches de solutions de l'assistance technique | `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) | 1,5 |
| **Dossier 1 – Aligner, organiser et outiller le système d'information du groupe** |  | **14** |

Répartition indicative : connaissances (alignement stratégique et son évolution vers l'ESG et l'IA, modèles d'organisation de la DSI, impacts d'une nouvelle architecture sur les métiers, points protecteurs d'un contrat SaaS, structure d'un cahier des charges, gouvernance d'un dispositif de connaissances) environ 3,5 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, 1.5 a-1 et 1.6 a-1, ainsi que la part de définition de l'item 1.4 a-1) ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés n'est attendu : la société par actions simplifiée, la holding familiale, les 52 cadres associés et le rachat d'HALDREVIN sont des faits donnés par l'énoncé. Aucun droit des contrats au-delà du principe, aucun droit du travail, aucun droit des relations commerciales, aucune règle comptable ni écriture, aucune règle fiscale, aucun calendrier de la réforme de la facturation électronique, aucune analyse stratégique générale du marché, aucun calcul de rentabilité, aucun chiffrage de projet, aucune procédure de choix d'un prestataire, aucune règle des aides à la rénovation énergétique et aucune gestion des compétences ne sont demandés.

---

### 1.1 – La stratégie du système d'information au service de « Cap Chantier 2032 » (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes » ; le guide y rattache l'alignement « défini puis contextualisé », son « évolution vers ESG et IA », les risques de désalignement et le schéma directeur à trois ans. Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (cibles du plan, portefeuille de 2029, propos du directeur commercial et du DSI), 1.1 (plan « Cap Chantier 2032 », système d'information), 1.3 (trois équipes informatiques), 1.4 (module d'IA des factures) et 1.8 (alignement stratégique, AI Act).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (mise en cohérence permanente, dynamique et bidirectionnelle) et son évolution montrée : vers l'ESG (l'objectif 4 fait de l'empreinte du SI et des livraisons une part de la stratégie) et vers l'IA (opportunités à saisir et à gouverner) | 0,5 |
| a-2 | Une orientation du SI pour chacun des quatre objectifs, reliée à ses cibles et formulée comme une orientation, non comme un outil (1 pt pour quatre ; 0,5 pour deux ou trois) | 1 |
| a-3 | Trois désalignements du portefeuille de 2029 tirés de l'annexe 1.2, chacun avec son risque pour le groupe (0,5 par désalignement) | 1,5 |
| a-4 | Contenu de la trajectoire du SI à trois ans : orientations, portefeuille priorisé et capacité réallouée, jalons reliés aux cibles du plan, organisation et instance d'arbitrage, révision annuelle | 0,5 |

**Réponse attendue**

*L'alignement stratégique et son évolution* (0,5 pt)

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation (annexe 1.8 ; F01 § 1). Il est **dynamique** (il se refait quand la stratégie change : « Cap Chantier 2032 » change le métier du groupe, qui passe de la vente de matériel au service aux installateurs), **bidirectionnel** (le SI sert la stratégie, mais une technologie peut aussi en ouvrir une : c'est la perspective du potentiel concurrentiel du modèle SAM de Henderson et Venkatraman, 1993) et **organisationnel** autant que technique.

Il s'**étend** aujourd'hui :
- **aux enjeux ESG** : la stratégie que le SI doit servir comprend désormais des objectifs environnementaux, ici l'objectif 4 (kilomètres par livraison, emballages, durée d'usage des postes et des terminaux). Le SI doit à la fois les **servir** (optimiser les tournées) et **réduire sa propre empreinte**, et pas seulement celle de son électricité ;
- **à l'IA** : elle ouvre des opportunités (traitement des factures, aide au dimensionnement), mais elle doit être **gouvernée** : décision humaine, maîtrise de l'IA du personnel (AI Act, en principe), qualité des données, sobriété.

En l'espèce, le portefeuille de 2029 est arrêté par le DSI et la direction financière, sans instance qui l'examine au regard du plan ; le DSI dit lui-même que « personne ne [lui] a présenté le plan en détail ».

*Une orientation du SI pour chacun des quatre objectifs* (1 pt)

| Objectif du plan | Orientation du SI | Ce qu'elle suppose |
|---|---|---|
| **1. Partenaire des installateurs dans la rénovation énergétique** (25 % du chiffre d'affaires en 2032 ; dimensionnement et devis dans toutes les agences en 2031) | **Un SI qui outille le conseil aux installateurs** : dimensionner, chiffrer et préparer un chantier avec les prix nets et les disponibilités du groupe, en agence, chez le particulier ou en ligne | outil de dimensionnement et de devis relié au progiciel de négoce (question 1.5) ; assistance technique appuyée sur des connaissances fiables (question 1.6) ; technico-commerciaux équipés en mobilité |
| **2. Livraison en moins de trois heures et commande en ligne à 30 %** | **Un SI de la promesse de service** : une commande en ligne fiable (prix nets, stocks réels des agences et de la plateforme) et une chaîne commande – préparation – tournée assez rapide pour tenir trois heures | commerce en ligne réintégré dans la gouvernance du SI et protégé par son contrat (question 1.4) ; échanges maîtrisés entre le site, le progiciel, la logistique et les tournées |
| **3. Intégration d'HALDREVIN et dix agences** | **Un SI unique et reproductible** : mêmes processus et mêmes outils pour les 88 agences, puis pour les dix nouvelles | convergence d'HALDREVIN vers le progiciel du groupe avant fin 2030 ; « agence type » outillée d'emblée ; une seule informatique (question 1.2) |
| **4. Empreinte environnementale** | **Un SI sobre, qui aide à réduire l'empreinte des livraisons** | durée d'usage des postes et des terminaux portée à six ans ; critères environnementaux dans les choix de solutions et de matériels ; données des tournées et des livraisons utilisées pour réduire les kilomètres et les livraisons incomplètes |

Ces orientations s'appuient sur des conditions transverses : sécurité du SI, données fiables, IA gouvernée (le module des factures en est le premier cas). La stratégie du SI ne se réduit pas à une liste d'outils : chaque orientation dit ce que le SI doit permettre au métier.

*Trois désalignements du portefeuille de 2029 et leurs risques* (1,5 pt)

| Désalignement (annexe 1.2) | Risque pour le groupe |
|---|---|
| **L'objectif 1, au cœur du plan, n'a aucune capacité** : rien pour l'outil de dimensionnement, alors que la direction commerciale le veut pour septembre 2030 et le plan dans toutes les agences en 2031 ; 45 % de la capacité va à une montée de version « à fonctions identiques » | plan non tenu sur son objectif principal ; installateurs captés par les outils que leur proposent déjà les fabricants, et rôle de conseil du groupe affaibli ; direction commerciale tentée d'acheter son propre outil, hors de la DSI, comme pour le commerce en ligne |
| **L'objectif 2 est servi hors de la DSI ou pas du tout** : aucune capacité pour les livraisons en moins de trois heures ; le passage en SaaS de la plateforme, qui doit porter 30 % du chiffre d'affaires, est conduit par l'équipe du commerce en ligne et son prestataire, sans la DSI | canal stratégique bâti sur un contrat qui protège mal le groupe (annexe 1.5) et sur des échanges avec le progiciel qui ne sont pas maîtrisés ; informatique parallèle qui s'étend ; promesse de livraison impossible à tenir sans outils de préparation et de tournées adaptés |
| **L'objectif 3 est repoussé** : l'intégration du SI d'HALDREVIN est reportée à 2031, alors que le plan veut les mêmes processus et outils fin 2030 et que le président ne veut « plus avoir deux informatiques » | deux progiciels, deux salles et deux équipes qui durent, avec leurs doubles coûts et une sécurité inégale ; ouverture de dix agences sans modèle commun ; intégration de la filiale freinée |

Autres désalignements admis (dans la limite de trois) :
- **objectif 4 contredit** : renouvellement de 500 postes de travail âgés de quatre ans (10 % de la capacité), alors que le plan veut porter la durée d'usage à six ans ; risque : empreinte accrue et dépenses avancées, plan contredit par la DSI elle-même ;
- **priorités de la direction de rattachement** : 10 % de la capacité pour deux projets de la direction financière (états de clôture, factures), aucune pour la direction commerciale ; risque : SI tourné vers les fonctions support plutôt que vers la stratégie ;
- **alignement réduit à la technique** : le portefeuille est d'abord technique (montée de version, messagerie, postes : 65 %), arrêté sans instance d'arbitrage au regard du plan.

*Le contenu de la trajectoire du SI à trois ans* (0,5 pt)

La trajectoire 2029-2032 ne se réduit pas à une liste de projets. Elle comprend :
- les **orientations** ci-dessus, reliées aux objectifs et aux cibles du plan ;
- un **portefeuille priorisé** par la contribution au plan, le risque et l'effort, avec la **capacité réallouée** : montée de version maintenue si elle est un préalable, mais découpée ou étalée ; renouvellement des postes revu à six ans ; capacité ouverte dès 2029 pour l'outil de dimensionnement et pour la convergence d'HALDREVIN ;
- des **jalons** reliés aux échéances du plan : première version de l'outil de dimensionnement en septembre 2030, HALDREVIN sur les outils du groupe fin 2030, livraison en moins de trois heures en 2031, commande en ligne à 30 % en 2032 ;
- l'**organisation** de la fonction SI (question 1.2) et les moyens en ordre de grandeur (capacité interne, recours à des prestataires), sans chiffrage détaillé ;
- une **instance d'arbitrage**, un comité stratégique du numérique présidé par la directrice générale, qui suit la trajectoire et la révise chaque année (F02 § 6 ; COBIT 2019, en appui : la gouvernance évalue, oriente et surveille) ;
- les **conditions** et les risques : sécurité, données, gouvernance de l'IA.

**Réponses tolérées**
- Lecture par le modèle SAM : perspective du potentiel concurrentiel pour l'outil de dimensionnement (la technologie porte une offre nouvelle), perspective de l'exécution de la stratégie pour l'intégration d'HALDREVIN, valorisée si elle reste appliquée au cas.
- Montée de version présentée comme un préalable à l'outil de dimensionnement et à la convergence d'HALDREVIN, si le candidat relève qu'elle ne sert aucun objectif tant qu'elle n'est pas reliée au plan.
- Orientations formulées autrement (« SI orienté installateurs », « une seule informatique », « SI sobre »), si elles couvrent les quatre objectifs.
- Trajectoire présentée comme un schéma directeur allégé, si le candidat ne se lance pas dans sa construction complète.

**Erreurs fréquentes**
- *Alignement réduit à l'adéquation technique* (« la montée de version aligne le SI ») ou *stratégie du SI réduite à une liste d'outils* (ET-06 ; `JUR-G02` ; F01 § 8).
- *Désalignements cités sans leur risque* ou sans les chiffres de l'annexe 1.2 (`JUR-T01` ; `JUR-T03`).
- *Schéma directeur confondu avec un plan de projet* ; trajectoire réduite à un calendrier de projets (ET-07).
- *IA présentée comme une opportunité sans conditions* (ET-19) ; *empreinte du SI réduite à l'électricité* (ET-12).
- *Analyse générale du marché et de la concurrence, calcul de rentabilité, chiffrage des projets* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique ; modèle SAM (Henderson et Venkatraman, 1993) | cohérence permanente, bidirectionnelle ; perspectives d'alignement, en appui | `henderson_venkatraman_1993` ; F01 § 1 | publié [V] |
| Portefeuille de projets ; schéma directeur | arbitrage par la valeur, le risque et le coût ; horizon de trois à cinq ans | F01 § 3 ; ET-07 | notion de cours |
| COBIT 2019 | gouvernance et management ; comité d'arbitrage, en appui | `cobit_2019` ; F02 § 3 et § 6 | en vigueur [V] |
| AI Act (règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744) | maîtrise de l'IA depuis le 02/02/2025, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée [V] |

---

### 1.2 – L'organisation de l'informatique du groupe (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) » ; le guide y rattache les modèles centralisé, décentralisé, fédéral et bimodal, le positionnement du DSI, du RSSI et du responsable des données, et l'analyse d'un organigramme de DSI.

**Annexes mobilisées** : annexes 1.3 (organigramme, constats, demande du président), 1.2 (portefeuille arrêté avec la direction financière, propos du DSI), 1.1 (40 personnes à la DSI, 6 chez HALDREVIN, 88 agences) et 1.8 (organisation de la fonction SI, rôles transverses, COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Quatre modèles présentés (centralisé, décentralisé, fédéral, bimodal), avec leur principe et leur limite | 0,5 |
| a-2 | Organisation actuelle caractérisée à partir de l'annexe 1.3 : trois informatiques juxtaposées (DSI centralisée organisée par technologies, informatique décentralisée de fait chez HALDREVIN, informatique parallèle du commerce en ligne), sans instance commune | 0,5 |
| a-3 | Deux modèles cibles comparés selon des critères appliqués au cas, et l'un retenu avec ses conditions (1 pt ; 0,5 si la comparaison n'est pas appliquée ou si le choix n'est pas justifié) | 1 |
| a-4 | Rattachement du DSI argumenté sur le fond (direction générale attendue), même si la recommandation réduit le périmètre du candidat | 0,5 |
| a-5 | Place d'un responsable de la sécurité des SI (rôle dédié, distinct des infrastructures, à l'échelle du groupe, avec une autorité transverse) et d'un responsable des données (rôle transverse qui fait désigner un responsable pour chaque ensemble de données) | 0,5 |

**Réponse attendue**

*Les modèles d'organisation d'une DSI* (0,5 pt)

| Modèle | Principe | Limite |
|---|---|---|
| **Centralisé** | une direction des systèmes d'information unique décide et opère pour toute l'organisation | éloignement des métiers, lenteur si elle est organisée en silos |
| **Décentralisé** | chaque entité gère son informatique | redondances, hétérogénéité, sécurité inégale |
| **Fédéral** | une direction centrale fixe la gouvernance, l'architecture, la sécurité et le socle commun ; des équipes locales servent les besoins locaux | coordination exigeante, rôles à écrire |
| **Bimodal** | un mode stable (fiabilité du cœur du SI) et un mode exploratoire (innovation rapide) **au sein de la même DSI** | risque d'une informatique « à deux vitesses » et de tensions entre les deux modes |

(annexe 1.8 ; F01 § 4)

*L'organisation actuelle* (0,5 pt)

DORMENAC juxtapose, sans l'avoir choisi, **trois informatiques** :
- une **DSI centralisée** de 40 personnes pour DORMENAC Distribution, **organisée par technologies** (infrastructures, études, exploitation, assistance) : une agence qui signale un problème de prix peut être renvoyée d'une équipe à l'autre ; rattachée depuis 2015 à la direction financière, dont elle sert d'abord les priorités ;
- une **informatique décentralisée de fait** chez HALDREVIN : 6 personnes rattachées au dirigeant de la filiale, avec leur progiciel, leur salle et leurs priorités, sans règle commune ;
- une **informatique parallèle** de la direction commerciale : l'équipe du commerce en ligne (8 personnes) choisit ses outils et son prestataire, fait développer les échanges avec le progiciel, et la DSI l'apprend après coup.

S'y ajoutent une **sécurité en cumul** (« en plus de son poste »), **aucun rôle sur les données** et **aucune instance** qui arbitre entre ces acteurs : la fonction SI a une gestion courante, pas de gouvernance (COBIT 2019, en appui ; F02 § 2).

*Deux modèles cibles comparés et le modèle retenu* (1 pt)

| Critère | Modèle fédéral (DSI de groupe qui fixe les règles ; HALDREVIN et le commerce en ligne gardent leurs équipes) | DSI de groupe unique, bimodale, organisée par domaines métiers |
|---|---|---|
| **Intégration et cohérence** (objectif 3, demande du président) | partielle : deux équipes restent hors de la DSI ; « deux informatiques » demeurent, sous des règles communes | forte : une seule DSI, un seul portefeuille, des règles d'architecture et de sécurité communes ; l'équipe d'HALDREVIN conduit la convergence de la filiale |
| **Rapidité d'innovation** (objectifs 1 et 2 : outil de dimensionnement, commande en ligne) | conservée pour le commerce en ligne, mais rien n'est prévu pour l'outil de dimensionnement | assurée par un **mode exploratoire** : une équipe produit du numérique (commerce en ligne et outil de dimensionnement), co-pilotée avec la direction commerciale, aux mises à jour fréquentes |
| **Proximité des agences et des métiers** | proximité de la filiale conservée | à organiser : DSI organisée par **domaines** (agences et négoce, logistique et livraisons, numérique et services aux installateurs, fonctions support) plutôt que par technologies, avec un interlocuteur par domaine ; équipe d'HALDREVIN maintenue comme relais de proximité des 18 agences pendant la convergence |
| **Risque principal** | informatique parallèle légitimée, convergence d'HALDREVIN retardée | DSI « à deux vitesses » si les deux modes ne partagent pas les mêmes règles |

**Modèle retenu : une DSI de groupe unique, bimodale et organisée par domaines métiers.** Le modèle fédéral convient à des filiales qui restent autonomes ; or le plan veut qu'HALDREVIN travaille avec les mêmes processus et outils fin 2030. Conditions : une charte des rôles écrite ; un portefeuille unique arbitré par un comité stratégique du numérique présidé par la directrice générale ; l'équipe du commerce en ligne et celle d'HALDREVIN rejoignent la DSI, avec un calendrier de transition ; le mode exploratoire partage l'architecture, la sécurité et les règles de données du mode stable (F01 § 4 ; F02 § 6).

*Le rattachement du directeur des systèmes d'information* (0,5 pt)

Le DSI devrait être **rattaché à la directrice générale** et siéger au comité de direction. Le SI porte désormais la stratégie commerciale du groupe (objectifs 1 et 2) ; rattaché à la direction financière, il a donné 10 % de sa capacité aux projets de celle-ci et aucune aux objectifs commerciaux, et il ignore le plan (F01 § 4). Le candidat argumente sur le fond, même si sa recommandation lui retire le DSI : la direction financière garde son rôle dans le comité stratégique du numérique (moyens, arbitrages, contrôle des dépenses du SI) et reste un client de la DSI comme les autres directions.

*Un responsable de la sécurité et un responsable des données* (0,5 pt)

- **Responsable de la sécurité des systèmes d'information** : un rôle **dédié**, à l'échelle du **groupe** (HALDREVIN comprise), et non plus un cumul avec les infrastructures, où il contrôlerait son propre travail ; placé auprès de la direction générale (ou d'une fonction des risques), avec une autorité fonctionnelle sur les équipes de la DSI et un accès direct au comité de direction (annexe 1.8 ; ET-15). Ses mesures relèvent d'un autre travail.
- **Responsable des données** : un rôle **transverse**, placé auprès de la direction générale, qui veille à ce que chaque ensemble de données ait un responsable dans les directions (prix nets des clients, tarifs négociés avec les fabricants, données des livraisons) ; ni les principes ni les instances de la gouvernance des données ne sont attendus ici.

**Réponses tolérées**
- Modèle fédéral retenu **à titre transitoire**, jusqu'à la convergence d'HALDREVIN fin 2030, puis intégration dans une DSI unique, s'il est justifié par le calendrier de la convergence.
- Comparaison d'autres modèles (centralisé simple contre bimodal), si les critères sont appliqués au cas et si le choix est justifié.
- DSI maintenu auprès du directeur administratif et financier, à condition qu'il siège au comité de direction et que le portefeuille soit arbitré par un comité présidé par la directrice générale, si le candidat l'argumente.
- Responsable de la sécurité rattaché au DSI, à condition d'un accès direct à la direction générale et d'une séparation nette d'avec les infrastructures ; responsable des données rattaché à la DSI ou à la direction commerciale, si son rôle transverse est garanti.

**Erreurs fréquentes**
- *Fédéral confondu avec décentralisé* ; *bimodal confondu avec un « hybride entre interne et externe »* (F01 § 8).
- *Organisation recommandée sans les faits de l'annexe 1.3* (trois équipes, organisation par technologies, sécurité en cumul) (`JUR-G05` ; `JUR-T03`).
- *Responsable de la sécurité confondu avec un technicien des infrastructures* ou subordonné à ceux qu'il contrôle (ET-15).
- *Plaidoyer pour garder le DSI*, sans argument tiré du cas ; *gestion des compétences ou droit du travail* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles d'organisation de la DSI ; rôle et rattachement du DSI | centralisé, décentralisé, fédéral, bimodal ; rattachement à la direction générale | F01 § 4 et § 8 | notion de cours |
| Responsable de la sécurité des SI | rôle distinct, autorité transverse | ET-15 | notion de cours |
| Gouvernance et management ; comitologie | comité stratégique du numérique, portefeuille unique | F02 § 2 et § 6 | notion de cours |
| COBIT 2019 | distinction gouvernance et management, en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |

---

### 1.3 – Les impacts du traitement automatisé des factures des fournisseurs (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers » ; le guide y rattache l'évolution des métiers (de la production à la supervision), les compétences, la responsabilité en cas d'erreur et la piste d'audit. Limite : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (situation, projet, essai, propos du service et des acheteurs), 1.1 (plateforme agréée depuis 2026, progiciel de négoce) et 1.8 (piste d'audit, intelligence artificielle, facturation électronique).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Impacts d'une nouvelle architecture présentés : organisationnels (tâches, rôles, contrôles, compétences), juridiques (responsabilité, preuve, contrats, données), comptables (fiabilité de l'information, contrôle interne, piste d'audit), appliqués à la chaîne plateforme agréée – module – progiciel | 0,5 |
| a-2 | Évolution de deux métiers tirée de l'annexe 1.4 (comptables des fournisseurs, acheteurs ; ou magasiniers, trésorerie) et compétences qu'elle demande (0,5 par métier) | 1 |
| a-3 | Responsabilité en cas d'erreur du module : le groupe reste responsable envers les fabricants ; recours contre l'éditeur selon le contrat ; propriétaire du module et règles approuvées en interne ; contrôle humain ; IA non infaillible (essai : 9 000 €, tarif de 2028) | 0,5 |
| a-4 | Trois conditions d'une piste d'audit fiable, reliées à l'essai (0,5 pour trois ; 0 pour moins) | 0,5 |

**Réponse attendue**

*Les impacts d'une nouvelle architecture sur les métiers* (0,5 pt)

Une nouvelle architecture ne change pas seulement les outils : elle **redistribue le travail et les responsabilités** (F13 § 2 ; `JUR-D03`).
- **Organisationnels** : tâches automatisées, tâches nouvelles (supervision, traitement des exceptions), rôles et contrôles redéfinis, compétences nouvelles, résistances à accompagner.
- **Juridiques**, en principe : qui répond d'une erreur, comment prouver une décision, ce que garantit le contrat avec l'éditeur, quelles données personnelles sont traitées.
- **Comptables**, en principe : fiabilité de l'information (dettes envers les fournisseurs, paiements), contrôle interne, séparation des tâches, piste d'audit.

En l'espèce, la chaîne relie la **plateforme agréée** (factures reçues dans un format structuré depuis 2026, préalable à l'automatisation), un **module d'apprentissage automatique** qui rapproche, valide sous un seuil et met en paiement, et le **progiciel de négoce** (commandes, réceptions, tarifs négociés). Le module apprend de l'historique : il prédit qu'une facture est conforme, il peut se tromper (annexe 1.8 ; F13 § 1).

*L'évolution de deux métiers et les compétences* (1 pt)

| Métier | Aujourd'hui | Avec le module | Compétences demandées |
|---|---|---|---|
| **Comptables des fournisseurs** (douze) | rapprochement de chaque facture (environ 40 000 par mois), traitement des écarts, mise en paiement | de la **production** à la **supervision** : traitement des seules exceptions, contrôle par sondage des factures validées par le module, analyse des écarts récurrents par fabricant, explication des paiements aux fabricants et traitement des contestations, propositions d'ajustement des règles ; l'inquiétude exprimée (« à quoi je sers ? ») appelle un rôle redéfini et une association au projet (F05 § 7) | analyse des écarts et des données ; compréhension du fonctionnement et des limites du module (maîtrise de l'IA, AI Act, en principe) ; contrôle interne ; relation avec les fabricants |
| **Acheteurs** (direction des achats) | négociation des tarifs, saisie « quand nous avons le temps » | les tarifs négociés deviennent la **donnée qui déclenche le paiement** : un tarif saisi en retard fait payer un prix faux (tarif de 2028 encore appliqué en 2029, faute de saisie du nouveau) ou bloque des factures justes ; ils traitent les écarts de prix avec les fabricants | rigueur de la donnée tarifaire (saisie avant la première facture, dates de validité) ; suivi des écarts signalés par le module |

Autres métiers admis : **magasiniers des agences et de la plateforme** (la réception enregistrée à temps et juste devient une condition du paiement) ; **trésorerie** (paiements automatiques à l'échéance, à surveiller).

*La responsabilité en cas d'erreur du module* (0,5 pt)

- Le module est un **outil** : envers les fabricants, c'est **DORMENAC Distribution** qui répond de ses paiements (facture de 300 lignes payée avec 9 000 € d'écart ; factures du fabricant de chauffe-eau payées en retard). Le groupe ne peut pas opposer au fabricant que « le module s'est trompé ».
- Son **recours contre l'éditeur** dépend du contrat (performances annoncées, traitement des erreurs, explication des décisions, sort des données) : à vérifier avant la généralisation, sans analyse juridique.
- En interne, la responsabilité se **désigne** : un propriétaire du module (la responsable de la comptabilité des fournisseurs), des règles et un seuil **approuvés** par la direction administrative et financière, un **contrôle humain** maintenu. L'erreur des 9 000 € vient d'un choix humain de paramétrage (seuil par ligne, sans plafond par facture) ; celle du chauffe-eau, d'une donnée tarifaire périmée (tarif de 2029 non saisi) : l'IA n'est **pas infaillible** et apprend d'un historique qui contient lui-même des erreurs (F13 § 3).

*Trois conditions d'une piste d'audit fiable* (0,5 pt)

1. **Un chaînage complet** de chaque paiement à sa facture reçue par la plateforme agréée, à la commande, à la réception et au **tarif négocié en vigueur** à la date de la commande, dans les deux sens (annexe 1.8).
2. **Des décisions du module traçables et explicables** : pour chaque facture, un journal horodaté et non modifiable de qui ou de quel traitement a validé, avec quelle règle, quel seuil, quel tarif et quelle version du module ; c'est ce qui manque pour expliquer au fabricant de chauffe-eau pourquoi certaines de ses factures ont été validées et d'autres rejetées.
3. **Des règles documentées et contrôlées** : seuil et règles écrits, approuvés et modifiés selon une procédure, avec séparation des tâches (celui qui paramètre le module n'est pas celui qui met en paiement) ; seuil fixé aussi par facture, en cumul ; contrôles par sondage des validations automatiques ; conservation des données et des journaux.

Ces conditions servent la fiabilité de l'information financière et le contrôle interne, en principe ; aucune écriture, aucune règle comptable et aucune règle fiscale ne sont attendues.

**Réponses tolérées**
- Impacts présentés par acteur plutôt que par nature, s'ils couvrent les dimensions organisationnelle, juridique et comptable.
- Remarque sur le taux annoncé (80 %) et le taux de l'essai (70 %) : trois fabricants et deux mois ne suffisent pas à garantir le résultat.
- Mention des données personnelles des interlocuteurs des fournisseurs (RGPD, en principe) ou de la maîtrise de l'IA du personnel (AI Act, en principe).
- Autres conditions de la piste d'audit (réceptions enregistrées à temps, données des tarifs historisées), si elles sont reliées à l'annexe 1.4.

**Erreurs fréquentes**
- *Impacts réduits à la technique* (« le module se branche sur la plateforme ») sans les métiers (`JUR-T03` ; limite du programme).
- *IA présentée comme infaillible*, sans contrôle humain ni contestation possible (`JUR-D06`).
- *« L'erreur vient de l'éditeur, la responsabilité aussi »* (F04 § 7).
- *IA générative confondue avec l'apprentissage automatique* (ET-09).
- *Écritures, règles comptables, règles fiscales, calendrier de la réforme ou droit du travail* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Effets de l'IA sur les métiers | de la production à la supervision, compétences, validation humaine | F13 § 1, § 2 et § 3 ; `JUR-D03` | notion de cours |
| AI Act (règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744) | maîtrise de l'IA du personnel, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée [V] |
| Facturation électronique | factures échangées par des plateformes agréées, format structuré, en principe | `facturation_electronique_fr` ; `facturation_electronique_pa` | en vigueur [S] |
| Conduite du changement | rôles redéfinis, accompagnement | F05 § 7 | notion de cours |

---

### 1.4 – Le contrat de la plateforme de commerce en ligne (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD » ; le guide y rattache « SLA et OLA, pénalités, confidentialité, réversibilité et portabilité, sous-traitant au sens de l'art. 28 RGPD, localisation des données ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du projet de contrat, engagement de la DSI envers les agences), 1.2 (commande en ligne : 18 % puis 30 % du chiffre d'affaires), 1.3 (équipe du commerce en ligne hors de la DSI) et 1.8 (niveaux de service, contrat de services numériques, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Points protecteurs d'un contrat SaaS présentés, puis trois points du projet à renégocier, chacun avec son risque et le principe de la clause à obtenir (1 pt : présentation et trois points complets, avec risque et clause ; 0,5 : présentation et deux points, ou trois points sans présentation ; 0 en deçà) | 1 |
| a-2 | Articulation du SLA de l'éditeur avec l'engagement de la DSI envers les agences : engagement de l'éditeur adossé aux heures et aux délais promis aux agences, accord interne (OLA) entre l'assistance et l'équipe qui tient le contrat, point d'entrée unique | 0,5 |

**Réponse attendue**

*Les points d'un contrat SaaS qui protègent le client et trois points à renégocier* (1 pt)

En mode SaaS, le client ne détient pas l'outil : ses garanties tiennent au contrat, et il **reste responsable** de ses données, de ses accès et de ses usages (F03 § 5.2 ; F04 § 7). Un contrat protecteur prévoit : un **SLA** mesurable (disponibilité sur les heures utiles, délais de prise en charge et de rétablissement, horaires du support), contrôlable par le client et assorti de **pénalités** effectivement dissuasives ; la **confidentialité** et la sécurité des données ; un contrat qui encadre le **traitement des données personnelles** par l'éditeur pour le compte du client ; la **localisation** des données et l'autorisation préalable des **sous-traitants** ; la **réversibilité** et la **portabilité** ; un droit d'audit (annexe 1.8 ; F04 § 3 et § 4).

Trois points à renégocier (parmi ceux-ci) :

| Point du projet (annexe 1.5) | Risque pour le groupe | Principe de la clause à obtenir |
|---|---|---|
| **Disponibilité et pénalités** : 98 % « hors de la plage de maintenance quotidienne de 7 h à 12 h », pénalité plafonnée à 800 € par mois, support de 9 h à 17 h en semaine | aucun engagement aux heures de pointe : 40 % des commandes en ligne passent entre 7 h et 10 h, les agences ouvrent à 7 h et le samedi ; une pénalité de 800 € n'incite pas l'éditeur à protéger un canal d'environ 100 M€ de ventes par an | disponibilité mesurée sur les heures d'ouverture et de commande, maintenance hors de ces heures, délai de rétablissement garanti, support joignable aux heures des agences, rapport mensuel contrôlable par le groupe, pénalités proportionnées et appliquées |
| **Hébergement et données personnelles** : sous-traitant hors de l'Union européenne, changeable sans information ; aucune clause sur le traitement des données personnelles | données des installateurs, de leurs salariés et des adresses des chantiers transférées et traitées sans garanties, alors que le groupe en reste responsable (RGPD, en principe) | un contrat qui encadre le traitement pour le compte du groupe (instructions, sécurité, autres prestataires soumis à son accord, aide en cas de violation, sort des données en fin de contrat, audit) ; hébergeur nommé, lieu déclaré, de préférence dans l'Union européenne ; information préalable de tout changement, que le groupe peut refuser ; hors de l'Union, seulement avec les garanties prévues par le règlement (F15 § 5 et § 7) |
| **Réversibilité** « sur demande », sans format ni délai | dépendance sur le canal qui doit porter 30 % du chiffre d'affaires en 2032 : comptes, historique des commandes et prix nets impossibles à reprendre sans rupture | plan de réversibilité : restitution de toutes les données et de leur historique dans un format ouvert et documenté, délai fixé, assistance de l'éditeur, maintien du service pendant la transition, essai de restitution, suppression attestée ensuite (F03 § 5.3 ; F04 § 4) |
| **Confidentialité des prix nets** : aucune clause | fuite des conditions négociées avec les 31 000 clients ; l'article 11 dit à qui sont les données, pas comment elles sont protégées | engagement de confidentialité et de sécurité, accès limités aux personnes habilitées, notification sans délai de tout incident, droit d'audit |

*L'articulation avec l'engagement de la DSI envers les agences* (0,5 pt)

La DSI promet aux agences une prise en charge en moins de 30 minutes et un rétablissement en moins de 4 heures, de 7 h à 18 h en semaine et le samedi matin ; elle ne peut tenir cette promesse pour le site que si :
- le **SLA de l'éditeur y est adossé** : mêmes plages horaires (samedi compris), délai de rétablissement plus court que les 4 heures promises aux agences, support joignable pendant ces heures ;
- un **accord interne (OLA)** fixe qui fait quoi entre l'assistance de la DSI, point d'entrée unique des agences, et l'équipe qui tient le contrat (aujourd'hui l'équipe du commerce en ligne) : transmission immédiate de l'incident, signalement à l'éditeur dans un délai fixé, suivi du rétablissement, escalade, information des agences ; un simple courriel ne suffit pas ;
- l'assistance a un **accès** au support de l'éditeur et à l'état de la plateforme, et la disponibilité est **mesurée par le groupe** (F04 § 3 et § 5 ; ET-22).

**Réponses tolérées**
- Autres points retenus parmi les quatre ou regroupés autrement (hébergement et données personnelles séparés), si chacun porte son risque et sa clause.
- Valeurs cibles proposées librement (99,5 % ou plus sur les heures utiles, rétablissement en deux heures), si elles sont justifiées par les heures des agences et des commandes.
- Mention d'un comité de suivi du contrat ou d'une clause d'audit.

**Erreurs fréquentes**
- *SLA et OLA confondus* ; SLA sans mesure contrôlable ni conséquence (ET-22 ; F04 § 7).
- *Externalisation présentée comme un transfert de responsabilité* (« c'est l'éditeur qui répond des données ») (`JUR-A05` ; `JUR-G11`).
- *Article 11 jugé suffisant* (« les données restent la propriété du client ») ; réversibilité oubliée (F03 § 7).
- *Analyse juridique des clauses, rôle juridique de chaque partie au regard du RGPD, négociation, procédure de choix d'un prestataire* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| SLA, OLA, pénalités | engagement mesurable et accord interne | F04 § 3 ; ET-22 | notion de cours |
| ITIL | gestion des niveaux de service, en principe | `itil` ; F02 § 5 | en vigueur [V] |
| Clauses critiques, réversibilité et portabilité | plan de réversibilité, confidentialité, sous-traitance, localisation | F04 § 4 ; F03 § 5.3 | notion de cours |
| RGPD | contrat avec un prestataire qui traite des données pour le compte d'un organisme ; transferts hors de l'Union, en principe | `rgpd` ; F15 § 5 et § 7 | en vigueur [V] |

---

### 1.5 – Le cahier des charges de l'outil de dimensionnement (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique » ; le guide y rattache la structure du cahier des charges, l'expression des besoins, la priorisation (MoSCoW) et le rôle des utilisateurs. Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (objet, délai, besoins B1 à B12), 1.2 (cibles de l'objectif 1, aucune capacité affectée), 1.1 (progiciel de négoce, technico-commerciaux) et 1.8 (cahier des charges et MoSCoW, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Structure d'un cahier des charges fonctionnel (contexte, objectifs, périmètre, acteurs, processus, exigences priorisées, règles de gestion, contraintes, critères d'acceptation) et technique (exigences non fonctionnelles, interfaces, environnement) ; rôle des utilisateurs dans l'expression et la validation | 0,5 |
| a-2 | Quatre besoins exprimés comme des solutions (B2, B4, B6, B8) reformulés en besoins fonctionnels (0,5 pour quatre ; 0 pour moins de trois) | 0,5 |
| a-3 | Deux exigences non fonctionnelles vérifiables (mobilité sans réseau, temps de réponse, intégration au progiciel de négoce, protection des données) | 0,5 |
| a-4 | Six besoins classés selon MoSCoW, chaque classement justifié par le délai de septembre 2030, la valeur pour l'installateur ou un risque | 0,5 |

**Réponse attendue**

*La structure du cahier des charges et le rôle des utilisateurs* (0,5 pt)

Le cahier des charges exprime le **besoin** (ce que l'outil doit permettre, et pourquoi) et les **contraintes**, sans imposer la solution ; chaque exigence est vérifiable (annexe 1.8 ; F05 § 3).
- **Partie fonctionnelle** : contexte et enjeux (objectif 1 du plan) ; objectifs mesurables ; périmètre (inclus et exclus de la première version) ; acteurs (technico-commerciaux, installateurs, agences, direction de l'offre) ; processus cibles (dimensionner, chiffrer, commander, préparer le chantier) ; exigences fonctionnelles priorisées (MoSCoW) ; règles de gestion ; volumes ; contraintes (délai, protection des données) ; critères d'acceptation.
- **Partie technique** : exigences non fonctionnelles (mobilité, fonctionnement sans réseau, temps de réponse, sécurité), interfaces avec le progiciel de négoce, environnement (tablettes, site en ligne), exploitabilité et réversibilité.
- **Rôle des utilisateurs** : la maîtrise d'ouvrage (direction commerciale et direction de l'offre) rédige avec eux ; technico-commerciaux et installateurs, **utilisateurs clés**, expriment leurs besoins en ateliers, valident les exigences reformulées sur des maquettes et participent à la recette ; la DSI, maîtrise d'œuvre, garantit la faisabilité (F05 § 1).

*Quatre besoins reformulés* (0,5 pt)

| Besoin exprimé comme une solution | Besoin fonctionnel reformulé |
|---|---|
| **B2** – « Un bouton pour importer le plan de la maison en photo » | Recueillir les dimensions et la configuration des pièces du logement sans ressaisie fastidieuse, à partir des documents dont dispose l'installateur |
| **B4** – « Comme le logiciel du fabricant X, avec ses menus déroulants » | Guider pas à pas la saisie d'un dimensionnement, avec des valeurs proposées et contrôlées, pour qu'un technico-commercial ou un installateur l'utilise sans formation longue |
| **B6** – « Le devis en PDF dans ma boîte mail » | Mettre à la disposition de l'installateur, dès qu'il est établi, un devis qu'il peut conserver, modifier et remettre au particulier |
| **B8** – « Un bouton pour envoyer la commande au comptoir » | Transformer un devis accepté en commande dans le progiciel de négoce, sans ressaisie, avec le choix entre retrait en agence et livraison sur le chantier |

*Deux exigences non fonctionnelles vérifiables* (0,5 pt)

- **Mobilité sans réseau** (d'après B3) : l'outil fonctionne sur les tablettes des technico-commerciaux sans connexion ; les dimensionnements réalisés hors réseau sont synchronisés automatiquement au retour du réseau. Vérification : en recette, un dimensionnement complet réalisé dans un sous-sol sans réseau est retrouvé intact dans le progiciel après synchronisation.
- **Temps de réponse** (d'après B7) : le résultat d'un dimensionnement s'affiche en moins de dix secondes dans au moins 95 % des cas, sur une tablette connectée par le réseau mobile. Vérification : mesure sur un jeu de dimensionnements types en recette.
- Autres exigences admises : **intégration** (d'après B11 : articles, prix nets et disponibilités lus dans le progiciel de négoce, sans fichier intermédiaire, à jour au moins chaque jour) ; **protection des données** (ne collecter sur les particuliers que les données nécessaires au dimensionnement et au devis, accès limités ; RGPD, en principe ; F15 § 4).

*Six besoins classés selon MoSCoW* (0,5 pt)

La première version doit être prête en septembre 2030 et aucune capacité n'est encore affectée : le classement isole ce qui est indispensable à un premier service utile.

| Classe | Besoins (exemple de classement) | Justification |
|---|---|---|
| **Must** (indispensable) | B1 – calcul de la puissance | cœur du service de dimensionnement (objectif 1) |
| | B5 – prix nets et disponibilité dans l'agence | sans eux, le devis n'a pas de valeur pour l'installateur, ni de lien avec la vente |
| | B11 – articles et prix issus du progiciel | condition de devis justes ; un fichier à part se périme |
| **Should** (important) | B10 – accessoires proposés | devis complet et chantier mieux préparé, mais l'outil reste utile sans |
| **Could** (souhaitable) | B9 – logo de l'installateur | confort commercial, sans effet sur le dimensionnement |
| **Won't** (exclu de cette version) | B12 – montant des aides publiques | règles qui changent souvent et engagent la responsabilité du groupe ; hors du périmètre d'une première version |

Classements admis s'ils sont justifiés : B8 reformulé en *Must* ou en *Should* ; B2 en *Won't* (complexité, délai) ; B3 et B7 traités comme exigences non fonctionnelles *Must*.

**Réponses tolérées**
- Autres reformulations, si elles expriment le besoin sans imposer la solution ; ajout d'un critère d'acceptation, valorisé.
- Classement MoSCoW différent, si chaque classement est justifié par le délai, la valeur pour l'installateur ou un risque.
- Rôle de maîtrise d'ouvrage confié à la seule direction commerciale, si les installateurs et les technico-commerciaux restent associés à l'expression et à la validation.

**Erreurs fréquentes**
- *Besoins reformulés en d'autres solutions* (« une application avec un formulaire ») ; *exigences non vérifiables* (« un outil rapide et simple ») (F05 § 3).
- *Tous les besoins en Must* ; MoSCoW sans justification (F05 § 3).
- *Maîtrise d'ouvrage et maîtrise d'œuvre inversées* ; utilisateurs consultés seulement à la recette (ET-32).
- *Chiffrage du projet, choix d'une solution ou d'une méthode de projet, règles des aides à la rénovation énergétique* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cahier des charges ; MoSCoW | parties fonctionnelle et technique, exigences vérifiables, priorisation | F05 § 3 | notion de cours |
| Acteurs du projet | maîtrise d'ouvrage, maîtrise d'œuvre, utilisateurs clés | F05 § 1 ; ET-32 | notion de cours |
| Protection des données dès la conception | minimisation des données des particuliers, en principe | F15 § 4 ; `rgpd` | en vigueur [V] |

---

### 1.6 – La gouvernance des fiches de solutions de l'assistance technique (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) » ; le guide y rattache les rôles, la politique de mise à jour et les indicateurs d'usage et de qualité d'une base de connaissances. Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. »

**Annexes mobilisées** : annexes 1.7 (assistance, base de fiches, constats), 1.1 (rachat d'HALDREVIN, fabricants) et 1.8 (gouvernance d'un dispositif de connaissances, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Composantes de la gouvernance présentées (rôles, règles, indicateurs, animation ; démarche qui ne se réduit pas à un outil) et rôles attribués à des acteurs du cas (sponsor, responsable, référents par domaine, contributeurs, DSI) | 0,5 |
| a-2 | Politique de mise à jour : propriétaire et date de révision de chaque fiche, validation avant publication, événements déclencheurs tirés de l'annexe 1.7, revue périodique et retrait, rattrapage priorisé | 0,5 |
| a-3 | Deux indicateurs, l'un d'usage et l'autre de qualité, reliés aux constats, dont au moins un complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Les composantes de la gouvernance et les rôles* (0,5 pt)

**Gouverner** un dispositif de connaissances, c'est fixer qui en répond, qui produit, qui valide et qui anime, selon quelles règles de publication, de mise à jour et de retrait, et le piloter par des indicateurs d'usage et de qualité ; c'est une démarche qui associe outils, processus et culture, et non le choix d'un outil (annexe 1.8 ; F06 § 2.2 ; ET-21). Aujourd'hui, la base n'a ni responsable, ni validation, ni date de révision, ni mesure.

| Rôle | Titulaire proposé | Responsabilités |
|---|---|---|
| **Sponsor** | le directeur commercial, M. Stéphane CORVALEC (ou la direction de l'offre) | répond du dispositif ; relie l'assistance à l'objectif 1 du plan ; arbitre les moyens |
| **Responsable du dispositif** | M. Romain PELVARDIN, responsable de l'assistance technique | fixe le modèle de fiche et les règles ; organise le rattrapage et les revues ; suit les indicateurs ; anime les conseillers |
| **Référents par domaine** | génie climatique : les deux techniciens venus d'HALDREVIN ; électricité et plomberie : un conseiller expert désigné pour chacun | valident toute fiche de leur domaine avant publication ; en sont propriétaires ; la révisent |
| **Contributeurs** | les douze conseillers, les technico-commerciaux | proposent une fiche ou signalent une erreur ; transforment en fiche la réponse obtenue d'un collègue |
| **Direction des systèmes d'information** | M. Yannick SORVANDE et son équipe | accès à la fiche depuis l'outil de suivi des appels ; historique des versions ; alertes de révision ; statistiques de consultation |

*La politique de mise à jour* (0,5 pt)

- **Chaque fiche** a un propriétaire (le référent du domaine), une date de validation et une date de révision ; aucune fiche n'est publiée sans validation.
- **Événements déclencheurs** : changement de gamme ou de codes d'erreur annoncé par un fabricant (cas de la pompe à chaleur renouvelée en 2028) ; retour d'un installateur ou second déplacement chez un particulier ; question sans fiche, traitée en appelant un collègue (la réponse devient une fiche).
- **Revue et retrait** : revue annuelle de chaque fiche ; fiches des modèles retirés archivées et signalées.
- **Rattrapage priorisé** : d'abord les fiches du fabricant qui a renouvelé sa gamme, puis le génie climatique (60 % des appels) ; en électricité (30 % des appels), les 150 notes éparses sont reprises en fiches validées (externalisation puis combinaison, au sens du modèle SECI ; F06 § 1) ; le savoir du technicien qui part en 2030 est recueilli avant son départ (binômes, entretiens).
- **Appropriation** : consulter la base avant d'appeler un collègue devient la règle, et chaque contribution est reconnue (F06 § 2.3).

*Deux indicateurs de pilotage* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Usage : part des appels techniques traités avec la consultation d'une fiche** | appels techniques au cours desquels une fiche a été consultée / appels techniques du mois × 100 | outil de suivi des appels rapproché des journaux de consultation de la base | mensuelle | au moins 60 % fin 2030 (aujourd'hui non mesuré) | apprentissage |
| **Qualité : part des fiches publiées validées depuis moins de douze mois** | fiches publiées dont la dernière validation date de moins de douze mois / fiches publiées × 100 | base des fiches (dates de validation) | mensuelle | 100 % fin 2030 pour le génie climatique et l'électricité (aujourd'hui aucune fiche n'est datée) | processus |

Les journaux de consultation portent sur des salariés : ils sont agrégés et utilisés seulement pour piloter le dispositif (RGPD, en principe).

**Réponses tolérées**
- Autres titulaires (direction de l'offre comme sponsor, fabricants comme contributeurs pour leurs notes techniques), si une seule personne répond de chaque fiche et si validation et mise à jour sont distinguées.
- Autres indicateurs : nombre de seconds déplacements chez un particulier imputables à une fiche erronée (cible nulle, axe client) ; part des appels résolus dès le premier appel ; part des questions sans fiche transformées en fiche dans le mois ; un seul indicateur complet suffit pour la note maximale si le second est relié aux constats.
- Mention du modèle SECI en appui, si la réponse reste centrée sur la gouvernance.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil* (« il suffit d'acheter une nouvelle base ») (ET-21 ; limite du programme).
- *Rôles sans responsabilités* ou un seul administrateur qui fait tout (`JUR-T01`).
- *Indicateurs génériques* (« nombre de fiches ») ou incomplets (ET-18 ; `JUR-A02`).
- *Choix d'un produit, gestion des compétences des conseillers* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance des dispositifs de connaissances | rôles, règles, indicateurs | F06 § 2.2 ; ET-21 | notion de cours |
| Appropriation | intégration au flux de travail, reconnaissance | F06 § 2.3 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi, 1995) | externalisation et combinaison des savoirs, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
| RGPD | journaux de consultation des salariés, en principe | `rgpd` | en vigueur [V] |
