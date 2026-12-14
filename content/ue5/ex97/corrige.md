# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 97 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et SAM ; § 5, maturité numérique ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 2, gouvernance et management ; § 3, COBIT 2019 ; § 6, comitologie), F03 architecture et urbanisation (§ 1, urbanisation ; § 3, interopérabilité et API ; § 6, architecture cible), F13 intelligence artificielle (§ 1, typologie ; § 2, effets sur les métiers ; § 3, risques ; § 4, gouvernance de l'IA ; § 5, AI Act), F04 ESN et contrats (§ 3, niveaux de service ; § 4, clauses d'audit et de réversibilité ; § 5, gouvernance de la relation ; § 6, risques de la relation), F05 projets et changement (§ 1, acteurs ; § 6, qualité et recette), F06 connaissances (§ 1, connaissances tacites et explicites et modèle SECI ; § 2, dispositif, gouvernance et appropriation), F09 performance du SI (indicateurs à cinq champs), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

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
