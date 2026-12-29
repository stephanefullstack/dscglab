# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 44

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Orienter, organiser et faire évoluer le système d'information | 14 | 1.1 à 1.6 | `exercices/ex130_strategie_mission_organisation_dsi_nettoyage_demande_contrat_paie_cahier_charges_fiches_sites` |
| 2 – Organiser, gouverner et restituer les données et le pilotage du SI | 13 | 2.1 à 2.4 | `exercices/ex131_architecture_donnees_sites_graphiques_qualite_charte_donnee_reporting_dsi` |
| 3 – Auditer, sécuriser et fiabiliser le système d'information et ses données de durabilité | 13 | 3.1 à 3.5 | `exercices/ex132_audit_pointage_paie_registre_bons_risques_terrain_confiance_donnees_durabilite` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La stratégie du système d'information d'une société à mission | `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3,5 |
| 1.2 L'organisation de la fonction système d'information | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) | 3 |
| 1.3 Les impacts du nettoyage à la demande sur les métiers | `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 2 |
| 1.4 Le contrat de planification et de paie | `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD | 1,5 |
| 1.5 Le cahier des charges de l'application des agents | `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique | 2 |
| 1.6 La gouvernance des fiches sites | `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) | 2 |
| **Dossier 1 – Orienter, organiser et faire évoluer le système d'information** |  | **14** |

Répartition indicative : connaissances (alignement stratégique et son extension à l'ESG et à l'IA, modèles d'organisation de la fonction SI, SLA et OLA, structure d'un cahier des charges, gouvernance d'un dispositif de connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.4 a-1, 1.5 a-1 et 1.6 a-1, ainsi que la part de définition des autres items) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés n'est attendu : la société anonyme, la qualité de société à mission, le comité de mission, la famille fondatrice et l'actionnariat des salariés sont des faits donnés par l'énoncé. Aucun droit des contrats au-delà du principe, aucun droit du travail ni de la paie, aucune règle comptable, aucune analyse stratégique générale du secteur, aucun calcul de rentabilité, aucun chiffrage du projet, aucune procédure de choix d'un prestataire, aucune règle d'hygiène ou de sécurité des produits et aucune gestion des compétences ne sont demandés.

---

### 1.1 – La stratégie du système d'information d'une société à mission (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes » ; le guide y rattache l'alignement « défini puis contextualisé » et son « évolution vers ESG et IA ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (raison d'être et engagements, remarque du comité de mission, trois technologies, note de la présidente), 1.1 (plan « CLAIRVESSE 2032 », système d'information), 1.3 et 1.4 (pilote des capteurs hors du service des systèmes d'information, incidents), 1.7 (fiches sites périmées) et 1.8 (alignement, AI Act, RGPD).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (mise en cohérence permanente, dynamique, organisationnelle autant que technique) et extension montrée : dans une société à mission, les engagements ESG font partie de la stratégie que le SI doit servir et mesurer ; l'IA ouvre des opportunités et doit être gouvernée ; appliqué au cas (SI qui ne fournit aucune donnée sur les trois engagements, projets lancés par chaque direction) | 0,5 |
| a-2 | Trois technologies appréciées, chacune avec un apport relié à un objectif du plan et à un engagement de la mission, une condition de réussite et un risque tirés des annexes (0,5 par technologie) | 1,5 |
| a-3 | Trois orientations de la stratégie du SI, reliées au plan et à la mission, qui ne se réduisent pas à une liste d'outils (1 pt pour trois ; 0,5 pour deux) | 1 |
| a-4 | Ordre d'engagement des trois technologies justifié par leurs conditions préalables et leurs risques, et arbitrage confié à une instance commune | 0,5 |

**Réponse attendue**

*L'alignement stratégique et son extension à l'ESG et à l'IA* (0,5 pt)

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation (annexe 1.8 ; F01 § 1). Il est **dynamique** (il se refait quand la stratégie change), **bidirectionnel** (une technologie peut ouvrir une stratégie nouvelle : c'est la perspective du potentiel concurrentiel du modèle SAM de Henderson et Venkatraman, 1993) et **organisationnel** autant que technique.

Il s'**étend** aujourd'hui dans deux directions :
- **les dimensions ESG** : dans une société à mission, la raison d'être et les engagements font partie de la stratégie de l'organisation. Un SI aligné ne sert donc pas seulement la performance commerciale ; il doit aussi servir et **mesurer** les engagements environnementaux (eau, produits), sociaux (qualité de l'emploi des agents) et de gouvernance (rendre compte aux clients et au comité de mission) ;
- **l'IA** : elle rend possibles des stratégies nouvelles (le nettoyage à la demande suppose de prévoir l'usage des locaux), mais elle doit être gouvernée (décision humaine, maîtrise de l'IA du personnel, sobriété), et ses usages doivent eux-mêmes respecter la mission.

En l'espèce, le SI de CLAIRVESSE n'est pas aligné sur la mission : selon le comité de mission, il « ne fournit aujourd'hui aucune donnée sur nos trois engagements » ; et trois directions lancent chacune leur technologie, sans arbitrage (annexe 1.2 D).

*L'appréciation des trois technologies* (1,5 pt)

| Technologie | Apport (plan et mission) | Condition de réussite | Risque |
|---|---|---|---|
| **Autolaveuses autonomes connectées** | engagement 1 et objectif 4 : eau et produit dosés et mesurés ; engagement 3 : surfaces lavées et consommations transmises, base d'un compte rendu au client ; engagement 2 : moins de tâches pénibles de nuit sur les grandes surfaces | récupérer les données des machines (aujourd'hui sur le site internet du fabricant) et les rattacher au site et au contrat ; redéfinir avec eux le rôle des quatre agents de nuit de la gare (supervision des machines, finitions, zones inaccessibles), sans en traiter le droit ; décider après l'essai, mesures à l'appui | inquiétude des agents sur leurs heures, contraire à l'engagement 2 si elle n'est pas traitée ; dépendance au fabricant et à ses données ; panne la nuit sans personne pour la constater ; machines connectées sur les sites des clients (leur sécurité n'est pas l'objet de la question) |
| **IA de planification prédictive** (apprentissage automatique) | objectif 1, cœur du plan : ajuster le nettoyage à l'usage réel ; engagement 1 : moins de passages inutiles, donc moins d'eau et de produits (premiers résultats : − 10 % d'heures, − 15 % de produits) ; engagement 3 : une prestation justifiée par l'usage | des données fiables et suffisantes (six mois d'historique seulement, un capteur en panne trois jours) ; un dispositif réintégré dans le SI du groupe (données restées chez la jeune entreprise, deuxième application sur les téléphones) ; une proposition validée par le planificateur, qui garde la décision ; la maîtrise de l'IA des planificateurs (AI Act, en principe) | erreur de prévision : salle non nettoyée avant une réunion de direction ; plannings qui changent chaque jour (« je ne sais plus dans quel ordre passer »), contraires à l'engagement 2 ; IA tenue pour infaillible ; dépendance à une jeune entreprise ; résultats du pilote lus comme causaux alors qu'ils portent sur six mois |
| **Assistant d'IA générative** | objectif 2 et engagement 2 : comprendre les consignes et se former dans sa langue (un agent sur trois lit difficilement le français ; plus de vingt langues) ; qualité des prestations et prévention des erreurs de consigne (produit inadapté, zone réservée : annexe 1.7) | des consignes sources exactes et à jour : 35 % des fiches sites ne sont pas mises à jour depuis plus d'un an, et l'assistant traduirait des consignes périmées ; la gouvernance des fiches (question 1.6) est un **préalable** ; un outil sous contrat, et non un service grand public ; les consignes critiques (produits, zones réservées) traduites et validées à l'avance ; agents informés qu'ils échangent avec une IA (transparence, AI Act, en principe) | traduction ou réponse fausse mais plausible (hallucination) sur un produit ou une zone ; consignes des clients transmises à un service extérieur ; consommation d'énergie contraire à la sobriété voulue par la mission ; téléphones anciens ; dépendance à l'éditeur |

L'IA de planification et l'assistant ne relèvent pas de la même famille : la première **prédit** une fréquentation à partir de données (apprentissage automatique), la seconde **produit** des contenus (traductions, réponses) en langage naturel, avec un risque propre d'erreur plausible (F13 § 1 ; ET-09).

*Trois orientations de la stratégie du système d'information* (1 pt)

| Orientation | Objectifs et engagements servis | Contenu | Condition |
|---|---|---|---|
| **1. Un SI qui rend la mission mesurable et démontrable** | objectifs 1 et 4 ; engagements 1 et 3 | chaque prestation est rattachée à son site et à son contrat, avec sa réalisation et ses consommations ; les mêmes données servent la facturation à la prestation, le compte rendu aux clients et le comité de mission | données des capteurs, des machines et des prestataires maîtrisées par le groupe et garanties par les contrats ; le choix de l'architecture des données et la collecte des données de l'état de durabilité ne sont pas l'objet de la question |
| **2. Un SI au service des agents** | objectif 2 ; engagement 2 | un seul point d'entrée sur le téléphone de l'agent (application unique : question 1.5), des consignes lisibles dans sa langue, des plannings plus stables et prévenus à l'avance ; le numérique améliore la qualité de l'emploi au lieu de la dégrader | agents et chefs d'équipe associés aux choix ; prise en compte des téléphones anciens et des sites sans réseau |
| **3. Des technologies, dont l'IA, choisies et gouvernées en commun** | objectif 3 ; gouvernance de la mission | un portefeuille unique de projets arbitré par une instance commune selon la contribution au plan et à la mission ; essais limités et mesurés avant toute généralisation ; décision humaine sur ce que l'IA propose ; maîtrise de l'IA du personnel ; préférence pour la solution la plus sobre qui suffit ; sécurité et protection des données dès la conception | instance réunissant la direction générale, les directions et le service des systèmes d'information (question 1.2) ; règles d'achat numérique communes |

*L'ordre d'engagement des trois technologies* (0,5 pt)

1. **L'IA de planification prédictive d'abord**, parce qu'elle sert le premier objectif du plan et qu'elle est déjà en pilote ; mais elle est d'abord **reprise en main** : réintégration dans le SI du groupe, fiabilisation des capteurs, validation par les planificateurs, avant toute extension au-delà des quarante clients pilotes.
2. **L'assistant d'IA générative ensuite**, une fois les fiches sites fiabilisées (question 1.6), par un essai sur quelques sites aux consignes validées.
3. **Les autolaveuses en dernier** : l'essai de la gare se poursuit et la décision est prise sur ses mesures ; elles ne concernent que les grandes surfaces et supposent de récupérer les données et de redéfinir le travail de nuit.

Ces choix sont **arbitrés par l'instance commune** (orientation 3) et présentés au conseil d'administration de juin 2029 puis au comité de mission, et non laissés à chaque direction.

**Réponses tolérées**
- Lecture par le modèle SAM (potentiel concurrentiel pour les capteurs et l'IA de planification, exécution de la stratégie pour l'application des agents), valorisée si elle reste appliquée au cas.
- Autre ordre d'engagement (autolaveuses en premier, parce que l'essai est simple et mesurable), s'il est justifié par les conditions et les risques.
- Orientations formulées autrement (sobriété numérique, souveraineté sur les données des prestataires, SI « preuve de la mission »), si elles sont reliées au plan et à la mission et assorties d'une condition.
- Mention de COBIT 2019 (domaine « aligner, planifier, organiser ») en appui.

**Erreurs fréquentes**
- *Alignement réduit à l'adoption de technologies* (« il faut équiper les sites de capteurs et d'autolaveuses ») (ET-06 ; `JUR-G02`).
- *Stratégie réduite à une liste d'outils*, sans objectifs, engagements ni conditions (F01 § 8 ; `JUR-T01`).
- *IA générative confondue avec l'apprentissage automatique* (ET-09) ; *opportunités sans risques* (ET-19) ; *IA présentée comme infaillible*, alors que le SI aide la décision humaine (`JUR-D06`).
- *Résultats du pilote lus comme une preuve* (− 15 % de produits « grâce aux capteurs ») sans précaution sur la durée et les autres causes possibles (ET-26).
- *Analyse stratégique générale du secteur, calcul de rentabilité, obligations de la société à mission, architecture des données ou exigences de l'état de durabilité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique ; modèle SAM (Henderson et Venkatraman, 1993) | cohérence permanente, bidirectionnelle ; perspectives d'alignement, en appui | `henderson_venkatraman_1993` ; F01 § 1 | publié [V] |
| Apprentissage automatique et IA générative | typologie, risques, gouvernance | F13 § 1, § 3 et § 4 ; ET-09 ; ET-19 | notion de cours |
| AI Act (règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744) | maîtrise de l'IA depuis le 02/02/2025, transparence depuis le 02/08/2026, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée [V] |
| COBIT 2019 | domaine « aligner, planifier, organiser », en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |

---

### 1.2 – L'organisation de la fonction système d'information (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) » ; le guide y rattache le positionnement du DSI et l'analyse d'un organigramme de DSI.

**Annexes mobilisées** : annexes 1.3 (organigramme, constats, options du consultant), 1.1 (seize agences, quatre directions régionales, 22 personnes au siège, 9 correspondants) et 1.8 (organisation de la fonction SI, COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèles d'organisation rappelés et organisation actuelle caractérisée : service centralisé au siège pour le cœur administratif, informatique décentralisée de fait dans les régions, informatique parallèle de la direction commerciale, rattachement financier jusqu'en 2028, sans instance commune | 0,5 |
| a-2 | Deux limites tirées de l'annexe 1.3 | 0,5 |
| a-3 | Trois options comparées selon trois critères appliqués au cas (1 pt ; 0,5 si une option manque ou si les critères ne sont pas appliqués) | 1 |
| a-4 | Option recommandée et justifiée, avec ses conditions (modèle fédéral attendu, éventuellement enrichi d'un mode exploratoire au sein du service des systèmes d'information) | 0,5 |
| a-5 | Rattachement du directeur des systèmes d'information à la direction générale (et non à la direction financière) et rôle des correspondants régionaux (relais, rattachements, missions) | 0,5 |

**Réponse attendue**

*L'organisation actuelle* (0,5 pt)

Une fonction SI **centralisée** confie à une direction unique la décision et l'exploitation ; une fonction **décentralisée** laisse chaque entité gérer son informatique ; le modèle **fédéral** combine une direction centrale, qui fixe la gouvernance, l'architecture, la sécurité et le socle commun, et des relais qui servent les besoins locaux ; le modèle **bimodal** fait coexister, **au sein de la même direction des systèmes d'information**, un mode stable et un mode exploratoire (annexe 1.8 ; F01 § 4).

CLAIRVESSE juxtapose sans l'avoir choisi :
- un service **centralisé** de 22 personnes au siège, tourné jusqu'en 2028 vers les priorités de la direction administrative et financière (paie, facturation, comptabilité) ;
- une informatique **décentralisée de fait** dans les régions : neuf correspondants rattachés aux directeurs régionaux, deux outils de planification achetés sans le siège ;
- une **informatique parallèle** de la direction commerciale : le pilote des capteurs, conduit avec une jeune entreprise, hors du service des systèmes d'information.

Aucune instance ne réunit ces acteurs : la fonction SI n'a pas de **gouvernance** (qui évalue, oriente et surveille), seulement une **gestion** courante (COBIT 2019, en appui ; F02 § 2).

*Deux limites* (0,5 pt)

- **Fragmentation et ressaisies** : trois outils de planification, des heures recopiées chaque semaine dans le logiciel du groupe, une deuxième application sur les téléphones des agents, des données du pilote restées chez la jeune entreprise ; l'objectif 3 (fiabiliser le SI) est contredit.
- **Une stratégie sans porteur** : rattaché à la direction financière, le service n'a lancé aucun projet du plan ; les projets naissent dans les directions sans arbitrage, et le siège apprend les achats après coup.
- Autres limites admises : sécurité réduite à un mi-temps d'un ingénieur de production ; correspondants soumis aux seules priorités régionales, sans règles communes.

*La comparaison des trois options* (1 pt)

| Critère | 1. Centralisation complète | 2. Modèle fédéral | 3. Modèle bimodal proposé |
|---|---|---|---|
| **Cohérence et sécurité du SI** (objectif 3) | maximale : un seul décideur, outils régionaux abandonnés | forte, si les règles communes (architecture, sécurité, achats) s'imposent à tous | partielle : la cellule d'innovation a ses propres outils et prestataires, hors du service des systèmes d'information ; elle reproduit le pilote actuel |
| **Proximité des seize agences** | faible : certaines agences sont à plusieurs heures de route ; 22 personnes au siège pour tout le groupe | conservée : les correspondants restent en région comme relais | inchangée, mais la question régionale n'est pas traitée |
| **Capacité à innover vite** (objectif 1, capteurs, IA) | ralentie : tout passe par un siège déjà absorbé par la paie et la facturation | possible, si les projets passent par une instance d'arbitrage et un mode d'essai encadré | forte, mais au prix d'une informatique à deux vitesses : capteurs et IA, au cœur du plan, resteraient hors du SI qui doit les intégrer |

L'option 3 n'est d'ailleurs pas un modèle bimodal au sens strict : le mode exploratoire y est placé **hors** de la direction des systèmes d'information, ce qui institutionnalise l'informatique parallèle (F01 § 4).

*La recommandation* (0,5 pt)

Le **modèle fédéral**, auquel on emprunte le meilleur du bimodal : un **mode exploratoire au sein du service des systèmes d'information** (essais conduits avec les directions demandeuses, qui restent maîtrise d'ouvrage, sur une architecture, une sécurité et des règles de données fixées par le service). Conditions :
- une **charte des rôles** écrite (qui décide, qui achète, qui exploite) ;
- un **comité du numérique**, présidé par la direction générale, qui arbitre un portefeuille unique (F02 § 6) ;
- une **règle d'achat** : aucun outil numérique acheté sans l'avis du service des systèmes d'information ;
- la reprise du pilote des capteurs dans ce cadre, et la convergence progressive des deux outils régionaux de planification.

*Le rattachement du DSI et le rôle des correspondants* (0,5 pt)

- **Rattachement du DSI** : maintenir M. QUERVANIL à la **direction générale** (au directeur général adjoint chargé des fonctions support), et non revenir à la direction financière, dont les priorités étaient la paie, la facturation et la comptabilité, et qui n'a lancé aucun projet du plan (F01 § 4) ; il siège au comité de direction et présente le portefeuille au comité du numérique présidé par la présidente.
- **Correspondants régionaux** : ils deviennent des **relais** du service des systèmes d'information, rattachés **fonctionnellement** au DSI (règles, architecture, sécurité, outils communs) et **hiérarchiquement** au directeur régional (proximité). Leurs missions : recueillir et porter au portefeuille les besoins des agences ; assister les agences et les agents ; déployer et accompagner les outils communs (application des agents) ; faire respecter les règles communes et signaler tout achat ; remonter les incidents. Le DSI les anime en réseau (réunion régulière, priorités communes).

**Réponses tolérées**
- Rattachement hiérarchique des correspondants au DSI et fonctionnel au directeur régional, si la proximité est organisée.
- Rattachement du DSI directement à la présidente, s'il est justifié par le poids stratégique du SI dans le plan.
- Recommandation d'un bimodal **corrigé** (cellule d'innovation placée dans le service des systèmes d'information), combiné à des relais régionaux : équivalent à la recommandation attendue.
- Comparaison rédigée plutôt qu'en tableau, ou critères différents (coût, capacité du siège, adhésion des directions régionales), s'ils sont appliqués au cas.

**Erreurs fréquentes**
- *Fédéral confondu avec décentralisé* ; *bimodal confondu avec une cellule hors de la DSI ou avec un « hybride entre interne et externe »* (F01 § 8).
- *Gouvernance confondue avec la gestion courante du service* (« il suffit de mieux traiter les demandes ») (F02 § 8).
- *Recommandation sans les faits de l'annexe* (outils régionaux, pilote hors du service, rattachement financier) (`JUR-G05` ; `JUR-T03`).
- *Positionnement d'un responsable de la sécurité, gestion des compétences ou droit du travail* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles d'organisation de la DSI ; rôle et rattachement du DSI | centralisé, décentralisé, fédéral, bimodal ; rattachement à la direction générale | F01 § 4 et § 8 | notion de cours |
| Gouvernance et management ; comitologie | comité du numérique, portefeuille unique | F02 § 2 et § 6 | notion de cours |
| COBIT 2019 | distinction gouvernance et management, en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |

---

### 1.3 – Les impacts du nettoyage à la demande sur les métiers (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (dispositif, résultats, incidents, témoignages), 1.3 (pilote hors du service des systèmes d'information), 1.1 (capteurs chez quarante clients pilotes, PGI) et 1.8 (objets connectés et services en ligne, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Nouvelle architecture caractérisée (capteurs, plateforme en ligne de la jeune entreprise, planning calculé chaque nuit, application des agents, écran des chefs d'équipe, PGI) et impacts organisationnels sur les quatre acteurs, tirés de l'annexe 1.4 (1 pt pour les quatre ; 0,5 pour deux ou trois) | 1 |
| a-2 | Impacts juridiques, en principe : un prix fondé sur des mesures (définition, accès du client aux justificatifs, contestation), preuve de la prestation, responsabilité envers le client malgré la panne d'un capteur ou d'un outil tiers, données personnelles des agents | 0,5 |
| a-3 | Impacts comptables, en principe : chiffre d'affaires plus variable, calculé à partir de données produites hors du PGI, d'où une piste d'audit de la tâche à la facture, des contrôles et un suivi des avoirs | 0,5 |

**Réponse attendue**

*Une nouvelle architecture qui transforme les métiers* (1 pt)

Le nettoyage à la demande relie des **objets connectés** (capteurs de passages), une **plateforme en ligne** exploitée par une jeune entreprise, un **calcul de planning** chaque nuit, une **application** sur le téléphone des agents, un **écran** de contrôle pour les chefs d'équipe et la **facturation** dans le PGI : la donnée d'usage décide du travail du lendemain et du montant facturé. Le changement est d'abord organisationnel.

| Acteur | Avant | Avec le nettoyage à la demande | Points d'attention |
|---|---|---|---|
| **Agents** | un planning fixe, connu | des tâches qui changent chaque nuit, reçues sur le téléphone et marquées « faites » une à une ; une deuxième application à installer | perte de repères (« je ne sais plus dans quel ordre passer »), contraire à l'engagement 2 de la mission ; stabiliser une partie du planning, prévenir à l'avance, accompagner (F05 § 7) |
| **Chefs d'équipe** | contrôle de la qualité sur place, encadrement de proximité | contrôle sur écran des tâches déclarées faites | une tâche déclarée n'est pas une tâche faite ; perte du lien avec les agents et les sites (« je ne vois plus ni les agents ni les sites ») ; l'écran doit cibler les visites, pas les remplacer |
| **Planificateurs** | ils construisaient les plannings et géraient les remplacements | contournés : le planning arrive directement aux agents ; ils découvrent les changements le matin | rôle à redéfinir : valider la proposition de la nuit, fixer les règles, traiter les exceptions (absences, capteur en panne) ; supprimer les tableurs parallèles (« l'outil décide, et moi je répare ») |
| **Facturation** | un forfait, une facture par mois | un montant variable calculé chaque mois à partir des tâches faites, rapproché à la main des contrats et du PGI | charge manuelle et risque d'erreur ; interface à prévoir entre la plateforme et le PGI ; traitement des contestations (facture supérieure de 20 % contestée) |

*Impacts juridiques, en principe* (0,5 pt)

- **Un prix fondé sur des mesures** : le contrat proposé au client doit dire comment la prestation est mesurée (passages, tâches faites), comment il consulte les justificatifs (par exemple sur le portail) et comment il conteste ; leur analyse juridique n'est pas attendue.
- **Preuve de la prestation** : CLAIRVESSE doit pouvoir prouver chaque tâche facturée (données horodatées, conservées, non modifiables, rattachées au contrat) ; le client qui ne peut pas vérifier sa facture conteste.
- **Responsabilité** : envers le client, c'est CLAIRVESSE qui répond de la salle non nettoyée, même si la cause est un capteur en panne ou l'outil de la jeune entreprise ; son recours dépend de son contrat avec ce prestataire (F03 § 5.2 ; F04 § 7).
- **Données personnelles** : les capteurs comptent des passages sans identifier les personnes ; en revanche, les tâches marquées « faites », horodatées et rattachées à chaque agent, sont des données personnelles des agents, qui permettent de suivre leur activité : elles sont protégées et utilisées seulement pour les finalités annoncées (RGPD, en principe ; annexe 1.8).

*Impacts comptables, en principe* (0,5 pt)

Le chiffre d'affaires des clients pilotes devient **variable** et il est calculé à partir de **données produites hors du PGI**, sur la plateforme d'un prestataire. Il faut donc une **piste d'audit** de la tâche faite à la facture, des **contrôles** (rapprochement automatique des tâches, des contrats et des factures ; détection des capteurs muets et des tâches anormales) et un **suivi des avoirs** consécutifs aux contestations. Les prévisions de facturation deviennent moins stables. Aucune écriture ni aucune règle comptable n'est attendue.

**Réponses tolérées**
- Impacts sur d'autres acteurs (clients, qui deviennent acteurs de la mesure ; commerciaux, qui vendent une nouvelle offre), valorisés dans la limite de l'item.
- Remarque sur les premiers résultats (− 10 % d'heures, − 15 % de produits, − 30 % de réclamations) : six mois de comparaison ne suffisent pas à établir la cause.
- Impacts comptables présentés comme un enjeu de fiabilité de l'information financière et de contrôle interne, sans règle comptable.

**Erreurs fréquentes**
- *Impacts réduits à la technique* (capteurs, réseau, plateforme) sans les métiers (`JUR-T03` ; ET-20).
- *Mesure présentée comme infaillible*, sans contrôle ni contestation possible (`JUR-D06`).
- *« La panne vient du prestataire, la responsabilité aussi »* (F04 § 7).
- *Droit du travail (temps de travail, modification des horaires), écritures ou règles de reconnaissance du chiffre d'affaires* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Transformation des métiers par les données | effets sur les métiers, compétences, responsabilité, piste d'audit | F13 § 2 ; `JUR-D03` | notion de cours |
| Services en ligne et responsabilité partagée | le client reste responsable de ses données et de ses usages | F03 § 5.2 ; F04 § 7 | notion de cours |
| Conduite du changement | rôles redéfinis, accompagnement | F05 § 7 | notion de cours |
| RGPD | données des agents liées aux tâches, en principe | `rgpd` | en vigueur [V] |

---

### 1.4 – Le contrat de planification et de paie (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD » ; le guide y rattache « SLA et OLA, pénalités, confidentialité, réversibilité et portabilité, sous-traitant au sens de l'art. 28 RGPD, localisation des données ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du contrat, note du responsable de la paie), 1.1 (logiciel de planification et de paie en ligne, 11 000 salariés) et 1.8 (niveaux de service, contrat de services numériques, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | SLA et OLA distingués et appliqués à la chaîne de la paie : ce qui a manqué au SLA de l'éditeur (98 % mesurés par l'éditeur seul, sans période, rapport ni pénalité, rien sur les jours de paie : dix heures d'interruption restées dans l'engagement), à l'engagement du service des SI envers la paie (SLA interne : ni horaires d'assistance pendant la paie, ni délai de prise en charge, ni information de la direction) et à l'OLA entre l'assistance et l'équipe « études et projets » (ni transmission de l'incident, ni responsable du signalement à l'éditeur, ni escalade) | 0,5 |
| a-2 | Trois insuffisances (réversibilité et portabilité ; traitement des données des salariés pour le compte du groupe ; localisation), chacune avec le principe de la clause à obtenir (1 pt pour trois ; 0,5 pour deux) | 1 |

**Réponse attendue**

*SLA et OLA dans la chaîne de la paie* (0,5 pt)

Le **SLA** est l'engagement de niveaux de service **mesurables** pris par un fournisseur envers son client, avec une mesure contrôlable et des conséquences en cas de manquement ; un SLA peut être **interne**, quand le fournisseur est le service des systèmes d'information et le client un autre service du groupe ; l'**OLA** est l'**accord interne entre les équipes de support** d'une même organisation (délais, responsabilités, transmission des incidents) qui permet de tenir un SLA (annexe 1.8 ; ITIL, en principe ; F04 § 3 ; ET-22).

| | Ce qui a manqué en mars 2029 | Ce qu'il faut obtenir |
|---|---|---|
| **SLA de HORVELIA** | 98 % de disponibilité « mesurée par ses propres outils », sans période de mesure, sans rapport et sans pénalité : près de 15 heures d'interruption admises par mois, à n'importe quel moment ; l'interruption de dix heures du 27 mars, en plein calcul de la paie, reste « dans les 98 % » | une disponibilité renforcée et un délai de rétablissement garanti (quelques heures) pendant les cinq jours de calcul de la paie, du 25 au 29 ; une mesure contrôlable par CLAIRVESSE et un rapport mensuel ; des pénalités effectivement appliquées |
| **Engagement du service des systèmes d'information envers la paie (SLA interne)** | rien d'écrit : ni horaires d'assistance pendant la paie, ni délai de prise en charge, ni information de la direction ; l'appel a été traité le lendemain | des horaires d'assistance renforcés du 25 au 29 ; un délai de prise en charge court ; l'information de la direction et une conduite à tenir si l'interruption dure |
| **OLA entre l'assistance aux utilisateurs et l'équipe « études et projets »** | l'assistance a pris l'appel, mais l'équipe qui suit le contrat d'HORVELIA n'a pas été saisie à temps : personne ne savait qui devait signaler l'incident à l'éditeur ni dans quel délai | transmission immédiate de tout incident de la paie à l'équipe « études et projets » ; cette équipe désignée pour signaler l'incident à HORVELIA dans un délai fixé et suivre le rétablissement ; escalade au directeur des systèmes d'information |

Les trois se complètent : sans SLA adapté à la période de paie, l'éditeur ne s'engage à rien quand cela compte ; sans engagement interne ni OLA, le groupe ne sait ni servir la paie ni faire jouer l'engagement de l'éditeur.

*Trois insuffisances du contrat et le principe des clauses à obtenir* (1 pt)

Le service est fourni en ligne : CLAIRVESSE ne détient pas l'outil, ses garanties tiennent au contrat, et il reste responsable des données de ses salariés (F03 § 5.2 ; F04 § 7).

| Domaine | Insuffisance (annexe 1.5) | Principe de la clause à obtenir |
|---|---|---|
| **Réversibilité et portabilité** | article 14 : données restituées « au format de l'éditeur », sans format documenté, délai, assistance ni essai ; rien sur l'historique (toute la paie depuis 2025) | un plan de réversibilité : restitution de toutes les données et de leur historique dans un format ouvert et documenté, réutilisable par un autre logiciel ; délai fixé ; assistance de l'éditeur ; maintien du service pendant la transition ; essai de restitution avant l'échéance de décembre 2030 ; suppression attestée ensuite (F03 § 5.3 ; F04 § 4) |
| **Traitement des données des salariés pour le compte du groupe** | aucun article sur les données personnelles, alors que le service contient l'identité, les coordonnées bancaires, les plannings, les heures pointées et les éléments de paie de 11 000 salariés | un contrat qui encadre le traitement que l'éditeur fait des données pour le compte de CLAIRVESSE (RGPD, en principe ; annexe 1.8 ; F15 § 5) : traitement sur instructions du groupe, sécurité et confidentialité, recours à d'autres prestataires (dont l'hébergeur) soumis à l'accord préalable du groupe, aide et information sans délai en cas de violation, sort des données en fin de contrat, possibilité d'audit |
| **Localisation des données** | article 9 : hébergement par un sous-traitant non nommé, « dans ou hors de l'Union européenne » | un lieu d'hébergement déclaré, de préférence dans l'Union européenne, et un hébergeur nommé ; une information préalable de tout changement, avec la possibilité de s'y opposer ; un hébergement hors de l'Union seulement avec les garanties prévues par le RGPD, en principe (F15 § 7) |

Le contrat court jusqu'en décembre 2030 : ces clauses sont à obtenir par avenant dès que possible, et au plus tard pour tout renouvellement ; leur négociation n'est pas demandée.

**Réponses tolérées**
- Les deux engagements internes (envers la paie et entre les équipes du service) réunis sous le nom d'« accord interne », sans perte de point, s'ils sont distingués du SLA de l'éditeur.
- Valeurs cibles proposées librement (99,5 % ou plus pendant la paie, rétablissement en deux ou quatre heures), si elles sont justifiées par la paie.
- Mention d'une clause d'audit, d'un comité de suivi du contrat ou d'un plan de secours de la paie.

**Erreurs fréquentes**
- *SLA et OLA confondus* ; SLA sans mesure contrôlable ni conséquence (ET-22 ; F04 § 7).
- *Externalisation présentée comme un transfert de responsabilité* (« c'est HORVELIA qui répond des données ») (F04 § 7 ; `JUR-A05`).
- *Données présentées comme appartenant à l'éditeur* ; réversibilité oubliée (`JUR-G11`).
- *Analyse juridique des clauses, rôle juridique de chaque partie au regard du RGPD, négociation, calcul de paie* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| SLA, OLA, pénalités | engagement mesurable et accord interne | F04 § 3 ; ET-22 | notion de cours |
| ITIL | gestion des services et des niveaux de service, en principe | `itil` ; F02 § 5 | en vigueur [V] |
| Clauses critiques, réversibilité et portabilité | plan de réversibilité, sous-traitance, localisation | F04 § 4 ; F03 § 5.3 | notion de cours |
| RGPD | contrat avec un prestataire qui traite des données pour le compte d'un organisme ; transferts hors de l'Union, en principe | `rgpd` ; F15 § 5 et § 7 | en vigueur [V] |

---

### 1.5 – Le cahier des charges de l'application des agents (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique » ; le guide y rattache la structure du cahier des charges, l'expression des besoins et le rôle des utilisateurs. Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (projet, témoignages), 1.4 (application du pilote, tâches marquées « faites »), 1.1 (application de pointage sur les téléphones personnels, PGI) et 1.8 (cahier des charges, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Structure d'un cahier des charges fonctionnel (contexte, objectifs, périmètre, acteurs, processus, exigences fonctionnelles priorisées, règles de gestion, contraintes, critères d'acceptation) et technique (exigences non fonctionnelles et contraintes d'environnement) ; rédigé par la maîtrise d'ouvrage avec les utilisateurs | 0,5 |
| a-2 | Trois insuffisances du projet tirées de l'annexe 1.6 | 0,5 |
| a-3 | Deux besoins exprimés comme des solutions reformulés en besoins fonctionnels, chacun avec un critère d'acceptation vérifiable | 0,5 |
| a-4 | Rôle des agents et des chefs d'équipe dans l'expression (ateliers, observation sur site, panel représentatif) et la validation (relecture, maquettes, recette sur des sites réels) des besoins | 0,5 |

**Réponse attendue**

*La structure d'un cahier des charges fonctionnel et technique* (0,5 pt)

Le cahier des charges exprime le **besoin** (ce que la solution doit permettre, et pourquoi) et les **contraintes** de son environnement, sans imposer la solution ; chaque exigence est vérifiable (annexe 1.8 ; F05 § 3).
- **Partie fonctionnelle** : contexte et enjeux ; objectifs mesurables ; périmètre (inclus et exclus) ; acteurs et utilisateurs ; processus cibles ; exigences fonctionnelles priorisées ; règles de gestion ; volumes ; contraintes (protection des données, délais) ; critères d'acceptation.
- **Partie technique** : exigences non fonctionnelles et contraintes d'environnement : terminaux à supporter, fonctionnement sans réseau, performances, langues et lisibilité, sécurité, interfaces (PGI, logiciel de planification et de paie, portail), hébergement, réversibilité, exploitabilité.
- Il est rédigé par la **maîtrise d'ouvrage** avec les utilisateurs et validé par le sponsor ; la maîtrise d'œuvre en garantit la faisabilité (F05 § 1).

*Trois insuffisances du projet* (0,5 pt)

- **Des besoins rédigés comme des solutions** : code natif, position GPS, document PDF, bouton qui « envoie une requête », base du PGI ; le service des systèmes d'information, maîtrise d'œuvre, a écrit « ce qu'il savait faire » à la place de la maîtrise d'ouvrage.
- **Aucun objectif ni périmètre** : pourquoi une application unique, pour quels processus (pointage, tâches, consignes, planning), pour quels utilisateurs (remplaçants compris) ; seul un délai est fixé, pour tous les sites à la fois.
- **Aucune exigence non fonctionnelle** : fonctionnement sans réseau dans les sous-sols et les locaux techniques, langues, lisibilité pour un agent sur trois qui lit difficilement le français, téléphones anciens et peu de mémoire.
- Autres insuffisances admises : ni agent ni chef d'équipe consulté ; aucune priorisation ; aucun critère d'acceptation ; aucune contrainte de protection des données (position du téléphone personnel).

*Deux besoins reformulés* (0,5 pt)

| Besoin exprimé comme une solution | Besoin fonctionnel | Critère d'acceptation |
|---|---|---|
| B2 – Pointer par la position GPS du téléphone | Enregistrer l'heure d'arrivée et de départ de l'agent sur le site, y compris en l'absence de réseau, et la transmettre automatiquement dès le retour du réseau | en recette, sur un site en sous-sol sans réseau, tous les pointages effectués hors réseau sont enregistrés et transmis dans l'heure qui suit le retour du réseau |
| B3 – Afficher les consignes en PDF | Permettre à l'agent, avant et pendant son intervention, de consulter les consignes du site qui le concernent, dans sa langue, sous une forme compréhensible par une personne qui lit peu (pictogrammes, photos, message oral) | en recette, des agents du panel, dont des agents qui lisent difficilement le français, retrouvent sans aide la consigne d'une zone donnée en moins d'une minute, sur un téléphone de plus de six ans |

Autres reformulations admises : B4 (« signaler la réalisation de chaque tâche, ou l'impossibilité de la faire avec un motif, même sans réseau ») ; B1 (« fonctionner sur les téléphones des agents, y compris anciens ») ; B5 (« rendre disponibles les heures pointées et les tâches faites pour la paie et la facturation, sans ressaisie »). Le moyen de pointage (position, code du site, autre) se choisit ensuite, en ne recueillant que les données nécessaires (RGPD, en principe ; F15 § 4).

*Le rôle des agents et des chefs d'équipe* (0,5 pt)

- **Expression des besoins** : un panel représentatif (agents de sites différents, de nuit et de jour, remplaçants, agents qui lisent peu, plusieurs langues) participe à des ateliers courts en agence et à l'observation du travail sur place (sous-sols, locaux techniques) ; les chefs d'équipe, **utilisateurs clés**, décrivent leurs processus (répartition des tâches, contrôle, remplacements) ; les correspondants régionaux relaient les situations locales.
- **Validation** : les exigences reformulées leur sont présentées sous une forme accessible (oralement, avec des maquettes illustrées) ; ils testent les maquettes, puis réalisent la **recette fonctionnelle** sur des sites réels et avec des téléphones anciens ; les chefs d'équipe valident les parcours de leur métier. La direction des opérations, maîtrise d'ouvrage, valide le cahier des charges ; le service des systèmes d'information, maîtrise d'œuvre, en garantit la faisabilité (F05 § 1 et § 6).

**Réponses tolérées**
- Autres insuffisances ou autres reformulations, si elles s'appuient sur l'annexe 1.6 et si chaque critère d'acceptation est vérifiable.
- Mention d'une priorisation des exigences (par exemple selon la méthode MoSCoW), en complément.
- Rôle de la maîtrise d'ouvrage confié à une autre direction (ressources humaines, qualité), si les agents et les chefs d'équipe restent associés à l'expression et à la validation.

**Erreurs fréquentes**
- *Besoins confondus avec des solutions* ; exigences non vérifiables (« application simple et rapide ») (F05 § 3).
- *Utilisateurs consultés seulement à la recette* ; *maîtrise d'ouvrage et maîtrise d'œuvre inversées* (ET-32).
- *Risques des téléphones personnels, sécurité de l'application, chiffrage du projet, choix d'une méthode de projet ou plan qualité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cahier des charges | partie fonctionnelle et technique, exigences vérifiables | F05 § 3 | notion de cours |
| Acteurs du projet, recette | maîtrise d'ouvrage, maîtrise d'œuvre, utilisateurs clés, recette fonctionnelle | F05 § 1 et § 6 ; ET-32 | notion de cours |
| Protection des données dès la conception | minimisation des données de pointage, en principe | F15 § 4 ; `rgpd` | en vigueur [V] |

---

### 1.6 – La gouvernance des fiches sites (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. »

**Annexes mobilisées** : annexes 1.7 (fiches, tableau des rôles, constats), 1.6 (consultation depuis le téléphone, agents qui lisent peu), 1.1 (5 800 sites, portail des clients) et 1.8 (gouvernance d'un dispositif de connaissances, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance d'un dispositif de connaissances définie (rôles, règles, indicateurs ; démarche qui ne se réduit pas à un outil) et trois défaillances tirées de l'annexe 1.7 | 0,5 |
| a-2 | Rôles et responsabilités attribués à des acteurs du cas (sponsor, responsable du dispositif, propriétaire et validateur de chaque fiche, contributeurs, service des systèmes d'information) | 0,5 |
| a-3 | Mise à jour déclenchée par des événements nommés, avec le circuit qui suit (alerte, mise à jour, validation, information des agents, retrait de l'ancienne version) et une revue périodique en filet | 0,5 |
| a-4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), un d'usage et un de qualité, reliés aux constats (0,5 pour deux indicateurs complets ; 0 si un seul) | 0,5 |

**Réponse attendue**

*La gouvernance et trois défaillances* (0,5 pt)

**Gouverner** un dispositif de connaissances, c'est fixer qui en répond, qui produit, qui valide et qui anime, selon quelles règles de publication, de mise à jour et de retrait, et le piloter par des indicateurs d'usage et de qualité ; c'est une démarche qui associe outils, processus et culture, et non le choix d'un outil (annexe 1.8 ; F06 § 2.2 ; ET-21).

Trois défaillances (parmi celles-ci) :
- **Personne ne valide ni ne met à jour** : le tableau des rôles prévoit un auteur, mais ni validateur, ni responsable de la mise à jour (« en cas de besoin »), ni suivi de la qualité ; résultat : 35 % des fiches, soit environ 2 000, non mises à jour depuis plus d'un an, et deux incidents (produit inadapté sur un sol rénové, zone réservée absente de la fiche).
- **Des changements connus mais non reportés** : les clients signalent leurs changements au commercial ou dans le portail, et personne ne les reporte ; quand un chef d'équipe change de site, ses fiches n'ont plus d'auteur.
- **Une diffusion qui n'atteint pas ceux qui en ont le plus besoin** : les remplaçants ignorent la fiche ou ne la trouvent pas depuis leur téléphone.
- **Aucun pilotage** : aucun indicateur d'usage ni d'actualité.

*Rôles et responsabilités* (0,5 pt)

| Rôle | Titulaire proposé | Responsabilités |
|---|---|---|
| **Sponsor** | Mme Karine POLVENIÈRE, directrice des opérations | répond du dispositif devant la direction générale ; fixe les priorités (zones réservées et produits d'abord) ; arbitre les moyens |
| **Responsable du dispositif** | Mme Amandine CHAULVERT, responsable de la qualité | fixe le modèle de fiche et les règles ; organise le rattrapage des fiches périmées et les revues ; suit les indicateurs ; anime les chefs d'équipe |
| **Propriétaire de chaque fiche** | le chef d'équipe du site, avec un suppléant | met la fiche à jour à chaque événement ; transmet la propriété quand il change de site (aucune fiche sans propriétaire) |
| **Validateur** | le responsable de l'agence, avec confirmation par l'interlocuteur du client pour les consignes du client (zones réservées, surfaces) | valide toute création et toute modification avant publication |
| **Contributeurs** | agents, remplaçants, commerciaux, service clients du portail | signalent un écart ou un changement ; les commerciaux transmettent les changements annoncés par le client |
| **Service des systèmes d'information** | M. Olivier QUERVANIL et son équipe | accès à la fiche depuis l'application des agents, avec le planning ; historique des versions ; alertes de mise à jour ; statistiques de consultation |

*Une mise à jour déclenchée par des événements* (0,5 pt)

- **Événements déclencheurs** : travaux ou rénovation chez le client (nouveau revêtement) ; création ou modification d'une zone réservée ; changement des produits ou des matériels autorisés ; changement des horaires ou des accès ; changement de chef d'équipe ; réclamation ou incident lié à une consigne ; avenant au contrat ou passage au nettoyage à la demande.
- **Circuit** : l'événement, enregistré par le commercial, le portail ou l'agence, déclenche une alerte au propriétaire ; mise à jour dans un délai fixé (cinq jours ouvrés, immédiatement pour une zone réservée ou un produit) ; validation ; information des agents du site et des remplaçants prévus ; retrait et archivage de l'ancienne version.
- **Filet de sécurité** : une revue annuelle de chaque fiche, en commençant par les 2 000 fiches non mises à jour depuis plus d'un an.
- **Appropriation** : la fiche est présentée automatiquement au remplaçant avec son planning, avant sa première intervention, sous une forme lisible (F06 § 2.3).

*Deux indicateurs de pilotage* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Usage : part des premières interventions de remplaçants précédées de la consultation de la fiche** | premières interventions d'un remplaçant sur un site précédées de la consultation de la fiche du site / premières interventions de remplaçants du mois × 100 | journaux de consultation des fiches, rapprochés des remplacements du logiciel de planification | mensuelle | au moins 95 % fin 2029 (aujourd'hui non mesuré) | apprentissage |
| **Qualité : part des événements déclencheurs traités dans le délai** | événements déclencheurs suivis d'une mise à jour validée de la fiche dans les cinq jours ouvrés / événements déclencheurs enregistrés du mois × 100 | portail des clients (journal des événements, dates de validation des fiches) | mensuelle | au moins 95 %, et 100 % pour les zones réservées et les produits autorisés | processus |

Les journaux de consultation portent sur des salariés : ils sont agrégés et utilisés seulement pour piloter le dispositif (RGPD, en principe).

**Réponses tolérées**
- Autres titulaires (responsable d'agence comme propriétaire, directeur régional comme sponsor), si une seule personne répond de chaque fiche et si validation et mise à jour sont distinguées.
- Autres indicateurs complets : part des fiches validées depuis moins de douze mois (cible 100 % ; 65 % au plus mises à jour depuis moins d'un an aujourd'hui) ; nombre d'incidents liés à une fiche périmée (cible nulle) ; part des fiches sans propriétaire (cible nulle) ; axe client admis pour un indicateur relié aux réclamations.
- Mention du modèle SECI (externalisation du savoir des chefs d'équipe dans la fiche), en appui, si la réponse reste centrée sur la gouvernance.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à l'outil* (« il suffit de mettre les fiches dans l'application ») (ET-21 ; limite du programme).
- *Rôles sans responsabilités précises* ou un seul « administrateur » qui fait tout (`JUR-T01`).
- *Indicateurs incomplets ou génériques* (« nombre de fiches ») (ET-18 ; `JUR-A02`).
- *Règles d'hygiène ou de sécurité des produits, codes d'accès et d'alarme, choix d'un outil, gestion des compétences des agents* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance des dispositifs de connaissances | rôles, règles, indicateurs | F06 § 2.2 ; ET-21 | notion de cours |
| Appropriation | intégration au flux de travail | F06 § 2.3 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi, 1995) | externalisation des savoirs des chefs d'équipe, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
| RGPD | journaux de consultation des salariés, en principe | `rgpd` | en vigueur [V] |

---

## DOSSIER 2 – ORGANISER, GOUVERNER ET RESTITUER LES DONNÉES ET LE PILOTAGE DU SI (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 L'architecture des données des sites | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 4,5 |
| 2.2 Les graphiques et les conclusions du comité qualité | `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.3 La gouvernance stratégique de la donnée | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 2 |
| 2.4 La revue du reporting de la DSI | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2,5 |
| **Dossier 2 – Organiser, gouverner et restituer les données et le pilotage du SI** |  | **13** |

Répartition indicative : connaissances (entrepôt, lac, architecture hybride et référentiel de données maîtres ; règles de construction d'un graphique, biais d'ancrage, de sélection et de confirmation ; gouvernance des données, propriétaire et intendant, enjeux de la gouvernance ; roue de Deming, indicateur à cinq champs) environ 3,3 points (la moitié des items 2.1-1, 2.2-1, 2.2-2, 2.2-3, 2.3-1, 2.4-2 et 2.4-4, le quart de l'item 2.1-2) ; analyse des annexes et recommandations environ 9,7 points, soit 75 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, arrondies à 59 minutes.

---

### 2.1 – L'architecture des données des sites (4,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », entrepôt de données, lac de données, architecture hybride (*lakehouse*) et référentiel de données maîtres définis, puis trois propositions comparées selon quatre critères imposés et deux projets choisis et ordonnés sous contrainte de budget. Limites : aucun nom de produit, aucun modèle de données, aucune requête, aucun dimensionnement technique, aucun détail technique des échanges, aucun chiffrage du projet ; ni les technologies émergentes, ni le nettoyage à la demande vu du côté des métiers, ni le cahier des charges de l'application des agents, ni la gouvernance des consignes des sites (dossier 1).

**Annexes mobilisées** : annexe 2.1 (un site décrit dans quatre applications, sans identifiant commun ; 6 300 fiches de planification dont environ 500 sites fermés ou en double ; contrôle de 200 sites : 30 % d'adresses et 20 % de surfaces divergentes ; rapprochement manuel de cinq jours par mois ; 2 800 capteurs, environ deux millions de mesures par jour, environ vingt millions si les 2 600 sites des 300 grands clients étaient équipés ; zones nommées différemment ; trois besoins ; trois propositions ; deux projets seulement en 2029-2030) ; annexe 1.1 (5 800 sites, 2 300 clients, quarante clients pilotes équipés de capteurs, SI en quelques lignes, objectifs 1 et 3 de « CLAIRVESSE 2032 »).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Quatre architectures définies et rattachées au cas : entrepôt (orienté sujet, intégré, historisé, non volatile, pour l'analyse), lac (données brutes et variées, structure définie à la lecture, risque de « marécage »), architecture hybride (lac doté d'une couche structurée et gouvernée, interrogeable comme un entrepôt), référentiel de données maîtres (version unique et contrôlée des données partagées, identifiant, propriétaire, diffusion aux applications) | 1 |
| 2 | Comparaison des trois propositions selon les quatre critères imposés, chacun appliqué aux chiffres de l'annexe 2.1 (0,5 par critère : besoins servis, nature des données, qualité des données des sites, évolutivité) | 2 |
| 3 | Deux projets et leur ordre, justifiés : référentiel des sites et des clients en 2029, puis entrepôt de données en 2030, conçu pour évoluer vers une architecture hybride ; lac de données seul différé | 1 |
| 4 | Deux conditions de réussite appliquées au cas | 0,5 |

**Réponse attendue**

**Quatre architectures orientées données** (1 pt) (F07 § 1 et 6.2) :
- l'**entrepôt de données** est une base **orientée sujet, intégrée, historisée et non volatile**, alimentée à intervalles réguliers par les applications de gestion et organisée pour l'analyse (des faits mesurés, comme les heures ou les réclamations, analysés selon des axes, comme le site, le client ou le mois) : il sert le pilotage par des indicateurs stables et comparables dans le temps ;
- le **lac de données** stocke des données **brutes et hétérogènes** (mesures de capteurs, documents, photos), sans les retraiter, et ne leur donne une structure qu'au moment de leur lecture : il sert l'exploration et les analyses prédictives sur de gros volumes ; sans gouvernance (catalogue, finalités, responsables), il devient un « marécage » où personne ne retrouve ni ne croit les données ;
- l'**architecture hybride** (*lakehouse*) ajoute à un lac une couche de données **structurées, contrôlées et historisées**, interrogeable comme un entrepôt : sur une même plateforme, elle conserve les données brutes pour l'exploration et sert des indicateurs fiables pour le pilotage ;
- le **référentiel de données maîtres** (*Master Data Management*, gestion des données de référence, à ne pas confondre avec la gestion des terminaux mobiles) tient une **version unique et contrôlée** des données partagées et stables (ici les sites et les clients), avec un **identifiant commun** au groupe, des règles de rapprochement et un **propriétaire** qui la valide, et la **diffuse** à toutes les applications qui l'utilisent. Il ne produit ni historique ni analyse : il rend les autres architectures possibles.

**Comparaison des trois propositions selon les quatre critères** (2 pts, 0,5 par critère) :

| Critère | 1. Entrepôt de données | 2. Lac de données | 3. Référentiel des sites et des clients |
|---|---|---|---|
| **Besoins servis** | le tableau de bord mensuel des contrats et de la qualité (besoin 1) : c'est son rôle, et il supprimerait les cinq jours de rapprochement manuel ; il peut alimenter la vue unique du portail (besoin 3) ; il ne convient pas aux prévisions de passages, qui demandent les mesures fines | les prévisions de passages (besoin 2), par l'exploration des mesures brutes des capteurs ; il ne produit pas, à lui seul, un tableau de bord fiable ni une vue unique du site | aucun besoin directement, mais il conditionne la vue unique (besoin 3) et le rapprochement des contrats, des heures, des réclamations et des contrôles (besoin 1) : sans identifiant commun du site, aucune des deux autres propositions ne sait qu'il s'agit du même site |
| **Nature des données** | données structurées, nettoyées et agrégées : contrats, heures, réclamations, contrôles ; les passages y entreraient agrégés par zone et par jour | données brutes, continues et volumineuses (environ deux millions de mesures par jour), et hétérogènes (photos des contrôles) | données peu volumineuses mais critiques et partagées par quatre applications : 5 800 sites et 2 300 clients, avec leur adresse, leurs surfaces et leurs zones |
| **Qualité des données des sites** | ne la règle pas : il chargerait quatre descriptions divergentes (30 % d'adresses, 20 % de surfaces) ou reproduirait le rapprochement manuel du contrôleur de gestion dans ses règles de chargement | l'aggrave : il versera toutes les versions d'un même site et des zones aux noms différents, sans dire laquelle est juste | c'est sa raison d'être : une description de référence validée par un responsable, les 500 sites fermés ou en double écartés, les zones nommées comme dans les consignes, la correction faite une fois et diffusée partout |
| **Évolutivité** | s'étend à de nouvelles sources structurées et aux passages agrégés, mais n'est pas fait pour stocker vingt millions de mesures brutes par jour | absorbe la croissance des capteurs (de deux à vingt millions de mesures par jour) si le nettoyage à la demande s'étend aux 300 grands clients ; sans référentiel ni gouvernance, plus il grossit, moins il est exploitable | indispensable quel que soit l'avenir : chaque nouveau site, chaque zone et chaque capteur s'y rattachent ; il sert de socle à un entrepôt, à un lac ou à une architecture hybride |

**Recommandation : deux projets, dans cet ordre** (1 pt) :
1. **En 2029, le référentiel des sites et des clients** : c'est le préalable des trois besoins. Il attribue un identifiant unique à chacun des 5 800 sites et des 2 300 clients, fixe une description de référence (adresse d'intervention, surfaces, zones, client, contrat) et la diffuse au PGI, au logiciel de planification, au portail et à la plateforme des capteurs. Il porte peu de volume, il fait vite gagner en qualité (les écarts d'adresses et de surfaces faussent les plannings et les contrats) et il prépare l'extension du nettoyage à la demande : chaque capteur sera rattaché à une zone d'un site de référence.
2. **En 2030, l'entrepôt de données**, alimenté chaque nuit par les applications à partir des identifiants du référentiel : il produit le tableau de bord mensuel des contrats et de la qualité (besoin 1) et alimente, avec le référentiel, la vue unique du site dans le portail (besoin 3) ; il reçoit les passages agrégés par zone et par jour. Il est conçu pour **évoluer vers une architecture hybride** : quand le nettoyage à la demande s'étendra aux grands clients (environ vingt millions de mesures par jour), une zone de données brutes gouvernée s'y ajoutera pour les prévisions.
3. **Le lac de données seul est différé** : avec quarante clients pilotes, les mesures restent gérables, et le pilote peut continuer avec la plateforme de la jeune entreprise ; un lac lancé avant le référentiel et sans gouvernance empilerait des données que personne ne sait rapprocher. Les architectures se complètent plus qu'elles ne s'opposent : c'est l'ordre qui fait la valeur.

**Deux conditions de réussite** (0,5 pt), parmi :
- des **propriétaires des données des sites et des clients nommés dans les métiers** (par exemple la directrice des opérations pour la description des sites, le directeur commercial pour les clients et les contrats), et une règle simple : un site est créé d'abord dans le référentiel, qui lui donne son identifiant, puis dans les autres applications, y compris les deux outils de planification régionaux ;
- une **reprise initiale** des 6 300 fiches de planification et des contrats du PGI, avec une description validée sur le terrain par les chefs d'équipe (adresse, surfaces, zones) et les sites fermés ou en double écartés ;
- la **maîtrise des données brutes des capteurs** : un accès garanti, dans un format exploitable, aux mesures conservées sur la plateforme de la jeune entreprise, pour préparer l'architecture hybride ;
- une **gouvernance des données** (rôles, règles de qualité, catalogue : question 2.3) et des utilisateurs (contrôleur de gestion, responsable de la qualité) associés à la définition des indicateurs du tableau de bord.

**Réponses tolérées**
- Second projet présenté directement comme une architecture hybride (*lakehouse*), si le référentiel reste le premier projet et si le candidat justifie ce choix par l'extension du nettoyage à la demande et prévoit sa gouvernance.
- Référentiel en 2029, puis lac de données gouverné (catalogue, responsables, rattachement de chaque mesure à une zone d'un site de référence) en 2030, si le candidat le justifie par l'objectif 1 du plan et le besoin 2, et indique comment le tableau de bord mensuel sera produit entre-temps : 0,5 point sur 1 pour l'item 3 (1 point si le lac est conçu pour recevoir une couche structurée qui produira ce tableau de bord).
- Référentiel limité d'abord aux sites, les clients venant ensuite, si l'ordre est justifié.
- Comparaison présentée en texte plutôt qu'en tableau, ou schéma en couches (sources, référentiel, entrepôt, restitution) lisible (`JUR-T10`), si les quatre critères sont appliqués aux trois propositions.
- Autres conditions de réussite pertinentes (sponsor de la direction générale, essai sur une agence avant la généralisation), si elles sont appliquées au cas.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`), ou *présentés comme des substituts* : ils servent des besoins différents.
- *Référentiel de données maîtres confondu avec la gestion des terminaux mobiles* (`ET-13`) : le sigle s'écrit en toutes lettres.
- *Recommandation d'un outil ou d'un produit* au lieu d'une architecture (`ET-05`, `JUR-D02`).
- *Lac de données recommandé en premier* « parce qu'il peut tout recevoir », sans traiter les écarts d'adresses et de surfaces : il aggrave le problème.
- *Critères génériques* sans les chiffres de l'annexe (30 % et 20 % d'écarts, deux puis vingt millions de mesures par jour, 5 800 sites) (`JUR-T03`, `JUR-T08`).
- *Modèle de données ou dimensionnement technique développés* : exclus par l'énoncé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt de données, lac de données, architecture hybride, référentiel de données maîtres | définitions et critères de choix | F07 § 1 et 6.2 ; périmètre `2.1.c` | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines « données de référence et données maîtres » et « entrepôts de données et informatique décisionnelle » | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |

---

### 2.2 – Les graphiques et les conclusions du comité qualité (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », critique d'un camembert en trois dimensions, de barres à l'axe tronqué et d'une courbe à deux échelles, choix de représentations adaptées, biais d'ancrage, de sélection et de confirmation, diagnostic relié aux décisions du comité. Limites : aucun calcul statistique, aucune requête, aucune manipulation d'outil ; ni chaîne de traitement d'un taux, ni outil décisionnel ; les indicateurs de la qualité ne sont pas des données de durabilité (dossier 3).

**Annexes mobilisées** : annexe 2.2 (trois graphiques ; heures facturées 3,45 puis 3,55 millions, + 3 % ; réclamations 1 000 puis 1 200, + 20 %, dont 200 signalements par code depuis octobre 2028 ; réclamations pour 10 000 heures environ 2,9 puis 3,4 ; conformité des contrôles réguliers 92 % aux deux trimestres ; par direction : 35 %, 25 %, 20 % et 20 % des réclamations, mais 3, 4, 3 et 4 réclamations pour 10 000 heures ; série de la direction Sud-Est de 91 % à 92 % sauf 94 % au deuxième trimestre 2027, trimestre de contrôles annoncés ; 150 contrôles inopinés sur des sites choisis parmi les 600 sites signalés, 80 % ; trois conclusions du comité) ; annexe 1.1 (5 800 sites, quatre directions régionales, objectif 1 de « CLAIRVESSE 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Une critique par graphique : camembert en trois dimensions (perspective, valeurs non rapportées à l'activité, aucune évolution) ; barres à l'axe tronqué (écart grossi, deux trimestres choisis) ; courbe à deux échelles (échelles arbitraires, relation suggérée, rupture de série cachée) | 1 |
| 2 | Une représentation adaptée par graphique : barres triées du taux de réclamations pour 10 000 heures par direction ; courbe de la série trimestrielle de la direction Sud-Est avec le groupe ; courbe unique du taux pour 10 000 heures, axe à zéro, rupture d'octobre 2028 signalée et canaux distingués | 1 |
| 3 | Deux biais nommés et expliqués avec les chiffres : ancrage sur le trimestre exceptionnel de 2027 (direction Sud-Est) ; biais de sélection des contrôles inopinés, qui nourrit un biais de confirmation | 1 |
| 4 | Diagnostic argumenté : qualité stable (92 %, Sud-Est dans sa plage habituelle) ; hausse des réclamations due au nouveau canal ; Sud-Est et Nord-Est à 4 pour 10 000 heures contre 3, à analyser ; conséquences pour les décisions du comité | 1 |

**Réponse attendue**

Une représentation visuelle doit **montrer le message sans le déformer**, avec sa référence (évolution, cible, comparaison à l'activité) ; le diagnostic, lui, se fonde sur toutes les données disponibles et se relie aux décisions à prendre (F08 § 5).

**Critique et représentation adaptée de chaque graphique** (1 pt pour les critiques, 1 pt pour les représentations) :

| Graphique | Critique | Représentation adaptée |
|---|---|---|
| **1. Camembert en trois dimensions des réclamations par direction** | la perspective et l'inclinaison grossissent la part placée au premier plan, en rouge vif, celle du Sud-Ouest ; un camembert compare mal quatre catégories ; surtout, les parts sont des **valeurs absolues non rapportées à l'activité** : la direction Sud-Ouest a le plus de réclamations (35 %) parce qu'elle a le plus de sites (2 000) et d'heures (1,40 million) ; rapportée aux heures, elle est à 3 réclamations pour 10 000 heures, comme l'Ouest, contre 4 pour le Sud-Est et le Nord-Est ; aucune évolution n'est montrée | des **barres horizontales triées** du nombre de réclamations pour 10 000 heures facturées par direction, à plat, axe partant de zéro, avec le même trimestre de 2028 en barre voisine et la moyenne du groupe (environ 3,4) en repère |
| **2. Barres à l'axe tronqué de la direction Sud-Est** | l'axe commence à 90 % : un écart de 3 points donne une barre quatre fois plus haute que l'autre ; **deux trimestres seulement**, dont le meilleur de la série, sont choisis parmi neuf ; ni le nombre de contrôles, ni le taux du groupe, ni la cible ne sont montrés | une **courbe des neuf trimestres** de 2027 à 2029 de la direction Sud-Est, avec la courbe du groupe et la cible, valeurs affichées ; un axe resserré est admis pour une courbe s'il est signalé et identique pour les quatre directions (des barres, elles, partent de zéro) ; le deuxième trimestre 2027 est annoté (contrôles annoncés) |
| **3. Courbe à deux échelles** | chaque axe a une échelle choisie librement (320 à 410 pour les réclamations, 0 à 1,5 million pour les heures) : l'axe de gauche, resserré, fait traverser presque tout le cadre à une hausse de 20 %, tandis que l'axe de droite, partant de zéro, rend plate une hausse de 3 % ; les deux pentes ne sont pas comparables ; le titre (« explosent ») et la superposition suggèrent une relation entre les deux courbes, ce qui n'est pas démontré ; la **rupture de série** d'octobre 2028 (ouverture des signalements par code dans les sanitaires) est cachée, alors que la hausse part de là | une **seule courbe mensuelle** du nombre de réclamations pour 10 000 heures facturées, axe partant de zéro, avec un trait vertical en octobre 2028 et les réclamations **séparées par canal** (portail et clients d'un côté, signalements par code de l'autre) ; à défaut, deux graphiques distincts sur le même axe des temps, ou deux séries en base 100 |

**Les deux biais des conclusions du comité** (1 pt) :
- **un biais d'ancrage** (« la direction Sud-Est s'effondre ») : le comité juge le taux de 2029 par rapport au premier chiffre retenu, les 94 % du deuxième trimestre 2027, un trimestre **exceptionnel**, le seul de la série au-dessus de 92 %, où les contrôles avaient été annoncés à l'avance. La série complète montre 91 % ou 92 % chaque trimestre : 91 % au premier trimestre 2029 est le niveau habituel de la direction (déjà 91 % aux premiers trimestres 2027 et 2028). Rien ne justifie un « plan de redressement » fondé sur la perte de 94 % ;
- **un biais de sélection qui nourrit un biais de confirmation** (« les nouveaux contrôles confirment ce que nous pensions ») : les 150 contrôles inopinés n'ont porté que sur des sites choisis parmi les 600 sites qui avaient reçu au moins trois réclamations en 2028, donc sur les sites déjà connus pour leurs difficultés. Leur taux de 80 % décrit ces sites, pas le groupe : l'extrapoler « partout » revient à ne retenir que ce qui conforte l'idée de départ. L'écart avec les 92 % des contrôles réguliers peut aussi tenir à la méthode (inopinés par l'équipe qualité contre contrôles des chefs d'équipe sur leurs propres sites) ; on ne peut pas faire la part des deux sans tirer des sites au hasard.

**Un diagnostic argumenté de la qualité au premier trimestre 2029** (1 pt) :
- **la qualité mesurée par les contrôles est stable** : 92 % de conformité au groupe, comme au premier trimestre 2028 ; la direction Sud-Est reste dans sa plage habituelle (91 % à 92 %), un point sous le groupe ;
- **la hausse des réclamations vient surtout d'un nouveau canal** : de 1 000 à 1 200 (+ 20 %), mais les 200 réclamations supplémentaires sont exactement les signalements par code ouverts en octobre 2028 ; hors ce canal, on compte 1 000 réclamations, comme un an plus tôt, pour 3 % d'heures facturées en plus. La série a changé de définition : la hausse traduit d'abord une meilleure écoute des occupants, et ces signalements sont une information utile, pas une dégradation prouvée ;
- **rapportées à l'activité, deux directions se distinguent** : le Sud-Est et le Nord-Est comptent 4 réclamations pour 10 000 heures, contre 3 pour le Sud-Ouest et l'Ouest. C'est un signal à analyser (types de sites, nature des réclamations, part des signalements par code), sans conclure à une cause : une corrélation n'est pas une causalité (`ET-26`) ;
- **les 600 sites signalés posent un vrai problème** : 80 % de conformité sur ceux qui ont été contrôlés justifie un plan d'action ciblé sur ces sites, et une vérification de la fiabilité des contrôles réguliers ;
- **conséquences pour le comité** : ne pas demander de plan de redressement à la direction Sud-Est sur la base de 94 % ; ne pas doubler les contrôles partout, mais faire des contrôles inopinés sur des sites **tirés au hasard** dans les quatre directions, à côté du plan d'action sur les sites signalés ; suivre les réclamations pour 10 000 heures par canal. Une mesure fiable de la qualité est la condition pour proposer le nettoyage à la demande à tous les grands clients (objectif 1 du plan) : il faudra montrer que l'ajustement à l'usage ne dégrade pas le service (`JUR-D06`).

**Réponses tolérées**
- Biais d'ancrage présenté aussi comme une sélection du point de comparaison (« le meilleur trimestre choisi comme référence »), s'il est relié au trimestre exceptionnel de 2027.
- Biais de confirmation présenté seul, si le candidat explique que l'échantillon des contrôles inopinés n'est pas représentatif.
- Pour le graphique 1, carte des quatre directions en taux pour 10 000 heures (et non en valeurs absolues), ou barres groupées 2028 et 2029.
- Pour le graphique 3, réclamations rapportées au nombre de sites plutôt qu'aux heures, si le choix est justifié.
- Diagnostic qui retient aussi une légère dégradation à surveiller (réclamations pour 10 000 heures de 2,9 à 3,4), si le candidat montre qu'elle tient au nouveau canal.

**Erreurs fréquentes**
- *Graphique lu sans ses biais*, *corrélation présentée comme causalité* entre heures et réclamations (`ET-26`).
- *Conclusion du comité reprise sans examen* (« la qualité se dégrade partout ») (`JUR-D06`).
- *Critique de forme seule* (couleurs, trois dimensions) sans le défaut de fond : valeurs absolues non rapportées à l'activité, rupture de série, trimestre de référence exceptionnel.
- *Calcul statistique développé* (test, intervalle de confiance) : exclu par l'énoncé ; la démarche se décrit.
- *Diagnostic sans les chiffres de l'annexe* ou sans conséquence pour la décision (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Choix et critique d'un graphique ; axe tronqué ; double axe ; trois dimensions ; valeurs absolues et taux | règles de représentation | F08 § 5 | notion de cours |
| Biais d'ancrage, de sélection, de confirmation ; corrélation et causalité | lecture critique et diagnostic | F08 § 5 ; périmètre `2.2.e` | notion de cours |

---

### 2.3 – La gouvernance stratégique de la donnée (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée à un projet de charte de la donnée insuffisant : instances, rôles (propriétaire, intendant), puis un principe par enjeu. Limites : RGPD et Data Act en principe d'après l'annexe 2.5, sans base légale à déterminer, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucune analyse juridique ; aucune évaluation financière des données ; rôles illustratifs, non normatifs ; aucune mesure technique de sécurité ni audit de la chaîne pointage – paie (dossier 3) ; ni organisation de la DSI, ni gouvernance des consignes des sites (dossier 1).

**Annexes mobilisées** : annexe 2.3 (projet de charte en cinq articles : données qui « appartiennent à la DSI », usage libre, conservation sans limite, protection par des moyens techniques, demandes extérieures soumises à la présidente ; aucun responsable métier ; rien sur la qualité ; pointages géolocalisés conservés depuis 2025 et demande d'un chef d'équipe ; trois clients qui veulent acheter des tableaux de bord d'occupation, comparaison demandée avec les autres clients, petits bureaux ; 140 tableurs régionaux sans sauvegarde et planning perdu en février 2029) ; annexe 2.5 (RGPD, Data Act, DAMA-DMBOK) ; annexe 2.1 (écarts d'adresses et de surfaces) ; annexe 1.1 (application de pointage, capteurs des quarante clients pilotes, objectif 3 de « CLAIRVESSE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance stratégique de la donnée définie et distinguée de la gestion technique ; article 1 critiqué ; instances et rôles appliqués : comité de la donnée, propriétaires dans les métiers, intendants, DSI dépositaire, délégué à la protection des données | 0,5 |
| 2 | Qualité et sécurité : un principe appliqué pour chacune (description de référence, règles et mesure de la qualité, correction à la source ; classement, accès selon le besoin décidé par le propriétaire, tableurs régionaux sauvegardés) | 0,5 |
| 3 | Conformité et cycle de vie : un principe appliqué pour chacune (finalité des positions de pointage, demande du chef d'équipe écartée, registre, petits bureaux ; durées par catégorie au lieu de « sans limite », archivage, suppression) | 0,5 |
| 4 | Valorisation : principe de partage appliqué aux trois clients (données de leurs seuls locaux, agrégées, aucune donnée d'un autre client identifiable, décision du comité), avec un regard critique | 0,5 |

**Réponse attendue**

**La gouvernance, les instances et les rôles** (0,5 pt) : la gouvernance stratégique de la donnée est l'ensemble des **instances, des rôles, des règles et des décisions** qui font des données un actif maîtrisé au service de la stratégie : qui définit une donnée, en garantit la qualité, en autorise l'usage et le partage, la protège et décide de sa durée de vie (F07 § 8 ; le DAMA-DMBOK place la gouvernance au centre de ses onze domaines, annexe 2.5). Elle ne se confond pas avec la **gestion technique** des données (stockage, sauvegarde, exploitation), qui revient à la DSI. L'article 1 du projet (« les données appartiennent à la DSI ») fait cette confusion : la DSI est **dépositaire** des données, pas leur responsable ; le sens et la qualité d'une donnée relèvent du métier qui la produit et l'utilise ; et les données personnelles des agents ne sont la « propriété » de personne. L'article 5, qui renvoie toute demande à la présidente, crée un goulet sans critère. Instances et rôles (illustratifs, F07 § 8.1) :
- un **comité de la donnée**, réuni chaque trimestre et présidé par le directeur général adjoint chargé des fonctions support, sponsor de la démarche, avec les propriétaires, le directeur des systèmes d'information, la responsable de la qualité et le délégué à la protection des données : il adopte la charte et les politiques (qualité, accès, partage, conservation), arbitre les conflits (quelle surface fait foi ?) et les demandes extérieures (les trois clients), et suit des indicateurs de qualité des données ;
- des **propriétaires des données dans les métiers** : la directrice des opérations pour la description des sites et les données des capteurs, le directeur commercial pour les clients et les contrats, la responsable de la qualité pour les contrôles et les réclamations, le directeur des ressources humaines pour les données des agents (plannings, pointages) ; chacun fixe les définitions, les règles de qualité et les droits d'accès de son domaine ;
- des **intendants des données** : par exemple un planificateur référent par direction régionale pour les données des sites, et un intendant à l'équipe qualité ; ils tiennent la description de référence, contrôlent, corrigent et forment au quotidien ;
- le **directeur des systèmes d'information**, dépositaire : outils, référentiel, sauvegardes, mise en œuvre des droits décidés par les propriétaires ;
- le **délégué à la protection des données** (ou, à défaut, un référent des données personnelles), qui conseille sur les données personnelles et aide les métiers à tenir le registre des traitements (F15 § 1 et 2).

**Un principe de la charte par enjeu, appliqué au cas** :
- **Qualité** (0,5 pt avec la sécurité) : « chaque donnée partagée a une **description de référence et un propriétaire** ; elle est corrigée à la source et sa qualité est mesurée ». Appliqué aux sites : l'adresse et les surfaces de référence sont validées par le propriétaire dans le référentiel (question 2.1) et diffusées partout ; des règles fixent quand une donnée est complète, exacte, unique et à jour (F07 § 8.3) ; la part des sites dont l'adresse et la surface concordent entre applications (70 % et 80 % dans l'échantillon de l'annexe 2.1) est suivie par le comité.
- **Sécurité** : « chaque donnée est **classée selon sa sensibilité** ; son accès est accordé selon le besoin par son propriétaire, et toute donnée utile est sauvegardée ». L'article 2 (« chaque salarié peut utiliser les données dont il a besoin ») ne dit pas qui en juge ; l'article 4 réduit la sécurité à des moyens techniques de la DSI, alors qu'elle commence par des règles et des responsabilités. Appliqué au cas : les 140 tableurs régionaux sont recensés, puis rapatriés dans un espace partagé et sauvegardé ou dans le logiciel de planification ; les droits sont revus chaque année par les propriétaires.
- **Conformité** (0,5 pt avec le cycle de vie) : « une donnée personnelle n'est collectée et utilisée que pour une **finalité déterminée**, limitée au nécessaire et inscrite au **registre** des traitements » (RGPD, en principe, annexe 2.5). Appliqué au cas : les positions enregistrées au pointage servent à attester l'arrivée et le départ sur le site pour la paie, pas à suivre les trajets d'une agente ; la demande du chef d'équipe relève d'une autre finalité, la surveillance, et ne peut pas être satisfaite sans décision du propriétaire et avis du délégué ; l'accès aux positions est réservé à quelques personnes. Les capteurs comptent des passages sans identifier personne, mais dans un bureau d'une ou deux personnes, le comptage révèle la présence d'une personne : ces zones sont regroupées ou exclues des restitutions (protection dès la conception, F15 § 4).
- **Cycle de vie** : « chaque catégorie de données a une **durée de conservation**, fixée par son propriétaire avec le délégué, au terme de laquelle elle est archivée ou supprimée ». L'article 3 (« sans limite de durée ») contredit le principe de conservation limitée de l'annexe 2.5. Les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4) : les positions de pointage sont conservées le temps d'établir la paie et de traiter les contestations, puis supprimées (seules les heures restent) ; les mesures brutes des capteurs sont agrégées par zone et par jour au bout de quelques mois ; les fiches des 500 sites fermés ou en double sont archivées ; les purges sont programmées et tracées.
- **Valorisation** (0,5 pt) : « les données servent d'abord le **service rendu aux clients** et l'organisation ; tout partage extérieur suit une **politique adoptée par le comité de la donnée** ». Appliqué aux trois clients : un tableau de bord de l'occupation peut devenir un service, mais chaque client ne voit **que les données de ses propres locaux**, agrégées par zone et par jour, sans les petits bureaux ; la comparaison avec « les autres clients équipés » n'est possible que sous la forme de moyennes anonymes, avec l'accord des clients concernés, sinon elle est refusée : les données d'occupation d'un client renseignent sur son activité. Le Data Act prévoit, en principe, l'accès de l'utilisateur d'un produit connecté aux données générées par son utilisation (annexe 2.5) : la charte prévoit de préciser avec chaque client, dans son contrat, l'accès aux données de ses locaux, sans analyse juridique. La valorisation s'apprécie de façon critique : la valeur première des capteurs est interne (plannings du nettoyage à la demande), et la confiance des clients vaut plus que la vente de quelques tableaux de bord (F07 § 8.6).

**Réponses tolérées**
- Propriétaire des données des sites confié au directeur commercial, ou propriétaire des pointages confié au responsable de la paie, si le choix est justifié et reste dans les métiers.
- Comité de la donnée présidé par la présidente-directrice générale, ou responsable des données (*Chief Data Officer*) proposé, présenté comme illustratif et non obligatoire.
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Demande des trois clients refusée en l'état, si le candidat propose un cadre de partage pour la suite et le justifie par l'immaturité de la gouvernance.

**Erreurs fréquentes**
- *Gouvernance confondue avec la gestion courante du service des SI*, ou *réduite à la conformité au RGPD* ou *à un outil* : elle couvre aussi la qualité, la valeur et la durée de vie, et elle repose sur des rôles dans les métiers (`JUR-G10`).
- *Délégué à la protection des données présenté comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Sécurité réduite à une liste d'outils techniques* : la charte fixe des principes et des responsabilités, pas des mesures techniques.
- *Vente des données acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions, clauses) : hors du champ de l'UE 5 et exclue par l'énoncé.
- *Principes génériques* sans les situations de l'annexe 2.3 (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, conservation limitée, sécurité, registre des traitements, délégué à la protection des données, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès de l'utilisateur d'un produit connecté aux données générées par son utilisation, en principe | `data_act` ; F07 § 8.5 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Qualité, cycle de vie ; valeur et monétisation critique | dimensions de la qualité ; création, stockage, usage, archivage, suppression | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.4 – La revue du reporting de la DSI (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », critique du reporting mensuel de la DSI au comité exécutif, revue selon la roue de Deming, revue des cibles et un indicateur à cinq champs. Limites : aucune analyse d'écarts, aucun calcul de coût ; pas de construction d'un tableau de bord complet ; ni l'organisation de la DSI, ni les engagements contractuels de l'éditeur de planification et de paie (dossier 1) ; ni l'audit de la chaîne pointage – paie, ni les données de durabilité (dossier 3).

**Annexes mobilisées** : annexe 2.4 (extrait de 6 des 25 indicateurs : tickets, disponibilité des serveurs du siège 99,8 %, stockage, postes, pages imprimées ; indicateurs inchangés depuis 2022, sans cible, commentaire ni responsable ; douze pages ; envoi le 15 du mois suivant, aucune réunion, deux lecteurs sur neuf ; interruption de dix heures du service en ligne le 27 mars et paie versée avec deux jours de retard, absentes du reporting ; rien sur les projets, les utilisateurs, la qualité des données ni l'impact environnemental ; remarques de la présidente, du directeur financier, de la directrice des opérations et du DSI) ; annexe 2.5 (roue de Deming) ; annexe 1.1 (SI en quelques lignes, objectifs de « CLAIRVESSE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois faiblesses tirées de l'annexe 2.4, chacune avec ses chiffres (indicateurs techniques figés sans lien avec le plan ; ni cible, ni commentaire, ni responsable ; mesure de l'infrastructure et non du service rendu ; aucun usage) | 1 |
| 2 | Roue de Deming définie et appliquée, une action par étape (planifier, faire, vérifier, agir) | 0,5 |
| 3 | Revue des cibles : fixées avec chaque indicateur, à partir du réalisé et du plan, validées par le comité exécutif, assorties de seuils d'alerte et de responsables, revues chaque année et quand le contexte change | 0,5 |
| 4 | Un indicateur complet (formule, source, fréquence, cible, axe), relié aux constats | 0,5 |

**Réponse attendue**

**Trois faiblesses** (1 pt) parmi :
1. **Des indicateurs techniques, figés et sans lien avec la stratégie** : les 25 indicateurs, choisis en 2022 par le service des systèmes d'information et jamais revus, décrivent ses outils (tickets, serveurs, stockage, pages imprimées) ; rien ne dit si le SI sert les objectifs de « CLAIRVESSE 2032 » : aucun indicateur sur l'avancement des projets du plan, la satisfaction des utilisateurs, la qualité des données ou l'impact environnemental du SI (F09 § 4.1 ; `ET-18`).
2. **Des chiffres sans repère** : ni cible, ni commentaire, ni responsable, ni évolution ; douze pages de tableaux où l'on ne sait « jamais si c'est bien ou mal » (le directeur financier). Un tableau de bord est un ensemble restreint d'indicateurs choisis pour décider, avec des cibles et des commentaires (F08 § 3).
3. **Une mesure de l'infrastructure, pas du service rendu** : le reporting affiche 99,8 % de disponibilité des serveurs du siège le mois où le service en ligne de planification et de paie a été interrompu dix heures et où la paie a été versée avec deux jours de retard ; il ne mesure que ce que la DSI héberge, pas ce que vivent les utilisateurs.
4. **Un reporting sans usage** : envoyé par courriel le 15 du mois suivant, il n'est examiné dans aucune réunion et deux membres sur neuf seulement le lisent ; aucune décision n'en sort, et personne n'a dit à la DSI ce que le comité attendait.

**Une démarche d'amélioration continue fondée sur la roue de Deming** (0,5 pt) : la roue de Deming est une boucle d'amélioration continue en quatre étapes, planifier, faire, vérifier, agir (annexe 2.5) ; appliquée à un dispositif de pilotage, elle revoit régulièrement ses indicateurs, ses cibles et leur usage (F09 § 4.3). Une action par étape :
- **planifier** : avec les membres du comité exécutif, partir des quatre objectifs du plan et des décisions que le comité doit prendre ; retenir une dizaine d'indicateurs au plus, répartis entre les axes d'un tableau de bord du SI (utilisateurs, processus, projets et apprentissage, finances, avec des indicateurs environnementaux et sociaux intégrés), chacun avec sa définition, sa source, son responsable et sa cible ; deux pages au plus, avec des graphiques d'évolution ;
- **faire** : produire le tableau de bord chaque mois, avec un commentaire du directeur des systèmes d'information sur chaque indicateur hors cible et les incidents majeurs du mois (comme celui du 27 mars) ; l'inscrire à l'ordre du jour du comité exécutif, quinze minutes par mois, où des actions sont décidées et suivies ;
- **vérifier** : chaque trimestre, mesurer l'usage du tableau de bord (indicateurs discutés, décisions prises, actions menées) et la fiabilité de ses données, et interroger les membres du comité ;
- **agir** : supprimer les indicateurs qui ne servent à aucune décision, en ajouter si un besoin apparaît, revoir les définitions et les cibles ; une revue complète chaque année, en janvier, avec les priorités du plan, relance la boucle.

**La revue des cibles** (0,5 pt) : chaque indicateur reçoit une **cible datée**, proposée par son responsable (la DSI avec le métier concerné) et **validée par le comité exécutif**, avec un **seuil d'alerte** ; elle part du **réalisé de l'année précédente**, du **besoin des utilisateurs** (par exemple, aucune interruption pendant les jours de calcul de la paie) et de la **trajectoire du plan** (jalons des projets) ; elle est différenciée selon la criticité des applications plutôt qu'uniforme ; elle est **revue chaque année** et aussi quand le contexte change (nouveau service en ligne, extension du nettoyage à la demande) ; une cible toujours atteinte est relevée ou remplacée, une cible jamais atteinte est réexaminée avec ses causes.

**Un indicateur complet** (0,5 pt), par exemple :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| processus | Disponibilité des applications critiques vue par les utilisateurs | heures de disponibilité des applications critiques (planification et paie, PGI, application de pointage, portail des clients) pendant leurs plages d'utilisation / heures d'utilisation prévues × 100, chaque interruption comptée de son début à son rétablissement pour les utilisateurs, quel que soit l'hébergement | supervision des applications, y compris les services en ligne, et tickets d'incident de l'assistance | mensuelle, présentée au comité exécutif avec les incidents majeurs du mois | au moins 99,5 % par application et par mois, et aucune interruption de plus d'une heure pendant les jours de calcul de la paie ; cible revue chaque année | 99,8 % de disponibilité des serveurs affichés le mois d'une interruption de dix heures du service de paie |

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : part des jalons des projets du plan tenus à la date prévue (apprentissage) ; satisfaction des utilisateurs des agences et des chefs d'équipe, note moyenne d'une enquête trimestrielle (client) ; part des sites dont l'adresse et la surface concordent entre applications (processus) ; délai moyen de résolution des incidents des agences (client).
- Axe « client » ou « utilisateurs » pour la disponibilité vue par les utilisateurs, si le choix est justifié.
- Revue complète semestrielle au lieu d'annuelle, si elle reste liée à une mesure de l'usage.
- Cycle d'amélioration continue présenté sous son sigle anglais, s'il comporte les quatre étapes appliquées.

**Erreurs fréquentes**
- *Indicateurs génériques* ou *tableau de bord limité aux indicateurs techniques* (`ET-18`), *sans les cinq champs* ni justification (`JUR-A02`).
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts développée* : exclue par l'énoncé.
- *Question traitée comme une réorganisation de la DSI* : le reporting est un outil de pilotage.
- *Faiblesses citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Roue de Deming : planifier, faire, vérifier, agir | amélioration continue d'un dispositif de pilotage | F09 § 4.3 ; annexe 2.5 | notion de cours |
| Tableau de bord du SI, axes, indicateurs à cinq champs, critique d'un reporting et revue des cibles | structure, revue | F08 § 3 ; F09 § 4.1 à 4.3 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET FIABILISER LE SYSTÈME D'INFORMATION ET SES DONNÉES DE DURABILITÉ (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la chaîne du pointage à la paie | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 Un registre distribué des bons d'intervention ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques qui remontent du terrain | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers | 3,5 |
| 3.4 Une architecture de confiance | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 3,5 |
| 3.5 Des données de durabilité fiables et traçables | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) | 3 |
| **Dossier 3 – Auditer, sécuriser et fiabiliser le système d'information et ses données de durabilité** |  | **13** |

Répartition indicative : connaissances (plan et règles de rédaction d'une note de synthèse ; registre distribué et base centralisée ; quatre types de risques et cartographie ; principes du modèle Zero Trust ; exigences de collecte, de traçabilité et de fiabilité d'un état de durabilité) environ 2 points (la moitié des items 3.1-4 et 3.2-1, les items 3.3-1, 3.4-1 et 3.5-1) ; analyse des annexes et recommandations environ 11 points, soit environ 85 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, arrondies à 58 minutes.

---

### 3.1 – L'audit de la chaîne du pointage à la paie (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'évaluation, ni facteurs de succès d'un audit ; aucun calcul de paie, aucun droit du travail ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit.

**Annexes mobilisées** : annexe 3.1 (chaîne du pointage à la paie, point fort, six constats de Mme ESCALVIN sur un échantillon de 2 000 journées pointées en 2028, demande de la présidente) et annexe 1.1 (11 000 salariés, 9 900 agents, logiciel de planification et de paie d'HORVELIA, deux outils de planification régionaux, troisième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Trois constats choisis, établis par les faits et les chiffres de l'annexe (part de l'échantillon, nombre de comptes, de lignes ou de bulletins), chacun assorti du risque qu'il fait courir (heures payées sans travail, fraude ou complaisance indétectable, erreurs de paie, accès indus aux données des agents, insatisfaction des agents) | 0,5 |
| 2 | Recommandations précises qui traitent la cause et non le symptôme (journal des corrections avec valeur d'origine, auteur, date et motif obligatoire, validation et revue mensuelle ; retrait immédiat des comptes d'anciens chefs d'équipe, retrait automatique au départ et revue périodique des droits ; contrôle des totaux à chaque transfert puis suppression de la ressaisie) | 0,5 |
| 3 | Priorité et échéance justifiées par l'enjeu et la facilité de correction, cohérentes avec le calendrier (mai 2029, comité exécutif de juin 2029, paies des mois suivants) ; la désignation d'un responsable est appréciée, sans être exigée | 0,5 |
| 4 | Plan de la note de synthèse (en-tête et destinataire, contexte et périmètre, appréciation d'ensemble, constats prioritaires, recommandations avec responsable et échéance, suites et décisions attendues) et règles de rédaction (deux pages au plus, conclusion en tête, hiérarchie et non inventaire, faits chiffrés, neutralité, langage accessible, recommandations actionnables, constats validés avec les audités, aucune donnée nominative d'agent) | 0,5 |

Les items 1 à 3 sont acquis pour trois constats quelconques de l'annexe, isolés ou regroupés, dès lors que chacun porte ses cinq rubriques. Un constat sans risque ou sans échéance vaut au plus la moitié de sa part d'item.

**Réponse attendue**

*Le diagnostic de trois constats* (items 1 à 3). Un **diagnostic d'audit** présente, pour chaque faiblesse, le **constat** établi sur des faits vérifiables, le **risque** qu'il fait courir, la **recommandation** qui en traite la cause, la **priorité** et l'**échéance**, avec un responsable (F10 § 1.2 et § 5).

| | Constat (annexe 3.1) | Risque | Recommandation | Priorité, responsable et échéance |
|---|---|---|---|---|
| **D1 – Des heures corrigées sans trace, sans motif et sans revue** (constats 2 et 6) | environ **400** journées de l'échantillon sur 2 000 (**20 %**) corrigées par un chef d'équipe ; **trois corrections sur quatre ajoutent des heures** ; le logiciel ne garde que la dernière valeur : ni heure d'origine, ni auteur, ni date, ni motif ; **aucune revue** ni par les directeurs d'agence ni par le service de la paie, aucun état des corrections | heures payées sans travail effectué, par erreur, complaisance ou fraude, **indétectables** faute de trace ; celui qui corrige n'est contrôlé par personne (séparation des tâches absente) ; impossible de répondre à un agent qui conteste son bulletin | **journal des corrections** dans le logiciel : heure pointée d'origine conservée, auteur, date et **motif obligatoire** choisi dans une liste ; **validation par le directeur d'agence** des corrections qui ajoutent des heures au-delà d'un seuil ; **état mensuel** des corrections par chef d'équipe et par agent, revu par le directeur d'agence avant la paie, et sondage par le service de la paie (F10 § 3.1 et § 3.2) ; demande correspondante à HORVELIA | **priorité 1** (une journée sur cinq corrigée, risque de fraude) ; responsable de la paie, directeurs d'agence, DSI pour les réglages du logiciel ; revue mensuelle à partir d'un export dès la paie de juin 2029 ; journal et motif obligatoire pour la paie de septembre 2029 |
| **D2 – Des droits d'anciens chefs d'équipe toujours actifs** (constat 5) | **90** des **600** comptes autorisés à corriger les heures (**15 %**) appartiennent à des chefs d'équipe partis ou qui ont changé de fonction ; **deux** ont servi après le départ de leur titulaire ; les agences ne signalent pas les départs | corrections faites sous l'identité d'un absent, donc non imputables ; accès indu aux heures, aux plannings et aux éléments de paie des agents, données personnelles que le RGPD impose de protéger (annexe 3.6) | **désactivation immédiate** des 90 comptes et examen des deux utilisations après départ ; **procédure arrivées, mobilités et départs** : le départ ou le changement de fonction enregistré dans la paie déclenche le retrait des droits ; **revue semestrielle** des droits par les directeurs d'agence ; droits limités aux équipes de chaque chef d'équipe | **priorité 1** (correction rapide, risque immédiat) ; DSI et directeurs d'agence ; désactivation en mai 2029 ; procédure en septembre 2029 ; première revue en décembre 2029 |
| **D3 – Un transfert manuel des heures et des bulletins corrigés après coup** (constats 3 et 4) | dans les deux directions régionales dotées de leur propre outil, **export et import** hebdomadaires d'un tableur **retouché à la main** ; environ **1 500 lignes rejetées** en 2028, ressaisies à la main ; **aucun rapprochement** des totaux ; environ **4 000 bulletins sur 132 000 (3 %)** corrigés le mois suivant, **deux sur trois** à la suite d'une erreur d'heures | heures perdues, doublées ou modifiées hors de tout contrôle ; erreurs de paie et réclamations des agents, à rebours de l'objectif « rendre les métiers des agents plus attractifs » ; charge de régularisation pour le service de la paie | **contrôle des totaux** à chaque transfert (nombre de lignes et d'heures exportées et importées), rejets tracés et traités avant la paie, fichier non retouché entre l'export et l'import ; à terme, **suppression de la ressaisie** (liaison automatique ou abandon des outils régionaux, à arbitrer par la direction générale) ; suivi mensuel du taux de bulletins corrigés | **priorité 2** (enjeu limité à deux directions, solution durable plus longue) ; directeurs régionaux concernés, service de la paie, DSI ; contrôle des totaux pour la paie de juillet 2029 ; décision sur la ressaisie fin 2029 |

Points d'appui de la correction :
- la priorité se justifie par l'enjeu et par la facilité de correction : retirer 90 comptes prend quelques jours ; tracer et revoir les corrections touche toutes les paies ; supprimer la ressaisie suppose un projet ;
- le **point fort** (chaque heure payée provient du logiciel) est à reconnaître : le problème n'est pas l'absence d'outil, mais l'absence de trace et de contrôle des modifications ;
- les recommandations ne demandent ni calcul de paie ni analyse du temps de travail : elles portent sur la trace, les droits et les contrôles du SI.

*Le plan et les règles de rédaction de la note de synthèse* (item 4).

**Plan proposé** (deux pages au plus) :
1. **En-tête** : destinataire (Mme FERVALOUX, présidente-directrice générale), émetteur, date, objet (« Audit de la chaîne du pointage à la paie »), diffusion (comité exécutif de juin 2029).
2. **Contexte, objectif et périmètre** (trois lignes) : la paie des 11 000 salariés repose sur les heures pointées ; périmètre : pointage, corrections, transfert depuis les outils régionaux, paie, droits ; méthode : échantillon de 2 000 journées de 2028 dans les seize agences et revue des droits.
3. **Appréciation d'ensemble** (une phrase, en tête) : la chaîne fonctionne, mais une heure payée ne peut pas être prouvée, car ses modifications ne laissent pas de trace et ne sont revues par personne.
4. **Constats prioritaires**, hiérarchisés (trois à cinq), chacun avec son risque et un chiffre clé.
5. **Recommandations et plan d'action** : un tableau (recommandation, priorité, responsable, échéance).
6. **Suites** : décisions attendues du comité exécutif, suivi trimestriel des actions, audit de suivi fin 2029 ; renvoi au rapport détaillé.

**Règles de rédaction** : deux pages au plus ; **la conclusion d'abord** (la présidente lit la première phrase) ; **hiérarchiser** au lieu de recopier les six constats ; des **faits chiffrés** et vérifiables (« 20 % des journées corrigées »), sans adjectifs ; un ton **neutre**, qui vise les dispositifs et non les personnes, **sans nom d'agent ni de chef d'équipe** ; un vocabulaire accessible à un comité exécutif, sans jargon informatique ; des recommandations **actionnables** (un verbe d'action, un responsable, une échéance) ; des constats **validés au préalable avec les audités** ; titres courts et un tableau lisible ; le détail renvoyé au rapport.

**Réponses tolérées**
- Tout autre choix ou regroupement de trois constats (par exemple les pointages acceptés à deux kilomètres du site et le même téléphone utilisé pour deux agents : rayon ajusté à chaque site, téléphone lié à un seul agent, pointage de secours validé par le chef d'équipe), si chaque diagnostic porte ses cinq rubriques et s'appuie sur les chiffres de l'annexe.
- Diagnostic présenté en paragraphes plutôt qu'en tableau, si les cinq rubriques sont identifiables.
- Priorités différentes, si elles sont justifiées.
- Note de synthèse rédigée en partie (premières lignes) en plus de son plan, si le plan et les règles restent identifiables.

**Erreurs fréquentes**
- *Constats recopiés sans risque ni hiérarchie* ; note qui reprend les six constats dans l'ordre de l'annexe (`JUR-T03` analyser et argumenter, ne pas décrire ; `JUR-S07` note de synthèse concise).
- *Recommandations qui traitent le symptôme* (« rappeler les règles aux chefs d'équipe ») sans traiter la cause, ou sans responsable ni échéance (`JUR-T01` contextualiser chaque notion).
- *Démarche d'audit décrite* à la place du diagnostic et du plan demandés (`JUR-T07` répondre à la seule question posée) ; *audit du SI confondu avec l'audit légal* ou calcul de rappels de paie (`ET-34` audit du SI confondu avec l'audit légal).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Diagnostic d'audit et note de synthèse | constat, risque, recommandation, priorité, responsable, échéance ; note bornée, hiérarchisée, adressée à un destinataire | F10 § 1.2 et § 5 | notion de cours |
| Séparation des tâches, habilitations et piste d'audit | validation par une autre personne, revue des droits, journal des modifications | F10 § 3.1 et § 3.2 | notion de cours |
| RGPD | sécurité des données des agents | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.2 – Un registre distribué des bons d'intervention ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, solution centralisée, intégration au SI existant, données personnelles). Limites : ni cryptoactifs ni jetons, ni typologie des applications ; aucun développement de chaîne de blocs ; aucune écriture.

**Annexes mobilisées** : annexe 3.2 (note du directeur commercial, proposition de NODALISSE, solution centralisée du service des systèmes d'information), annexe 3.6 (ISO 22739:2024, RGPD, eIDAS) et annexe 1.1 (portail des clients, progiciel de gestion intégré qui émet les factures).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Registre distribué distingué d'une base centralisée (registre répliqué entre les nœuds de plusieurs participants, mis à jour par consensus, inscriptions horodatées, chaînées, pratiquement inaltérables, sans administrateur unique ; ISO 22739 n'en fixe que le vocabulaire) ; valeur ajoutée appréciée au regard du besoin réel (un seul acteur écrit les bons, les clients lisent ; le portail horodate déjà ; deux contestations par an réglées avec les bons) et de la solution centralisée | 0,5 |
| 2 | Coûts comparés sur une même durée (sur trois ans, environ 310 k€ contre environ 45 k€, face à environ 20 k€ de factures contestées par an) ; deux limites justifiées (nœuds tous exploités par NODALISSE ; intégrité de l'inscription et non vérité du bon ; données personnelles dans un registre inaltérable ; pas de lien avec le PGI qui facture) ; recommandation motivée | 0,5 |

**Réponse attendue**

*Registre distribué et valeur ajoutée* (item 1). Un **registre distribué** est **répliqué entre les nœuds** de plusieurs participants et mis à jour selon une règle de **consensus**, sans administrateur unique : chaque inscription est horodatée et chaînée aux précédentes, donc pratiquement inaltérable ; une **base de données centralisée** est tenue par un administrateur qui peut la corriger, et suppose que ses utilisateurs lui fassent confiance (F11 § 1). ISO 22739:2024 en fixe le **vocabulaire**, sans exigence ni certification (annexe 3.6). La valeur ajoutée se juge au **besoin réel** (F11 § 2.2) :
- **un seul acteur écrit** les bons, CLAIRVESSE ; les trois clients ne font que les lire : la condition première d'un registre distribué, plusieurs acteurs qui écrivent sans se faire confiance, n'est pas remplie ;
- la confiance existe déjà : en 2028, **deux contestations** seulement, d'environ 10 k€ chacune, réglées en un mois avec les bons du portail, qui **horodate déjà** chaque bon et les conserve depuis 2026 ;
- le vrai besoin des clients est de **vérifier eux-mêmes** les prestations facturées, ce qu'un accès en consultation au portail, un journal des modifications et un rapprochement avec les factures satisfont.

*Coûts, limites et recommandation* (item 2).
- **Coûts sur trois ans** : registre, 40 + 3 × 90 = **310 k€** environ ; solution centralisée, 30 + 3 × 5 = **45 k€** environ, soit près de sept fois moins ; à comparer à environ **20 k€** de factures contestées par an, qui ne sont pas perdues.
- **Limites** (deux attendues) :
  - **une décentralisation de façade** : NODALISSE exploiterait elle-même les quatre nœuds sur ses serveurs ; le registre serait de fait centralisé chez un tiers, sans la confiance répartie qui justifie la technologie, et le groupe dépendrait d'une jeune entreprise ;
  - **l'intégrité n'est pas la vérité** : la chaîne garantit qu'un bon n'a pas été modifié après son inscription, non qu'il est juste ; un bon « signé » d'un trait de doigt, avec un nom saisi librement, deviendrait inaltérable même s'il est faux (F11 § 2.3) ;
  - **les données personnelles** : les noms des agents et des chefs d'équipe et l'image de la signature seraient inscrits dans un registre inaltérable partagé avec des tiers, à rebours de la minimisation et de la durée de conservation limitée (annexe 3.6) ;
  - **l'intégration** : sans raccordement au progiciel de gestion intégré qui émet les factures, le registre ne prouve pas que la facture correspond aux bons.

**Recommandation** : **ne pas retenir** le registre de NODALISSE et adopter la **solution centralisée** du service des systèmes d'information, renforcée par la **signature électronique avancée** des bons et l'horodatage (question 3.4) : elle répond au besoin de vérification des clients pour un coût bien moindre. Un registre distribué serait à réexaminer si plusieurs acteurs devaient écrire (par exemple des sous-traitants et les clients qui valident eux-mêmes les bons), si chaque participant exploitait son nœud et si seules des empreintes, sans donnée personnelle, étaient inscrites.

**Réponses tolérées**
- Essai limité à un client, si le candidat le conditionne à des nœuds exploités par les participants, à l'absence de données personnelles inscrites et à une comparaison avec la solution centralisée.
- Coûts comparés sur une autre durée, si le calcul est juste et la durée identique pour les deux solutions.
- Mention, en une phrase, d'un consensus économe en énergie (validation entre membres identifiés, sans calcul intensif) comme point non bloquant.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la vérité des bons inscrits (`ET-08` blockchain confondue avec une base de données distribuée).
- *Avantages sans limites*, « argument commercial » accepté sans examen du besoin (`ET-19` opportunités sans risques).
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* ; développement technique ou jetons — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué, grille d'opportunité, limites | nœuds, consensus, inaltérabilité ; plusieurs acteurs qui écrivent sans se faire confiance ; base centralisée ; données saisies, données personnelles, intégration | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques qui remontent du terrain (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (évaluation par probabilité et impact, traitement, apport et limite d'un outil d'apprentissage automatique de détection, contrôle humain) ; `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » (classement, cartographie probabilité × impact, mesure de traitement). Limites : aucune qualification pénale, aucun droit du travail, aucune analyse juridique ; aucun système d'IA classé dans une catégorie de risque ; aucun développement d'apprentissage automatique ; ni analyse d'impact sur l'activité, ni orientation stratégique de l'IA ; l'architecture des accès relève de la question 3.4.

**Annexes mobilisées** : annexe 3.3 (téléphones des agents, groupes de messagerie, capteurs, service d'HORVELIA, appel du samedi 17 mars 2029, outil d'IA, échelle de cotation et zones de la cartographie), annexe 3.6 (RGPD, AI Act) et annexe 1.1 (9 900 agents, application de pointage sur le téléphone personnel, capteurs chez quarante clients pilotes, logiciel de planification et de paie d'HORVELIA, troisième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Quatre types de risques présentés (cybermenace : acte malveillant contre le SI ou ses utilisateurs ; défaillance opérationnelle : panne, erreur, dépendance à un prestataire qui interrompt le service ; risque réglementaire : manquement à une règle applicable, ici le RGPD ou l'AI Act ; risque métier : atteinte à l'activité, aux clients ou à la réputation née de l'usage du SI) ; cartographie expliquée (probabilité et impact cotés de 1 à 4, zones rouge, orange et verte) ; les quatre types couverts par les cinq risques | 0,5 |
| 2 | Premier risque : cause, événement, conséquence, type, position justifiée par l'annexe et mesure de traitement (par exemple la voix imitée qui obtient l'ouverture d'un site : cybermenace, P 3 × I 4, zone rouge) | 0,5 |
| 3 | Deuxième risque, même exigence (par exemple les codes d'alarme et les photographies de clés dans des groupes de messagerie grand public : risque métier, P 4 × I 3, zone rouge) | 0,5 |
| 4 | Troisième risque, même exigence (par exemple la dépendance au service unique d'HORVELIA : défaillance opérationnelle, P 3 × I 4, zone rouge) | 0,5 |
| 5 | Quatrième risque, même exigence (par exemple les téléphones personnels anciens ou partagés : risque réglementaire, P 4 × I 3, zone rouge) | 0,5 |
| 6 | Cinquième risque, même exigence (par exemple les capteurs reliés au réseau interne des clients : cybermenace, P 2 × I 3, zone orange) | 0,5 |
| 7 | Apport de l'outil d'IA apprécié avec les chiffres de l'essai (examen de tous les pointages, douze cas d'heures payées sans travail révélés, environ 150 alertes confirmées) ; une limite justifiée (environ cinq alertes sur six non confirmées ; angle mort des outils régionaux ; « score de fiabilité » inexpliqué et surveillance des agents) et la condition qui en découle (contrôle humain avant toute suite) ; une confusion avec l'IA générative coûte l'item | 0,5 |

Les items 2 à 6 rémunèrent cinq risques, dans n'importe quel ordre, parmi ceux du tableau ou d'autres tirés de l'annexe, dès lors que les quatre types sont représentés. Une position différente d'un niveau est acceptée si elle est justifiée ; un risque sans mesure ou sans position vaut au plus la moitié de l'item.

**Réponse attendue**

*Les quatre types de risques et la cartographie* (item 1). Un risque lié au SI est un événement redouté, défini par sa cause et sa conséquence, apprécié par sa **probabilité** et son **impact** pour le traiter (réduire, éviter, transférer ou accepter). On distingue (F12 § 0 et § 5) :
- la **cybermenace** : un acte malveillant contre le SI ou ses utilisateurs (usurpation d'identité, hameçonnage, intrusion, rançongiciel), aujourd'hui augmenté par l'IA ;
- la **défaillance opérationnelle** : une panne, une erreur ou la défaillance d'un prestataire qui interrompt ou fausse le service ;
- le **risque réglementaire** : un manquement à une règle applicable, ici le RGPD ou l'AI Act (annexe 3.6) ;
- le **risque métier** : une atteinte à l'activité, aux clients, à la réputation ou aux résultats, née de l'usage du SI.
La **cartographie** de l'annexe 3.3 place chaque risque selon sa probabilité et son impact (de 1 à 4) : zone rouge si les deux sont au moins égaux à 3, orange si l'un des deux l'est, verte sinon.

| Risque (cause → événement → conséquence) | Type | Probabilité | Impact | Zone | Mesure de traitement |
|---|---|---|---|---|---|
| **R1 – Une voix imitée obtient l'ouverture d'un site** (item 2) : voix du responsable des services généraux d'un client imitée par un outil d'IA, aucune procédure de vérification → le chef d'équipe d'astreinte fait ouvrir le site le dimanche 18 mars et communique le code d'alarme → ordinateurs portables volés pour environ 60 k€, client qui envisage de partir | cybermenace (usurpation par ingénierie sociale, augmentée par l'IA générative) | 3 : déjà arrivé dans le groupe | 4 : perte possible d'un grand client d'environ 1,2 M€ de chiffre d'affaires par an, sûreté d'un site atteinte | **rouge** | **réduire** : aucune ouverture ni aucun code donnés sur un simple appel ; **contre-appel** au numéro enregistré pour le client, ou validation par le directeur d'agence ; liste des interlocuteurs habilités de chaque client ; sensibilisation des chefs d'équipe d'astreinte aux voix et aux messages imités |
| **R2 – Des codes d'alarme et des clés qui circulent** (item 3) : environ 400 groupes d'une messagerie grand public, dont un sur trois compte d'anciens salariés, où circulent codes d'alarme et photographies de clés → codes accessibles à des personnes qui ne devraient plus les connaître ou à un voleur de téléphone → intrusion chez un client, perte de sa confiance | risque métier (sûreté des sites des clients et confiance) | 4 : l'événement se produit déjà : les codes sont accessibles en continu à d'anciens salariés, et un voleur de téléphone y a eu accès en janvier 2029 | 3 : 25 sites dont les codes ont dû être changés, sûreté de plusieurs sites atteinte | **rouge** | **réduire** : interdire les codes et les photographies de clés dans la messagerie ; codes rangés dans un **coffre numérique** du groupe, consultables nominativement par les seules personnes affectées au site, avec journal des consultations et retrait au départ ; messagerie professionnelle gérée par le groupe pour les équipes ; purge des groupes et des anciens membres |
| **R3 – La planification et la paie arrêtées par la défaillance d'un seul prestataire** (item 4) : planification, pointages et paie sur le seul service d'HORVELIA, sans copie ni procédure de repli → interruption pendant la période de paie, comme le 27 mars 2029 → paie de 11 000 salariés versée en retard, sites mal planifiés | défaillance opérationnelle (dépendance à un prestataire) | 3 : déjà arrivé (dix heures d'interruption) | 4 : paie de tous les salariés interrompue ou retardée | **rouge** | **réduire** : **copie quotidienne** des plannings et des heures pointées chez CLAIRVESSE ; **procédure de fonctionnement dégradé** (plannings consultables hors ligne, calendrier de paie avec une marge, qui alerte qui) ; suivi par le groupe de la disponibilité du service ; exigences à porter auprès de l'éditeur |
| **R4 – Des téléphones personnels anciens ou partagés** (item 5) : environ 3 000 téléphones de plus de six ans sans mise à jour de sécurité, téléphones partagés en famille, application qui reste connectée → planning de l'agent, adresses et horaires des sites accessibles à des tiers ou à un logiciel malveillant → manquement à l'obligation de protéger les données personnelles des agents par des mesures adaptées, informations utiles à une intrusion | risque réglementaire (RGPD : sécurité des données personnelles) | 4 : l'événement se produit déjà : plannings et adresses des sites accessibles en continu à des membres des familles, pour environ 30 % des agents | 3 : atteinte aux données personnelles de nombreux agents et à la sûreté des sites | **rouge** | **réduire** : application protégée par une authentification propre et déconnectée automatiquement, données de l'application cloisonnées et effaçables à distance, version minimale du système exigée ; pour les agents dont le téléphone est trop ancien ou partagé, pointage de secours (borne sur site ou validation par le chef d'équipe) ou téléphone simple fourni (renvoi à la question 3.4) |
| **R5 – Des capteurs branchés sur le réseau interne des clients** (item 6) : capteurs reliés au réseau interne de quinze clients pilotes, jamais mis à jour, comptages transmis en partie en clair → un capteur compromis sert de porte d'entrée dans le réseau du client → atteinte au SI du client, mise en cause de CLAIRVESSE | cybermenace (objets connectés) | 2 : déjà arrivé chez d'autres entreprises de services aux bâtiments, jamais chez CLAIRVESSE (annexe 3.3 C) | 3 : SI de plusieurs clients exposé, confiance atteinte, demande de preuve restée sans réponse | **orange** | **réduire** : capteurs placés sur un **réseau séparé** chez chaque client, qui ne permet que l'envoi des comptages vers la plateforme ; échanges chiffrés ; mises à jour exigées de la jeune entreprise ; réponse écrite au client pilote |
| **R6 – Des heures payées sans travail effectué** (toléré) : pointages acceptés à deux kilomètres du site, même téléphone pour deux agents, corrections sans trace (annexe 3.1) → heures payées à tort → perte financière et iniquité entre agents | risque métier | 3 : douze cas révélés par l'essai dans une seule agence | 2 : perte limitée par agence | **orange** | **réduire** : rayon de pointage ajusté au site, téléphone lié à un seul agent, journal et revue des corrections (question 3.1), outil d'IA sous contrôle humain |

R1 à R4, en zone rouge, sont à traiter sans délai ; R1 et R2 se corrigent en quelques semaines par des règles de travail, R3 et R4 demandent des moyens. Les mesures ne se réduisent pas à des outils : contre-appel, interdiction des codes dans la messagerie, procédure dégradée et sensibilisation sont des mesures organisationnelles et humaines.

*L'outil d'IA de détection des pointages anormaux* (item 7).
- **Apport** : c'est un outil d'**apprentissage automatique** qui apprend le comportement habituel des pointages et signale les écarts ; il **n'est pas** une IA générative, contrairement à l'outil qui a imité la voix du client (F13 § 1). Il examine **tous les pointages**, quand l'auditrice n'a pu examiner qu'un échantillon de 2 000 journées ; lors de l'essai, environ **150 alertes confirmées** et **douze cas d'heures payées sans travail** que personne n'avait vus.
- **Une limite** (au choix) :
  - **les fausses alertes** : environ 750 des 900 alertes, **cinq sur six**, n'étaient pas confirmées (parkings en sous-sol, gares, remplacements) ; généralisées aux seize agences, elles noieraient les directeurs d'agence et jetteraient le soupçon sur des agents de bonne foi : une alerte est une corrélation, non une preuve ;
  - **l'angle mort** : l'outil ne voit pas les heures reprises des deux outils régionaux, précisément les plus exposées aux erreurs (annexe 3.1) ;
  - **le « score de fiabilité »** : une note individuelle inexpliquée, transmise au directeur d'agence, à partir de données de géolocalisation, fait de l'outil un instrument de surveillance des agents ; elle se heurte à la minimisation des données et à l'information des personnes (annexe 3.6) et ne peut fonder aucune décision.
- **Condition** : **contrôle humain** de chaque alerte avant toute suite, pas de score individuel, information des agents, formation des directeurs d'agence à l'outil et à ses limites (maîtrise de l'IA, annexe 3.6 ; F13 § 4).

**Réponses tolérées**
- Autres risques tirés de l'annexe et justifiés : décisions fondées sur le « score de fiabilité » (risque réglementaire ou éthique) ; dépendance à la jeune entreprise pour les capteurs (défaillance opérationnelle).
- Type différent, s'il est argumenté (R2 présenté comme cybermenace, fuite de données confidentielles ; R4 comme cybermenace).
- Traitements présentés selon les quatre options (réduire, éviter, transférer, accepter), si chacun est appliqué au risque ; mention de la cyberassurance comme transfert du risque résiduel de R1.
- Mention d'une analyse d'impact relative à la protection des données pour l'outil d'IA, en principe, sans la conduire.
- Mention, en principe, que la notation des salariés par un système d'IA relèvera des règles applicables aux systèmes à haut risque à partir du 02/12/2027 (F13 § 5.2) : non pénalisée, sans classement attendu.

**Erreurs fréquentes**
- *Typologie récitée sans cartographie ni mesure*, ou risques formulés comme des thèmes (« la sécurité ») plutôt que comme des événements (`JUR-T01` contextualiser chaque notion ; `JUR-T03` analyser et argumenter, ne pas décrire).
- *IA présentée comme infaillible* ou outil recommandé sans limite (`ET-19` opportunités sans risques) ; *apprentissage automatique confondu avec l'IA générative* (`ET-09` IA générative confondue avec l'apprentissage automatique).
- *Appareils personnels réduits à un problème de virus* (`ET-16` BYOD réduit à un problème de virus).
- *Qualification pénale de l'usurpation*, analyse du droit du travail ou système d'IA classé dans une catégorie de risque de l'AI Act — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI, cotation et traitement | cybermenaces, défaillances, risques réglementaires et métiers ; probabilité, impact, options de traitement ; menaces augmentées par l'IA | F12 § 0, § 4 et § 5 | notion de cours |
| Intelligence artificielle | apprentissage automatique et IA générative ; fausses alertes, biais, contrôle humain ; gouvernance | F13 § 1, § 3 et § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025, en principe ; aucun système classé | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | sécurité des données des agents, minimisation, information | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.4 – Une architecture de confiance (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre d'architecture, authentification forte, accès conditionnel, segmentation, chiffrement, signature électronique au sens du règlement eIDAS, indicateur d'efficacité). Limites : aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; ni politique de sécurité fondée sur une analyse des risques, ni rôles de sécurité.

**Annexes mobilisées** : annexe 3.4 (architecture actuelle, résumé de la doctrine Zero Trust, demande de M. QUERVANIL), annexe 3.6 (Zero Trust, eIDAS, ISO/IEC 27001:2022, RGPD) et annexe 1.1 (9 900 agents et application de pointage sur le téléphone personnel, portail des clients, capteurs chez quarante clients pilotes, seize agences, troisième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Principes du modèle Zero Trust présentés comme un cadre d'architecture, et non un produit (aucune confiance par défaut liée à la place dans le réseau ; chaque accès authentifié, autorisé selon le besoin et le contexte, contrôlé ; moindre privilège ; zones aux échanges limités ; surveillance continue ; démarche progressive qui complète la défense en profondeur), appliqués à la demande du DSI | 0,5 |
| 2 | Agents : authentification propre à l'application, téléphone enregistré et lié à un seul agent, accès conditionnel (téléphone enregistré, version du système à jour, proximité du site), données de l'application chiffrées et effaçables, pointage de secours ; risque : code à quatre chiffres jamais changé, téléphones partagés, même téléphone pour deux agents | 0,5 |
| 3 | Chefs d'équipe : comptes nominatifs et authentification forte sur les tablettes, fin du compte d'agence, verrouillage et sessions courtes, gestion de flotte (chiffrement, effacement à distance), droits limités à l'équipe ; risque : compte unique au mot de passe connu de tous, session ouverte, corrections non imputables | 0,5 |
| 4 | Portail des clients : comptes nominatifs gérés par un référent du client, deuxième facteur, accès conditionnel (nouvel appareil, consultation massive), revue des comptes ; risque : comptes partagés, simple mot de passe, ancien salarié d'un client qui consulte trois mois | 0,5 |
| 5 | Capteurs : segmentation (réseau séparé du réseau interne du client, qui ne permet que l'envoi des comptages), chiffrement des échanges, identité propre de chaque capteur ; risque : capteurs sur le réseau interne, comptages en clair ; l'extension des zones au réseau des agences est appréciée, sans être exigée | 0,5 |
| 6 | Signature électronique des bons d'intervention : signature avancée au sens du règlement eIDAS (signataire identifié, lien univoque, modification ultérieure détectable), horodatage, bon scellé et non modifiable sans trace ; risque : trait de doigt et nom saisi librement, une quarantaine de bons contestés | 0,5 |
| 7 | Ordre de mise en œuvre justifié (chefs d'équipe et portail d'abord, en lien avec l'audit et les incidents ; capteurs et réseaux ensuite ; agents et signature des bons par une évolution de l'application de pointage) et un indicateur d'efficacité complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Les principes du modèle Zero Trust* (item 1). Le **modèle Zero Trust** est un **cadre d'architecture**, et non un produit qu'on achète : il n'accorde **aucune confiance par défaut** à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau ; **chaque accès** est authentifié, autorisé selon le besoin et selon le **contexte** (identité, état de l'équipement, sensibilité de la ressource), puis contrôlé ; il applique le **moindre privilège**, découpe le système en **zones** aux échanges limités et **surveille en continu** ; il se construit **progressivement** et complète la défense en profondeur sans la remplacer (annexes 3.4 B et 3.6 ; F12 § 3). Il répond à la demande de M. QUERVANIL : aujourd'hui, détenir un code à quatre chiffres, une tablette d'agence ou un capteur branché chez un client suffit pour être cru.

| Situation | Architecture de confiance proposée | Risque traité (annexe 3.4) |
|---|---|---|
| **M1 – Les agents** (item 2) | **authentification** propre à l'application, plus forte que le code actuel (code personnel renouvelé associé au **téléphone enregistré**, facteur de possession, ou déverrouillage biométrique du téléphone) ; **un téléphone lié à un seul agent** ; **accès conditionnel** : pointage accepté depuis le téléphone enregistré, avec une version du système encore mise à jour et à proximité du site ; données de l'application **chiffrées**, cloisonnées et effaçables à distance, déconnexion automatique ; **pointage de secours** pour les téléphones trop anciens ou partagés (borne sur site ou validation par le chef d'équipe), pour ne pas bloquer les agents ; un espace de l'agent dans l'application pour recevoir plannings et consignes, à la place des SMS et des groupes de messagerie | matricule et code à quatre chiffres jamais changé ; téléphones partagés en famille ; même téléphone pour deux agents (annexe 3.1) ; plannings et consignes par SMS ou messagerie grand public |
| **M2 – Les chefs d'équipe** (item 3) | **comptes nominatifs** sur les tablettes, fin du compte unique par agence ; **authentification forte** (deuxième facteur : badge personnel ou code à usage unique) ; verrouillage automatique et **sessions courtes** ; **gestion de flotte mobile** des 600 tablettes (inventaire, chiffrement du stockage, verrouillage et effacement à distance) ; **moindre privilège** : chaque chef d'équipe ne corrige que les heures de son équipe, retrait des droits au départ (question 3.1) | compte unique par agence dont le mot de passe, connu de tous, n'a pas changé depuis 2026 ; session du logiciel de paie ouverte toute la journée : corrections non imputables |
| **M3 – Le portail des clients** (item 4) | **comptes nominatifs** pour chaque salarié du client, gérés par un **référent désigné chez le client**, qui retire les comptes de ses salariés partis ; **deuxième facteur** ; **accès conditionnel** : nouvel appareil, consultation massive ou export inhabituel déclenchent une nouvelle authentification ; chaque compte ne voit que les sites de son client ; revue annuelle des comptes avec chaque client | environ 5 000 comptes protégés par un simple mot de passe et souvent partagés ; ancien salarié d'un client qui a consulté trois mois les bons et les contrôles de son ancien employeur |
| **M4 – Les capteurs** (item 5) | **segmentation** : chez chaque client, les capteurs sont placés sur un **réseau séparé** de son réseau interne, qui ne leur permet que d'envoyer leurs comptages à la plateforme ; **identité propre** de chaque capteur vérifiée par la plateforme ; échanges **chiffrés** ; mises à jour exigées de la jeune entreprise ; prolongement apprécié, non exigé, dans les **agences** : zones séparées pour les postes, les tablettes et l'accès des visiteurs, et accès au progiciel de gestion intégré selon l'identité de l'utilisateur et l'état de son équipement, non selon sa présence dans le réseau | capteurs sur le réseau interne de quinze clients, comptages en partie en clair ; réseau unique dans chaque agence, d'où l'on joint le progiciel de gestion intégré et les serveurs du siège |
| **M5 – La signature électronique des bons d'intervention** (item 6) | **signature électronique avancée** au sens du règlement eIDAS : signataire **identifié** (code reçu sur son téléphone ou compte nominatif du portail, M3), signature liée au bon de manière univoque, **toute modification ultérieure détectable** ; **horodatage électronique** ; bon scellé, puis non modifiable sans trace ; la signature qualifiée, équivalente à une signature manuscrite, n'est pas nécessaire pour un bon courant | trait de doigt enregistré comme une image, nom saisi librement, rien ne relie la signature au signataire ; une quarantaine de bons contestés en 2028 |

*Ordre de mise en œuvre et indicateur* (item 7).
1. **De juin à septembre 2029, M2 et M3** : comptes nominatifs et deuxième facteur pour les chefs d'équipe et le portail ; ils répondent aux constats de l'audit (corrections non imputables) et à l'accès de l'ancien salarié d'un client, et se déploient vite.
2. **Au second semestre 2029, M4** : réseaux séparés pour les capteurs, d'abord chez les quinze clients où ils sont sur le réseau interne, puis zones dans les seize agences.
3. **En 2029-2030, M1 et M5**, par une évolution de l'application de pointage : authentification renforcée, accès conditionnel et signature avancée des bons, avec un pointage de secours pour les téléphones anciens.

La démarche est **progressive**, pilotée par l'ingénieur chargé de la sécurité, et suppose l'adhésion des agents (aucun agent bloqué par un téléphone ancien) et des clients (référents désignés, réseau séparé). Elle s'inscrit dans une démarche de management de la sécurité conforme, en principe, à ISO/IEC 27001:2022, dont les mesures couvrent le contrôle des accès, l'authentification, la cryptographie et la sécurité des réseaux (annexe 3.6), sans démarche de certification.

**Indicateur d'efficacité** (un seul attendu) : **taux de comptes nominatifs protégés par un deuxième facteur** = nombre de comptes actifs des chefs d'équipe et du portail des clients, nominatifs et protégés par un deuxième facteur / nombre total de comptes actifs des chefs d'équipe et du portail ; source : annuaires des comptes du logiciel de planification et de paie et du portail ; fréquence mensuelle ; cible 100 % fin 2029 ; axe processus.

**Réponses tolérées**
- Autre indicateur complet qui mesure l'efficacité d'une mesure : **taux de bons d'intervention signés électroniquement** = nombre de bons signés par une signature électronique avancée / nombre de bons enregistrés ; source : portail des clients ; mensuelle ; cible 90 % fin 2030 ; axe client ; ou **part des clients pilotes dont les capteurs sont sur un réseau séparé** = nombre de clients pilotes dont les capteurs sont isolés de leur réseau interne / 40 ; source : inventaire des capteurs tenu par le service des systèmes d'information ; trimestrielle ; cible 100 % fin 2029 ; axe processus.
- Fourniture de téléphones professionnels simples à tous les agents, si le candidat en mesure la portée et maintient l'accès conditionnel.
- Signature électronique simple pour les bons courants, si le candidat explique sa force probante plus faible et maintient l'horodatage et l'identification du signataire.
- Ordre différent, s'il est justifié par les risques.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit* à acheter ou comme une réponse à tous les risques (`JUR-S03` Zero Trust, cadre architectural et non solution logicielle ; `ET-04` Zero Trust présenté comme un produit).
- *Authentification forte confondue avec un mot de passe complexe* (`ET-28` identification, authentification et autorisation confondues) ; *gestion de flotte mobile confondue avec la gestion des données de référence* (`ET-13` MDM sans précision).
- *Mesures sans risque ni indicateur*, ou indicateur incomplet (`JUR-S05` mesures opérationnelles cohérentes ; `ET-18` indicateurs génériques).
- *Paramétrage d'équipements, test technique de sécurité ou démarche de certification* — non attendus (`JUR-T07` répondre à la seule question posée) ; *norme, référentiel et solution confondus* (`JUR-S06` confondre référentiels, normes et solutions techniques).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle Zero Trust | cadre d'architecture, aucune confiance implicite, accès authentifié et autorisé en contexte, zones, défense en profondeur | `zero_trust_anssi` ; F12 § 3 | avis de 2021 |
| Architecture de confiance | authentification multifacteur, accès conditionnel, gestion de flotte mobile, segmentation, chiffrement, appareils personnels, indicateurs d'efficacité | F12 § 3 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; mesures sur les accès, l'authentification, la cryptographie, les réseaux | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Règlement eIDAS | services de confiance ; signature simple, avancée, qualifiée ; horodatage | `eidas_910_2014`, `eidas2` ; F06 § 5 | en vigueur |
| RGPD | sécurité des données des agents et des clients | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Des données de durabilité fiables et traçables (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données ESG ; rôle du SI et de la DSI ; publication volontaire donnée par l'énoncé). Limites : aucun assujettissement à déterminer ; aucun code d'exigence ni point de données des ESRS ; aucun calcul d'émissions ; aucune donnée de santé individuelle ; ni Green IT, ni stratégie SI responsable, ni observations d'un vérificateur.

**Annexes mobilisées** : annexe 3.5 (chiffres publiés pour 2028 et leurs sources, observations de M. PRAVELOT, demande du gestionnaire d'immeubles de bureaux), annexe 3.6 (CSRD et ESRS révisées) et annexe 1.1 (état de durabilité publié volontairement depuis l'exercice 2026, seize agences, 5 800 sites, nombreux tableurs, quatrième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Exigences présentées en principe : un état conforme aux ESRS, même publié volontairement, en respecte les exigences ; collecte (sources identifiées, périmètre complet, définitions communes, chaîne de valeur dans la mesure nécessaire) ; traçabilité (piste du chiffre publié à sa source, corrections tracées, versions figées) ; fiabilité (information pertinente et fidèle, comparable, vérifiable, compréhensible ; indicateurs cohérents dans le temps ; estimations aux hypothèses et limites expliquées) | 0,5 |
| 2 | Application aux données environnementales : eau estimée par une dose fixée en 2026 et non mesurée ; produits comptés par les achats, stocks ignorés ; carburant ressaisi, trois mois estimés dans deux agences ; formules modifiées dans cinq tableurs sur seize ; quatrième objectif du plan impossible à piloter | 0,5 |
| 3 | Application aux données sociales : accidents du travail (410 ou 440 selon l'extraction, chiffre le plus favorable publié sans explication) ; heures de formation prévues et non suivies dans trois agences ; temps partiel calculé de deux façons (dix et six agences) ; données agrégées, sans donnée de santé | 0,5 |
| 4 | Application à la demande du grand client : CLAIRVESSE dans sa chaîne de valeur ; données par site et par trimestre impossibles à fournir quand tout est suivi par agence ; méthode à expliquer et cohérente avec les chiffres publiés par le groupe ; données limitées aux sites du client | 0,5 |
| 5 | Trois mesures relevant du SI, chacune rattachée à un constat (collecte automatisée à la source et rattachée aux sites dans une base unique ; piste d'audit et contrôles automatiques ; fiche de définition et de méthode de chaque indicateur, restitution par site au client) | 0,5 |
| 6 | Rôle de la DSI précisé : architecte de la chaîne de collecte, garante de la qualité, de la sécurité et de la traçabilité des données ; responsabilité du contenu et des méthodes laissée à la RSE et aux propriétaires des données sources (paie, achats) ; DSI associée à la RSE dès maintenant | 0,5 |

**Réponse attendue**

*Les exigences* (item 1). Le groupe **publie volontairement** un état de durabilité **conforme aux ESRS** (fait donné, aucun assujettissement à déterminer) : se dire conforme, c'est en respecter les exigences. Les **ESRS** sont des **normes de publication** : normes transversales et normes thématiques environnementales (notamment le climat pour le carburant, l'eau, la pollution pour les produits chimiques), sociales (le personnel de l'entreprise pour les accidents du travail, la formation et le temps partiel) et de gouvernance ; l'état repose sur la **double matérialité** et couvre la **chaîne de valeur** dans la mesure nécessaire (annexe 3.6 ; fiche commune § 1, § 2 et § 5 ; `ue4/fiches/F12` § 7). Pour le SI, trois exigences en découlent :
- **collecte** : chaque donnée a une **source identifiée**, une **définition commune** à toutes les entités et une **méthode stable** ; le périmètre est **complet** (seize agences, douze mois) ;
- **traçabilité** : on peut **remonter de chaque chiffre publié à ses sources** (achats, relevés, extractions de la paie) et savoir **qui a corrigé quoi et pourquoi** : c'est la piste d'audit des données de durabilité (F10 § 3.2) ;
- **fiabilité** : l'information est **pertinente** et **fidèle** (complète, neutre, précise), **comparable** (même définition partout et d'une année à l'autre), **vérifiable** et **compréhensible** ; une **estimation** est admise si ses principales hypothèses et ses limites sont expliquées (`ue4/fiches/F12` § 14, § 17 et § 19).

*Les données environnementales* (item 2).
- **Eau** : elle n'est pas mesurée, mais **estimée** à partir des achats de produits et d'une dose d'eau par litre fixée en 2026 ; l'estimation est admissible si elle est expliquée, mais elle ne suit pas l'usage réel : une baisse de l'eau consommée sur les sites ne se verrait pas, alors que réduire l'usage de l'eau est un objectif du plan « CLAIRVESSE 2032 » ;
- **produits chimiques** : les **achats** ne sont pas la **consommation** (stocks des agences ignorés) : chiffre inexact et non comparable d'une année à l'autre ;
- **carburant des 900 véhicules** : relevés reçus par courriel puis **ressaisis** ; deux agences ont **oublié trois mois**, remplacés par une estimation non documentée : périmètre incomplet ;
- **tableurs** : formules modifiées ou remplacées par des valeurs dans **cinq tableurs sur seize**, aucune piste du chiffre à sa source : aucun chiffre n'est vérifiable.

*Les données sociales* (item 3).
- **Accidents du travail** : **410** selon l'extraction de janvier, **440** selon celle de mars, soit un écart de 30 ; le chiffre le plus favorable a été publié **sans explication** : l'information n'est ni neutre ni vérifiable ; il faut une **date d'arrêté** de l'extraction et une règle écrite pour les accidents déclarés tardivement ;
- **heures de formation** : trois agences comptent les heures **prévues** et non les heures **suivies** : définition hétérogène, chiffre surévalué ;
- **temps partiel** : **72 %** publiés, mais calculés **au 31 décembre** dans dix agences et **en moyenne annuelle** dans six : le chiffre mélange deux définitions et n'est pas comparable ;
- ces données restent **agrégées** : aucune donnée de santé individuelle n'a à figurer dans l'état ni dans la chaîne de collecte.

*La demande du grand client* (item 4). Le gestionnaire d'immeubles inclut CLAIRVESSE dans sa **chaîne de valeur** : il lui faut des données **par site** (120 sites) et **par trimestre**, avec leur **méthode**. Le groupe ne peut pas répondre, puisque l'eau et les produits ne sont connus que **par agence** : il faut rattacher les consommations aux sites (produits livrés ou dosés sur chaque site). La réponse doit être **cohérente** avec les chiffres publiés par le groupe (mêmes définitions, même méthode d'estimation, expliquée), limitée aux **sites de ce client** et transmise par un canal sécurisé ; une estimation est acceptable si ses hypothèses sont données. Y répondre fiabilise aussi le pilotage de l'objectif de réduction de l'eau et des produits.

*Trois mesures relevant du SI* (item 5).

| Mesure | Contenu | Constats traités |
|---|---|---|
| **M1 – Une collecte automatisée, à la source et par site** | une **base unique des données de durabilité** remplace les seize tableurs ; elle est alimentée automatiquement par le progiciel de gestion intégré (achats et livraisons de produits **rattachées au site**), par l'import des relevés des cartes de carburant et par une **extraction de la paie unique, arrêtée à une date fixe** | ressaisies, tableurs envoyés par courriel, mois oubliés, consommations connues par agence seulement, écart entre deux extractions |
| **M2 – Une piste d'audit et des contrôles automatiques** | chaque chiffre publié est relié à ses sources (fichier, extraction, date, version) ; **journal** des corrections (qui, quand, pourquoi) ; calculs verrouillés ; extractions figées et conservées ; **contrôles** de complétude (seize agences, douze mois), de cohérence (carburant par véhicule, eau par litre de produit) et d'écart entre deux extractions, expliqué avant publication | formules modifiées à la main, chiffres impossibles à rapprocher de leurs sources, 410 ou 440 accidents |
| **M3 – Une fiche de définition et de méthode par indicateur** | pour chaque indicateur : définition (heures suivies ; temps partiel au 31 décembre), périmètre, source, méthode d'estimation et ses limites, propriétaire, fréquence ; restitution **par site** au client, dans le portail des clients, limitée à ses sites et accompagnée de la méthode | définitions hétérogènes (formation, temps partiel), estimation de l'eau non expliquée, demande du client |

*Le rôle de la DSI* (item 6). La DSI devient **architecte de la chaîne de collecte**, des sources à la restitution, et **garante de la qualité, de la sécurité et de la traçabilité** des données (F14 § 2) ; la **RSE** reste **propriétaire des indicateurs et des méthodes**, et les services de la **paie** et des **achats** répondent de leurs données sources. La DSI est associée **dès maintenant**, alors qu'elle n'a jamais été consultée et que les tableurs sont sur le poste du responsable de la RSE ; un calendrier de collecte trimestriel, compatible avec la demande du client et la publication annuelle, est fixé avec elle. Les deux personnes de la RSE qui consacrent huit semaines par an à recopier des tableurs pourront se consacrer à l'analyse.

**Réponses tolérées**
- Mention des informations supplémentaires qu'un groupe peut fournir à la demande d'un utilisateur précis, signalées comme telles, en principe.
- Autres mesures pertinentes rattachées à un constat : contrôle des données de durabilité par une personne indépendante de leur production ; formation des correspondants des agences ; outil de reporting choisi avec la DSI et alimenté par la base unique.
- Vocabulaire des ESRS de 2023 (« double importance », « déclaration relative à la durabilité ») accepté.

**Erreurs fréquentes**
- *CSRD réduite à un rapport annuel*, ou rôle de la DSI confondu avec celui d'un vérificateur (`ET-17` CSRD réduite à un rapport annuel).
- *Détermination de l'assujettissement*, codes d'exigences ou points de données des ESRS, calcul d'émissions — non attendus (`JUR-T07` répondre à la seule question posée) ; statut réglementaire affirmé sans renvoi à l'annexe datée (`ET-41` statut réglementaire affirmé sans date).
- *Mesures limitées à l'achat d'un outil de reporting*, sans collecte à la source, piste d'audit ni définitions (`JUR-T01` contextualiser chaque notion) ; Green IT ou empreinte du SI traités à la place des données de l'état de durabilité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | cadre de l'état de durabilité ; publication volontaire donnée par l'énoncé, aucun assujettissement à déterminer | `csrd`, `csrd_omnibus` ; fiche commune § 3 et § 5 | en vigueur ; directive (UE) 2026/470 non transposée en France |
| ESRS révisées | normes transversales et thématiques ; double matérialité ; chaîne de valeur ; représentation fidèle, comparabilité, vérifiabilité ; estimations expliquées ; cohérence dans le temps | `esrs_2026` ; fiche commune § 2 ; `ue4/fiches/F12` § 7, § 14, § 17 et § 19 | applicable aux exercices ouverts à compter du 01/01/2027 |
| Rôle de la DSI dans les données de durabilité | architecte de la collecte, garante de la qualité et de la traçabilité | F14 § 2 | notion de cours |
| Piste d'audit | remonter du chiffre publié à la source, corrections tracées | F10 § 3.2 | notion de cours |
