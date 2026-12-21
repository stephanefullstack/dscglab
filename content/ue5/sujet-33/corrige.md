# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 33

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner et gouverner le système d'information de la banque | 14 | 1.1 à 1.6 | `exercices/ex97_alignement_maturite_poste_conseiller_groupement_qualite_connaissances` |
| 2 – Organiser et analyser les données des clients et piloter la performance du système d'information | 12 | 2.1 à 2.4 | `exercices/ex98_dossier_credit_departs_clients_patrimoine_donnees_canal_numerique` |
| 3 – Auditer, sécuriser et rendre durable le système d'information | 14 | 3.1 à 3.5 | `exercices/ex99_audit_relation_distance_cryptoactifs_referentiels_continuite_sobriete` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER ET GOUVERNER LE SYSTÈME D'INFORMATION DE LA BANQUE (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 L'alignement stratégique du système d'information | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) | 3,5 |
| 1.2 La maturité de la gouvernance du système d'information | `1.2.d` Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) | 3 |
| 1.3 Le poste de travail des conseillers | `1.3.a` Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes | 2,5 |
| 1.4 La gouvernance de la relation avec NOVELLAN | `1.4.e` Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) | 1,5 |
| 1.5 Le contrôle du plan qualité du projet « Devenir client en ligne » | `1.5.f` Mise en œuvre et contrôle du plan qualité | 1,5 |
| 1.6 La gestion des connaissances des conseillers | `1.6.a` Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle | 2 |
| **Dossier 1 – Aligner et gouverner le système d'information de la banque** |  | **14** |

Répartition indicative : connaissances (alignement stratégique et SAM, démarche de maturité, urbanisation, gestion des connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1 et la part de définition des items 1.3 a-1 et 1.6 a-1) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit bancaire, aucun droit des sociétés ni des coopératives n'est attendu : la qualité de banque coopérative, les sociétaires, le conseil d'administration, le groupement d'intérêt économique et sa convention de services sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Aucune analyse stratégique générale de la banque, aucun chiffrage, aucune règle comptable ni prudentielle et aucune procédure de choix d'un prestataire ne sont demandés.

---

### 1.1 – L'alignement stratégique du système d'information (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (extraits du plan, note du directeur général, témoignages), 1.1 (NOVELLAN, système d'information, plan « Proches et engagés 2032 ») et 1.8 (alignement stratégique et modèle SAM).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (cohérence permanente et réciproque, pas seulement technique) ; SAM présenté : deux axes, quatre domaines, quatre perspectives d'alignement avec le chemin de chacune (1 pt si axes, domaines et perspectives sont présentés ; 0,5 si les perspectives manquent) | 1 |
| a-2 | Perspective suivie de fait caractérisée et étayée par l'annexe 1.2 : niveau de service, à partir d'une stratégie des technologies de l'information arrêtée au conseil de NOVELLAN, l'organisation de la banque s'adaptant aux outils communs | 0,5 |
| a-3 | Perspective appelée par « Proches et engagés 2032 » caractérisée et justifiée : transformation technologique (exécution de la stratégie acceptée si elle est argumentée) | 0,5 |
| a-4 | Trois conséquences sur les choix du système d'information, chacune appuyée sur un fait des annexes | 0,5 |
| a-5 | Trois leviers pour rétablir l'alignement, précis et applicables au cas (1 pt pour trois leviers, 0,5 pour deux) | 1 |

**Réponse attendue**

*Le modèle d'alignement stratégique (SAM) et ses perspectives* (1 pt)

L'**alignement stratégique** est la mise en cohérence, permanente et réciproque, de la stratégie de l'organisation et de celle de son système d'information : il se refait à chaque changement de stratégie et il est organisationnel autant que technique (annexe 1.8 ; F01 § 1). Le **modèle SAM** de Henderson et Venkatraman (1993) le lit selon **deux axes** : l'**ajustement stratégique**, entre les choix tournés vers l'extérieur (positionnement sur le marché, offre) et l'organisation interne qui les met en œuvre ; l'**intégration fonctionnelle**, entre le domaine du métier et celui des technologies de l'information. Leur croisement donne **quatre domaines** : la stratégie de l'entreprise, la stratégie des technologies de l'information, l'organisation et les processus métier, l'infrastructure et les processus du système d'information.

Les manuels en tirent **quatre perspectives d'alignement**, chacune enchaînant trois domaines (intitulés usuels, F01 § 1) :
- **exécution de la stratégie** : la stratégie de l'entreprise façonne l'organisation, qui détermine l'infrastructure du système d'information ; le système d'information suit ;
- **transformation technologique** : la stratégie de l'entreprise inspire une stratégie des technologies de l'information, qui détermine l'infrastructure du système d'information ;
- **potentiel concurrentiel** : la stratégie des technologies de l'information ouvre une stratégie d'entreprise nouvelle, que l'organisation met en œuvre ;
- **niveau de service** : la stratégie des technologies de l'information détermine l'infrastructure du système d'information, à laquelle l'organisation s'ajuste ; la fonction informatique se comporte en fournisseur de services.

*La perspective suivie de fait : un niveau de service dont la stratégie est fixée hors de la banque* (0,5 pt)

Le chemin réel part de la **stratégie des technologies de l'information de NOVELLAN** : la feuille de route est votée chaque année par le conseil du groupement, où ESCAVELLE n'a qu'une voix sur cinq ; elle détermine une **infrastructure et des processus du système d'information communs** (application mobile et poste de travail identiques pour les cinq banques, « seuls le logo et les couleurs changent ») ; l'**organisation de la banque s'y ajuste** : l'option « agence en ligne » est activée « puisqu'elle était développée », sans débat, et les directeurs d'agence « s'adaptent aux écrans ». C'est la perspective du **niveau de service**, avec une particularité qui la rend déséquilibrée : son point de départ est une stratégie arrêtée **hors de la banque**, à la majorité, et la stratégie d'ESCAVELLE n'entre dans aucun maillon du chemin. La DSI, absorbée à 80 % par l'exploitation, n'a ni stratégie du système d'information écrite ni personne pour traduire la stratégie de la banque en demandes au groupement.

*La perspective appelée par « Proches et engagés 2032 » : la transformation technologique* (0,5 pt)

Le plan part de la **stratégie de l'entreprise** (rester la banque de proximité : prendre rendez-vous avec **son** conseiller, voir toute la relation du client en agence, des parcours numériques complets) et demande de « reprendre la maîtrise » du système d'information (objectif 3). Il appelle donc une **stratégie des technologies de l'information propre à ESCAVELLE**, déduite de cette stratégie d'entreprise, qui décide de ce qui reste mutualisé dans NOVELLAN et de ce que la banque construit ou exige pour se distinguer, puis qui oriente l'**infrastructure et les processus du système d'information** (couche d'API, fonctions de rendez-vous et de vue du client) : c'est la perspective de la **transformation technologique**. La mutualisation n'est pas remise en cause (« sans renoncer à ce que la mutualisation nous apporte ») : elle devient un moyen choisi, et non plus le point de départ.

*Trois conséquences sur les choix du système d'information* (0,5 pt)

1. **Un système d'information qui ne sert pas la différence de la banque** : les fonctions de la proximité sont repoussées (3 évolutions inscrites sur 12 demandées, soit une sur quatre ; prise de rendez-vous avec son conseiller repoussée trois années de suite ; vision complète du client jugée « non prioritaire » par des banques qui ferment des agences) ; l'application est celle des quatre autres banques : « qu'est-ce qui nous distingue ? » (la présidente).
2. **Une organisation qui se plie aux outils** : l'option « agence en ligne » oriente le client vers le premier conseiller disponible, à l'opposé de la relation avec « son » conseiller ; chaque changement du poste modifie la façon de recevoir les clients. Les processus de la relation client sont dictés par l'outil commun au lieu d'être conçus à partir de la stratégie.
3. **Des choix faits au cas par cas, sans cap** : faute de stratégie du système d'information propre, les demandes sont défendues « une par une » au conseil de NOVELLAN ; la DSI, occupée par l'exploitation de ses outils propres et le contrôle des factures, ne pèse ni sur la feuille de route commune ni sur l'architecture de la banque, où les outils et les tableurs s'empilent en marge du socle (onze applications pour un rendez-vous, annexe 1.4).

*Trois leviers pour rétablir l'alignement* (1 pt)

| Levier | Contenu | Domaine du SAM et objectif servis |
|---|---|---|
| **1. Formuler une stratégie du système d'information d'ESCAVELLE** | le comité de direction, sur votre proposition, traduit « Proches et engagés 2032 » en orientations du système d'information : ce qui reste mutualisé (tenue des comptes, paiements, application mobile de base), ce qui fait la différence de la banque (relation avec son conseiller, rendez-vous, vue complète du client, parcours complets), ce qu'il faut obtenir de NOVELLAN ; validée par le conseil d'administration et révisée chaque année | stratégie des technologies de l'information ; objectifs 1 et 3 |
| **2. Peser dans la gouvernance de NOVELLAN** | la banque est représentée au conseil du groupement par la direction générale ou par vous, avec un mandat issu de cette stratégie ; ses demandes sont regroupées et justifiées par leur valeur pour les clients ; elle recherche l'appui des autres membres qui gardent un réseau d'agences et propose que les fonctions non retenues par la majorité deviennent des options activables par chaque banque | lien entre la stratégie de l'entreprise et la stratégie des technologies de l'information ; objectif 3 |
| **3. Construire une couche propre au-dessus du socle commun** | comme le suggère le directeur de NOVELLAN, la banque développe sa différence « au-dessus du socle » : couche d'API, prise de rendez-vous avec son conseiller, vue complète du client (question 1.3) ; elle revoit l'option « agence en ligne » pour orienter d'abord le client vers son conseiller ; la DSI est repositionnée vers l'architecture et le pilotage du groupement, en allégeant l'exploitation de ses outils propres | infrastructure et processus du système d'information, organisation ; objectif 1 |

Ces leviers rétablissent le chemin de la transformation technologique : la stratégie de la banque fixe la stratégie de son système d'information, qui oriente ce qu'elle demande au groupement et ce qu'elle construit elle-même. Ils répondent à la demande du directeur général : « que le système d'information serve notre stratégie, et non l'inverse ».

**Réponses tolérées**
- Perspective visée : **exécution de la stratégie** (la stratégie de proximité façonne d'abord les processus de la relation client, rendez-vous et rattachement à un conseiller, que le système d'information sert ensuite), ou combinaison des deux perspectives, si le choix est justifié par le plan.
- Perspective de fait qualifiée de « potentiel concurrentiel subi » (la technologie de NOVELLAN impose l'option « agence en ligne » à l'organisation), si l'analyse montre que la stratégie de la banque n'est pas le point de départ ; la réponse attendue reste le niveau de service.
- Leviers formulés autrement (comité stratégique du système d'information propre à la banque, nouvelle fonction chargée de la relation avec NOVELLAN, refonte de la DSI vers l'architecture), s'ils sont reliés à un domaine du SAM et à un constat.
- Mention de la chaîne de valeur ou de l'IT Balanced Scorecard en appui, si le SAM reste la grille principale.

**Erreurs fréquentes**
- *Alignement réduit à une adéquation technique* : « il faut changer de poste de travail » ou « quitter NOVELLAN pour un autre logiciel » sans analyse des domaines ni de l'organisation (ET-06 ; `JUR-G02`).
- *Modèle cité sans être appliqué*, ou perspectives récitées sans chemin ni faits de l'annexe 1.2 (`JUR-G03` ; `JUR-T01`).
- *Perspectives inventées ou mal attribuées* (SAM attribué à Porter, daté de 1999) (F01 § 8).
- *Analyse stratégique générale de la banque, analyse juridique du groupement d'intérêt économique ou recommandation de sortie du groupement sans analyse* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle SAM (Henderson et Venkatraman, 1993) | deux axes, quatre domaines ; perspectives d'alignement (intitulés usuels des manuels [S]) | `henderson_venkatraman_1993` ; F01 § 1 | publié [V] (référence) |
| Alignement stratégique | cohérence permanente, réciproque, organisationnelle | F01 § 1 ; ET-06 | notion de cours |

---

### 1.2 – La maturité de la gouvernance du système d'information (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.d` « Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) ». Limite de la sous-partie : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (grille d'évaluation, constats de l'auditrice interne, souhait du conseil d'administration), 1.2 (DSI absorbée par l'exploitation), 1.5 (niveaux de service non analysés) et 1.8 (maturité et capacité, CMMI V3.0 et COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Démarche d'évaluation de la maturité présentée (échelle de niveaux différenciés, positionnement fondé sur des preuves, cible, plan de progression) ; CMMI (cinq niveaux de maturité) et COBIT 2019 (capacité de 0 à 5) présentés comme des référentiels, non comme des normes certifiantes | 0,5 |
| a-2 | Les quatre domaines situés sur la grille et justifiés par les constats : arbitrage niveau 1, pilotage de NOVELLAN niveau 2, risques numériques niveau 1, conduite des projets niveau 2 (1 pt pour quatre domaines justifiés ; 0,5 pour deux ou trois) | 1 |
| a-3 | Deux priorités pour atteindre le niveau 3 en 2030, justifiées par l'écart et l'enjeu, avec leurs actions (processus écrit, rôles, application systématique) | 1 |
| a-4 | Un indicateur de suivi de la progression complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*La démarche d'évaluation de la maturité* (0,5 pt)

Évaluer la maturité, c'est situer chaque domaine sur une **échelle de niveaux différenciés**, à partir de **preuves** (procédures, comptes rendus, indicateurs), puis fixer une **cible** et un **plan de progression** ; un domaine est placé au niveau dont il remplit **toutes** les conditions (annexe 1.3 ; F01 § 5). Le **CMMI** (CMMI Institute, filiale de l'ISACA ; V3.0) décrit **cinq niveaux de maturité** : initial, géré, défini, quantitativement géré, optimisé. **COBIT 2019**, référentiel de gouvernance et de management du système d'information de l'ISACA, évalue la **capacité** de chacun de ses processus de **0 à 5**, sur une échelle inspirée du CMMI (annexe 1.8 ; F02 § 3). Ce sont des **référentiels** de bonnes pratiques, qu'on adapte : ni des normes, ni des solutions, et l'évaluation ne vaut pas certification de la banque (F02 § 1). La grille de l'annexe 1.3 en reprend les cinq niveaux.

*Le positionnement des quatre domaines* (1 pt)

| Domaine | Constats (annexe 1.3) | Niveau | Justification |
|---|---|---|---|
| **Arbitrage et priorisation des demandes** | environ 300 demandes par an classées au fil de l'eau par la DSI, selon l'urgence perçue ; aucun critère écrit ; aucune n'est examinée par le comité de direction | **1 – Initial** | décision au cas par cas, qui dépend des personnes ; des choix d'entreprise sont tranchés par la seule DSI |
| **Pilotage de NOVELLAN** | factures contrôlées chaque mois, ligne à ligne ; aucun objectif de service propre ; niveaux de service reçus mais jamais analysés | **2 – Géré** | une activité planifiée et suivie existe, mais elle porte sur les coûts, sans règle ni objectif sur le service rendu à la banque ; le niveau 3 suppose un processus écrit couvrant la qualité du service, avec des rôles |
| **Gestion des risques numériques** | registre de 40 risques établi en 2023 par une mission de conseil, jamais revu, sans propriétaire | **1 – Initial** | un livrable ponctuel n'est pas un processus : rien n'est suivi ni mis à jour, personne n'en répond |
| **Conduite des projets** | méthode écrite adoptée en 2025, appliquée sur deux projets sur cinq en 2027 et 2028 | **2 – Géré** | la règle existe mais n'est pas appliquée de façon systématique : il manque la condition du niveau 3 |

**Synthèse** : aucun domaine n'atteint le niveau 3 visé pour 2030 ; deux domaines en sont à deux niveaux (arbitrage, risques numériques), deux à un niveau (pilotage de NOVELLAN, conduite des projets). Le constat rejoint celui de l'annexe 1.2 : une DSI absorbée par l'exploitation, sans processus de gouvernance.

*Deux priorités pour atteindre le niveau 3 en 2030* (1 pt)

1. **Arbitrage et priorisation des demandes (du niveau 1 au niveau 3)** : c'est le plus grand écart et la condition de l'alignement (question 1.1) : tant que la banque ne sait pas classer ses propres demandes, elle ne peut ni les défendre au conseil de NOVELLAN ni décider de ce qu'elle construit seule. Actions : un point d'entrée unique et une fiche de demande (besoin, bénéfice, objectif de « Proches et engagés 2032 » servi, urgence) ; des critères écrits et publiés ; un comité d'arbitrage mensuel réunissant les directions métiers, la DSI et vous, qui décide et publie ses décisions ; le comité de direction tranche les demandes importantes et fixe les demandes portées au groupement. Le processus est appliqué à toutes les demandes dès 2029.
2. **Gestion des risques numériques (du niveau 1 au niveau 3)** : écart de deux niveaux, sur un enjeu central pour une banque dont le système d'information est en grande partie fourni par un tiers. Actions : un processus écrit d'identification, de cotation, de traitement et de suivi des risques numériques ; un propriétaire désigné pour chaque risque ; une revue au moins annuelle du registre et à chaque nouveau projet, présentée au comité de direction ; les risques liés à NOVELLAN y figurent. Le registre de 2023 sert de point de départ.

La conduite des projets (méthode à appliquer à tous les projets) et le pilotage de NOVELLAN (question 1.4) progressent ensuite, l'écart étant d'un seul niveau.

*Un indicateur de suivi de la progression* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des domaines de la gouvernance du système d'information évalués au niveau « défini » ou au-delà** | domaines situés au niveau 3 ou plus sur la grille / 4 domaines évalués × 100 | évaluation sur la grille de l'annexe 1.3 par l'auditrice interne, à partir des preuves d'application (comptes rendus, registre, dossiers de projet) | annuelle, présentée au conseil d'administration ; point d'étape semestriel au comité de direction | 50 % fin 2029, 100 % en 2030 (0 % en 2028) | apprentissage |

**Réponses tolérées**
- Pilotage de NOVELLAN situé au niveau 1 si la réponse montre que le service rendu n'est piloté d'aucune façon ; conduite des projets située « entre 2 et 3 » si la condition manquante du niveau 3 est nommée.
- Conduite des projets retenue comme priorité (écart d'un niveau, progrès rapide en imposant la méthode existante à tous les projets), ou pilotage de NOVELLAN, si le choix est justifié par l'enjeu et relié aux annexes.
- Autre indicateur complet : part des demandes arbitrées selon les critères écrits ; part des risques du registre ayant un propriétaire et revus dans l'année ; part des projets conduits selon la méthode ; axe processus accepté.
- Mention de MAGNum 2026 (CIGREF, IFACI, ISACA France) comme autre grille de maturité, en principe.

**Erreurs fréquentes**
- *CMMI ou COBIT 2019 présentés comme des normes ou comme des certifications de la banque* ; version antérieure de COBIT citée comme en vigueur (ET-01 ; `JUR-S06` ; F01 § 8).
- *Positionnement sans justification par les constats*, ou domaine placé au niveau 3 parce qu'une méthode est écrite alors qu'elle n'est appliquée qu'à deux projets sur cinq (`JUR-T03`).
- *Priorités non justifiées par l'écart ou l'enjeu*, ou liste d'actions génériques (`JUR-T01`).
- *Détail des 40 objectifs de COBIT, démarche de certification, cadre réglementaire de la gestion des risques* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CMMI V3.0 (CMMI Institute, ISACA) | cinq niveaux de maturité | `cmmi_v3` ; F01 § 5 | en vigueur [S] |
| COBIT 2019 (ISACA) | capacité des processus de 0 à 5 ; gouvernance distincte du management | `cobit_2019` ; F02 § 2 et § 3 | en vigueur [V] |
| Norme, référentiel, solution | distinction exigée par le jury | F02 § 1 ; ET-01 | notion de cours |

---

### 1.3 – Le poste de travail des conseillers (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.a` « Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes (blockchain, IA, registres distribués,…) ». Limites : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. » « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (applications du poste, note de la directrice des systèmes d'information, réserves des conseillers), 1.1 (système d'information), 1.2 (plan : rendez-vous et vue complète du client ; « au-dessus du socle commun ») et 1.8 (urbanisation, API, IA générative et AI Act, données personnelles).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Urbanisation définie (zones, quartiers, îlots, échanges maîtrisés, une fonction une fois, un propriétaire par donnée de référence ; démarche stratégique) et architecture actuelle évaluée : applications regroupées par zones, défauts au regard des règles (fonctions en double, référentiel du client éclaté, zone d'échange absente et ressaisies, absence de vue d'ensemble) (1 pt si la définition et au moins trois défauts appuyés sur l'annexe ; 0,5 sinon) | 1 |
| a-2 | Architecture cible proposée et justifiée : poste unifié comme point d'entrée, référentiel unique du client, couche d'API comme zone d'échange reliant les outils propres au socle, assistant d'IA générative placé dans la zone de la relation client et alimenté par le référentiel ; complémentarité des deux propositions et étapes | 1 |
| a-3 | Effets sur le métier de conseiller appréciés : gains (temps rendu au conseil, préparation), risques (erreur plausible de l'IA générative, dépendance, standardisation), conditions (validation par le conseiller, formation, transparence, données personnelles protégées), en réponse aux réserves exprimées | 0,5 |

**Réponse attendue**

*L'urbanisation et l'architecture actuelle* (1 pt)

**Urbaniser** le système d'information, c'est l'organiser, comme une ville, en **zones**, **quartiers** et **îlots** faiblement dépendants, reliés par des **échanges maîtrisés**, pour qu'il évolue avec la stratégie sans tout reconstruire ; ses règles : une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire, les échanges passent par une zone d'échange plutôt que par des liens improvisés ou des ressaisies (annexe 1.8 ; F03 § 1). C'est une démarche stratégique, et non un inventaire : elle part ici de l'objectif de proximité.

Les onze applications du poste, regroupées par zones :

| Zone | Applications actuelles | Constat |
|---|---|---|
| **Relation client** | poste NOVELLAN, messagerie et agenda, tableurs d'agence des rendez-vous et des relances, outil de signature électronique | trois points d'entrée pour un même client ; agenda tenu deux fois |
| **Opérations métier** | socle bancaire par le poste, outil d'instruction des crédits immobiliers (2012), simulateur d'épargne, sites des deux partenaires d'assurance | chaque outil redemande l'identité et la situation du client |
| **Référentiels** | client : trois fichiers de contacts qui ne concordent pas ; procédures et produits : intranet | aucun référentiel du client unique, aucun propriétaire |
| **Support** | gestion électronique des documents | recherche à la main, par le nom |
| **Échanges** | aucune : le conseiller fait le lien en ressaisissant ; les API de NOVELLAN existent mais sont fermées aux outils de la banque | zone vide |

Les défauts au regard des règles d'urbanisme :
- **des fonctions en double** : trois fichiers de contacts, deux agendas, un suivi commercial en tableur à côté du poste ;
- **un référentiel du client éclaté**, sans propriétaire : aucune application ne donne de vue d'ensemble du client, alors que le plan veut que le conseiller voie « toute la relation du client » ;
- **une zone d'échange absente** : le conseiller est l'interface ; un même client est saisi jusqu'à quatre fois ; 20 des 60 minutes d'un rendez-vous partent en recherches et ressaisies, soit un tiers du temps, au détriment du conseil ;
- **une frontière non organisée entre le socle mutualisé et les outils propres** : les outils de la banque (crédits, documents, tableurs) se sont empilés en marge du poste, sans interface : c'est l'une des conséquences de la perspective subie analysée à la question 1.1.

*L'architecture cible* (1 pt)

Les deux propositions de l'annexe 1.4 sont **complémentaires** : le poste unifié de NOVELLAN, seul, laisserait les outils propres de la banque hors du poste et garderait les ressaisies ; la couche d'API, seule, supprimerait des ressaisies sans simplifier l'écran du conseiller. La cible les combine :

| Zone | Cible | Justification |
|---|---|---|
| **Relation client** | le **poste unifié** est le point d'entrée unique du conseiller ; il intègre, par la couche d'API, les fonctions propres à la banque : prise de rendez-vous avec son conseiller, vue complète du client, accès aux documents et aux fiches de procédures ; l'**assistant d'IA générative** y prépare le rendez-vous et propose un compte rendu | une fonction, un endroit ; objectif 1 du plan |
| **Référentiels** | un **référentiel unique du client**, hébergé dans le socle de NOVELLAN, dont le propriétaire est une direction métier d'ESCAVELLE (par exemple la direction du marché des particuliers) ; les fichiers de contacts des agences et des messageries disparaissent | une donnée de référence, un propriétaire ; vue d'ensemble du client |
| **Échanges** | une **couche d'API** propre à la banque, qui consomme les API du socle (à obtenir de NOVELLAN, questions 1.1 et 1.4) et les met à disposition de l'outil d'instruction des crédits, de la gestion électronique des documents, du simulateur et du pré-remplissage des devis des partenaires | échanges maîtrisés au lieu des ressaisies ; différence construite « au-dessus du socle commun » |
| **Opérations métier** | le socle bancaire et l'outil d'instruction des crédits, relié par la couche d'API ; les tableurs d'agence sont retirés au fur et à mesure | îlots remplaçables sans toucher aux autres |

**L'assistant d'IA générative** est un service de la zone de la relation client : il **lit** les données du client par le référentiel et la couche d'API, il **produit** une préparation et un projet de compte rendu, il **ne décide rien** ; le conseiller valide le compte rendu avant son enregistrement ; les échanges avec l'assistant sont tracés. Exploité dans les centres de données de NOVELLAN, il garde les données du client dans le groupement, mais accroît la dépendance envers NOVELLAN et l'éditeur du modèle. Les données personnelles des clients qu'il traite sont protégées par le RGPD, en principe.

**Les étapes** : en 2029, couche d'API et référentiel du client, retrait des fichiers de contacts en double, prise de rendez-vous ; en 2030, poste unifié et assistant, d'abord dans quelques agences pilotes avec des conseillers volontaires, puis dans tout le réseau.

*Les effets sur le métier de conseiller* (0,5 pt)

- **Gains** : une part importante des 20 minutes de manipulations par rendez-vous est rendue au conseil ; le rendez-vous est mieux préparé ; le compte rendu assure la continuité de la relation quand un autre conseiller reçoit le client. Le conseiller passe de la saisie à l'écoute et au conseil, ce que demande Mme DALMORET (« du temps pour mes clients »).
- **Risques** : l'IA générative produit des contenus **plausibles mais non garantis exacts** : un résumé ou une proposition de produit peut être faux ; dépendance à l'outil et perte de savoir-faire ; propositions standardisées, identiques dans les cinq banques, alors que la proximité est la différence d'ESCAVELLE.
- **Conditions** : le conseiller reste maître de la relation et **responsable** de ce qu'il valide (réponse à « qui en répond devant le client ? ») ; validation humaine systématique du compte rendu et des propositions ; **formation** des conseillers, l'AI Act imposant depuis le 2 février 2025 un niveau suffisant de maîtrise de l'IA au personnel des organisations qui l'utilisent ; **transparence** : les conseillers savent que la préparation et le compte rendu sont produits par une IA, dont le contenu doit être vérifié ; les clients sont informés de l'usage de leurs données, protégées par le RGPD, en principe ; conseillers associés aux essais. La machine ne « connaîtra » pas mieux le client : elle résume des données ; la connaissance de la personne reste celle du conseiller.

**Réponses tolérées**
- Autre découpage en zones (par exemple « gestion des connaissances » pour l'intranet), s'il couvre les onze applications et sert l'analyse.
- Schéma d'architecture cible en blocs à la place du tableau, s'il est lisible, légendé et commenté.
- Priorité donnée à la couche d'API avant le poste unifié (ou l'inverse), si la complémentarité est montrée.
- Mention d'un comité ou d'un référent de l'IA, d'une charte d'usage, ou d'ISO/IEC 42001:2023 en principe, si la gouvernance reste organisationnelle.

**Erreurs fréquentes**
- *Urbanisation réduite à un inventaire des applications* ou à une cartographie, sans règles ni cible (ET-20 ; `JUR-G07`).
- *IA générative confondue avec l'apprentissage automatique*, ou présentée comme infaillible ; opportunités sans risques (ET-09 ; ET-19).
- *IA décrite comme un outil technique* (fonctionnement du modèle) sans effets sur le métier (limite du programme ; `JUR-T09`).
- *Schéma réseau, détail technique des échanges, analyse juridique de l'AI Act ou classement du système par niveau de risque* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Urbanisation et architecture cible | zones, quartiers, îlots ; règles d'urbanisme ; méthode de la cible | F03 § 1 et § 6 ; ET-20 | notion de cours |
| API et zone d'échange | interfaces publiées, échanges maîtrisés | F03 § 3 | notion de cours |
| IA générative | typologie, effets métiers, risques, gouvernance | F13 § 1 à § 4 ; ET-09 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée [V] |
| RGPD | données personnelles des clients, en principe | `rgpd` | en vigueur [V] |

---

### 1.4 – La gouvernance de la relation avec NOVELLAN (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.e` « Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (niveaux de service, compte rendu du comité de suivi), 1.1 (NOVELLAN, dépenses du système d'information), 1.2 (une voix sur cinq) et 1.8 (gouvernance de la relation avec un prestataire).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux constats appuyés sur l'annexe 1.5 : un service qui se dégrade et n'atteint aucune cible ; une relation qui n'est plus gouvernée (comité devenu occasionnel, indicateurs communs seulement, audit jamais exercé, aucune réflexion sur la sortie) | 0,5 |
| a-2 | Trois évolutions de la gouvernance (instances, indicateurs propres à ESCAVELLE, audit ou plan de sortie), précises et tenant compte de la double position de cliente et de membre (1 pt pour trois évolutions dont la double position est traitée ; 0,5 pour deux, ou si la double position est ignorée) | 1 |

**Réponse attendue**

*Deux constats* (0,5 pt)

1. **Un service qui se dégrade, loin de ses cibles** : aucun des quatre indicateurs n'atteint sa cible ; trois se dégradent chaque année (délai de résolution des incidents bloquants de 6 h à 10 h pour une cible de 4 h ; évolutions livrées à la date promise de 70 % à 50 % pour 80 % ; conseillers satisfaits du poste de 60 % à 50 % pour 75 %) ; la disponibilité de la banque en ligne reste sous sa cible de 99,8 %. Une évolution sur deux arrive en retard et un conseiller sur deux est insatisfait de son outil de travail.
2. **Une relation qui n'est plus gouvernée** : le comité de suivi, mensuel jusqu'en 2025, ne s'est réuni qu'une fois en 2028, entre directeurs des systèmes d'information, sans direction métier ; aucun indicateur ne mesure le service rendu à ESCAVELLE seule, et la DSI reçoit le tableau « sans l'analyser » ; le droit d'audit n'a jamais été exercé ; aucune banque n'a étudié sa sortie ni la reprise de ses données. La double position de la banque paralyse le contrôle : « difficile de reprocher au groupement ce que nous avons voté ». Or le client reste responsable de ce qu'il confie à un tiers, même à un groupement qu'il possède (annexe 1.8 ; F04 § 7).

*Trois évolutions de la gouvernance* (1 pt)

| Évolution | Contenu | La double position de la banque |
|---|---|---|
| **1. Des instances à trois niveaux, avec des rôles séparés** | **stratégique** : chaque année, revue du service rendu au conseil de NOVELLAN, préparée par la direction générale et vous ; **pilotage** : comité de suivi rétabli à date fixe, au moins trimestriel, avec la direction du marché des particuliers aux côtés de la DSI ; **opérationnel** : suivi mensuel des incidents et des évolutions par la DSI ; en interne, un responsable de la relation avec NOVELLAN, rattaché à votre direction, analyse le tableau et prépare les comités | le **membre** oriente le groupement au conseil ; le **client** contrôle le service en comité de pilotage ; la personne qui pilote le service n'est pas celle qui vote les orientations, pour que le contrôle ne soit pas neutralisé par les décisions communes |
| **2. Des indicateurs propres à ESCAVELLE** | mesurer, pour la banque seule, le service qu'elle reçoit (voir le tableau ci-dessous), présenté à chaque comité de pilotage et rapproché des demandes de la banque | en tant que membre, ESCAVELLE propose au conseil que NOVELLAN mesure ces indicateurs par banque pour les cinq membres : la demande sert tous les membres et devient acceptable par la majorité |
| **3. Exercer le droit d'audit et préparer un plan de sortie** | un premier audit en 2029 sur la gestion des évolutions et des incidents, prévu par la convention, idéalement mené en commun avec d'autres banques membres ; un plan de sortie (inventaire des données et des traitements, formats de restitution, conditions de reprise, durée de transition), non pour quitter le groupement mais pour en garder la possibilité | l'audit, prévu par la convention que la banque a signée comme membre, n'est pas une marque de défiance ; le plan de sortie rend crédible la voix de la banque et sert l'objectif 3 de « Proches et engagés 2032 » (maîtrise et résilience) |

**Indicateurs propres à ESCAVELLE (exemples)**

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des évolutions demandées par ESCAVELLE livrées à la date promise** | évolutions demandées par ESCAVELLE livrées à la date promise / évolutions demandées par ESCAVELLE dont la date promise est échue × 100 | outil de suivi des évolutions de NOVELLAN, rapproché du registre des demandes de la banque | trimestrielle, au comité de pilotage | au moins 80 % en 2029 | processus |
| **Part des conseillers d'ESCAVELLE satisfaits du poste de travail** | conseillers d'ESCAVELLE satisfaits ou très satisfaits / conseillers d'ESCAVELLE répondants × 100 | enquête annuelle de NOVELLAN, résultats isolés pour la banque | annuelle, au comité de pilotage puis au conseil de NOVELLAN | au moins 75 % en 2030 (cible commune) | client |

**Réponses tolérées**
- Autres indicateurs propres à ESCAVELLE, complets : délai de résolution des incidents bloquants subis par ses agences, temps de réponse du poste dans ses agences. La question ne demandant pas les cinq champs, un indicateur précis et relié à un constat de l'annexe 1.5 suffit pour l'item.
- Pénalités ou bonus mentionnés comme une piste à soumettre au conseil du groupement, si la réponse tient compte du fait que la banque finance elle-même NOVELLAN.
- Audit confié à l'auditrice interne ou à un tiers mandaté, sans analyse juridique de la clause.

**Erreurs fréquentes**
- *Relation avec le groupement traitée comme un contrat ordinaire avec un prestataire extérieur*, sans tenir compte de la position de membre (`JUR-T03` ; F04 § 7).
- *Externalisation présentée comme un transfert de responsabilité* (« c'est à NOVELLAN de gérer ») (F04 § 7).
- *Constats sans chiffres de l'annexe* ou indicateurs génériques (ET-18 ; `JUR-A02`).
- *Analyse juridique de la convention ou du groupement, procédure de choix d'un autre prestataire, sortie immédiate du groupement recommandée* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance de la relation client-prestataire | comités stratégique, de pilotage et opérationnel ; responsable du contrat ; audit ; réversibilité | F04 § 4, § 5 et § 6 | notion de cours |
| Niveaux de service et indicateurs | SLA mesurés, indicateurs à cinq champs | F04 § 3 ; F09 | notion de cours |

---

### 1.5 – Le contrôle du plan qualité du projet « Devenir client en ligne » (1,5 point)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.f` « Mise en œuvre et contrôle du plan qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (projet, extraits du plan qualité, tableau de suivi, note du chef de projet), 1.1 (plan « Proches et engagés 2032 ») et 1.8 (plan qualité d'un projet).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois écarts entre le plan qualité et son application, chacun chiffré à partir du tableau de suivi ou de la note du chef de projet | 0,5 |
| a-2 | Trois mesures de contrôle d'ici la mise en service de mars 2029 (responsable qualité côté banque et comité, indicateurs suivis par la banque et revues rattrapées, exigences d'accessibilité, décision de passage sur critères écrits), chacune reliée à un écart (1 pt pour trois mesures ; 0,5 pour deux) | 1 |

**Réponse attendue**

Un **plan qualité** fixe, pour un projet, les exigences de qualité, les revues, les indicateurs, les critères d'acceptation et les responsabilités ; il ne protège le projet que si son application est contrôlée jusqu'à la mise en service (annexe 1.8 ; F05 § 6).

*Trois écarts entre le plan qualité et son application* (0,5 pt)

| Prévu par le plan qualité (avril 2028) | Constaté au 15 novembre 2028 | Conséquence |
|---|---|---|
| **une revue de qualité à chaque jalon et un comité qualité mensuel** | deux revues sur quatre jalons passés ; un comité sur six | la conception et la première livraison sont passées sans revue : leurs défauts n'ont pas été examinés |
| **des indicateurs de qualité suivis par le comité qualité, un responsable qualité côté banque** | indicateurs suivis par NOVELLAN seul, transmis « quand nous les demandons » ; anomalies bloquantes passées de 5 à 15 en deux mois sans réaction ; satisfaction des conseillers testeurs non mesurée ; responsable qualité jamais désigné | la banque ne voit pas la qualité se dégrader et personne n'en répond de son côté |
| **120 exigences vérifiées avant la mise en service, dont 20 d'accessibilité et de facilité d'usage** | 30 % des exigences vérifiées, aucune des 20 exigences d'accessibilité ; ces exigences sont absentes des livrables de NOVELLAN | le parcours risque d'exclure des clients malvoyants, comme l'application en 2026, et contredit l'objectif de parcours numériques complets |

*Trois mesures pour contrôler la mise en œuvre d'ici mars 2029* (1 pt)

1. **Désigner un responsable qualité côté banque et rétablir le comité qualité** : un responsable qualité nommé dès décembre 2028, distinct du chef de projet, rattaché à votre direction ; comité qualité mensuel à dates fixes, avec relevé de décisions ; la banque, maîtrise d'ouvrage, reprend la main sur son plan qualité.
2. **Suivre les indicateurs de qualité côté banque et rattraper les revues manquées** : un tableau de bord qualité du projet, alimenté chaque semaine par l'outil de NOVELLAN mais lu par la banque (anomalies ouvertes par gravité, part des exigences vérifiées, satisfaction des 12 conseillers testeurs, mesurée dès la prochaine livraison) ; revues de rattrapage de la conception et de la première livraison avant la recette ; plan de résorption des anomalies bloquantes, suivi par le comité.
3. **Obtenir et vérifier les exigences d'accessibilité, puis décider du passage sur critères écrits** : la banque demande au conseil de NOVELLAN d'intégrer les exigences d'accessibilité au module commun, au bénéfice des cinq banques ; à défaut, elle en fait une condition de sa propre mise en service ; elles sont vérifiées en recette par la banque elle-même, avec des conseillers testeurs et des clients malvoyants, et non par NOVELLAN seul (leçon de 2026). La mise en service n'est décidée, début 2029, que si les critères du plan sont remplis : aucune anomalie bloquante, 100 % des exigences vérifiées dont les 20 d'accessibilité, au moins 80 % de conseillers testeurs satisfaits ; à défaut, elle est reportée.

**Réponses tolérées**
- Écarts formulés autrement (comité réuni une fois, satisfaction non mesurée, absence de responsable qualité), s'ils sont chiffrés à partir de l'annexe 1.6.
- Autres mesures pertinentes : audit qualité ponctuel du projet par l'auditrice interne ; escalade au comité de direction ; mise en service progressive (d'abord auprès d'un nombre limité de clients).
- Rappel de la maintenance corrective après la mise en service, s'il reste lié au contrôle de la qualité.

**Erreurs fréquentes**
- *Écarts décrits sans chiffres ni conséquences* (`JUR-T03`).
- *Contrôle de la qualité laissé à NOVELLAN*, la banque se contentant de recevoir les indicateurs (`JUR-T03`).
- *Plan de recette complet, registre des risques, diagramme de Gantt, chiffrage du projet, test technique de sécurité ou droit bancaire de l'entrée en relation* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Plan qualité, recette, critères d'acceptation | revues, indicateurs, anomalies par gravité, procès-verbal de recette | F05 § 6 | notion de cours |
| Acteurs du projet | maîtrise d'ouvrage, maîtrise d'œuvre, comités | F05 § 1 ; F02 § 6 | notion de cours |

---

### 1.6 – La gestion des connaissances des conseillers (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.a` « Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (note de la directrice du marché des particuliers, témoignages), 1.1 (plan « Proches et engagés 2032 »), 1.4 (intranet, poste des conseillers) et 1.8 (gestion des connaissances, modèle SECI).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des connaissances définie comme une démarche systémique ; objectifs reliés aux objectifs du plan et aux constats de l'annexe 1.7 (réponses justes et homogènes, conseillers disponibles, intégration des nouveaux conseillers, savoirs des experts préservés) | 0,5 |
| a-2 | Dispositif soutenu par le système d'information, organisé selon le modèle SECI : externalisation des savoirs des experts, base de connaissances unique et à jour, échanges entre conseillers, apprentissage par l'usage ; accès depuis le poste | 0,5 |
| a-3 | Rôles (sponsor, responsable, référents propriétaires des fiches, contributeurs, DSI) et pilotage (règles de mise à jour, instance de suivi, au moins un indicateur précis relié à un constat ; les cinq champs ne sont pas exigés, la question ne les demandant pas) | 0,5 |
| a-4 | Deux leviers d'appropriation, justifiés par les témoignages | 0,5 |

**Réponse attendue**

*La gestion des connaissances et ses objectifs* (0,5 pt)

La **gestion des connaissances** organise la création, le partage, la mise à jour et la réutilisation des connaissances **tacites** (savoir-faire des personnes) et **explicites** (formalisées) ; c'est une démarche **systémique**, qui combine outils, processus et culture, et non un simple outil documentaire (annexe 1.8 ; F06 § 1 et § 2).

| Objectif | Relié à | Constat de l'annexe 1.7 |
|---|---|---|
| **Donner la même réponse juste dans toutes les agences** | objectif 1 (banque de proximité) et objectif 2 (protéger les clients dans leurs usages) | quatre réponses différentes à la même question dans dix agences ; environ 30 % des fiches périmées |
| **Rendre du temps au conseil** | objectif 1 (conseillers disponibles) | « dix minutes de moins pour le client » ; recherche par les seuls titres |
| **Rendre les nouveaux conseillers rapidement autonomes** | objectif 1 | une soixantaine de nouveaux conseillers par an ; « je demande au voisin » |
| **Préserver les savoirs des experts** | objectifs 1 et 2 (successions, clientèle agricole, associations) | quatre des six experts partent d'ici la fin de 2030 ; leurs réponses ne sont consignées nulle part |

*Le dispositif, soutenu par le système d'information* (0,5 pt)

Selon le **modèle SECI** (Nonaka et Takeuchi, 1995), la connaissance se crée par quatre conversions : socialisation (de tacite à tacite), externalisation (de tacite à explicite), combinaison (d'explicite à explicite), internalisation (d'explicite à tacite).
- **Externalisation des savoirs des experts** : les questions récurrentes posées aux six experts (« les mêmes questions toutes les semaines ») sont relevées puis rédigées avec eux en fiches de questions et réponses, avant les départs à la retraite.
- **Combinaison dans une base de connaissances unique** : les 3 000 fiches de l'intranet sont triées (retrait des fiches périmées), réécrites selon un gabarit commun, chacune avec un propriétaire et une date de validité ; recherche dans le texte et par thème ; un bouton permet au conseiller de signaler une fiche fausse.
- **Socialisation** : communautés de pratique par marché (particuliers, clientèle agricole, associations), animées par les experts et les référents ; binômes entre nouveaux conseillers et conseillers expérimentés.
- **Internalisation** : parcours d'intégration des nouveaux conseillers fondé sur les fiches et sur des cas réels.
- **Intégration au système d'information** : la base est accessible depuis le poste du conseiller, pendant le rendez-vous (question 1.3), au lieu d'être une application de plus.

*Rôles et pilotage* (0,5 pt)

- **Rôles** : la directrice du marché des particuliers, **sponsor**, porte la démarche au comité de direction ; un **responsable de la gestion des connaissances** anime le dispositif ; des **référents par domaine** (services du siège pour les produits et les procédures, experts pour les successions, la clientèle agricole et les associations) sont propriétaires des fiches, les valident et les tiennent à jour ; les **conseillers** contribuent et signalent ; la **DSI** fournit et fait évoluer l'outil.
- **Règles** : une fiche, un propriétaire, une date de validité de douze mois ; toute évolution d'un produit ou d'une procédure entraîne la mise à jour de la fiche avant sa diffusion ; une fiche non revue est retirée.
- **Pilotage** : un comité éditorial mensuel réunit le responsable et les référents ; il suit l'indicateur ci-dessous et les signalements des conseillers.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des fiches validées par leur référent depuis moins d'un an** | fiches dont la dernière validation date de moins de 12 mois / fiches publiées dans la base × 100 | base de connaissances (date de dernière validation de chaque fiche) | mensuelle, au comité éditorial | au moins 95 % fin 2029 (aucune fiche validée par un référent en 2028 ; environ 30 % de fiches périmées sur l'échantillon) | processus |

*Deux leviers d'appropriation* (0,5 pt)

1. **Intégrer la base au travail quotidien** : un accès en un clic depuis le poste pendant le rendez-vous, des réponses courtes et sûres, plus rapides que « demander au voisin » ; l'usage s'installe parce qu'il fait gagner du temps au conseiller et au client.
2. **Donner du temps et de la reconnaissance aux contributeurs** : un temps dédié aux experts pour transmettre (« je n'ai jamais eu le temps de les écrire »), des auteurs et des référents cités, des contributions valorisées par les directeurs d'agence, qui montrent l'exemple.

**Réponses tolérées**
- Autres leviers : parcours d'intégration des nouveaux conseillers fondé sur la base, animation régulière des communautés de pratique, quelques contenus très utiles mis en avant d'abord.
- Autre indicateur complet : délai moyen d'accès à une réponse, part des questions aux experts déjà couvertes par une fiche, taux d'usage de la base par les conseillers.
- Mention d'un assistant d'IA de recherche dans la base, en appui et sous validation humaine, sans en faire l'objet de la réponse.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un nouvel intranet ou à une gestion électronique des documents* (ET-21 ; limite du programme).
- *Modes du modèle SECI inversés* (externalisation présentée comme le passage de l'explicite au tacite) (F06 § 6).
- *Objectifs sans lien avec « Proches et engagés 2032 »*, ou dispositif sans rôles ni règles de mise à jour (`JUR-T01`).
- *Gestion des compétences, cartographie détaillée des savoirs ou assistant d'IA de l'annexe 1.4 traités comme objet de la question* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle SECI (Nonaka et Takeuchi, 1995) | quatre conversions entre savoirs tacites et explicites | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
| Dispositif, gouvernance et appropriation | architecture fonctionnelle, rôles, règles, indicateurs, leviers | F06 § 2 ; ET-21 | notion de cours |

---

## DOSSIER 2 – ORGANISER ET ANALYSER LES DONNÉES DES CLIENTS ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (12 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données du dossier de crédit immobilier | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4 |
| 2.2 Les départs de clients | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | 3 |
| 2.3 Le patrimoine de données d'ESCAVELLE | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques | 2,5 |
| 2.4 Le pilotage de la performance du canal numérique | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2,5 |
| **Dossier 2 – Organiser et analyser les données des clients et piloter la performance du système d'information** |  | **12** |

Répartition indicative : connaissances (cohérence, qualité et circulation des données, interopérabilité et ses niveaux, identifiant et données de référence, API et formats ouverts, propriétaire et intendant des données, chaîne de traitement des données, nettoyage, entrepôt, méthodes d'analyse, patrimoine de données, valeur d'usage et valeur d'échange, anonymisation et pseudonymisation, ratio de cadrage, tableau de bord et indicateur à cinq champs) environ 3,5 points (la moitié des items 2.1-2 à 2.1-6, l'item 2.2-1, la moitié des items 2.2-4 et 2.2-5, la moitié des items 2.3-1 et 2.3-2, la moitié de l'item 2.4-1 et le tiers de l'item 2.4-3, qui mêlent définition et application) ; analyse des annexes et recommandations environ 8,5 points, soit 71 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les données du dossier de crédit immobilier (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », et `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », appliqués aux données d'un dossier de crédit immobilier saisies dans quatre outils et échangées avec des courtiers, un assureur et des notaires ; l'interopérabilité est traitée sur le plan technique et sur le plan organisationnel, comme le veut le programme. Limites : aucun modèle de données (ni modèle conceptuel, ni modèle relationnel), aucune requête, aucun dictionnaire de données à construire ; aucun détail technique des échanges ; aucune réglementation du crédit, aucun droit bancaire ; l'architecture du poste de travail des conseillers n'est pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (9 000 dossiers par an, 40 % apportés par une quinzaine de courtiers en PDF d'une quarantaine de pages ; trois ou quatre saisies ; quatre numéros sans identifiant commun ; 50 dossiers sur 200 avec une différence de montant, de durée ou de garantie ; environ 600 courriels de notaires par mois ; six semaines contre trois chez d'autres banques ; outil d'instruction isolé, maintenu par deux développeurs ; schéma du parcours) ; annexe 1.1 (outil d'instruction de 2012, gestion électronique des documents, socle et poste de travail fournis par NOVELLAN, plan « Proches et engagés 2032 ») ; annexe 2.5 (RGPD, ISO/IEC 25012, DAMA-DMBOK).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois défauts de l'organisation des données, tirés de l'annexe 2.1, chacun avec sa conséquence (saisies multiples et ressaisie des PDF ; aucun identifiant commun ni source qui fasse foi ; un dossier sur quatre incohérent ; échanges non structurés avec les courtiers, l'assureur et les notaires ; outil d'instruction isolé) ; 0,5 pt par défaut | 1,5 |
| 2 | Identifiant unique du dossier, attribué dès la demande et porté par tous les outils et les partenaires ; données de référence du dossier tenues en un seul point qui fait foi, les autres outils les recevant sans ressaisie | 0,5 |
| 3 | Règles de cohérence et de qualité : contrôles à la saisie, contrôle automatique avant la mise en place du prêt, dimensions de la qualité (ISO/IEC 25012) suivies par un indicateur, propriétaire et intendant des données du dossier | 0,5 |
| 4 | Circulation interne : saisie unique, alimentation automatique de l'outil d'instruction, de l'assureur et du socle, pièces rangées sous le numéro du dossier, état d'avancement partagé avec le conseiller, le client et le courtier | 0,5 |
| 5 | Interopérabilité technique et syntaxique : rôle des API et des formats ouverts présenté et appliqué aux courtiers, à l'assureur et aux notaires (données structurées au lieu du PDF et du courriel) | 0,5 |
| 6 | Interopérabilité sémantique et organisationnelle : vocabulaire et listes de valeurs communs, conventions d'échange (qui transmet quoi, quand, avec quel délai, qui corrige), responsable et suivi des échanges, processus internes revus | 0,5 |

**Réponse attendue**

**Trois défauts** (1,5 pt, 0,5 par défaut appliqué avec sa conséquence) parmi :
1. **Des saisies multiples** : les mêmes données (emprunteurs, projet, montant, durée, taux, garanties) sont saisies trois fois, quatre avec l'assurance emprunteur, par trois équipes différentes ; les 40 % de dossiers apportés par les courtiers (environ 3 600 par an) arrivent en PDF et sont ressaisis en plus. *Conséquence* : du temps perdu, des erreurs de saisie, un délai de six semaines quand d'autres banques répondent en trois.
2. **Aucun identifiant commun ni source qui fasse foi** : numéro de demande, numéro d'instruction, numéro d'adhésion, numéro de prêt et référence du courtier coexistent ; on retrouve un dossier par le nom de l'emprunteur. *Conséquence* : impossible de suivre un dossier de bout en bout, de rapprocher les outils ou de dire au client, au courtier et au notaire où il en est ; « personne ne sait laquelle fait foi » (M. FARANDEL).
3. **Des données incohérentes** : un dossier contrôlé sur quatre (50 sur 200) présente une différence de montant, de durée ou de garantie entre l'outil d'instruction et le socle, le plus souvent parce qu'une modification du plan de financement n'a été reportée que dans un outil. *Conséquence* : un prêt mis en place qui ne correspond pas à l'accord, une assurance ou une garantie erronée, une information fausse donnée au notaire ; l'exactitude et la cohérence des données ne sont pas assurées.
4. **Des échanges non structurés avec l'extérieur** : PDF des courtiers, extranet de l'assureur rempli à la main, environ 600 courriels de notaires par mois en texte libre. *Conséquence* : aucune interopérabilité, chaque échange passe par une personne.
5. **Un outil d'instruction isolé** : développé en 2012, maintenu par deux développeurs, il n'échange aucune donnée. *Conséquence* : un silo qui impose la ressaisie, et une dépendance à deux personnes.

**Les notions** (intégrées aux items 2 à 6) : la **cohérence** veut qu'une même donnée ait la même valeur dans tous les outils ; la **qualité** se mesure selon les caractéristiques d'ISO/IEC 25012 (exactitude, complétude, cohérence, actualité, accessibilité : annexe 2.5) ; la **circulation** veut qu'une donnée saisie une fois parvienne sans ressaisie à tous ceux qui en ont besoin ; l'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle se joue à quatre niveaux, **technique** (moyens d'échange), **syntaxique** (formats), **sémantique** (même sens des données) et **organisationnel** (processus, responsabilités, engagements) (F07 § 7).

**L'organisation proposée**

- **Un identifiant unique et des données de référence** (0,5 pt) : un **numéro de dossier unique** est attribué dès la première saisie, en agence ou à la réception de la demande d'un courtier ; tous les outils le portent (poste des conseillers, outil d'instruction, gestion électronique des documents, socle) et il est communiqué au client, au courtier, à l'assureur et au notaire ; la correspondance avec les anciens numéros est conservée. Les **données de référence du dossier** (emprunteurs, repérés par leur numéro de client du socle ; projet ; plan de financement ; montant, durée, taux ; garanties ; assurance ; étape du dossier) sont tenues **en un seul point qui fait foi** pendant l'instruction ; toute modification du plan de financement s'y fait, datée, et se diffuse aux autres outils, qui reçoivent les données sans les ressaisir. Après l'accord, le socle de NOVELLAN est alimenté à partir de ce point.
- **Des règles de cohérence et de qualité** (0,5 pt) : des **contrôles à la saisie** (champs obligatoires, type de garantie choisi dans une liste fermée, montant égal au besoin du plan de financement) ; un **contrôle automatique avant la mise en place du prêt**, qui bloque toute différence de montant, de durée ou de garantie entre l'accord et le socle ; un **indicateur de qualité** suivi chaque mois, par exemple la part des dossiers sans aucune différence entre l'accord et le prêt mis en place (trois sur quatre aujourd'hui, cible : tous) ; des **responsables** : le directeur des crédits comme propriétaire des données du dossier (définitions, règles, qualité attendue) et un intendant au service des crédits, qui veille aux contrôles et aux corrections, rôles que décrit le DAMA-DMBOK (annexe 2.5 ; F07 § 8.1 à 8.3).
- **La circulation interne** (0,5 pt) : saisie unique, au plus près de la source (le conseiller, ou les données transmises par le courtier) ; alimentation automatique de l'outil d'instruction, de la demande d'adhésion à l'assureur et du socle ; pièces justificatives rangées dans la gestion électronique des documents sous le numéro du dossier ; **état d'avancement** du dossier (étape, pièces manquantes, date prévue de l'accord et du versement des fonds) mis à jour automatiquement et visible par le conseiller, par le client dans l'application et par le courtier. Les appels « où en est mon dossier ? » diminuent et le délai se raccourcit.
- **L'interopérabilité technique et syntaxique : API et formats ouverts** (0,5 pt) : une **interface de programmation (API)** est un point d'accès publié par une application, qui permet à une autre application de lui transmettre ou de lui demander des données de façon automatisée, selon un contrat stable (données échangées, versions, droits d'accès) ; un **format ouvert** a une spécification publique, utilisable sans dépendre d'un éditeur (XML, JSON, CSV), et porte des **données structurées**, lisibles par une machine, là où un PDF n'est lisible que par une personne (F07 § 7). Appliqué au cas :
  - *courtiers* : ils transmettent les données de la demande dans un format structuré commun, par une API ou un dépôt de fichier, avec les pièces jointes et le numéro de dossier ; ils reçoivent par la même voie l'état d'avancement et la décision ; la ressaisie de 3 600 dossiers par an disparaît ;
  - *assureur* : la demande d'adhésion lui est transmise automatiquement et il renvoie sa décision et son numéro d'adhésion ; l'extranet n'est plus rempli à la main ;
  - *notaires* : un accès sécurisé à l'état des fonds d'un dossier (montant, date prévue du versement), ou un message structuré envoyé automatiquement à chaque étape, remplace les 600 courriels mensuels.
- **L'interopérabilité sémantique et organisationnelle** (0,5 pt) : sans elle, la technique ne suffit pas. Sur le plan **sémantique**, les données échangées doivent avoir le même sens pour tous : définitions communes (montant du prêt, type de garantie, date de versement des fonds) et listes de valeurs partagées avec les courtiers et l'assureur. Sur le plan **organisationnel** : des **conventions d'échange** avec chaque catégorie de partenaires (données transmises, moment, délai de réponse, traitement d'une erreur, interlocuteur en cas d'incident) ; un **responsable des échanges** au service des crédits et un suivi des échanges en cours ; un point régulier avec les courtiers ; et, en interne, des processus revus : qui saisit, qui valide, qui modifie le plan de financement.
- **Les priorités et les conditions** (non exigées par la question, valorisées dans les items 2 à 6) : 1) d'abord l'identifiant unique et le contrôle de cohérence avant la mise en place, qui réduisent vite le risque d'erreur ; 2) ensuite les échanges structurés avec les courtiers (40 % des dossiers) et l'assureur ; 3) enfin l'accès des notaires et l'état d'avancement pour les clients. Conditions : l'outil de 2012 doit être ouvert par des API ou remplacé, décision à prendre avec la DSI au vu de sa fragilité ; le socle de NOVELLAN doit accepter d'être alimenté automatiquement, demande à porter auprès du groupement (objectif 3 de « Proches et engagés 2032 ») ; les données des emprunteurs sont des données personnelles protégées par le RGPD (annexe 2.5) : on ne transmet à l'assureur et au notaire que les données nécessaires (minimisation), par des échanges sécurisés, et la protection des données est prise en compte dès la conception (F15 § 4). Résultats à mesurer : délai de réponse (six semaines, objectif trois), part des dossiers sans différence, courriels des notaires.

**Réponses tolérées**
- Point de référence du dossier situé dans un outil d'instruction rénové, dans un module de crédit proposé par NOVELLAN ou dans un « dossier de crédit de référence » distinct, si l'identifiant et les règles restent maîtrisés par la banque et si les autres outils ne ressaisissent plus.
- Plateforme d'échanges unique avec les partenaires, échange de données informatisé (EDI) ou portail des courtiers, s'ils sont reliés au numéro de dossier et à des données structurées.
- Défaut « dépendance à deux développeurs » ou « délai de six semaines » retenu comme l'un des trois défauts, s'il est relié à l'organisation des données.
- Signature électronique ou dépôt des pièces depuis l'application, cités en complément, sans remplacer l'organisation des données.

**Erreurs fréquentes**
- *Interopérabilité réduite à la technique* (`ET-36`) — des API sans vocabulaire commun ni conventions d'échange laissent les divergences intactes.
- *Modèle conceptuel ou relationnel construit* (`ET-23`, `JUR-T07`) — non demandé : l'organisation se décrit et se justifie.
- *Solution réduite à un outil à acheter* (`JUR-S06`) — sans identifiant, sans règles de cohérence ni responsables.
- *Référentiel de données maîtres évoqué sous son sigle sans le développer* (`ET-13`) — il se confond avec la gestion des terminaux mobiles.
- *Détail technique des échanges* (formats de messages, sécurité des API) ou *analyse de la réglementation du crédit* — exclus par l'énoncé.
- *Défauts cités sans conséquence ni chiffre de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012 (2008), modèle de qualité des données | caractéristiques de la qualité : exactitude, complétude, cohérence, actualité, accessibilité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de gestion des données ; rôles de propriétaire et d'intendant ; domaine de l'intégration et de l'interopérabilité | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | minimisation et sécurité des données transmises, protection dès la conception, en principe | `rgpd` ; F15 § 4 ; annexe 2.5 | en vigueur |
| Interopérabilité, niveaux, API, formats ouverts | définitions | F07 § 7 | notion de cours |

---

### 2.2 – Les départs de clients (3 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », appliquée à l'analyse des départs de clients particuliers à partir de cinq sources ; le nettoyage traite trois défauts nommés par l'énoncé. Limites : aucun calcul statistique, aucun développement d'apprentissage automatique, aucun choix ni aucune manipulation d'outil ; RGPD en principe, sans fondement des traitements ni droits des personnes ; aucune donnée de santé ; l'audit du centre de relation client n'est pas en cause (dossier 3) : ses demandes ne sont qu'une source.

**Annexes mobilisées** : annexe 2.2 (clôtures de 4 % à 6 % des clients actifs ; cinq sources, leurs outils, leurs identifiants et leurs accès ; comptes joints comptés deux fois, environ un tiers des clôtures ; motif vide dans 60 % des clôtures ; trois définitions du client actif, de 230 000 à 280 000 clients ; rapport PDF d'une quarantaine de pages, sans nom de client, lu par une dizaine de directeurs ; souhait de Mme VARSOLIER ; motifs renseignés) ; annexe 1.1 (58 agences, socle, poste de travail et application fournis par NOVELLAN, outil de suivi des demandes loué en ligne, tableurs, objectif de proximité) ; annexe 2.5 (RGPD, ISO/IEC 25012).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de traitement présentée comme une démarche (collecte, nettoyage, structuration, analyse, restitution) au service d'une décision : retenir les clients à temps | 0,5 |
| 2 | Collecte : les cinq sources, l'identifiant de rapprochement (numéro de client du socle, correspondance pour le centre de relation client et les enquêtes), des extractions automatiques et régulières, finalité et minimisation (RGPD en principe) | 0,5 |
| 3 | Nettoyage traitant les trois défauts : un départ compté par client et non par compte ; motif obligatoire dans une liste fermée et historique marqué « inconnu » ; une seule définition du client actif, validée, documentée et appliquée à tout l'historique | 1 |
| 4 | Structuration : données historisées dans un entrepôt (ou un magasin de données de la relation client), une ligne par client et par mois, axes d'analyse (agence, segment, ancienneté, motif, canal) ; règles documentées et journal des rejets | 0,5 |
| 5 | Analyse et restitution : analyse descriptive puis exploratoire des signaux de départ, prudence (corrélation et causalité) ; tableau de bord par agence avec les clients à contacter, accès limité, actions suivies, accompagnement des directeurs | 0,5 |

**Réponse attendue**

**La chaîne de traitement** (0,5 pt) est une démarche, pas un outil : elle **collecte** les données utiles, les **nettoie**, les **structure** dans une base conçue pour l'analyse, les **analyse** et les **restitue** à ceux qui décident, puis suit les décisions (F08 § 1 ; jury 2025 : collecte, ETL, entrepôt, restitution). Ici, la décision est concrète : savoir combien de clients chaque agence perd, pourquoi, et lesquels appeler avant qu'ils partent (souhait de Mme VARSOLIER), pour « rester la banque de proximité » (objectif 1).

**La collecte** (0,5 pt) :
- Les cinq sources de l'annexe : clôtures (socle), contacts (poste des conseillers), connexions (application), demandes et réclamations (outil du centre de relation client), satisfaction (tableur).
- Un **identifiant pivot** : le numéro de client du socle. Le centre de relation client repère les clients par leur nom et leur date de naissance, les enquêtes par leur adresse électronique : il faut une table de correspondance, puis faire saisir le numéro de client à la source dans ces deux outils.
- Des **extractions automatiques et régulières** (mensuelles, hebdomadaires pour les signaux), à obtenir de NOVELLAN à la place des extractions à la demande ; l'export manuel du centre et le tableur des enquêtes sont remplacés par des transferts planifiés.
- Le **RGPD** en principe (annexe 2.5) : une finalité déterminée (prévenir les départs et améliorer le service), les seules données nécessaires (minimisation : pas de notes libres des conseillers si elles ne servent pas), une durée de conservation fixée, l'inscription du traitement au registre et l'avis du délégué à la protection des données (F15 § 2).

**Le nettoyage des trois défauts** (1 pt) :
1. **Les comptes joints** : on compte des **clients** et non des comptes. Un départ est un client qui n'a plus aucun compte actif à la banque ; la clôture d'un compte joint, rattachée à ses deux titulaires par leur numéro de client, n'est un départ que pour le titulaire qui n'a plus d'autre compte ; la règle est écrite et appliquée à tout l'historique, sinon le taux reste surestimé (environ un tiers des clôtures concernent un compte joint).
2. **Le motif absent** : il se corrige **à la source**. À la clôture, le motif devient obligatoire et se choisit dans une **liste fermée** (déménagement, frais, offre d'une banque en ligne, crédit accordé ailleurs, insatisfaction du service, autre à préciser), saisie par le conseiller ou demandée au client. Pour l'historique, on complète ce qui peut l'être par rapprochement (demande de clôture ou réclamation enregistrée au centre de relation client, réponse à une enquête) et on marque le reste « inconnu », sans l'inventer ni supprimer les lignes. Un indicateur de complétude du motif est suivi (40 % aujourd'hui).
3. **Le « client actif »** : **une seule définition**, proposée par la directrice du marché des particuliers, qui en est propriétaire, validée par le comité de direction et **documentée** (définition, règle, source), puis appliquée par la direction du marché, le contrôle de gestion et NOVELLAN. Selon la définition, la base va de 230 000 à 280 000 clients : le taux de départ change avec elle. La série du rapport rapporte en outre des comptes clôturés à des clients actifs, et, avec la définition « au moins un mouvement par mois », un client qui délaisse son compte courant sort du dénominateur. Il faut donc **recalculer 2026 à 2028 en clients, avec la définition unique retenue**, avant de conclure que les départs passent de 4 % à 6 % : la hausse peut être en partie un effet de mesure (prudence d'interprétation).

**La structuration** (0,5 pt) : les données nettoyées sont chargées dans un **entrepôt de données** (ou un magasin de données consacré à la relation client), base orientée sujet, intégrée, historisée et non volatile (F07 § 1 et 6) : une ligne par client et par mois, avec ses produits, ses contacts, ses connexions, ses demandes, sa note de satisfaction, et, le cas échéant, son départ et son motif ; axes d'analyse : agence, conseiller, segment, ancienneté, canal utilisé. Les règles de nettoyage et les définitions sont documentées (métadonnées) ; les lignes rejetées sont tracées dans un journal des rejets ; le chargement est automatique.

**L'analyse et la restitution** (0,5 pt) :
- **Analyse descriptive** : départs nets par agence, par segment et par motif, et leur évolution, avec une définition stable ; **analyse exploratoire** : les signaux qui précèdent un départ dans les données disponibles (baisse des connexions, réclamation non résolue, note de satisfaction faible, absence de contact depuis longtemps, crédit immobilier pris ailleurs). Une **analyse prédictive** (score de risque de départ) pourra venir ensuite, interprétée et non construite par la direction, et toujours soumise au jugement du conseiller. Une corrélation n'est pas une causalité : un client qui se connecte moins n'est pas forcément sur le départ (F08 § 2 et 5).
- **Restitution** : le PDF de quarante pages laisse la place à un **tableau de bord par agence**, mis à jour chaque mois, qui montre en une page les départs nets, leurs motifs et la tendance, avec la **liste des clients qui présentent des signes de départ**, visible par la seule agence du client (confidentialité). Les directeurs sont accompagnés (présentation en réunion d'agence, formation à la lecture) et les **actions menées** (appel, rendez-vous) et leur résultat sont enregistrées, ce qui permet de mesurer l'efficacité des actions et d'améliorer les signaux.

**Réponses tolérées**
- Lac de données proposé pour les commentaires des enquêtes et les notes, en complément de l'entrepôt et sous gouvernance.
- Foyer retenu comme unité de comptage à la place du client, si la règle est écrite et appliquée à tout l'historique.
- Autre définition du client actif (par exemple, détenir un compte courant avec au moins un mouvement par mois), si elle est unique, justifiée et documentée.
- Outils cités en exemple (tableur avancé, logiciel de visualisation), s'ils ne remplacent pas la démarche.

**Erreurs fréquentes**
- *Chaîne réduite à un outil de visualisation* (`ET-05`, `JUR-D02`) — sans nettoyage, ni entrepôt, ni accompagnement des directeurs.
- *Étape de nettoyage oubliée* (`JUR-D01`) — les trois défauts restent et le taux de départ reste faux.
- *Lignes sans motif supprimées* ou *motifs inventés* — on marque « inconnu » et on corrige à la source.
- *Corrélation présentée comme causalité* (`ET-26`) ; *hausse de 4 % à 6 % prise pour acquise* sans recalcul en clients avec une définition unique (`JUR-D06`).
- *Modèle d'apprentissage automatique construit ou calcul statistique* — non demandés.
- *Liste nominative diffusée à tous les directeurs*, ou collecte de données sans lien avec la finalité — contraire aux principes du RGPD (annexe 2.5).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle, entrepôt de données, méthodes d'analyse, corrélation et causalité | définitions et méthode | F08 § 1, 2, 4 et 5 ; F07 § 1 et 6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalité, minimisation, conservation limitée, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 2 ; annexe 2.5 | en vigueur |
| ISO/IEC 25012 (2008), modèle de qualité des données | complétude, cohérence, exactitude des données nettoyées | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |

---

### 2.3 – Le patrimoine de données d'ESCAVELLE (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », appliquées aux données de cinquante ans de relation client, détenues en grande partie par le groupement, et à une proposition de mise en commun de données rendues anonymes. Limites : aucun traitement comptable, aucune valorisation financière des données ; aucune analyse juridique du partage des données ni de l'anonymisation ; aucune souveraineté de l'hébergement à apprécier ; aucune mesure technique de sécurité détaillée (dossier 3).

**Annexes mobilisées** : annexe 2.3 (données depuis 1978 ; reprise de 2000 à 2015 par NOVELLAN ; aucun accès direct, 40 extractions en 2027, quatre semaines, 200 k€ ; archives de 1978 à 1999 sur cartouches illisibles, lecteur en panne depuis 2026 ; plus de 2 000 tableurs de données de clients ; fuite chez une banque voisine ; observatoire proposé par NOVELLAN, agrégation par commune, au moins dix commerces par case, résultats conservés par NOVELLAN, environ 1 M€ par an pour les cinq banques ; positions des administrateurs) ; annexe 1.1 (produit net bancaire de 190 M€, 140 000 sociétaires, valeurs coopératives, objectif 3 du plan) ; annexe 2.5 (RGPD, anonymisation, DAMA-DMBOK).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Patrimoine de données défini (actif immatériel) ; valeur d'usage appréciée : connaissance des clients, crédit, départs, proximité ; une valeur amoindrie par l'accès lent et payant et l'absence d'inventaire | 0,5 |
| 2 | Valeur d'échange appréciée de façon critique à partir de l'observatoire : recettes modestes, intérêt pour le territoire, conditions (anonymisation effective, maîtrise des résultats, confiance des sociétaires) | 0,5 |
| 3 | Quatre risques appliqués aux faits : perte, fuite, obsolescence, dépendance | 0,5 |
| 4 | Trois mesures de protection appliquées au cas (inventaire et responsables, accès et copie de ses données obtenus du groupement, sauvetage et tri des archives, réduction des copies, conditions mises à l'observatoire) | 1 |

**Réponse attendue**

**Le patrimoine de données et sa valeur d'usage** (0,5 pt) : le **patrimoine de données** est l'ensemble des données qu'une organisation détient et exploite, considérées comme un **actif immatériel** : elles ont une valeur, un coût d'entretien et des risques, et doivent être inventoriées, classées, protégées et gouvernées (F07 § 8.6 ; programme 2.3, sans traitement comptable). La **valeur d'usage** est celle que la banque tire de l'exploitation de ses données pour ses propres décisions et services. Pour ESCAVELLE, elle est élevée : cinquante ans d'historique des comptes, des crédits et des contacts permettent de connaître les clients et leurs projets, d'instruire un crédit, de repérer les départs (question 2.2), de conseiller au bon moment ; c'est un avantage de la banque de proximité face aux banques en ligne (objectif 1). Mais cette valeur est **amoindrie** : la banque n'a pas d'accès direct à ses données, chaque extraction prend quatre semaines et coûte en moyenne 5 k€ (200 k€ pour 40 extractions), et faute d'inventaire elle ne sait pas exactement ce qu'elle possède.

**La valeur d'échange** (0,5 pt) est ce que des tiers seraient prêts à payer pour les données ou pour un service qui en est tiré. L'observatoire en donne la mesure : environ 1 M€ par an **pour les cinq banques réunies**, soit moins de 1 % du produit net bancaire d'ESCAVELLE même si elle en recevait la totalité. La valeur d'échange est donc modeste, et elle a une contrepartie (F07 § 8.6, monétisation abordée de façon critique) :
- un **intérêt réel pour le territoire**, conforme à la vocation coopérative (position de l'administratrice) ;
- des **conditions** : des données **rendues anonymes de façon effective** : une agrégation par commune avec au moins dix commerces par case est un bon principe, mais elle ne suffit pas, car un commerce dominant peut faire l'essentiel des montants d'une case, et le seuil ne couvre ni les ouvertures et fermetures de comptes professionnels ni les dépôts des entreprises, qui, dans une petite commune, peuvent ne concerner qu'une ou deux entreprises reconnaissables ; des données seulement pseudonymisées resteraient des données personnelles (annexe 2.5) ; la **maîtrise des résultats**, que NOVELLAN conserverait, ce qui accroîtrait la dépendance ; la **confiance des sociétaires**, qui peuvent voir dans la vente de « leurs affaires » une rupture avec les valeurs coopératives (position de l'administrateur) ;
- une **recommandation** possible : ne pas trancher avant d'avoir inventorié et protégé le patrimoine (position de la présidente) ; envisager ensuite l'observatoire si l'anonymisation est vérifiée, si les cinq banques gardent la maîtrise des résultats, si le délégué à la protection des données est consulté et si les sociétaires sont informés.

**Les quatre risques** (0,5 pt) :
- **Perte** : les archives de 1978 à 1999 ne peuvent plus être lues depuis la panne du dernier lecteur, en 2026 ; si les cartouches se dégradent, plus de vingt ans d'historique disparaissent.
- **Fuite** : plus de 2 000 tableurs de données de clients, tirés d'extractions et conservés sur les postes et les espaces partagés, reproduisent exactement la situation de la banque voisine (un fichier d'extraction oublié, 60 000 clients exposés) ; les données d'une banque sont des données personnelles et financières, et la confiance des sociétaires en dépend.
- **Obsolescence** : un format que plus aucun logiciel ne lit ; des tableurs qui vieillissent sans mise à jour ; un outil d'instruction de 2012 maintenu par deux personnes.
- **Dépendance** : les données des comptes, des paiements et des crédits sont détenues par NOVELLAN, sans accès direct, avec une extraction lente et facturée ; la proposition d'observatoire, dont NOVELLAN conserverait les résultats, accentuerait cette dépendance, à rebours de l'objectif 3 (« reprendre la maîtrise » du SI face au groupement).

**Trois mesures pour protéger le patrimoine** (1 pt) parmi :
1. **Inventorier, classer et confier** : établir un inventaire (catalogue) des données, à partir du registre des traitements : sources, contenu, sensibilité, criticité, durée de conservation, propriétaire dans chaque direction métier ; organiser la gouvernance des données selon le DAMA-DMBOK (propriétaires, intendants, éventuellement un responsable des données) (annexe 2.5 ; F07 § 8.1 et 8.2 ; F15 § 2).
2. **Reprendre l'accès à ses données détenues par NOVELLAN** : obtenir, au conseil du groupement dont la banque est membre fondateur, un accès direct ou une copie régulière et automatique de ses données dans un format ouvert et documenté, alimentant l'entrepôt de la banque (question 2.2), et des conditions de restitution complète si elle quittait le groupement (F07 § 8.5) ; l'extraction cesse d'être lente et payante à chaque demande.
3. **Sauver puis trier les archives** : faire relire les cartouches tant qu'elles sont lisibles (par un spécialiste de la reprise de données), convertir leur contenu dans un format ouvert et pérenne, puis décider pour chaque catégorie de données ce qui doit être conservé et ce qui doit être détruit, une donnée personnelle n'étant conservée que le temps nécessaire (RGPD, annexe 2.5 ; cycle de vie : F07 § 8.4).
4. **Réduire les copies et contrôler les accès** : supprimer les tableurs d'extraction qui ne servent plus, remplacer les extractions par un accès contrôlé à l'entrepôt, limiter les droits aux personnes qui en ont besoin et tracer les accès, sensibiliser les salariés à partir de l'exemple de la banque voisine.
5. **Conditionner l'observatoire** : anonymisation vérifiée, maîtrise des résultats par les cinq banques, consultation du délégué à la protection des données, information des sociétaires.

**Réponses tolérées**
- Observatoire accepté avec conditions, ou refusé, si la décision est argumentée par la valeur, les risques et les valeurs coopératives.
- Responsable des données de la banque (Chief Data Officer) proposé pour porter l'inventaire et la gouvernance, si le rôle est défini.
- Valeur d'usage illustrée par d'autres usages tirés des annexes (pilotage, crédit, conseil).
- Mesure de sécurité organisationnelle (sauvegardes des données propres de la banque, classification des documents), si elle est appliquée aux faits.

**Erreurs fréquentes**
- *Données chiffrées comme un actif au bilan* ou *valeur financière estimée* — aucun traitement comptable ni aucune valorisation financière ne sont demandés.
- *Monétisation présentée sans regard critique* — 1 M€ par an présenté comme une recette importante, sans les risques ni la dépendance.
- *Pseudonymisation présentée comme une anonymisation* — des données pseudonymisées restent des données personnelles (annexe 2.5).
- *Risques énumérés sans les faits de l'annexe* (`JUR-T01`) — la perte, la fuite, l'obsolescence et la dépendance ont chacune un fait précis.
- *Analyse juridique du partage des données ou de l'anonymisation* — exclue par l'énoncé.
- *Mesures purement techniques* sans inventaire ni responsables — la protection du patrimoine passe d'abord par sa gouvernance.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Donnée comme actif, valeur d'usage, valeur d'échange, monétisation critique | définitions | F07 § 8.6 | notion de cours |
| Autorité de contrôle française, « L'anonymisation de données personnelles », 19/05/2020 | anonymisation irréversible ; données pseudonymisées = données personnelles | `cnil_anonymisation_2020` ; F07 § 8.6 ; annexe 2.5 | publié |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | conservation limitée, sécurité, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 2 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance des données, rôles | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |
| Cycle de vie, dépendance et réversibilité | notions | F07 § 8.4 et 8.5 | notion de cours |

---

### 2.4 – Le pilotage de la performance du canal numérique (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord », appliqué au canal numérique d'une banque dont les deux tiers des dépenses du SI sont facturés par un groupement. Limites : aucune analyse d'écarts, aucun coût complet d'un produit bancaire (UE 3), aucune refacturation interne, aucun calcul actualisé, aucune règle comptable ; les niveaux de service et la relation contractuelle avec NOVELLAN ne sont pas en cause (dossier 1) ; la disponibilité se lit sans analyse d'incident (dossier 3).

**Annexes mobilisées** : annexe 2.4 (dépenses de 38 M€ par nature, dont 24 M€ facturés par NOVELLAN ; indicateurs de 2026 et 2027 ; ratio de 20 % contre un repère fictif de 15 % ; clé fixée par le groupement, facture de la banque en ligne indépendante de l'usage ; un dixième en projets ; tableau de bord limité aux factures ; abandons à l'étape des pièces ; gains non mesurés ; positions) ; annexe 1.1 (produit net bancaire de 190 M€, 65 % des clients particuliers actifs sur l'application, 80 % des opérations en ligne, fréquentation des agences en baisse de 30 %, centre de relation client de 60 conseillers, objectifs du plan) ; annexe 2.2 (offre d'une banque en ligne, 20 % des motifs de départ renseignés).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois constats sur les coûts et les indicateurs (ratio à interpréter avec prudence et structure peu pilotable ; un canal de consultation plus que de souscription ; une qualité de service qui se dégrade et reporte des coûts sur le centre de relation client ; un tableau de bord limité aux factures) | 0,5 |
| 2 | Trois leviers d'optimisation appliqués (réduire les abandons à l'étape des pièces ; réduire les appels liés à l'application ; rendre la facture de NOVELLAN lisible par service et par usage ; rationaliser les outils loués ; mesurer les gains), coupe uniforme écartée | 0,5 |
| 3 | Tableau de bord défini et trois indicateurs complets (formule, source, fréquence, cible, axe), un par dimension : coût, performance, qualité de service ; 0,5 pt par indicateur complet et relié à un fait de l'annexe | 1,5 |

**Réponse attendue**

**Trois constats** (0,5 pt) parmi :
1. **Un ratio à interpréter, une structure peu pilotable** : les dépenses du SI représentent 20 % du produit net bancaire, contre un repère fictif de 15 % (F09 § 2 et 7). Un ratio se lit avec prudence : il dépend du périmètre compté, de la taille et du modèle (un réseau de 58 agences et un canal numérique à la fois) ; un niveau élevé n'est pas mauvais en soi s'il produit des résultats. Plus préoccupante est la **structure** : près des deux tiers des dépenses (24 M€ sur 38) sont facturés par NOVELLAN selon une clé fixée par le groupement, la facture de la banque en ligne ne dépend pas de son usage, et un dixième seulement des dépenses va aux projets : la banque pilote mal l'essentiel de ses coûts et finance surtout le fonctionnement de l'existant.
2. **Un canal de consultation plus que de souscription** : 80 % des opérations courantes sont faites en ligne, mais 12 % seulement des souscriptions de produits simples ; 65 % des parcours de souscription sont abandonnés (60 % en 2026), la moitié à l'étape des pièces justificatives. L'objectif de « parcours numériques complets » n'est pas atteint, et un client qui abandonne appelle ou part (20 % des motifs de départ renseignés citent l'offre d'une banque en ligne, annexe 2.2).
3. **Une qualité de service qui se dégrade et reporte des coûts ailleurs** : les appels au centre de relation client à propos de l'application passent de 6 000 à 8 000 par mois (un tiers de plus), la note de l'application de 3,9 à 3,5, la disponibilité de 99,7 % à 99,5 % : le canal numérique crée des coûts cachés au centre de relation client et dans les agences.
4. **Un pilotage par les factures** : le tableau de bord actuel suit les factures de NOVELLAN ligne par ligne, sans indicateur d'usage, de qualité ni de résultat ; les indicateurs sont dispersés et les gains (temps de conseiller libéré, baisse de la fréquentation) ne sont pas mesurés. D'où l'aveu de Mme ORSEMBAUT : on ne sait dire ni ce que coûte un parcours, ni ce qu'il rapporte.

**Trois leviers d'optimisation** (0,5 pt) parmi, en écartant la coupe uniforme de cinq points que suggère M. CORLÉVAN, qui contredirait l'objectif de parcours numériques complets :
1. **Réduire les abandons de parcours** : simplifier l'étape des pièces justificatives (dépôt depuis le téléphone, réutilisation des pièces déjà détenues dans la gestion électronique des documents, reprise du parcours par un conseiller) ; comme la facture de la banque en ligne ne dépend pas de l'usage, chaque souscription menée en ligne fait baisser son coût unitaire.
2. **Réduire les appels liés à l'application** : analyser leurs motifs dans l'outil du centre de relation client, corriger les irritants les plus fréquents, ajouter une aide dans l'application et porter auprès de NOVELLAN des demandes d'évolution priorisées par ces données ; le temps des 60 conseillers du centre est libéré pour le conseil.
3. **Rendre la facture de NOVELLAN lisible et pilotable** : obtenir du groupement une décomposition de la facture par service, avec des indicateurs d'usage, pour rapprocher chaque coût de ce qu'il produit et défendre au conseil de NOVELLAN les projets qui servent le plan.
4. **Rationaliser les dépenses propres à la banque** : outils loués en ligne (3 M€) en double, tableurs, maintenance de l'outil de 2012, pour réorienter une part du fonctionnement vers les projets.
5. **Mesurer les gains du canal** : temps de conseiller libéré, souscriptions en ligne, pour que le ratio se lise au regard de ce qu'il rapporte.

**Le tableau de bord** (1,5 pt) : un **tableau de bord** réunit un petit nombre d'indicateurs reliés aux objectifs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe, pour décider et non pour décrire ; celui du canal numérique, inspiré du tableau de bord équilibré adapté au SI, met en regard les coûts, la performance et la qualité de service (F09 § 4 ; F08 § 3). Trois indicateurs (0,5 pt chacun) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Coût de la banque en ligne par client actif en ligne** (coût) | facture annuelle de NOVELLAN pour la banque en ligne et l'application / nombre moyen de clients particuliers actifs sur l'application chaque mois (définition unique du client actif, question 2.2) | factures de NOVELLAN (direction financière) ; statistiques de l'application | trimestrielle, en cumul annuel | en baisse chaque année : baisse d'au moins 10 % d'ici fin 2030 par rapport à la mesure de 2028, à facture constante, par la hausse de l'usage | financier |
| **Taux d'abandon des parcours de souscription en ligne** (performance) | parcours de souscription commencés et non terminés / parcours commencés × 100, détaillé par étape du parcours | statistiques des parcours de l'application (NOVELLAN) | mensuelle | au plus 45 % fin 2029 (65 % en 2027), en commençant par l'étape des pièces justificatives | processus |
| **Appels liés à l'application pour 1 000 clients actifs en ligne** (qualité de service) | appels reçus par le centre de relation client classés « application » / nombre de clients particuliers actifs sur l'application × 1 000 | outil de suivi des demandes du centre de relation client (catégorie « application » à fiabiliser) ; statistiques de l'application | mensuelle | baisse d'un quart d'ici fin 2029 par rapport à 2027 (8 000 appels par mois), soit un retour au niveau de 2026 (6 000) à usage constant | client |

Ces trois indicateurs se lisent ensemble : un coût par client en baisse n'est un progrès que si les abandons et les appels baissent aussi. Le tableau de bord est présenté chaque trimestre au comité de direction, avec un responsable par indicateur (direction financière, direction du marché des particuliers, responsable du centre de relation client), un seuil d'alerte et l'action prévue en cas d'écart à la cible ; il complète le suivi des factures sans le remplacer.

**Réponses tolérées**
- Part des souscriptions de produits simples faites entièrement en ligne (12 % en 2027) comme indicateur de performance, avec une cible justifiée.
- Note de l'application (au moins 4 sur 5) ou disponibilité de la banque en ligne (au moins 99,7 %) comme indicateur de qualité de service, s'il porte ses cinq champs.
- Ratio des dépenses du SI rapportées au produit net bancaire comme indicateur de coût, s'il est accompagné d'un indicateur rapporté à l'usage ou au résultat.
- Axe « client » pour le taux d'abandon, ou axe « processus » pour les appels, s'il est justifié.
- Indicateur ESG intégré en complément (par exemple, part des clients accompagnés dans l'usage de l'application), s'il est relié au plan.

**Erreurs fréquentes**
- *Indicateurs génériques, sans cible ni source* (`ET-18`, `JUR-A02`) — « satisfaction » ou « performance du site » sans formule.
- *Pilotage réduit au ratio et à une coupe uniforme* (`JUR-T03`) — le ratio se lit avec prudence et se rapproche de ce que le canal produit.
- *Repère sectoriel lu comme une norme* — il est fictif et dépend du périmètre (F09 § 7).
- *Tableau de bord limité aux coûts ou aux indicateurs techniques* (`ET-18`) — il doit équilibrer coûts, performance et qualité de service.
- *Analyse d'écarts, coût complet d'un produit bancaire ou calcul actualisé* — exclus par l'énoncé.
- *Niveaux de service contractuels de NOVELLAN discutés* — objet du dossier 1, hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué aux SI : structure des dépenses, fonctionnement et projets, ratio de cadrage, benchmark fictif | méthode | F09 § 2 et 7 | notion de cours |
| Tableau de bord SI, tableau de bord équilibré, indicateur à cinq champs | définitions et méthode | F09 § 4 ; F08 § 3 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les critères de l'audit du centre de relation client | `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 2,5 |
| 3.2 Des cryptoactifs dans l'offre de la banque ? | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 1,5 |
| 3.3 Après la panne du 14 septembre 2028 : ce que les textes et la norme apportent | `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3 |
| 3.4 Surveiller les outils de la banque et préparer la reprise | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3,5 |
| 3.5 Un système d'information sobre, fidèle aux valeurs coopératives | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (critère d'audit, apports et limites des cryptoactifs, MiCA et ISO 22739, règlement et norme, DORA, ISO/IEC 27001:2022, violation de données au sens du RGPD, journalisation et centre de supervision, PCA et PRA, durée d'interruption et perte de données admissibles, sobriété et Green IT) environ 2,5 points (la moitié des items 3.1-1, 3.2-2, 3.3-1, 3.3-2, 3.3-4, 3.3-5, 3.4 a-1, 3.4 a-2, 3.4 b-1 et 3.5-1) ; analyse des annexes et recommandations environ 11,5 points, soit environ 82 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Les critères de l'audit du centre de relation client (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. » (critères d'audit, points de contrôle, preuves ; conformité au RGPD : registre, délégué à la protection des données, prestataires ; piste d'audit). Limites : ni démarche complète de la mission, ni facteurs de succès de l'audit, ni constat ou diagnostic rédigé, ni note de synthèse ; aucun audit légal ; aucun test technique de sécurité.

**Annexes mobilisées** : annexe 3.1 (lettre de mission, note de la responsable du centre, avis de la déléguée à la protection des données), annexe 3.6 (RGPD) et annexe 1.1 (centre de relation client de 60 conseillers, téléphonie et outil de suivi des demandes loués en ligne, nombreux tableurs, premier et deuxième objectifs de « Proches et engagés 2032 »).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Critère d'audit défini (référence fixée à l'avance, au regard de laquelle l'auditeur apprécie une situation : objectif de service, règle interne, norme ou texte) et distingué du point de contrôle (ce que l'on vérifie) et de la preuve (l'élément vérifiable qui fonde la conclusion) ; critères rattachés aux quatre attentes de la lettre de mission | 0,5 |
| 2 | Efficacité : point de contrôle tiré de l'annexe (82 % des appels décrochés pour un objectif de 90 %, attente de plus de dix minutes le lundi matin, rappel promis sous 24 heures et jamais mesuré) et preuve à rechercher (statistiques horodatées de la téléphonie sur une période, rapprochement des messages laissés et des rappels faits) | 0,5 |
| 3 | Fiabilité : point de contrôle (le taux de « 95 % des demandes traitées en 48 heures » n'est calculé que sur deux tiers des demandes ; un tiers suivi dans des tableurs à numérotation propre) et preuve (taux recalculé sur l'ensemble des demandes, outil et tableurs, rapprochement des volumes de contacts et de demandes, règle de calcul écrite) | 0,5 |
| 4 | Sécurité : point de contrôle (identification des appelants par le seul nom et la date de naissance, 14 fraudes par modification du numéro de téléphone, faux conseillers bien renseignés, tableurs et enregistrements largement accessibles) et preuve (procédure d'identification écrite, examen des 14 dossiers, échantillon de modifications de coordonnées, droits d'accès au disque partagé et aux enregistrements, traces d'accès) | 0,5 |
| 5 | Conformité au RGPD : point de contrôle (registre incomplet, enregistrements conservés sans limite, contrat de l'éditeur jamais examiné, hébergement « en Europe » et assistance hors de l'Union) et preuve (registre, durées de conservation fixées et purges effectives, contrat de l'éditeur et ses clauses sur les données, pays d'hébergement et accès de l'assistance attestés) | 0,5 |

Les items 2 à 5 rémunèrent chacun un critère appliqué (point de contrôle tiré de l'annexe et preuve). Un critère sans fait de l'annexe ou sans preuve vérifiable vaut au plus la moitié de l'item.

**Réponse attendue**

Un **critère d'audit** est la référence, fixée avant les travaux, au regard de laquelle l'auditeur apprécie une situation : un objectif de service, une règle interne, une norme, un texte. Il doit être explicite et mesurable, et accepté par l'audité. Pour chaque critère, l'auditeur retient des **points de contrôle**, c'est-à-dire ce qu'il vérifie, et recherche des **preuves**, c'est-à-dire des éléments vérifiables (données, documents, traces, échantillons) qui fondent sa conclusion (F10 § 0 et § 1.1). La lettre de mission du conseil d'administration fixe quatre attentes : le service promis aux clients, la fiabilité des chiffres présentés au comité de direction, la protection contre la fraude et la protection des données personnelles. Elles correspondent aux quatre critères demandés (item 1).

| Critère | Ce que le critère exige au centre | Point de contrôle tiré de l'annexe 3.1 | Preuve à rechercher |
|---|---|---|---|
| **Efficacité** (item 2) | le centre tient la promesse de service faite aux clients et l'objectif qu'il s'est fixé | **taux d'appels décrochés** : 82 % de janvier à septembre 2028, pour un objectif de 90 % ; attente moyenne de trois minutes, mais plus de dix minutes le lundi matin ; **rappel sous 24 heures** promis sur le site, jamais mesuré, noté sur papier ou dans un tableur | statistiques horodatées de la téléphonie (appels reçus, décrochés, abandonnés, par jour et par tranche horaire) sur une période significative ; rapprochement d'un échantillon de messages laissés et des rappels effectivement passés, avec leurs dates et heures ; comparaison avec les effectifs présents par tranche horaire |
| **Fiabilité** (item 3) | les chiffres produits sont exhaustifs, exacts et vérifiables | le **taux de « 95 % des demandes traitées en 48 heures »** du rapport mensuel n'est calculé que sur les demandes de l'outil, soit environ deux tiers des 150 000 demandes annuelles ; le dernier tiers, souvent le plus complexe, est suivi dans des tableurs tenus par chaque équipe, avec leur propre numérotation | taux recalculé par l'auditeur sur l'ensemble des demandes (outil et tableurs) d'un mois donné ; rapprochement entre les contacts traités et les demandes ouvertes ; règle de calcul écrite de l'indicateur (début, fin, exclusions) ; piste d'audit d'une demande, de son ouverture à sa clôture (F10 § 3.2) |
| **Sécurité** (item 4) | l'identité de l'appelant est vérifiée avant toute opération sensible et les informations des clients sont protégées (confidentialité, intégrité, traçabilité) | **identification par le seul nom et la date de naissance**, que les fraudeurs trouvent sur les réseaux sociaux : 14 modifications frauduleuses du numéro de téléphone suivies de virements, environ 0,3 M€ de pertes ; une soixantaine de clients appelés par de **faux conseillers** qui connaissaient leurs dernières demandes ; **tableurs** sur un disque partagé accessible à tout le siège ; **enregistrements** fournis à un conseiller sur simple demande orale | procédure écrite d'identification et de modification des coordonnées (contre-appel, question supplémentaire, confirmation par la banque en ligne) ; examen des 14 dossiers de fraude ; échantillon de modifications de numéros de téléphone ; liste des personnes qui accèdent au disque partagé et aux enregistrements ; traces des consultations et des extractions, pour rechercher l'origine des informations des faux conseillers |
| **Conformité au RGPD** (item 5) | les traitements sont inscrits au registre, limités à leur finalité, conservés pour une durée définie et confiés à des prestataires encadrés par contrat (annexe 3.6) | le **registre** ignore l'enregistrement des appels et les tableurs ; **aucune durée de conservation** : environ quatre millions d'enregistrements gardés sans limite ; le **contrat de l'éditeur** n'a jamais été vu par la déléguée à la protection des données ; l'éditeur annonce un hébergement « en Europe » et une assistance installée **hors de l'Union**, sans que le contrat précise le pays d'hébergement ni les accès de l'assistance | fiches du registre (finalité, données, destinataires, durée de conservation, mesures de sécurité) ; règle de conservation adoptée et preuve des suppressions effectives ; contrat de l'éditeur et ses clauses relatives aux données (instructions, sécurité, sort des données en fin de contrat, accès depuis l'étranger) ; attestation du pays d'hébergement ; avis écrit de la déléguée à la protection des données |

Les quatre critères se recoupent : la fraude au faux conseiller est un risque de sécurité, mais aussi, si les informations venaient des tableurs, une violation de données ; un indicateur fiable est la condition pour juger l'efficacité. L'audit portera sur le centre et ses outils, sans test technique de sécurité ; les constats seront rédigés après les travaux.

**Réponses tolérées**
- Autres points de contrôle tirés de l'annexe, s'ils sont reliés au bon critère : attente du lundi matin (efficacité) ; numérotations multiples des tableurs (fiabilité) ; écoute des enregistrements par les superviseurs sans règle d'accès (sécurité ou RGPD) ; usage des enregistrements au-delà de la formation et de la preuve (RGPD).
- Efficience mentionnée en plus des quatre critères (moyens mis en œuvre au regard du service rendu), sans être exigée.
- Preuves formulées comme des diligences (entretien, observation d'appels, revue documentaire, analyse de données sur un échantillon), si chacune est rattachée à un point de contrôle.
- Critère de conformité au RGPD illustré par le rôle de la déléguée à la protection des données (associée, informée, avis écrit).

**Erreurs fréquentes**
- *Critères récités sans application* au centre de relation client (« l'audit vérifiera l'efficacité ») ou points de contrôle sans preuve vérifiable (`JUR-T01`, `ET-39`).
- *Démarche complète de la mission*, facteurs de succès de l'audit ou constats rédigés à la place des critères demandés (`JUR-T07`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Test technique de sécurité proposé comme preuve* — hors programme.
- *Dérive vers le droit des données personnelles* (droits des personnes, base légale, pouvoirs de l'autorité de contrôle) — non attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, critères de performance et de conformité | critère, point de contrôle, preuve ; efficacité, fiabilité, sécurité, conformité ; piste d'audit | F10 § 0, § 1.1 et § 3.2 | notion de cours |
| RGPD | registre des traitements, durée de conservation, prestataires, délégué à la protection des données, transferts hors de l'Union en principe | `rgpd` ; F15 § 1, § 2, § 5 et § 7 | applicable depuis le 25/05/2018 |

---

### 3.2 – Des cryptoactifs dans l'offre de la banque ? (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations » ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO ». Limites : aucun cryptoactif à classer dans une catégorie juridique ; aucune analyse juridique ; aucune obligation de vigilance sur l'origine des fonds ; aucun développement de chaîne de blocs ; ni typologie des applications, ni comparaison avec une base centralisée.

**Annexes mobilisées** : annexe 3.2 (note de la directrice du marché des particuliers, trois options, positions), annexe 3.6 (MiCA, ISO 22739:2024) et annexe 1.1 (deuxième et quatrième objectifs de « Proches et engagés 2032 », banque coopérative et sociétaires, NOVELLAN qui fournit l'application).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Opportunités et risques des trois options, pour les clients et pour la banque, appréciés à partir de l'annexe (35 M€ virés par environ 7 000 clients, une quarantaine de fraudes ; volatilité ; conservation des clés ; dépendance envers KRYVALE et NOVELLAN ; compétences absentes et deux ans de projet pour l'offre propre ; valeurs coopératives), y compris l'empreinte énergétique (preuve de travail très consommatrice, preuve d'enjeu bien plus sobre) | 0,5 |
| 2 | MiCA en principe : ce qu'il encadre (offre au public, jetons stables, agrément et règles des prestataires) appliqué aux options (KRYVALE agréé ; vérification de l'agrément comme message de prévention ; ancien statut français clos depuis le 01/07/2026 ; banque qui peut fournir ces services après notification) et ce qu'il ne fait pas (il ne supprime ni la volatilité ni les pertes) ; ISO 22739 : vocabulaire commun, non norme d'exigences | 0,5 |
| 3 | Recommandation motivée (par exemple l'option 2 encadrée et complétée par la prévention de l'option 1 : plafond par client, information sur les risques, choix des cryptoactifs proposés en écartant ceux validés par preuve de travail, conditions posées à KRYVALE ; option 3 écartée) | 0,5 |

**Réponse attendue**

*Les trois options* (item 1)

| Option | Opportunités | Risques et limites |
|---|---|---|
| **1. Refuser et prévenir** | cohérente avec la prudence d'une banque coopérative et avec la question de la présidente sur les placements spéculatifs ; aucun risque de conservation ni de dépendance ; coût faible ; la prévention protège les clients contre les fausses plateformes (une quarantaine de fraudes, environ 1 M€ perdus en 2027) ; aucune énergie consommée du fait de la banque | les 7 000 clients et les 35 M€ virés en 2027, deux fois plus qu'en 2025, continuent de partir vers d'autres plateformes, parfois frauduleuses ; la banque n'accompagne pas les « nouveaux usages » comme le veut le deuxième objectif ; risque de perdre la relation avec les clients de moins de 40 ans (70 % de ces clients) ; l'empreinte énergétique n'est pas évitée, seulement déplacée hors de la banque |
| **2. Offre de KRYVALE en marque blanche** | les clients achètent depuis l'application de leur banque, auprès d'un prestataire agréé, plutôt que sur des plateformes inconnues ; la banque peut plafonner le montant par client et garde la relation ; mise en service rapide (six mois après l'adaptation de l'application) ; revenu tiré des frais ; NOVELLAN peut mutualiser l'adaptation avec deux autres banques | les clients restent exposés à la **volatilité** et peuvent perdre leur mise ; **KRYVALE conserve les clés** : la banque dépend de la sécurité et de la solidité d'un prestataire qu'elle ne maîtrise pas (« celui qui garde les clés garde le risque »), alors que les clients verront l'offre sous les couleurs d'ESCAVELLE : en cas d'incident, c'est sa réputation qui est atteinte ; dépendance envers NOVELLAN pour l'application ; plusieurs cryptoactifs proposés reposent sur la **preuve de travail**, très consommatrice d'énergie, en contradiction avec le quatrième objectif ; question des valeurs coopératives posée par le conseil |
| **3. Offre propre avec NOVELLAN** | maîtrise du choix des cryptoactifs (par exemple les seuls cryptoactifs validés par **preuve d'enjeu**, bien plus sobre en énergie) et de toute la relation ; aucune dépendance envers un prestataire de cryptoactifs ; offre éventuellement partagée avec les autres banques du groupement | **deux ans de projet**, **aucune compétence** ni à la DSI ni chez NOVELLAN (« un métier que personne ne connaît ») ; la banque porterait elle-même le risque de **conservation des clés** et de cyberattaque sur un métier nouveau ; coût et charge pour une DSI déjà sollicitée ; risque de lancer trop tard une offre moins bonne que celle d'un spécialiste |

L'empreinte énergétique d'un cryptoactif dépend de son mécanisme de validation : la preuve de travail repose sur des calculs très coûteux en énergie, la preuve d'enjeu consomme beaucoup moins (F11 § 1 et § 2.3). C'est une réponse à la présidente : une offre peut se limiter aux cryptoactifs les plus sobres.

*Ce que MiCA encadre et ce qu'apporte ISO 22739, en principe* (item 2)

- Le **règlement MiCA**, applicable depuis le 30 décembre 2024, encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les **prestataires de services sur cryptoactifs** (conservation, échange, plateforme de négociation), qui doivent être **agréés** et respecter des règles de conduite, de gouvernance et de protection des avoirs de leurs clients (annexe 3.6 ; F11 § 3.1). Appliqué aux options :
  - **option 2** : l'agrément de KRYVALE dans un État membre de l'Union apporte des garanties sur sa gouvernance et sur la protection des avoirs des clients ; la banque doit néanmoins vérifier cet agrément et en suivre le maintien, et exiger de KRYVALE des engagements de sécurité et d'information en cas d'incident ;
  - **option 1** : vérifier qu'un prestataire est agréé selon le règlement devient un message de prévention simple, puisque l'ancien statut français n'existe plus depuis le 1er juillet 2026 : une plateforme qui s'en réclame n'est pas autorisée à exercer ;
  - **option 3** : ESCAVELLE, établissement de crédit, pourrait fournir ces services après une simple notification à son autorité de surveillance (annexe 3.6), sans agrément distinct ; cette facilité ne lui donne ni les compétences ni la maîtrise des risques de conservation qui lui manquent.
- Le règlement ne garantit pas la valeur des cryptoactifs : il protège contre les prestataires non autorisés et organise la transparence, pas contre la volatilité ni contre une fausse plateforme qui exerce sans agrément. Il ne dit pas non plus si une banque coopérative doit proposer ces placements : c'est une décision de la banque.
- La **norme ISO 22739:2024** n'impose rien : c'est un **vocabulaire** commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton). Elle aide la banque à parler le même langage que KRYVALE et NOVELLAN, à rédiger ses demandes et à former les conseillers ; elle ne permet aucune reconnaissance formelle d'une offre.

*Recommandation* (item 3)

Je recommande l'**option 2, encadrée**, et associée à la **prévention de l'option 1** :
- l'offre répond à un usage réel (35 M€ virés en 2027) et protège mieux les clients que leur départ vers des plateformes parfois frauduleuses, ce qui sert le deuxième objectif (« accompagner… en les protégeant ») ;
- conditions : un **plafond** par client et une information claire sur les risques avant tout achat ; une offre limitée aux cryptoactifs les moins consommateurs d'énergie, en demandant à KRYVALE d'écarter ceux validés par preuve de travail, pour répondre à la présidente et au quatrième objectif ; vérification de l'agrément et engagements écrits de KRYVALE sur la sécurité des clés, l'information en cas d'incident et la sortie de l'offre ; formation des conseillers ; décision présentée au conseil d'administration au regard des valeurs coopératives ;
- l'**option 3** est écartée à ce stade : deux ans de projet et des compétences absentes pour porter soi-même le risque des clés.

**Réponses tolérées**
- Option 1 recommandée, si le candidat la justifie par les valeurs coopératives, le refus de proposer un placement spéculatif et l'absence de maîtrise des clés, et s'il en indique la limite (les clients partent quand même).
- Option 3 envisagée à terme, après un essai de l'option 2 et la constitution de compétences, avec le groupement.
- Mention du règlement DORA pour KRYVALE, prestataire de services sur cryptoactifs également soumis à ses exigences de résilience, ou comme prestataire informatique de la banque, sans développement.
- Opportunités et risques présentés par partie prenante (clients, banque, sociétaires) plutôt que par option, si les trois options sont évaluées.

**Erreurs fréquentes**
- *Opportunités sans risques* ou l'inverse ; énergie oubliée alors que la présidente la demande (`ET-19`).
- *Règlement sur les cryptoactifs présenté comme régissant les règles des comptes et les impôts* sur ces actifs, ou comme garantissant leur valeur (`ET-35`).
- *Ancien statut français des prestataires présenté comme en vigueur* après le 01/07/2026.
- *ISO 22739 présentée comme une norme d'exigences ou permettant une reconnaissance formelle* : c'est un vocabulaire.
- *Classement d'un cryptoactif dans une catégorie juridique*, *analyse juridique de l'agrément* ou *fonctionnement technique d'une chaîne de blocs développé* — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| MiCA | offre au public, jetons stables, agrément et règles des prestataires ; notification pour un établissement de crédit ; fin de la période transitoire des anciens prestataires français le 01/07/2026 | `mica` ; F11 § 3.1 ; `commun/fiches/sapin2_lcbft_mica.md` § 3.3 et § 3.4 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| Limites des cryptoactifs | volatilité, conservation des clés, énergie selon le mécanisme de validation | F11 § 1 et § 2.3 | notion de cours |

---

### 3.3 – Après la panne du 14 septembre 2028 : ce que les textes et la norme apportent (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (ISO/IEC 27001:2022 et son système de management, RGPD : sécurité et notification d'une violation, DORA ; distinction norme, référentiel et solution). Limites : aucun assujettissement à déterminer ; aucune démarche de reconnaissance formelle d'une norme ; aucune sanction ; aucun délai de déclaration autre que ceux de l'annexe 3.6 ; aucune analyse juridique ; ni analyse d'impact, ni Cyber Resilience Act.

**Annexes mobilisées** : annexe 3.3 (chronologie, conséquences, note du responsable de la sécurité du SI), annexe 3.6 (DORA, ISO/IEC 27001:2022, RGPD) et annexe 1.1 (établissement de crédit, NOVELLAN qui fournit le socle bancaire, la banque en ligne et l'application aux cinq banques, troisième objectif de « Proches et engagés 2032 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Règlement et norme distingués (DORA et le RGPD : règlements européens obligatoires, d'application directe ; ISO/IEC 27001:2022 : norme volontaire qui propose un cadre de management) ; risques révélés par la panne identifiés (incident non géré ni déclaré, dépendance envers NOVELLAN mal encadrée, sécurité non pilotée, données de clients exposées) | 0,5 |
| 2 | DORA en principe, appliqué : gestion du risque informatique, gestion, classification et notification des incidents majeurs à l'autorité compétente, gestion des risques liés aux prestataires tiers (registre, exigences dans les contrats), tests de résilience ; la banque reste responsable même quand l'incident vient de NOVELLAN | 0,5 |
| 3 | Action au titre de DORA (procédure interne de gestion et de déclaration des incidents ; registre complet des prestataires informatiques avec les fonctions qui en dépendent ; exigences à négocier avec NOVELLAN et les quatre autres banques : information sans délai, participation aux essais des mises à jour) | 0,5 |
| 4 | ISO/IEC 27001:2022 en principe, appliquée (système de management : engagement de la direction, appréciation et traitement des risques, responsabilités, amélioration continue ; mesures de l'annexe A sur les fournisseurs, les incidents, la journalisation) et action (relancer le projet de 2026, porté par le comité de direction, sans démarche de reconnaissance formelle) | 0,5 |
| 5 | RGPD en principe, appliqué : l'exposition des soldes et des opérations d'environ 1 500 clients à d'autres clients est une violation de données personnelles (atteinte à la confidentialité) ; notification à l'autorité de contrôle dans les 72 heures si elle présente un risque, information des clients si le risque est élevé, registre des violations ; le directeur général informé le lendemain soir et la déléguée quatre jours après : délai compromis | 0,5 |
| 6 | Action au titre du RGPD (procédure de violation intégrée à la procédure d'incident : déléguée alertée dès la détection, appréciation du risque, notification, information des clients, registre ; obligation pour NOVELLAN d'informer la banque sans délai) et articulation des trois cadres (une seule procédure d'incident, plusieurs destinataires) | 0,5 |

**Réponse attendue**

*Règlement et norme, et risques révélés par la panne* (item 1)

Un **règlement européen** s'impose de plein droit, sans transposition, à ceux qu'il vise : c'est le cas de **DORA**, dont relève ESCAVELLE en tant qu'établissement de crédit (annexe 3.6), et du **RGPD**, qui protège les données des clients, des sociétaires et des salariés. Une **norme**, comme **ISO/IEC 27001:2022**, est un document volontaire, élaboré par consensus, qui propose une méthode reconnue : elle ne s'impose que si l'organisation choisit de l'appliquer, mais elle aide à satisfaire les exigences des règlements (F12 § 2 ; erreurs types ET-01). La panne du 14 septembre révèle quatre risques :
- un **incident non géré** : personne n'était chargé d'apprécier sa gravité, d'alerter la direction, de prévenir la déléguée ni d'informer l'autorité de surveillance ; la banque a appris la panne par les réseaux sociaux ;
- une **dépendance mal encadrée** envers NOVELLAN : mise à jour installée en même temps dans les deux centres de données, premier message aux banques trois heures et demie après le début de la panne, convention de 2015 muette sur l'information des banques et sur les essais, liste des prestataires incomplète ;
- une **sécurité non pilotée** : projet de système de management resté à l'ébauche ;
- des **données de clients exposées** pendant une heure.

*DORA* (items 2 et 3)

**Ce que le règlement impose, en principe** (item 2) : DORA, applicable depuis le 17 janvier 2025, impose aux entités financières cinq ensembles d'exigences (annexe 3.6 ; F12 § 7) : un cadre de **gestion du risque lié aux technologies de l'information** ; la **gestion, la classification et la notification** à l'autorité compétente des **incidents majeurs** liés à ces technologies ; des **tests de résilience opérationnelle numérique** ; la **gestion des risques liés aux prestataires tiers** de services informatiques, avec un registre de ces prestataires et des exigences dans les contrats ; le **partage d'informations**. Appliqué au cas : une indisponibilité de neuf heures de la banque en ligne et des virements, qui touche les clients des cinq banques et s'accompagne d'une exposition de données, doit être classée selon les critères prévus par le règlement et, si elle est majeure, notifiée à l'autorité compétente ; or rien n'était prévu. Le recours à NOVELLAN ne transfère pas la responsabilité : ESCAVELLE reste responsable de la maîtrise de ses risques, y compris de ceux qui naissent chez son prestataire, d'où l'importance du registre et des contrats.

**Action proposée** (item 3) :
- une **procédure interne de gestion et de déclaration des incidents**, approuvée par le comité de direction : détection (y compris par les réseaux sociaux et le centre de relation client), critères de classification, personnes à alerter et dans quel ordre (direction générale, responsable de la sécurité, déléguée à la protection des données, communication), décision de notifier l'autorité compétente, retour d'expérience ;
- un **registre complet des prestataires informatiques**, qui ajoute l'éditeur de la téléphonie et de l'outil de suivi des demandes, le prestataire de maintenance de la gestion électronique des documents et celui des automates, et indique pour chacun les fonctions de la banque qui en dépendent ;
- des **exigences à porter avec les quatre autres banques** dans la convention avec NOVELLAN : information des banques sans délai en cas d'incident, déploiement progressif et essais des mises à jour auxquels les banques participent, tests communs (question 3.4).

*ISO/IEC 27001:2022* (item 4)

**Ce que la norme apporte** : un **système de management de la sécurité de l'information** fondé sur l'engagement de la direction, un périmètre, l'**appréciation et le traitement des risques**, des responsabilités définies, la mesure des résultats et l'**amélioration continue** ; son annexe A propose 93 mesures, dont des mesures relatives aux **fournisseurs**, à la **gestion des incidents** et à la **journalisation** (annexe 3.6 ; F12 § 2). Le projet de 2026 n'en a gardé que la forme : une politique et un périmètre, sans appréciation des risques, sans plan de traitement, sans responsable, sans présentation au comité de direction. La norme aurait conduit à identifier la dépendance envers NOVELLAN comme un risque majeur et à prévoir la gestion des incidents.

**Action proposée** : relancer le système de management, **porté par le comité de direction** : désigner son responsable, conduire l'appréciation des risques en y intégrant NOVELLAN, l'éditeur des outils du centre et les autres prestataires, adopter un plan de traitement priorisé (gestion des incidents, journalisation, exigences envers les fournisseurs), faire chaque année une revue de direction et tirer le retour d'expérience de la panne. La norme sert de cadre, sans démarche de reconnaissance formelle ; elle structure aussi la réponse aux exigences de DORA.

*RGPD* (items 5 et 6)

**Ce que le règlement impose, en principe** (item 5) : pendant une heure, environ 1 500 clients ont vu les soldes et les dernières opérations d'autres clients de la banque : c'est une **violation de données personnelles**, une atteinte à leur confidentialité (F15 § 6). ESCAVELLE, qui décide de ces traitements, doit la **notifier à l'autorité de contrôle dans les 72 heures** si elle présente un risque pour les personnes, **informer les clients concernés** si le risque est élevé, ce que la nature des données (soldes, opérations) rend plausible, et la consigner dans le **registre des violations**, même sans notification (annexe 3.6). NOVELLAN, qui traite ces données pour son compte, doit l'en informer sans tarder. Or le directeur général a appris l'exposition le vendredi 15 au soir, par un client, et la déléguée à la protection des données le lundi 18 septembre, soit quatre jours après : le délai de 72 heures était compromis faute d'organisation.

**Action proposée** (item 6) : intégrer à la procédure d'incident une **procédure de violation de données** : alerte immédiate de la déléguée à la protection des données dès qu'un incident peut toucher des données personnelles, appréciation du risque avec elle, décision de notifier, message aux clients concernés, tenue du registre des violations ; prévoir dans la convention avec NOVELLAN son obligation d'informer la banque sans délai de toute violation. Un même incident peut ainsi relever de **DORA** (incident majeur) et du **RGPD** (violation de données) : une seule procédure de gestion d'incident, avec plusieurs destinataires, évite de traiter deux fois le même événement ou d'en oublier un volet (F15 § 6).

**Réponses tolérées**
- Mention d'ISO 22301:2019 pour la continuité, ou du lien avec la question 3.4 (tests), sans développement.
- Action au titre de DORA centrée sur un seul des volets (incidents ou prestataires), si elle est précise et justifiée par l'annexe.
- Appréciation argumentée du risque de la violation (par exemple information des clients jugée nécessaire, ou non, selon les données vues), si la notification à l'autorité de contrôle est discutée au regard du risque.
- Présentation en tableau (cadre, nature, apport ou exigence, application, action).

**Erreurs fréquentes**
- *Norme, règlement et solution confondus* : « appliquer la norme DORA », « ISO 27001 obligatoire pour les banques », « installer ISO 27001 » (`ET-01`, `JUR-S06`).
- *Nature du règlement sur la résilience opérationnelle mal énoncée* : présenté comme un texte qui attendrait une loi française, alors qu'il s'applique directement ; ou assujettissement de la banque discuté alors que l'annexe le donne.
- *RGPD confondu avec un texte de cybersécurité* : la violation de données n'est pas l'incident majeur, même si un événement peut relever des deux (`ET-10`, par analogie).
- *Délai de notification au titre de DORA inventé*, sanction citée ou démarche de reconnaissance formelle de la norme décrite — non attendus.
- *Responsabilité reportée sur NOVELLAN* : la banque reste responsable de la maîtrise de ses risques et de la notification de la violation (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| DORA | règlement d'application directe ; cinq ensembles d'exigences : risque informatique, incidents, tests, prestataires tiers, partage d'informations | `dora` ; F12 § 7 et § 5 | applicable depuis le 17/01/2025 |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| RGPD | violation de données, notification dans les 72 heures si risque, information des personnes si risque élevé, registre des violations, prestataire qui traite pour le compte de la banque | `rgpd` ; F15 § 5 et § 6 | applicable depuis le 25/05/2018 |
| Gestion d'incident | détection, qualification, alerte, retour d'expérience ; notifications à distinguer | F12 § 5 | notion de cours |

---

### 3.4 – Surveiller les outils de la banque et préparer la reprise (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) » (journalisation et centre de supervision en principe ; PCA distinct du PRA ; durée maximale d'interruption et perte de données maximale admissibles ; tests). Limites : aucun paramétrage d'équipement, aucune mise en œuvre technique ni expertise des infrastructures ; aucun test technique de sécurité ; ni gestion des identités et des accès, ni plan complet de continuité ou de reprise à rédiger, ni politique de sécurité ou rôles des acteurs, ni architecture de confiance.

**Annexes mobilisées** : annexe 3.4 (note du responsable de la sécurité du SI, extrait du plan de continuité de 2019), annexe 3.3 (panne du 14 septembre, rôle du centre de relation client ce jour-là), annexe 3.6 (DORA, ISO 22301:2019) et annexe 1.1 (outils exploités par ESCAVELLE, petite salle informatique du siège, NOVELLAN et ses deux centres de données, DSI de 45 personnes, troisième objectif de « Proches et engagés 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Journalisation définie (enregistrement horodaté des connexions, consultations, modifications et actions d'administration) et appliquée aux outils propres : consultations de la gestion électronique des documents enregistrées, durée de conservation des journaux fixée, journaux de la téléphonie et de l'outil de suivi obtenus de l'éditeur ; examen régulier et alertes sur des événements anormaux (connexion nocturne du prestataire de maintenance, extraction massive, écoute d'enregistrements) | 0,5 |
| a-2 | Centre de supervision de la sécurité défini (organisation, équipe, processus et outils qui surveillent en continu, détectent, qualifient et traitent les alertes : une solution, non une norme) ; option réaliste pour ESCAVELLE, qui ne peut pas ouvrir le sien : extension du centre de NOVELLAN aux outils propres en service mutualisé, ou prestataire spécialisé, avec ses conditions | 0,5 |
| a-3 | Partage de la surveillance avec NOVELLAN : répartition écrite de qui surveille quoi, alertes concernant ESCAVELLE transmises en temps réel à un correspondant désigné et à une astreinte, rapport mensuel remplacé par une synthèse utile, échange d'informations sur les menaces (faux conseillers, fausses plateformes) | 0,5 |
| b-1 | PCA et PRA distingués en une phrase (maintenir les activités essentielles pendant la crise, éventuellement en mode dégradé ; rétablir le SI et revenir à la normale) ; durée maximale d'interruption admissible et perte de données maximale admissible définies et distinguées | 0,5 |
| b-2 | Valeurs fixées et justifiées pour la téléphonie (interruption d'une heure au plus pendant les heures d'ouverture ; perte de quelques heures d'historique acceptable) et pour l'outil d'instruction des crédits (interruption d'un jour ouvré ; perte d'une journée, couverte par la sauvegarde de la nuit, à condition de l'avoir restaurée pour essai) | 0,5 |
| b-3 | Valeurs fixées et justifiées pour la gestion électronique des documents (interruption d'un jour ouvré au plus ; perte de données quasi nulle, au plus une heure, car les pièces sont rendues aux clients après numérisation : la sauvegarde hebdomadaire expose plusieurs jours de documents) ; durée et perte présentées comme indépendantes l'une de l'autre | 0,5 |
| b-4 | Deux exercices ou tests à mener avec NOVELLAN, justifiés par l'annexe : exercice de crise commun sur le scénario du 14 septembre ; essai de bascule ou de retour à la version précédente d'une mise à jour, auquel la banque participe en vérifiant ses parcours | 0,5 |

**Réponse attendue**

*3.4 a) – Les dispositifs de surveillance*

**Journalisation et examen des journaux des outils propres** (a-1). La **journalisation** consiste à enregistrer, de façon horodatée et protégée contre la modification, les événements d'un système : connexions, consultations, modifications de données, actions d'administration. Elle sert la **traçabilité**, quatrième critère de la sécurité avec la disponibilité, l'intégrité et la confidentialité (F12 § 1), mais elle ne protège que si les journaux sont **examinés**. Chez ESCAVELLE, les journaux de l'outil d'instruction des crédits et de la gestion électronique des documents sont conservés trente jours et jamais lus ; la gestion électronique des documents n'enregistre même pas les consultations ; les journaux des outils loués ne sont disponibles que sur demande. Je propose :
- de **compléter la journalisation** : enregistrer les consultations de documents dans la gestion électronique des documents ; obtenir de l'éditeur de la téléphonie et de l'outil de suivi un accès régulier aux journaux (connexions, exports, écoutes d'enregistrements) ; fixer une durée de conservation des journaux proportionnée, plus longue que trente jours pour permettre l'analyse d'un incident découvert tard ;
- de les **examiner** : rassembler ces journaux et définir des événements qui déclenchent une alerte, par exemple une connexion d'un prestataire en dehors de toute intervention prévue (le compte de maintenance de la gestion électronique des documents s'est connecté la nuit pendant trois mois sans que personne le voie), une extraction massive de demandes ou d'enregistrements (une piste pour les faux conseillers bien renseignés de l'annexe 3.1), un nombre anormal de modifications de coordonnées ; prévoir une revue mensuelle des événements par le responsable de la sécurité.

**Centre de supervision de la sécurité** (a-2). Un **centre de supervision de la sécurité** est une organisation (une équipe, des processus et des outils de collecte et de corrélation des journaux) qui surveille en continu le SI, détecte les événements suspects, les qualifie et déclenche la réponse ; c'est une **solution**, non une norme ni un référentiel. ESCAVELLE ne peut pas ouvrir seule un centre ouvert jour et nuit et personne, à la DSI, n'est chargé de la surveillance. Deux voies réalistes :
- **étendre le centre de NOVELLAN aux outils propres** des banques, en service mutualisé : il connaît déjà le socle et le poste de travail, verrait l'ensemble du parcours d'un client et répartirait le coût entre les cinq banques ; condition : un périmètre et des engagements écrits (outils surveillés, délais de traitement des alertes, destinataires) ;
- ou confier la surveillance des outils propres à un prestataire spécialisé, au prix d'une coordination avec NOVELLAN.
Dans les deux cas, ESCAVELLE désigne en interne la personne qui reçoit les alertes et décide, et une astreinte en dehors des heures ouvrées.

**Partage de la surveillance avec NOVELLAN** (a-3). La surveillance est aujourd'hui coupée en deux : NOVELLAN voit le socle, personne ne voit le reste, et la banque ne reçoit qu'un rapport mensuel de quarante pages que personne ne lit. Je propose :
- une **répartition écrite** de qui surveille quoi, entre NOVELLAN, ESCAVELLE et l'éditeur des outils loués ;
- la **transmission en temps réel** des alertes qui concernent ESCAVELLE à un correspondant désigné et à l'astreinte, avec des contacts tenus à jour ;
- le remplacement du rapport mensuel par une **synthèse courte** (alertes, incidents, actions en cours) examinée par le responsable de la sécurité ;
- l'**échange d'informations sur les menaces** observées par les cinq banques (faux conseillers, fausses plateformes, tentatives de fraude au centre), dans l'esprit du partage d'informations prévu par DORA (annexe 3.6).

*3.4 b) – Les dispositifs de résilience*

**PCA et PRA** (b-1). Le **plan de continuité d'activité** (PCA) organise le maintien des activités essentielles pendant la crise, éventuellement en mode dégradé, tandis que le **plan de reprise d'activité** (PRA) organise le rétablissement du système d'information et le retour à la normale après l'incident (F12 § 4). La **durée maximale d'interruption admissible** est le temps au-delà duquel l'arrêt d'un service devient inacceptable pour l'activité ; la **perte de données maximale admissible** est la quantité de données, exprimée en durée depuis la dernière sauvegarde exploitable, que l'on accepte de perdre. Les deux se fixent séparément, à partir des conséquences de l'arrêt sur l'activité, et dimensionnent les moyens de secours et de sauvegarde.

**Valeurs proposées** (b-2 et b-3) :

| Service | Durée maximale d'interruption admissible | Perte de données maximale admissible | Justification tirée des annexes |
|---|---|---|---|
| **Téléphonie du centre de relation client** (b-2) | **1 heure** au plus pendant les heures d'ouverture | **quelques heures** (par exemple 4 heures) pour l'historique des appels et les enregistrements ; la configuration de l'accueil téléphonique doit être restaurable | environ 3 000 appels par jour d'ouverture, dont des clients qui signalent une fraude ou la perte de leur carte ; le 14 septembre, le centre a été le canal de secours de la banque en ligne (environ 12 000 appels) ; un arrêt coupe les clients de toute aide à distance ; en revanche, perdre quelques heures d'historique n'empêche pas de servir les clients ; le plan de 2019 ne prévoit rien, la téléphonie étant louée depuis 2021 : mode dégradé à prévoir avec l'éditeur (renvoi vers un numéro de secours ou vers les agences, message d'information) |
| **Outil d'instruction des crédits immobiliers** (b-2) | **1 jour ouvré** | **1 jour** : la sauvegarde de chaque nuit suffit, à condition d'être restaurée pour essai | environ 9 000 dossiers par an, soit environ 35 par jour ouvré ; clients et courtiers attendent une réponse rapide : un arrêt d'une journée retarde quelques dizaines de dossiers sans compromettre les engagements, au-delà de deux jours les offres prennent du retard ; une journée de saisie perdue se ressaisit à partir des pièces conservées dans la gestion électronique des documents ; mais la sauvegarde n'a jamais été restaurée pour essai et le serveur de secours de 2019 n'a jamais été éprouvé |
| **Gestion électronique des documents** (b-3) | **1 jour ouvré** au plus (pas plus que l'outil d'instruction des crédits, qui en dépend) | **quasi nulle : 1 heure au plus** | environ 5 000 documents numérisés chaque jour en agence ; les pièces remises par les clients leur sont rendues après numérisation : un document perdu ne peut être reconstitué qu'en le redemandant au client ; avec une sauvegarde chaque semaine, une panne peut faire perdre plusieurs jours de documents, soit des dizaines de milliers ; il faut une sauvegarde au fil de l'eau ou une copie sur un second site ; la consultation peut, elle, attendre quelques heures |

La gestion électronique des documents montre que les deux valeurs sont indépendantes : une interruption d'une journée est tolérable, mais presque aucune perte de données ne l'est. Les valeurs proposées doivent être validées par les directions concernées (centre de relation client, crédits), puis éprouvées par des tests.

**Deux exercices ou tests à mener avec NOVELLAN** (b-4) :
1. **Un exercice de crise commun**, chaque année, sur le scénario du 14 septembre : indisponibilité de la banque en ligne et de l'application à la suite d'une mise à jour, avec exposition de données. Il réunit les cellules de crise de NOVELLAN et d'ESCAVELLE, dont la liste des membres est à refaire (six des neuf personnes de 2019 sont parties ; aucun exercice depuis 2021), et met à l'épreuve la chaîne d'alerte, la décision de notifier (question 3.3), la communication aux clients et sur les réseaux sociaux, le renfort du centre de relation client et des agences, puis le retour d'expérience.
2. **Un essai de reprise auquel la banque participe** : lors de la bascule annuelle d'un centre de données vers l'autre, des utilisateurs d'ESCAVELLE vérifient leurs propres parcours (connexion à la banque en ligne, virement, poste de travail des conseillers) et mesurent le temps réel de reprise ; l'essai comprend aussi le **retour à la version précédente** d'une mise à jour et son **déploiement progressif**, un centre puis l'autre, puisque la bascule n'aurait servi à rien le 14 septembre. Ces essais s'inscrivent dans les tests de résilience opérationnelle numérique demandés par DORA (annexe 3.6) et dans la logique des exercices réguliers d'ISO 22301:2019.

**Réponses tolérées**
- Autres valeurs, si elles sont justifiées par les faits de l'annexe et cohérentes entre elles (par exemple une perte admissible de quelques heures pour l'outil d'instruction des crédits ; une interruption de quelques heures pour la gestion électronique des documents ; une perte d'une heure pour la téléphonie). Une perte admissible d'une semaine pour la gestion électronique des documents n'est pas acceptée.
- Sigles RTO et RPO employés, s'ils sont définis sans inversion.
- Deuxième exercice remplacé par un essai de restauration des sauvegardes ou de mode dégradé des agences sans réseau, conduit avec NOVELLAN (le poste de travail des conseillers dépend de ses centres de données).
- Centre de supervision propre à ESCAVELLE, s'il est justifié et si sa limite (coût, personnel jour et nuit) est discutée.

**Erreurs fréquentes**
- *PCA et PRA confondus*, ou PRA réduit à « la partie informatique » du PCA (`ET-02`, `JUR-S02`).
- *Durée d'interruption et perte de données inversées* ou fixées sans justification par l'activité (`ET-03`).
- *Résilience réduite aux sauvegardes*, sans exercices ni organisation de crise (`JUR-S08`).
- *Centre de supervision présenté comme une norme* ou comme un produit qui suffit à lui seul (`ET-01`).
- *Paramétrage d'équipement, test technique de sécurité ou gestion détaillée des identités proposés* — hors du champ de la question (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Surveillance | traçabilité, journalisation, centre de supervision en principe, gestion d'incident | F12 § 1, § 5 et § 0 (4.2.d) | notion de cours |
| PCA, PRA, durée maximale d'interruption et perte de données admissibles | définitions, tests, sauvegardes restaurées | F12 § 4 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité, exercices réguliers | `iso_22301_2019` ; F12 § 4 | en vigueur |
| DORA | tests de résilience opérationnelle numérique, partage d'informations | `dora` ; F12 § 7 | applicable depuis le 17/01/2025 |

---

### 3.5 – Un système d'information sobre, fidèle aux valeurs coopératives (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » (sobriété numérique distincte du Green IT et de la simple économie d'énergie ; durée de vie, réemploi, virtualisation, écoconception, usages ; cinq actions sur trois domaines au moins). Limites : aucun calcul d'empreinte ; aucun chiffre d'étude nationale sur l'empreinte du numérique ; aucune norme environnementale exigée pour elle-même ; ni gouvernance de la responsabilité sociétale, ni mesure d'impact, ni état de durabilité.

**Annexes mobilisées** : annexe 3.5 (note du responsable de la responsabilité sociétale, positions, inventaire), annexe 3.6 (RGESN, loi REEN) et annexe 1.1 (820 salariés, 58 agences, 65 % des clients particuliers actifs sur l'application chaque mois, petite salle informatique du siège, NOVELLAN et ses deux centres de données, quatrième objectif de « Proches et engagés 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Sobriété numérique (questionner le besoin : renoncer, dimensionner au juste besoin) et Green IT (réduire l'empreinte du SI lui-même sur tout le cycle de vie : équipements, hébergement, logiciels, usages) distingués, et distingués de la seule économie d'énergie ; application aux positions de l'annexe (« éteindre les écrans », équipements changés tous les quatre ans) | 0,5 |
| 2 | Bonne pratique « équipements et cycle de vie » (allonger la durée de vie des postes et des portables, réemploi ou reconditionnement au lieu de la collecte, un seul écran quand le second n'est pas utile) avec effet (moins de fabrication, premier poste de l'empreinte des terminaux ; cohérence avec le conseil donné aux sociétaires) et limite | 0,5 |
| 3 | Deuxième bonne pratique, par exemple les automates (veille et écran éteint hors service, remplacement de 2029 limité aux appareils en fin de vie, critères de durabilité et de réparabilité) avec effet et limite (service jour et nuit dans les communes sans agence, contrat de maintenance) | 0,5 |
| 4 | Bonne pratique « écoconception de l'application » d'après le RGESN (application allégée, vidéo supprimée, mises à jour regroupées, compatibilité avec les téléphones anciens) avec effet (données et énergie, téléphones des clients gardés plus longtemps, clients âgés qui ne reviennent pas au guichet) et limite (décision partagée avec les quatre autres banques, sécurité des téléphones anciens) | 0,5 |
| 5 | Bonne pratique « mutualisation et hébergement » (consolider et virtualiser les serveurs de la salle du siège, retirer le tiers peu ou pas utilisé, ou héberger les outils propres dans les centres de données mutualisés de NOVELLAN) avec effet et limite (dépendance accrue envers NOVELLAN, migration de l'outil de 2012, empreinte déplacée) | 0,5 |
| 6 | Bonne pratique « impressions » (relevé électronique proposé à chaque client, papier maintenu pour qui le souhaite, signature électronique des contrats en agence, imprimantes partagées au lieu de 400 imprimantes individuelles) avec effet et limite (clients éloignés du numérique, liberté de choix, empreinte non nulle du numérique) | 0,5 |
| 7 | Au moins trois domaines couverts ; pratique par laquelle commencer désignée et justifiée (par exemple la durée de vie des équipements : premier poste de l'empreinte, décision qui ne dépend que de la banque, cohérence avec les valeurs coopératives), en lien avec le RGESN et la loi REEN cités en principe | 0,5 |

Les items 2 à 6 rémunèrent cinq bonnes pratiques appliquées, dans n'importe quel ordre, chacune avec son effet attendu et une limite ; deux pratiques d'un même domaine sont acceptées si trois domaines au moins sont couverts au total.

**Réponse attendue**

*Sobriété numérique et Green IT* (item 1)

La **sobriété numérique** consiste à questionner d'abord le **besoin** : renoncer à un équipement, à une fonctionnalité ou à un usage qui n'apporte pas assez, et dimensionner au juste besoin. Le **Green IT** vise à **réduire l'empreinte du système d'information lui-même**, sur tout le cycle de vie des équipements et des services (fabrication, usage, fin de vie) : achats, durée de vie, hébergement, écoconception des logiciels, usages. Ni l'une ni l'autre ne se réduisent à une **économie d'énergie** : la fabrication des équipements pèse le plus dans l'empreinte des terminaux (F14 § 1 et § 3). L'administrateur a raison de douter : « éteindre les écrans la nuit » réduit un peu la consommation d'électricité, mais ne touche ni au nombre d'écrans (deux par poste), ni au renouvellement de tous les postes tous les quatre ans, que relève la présidente. Une sobriété « fidèle aux valeurs coopératives » commence par faire durer, mutualiser et ne garder que l'utile, sans exclure les clients.

*Cinq bonnes pratiques Green IT* (items 2 à 6)

| Domaine | Bonne pratique | Effet attendu | Limite |
|---|---|---|---|
| **Équipements des agences et cycle de vie** (item 2) | allonger la durée de vie des quelque 800 postes fixes et 300 portables, par exemple de quatre à six ans, en renouvelant au cas par cas plutôt que par lots complets ; confier les postes retirés à une filière de réemploi ou de reconditionnement (dons à des associations du territoire, revente) plutôt qu'à un collecteur de déchets ; un seul écran là où le second n'est pas utile | environ un tiers de postes achetés en moins chaque année, donc moins d'émissions et de ressources liées à leur fabrication ; la banque applique à elle-même le conseil qu'elle donne à ses sociétaires ; le poste de travail étant fourni depuis les centres de données de NOVELLAN, un poste ancien suffit souvent | pannes plus fréquentes et maintenance à prévoir ; compatibilité avec les évolutions du poste de travail fourni par NOVELLAN et avec les mises à jour de sécurité ; certains métiers ont besoin de deux écrans |
| **Équipements : les automates** (item 3) | mettre les automates en veille hors des heures de service quand c'est possible et éteindre l'écran d'accueil animé ; limiter le remplacement de 2029 aux automates en fin de vie, en exigeant du nouveau modèle des critères de durabilité, de réparabilité et de consommation | moins d'électricité consommée jour et nuit ; surtout, une centaine d'appareils lourds qui ne sont pas tous fabriqués à nouveau | les automates des communes sans agence rendent un service de proximité, parfois la nuit (premier objectif) ; le contrat de maintenance et la sécurité des appareils anciens peuvent imposer certains remplacements |
| **Écoconception de l'application** (item 4) | demander à NOVELLAN, avec les quatre autres banques, une application allégée selon le RGESN (annexe 3.6) : supprimer la vidéo de la page d'accueil, réduire les 300 Mo à télécharger, regrouper les mises à jour hebdomadaires, garder l'application utilisable sur des téléphones anciens | moins de données transférées et stockées ; les clients gardent leur téléphone plus longtemps, ce qui réduit la fabrication de nouveaux appareils ; les clients âgés ne reviennent plus au guichet pour un simple virement (inclusion, premier objectif) | ESCAVELLE ne décide pas seule : toute évolution se décide entre les cinq banques ; un téléphone très ancien n'a plus de mises à jour de sécurité, ce qui fixe une limite ; la refonte a un coût |
| **Mutualisation et hébergement** (item 5) | consolider la salle informatique du siège : virtualiser les serveurs, retirer le tiers de serveurs peu ou pas utilisés, puis étudier l'hébergement de l'outil d'instruction des crédits, de la gestion électronique des documents et de l'intranet dans les centres de données mutualisés de NOVELLAN, plus efficaces qu'une petite salle à la climatisation d'origine | moins de serveurs à fabriquer, alimenter et refroidir ; meilleur taux d'utilisation des équipements ; la consolidation facilite aussi la sauvegarde et la reprise (question 3.4) | dépendance accrue envers NOVELLAN, alors que le troisième objectif veut reprendre la maîtrise du SI ; migration délicate de l'outil développé en 2012 ; l'empreinte est déplacée chez NOVELLAN, pas supprimée, et doit être connue |
| **Impressions** (item 6) | proposer le relevé électronique à chaque client concerné, en maintenant le papier pour qui le souhaite, plutôt que de l'envoyer à environ 40 % des clients qui ne l'ont pas choisi ; signature électronique des contrats en agence ; imprimantes partagées par agence à la place d'environ 400 imprimantes individuelles ; impression recto verso | une part importante des quelque 6 millions de pages par an évitée, avec le papier, l'encre, l'acheminement des relevés et des centaines d'imprimantes en moins à fabriquer et à entretenir | des clients éloignés du numérique ou attachés au papier doivent garder ce choix (valeurs coopératives) ; la signature électronique suppose un outil fiable et des agents formés ; un document électronique a aussi une empreinte, plus faible |

*Par quoi commencer* (item 7)

Je commencerais par **l'allongement de la durée de vie des équipements** : la fabrication est le premier poste de l'empreinte des terminaux ; la décision ne dépend que d'ESCAVELLE et peut s'appliquer dès le prochain renouvellement ; elle répond directement à la présidente, qui relève la contradiction entre le conseil donné aux sociétaires et la pratique de la banque. L'écoconception de l'application, qui dépend des cinq banques, se prépare en parallèle, et la sobriété des impressions se fait en préservant le choix des clients. Ces pratiques reprennent les axes de la loi REEN (limiter le renouvellement des équipements, écoconcevoir les services numériques, des centres de données moins énergivores) et les critères du RGESN, cités en principe (annexe 3.6).

**Réponses tolérées**
- Autres bonnes pratiques justifiées par l'annexe : achats responsables (critères de durabilité et de réparabilité dans les achats de postes et d'automates) ; sensibilisation des salariés ; purge des données et des documents inutiles ; extinction automatique des postes la nuit, présentée comme un geste d'efficacité et non comme toute la sobriété.
- Durée de vie cible de cinq ans ou plus, si elle est justifiée ; ordre de grandeur des achats évités exprimé qualitativement.
- Première pratique différente (impressions ou consolidation de la salle du siège), si le choix est justifié par l'annexe et par la facilité de mise en œuvre.
- Distinction complétée par l'IT for green (le numérique au service de la réduction de l'empreinte de la banque), sans être exigée.

**Erreurs fréquentes**
- *Sobriété confondue avec la seule économie d'énergie* ou avec le Green IT (`ET-12`).
- *Empreinte réduite à l'électricité*, fabrication des équipements oubliée (`ET-38`).
- *Gestes des utilisateurs seuls*, sans leviers sur les équipements, l'hébergement ou l'application ; pratiques sans effet ni limite (`JUR-T01`).
- *Chiffre d'étude nationale ou calcul d'empreinte introduits* sans source dans l'énoncé — non attendus.
- *Dématérialisation imposée à tous les clients*, sans égard pour l'inclusion et les valeurs coopératives.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT et sobriété | distinction, actions par domaine, fabrication dominante pour les terminaux | F14 § 1 et § 3 | notion de cours |
| RGESN | écoconception des services numériques, compatibilité avec des équipements anciens | `rgesn_2024` ; F14 § 2 | en vigueur (version 2, 17/05/2024) |
| Loi REEN | limiter le renouvellement des terminaux, écoconception, centres de données | `loi_reen` ; F14 § 2 | en vigueur |
| Cloud et centres de données | mutualisation, empreinte déplacée vers le fournisseur | F14 § 5 | notion de cours |
