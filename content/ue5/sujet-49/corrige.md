# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 49

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner, organiser et outiller le système d'information du groupe | 14 | 1.1 à 1.6 | `exercices/ex145_strategie_cap_chantier_organisation_dsi_factures_fournisseurs_contrat_saas_cahier_charges_assistance_technique` |
| 2 – Architecturer, analyser et gouverner les données et piloter la performance logistique | 12 | 2.1 à 2.4 | `exercices/ex146_architectures_donnees_produits_pilote_agences_gouvernance_donnees_revue_tableau_logistique` |
| 3 – Auditer, sécuriser et rendre responsable le système d'information | 14 | 3.1 à 3.5 | `exercices/ex147_audit_stocks_agences_prix_derogatoires_risques_distributeur_confiance_hebergement_responsable` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER, ORGANISER ET OUTILLER LE SYSTÈME D'INFORMATION DU GROUPE (14 points)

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

---

## DOSSIER 2 – ARCHITECTURER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE LOGISTIQUE (12 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les architectures des données du groupe | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 4 |
| 2.2 Le diagnostic du pilote d'agences | `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 3,5 |
| 2.3 La gouvernance stratégique de la donnée | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 2 |
| 2.4 La revue du tableau de bord de la logistique | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2,5 |
| **Dossier 2 – Architecturer, analyser et gouverner les données et piloter la performance logistique** |  | **12** |

Répartition indicative : connaissances (quatre architectures orientées données comparées selon quatre critères ; règles de choix d'une représentation et biais ; composantes d'une gouvernance stratégique de la donnée ; revue d'un dispositif de pilotage et roue de Deming) environ 2,75 points (les items 2.1-1, 2.2-1 et 2.4-1, la moitié de l'item 2.3-1) ; analyse des annexes et recommandations environ 9,25 points, soit 77 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les architectures des données du groupe (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », entrepôt de données, lac de données, architecture hybride (*lakehouse*) et référentiel de données maîtres définis et comparés selon quatre critères imposés, une architecture retenue pour chacun de trois besoins (référentiel des produits, analyse des ventes et des marges sur cinq ans, données des opérations logistiques), articulation et ordre de mise en place. Limites : aucun nom de produit ni de logiciel, aucun modèle de données, aucune requête, aucun détail technique des échanges, aucune option d'hébergement, aucun chiffrage du projet ; ni l'alignement du portefeuille, ni l'organisation de la DSI, ni l'outil de dimensionnement (dossier 1) ; ni l'audit des stocks, ni l'hébergement (dossier 3).

**Annexes mobilisées** : annexe 2.1 (140 000 références dans le progiciel de négoce ; 45 000 chez HALDREVIN, dont 36 000, soit 80 %, communes sous d'autres codes et 9 000, soit 20 %, arrêtées ; 650 fabricants, dont 150 dans un format commun et 500 en tableurs ou catalogues ; 8 000 fiches créées ou modifiées par mois ; 42 000 fiches, soit 30 %, sans poids ni dimensions ; 6 millions de lignes de vente par an, 30 millions sur cinq ans ; outil décisionnel limité à deux mois et au seul progiciel de négoce ; huit jours d'extractions par mois ; 3 millions d'événements des automates, environ 150 000 positions, 1 500 preuves de livraison et 2 000 photos de chantier par jour ; analyses encore inconnues) ; annexe 1.1 (deux progiciels, outil décisionnel, plateforme automatisée depuis 2026, objectifs 2 et 3 de « Cap Chantier 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Quatre architectures définies et comparées selon les quatre critères imposés (finalité, nature des données, moment où la structure est définie, exigences de gouvernance) | 1,5 |
| 2 | Une architecture retenue pour chaque besoin, justifiée par les chiffres de l'annexe 2.1 (0,5 par besoin) : référentiel de données maîtres des produits ; entrepôt de données ; lac de données gouverné (ou architecture hybride) | 1,5 |
| 3 | Articulation des architectures (identifiant commun, alimentation de l'entrepôt et du lac, agrégats du lac vers l'entrepôt, évolution vers une architecture hybride) et ordre de mise en place justifié (référentiel en premier) | 1 |

**Réponse attendue**

**Quatre architectures orientées données, comparées selon quatre critères** (1,5 pt) (F07 § 1 et 6.2) :

| Critère | Entrepôt de données | Lac de données | Architecture hybride (*lakehouse*) | Référentiel de données maîtres |
|---|---|---|---|---|
| **Finalité** | piloter et analyser : indicateurs stables, comparables dans le temps, historiques | explorer : conserver des données brutes pour des analyses encore inconnues, y compris prédictives | servir sur une même plateforme l'exploration des données brutes et le pilotage par des indicateurs fiables | tenir une **version unique et contrôlée** des données partagées et stables (produits, clients, fournisseurs) et la diffuser à toutes les applications ; il ne produit ni historique ni analyse |
| **Nature des données** | données **structurées**, intégrées depuis plusieurs applications, nettoyées et historisées (des faits mesurés, comme les ventes, analysés selon des axes : agence, produit, client, mois) | données **brutes, hétérogènes et volumineuses** : journaux d'automates, positions, photos, documents | les deux : une zone de données brutes et une couche de données structurées et contrôlées | données de référence peu volumineuses mais **critiques**, partagées par de nombreuses applications |
| **Moment où la structure est définie** | **à l'écriture** : les données sont mises en forme avant d'être chargées | **à la lecture** : la structure est donnée au moment de l'analyse | à la lecture pour la zone brute, à l'écriture pour la couche structurée | à l'écriture, selon un **modèle de référence gouverné** et des règles de rapprochement |
| **Exigences de gouvernance** | fortes : règles de chargement, définitions communes des indicateurs, dictionnaire | **indispensables** : catalogue, finalités, responsables, durées de conservation ; sinon le lac devient un « marécage » où personne ne retrouve ni ne croit les données | celles de l'entrepôt et celles du lac, sur une même plateforme | maximales : un **propriétaire** par domaine, des **règles de qualité** et de rapprochement, un identifiant commun ; le référentiel n'a de valeur que s'il fait foi |

Le référentiel de données maîtres s'écrit en toutes lettres (*Master Data Management*), pour ne pas le confondre avec la gestion des terminaux mobiles. Ces architectures ne sont pas des substituts : elles servent des besoins différents et se complètent.

**Une architecture pour chaque besoin** (1,5 pt, 0,5 par besoin) :
- **Besoin 1 – un référentiel de données maîtres des produits.** Le problème n'est ni le volume ni l'analyse, mais l'**unicité et la qualité** d'une donnée partagée : le même produit porte deux codes et deux libellés dans les deux progiciels (36 000 références communes, 80 % du catalogue d'HALDREVIN), 9 000 références arrêtées restent actives, 42 000 fiches (30 %) n'ont ni poids ni dimensions, et 500 des 650 fabricants envoient leurs données dans des formats divers. Le référentiel attribue à chaque produit un **identifiant unique du groupe**, rapproche les deux codes, fixe une fiche de référence complète (caractéristiques techniques, poids, dimensions, famille commune) validée par un propriétaire, et la **diffuse** aux deux progiciels, au logiciel des tournées, au site de commande en ligne et à l'outil décisionnel. Il intègre les données des fabricants une fois, au lieu de les ressaisir dans chaque application, et sa charge (8 000 fiches par mois) reste modeste.
- **Besoin 2 – un entrepôt de données.** L'analyse des ventes et des marges par agence, famille de produits, client et mois sur cinq ans est un besoin de **pilotage** sur des données **structurées**, à **historiser** (30 millions de lignes sur cinq ans) et à **intégrer** depuis deux progiciels. L'outil décisionnel actuel ne lit que deux mois et un seul progiciel ; les extractions coûtent huit jours par mois et produisent des chiffres divergents. L'entrepôt, alimenté chaque nuit par les deux progiciels, donne des définitions communes (chiffre d'affaires, marge commerciale, famille) et des chiffres que toutes les directions partagent ; l'outil décisionnel s'appuie sur lui pour la restitution.
- **Besoin 3 – un lac de données gouverné.** Les données des opérations sont **brutes, hétérogènes et massives** (3 millions d'événements des automates, environ 150 000 positions, 1 500 preuves de livraison et 2 000 photos par jour, en hausse), et les **usages sont encore inconnus** (« elle ne sait pas encore quelles analyses seront utiles ») : c'est la définition d'un lac, où la structure est donnée à la lecture. Il doit être gouverné dès le départ : catalogue des données versées, finalité de chaque source, responsable, durée de conservation (les positions des chauffeurs et les photos de chantier sont des données personnelles : question 2.3).

**Articulation et ordre de mise en place** (1 pt) :
- **Le référentiel des produits fait le lien** : son identifiant commun est la clé qui permet à l'entrepôt de comparer les agences d'HALDREVIN et de DORMENAC Distribution par famille de produits, et au lac de rattacher une pesée, une livraison ou un chargement à un produit. Les données de référence circulent du référentiel vers les applications, l'entrepôt et le lac ; en sens inverse, les pesées des automates peuvent aider à compléter les poids manquants, validés par le propriétaire des fiches.
- **Le lac alimente l'entrepôt** : les données brutes restent dans le lac pour l'exploration, mais leurs agrégats utiles au pilotage (heure d'arrivée réelle des livraisons, retards par agglomération) sont chargés dans l'entrepôt, où ils rejoignent les ventes et nourrissent le tableau de bord de la logistique (question 2.4).
- **À terme, une architecture hybride** : quand les analyses logistiques se seront stabilisées, l'entrepôt et le lac pourront être réunis dans une architecture hybride, qui sert sur une même plateforme l'exploration et le pilotage.
- **Le référentiel en premier** : il conditionne les deux autres (sans identifiant commun, l'entrepôt reproduirait dans ses règles de chargement les rapprochements manuels des contrôleurs de gestion, et le lac empilerait des données impossibles à relier aux produits) ; il porte peu de volume ; il apporte des gains immédiats (les fiches sans poids ni dimensions faussent le chargement des camions : annexe 2.3) et prépare l'intégration d'HALDREVIN (objectif 3 du plan). L'entrepôt suit, puis le lac, dont les usages se préciseront avec la livraison en moins de trois heures.

**Réponses tolérées**
- Besoin 3 confié directement à une architecture hybride (*lakehouse*), si le candidat justifie ce choix par la nécessité de produire aussi des indicateurs de livraison fiables et prévoit sa gouvernance.
- Entrepôt mis en place en premier, si le candidat prévoit un rapprochement préalable des deux catalogues (table de correspondance des codes) et justifie l'ordre par l'urgence de l'analyse des ventes : 0,5 point sur 1 pour l'item 3 si le référentiel n'est pas présenté comme la clé de l'articulation.
- Référentiel élargi aux clients (4 000 clients communs aux deux sociétés, annexe 2.3), si le référentiel des produits reste au cœur de la réponse.
- Comparaison en texte plutôt qu'en tableau, ou schéma en couches (sources, référentiel, lac, entrepôt, restitution) lisible (`JUR-T10`), si les quatre critères sont traités.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`), ou *architectures présentées comme des substituts* : elles se complètent.
- *Référentiel de données maîtres confondu avec la gestion des terminaux mobiles* (`ET-13`).
- *Recommandation d'un outil ou d'un produit* au lieu d'une architecture, ou *informatique décisionnelle réduite à l'outil décisionnel* (`ET-05`, `JUR-D02`).
- *Un lac unique « qui reçoit tout »*, y compris les fiches de produits : il ne règle ni les doublons ni les fiches incomplètes.
- *Choix non justifiés par les chiffres de l'annexe* (80 % de références communes, 30 % de fiches incomplètes, 30 millions de lignes, 3 millions d'événements par jour) (`JUR-T03`, `JUR-T08`).
- *Modèle de données, requête ou dimensionnement technique développés* : exclus par l'énoncé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt de données, lac de données, architecture hybride, référentiel de données maîtres | définitions et critères de choix | F07 § 1 et 6.2 ; périmètre `2.1.c` (guide p. 260) | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines « données de référence et données maîtres » et « entrepôts de données et informatique décisionnelle » | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |

---

### 2.2 – Le diagnostic du pilote d'agences (3,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », règles de choix d'une représentation selon le message, biais d'ancrage, de sélection et de confirmation, corrélation et causalité, diagnostic d'un pilote d'agences relié à la décision de généralisation. Limites : aucun calcul statistique, aucune requête, aucune manipulation d'outil, aucune tarification, aucun calcul de rentabilité ; aucune analyse stratégique générale du marché.

**Annexes mobilisées** : annexe 2.2 (20 agences pilotes sur 88 depuis octobre 2027, choisies parmi des volontaires ; 16 en grande agglomération contre 15 des 50 autres ; 12 ouvertes ou rénovées entre 2024 et 2026 contre 5 des 50 autres ; chiffre d'affaires + 14 % contre + 6 %, mais + 15 % contre + 12 % en grande agglomération et + 10 % contre + 3 % ailleurs ; clients + 12 % contre + 3 % ; panier moyen + 2 % contre + 3 % ; retrait en casiers 9 % en 2028, de 3 % à 13 % par trimestre ; 35 % des retraits avant 7 h, 40 % pendant les heures d'ouverture, 25 % après 18 h, le samedi après-midi et le dimanche ; « + 40 % » à Vernistal-Est ; 12 agences présentées sur 20 ; « huit points de croissance » ; généralisation proposée aux 88 agences en 2030) ; annexe 1.1 (88 agences ouvertes de 7 h à 18 h du lundi au samedi midi, dont 18 d'HALDREVIN ; objectif 2 de « Cap Chantier 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Règles de choix d'une représentation (partir du message ; type de graphique selon le message ; référence ; axes et échelles honnêtes) et biais d'un diagnostic définis (ancrage, sélection, confirmation, confusion entre corrélation et causalité) | 0,5 |
| 2 | Une représentation justifiée pour chacun des trois messages : barres groupées par type d'agence ; courbe trimestrielle ; barre empilée à 100 % | 1 |
| 3 | Deux biais de la présentation, chacun expliqué avec les chiffres de l'annexe : ancrage sur les + 40 % de Vernistal-Est ; sélection des 12 agences favorables, qui nourrit un biais de confirmation | 1 |
| 4 | Corrélation et causalité distinguées (agences urbaines, récentes et volontaires) ; diagnostic argumenté (écart réduit à trois points à type d'agence comparable, croissance par les clients et non par le panier, casiers utilisés hors des heures d'ouverture) et conclusion sur la généralisation | 1 |

**Réponse attendue**

**Règles de choix et biais** (0,5 pt) (F08 § 5) : une représentation part du **message** à transmettre et de son destinataire : une **évolution** dans le temps se montre par une courbe, une **comparaison** entre catégories par des barres, de préférence triées, la **part d'un tout** par une barre empilée à 100 % (un secteur à la rigueur, pour deux à cinq parts), un **écart à une cible** par des barres avec une ligne de cible. Elle donne une **référence** (période précédente, groupe témoin, cible), utilise des axes qui partent de zéro pour des barres et des échelles identiques entre graphiques comparés, et évite la troisième dimension et les couleurs non signifiantes. Un diagnostic est menacé par des **biais** : l'**ancrage** (le premier chiffre vu sert de référence), la **sélection** (un échantillon non représentatif), la **confirmation** (ne retenir que ce qui conforte l'idée de départ) et la confusion entre **corrélation et causalité** (deux variables évoluent ensemble sans que l'une cause l'autre, par exemple parce qu'un facteur commun les explique).

**Trois représentations pour le comité de direction** (1 pt) :

| Message | Représentation | Justification |
|---|---|---|
| **1. Croissance du chiffre d'affaires des agences pilotes comparée à celle des autres, à type d'agence comparable** | **barres groupées** : pour les agences de grande agglomération, puis pour les autres agences, une barre pour les pilotes et une barre pour les autres agences (+ 15 % et + 12 % ; + 10 % et + 3 %), axe partant de zéro, valeurs et nombre d'agences affichés (16 et 15 ; 4 et 35) | une comparaison entre catégories ; la comparaison globale (+ 14 % contre + 6 %) mélange des agences qui ne se ressemblent pas : la grouper par type d'agence montre l'écart réel et la fragilité du groupe de quatre agences |
| **2. Montée du retrait en casiers depuis le lancement** | **courbe trimestrielle** de la part des commandes des agences pilotes retirées en casiers, du quatrième trimestre 2027 (3 %) au premier trimestre 2029 (13 %), axe partant de zéro | une évolution dans le temps ; la courbe montre une adoption régulière, qui ralentit au dernier trimestre (de 12 % à 13 %) |
| **3. Répartition des retraits en casiers selon le moment de la journée** | **barre empilée à 100 %** en trois segments (pendant les heures d'ouverture : 40 % ; avant 7 h : 35 % ; après 18 h, le samedi après-midi et le dimanche : 25 %), les deux segments hors des heures d'ouverture regroupés visuellement | la part d'un tout en trois parts ; le message clé, 60 % des retraits hors des heures d'ouverture, se lit d'un coup d'œil |

**Deux biais de la présentation du directeur commercial** (1 pt) :
- **Un biais d'ancrage** : la présentation s'ouvre sur « + 40 % à l'agence pilote de Vernistal-Est », le meilleur résultat d'une seule agence. Ce premier chiffre sert ensuite de référence au comité, alors que l'ensemble des 20 agences pilotes progresse de 14 %, et de 15 % ou 10 % selon leur type.
- **Un biais de sélection, qui nourrit un biais de confirmation** : M. CORVALEC ne présente que les 12 agences pilotes dont le chiffre d'affaires a progressé de plus de 10 % et écarte les 8 autres comme des cas particuliers (« difficultés locales ») ; il retient ce qui conforte son idée et explique ce qui la contredit par des causes extérieures. Les résultats défavorables font pourtant partie du résultat du pilote : un diagnostic porte sur les 20 agences.

On accepte aussi le **biais de sélection dans le choix des agences pilotes** (volontaires, urbaines, récentes), développé ci-dessous.

**Corrélation, causalité et diagnostic** (1 pt) :
- **Corrélation n'est pas causalité** (`ET-26`). Les agences pilotes ont progressé plus vite (+ 14 % contre + 6 %), mais elles ne ressemblent pas aux autres : 16 sur 20 sont dans une grande agglomération (contre 15 sur 50), 12 sur 20 ont été ouvertes ou rénovées entre 2024 et 2026 (contre 5 sur 50), et toutes étaient volontaires. Or les agences de grande agglomération progressent plus vite sans le pilote (+ 12 %), et une agence neuve ou rénovée attire de nouveaux clients pendant ses premières années : ces **facteurs communs** expliquent une grande partie de l'écart. Les « huit points de croissance » attribués au pilote ne sont pas démontrés.
- **À type d'agence comparable, l'écart se réduit** : trois points en grande agglomération (+ 15 % contre + 12 %) ; sept points ailleurs (+ 10 % contre + 3 %), mais sur quatre agences pilotes seulement, ce qui ne permet pas de conclure. Une partie de ces écarts peut encore tenir à l'ancienneté des agences.
- **La croissance vient des clients, pas du panier** : le nombre de clients progresse de 12 % (contre 3 %), le panier moyen de 2 % (contre 3 %). Le libre-service élargi ne fait pas acheter davantage ; les casiers, eux, offrent un **service nouveau** : 60 % des retraits ont lieu hors des heures d'ouverture (avant 7 h, ou après 18 h, le samedi après-midi et le dimanche), quand l'agence est fermée, et leur part monte régulièrement (de 3 % à 13 %). C'est un mécanisme plausible, cohérent avec un gain de clients, mais l'annexe ne permet pas d'en mesurer l'effet propre.
- **Conclusion sur la généralisation** : le pilote a probablement un effet positif, mais bien inférieur aux huit points annoncés, et l'annexe ne l'établit pas. Une généralisation aux 88 agences en 2030 n'est pas justifiée en l'état. Il est préférable d'**étendre le pilote de façon contrôlée** : une nouvelle vague de quelques agences, comparée à des agences de même type (agglomération, ancienneté) restées hors du pilote, sur au moins un an ; de **distinguer les deux leviers** (les casiers, dont l'usage hors des heures d'ouverture est le résultat le plus net, et le libre-service élargi) ; d'**inclure des agences d'HALDREVIN** une fois leurs ventes comparables (ce qui suppose le référentiel et l'entrepôt de la question 2.1) ; et de présenter les résultats de toutes les agences concernées. Le coût du dispositif, absent de l'annexe, devra aussi éclairer la décision (`JUR-D06`).

**Réponses tolérées**
- Pour le message 1, tableau de quatre valeurs ou barres horizontales triées, si la comparaison se fait à type d'agence comparable ; pour le message 3, secteur à trois parts, s'il est plat et que les deux parts hors des heures d'ouverture sont mises en évidence.
- Biais du survivant ou de sélection présenté seul pour les 12 agences retenues, s'il est expliqué avec les chiffres.
- Extension limitée aux seules agences de grande agglomération, si elle est présentée comme une étape mesurée et justifiée par l'écart de trois points et par l'usage des casiers.
- Diagnostic qui retient un effet propre du pilote « de l'ordre de quelques points », sans chiffre précis, si la démarche est argumentée.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* : « les agences pilotes progressent plus, donc le pilote marche » (`ET-26`).
- *Conclusion du directeur commercial reprise sans examen*, ou au contraire *pilote rejeté en bloc* malgré l'usage des casiers (`JUR-D06`).
- *Représentation choisie sans lien avec le message* (secteur pour une évolution, courbe pour des catégories) ou *axe tronqué* pour des barres.
- *Calcul statistique développé* (test, intervalle de confiance) : exclu par l'énoncé ; la démarche se décrit.
- *Diagnostic sans les chiffres de l'annexe* ou sans conséquence pour la décision (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Choix d'une représentation selon le message ; axes, échelles et référence | règles de représentation | F08 § 5 | notion de cours |
| Biais d'ancrage, de sélection, de confirmation ; corrélation et causalité ; facteur commun | lecture critique et diagnostic | F08 § 5 ; périmètre `2.2.e` | notion de cours |

---

### 2.3 – La gouvernance stratégique de la donnée (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée à cinq situations d'un distributeur sans instance de gouvernance : principes, instances, rôles (propriétaire, intendant), une mesure par enjeu. Limites : RGPD et publication de l'autorité de contrôle en principe d'après l'annexe 2.5, sans base légale à déterminer, sans droits des personnes, sans qualification des parties au-delà du principe, sans formalité ni sanction ; aucune analyse juridique, aucun droit de la concurrence ; aucune évaluation financière des données ; rôles illustratifs, non normatifs ; ni l'organisation de la DSI (dossier 1) ; ni les mesures techniques de sécurité, ni la cartographie des risques, ni le registre partagé avec les fabricants (dossier 3).

**Annexes mobilisées** : annexe 2.3 (400 livraisons reportées au premier trimestre 2029 faute de poids et de dimensions ; acheteurs et logistique sans responsabilité sur les fiches ; positions des chauffeurs conservées depuis 2026 sans durée, consultables par la plateforme et les 70 agences ; export par un technico-commercial des prix nets de 250 clients, prix de tous les clients ouverts aux 140 technico-commerciaux ; deux fabricants qui veulent payer les ventes par client installateur, artisans en nom propre ; données d'HALDREVIN sans responsable, 4 000 clients communs ; aucune instance) ; annexe 2.5 (RGPD, publication de l'autorité de contrôle sur la monétisation, ISO/IEC 25012, DAMA-DMBOK) ; annexe 2.1 (42 000 fiches sans poids ni dimensions, référentiel des produits) ; annexe 1.1 (agences, technico-commerciaux, chauffeurs, HALDREVIN, objectif 3 de « Cap Chantier 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Composantes de la gouvernance stratégique de la donnée (principes, instances, rôles, politiques, indicateurs), distinguée de la gestion technique ; principes, instances et rôles proposés pour le groupe, dont les propriétaires des données d'HALDREVIN | 0,5 |
| 2 | Qualité et sécurité : une mesure appliquée pour chacune (fiches de produits complètes à la création, sous la responsabilité d'un propriétaire ; prix nets classés confidentiels, accès selon le besoin décidé par le propriétaire, exports encadrés) | 0,5 |
| 3 | Conformité et cycle de vie : une mesure appliquée pour chacune (finalité et accès des positions des chauffeurs, registre ; durées de conservation par catégorie, archivage des références arrêtées, purges tracées) | 0,5 |
| 4 | Valorisation : réponse aux deux fabricants avec un regard critique (pas de détail par client installateur, éventuellement des agrégats, décision de l'instance de gouvernance) | 0,5 |

**Réponse attendue**

**Composantes, principes, instances et rôles** (0,5 pt) : la gouvernance stratégique de la donnée est l'ensemble des **principes, des instances, des rôles, des politiques et des indicateurs** qui font des données un **actif** maîtrisé au service de la stratégie : qui définit une donnée, en garantit la qualité, en autorise l'usage et le partage, la protège et décide de sa durée de vie (F07 § 8 ; le DAMA-DMBOK place la gouvernance au centre de ses onze domaines, annexe 2.5). Elle ne se confond ni avec la gestion technique des données par la DSI (stockage, sauvegarde, exploitation), ni avec la seule conformité au RGPD. Au groupe DORMENAC, où « chaque direction décide seule », elle comprendrait :
- des **principes**, peu nombreux, adoptés par la direction générale : chaque domaine de données a un propriétaire dans les métiers ; une donnée partagée est créée complète et corrigée à la source ; l'accès est accordé selon le besoin ; une donnée personnelle sert une finalité déterminée et a une durée de conservation ; tout partage extérieur est décidé par l'instance de gouvernance ; les mêmes règles valent pour HALDREVIN ;
- une **instance** : un **comité de la donnée** trimestriel, présidé par le directeur (la directrice) administratif et financier, sponsor de la démarche par délégation de la directrice générale, avec les propriétaires, le directeur des systèmes d'information, un représentant d'HALDREVIN et la personne chargée de la protection des données (à désigner si le groupe n'en a pas) ; il adopte les politiques (qualité, accès, partage, conservation), arbitre les conflits et les demandes extérieures, et suit des indicateurs de qualité des données ;
- des **rôles** (illustratifs, F07 § 8.1) : des **propriétaires** par domaine, et non par application ni par société : la direction de l'offre pour les produits, M. Stéphane CORVALEC, directeur commercial, pour les clients et les prix nets, Mme Laure ABRESSAC pour les données de la logistique et des livraisons, le directeur (la directrice) administratif et financier pour les ventes et les marges ; les données d'HALDREVIN sont rattachées à ces mêmes propriétaires, ce qui règle la situation 5 ; des **intendants** qui tiennent les données au quotidien (par exemple un acheteur référent par famille de produits, un intendant dans l'équipe d'HALDREVIN) ; le **directeur des systèmes d'information**, dépositaire, qui met en œuvre les règles ; la **personne chargée de la protection des données**, qui conseille et aide à tenir le registre des traitements (F15 § 1 et 2). Un responsable des données peut animer la démarche.

**Une mesure par enjeu, appliquée au cas** :
- **Qualité** (0,5 pt avec la sécurité) : une fiche de produit ne peut être activée sans poids, dimensions et caractéristiques techniques de base ; la direction de l'offre, propriétaire, fixe ces règles et ses intendants complètent les 42 000 fiches incomplètes en commençant par les produits les plus livrés, à partir des données des fabricants et, à défaut, des pesées des automates ; la complétude et l'exactitude des fiches (critères d'ISO/IEC 25012, annexe 2.5) sont suivies par le comité. Les 400 livraisons reportées montrent que la qualité d'une donnée créée aux achats se paie à la logistique : la responsabilité doit être fixée à la source.
- **Sécurité** : les données sont **classées selon leur sensibilité** ; les prix nets négociés sont **confidentiels**. Le directeur commercial, propriétaire, décide des accès selon le besoin : chaque technico-commercial voit les prix de ses clients, pas ceux des 31 000 clients du groupe ; les exports massifs sont réservés à quelques fonctions et tracés ; les accès sont revus à chaque départ et chaque année. La mesure est une règle de gouvernance, mise en œuvre ensuite par la DSI.
- **Conformité** (0,5 pt avec le cycle de vie) : les positions des chauffeurs sont des données personnelles (RGPD, en principe, annexe 2.5) : elles ne servent qu'aux **finalités déterminées** (annoncer l'heure d'arrivée, prouver la livraison), elles ne sont consultables que par les personnes qui en ont besoin (et non par les 70 agences), et le traitement est inscrit au **registre** avec l'aide de la personne chargée de la protection des données ; la même démarche vaut pour les photos de chantier des particuliers (protection des données dès la conception, F15 § 4).
- **Cycle de vie** : chaque catégorie de données reçoit une **durée de conservation**, fixée par son propriétaire avec la personne chargée de la protection des données, au terme de laquelle elle est archivée ou supprimée ; les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4). Appliqué au cas : les positions conservées depuis 2026 sont purgées au-delà du temps nécessaire à la livraison et au traitement des réclamations ; les 9 000 références arrêtées d'HALDREVIN sont archivées ; les 4 000 clients communs sont rapprochés avant la reprise des données de la filiale ; les purges sont programmées et tracées.
- **Valorisation** (0,5 pt) : les données de vente ont une valeur, mais la proposition des deux fabricants ne peut pas être acceptée en l'état. Le détail par client installateur porte des **données personnelles** (beaucoup d'installateurs sont des artisans en nom propre) et une donnée personnelle n'est pas une marchandise (publication de l'autorité de contrôle, annexe 2.5) ; il livre aussi aux fabricants la liste des clients du groupe, ce qui menace la confiance des installateurs et la relation du distributeur avec eux. La politique de partage, adoptée par le comité de la donnée, peut prévoir des **données agrégées** (ventes par famille, par zone et par trimestre, sans aucun client identifiable), encadrées par un contrat qui en fixe l'usage. La valorisation s'apprécie de façon critique (F07 § 8.6) : la valeur première de ces données est interne (analyse des ventes et des marges, question 2.1), et la « recette facile » ne doit pas coûter la confiance des clients.

**Réponses tolérées**
- Propriétaire des produits confié à la direction des achats, ou comité de la donnée présidé par la directrice générale, si le choix est justifié et que les rôles restent dans les métiers.
- Responsable des données (*Chief Data Officer*) proposé, présenté comme illustratif et non obligatoire.
- Proposition des fabricants refusée sans alternative, si le refus est argumenté (données personnelles, confiance des installateurs, immaturité de la gouvernance).
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Copie qui relève que l'énoncé ne dit pas si le groupe a désigné une personne chargée de la protection des données, et qui en propose la désignation.

**Erreurs fréquentes**
- *Gouvernance réduite à la conformité au RGPD, à un outil ou à la DSI* : elle couvre la qualité, la valeur et la durée de vie, et repose sur des rôles dans les métiers (`JUR-G10`).
- *Personne chargée de la protection des données présentée comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Sécurité réduite à des mesures techniques* : la gouvernance fixe des règles et des responsabilités.
- *Vente des données par client acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions, droit de la concurrence) : hors du champ de l'UE 5 et exclue par l'énoncé.
- *Mesures génériques* sans les situations de l'annexe 2.3 (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, conservation limitée, sécurité, registre des traitements, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.5 | en vigueur |
| Publication de l'autorité de contrôle française du 17/11/2025 sur la monétisation des données personnelles | une donnée personnelle n'est pas une marchandise, en principe | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.5 | publié |
| ISO/IEC 25012 (2008) | critères de qualité des données | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Qualité, cycle de vie ; valeur et monétisation critique | création, stockage, usage, archivage, suppression | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.4 – La revue du tableau de bord de la logistique (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », revue du tableau de bord mensuel de la logistique et des livraisons créé en 2024, roue de Deming, révision des cibles et un nouvel indicateur à cinq champs. Limites : aucune analyse d'écarts, aucune refacturation, aucun calcul de coût ; pas de construction d'un tableau de bord complet ; ni l'alignement du portefeuille de la DSI (dossier 1) ; ni la sécurité des terminaux des chauffeurs, ni l'empreinte du SI (dossier 3).

**Annexes mobilisées** : annexe 2.4 (cinq indicateurs ; cibles de 2024 jamais revues ; moyennes de 2028 : 97 % pour 95 %, 96 % pour 90 %, 93 % pour 92 %, 58 € pour 60 €, 12 réclamations pour 1 000 livraisons pour 10 ; HALDREVIN absente ; « à l'heure » mesuré au départ du camion ; environ 1 500 livraisons par jour, la moitié des réclamations sur des retards d'arrivée ; 80 % des camions arrivés dans le créneau annoncé au relevé de mars 2029 ; livraison en moins de trois heures à l'essai dans deux agglomérations, non mesurée ; rien sur l'empreinte environnementale ; envoi par courriel le 10 du mois, aucune réunion ni action) ; annexe 2.5 (roue de Deming) ; annexe 2.1 (preuves de livraison horodatées des terminaux) ; annexe 1.1 (objectifs 2, 3 et 4 de « Cap Chantier 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Revue d'un dispositif de pilotage et roue de Deming définies | 0,5 |
| 2 | Quatre faiblesses tirées de l'annexe 2.4, chacune avec ses chiffres | 1 |
| 3 | Étapes de la revue selon la roue de Deming (une action par étape) et révision des cibles | 0,5 |
| 4 | Un nouvel indicateur complet (formule, source, fréquence, cible, axe), relié aux constats | 0,5 |

**Réponse attendue**

**La revue d'un dispositif de pilotage et la roue de Deming** (0,5 pt) : un tableau de bord est un ensemble restreint d'indicateurs choisis pour décider, avec des cibles, des responsables et des commentaires (F08 § 3). Sa **revue** vérifie périodiquement qu'il mesure encore ce qui compte : que ses indicateurs servent les objectifs actuels, que leurs définitions mesurent ce qu'elles prétendent mesurer, que son périmètre est complet, que ses cibles restent pertinentes et qu'il sert à décider ; elle conduit à supprimer, regrouper, ajouter des indicateurs et à fixer cibles et responsables (F09 § 4.3). La **roue de Deming** est une boucle d'amélioration continue en quatre étapes, planifier, faire, vérifier, agir, qui se répète (annexe 2.5).

**Quatre faiblesses** (1 pt) parmi :
1. **Des indicateurs et des cibles figés** : créés en 2024, avant l'automatisation de la plateforme, jamais revus ; quatre cibles sur cinq sont atteintes (97 % pour 95 %, 96 % pour 90 %, 93 % pour 92 %, 58 € pour 60 €) : le tableau ne signale plus rien, sauf les réclamations (12 pour 1 000 livraisons, au-dessus de la cible de 10).
2. **Une définition qui mesure le point de vue interne, pas celui du client** : « à l'heure » est mesuré au départ du camion de la plateforme ; l'indicateur affiche 96 % ; mesurée à l'arrivée, la ponctualité n'est que de 80 % (relevé de mars 2029), et la moitié des réclamations porte sur un camion arrivé en retard sur le chantier. Ce que vit l'installateur, c'est l'heure d'arrivée.
3. **Un périmètre incomplet** : l'entrepôt et les livraisons d'HALDREVIN (18 agences) n'y figurent pas, alors que l'intégration de la filiale est un objectif du plan.
4. **Des objectifs du plan non mesurés** : la livraison en moins de trois heures, à l'essai dans deux agglomérations, n'a aucun indicateur ; l'empreinte environnementale des livraisons non plus, alors que les terminaux enregistrent les tournées (objectifs 2 et 4 de « Cap Chantier 2032 »).
5. **Un tableau sans usage** : envoyé par courriel le 10 du mois, il n'est examiné dans aucune réunion ; aucune action n'en sort ; aucun responsable ni commentaire n'est prévu.

**Les étapes de la revue selon la roue de Deming et la révision des cibles** (0,5 pt) :
- **planifier** : avec Mme ABRESSAC, les responsables d'agence et la direction commerciale, partir des objectifs du plan et des attentes des installateurs ; redéfinir les indicateurs (heure d'arrivée sur le chantier plutôt que départ du camion, livraison en moins de trois heures, kilomètres par livraison), étendre le périmètre à HALDREVIN, nommer un responsable par indicateur ;
- **faire** : produire le nouveau tableau chaque mois à partir des données des terminaux et des logiciels, commenté, et l'examiner dans une **revue mensuelle de la performance logistique** où des actions sont décidées et suivies ;
- **vérifier** : chaque trimestre, confronter les indicateurs à ce que vivent les installateurs (réclamations, retours des agences), contrôler la fiabilité des données et mesurer l'usage du tableau (actions décidées et menées) ;
- **agir** : ajuster les définitions et les cibles, supprimer ou ramener à un simple seuil d'alerte les indicateurs toujours atteints (le taux de service à 97 %), puis relancer la boucle chaque année.

**La révision des cibles** : chaque cible est **datée**, proposée par le responsable de l'indicateur et **validée par le comité de direction**, avec un **seuil d'alerte** ; elle part du **réalisé** (une cible toujours dépassée est relevée ou remplacée, une cible jamais atteinte est réexaminée avec ses causes), des **attentes des installateurs** et de la **trajectoire du plan** (montée de la livraison en moins de trois heures) ; elle peut être **différenciée** (agglomérations livrées en moins de trois heures, autres zones) ; pour un indicateur nouveau, elle est fixée après quelques mois de mesure ; elle est revue chaque année et à chaque changement du contexte (intégration d'HALDREVIN, extension de la livraison rapide).

**Un nouvel indicateur complet** (0,5 pt), par exemple :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| client | Taux de livraisons arrivées sur le chantier dans le créneau annoncé | livraisons dont l'heure d'arrivée enregistrée par le terminal du chauffeur se situe dans le créneau annoncé à l'installateur / livraisons du mois × 100, pour tout le groupe, HALDREVIN comprise | preuves de livraison horodatées des terminaux des chauffeurs et créneaux annoncés dans le logiciel de gestion des tournées | mensuelle, examinée lors de la revue mensuelle de la performance logistique | au moins 85 % fin 2029 puis 90 % en 2030, à partir des 80 % relevés en mars 2029, avec un seuil d'alerte à 80 %, puis revue chaque année | 96 % de « livraisons à l'heure » mesurées au départ du camion, contre 80 % d'arrivées dans le créneau annoncé en mars 2029 ; la moitié des réclamations porte sur des retards d'arrivée |

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : part des livraisons en moins de trois heures tenues dans les agglomérations de l'essai (client) ; kilomètres parcourus par livraison (environnement) ; réclamations pour 1 000 livraisons, par motif et par société (client).
- Axe « processus » pour le taux de livraisons arrivées dans le créneau, si le choix est justifié.
- Revue complète semestrielle au lieu d'annuelle, si elle reste liée à une mesure de l'usage.
- Cycle d'amélioration continue présenté sous son sigle anglais, s'il comporte les quatre étapes appliquées.

**Erreurs fréquentes**
- *Indicateurs génériques*, *sans les cinq champs* ni justification par un constat (`ET-18`, `JUR-A02`).
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts développée* ou *calcul de coût* : exclus par l'énoncé.
- *Cibles atteintes lues comme une bonne performance*, sans voir que la définition de l'indicateur est en cause.
- *Faiblesses citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Roue de Deming : planifier, faire, vérifier, agir | amélioration continue d'un dispositif de pilotage | F09 § 4.3 ; périmètre `3.1.e` (guide p. 265-266) ; annexe 2.5 | notion de cours |
| Tableau de bord, indicateurs à cinq champs, revue d'un dispositif et des cibles | structure, revue | F08 § 3 ; F09 § 4.1 à 4.3 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit flash des stocks en agence | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2,5 |
| 3.2 Un registre distribué des prix dérogatoires ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques du système d'information | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers | 3,5 |
| 3.4 L'architecture de confiance du groupe | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 3,5 |
| 3.5 Une trajectoire de numérique responsable | `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (techniques de rédaction d'un diagnostic et d'une note ; critères de valeur ajoutée d'un registre distribué ; typologie et démarche de gestion des risques ; principes d'une architecture de confiance ; leviers d'une transition numérique responsable) environ 2,25 points (les items 3.1-1, 3.3-1, 3.4-1 et 3.5-1, la moitié de l'item 3.2-1) ; analyse des annexes et recommandations environ 11,75 points, soit environ 84 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – L'audit flash des stocks en agence (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'évaluation, ni facteurs de succès d'un audit ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; aucune valorisation des stocks.

**Annexes mobilisées** : annexe 3.1 (périmètre, point fort de la plateforme, six observations de Mme BRIZARDEL, demande du président) et annexe 1.1 (70 agences de DORMENAC Distribution, progiciel de gestion du négoce, plateforme logistique automatisée depuis 2026, troisième objectif de « Cap Chantier 2032 » : intégrer HALDREVIN).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Techniques de rédaction présentées : diagnostic d'audit (constat factuel et chiffré, cause, risque, recommandation qui traite la cause, priorité, responsable, échéance) ; note de synthèse (destinataire nommé, longueur bornée, appréciation d'ensemble en tête, constats hiérarchisés et non inventaire, faits chiffrés, ton neutre visant les dispositifs, recommandations actionnables, décisions attendues) | 0,5 |
| 2 | Six observations hiérarchisées et classement justifié par l'enjeu (fraude ou perte possible, montants), la fréquence, le lien de cause à effet (les ajustements libres et les comptes d'anciens salariés expliquent ou masquent la démarque, qui en est le symptôme) et la facilité de correction ; les retours ou les inventaires tournants en priorité plus basse, justifiée | 0,5 |
| 3 | Trois diagnostics dont le constat reprend les faits et les chiffres de l'annexe et dont le risque est précis (pertes ou détournements masqués, actes non imputables, stock faux qui fausse le réassort et la disponibilité affichée) | 0,5 |
| 4 | Recommandations qui traitent la cause (motif obligatoire, validation au-delà d'un seuil, état revu ; retrait des comptes et procédure de départ ; rapprochement des totaux et correction tracée), avec priorité et échéance cohérentes avec mai 2029 et le comité de direction de juin 2029 ; un responsable est apprécié | 0,5 |
| 5 | Note de synthèse rédigée, adressée au président, de vingt lignes au plus : appréciation d'ensemble en tête, trois à quatre constats chiffrés et hiérarchisés, actions avec responsable et échéance, décisions attendues ; aucun nom de salarié | 0,5 |

Les items 3 et 4 sont acquis pour trois observations quelconques, isolées ou regroupées, dès lors que chaque diagnostic porte ses cinq rubriques. Un diagnostic sans risque ou sans échéance vaut au plus la moitié de sa part d'item. Une note qui dépasse nettement vingt lignes ou qui recopie les six observations dans l'ordre de l'annexe vaut au plus la moitié de l'item 5.

**Réponse attendue**

*Les techniques de rédaction* (item 1). Un **diagnostic d'audit** présente, pour chaque faiblesse, le **constat** établi sur des faits vérifiables et chiffrés, sa **cause**, le **risque** qu'il fait courir, la **recommandation** qui traite la cause et non le symptôme, la **priorité**, le **responsable** et l'**échéance** (F10 § 1.2). Une **note de synthèse** s'adresse à un **destinataire** nommé, en une longueur **bornée** ; elle commence par l'**appréciation d'ensemble**, **hiérarchise** trois à cinq constats au lieu de tout inventorier, s'appuie sur des **faits chiffrés**, garde un ton **neutre** qui vise les dispositifs et non les personnes, formule des **recommandations actionnables** (un verbe, un responsable, une échéance) et dit les **décisions attendues** du lecteur (F10 § 5).

*La hiérarchie des six observations* (item 2).

| Rang | Observation | Justification |
|---|---|---|
| 1 | **O2 – Ajustements de stock libres** | environ 600 vendeurs peuvent modifier le stock sans motif ni validation ; 36 000 diminutions en 2028, environ 1,6 M€ au prix d'achat ; personne ne revoit : une perte, une erreur ou un détournement peuvent être effacés du stock sans trace de leur cause ; c'est la faiblesse qui rend possibles toutes les autres |
| 2 | **O5 – Comptes d'anciens salariés actifs** | 80 comptes sur 1 000 (8 %), dont 5 utilisés après le départ, notamment pour des ajustements : des actes non imputables ; correction rapide et peu coûteuse |
| 3 | **O6 – Démarque inconnue en forte hausse** | 1,5 M€ en 2026, 3,0 M€ en 2028 : doublée en deux ans ; c'est le **symptôme** et la mesure de l'enjeu ; la concentration (dix agences pour la moitié) et la coïncidence avec les agences qui ajustent le plus orientent les contrôles, sans prouver une causalité |
| 4 | **O3 – Transferts non rapprochés** | 800 lignes sur 40 000 (2 %) en écart en mars 2029, corrigées à la main par l'agence sans retour à la plateforme : des écarts entre deux logiciels se transforment en démarque, et personne ne sait si la perte est à la plateforme, dans le camion ou à l'agence |
| 5 | **O1 – Inventaires tournants abandonnés** | 35 agences sur 70 seulement ont fait tous leurs comptages, dix aucun : le contrôle qui détecterait les écarts en cours d'année n'existe que dans la moitié des agences ; il devient utile une fois les ajustements maîtrisés |
| 6 | **O4 – Retours remis en rayon sans contrôle** | 30 retours sur 300 (10 %) sans vente d'origine, 20 articles incomplets : dans l'échantillon des dix agences visitées : risque réel de remboursements indus, probablement présent dans toutes les agences, mais sans montant connu et corrigible par une règle simple (retour rattaché à la vente d'origine) ; à traiter après les accès et les ajustements |

*Les trois diagnostics* (items 3 et 4).

| | Constat (annexe 3.1) | Risque | Recommandation | Priorité, responsable et échéance |
|---|---|---|---|---|
| **C1 – Des ajustements de stock sans motif, sans validation et sans revue** (O2, avec O6) | environ 600 vendeurs peuvent saisir un ajustement ; environ **48 000** en 2028, dont **trois sur quatre** diminuent le stock, pour environ **1,6 M€** au prix d'achat ; ni motif, ni validation, ni état ; neuf des dix agences qui concentrent la moitié de la démarque (**3,0 M€** en 2028, contre 1,5 M€ en 2026) sont parmi celles qui ajustent le plus | pertes, erreurs ou détournements **effacés du stock** sans trace de leur cause ; aucune séparation entre celui qui vend et celui qui corrige le stock ; stock faux qui fausse le réassort, la disponibilité affichée aux installateurs et la mesure de la démarque | **droit d'ajuster retiré aux vendeurs** et réservé au responsable d'agence ou à son adjoint ; **motif obligatoire** choisi dans une liste (casse, erreur de saisie, vol constaté) ; **validation** par le responsable régional au-delà d'un seuil ; **état mensuel** des ajustements par agence et par auteur, revu par le responsable d'agence et par le contrôle de gestion (F10 § 3.1 et § 3.2) ; contrôle approfondi dans les dix agences qui concentrent la démarque | **priorité 1** ; directeur des agences, direction des systèmes d'information pour les droits et l'état ; droits et motif en **juin 2029** ; état mensuel revu dès juillet 2029 ; contrôle des dix agences avant septembre 2029 |
| **C2 – Des comptes d'anciens salariés toujours actifs** (O5) | **80** comptes sur environ **1 000** (8 %) appartiennent à des salariés partis ; **5** ont servi après le départ, notamment pour des ajustements ; départs signalés « quand on y pense » | actes faits sous l'identité d'un absent, donc **non imputables** ; accès indu aux prix nets et aux données des installateurs, que le RGPD impose de protéger par des mesures adaptées (annexe 3.6) | **désactivation immédiate** des 80 comptes et examen des cinq utilisations après départ ; **procédure arrivées, mobilités, départs** : la sortie enregistrée par les ressources humaines déclenche le retrait des droits le jour même ; **revue semestrielle** des comptes et des droits par chaque responsable d'agence | **priorité 1** (correction rapide, risque immédiat) ; direction des systèmes d'information et responsables d'agence ; désactivation en **mai 2029** ; procédure en **septembre 2029** ; première revue en **décembre 2029** |
| **C3 – Des transferts de la plateforme non rapprochés** (O3) | environ **40 000** lignes de transfert par mois ; **800** (2 %) en écart en mars 2029 ; quantité reçue corrigée à la main par l'agence, sans information de la plateforme ; aucun rapprochement des totaux expédiés et reçus | écarts transformés en démarque **sans cause connue** (plateforme, camion ou agence) ; erreurs ou détournements pendant le transport non détectés ; deux logiciels durablement discordants | **rapprochement quotidien** des quantités expédiées et reçues, édité par l'interface ; tout écart **tracé** (auteur, motif) et **signalé à la plateforme**, qui l'analyse avant toute correction ; suivi mensuel du taux de lignes en écart par agence | **priorité 2** (enjeu réel mais circonscrit, correction plus longue) ; directrice ou directeur de la logistique et direction des systèmes d'information ; rapprochement en **septembre 2029** ; analyse des causes fin **2029** |

Points d'appui de la correction :
- le **point fort** (inventaire permanent de la plateforme, écarts sous 0,5 %) montre que l'outil sait tenir un stock juste : le problème des agences tient aux droits et aux contrôles, non à l'outil ;
- la démarque est le **symptôme** : un candidat qui en fait un « constat » doit en rechercher la cause (ajustements, transferts, comptages) ; la coïncidence entre agences à forte démarque et agences qui ajustent le plus est une **corrélation** qui oriente les contrôles, non une preuve ;
- les recommandations portent sur les droits, les traces et les contrôles du SI, sans valorisation des stocks ni écriture.

*La note de synthèse* (item 5). Exemple de note (vingt lignes au plus) :

<!-- note -->
À : M. Édouard DORMENAC, président — De : la direction administrative et financière — Mai 2029
Objet : audit flash des stocks des 70 agences de DORMENAC Distribution (2028)

Appréciation d'ensemble : nos stocks d'agence ne sont plus maîtrisés. La démarque inconnue a doublé en deux ans (1,5 M€ en 2026, 3,0 M€ en 2028), et nos contrôles ne permettent pas d'en connaître la cause : chacun peut modifier le stock sans laisser de trace.

Ce qui est grave :
1. environ 600 vendeurs peuvent corriger le stock sans motif ni validation : 36 000 baisses en 2028, environ 1,6 M€, jamais revues.
2. 80 comptes d'anciens salariés restent actifs ; cinq ont servi après le départ.
3. 2 % des transferts de la plateforme arrivent avec un écart, corrigé à la main sans contrôle.
La plateforme, elle, tient un stock juste (écarts sous 0,5 %) : l'outil n'est pas en cause.

Ce que nous faisons :
- comptes des anciens salariés fermés en mai ; retrait des droits au départ dès septembre (DSI) ;
- ajustements réservés aux responsables d'agence, avec motif, dès juin ; état mensuel revu (directeur des agences) ;
- rapprochement quotidien des transferts en septembre (logistique, DSI).

Décisions attendues en juin : valider ces règles et un contrôle approfondi des dix agences qui font la moitié de la démarque.
<!-- /note -->

**Réponses tolérées**
- Autre hiérarchie, si elle est justifiée par l'enjeu, la cause et la facilité de correction (par exemple O5 en premier, correction immédiate ; O1 avant O3).
- Autre choix de trois observations (par exemple les inventaires tournants : comptages simplifiés aux heures creuses, suivi du taux de réalisation par agence ; ou les retours : retour obligatoirement rattaché à la vente d'origine, contrôle de l'état par un second salarié), si chaque diagnostic porte ses cinq rubriques et s'appuie sur les chiffres de l'annexe.
- Démarque traitée comme constat, si sa cause est recherchée et la recommandation porte sur les contrôles qui la font baisser.
- Note de synthèse présentée en paragraphes, sans intertitres, si elle reste hiérarchisée et dans la borne.

**Erreurs fréquentes**
- *Observations recopiées sans hiérarchie ni risque* ; note qui reprend les six observations dans l'ordre de l'annexe (`JUR-T03` analyser et argumenter, ne pas décrire ; `JUR-S07` note de synthèse concise).
- *Recommandations qui traitent le symptôme* (« sensibiliser les vendeurs », « faire baisser la démarque ») sans traiter la cause, ou sans responsable ni échéance (`JUR-T01` contextualiser chaque notion).
- *Démarche d'audit décrite* à la place du diagnostic et de la note demandés, ou *audit du SI confondu avec l'audit légal* (valorisation des stocks, écritures) (`JUR-T07` répondre à la seule question posée ; `ET-34` audit du SI confondu avec l'audit légal).
- *Corrélation prise pour une causalité* : affirmer que les ajustements « sont » des vols (`ET-26` corrélation et causalité confondues).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Diagnostic d'audit et note de synthèse | constat, cause, risque, recommandation, priorité, responsable, échéance ; note bornée, hiérarchisée, adressée à un destinataire | F10 § 1.2 et § 5 | notion de cours |
| Séparation des tâches, habilitations et piste d'audit | validation par une autre personne, revue des droits, motif et trace des modifications | F10 § 3.1 et § 3.2 | notion de cours |
| RGPD | sécurité des données des installateurs | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.2 – Un registre distribué des prix dérogatoires ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, alternative centralisée, intégration au progiciel, données personnelles, consommation énergétique). Limites : ni cryptoactifs ni jetons, ni typologie des applications ; aucun développement de chaîne de blocs ; aucune écriture ; aucun droit de la concurrence.

**Annexes mobilisées** : annexe 3.2 (circuit des prix dérogatoires, constats de la direction des achats, fonction inutilisée du progiciel, proposition de TRESSALYS), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (650 fabricants, progiciel de gestion du négoce qui gère les achats et les prix).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Critères de valeur ajoutée présentés (plusieurs acteurs qui écrivent ; absence de confiance ou de tiers accepté ; besoin d'une preuve horodatée et inaltérable ; données partageables ; volume, intégration, coût et énergie ; sinon, une base centralisée suffit ; ISO 22739 n'en fixe que le vocabulaire) et besoin réel apprécié : deux parties écrivent, mais les litiges viennent d'accords dispersés et non rattachés aux ventes, non d'un manque de confiance ; trois fabricants sur 180, 5 % des accords | 0,5 |
| 2 | Alternative centralisée proposée (fonction du progiciel : numéro d'accord, quantités, durée, rattachement de chaque vente, échange mensuel de fichiers avec les fabricants) ; deux limites ou coûts justifiés (540 k€ contre 90 k€ sur trois ans, pour au mieux 20 k€ d'abandons évités par an ; nœuds exploités par TRESSALYS ; données personnelles inscrites de façon inaltérable ; intégrité de l'inscription et non vérité de l'accord) ; recommandation motivée | 0,5 |

**Réponse attendue**

*Critères et besoin réel* (item 1). Un **registre distribué** est **répliqué entre les nœuds** de plusieurs participants et mis à jour selon une règle de **consensus**, sans administrateur unique ; chaque inscription, horodatée et chaînée aux précédentes, est pratiquement inaltérable ; une **base centralisée** est tenue par un administrateur auquel les utilisateurs font confiance (F11 § 1). ISO 22739:2024 n'en fixe que le **vocabulaire** (annexe 3.6). Sa valeur ajoutée se juge par une grille (F11 § 2.2) : plusieurs acteurs écrivent-ils dans le même registre ? se défient-ils, sans tiers de confiance accepté ? faut-il une preuve horodatée et inaltérable ? les données peuvent-elles être partagées ? le volume, l'intégration, le coût et l'énergie sont-ils compatibles ? Si l'une des deux premières réponses est négative (un seul acteur écrit, ou les acteurs se font confiance ou acceptent un tiers de confiance), une base centralisée suffit.
- **Deux parties écrivent**, le fabricant (l'accord) et le groupe (les ventes) : la première condition est en partie remplie ;
- mais les **litiges** (1 M€ contestés, 400 k€ abandonnés en 2028) viennent d'**accords introuvables**, dispersés dans les messageries, sur trente portails et dans des tableurs, et de ventes **non rattachées** à un accord : c'est un problème d'organisation et de données, non de défiance entre partenaires : les fabricants ont remboursé sans contestation environ 11 M€ sur 12, la relation fonctionne ;
- l'**effet de réseau** manque : **trois fabricants sur 180**, **5 %** des accords, et les deux premiers fabricants de pompes à chaleur refusent.

*Alternative, limites et recommandation* (item 2).
- **Alternative centralisée** : mettre en service la **fonction de gestion des accords du progiciel** : chaque accord reçoit un numéro, ses quantités et sa durée ; chaque vente au prix dérogatoire est **rattachée** à l'accord au moment de la vente ; la demande de remboursement est produite par le progiciel avec la référence de l'accord ; un **échange mensuel de fichiers** avec les fabricants volontaires permet de rapprocher les deux listes ; les accords reçus par courriel sont saisis dans le progiciel avant toute vente.
- **Limites ou coûts** (deux attendues) :
  - **le coût** : registre 90 + 3 × 150 = **540 k€** sur trois ans, contre 60 + 3 × 10 = **90 k€** pour la fonction du progiciel, six fois moins ; avec 5 % des accords, le registre éviterait au mieux 5 % des 400 k€ abandonnés, soit environ **20 k€ par an** ;
  - **une décentralisation de façade** : TRESSALYS exploiterait les nœuds des fabricants qui n'en veulent pas ; la confiance repose alors sur un tiers, une jeune entreprise dont le groupe dépendrait ;
  - **les données personnelles** : le nom de l'installateur, souvent un artisan en nom propre, et l'adresse du chantier, chez un particulier, seraient inscrits dans un registre inaltérable partagé, à rebours de la minimisation et de la durée de conservation limitée (annexe 3.6) ;
  - **l'intégrité n'est pas la vérité** : le registre prouve qu'une inscription n'a pas changé, non que la vente rattachée à l'accord est juste ; une erreur de saisie deviendrait inaltérable (F11 § 2.3).

**Recommandation** : **ne pas retenir** le registre de TRESSALYS et mettre en service la **fonction du progiciel**, avec une règle simple : aucune vente au prix dérogatoire sans numéro d'accord. Le registre distribué serait à réexaminer si une démarche de la profession réunissait de nombreux distributeurs et fabricants, chacun exploitant son nœud, et si seules des empreintes des accords, sans donnée personnelle, étaient inscrites.

**Réponses tolérées**
- Essai limité aux trois fabricants intéressés, si le candidat le conditionne à des nœuds exploités par les participants, à l'absence de données personnelles inscrites et à la mise en service préalable de la fonction du progiciel.
- Alternative fondée sur un portail d'échange des accords entre le groupe et les fabricants, relié au progiciel, si elle est centralisée et rattache chaque vente à un accord.
- Mention, en une phrase, d'un consensus économe en énergie (validation entre membres identifiés, sans calcul intensif) comme point non bloquant.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la justesse des accords inscrits (`ET-08` blockchain confondue avec une base de données distribuée).
- *Avantages sans limites* : promesse de « régler tous les litiges » acceptée sans examen du besoin ni de l'adhésion des fabricants (`ET-19` opportunités sans risques).
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* ; développement technique, jetons ou droit de la concurrence — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué, grille d'opportunité, limites | nœuds, consensus, inaltérabilité ; plusieurs acteurs qui écrivent sans se faire confiance ; base centralisée ; données saisies, données personnelles, coût, intégration | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques du système d'information (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (démarche de détection, d'évaluation et de traitement, cotation, traitement, apports et limites de l'IA) ; `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » (classement, cartographie probabilité × impact). Limites : aucune qualification pénale, aucune sanction, aucune analyse juridique ; aucun système d'IA classé dans une catégorie de risque ; aucun test technique de sécurité ; ni analyse d'impact sur l'activité ni ateliers détaillés d'une méthode ; l'architecture des accès relève de la question 3.4.

**Annexes mobilisées** : annexe 3.3 (cinq situations, échelle de cotation et zones), annexe 3.6 (RGPD, AI Act, ISO/IEC 27001:2022, EBIOS Risk Manager) et annexe 1.1 (31 000 installateurs clients, 18 agences d'HALDREVIN, progiciel de négoce depuis 2015, commande en ligne à 18 % du chiffre d'affaires).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Typologie présentée (cybermenace, défaillance opérationnelle, risque réglementaire, risque métier) et démarche décrite : détection (veille, incidents, signalements, enquêtes, supervision), évaluation (probabilité × impact sur une échelle commune, cartographie), traitement (réduire, éviter, transférer, accepter ; responsable, échéance, suivi), en intégrant les dimensions réglementaires (RGPD, AI Act), éthiques (loyauté envers les clients, usage responsable de l'IA) et technologiques ; une méthode comme EBIOS Risk Manager citée en principe | 0,5 |
| 2 | Cinq situations classées selon la typologie, chacune formulée comme un événement (cause → événement → conséquence) ; un classement double est accepté s'il est argumenté | 0,5 |
| 3 | Cotations justifiées par l'échelle de l'annexe et placement sur la cartographie : S1, S2 et S3 en zone rouge (12), S4 (8) et S5 (8) en zone orange | 0,5 |
| 4 | Traitement de S1, les faux courriels aux installateurs : mesures techniques, organisationnelles et humaines appliquées (protection du nom de domaine et authentification des courriels du groupe, coordonnées bancaires figées sur les factures et jamais modifiées par courriel, information des installateurs, recherche de l'origine de la fuite, notification si des données personnelles ont fuité) | 0,5 |
| 5 | Traitement de S2, le rançongiciel : sauvegardes isolées et hors ligne, restaurations testées, séparation du réseau d'HALDREVIN, plan de continuité des agences en mode dégradé | 0,5 |
| 6 | Traitement de S3, l'IA générative des vendeurs : interdiction des données identifiantes et des prix nets dans les outils grand public, outil d'IA fourni et encadré par le groupe, charte, formation à la maîtrise de l'IA, relecture humaine de tout devis | 0,5 |
| 7 | Apports de l'IA (détection des courriels frauduleux et des comportements anormaux, alerte sur les changements de coordonnées, contrôle de vraisemblance des tarifs, outil d'IA encadré) et limites (faux positifs et faux négatifs, attaques elles-mêmes augmentées par l'IA, hallucinations, explicabilité, données à protéger, contrôle humain nécessaire) | 0,5 |

Les items 4 à 6 sont acquis si le traitement porte sur les trois situations de la zone rouge, quelle que soit la cotation exacte retenue ; un traitement qui se réduit à l'achat d'un outil vaut au plus la moitié de l'item. Une cotation différente d'un niveau est acceptée si elle est justifiée par l'échelle ; si elle modifie les trois risques les plus élevés, les items 4 à 6 sont appréciés sur les trois risques retenus par le candidat.

**Réponse attendue**

*Typologie et démarche* (item 1). Un risque lié au SI est un **événement redouté**, décrit par sa **cause** et sa **conséquence**, apprécié par sa **probabilité** et son **impact**. On distingue (F12 § 0 et § 5) :
- la **cybermenace** : un acte malveillant contre le SI ou ses utilisateurs (hameçonnage, usurpation, fraude au changement de coordonnées bancaires, rançongiciel), aujourd'hui rendu plus crédible par l'IA ;
- la **défaillance opérationnelle** : une panne, une erreur, une obsolescence ou la défaillance d'un prestataire qui interrompt ou fausse le service ;
- le **risque réglementaire** : un manquement à une règle applicable, ici le RGPD ou l'AI Act (annexe 3.6) ;
- le **risque métier** : une atteinte à l'activité, aux clients, à la marge ou à la réputation, née de l'usage du SI.

La **démarche** suit trois temps : **détecter** (veille sur les menaces, signalements des clients et des salariés, incidents, enquêtes d'usage, supervision du SI) ; **évaluer** (cotation de la probabilité et de l'impact sur une échelle commune, cartographie, priorités) ; **traiter** (réduire, éviter, transférer, accepter, avec un responsable, une échéance et un suivi du risque résiduel). Elle intègre trois dimensions : **réglementaire** (sécurité des données personnelles, notification d'une violation, maîtrise de l'IA), **éthique** (loyauté envers les installateurs exposés à la fraude, usage responsable de l'IA, transparence) et **technologique** (sauvegardes, segmentation, obsolescence). Une méthode comme **EBIOS Risk Manager** (annexe 3.6) structure cette appréciation, notamment par l'écosystème (prestataires, clients) ; ISO/IEC 27001:2022 en fait un processus d'amélioration continue (F12 § 2).

*Classement et cotation des cinq situations* (items 2 et 3).

| Situation (cause → événement → conséquence) | Type | Probabilité | Impact | Niveau et zone |
|---|---|---|---|---|
| **S1 – De faux courriels détournent les paiements des installateurs** : adresse proche de celle du groupe, données de commandes réelles → installateurs qui paient sur un faux compte → pertes chez les clients, confiance atteinte, fuite de données probable | cybermenace (usurpation, fraude au changement de coordonnées bancaires) ; dimension métier et éthique | **4** : trois vagues en trois mois, « plusieurs fois par an » | **3** : de nombreux clients touchés (soixante signalements), 210 k€ perdus, données de commandes probablement compromises | **12, rouge** |
| **S2 – Un rançongiciel arrête des agences** : sauvegardes sur le même réseau, réseau relié à celui du groupe → chiffrement des serveurs et des sauvegardes → agences arrêtées, données perdues, propagation possible au groupe | cybermenace, avec une défaillance opérationnelle (sauvegardes non isolées) | **3** : déjà arrivé dans le groupe en octobre 2028, cause non corrigée | **4** : 18 agences en mode dégradé pendant quatre jours, livraisons arrêtées, environ 0,6 M€ de chiffre d'affaires perdu, neuf jours de données perdus | **12, rouge** |
| **S3 – Des données de clients confiées à un assistant d'IA grand public** : comptes personnels gratuits, aucun outil fourni → prix nets et coordonnées réutilisables par le fournisseur, contenu inventé dans un devis → manquement à la protection des données, fuite de prix confidentiels, devis faux | risque réglementaire (RGPD, maîtrise de l'IA) et risque métier (confidentialité des prix, qualité des devis) ; dimension éthique | **4** : se produit déjà chaque semaine, pour un vendeur sur trois | **3** : atteinte à des données personnelles d'installateurs et de particuliers ; prix nets exposés | **12, rouge** |
| **S4 – Le progiciel de négoce privé de correctifs** : fin du support après le 31/12/2031, passage à la version courante long et souvent retardé → progiciel exploité sans correctifs de sécurité → vulnérabilité du cœur du SI (achats, stocks, ventes, prix, facturation) | défaillance opérationnelle (obsolescence, dépendance à l'éditeur) | **2** : possible dans les trois ans (un projet sur trois dépasse d'un an, ce qui conduirait au-delà de fin 2031) | **4** : toutes les agences dépendent du progiciel | **8, orange** |
| **S5 – Un prix erroné publié en ligne** : import d'un tableur sans contrôle de vraisemblance → borne au dixième de son prix pendant six heures → 90 commandes honorées à perte | risque métier (marge, image), né d'une défaillance opérationnelle | **4** : deux erreurs en 2028, une en avril 2029 : plusieurs fois par an | **2** : quelques clients, perte d'environ 60 k€ (moins de 100 k€) | **8, orange** |

*Le traitement des trois risques de la zone rouge* (items 4 à 6).

| Risque | Option | Mesures (dimensions) | Responsable et échéance |
|---|---|---|---|
| **S1 – Faux courriels** (item 4) | réduire | **technologique** : protéger le nom de domaine du groupe et authentifier ses courriels pour que les messageries des clients rejettent les imitations ; surveiller les noms de domaine proches ; **organisationnelle** : coordonnées bancaires du groupe imprimées sur chaque facture émise par la plateforme agréée et **jamais modifiées par courriel** ; numéro d'appel unique pour vérifier toute demande ; **humaine et éthique** : prévenir sans délai les 31 000 clients (courriel, comptoirs, site), accompagner les sept installateurs victimes ; **réglementaire** : rechercher l'origine des données de commandes et, si une violation est établie, la notifier à l'autorité de contrôle dans les 72 heures (annexe 3.6) | direction des systèmes d'information et direction commerciale ; information des clients en mai 2029, protection du nom de domaine en juin 2029 |
| **S2 – Rançongiciel** (item 5) | réduire, puis transférer le risque résiduel | **sauvegardes isolées** du réseau, dont une copie hors ligne et non modifiable, pour HALDREVIN comme pour le groupe ; **restaurations testées** chaque trimestre ; **séparation** du réseau d'HALDREVIN de celui du groupe (question 3.4) ; **plan de continuité** des agences (vente au comptoir en mode dégradé, liste des clients et des prix consultable hors ligne) et **plan de reprise** avec une durée d'interruption et une perte de données maximales fixées ; correctifs de sécurité appliqués ; une cyberassurance peut couvrir le risque résiduel | direction des systèmes d'information et équipe informatique d'HALDREVIN ; sauvegardes isolées avant septembre 2029, premier test de restauration avant fin 2029 |
| **S3 – IA générative grand public** (item 6) | réduire (éviter pour les données identifiantes) | **réglementaire** : interdire la saisie de prix nets et de données identifiantes dans les outils grand public, conformément à la minimisation et à la sécurité des données (annexe 3.6) ; **technologique** : fournir un **assistant d'IA sous contrat**, sans réutilisation des données, hébergé dans l'Union européenne, avec un modèle de devis ; **humaine** : **charte** d'usage de l'IA et **formation** des vendeurs à la maîtrise de l'IA, obligatoire depuis le 2 février 2025 (annexe 3.6 ; F13 § 4) ; **éthique** : relecture humaine de tout devis avant envoi, responsabilité du vendeur maintenue | direction commerciale, direction des systèmes d'information et personne chargée de la protection des données ; interdiction et charte en juin 2029, outil encadré fin 2029 |

S4 et S5, en zone orange, sont à traiter dans l'année : calendrier du passage à la version courante avec une marge avant fin 2031 et suivi en comité de direction (S4) ; contrôle de vraisemblance des prix importés et validation à deux personnes au-delà d'un écart (S5).

*Ce que l'IA peut apporter, et ses limites* (item 7).
- **Apports** : des outils d'**apprentissage automatique** repèrent les courriels frauduleux et les noms de domaine imitant le groupe ; une **analyse des comportements** détecte des connexions ou des chiffrements de fichiers inhabituels, signe d'un rançongiciel en cours ; un **contrôle de vraisemblance** signale un prix importé très éloigné du prix habituel (S5) ; une **IA générative encadrée** aide les vendeurs sans exposer les données (S3) (F13 § 2).
- **Limites** : les **fausses alertes** et les **attaques non vues** (une alerte est une probabilité, non une preuve) ; les attaquants utilisent eux aussi l'IA pour écrire des courriels sans fautes et imiter une signature ; l'IA générative **invente** des contenus plausibles (la puissance inventée de S3) ; les outils doivent être **expliqués** et nourris de données que le groupe doit protéger ; aucune IA ne remplace les mesures simples (sauvegardes isolées, coordonnées figées, contre-appel). Elle reste sous **contrôle humain** (F13 § 3).

**Réponses tolérées**
- S1 classée aussi en risque métier (confiance des clients) ou S5 en défaillance opérationnelle, si le classement est argumenté.
- Cotation de S5 à 3 en probabilité (niveau 6, zone orange), si elle est justifiée : la zone et les trois risques les plus élevés ne changent pas.
- Cotation de S4 à 3 en probabilité (fin du support certaine, retard fréquent) : zone rouge, si elle est justifiée ; le candidat traite alors quatre risques ou en retient trois de façon motivée.
- Mention de la responsabilité du fournisseur de l'outil d'IA comme prestataire traitant des données pour le compte du groupe, en principe.
- Mention de l'obligation de transparence de l'AI Act si l'assistant rédige des contenus remis aux clients, en principe.

**Erreurs fréquentes**
- *Typologie récitée sans cotation ni traitement*, ou risques formulés comme des thèmes (« la cybersécurité ») plutôt que comme des événements (`JUR-T01` contextualiser chaque notion ; `JUR-T03` analyser et argumenter, ne pas décrire).
- *IA présentée comme infaillible*, ou solution unique à tous les risques (`ET-19` opportunités sans risques) ; *IA générative confondue avec l'apprentissage automatique* (`ET-09` IA générative confondue avec l'apprentissage automatique).
- *Usage d'outils non approuvés réduit à une faute individuelle*, sans offre officielle ni charte (`JUR-S07` SI fantômes et BYOD).
- *Qualification pénale de la fraude*, sanction, test technique ou classement de l'assistant dans une catégorie de risque de l'AI Act — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI, cotation et traitement | cybermenaces, défaillances, risques réglementaires et métiers ; probabilité, impact, options de traitement ; menaces augmentées par l'IA ; sauvegardes hors ligne | F12 § 0, § 4 et § 5 | notion de cours |
| EBIOS Risk Manager | méthode d'appréciation des risques numériques, en principe | `ebios_rm_1_5` ; F12 § 2 | version 1.5 (2024) |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, amélioration continue | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Intelligence artificielle | apprentissage automatique et IA générative ; cybersécurité défensive et offensive ; hallucination, confidentialité ; charte et formation | F13 § 1 à § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026 ; aucun système classé | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | minimisation, sécurité, notification d'une violation sous 72 heures | `rgpd` ; F15 § 4 et § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – L'architecture de confiance du groupe (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre d'architecture, authentification forte, accès conditionnel, micro-segmentation, chiffrement, signature électronique au sens du règlement eIDAS, indicateur d'efficacité). Limites : aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; ni politique de sécurité ni rôles de sécurité.

**Annexes mobilisées** : annexe 3.4 (architecture actuelle, résumé de la doctrine Zero Trust, demande de M. SORVANDE), annexe 3.6 (Zero Trust, eIDAS, ISO/IEC 27001:2022, RGPD) et annexe 1.1 (88 agences ouvertes de 7 h à 18 h, 140 technico-commerciaux itinérants, 120 chauffeurs-livreurs, 31 000 clients, plateforme automatisée, rachat d'HALDREVIN).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Principes présentés : Zero Trust comme cadre d'architecture et non produit (aucune confiance liée à la place dans le réseau, chaque accès vérifié selon l'identité, l'équipement et le contexte, moindre privilège, surveillance continue, démarche progressive) ; authentification forte (deux facteurs de nature différente) ; accès conditionnel ; micro-segmentation contre les déplacements d'un attaquant ; chiffrement des données stockées et des échanges ; signature électronique et ses niveaux | 0,5 |
| 2 | Authentification des vendeurs au comptoir et des technico-commerciaux : comptes nominatifs, fin de la session commune, facteur de possession rapide au comptoir (badge personnel) sans ralentir l'affluence, second facteur pour les accès itinérants | 0,5 |
| 3 | Authentification des chauffeurs-livreurs et des installateurs clients : terminal verrouillé et lié à son chauffeur avec un code personnel ; comptes nominatifs par salarié de l'installateur, gérés par le dirigeant, second facteur pour les opérations sensibles | 0,5 |
| 4 | Deux règles d'accès conditionnel précises (par exemple la télémaintenance des automates ouverte à la demande, pour une durée limitée, par compte nominatif et limitée à la zone des automates ; un accès itinérant autorisé seulement depuis un portable du groupe chiffré et à jour ; une commande livrée à une nouvelle adresse qui exige une nouvelle authentification) | 0,5 |
| 5 | Segmentation du réseau (zones des agences, de la plateforme et des automates, du siège et des serveurs, d'HALDREVIN, des visiteurs ; échanges limités au nécessaire) et chiffrement (portables, terminaux, échanges, sauvegardes) appliqués aux faits de l'annexe | 0,5 |
| 6 | Signature des devis : signature électronique avancée au sens du règlement eIDAS (signataire identifié, lien univoque, modification ultérieure détectable), horodatage, version figée ; signature qualifiée non nécessaire pour un devis courant | 0,5 |
| 7 | Un indicateur d'efficacité complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Les principes d'une architecture de confiance* (item 1). Le **modèle Zero Trust** est un **cadre d'architecture**, et non un produit : être dans le réseau ne donne droit à **aucune confiance** ; **chaque accès** est vérifié selon l'**identité** de l'utilisateur, l'**état de son équipement** et le **contexte**, autorisé pour le **seul besoin** (moindre privilège), puis **surveillé** ; il se met en place **par étapes** et complète la défense en profondeur (annexes 3.4 B et 3.6 ; F12 § 3). Il s'appuie sur :
- l'**authentification forte** : au moins **deux facteurs de nature différente** (ce que l'on sait, ce que l'on possède, ce que l'on est), à distinguer de l'identification (dire qui l'on est) et de l'autorisation (ce que l'on a le droit de faire) ;
- l'**accès conditionnel** : une règle qui accorde, restreint ou refuse l'accès selon le contexte (équipement, lieu, horaire, sensibilité de l'opération) ;
- la **micro-segmentation** : le découpage du réseau en zones fines aux échanges limités, qui empêche un attaquant ou un rançongiciel de passer d'une zone à l'autre ;
- le **chiffrement** des données stockées et échangées, qui les rend illisibles sans la clé en cas de vol ou d'interception ;
- la **signature électronique**, qui identifie le signataire et garantit l'intégrité d'un document, à trois niveaux au sens du règlement eIDAS (annexe 3.6).

*L'authentification de quatre publics* (items 2 et 3).

| Public | Architecture proposée | Fait de l'annexe 3.4 |
|---|---|---|
| **Vendeurs au comptoir** (item 2) | **comptes nominatifs** et fin de la session commune ; **badge personnel** posé sur le lecteur du poste (facteur de possession) et code court : un changement de vendeur en quelques secondes, sans ralentir le comptoir à 7 heures ; verrouillage automatique du poste quand le vendeur s'éloigne ; chaque vente, remise et ajustement imputé à son auteur | session commune, vendeurs connectés sous l'identifiant du premier arrivé, aucun second facteur |
| **Technico-commerciaux itinérants** (item 2) | **second facteur** (application sur le téléphone professionnel) pour tout accès au logiciel de relation client et au progiciel hors des agences ; portable **enregistré** auprès du groupe | accès depuis n'importe quel réseau par identifiant et mot de passe ; quatre portables volés en 2028 |
| **Chauffeurs-livreurs** (item 3) | terminal **verrouillé** par un code personnel (ou une empreinte) et attribué nominativement au chauffeur pour sa tournée ; **gestion de flotte mobile** : verrouillage et effacement à distance, applications limitées à la tournée ; données de la tournée effacées du terminal en fin de journée | 120 terminaux sans verrouillage qui affichent adresses, noms, téléphones et photos ; six perdus ou volés en 2028 |
| **Installateurs clients** (item 3) | **un compte par salarié** de l'installateur, créé et retiré par le dirigeant (référent du compte), avec des droits limités (commander, consulter les prix nets, gérer les adresses) ; **second facteur** pour la connexion depuis un nouvel appareil et pour les opérations sensibles | compte unique partagé ; douze commandes passées par un ancien salarié et livrées sur un autre chantier |

*Deux règles d'accès conditionnel* (item 4).
1. **Télémaintenance des automates** : l'accès de l'éditeur n'est ouvert qu'**à la demande**, pour une **durée limitée**, après validation par la plateforme, par un **compte nominatif** par technicien avec second facteur ; il ne donne accès qu'à la **zone des automates** et chaque session est **journalisée**. Fait : accès permanent, compte partagé, personne ne sait qui se connecte, accès possible aux serveurs du siège.
2. **Accès itinérant** : le logiciel de relation client et le progiciel ne sont accessibles hors des agences que depuis un **portable du groupe enregistré, chiffré et à jour**, avec second facteur ; une connexion depuis un pays ou à un horaire inhabituels déclenche une nouvelle authentification et une alerte. Fait : accès depuis n'importe quel réseau, portables non chiffrés.

Autres règles acceptées : commande livrée à une **nouvelle adresse** de chantier ou montant inhabituel → nouvelle authentification de l'installateur ; accès au progiciel depuis un poste de comptoir **en dehors des heures d'ouverture** refusé.

*Segmentation et chiffrement* (item 5).
- **Segmentation** : le réseau unique est découpé en **zones** aux échanges limités au nécessaire : agences (postes de comptoir), plateforme et **automates**, serveurs du siège, **HALDREVIN**, accès des prestataires, visiteurs ; un poste d'agence ne joint plus les automates ; le réseau d'HALDREVIN ne communique avec celui du groupe que pour les échanges utiles, ce qui aurait contenu le rançongiciel d'octobre 2028 sans compter sur une coupure de maintenance.
- **Chiffrement** : disques des 140 portables et stockage des 120 terminaux chiffrés (un vol n'expose plus les prix nets ni les adresses des chantiers) ; échanges chiffrés entre les agences, la plateforme et le siège, et sur le site de commande ; sauvegardes chiffrées. Ces mesures protègent les données personnelles des installateurs et des particuliers, comme le demande le RGPD (annexe 3.6).

*La signature des devis* (item 6). Le devis est accepté par **signature électronique avancée** au sens du règlement eIDAS : signataire **identifié** (compte nominatif de l'installateur ou code reçu sur son téléphone), signature liée au devis **de manière univoque**, **toute modification ultérieure détectable** ; **horodatage électronique** et version du devis **figée** dans le progiciel. La signature qualifiée, équivalente à une signature manuscrite, n'est pas nécessaire pour un devis courant ; elle peut être réservée aux très gros chantiers. Elle répond aux 40 litiges de 2028 sur la version, les quantités ou les prix.

*L'indicateur d'efficacité* (item 7, un seul attendu) : **taux de comptes nominatifs protégés par un second facteur** = nombre de comptes actifs des salariés et des installateurs, nominatifs et protégés par un second facteur / nombre total de comptes actifs ; source : annuaire des comptes du groupe et comptes de la commande en ligne ; fréquence mensuelle ; cible 100 % fin 2030 ; axe processus.

La démarche est **progressive** : comptes nominatifs, séparation d'HALDREVIN et télémaintenance d'abord (risques avérés), puis segmentation complète, chiffrement et signature des devis ; elle s'inscrit, en principe, dans une démarche de management de la sécurité conforme à ISO/IEC 27001:2022 (contrôle des accès, authentification, cryptographie, réseaux, fournisseurs : annexe 3.6), sans démarche de certification.

**Réponses tolérées**
- Autre indicateur complet qui mesure l'efficacité d'une mesure : **délai moyen de retrait des droits au départ d'un salarié** = somme des délais entre la date de départ et la désactivation des comptes / nombre de départs du mois ; source : registre des départs de la direction des ressources humaines et journal de l'annuaire des comptes ; mensuelle ; cible moins d'un jour ouvré fin 2029 ; axe processus ; ou **taux de devis acceptés par signature électronique avancée** = nombre de devis acceptés par signature électronique avancée / nombre de devis acceptés ; source : progiciel de négoce et service de signature ; mensuelle ; cible 80 % fin 2030 ; axe client.
- Biométrie du téléphone ou du terminal comme second facteur, si le candidat la présente comme un facteur parmi d'autres et maintient un recours en cas d'échec.
- Signature électronique simple pour les petits devis, si le candidat en explique la force probante plus faible et maintient l'identification et l'horodatage.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit* à acheter (`JUR-S03` Zero Trust, cadre architectural et non solution logicielle ; `ET-04` Zero Trust présenté comme un produit).
- *Authentification forte confondue avec un mot de passe complexe* ; identification, authentification et autorisation confondues (`ET-28` identification, authentification et autorisation confondues) ; *gestion de flotte mobile confondue avec la gestion des données de référence* (`ET-13` MDM sans précision).
- *Sécurité réduite à une liste d'outils*, sans lien avec les faits ni indicateur, ou indicateur incomplet (`JUR-S05` mesures opérationnelles cohérentes ; `ET-18` indicateurs génériques).
- *Paramétrage d'équipements, test technique de sécurité ou démarche de certification* — non attendus (`JUR-T07` répondre à la seule question posée) ; *norme, référentiel et solution confondus* (`JUR-S06` confondre référentiels, normes et solutions techniques).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle Zero Trust | cadre d'architecture, aucune confiance implicite, accès vérifié en contexte, zones, démarche progressive | `zero_trust_anssi` ; F12 § 3 | avis de 2021 |
| Architecture de confiance | authentification multifacteur, accès conditionnel, gestion des identités et des accès, gestion de flotte mobile, micro-segmentation, chiffrement, indicateurs d'efficacité | F12 § 3 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; mesures sur les accès, l'authentification, la cryptographie, les réseaux, les fournisseurs | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Règlement eIDAS | services de confiance ; signature simple, avancée, qualifiée ; horodatage | `eidas_910_2014`, `eidas2` ; F06 § 5 | en vigueur |
| RGPD | sécurité des données des installateurs, des particuliers et des salariés | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Une trajectoire de numérique responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (choix d'hébergement selon l'énergie, la localisation et la dépendance, tension entre IA et sobriété, modèles frugaux, sobriété des services, trajectoire suivie par des indicateurs). Limites : aucun calcul d'émissions, aucun chiffre d'étude sur l'empreinte du numérique, aucun assujettissement à un cadre, aucun calcul de rentabilité ; ni grille de maturité, ni mesure de l'empreinte, ni données d'un état de durabilité.

**Annexes mobilisées** : annexe 3.5 (deux salles, trois options d'hébergement, assistant de dimensionnement, catalogue en ligne, demande de la directrice générale), annexe 3.6 (RGESN, AI Act, RGPD) et annexe 1.1 (140 000 références, rachat d'HALDREVIN, quatrième objectif de « Cap Chantier 2032 » : réduire l'empreinte environnementale du système d'information).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Leviers présentés : hébergement (efficacité énergétique, électricité bas-carbone, récupération de chaleur, mutualisation, localisation et droit applicable, durée de vie des serveurs), modèles d'IA frugaux (modèle adapté à la tâche, mesure de la consommation, usage réservé à ce qui a de la valeur), sobriété des services (questionner le besoin, écoconception RGESN, contenus adaptés, purge des données) ; numérique responsable non réduit à l'électricité, intégré à la gouvernance du SI | 0,5 |
| 2 | Trois options comparées selon quatre critères justifiés par l'annexe (par exemple empreinte environnementale, localisation et maîtrise des données, continuité, dépendance et réversibilité, coût et délai) | 0,5 |
| 3 | Option retenue et motivée (la colocation régionale : PUE 1,3, électricité bas-carbone, chaleur récupérée, serveurs récents conservés, données en France, secours au siège, six mois, coût sur trois ans inférieur à la modernisation), avec ses conditions (engagements chiffrés au contrat, réversibilité) | 0,5 |
| 4 | Position argumentée sur l'assistant : le modèle spécialisé plus petit (90 % de réponses justes contre 85 %, environ dix fois moins d'électricité par réponse, données des logements conservées, périmètre limité) ; le calcul reste fait par les règles de la profession ; information des utilisateurs et contrôle humain | 0,5 |
| 5 | Position argumentée sur le catalogue : sobriété (images adaptées à l'écran et compressées, vidéos à la demande et non pour toutes les pompes à chaleur, purge des médias des références jamais consultées, une seule copie de travail), avec le bénéfice pour les installateurs sur chantier (affichage plus rapide en réseau mobile) | 0,5 |
| 6 | Trajectoire en trois étapes datées jusqu'en 2032, cohérente avec les choix précédents (décider et lancer ; regrouper et mettre en sobriété ; ancrer dans la gouvernance du SI et généraliser) | 0,5 |
| 7 | Deux indicateurs complets (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Les leviers d'une transition numérique responsable* (item 1). Une stratégie de transition numérique responsable réduit l'empreinte du SI **dans la durée** et l'intègre à la **gouvernance du SI** (choix d'architecture, contrats, projets), au lieu d'en faire un ajout marginal (F14 § 3 et § 5) :
- **l'hébergement** : un centre de données **efficace** (PUE proche de 1), alimenté par une **électricité bas-carbone**, qui **récupère sa chaleur**, mutualisé ; la **localisation** et le **droit applicable** au prestataire comptent pour la maîtrise des données ; garder les **serveurs** récents, car leur fabrication pèse dans l'empreinte, au même titre que l'électricité ;
- **les modèles d'IA frugaux** : choisir le **plus petit modèle qui suffit** à la tâche, mesurer sa consommation avant de le déployer, réserver l'IA aux usages qui ont de la valeur : l'IA et les données massives sont en tension avec la sobriété ;
- **la sobriété des services** : **questionner le besoin** avant l'efficacité, **écoconcevoir** les services (RGESN, annexe 3.6 : contenus adaptés à l'écran, service utilisable sur des équipements anciens), **purger** les données inutiles et éviter les copies multiples.
Le **numérique responsable ne se réduit pas à l'électricité** : fabrication des équipements, volumes de données, usages et durée de vie comptent aussi.

*La comparaison des trois options* (item 2).

| Critère | Option 1 – Salle du siège modernisée | Option 2 – Colocation régionale | Option 3 – Nuage public |
|---|---|---|---|
| **Empreinte environnementale** | PUE 2 → 1,6, électricité sans engagement d'origine, chaleur rejetée ; serveurs récents conservés | PUE **1,3**, électricité **bas-carbone** garantie, **chaleur récupérée** pour un réseau de chaleur ; serveurs récents conservés | PUE moyen 1,2 annoncé, mais origine de l'électricité variable et **aucune donnée propre au groupe** ; **85 serveurs arrêtés sans réemploi**, dont la moitié a moins de cinq ans : l'efficacité affichée masque un gaspillage de matériel |
| **Localisation et maîtrise des données** | en France, dans les locaux | en France, prestataire établi en France, accès réservé au groupe | dans l'Union européenne, mais **fournisseur soumis aussi au droit de son pays d'origine** : hébergé dans l'Union européenne ne signifie pas souverain |
| **Continuité** | un seul site : une panne ou un sinistre arrête tout | deux salles séparées et un secours au siège | plusieurs centres : bonne continuité |
| **Dépendance et réversibilité** | aucune | contrat de cinq ans, serveurs propriété du groupe : sortie possible | outils propres au fournisseur, données sortantes facturées, progiciel non pris en charge : forte dépendance |
| **Coût et délai** | 1,2 + 3 × 0,3 = **2,1 M€** sur trois ans ; 12 mois | 0,3 + 3 × 0,4 = **1,5 M€** sur trois ans ; **6 mois** | 0,4 M€ puis 0,5 à 0,7 M€ par an, selon l'usage ; 18 mois et progiciel à faire évoluer |

*L'option retenue* (item 3) : la **colocation régionale** (option 2). Elle est la meilleure sur l'empreinte réelle (électricité bas-carbone, chaleur récupérée, serveurs conservés), garde les données **en France** chez un prestataire qui n'a pas accès aux serveurs, apporte un **secours** que la salle unique du siège n'offre pas, se fait en **six mois**, avant le remplacement des climatiseurs, et coûte moins que la modernisation. Conditions : **engagements chiffrés au contrat** (PUE, origine de l'électricité, chaleur récupérée, relevés mensuels transmis au groupe), **réversibilité** organisée en fin de contrat, accès physiques et journaux sous le contrôle du groupe. Le nuage public pourra être réexaminé application par application, après le passage du progiciel à la version courante.

*L'assistant de dimensionnement* (item 4). Retenir le **modèle spécialisé plus petit** : à l'essai, il donne **plus de réponses justes** (90 % contre 85 %), consomme **environ dix fois moins d'électricité par réponse**, **garde les données des logements** dans le SI du groupe (protection des données personnelles des particuliers dès la conception, annexe 3.6) et ne répond qu'au dimensionnement : un modèle **adapté à la tâche** suffit, un grand modèle généraliste qui « répond à tout » n'apporte rien ici. Son coût n'est pas plus élevé sur trois ans (200 + 3 × 60 = 380 k€ contre 3 × 150 = 450 k€), sans calcul de rentabilité demandé. Conditions : la **puissance reste calculée** par les règles de la profession, l'assistant n'aide qu'à décrire le logement et à choisir le matériel ; une réponse sur dix reste fausse, d'où une **validation** par l'installateur ou le technico-commercial ; les utilisateurs sont **informés** qu'ils échangent avec un système d'IA (transparence, annexe 3.6) ; la consommation par réponse est suivie.

*Le catalogue en ligne* (item 5). Le catalogue est un **service à rendre sobre**, au bénéfice même des installateurs : une page de **8 Mo** met **10 secondes** à s'afficher sur un chantier alors que **70 %** des consultations viennent d'un téléphone. Position : **adapter et compresser** les images à l'écran qui les affiche (RGESN, annexe 3.6) ; **vidéos chargées à la demande**, et non une vidéo en très haute définition pour chaque pompe à chaleur : réserver la vidéo aux produits dont l'installation le justifie ; **purger ou archiver** les médias des **70 000 références** jamais consultées en 2028 ; **une seule copie de travail** plus la sauvegarde, au lieu de trois copies ; règle d'écoconception pour tout nouveau contenu. Le volume de **60 To**, qui croît de 30 % par an, doit baisser au lieu de croître.

*La trajectoire jusqu'en 2032* (item 6).
1. **2029-2030 – Décider et lancer** : choix de la colocation régionale et contrat assorti d'engagements environnementaux ; règles d'écoconception du catalogue et premières purges ; choix du modèle spécialisé pour l'assistant ; mesure des indicateurs de départ.
2. **2030-2031 – Regrouper et rendre sobre** : déménagement des deux salles (fin de la salle d'HALDREVIN), réemploi ou recyclage tracé des serveurs retirés ; images adaptées et vidéos à la demande sur tout le catalogue ; assistant en service avec suivi de sa consommation.
3. **2031-2032 – Ancrer et généraliser** : critères de numérique responsable dans tous les projets et contrats du SI (RGESN pour les nouveaux services, mesure avant tout déploiement d'IA), revue annuelle des indicateurs en comité de direction, durée d'usage des serveurs et des équipements allongée.

*Deux indicateurs complets* (item 7).
- **PUE de l'hébergement du groupe** = énergie totale consommée par l'hébergement / énergie consommée par les équipements informatiques ; source : relevés mensuels du centre de données en colocation ; fréquence mensuelle ; cible 1,3 au plus en 2031 ; axe environnement.
- **Poids moyen d'une page de produit** = volume de données transférées pour l'affichage des pages de produit / nombre de pages de produit affichées ; source : mesures d'audience et de performance du site et de l'application ; fréquence mensuelle ; cible 1 Mo au plus fin 2030 ; axe environnement.

**Réponses tolérées**
- Autres indicateurs complets : **électricité consommée par réponse de l'assistant de dimensionnement** = électricité consommée par les serveurs de l'assistant / nombre de réponses du mois ; source : compteurs du centre de données et journal de l'assistant ; trimestrielle ; cible : pas de hausse d'une version à l'autre du modèle ; axe environnement ; ou **volume des images et vidéos du catalogue** = somme des volumes stockés des images et des vidéos, toutes copies comprises ; source : outil de gestion des contenus du site et sauvegardes ; trimestrielle ; cible 30 To au plus fin 2031 ; axe environnement.
- Option 1 retenue, si le candidat la justifie par la maîtrise complète et l'absence de dépendance, et traite ses faiblesses (secours sur un second site, engagement d'électricité bas-carbone).
- Nuage public retenu pour certaines applications seulement, si le candidat traite la dépendance, le droit applicable et le sort des serveurs arrêtés.
- Grand modèle retenu pour une phase d'essai limitée, si le candidat fixe une date de bascule vers un modèle plus petit et protège les données des logements.

**Erreurs fréquentes**
- *Numérique responsable réduit à l'électricité* ou au seul PUE, sans la fabrication des serveurs, les volumes de données ni les usages (`ET-12` sobriété numérique confondue avec l'économie d'énergie ; `ET-38` empreinte carbone du SI limitée à l'électricité).
- *Hébergement dans l'Union européenne présenté comme souverain* sans examen du droit applicable au fournisseur (`ET-37` hébergement souverain confondu avec un hébergement en France).
- *Tension entre IA et sobriété ignorée* : le plus grand modèle retenu parce qu'il « répond à tout » (`ET-19` opportunités sans risques).
- *Durabilité traitée en ajout marginal* : trajectoire sans indicateurs ni lien avec les projets et les contrats du SI (`JUR-T11` approche intégrée du management des SI) ; *calcul d'émissions ou d'assujettissement* — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT, sobriété, leviers | sobriété distincte de l'efficacité ; hébergement, IA, logiciels, usages | F14 § 3 | notion de cours |
| PUE et indicateurs | énergie totale / énergie informatique ; limites du PUE | F14 § 4 | notion de cours |
| Nuage et centres de données | mutualisation, localisation, électricité, chaleur, dépendance | F14 § 5 | notion de cours |
| RGESN | écoconception des services numériques, contenus adaptés, équipements anciens | `rgesn_2024` ; F14 § 2 | version 2 (2024) |
| Modèles d'IA frugaux | plus petit modèle suffisant, mesure de la consommation, hallucination | F13 § 3 ; F14 § 3 | notion de cours |
| AI Act | transparence envers les personnes qui interagissent avec un système d'IA, en principe | `ai_act` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | protection des données des particuliers dès la conception | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |
