# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 72 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F09 performance du SI (§ 2, contrôle de gestion du SI ; § 4, tableau de bord), F10 audit et fiabilisation (§ 1, démarche et livrables ; § 2, contrôles préventifs et détectifs ; § 3.1, habilitations), F12 sécurité et résilience (§ 1, CID et PSSI ; § 2, ISO/IEC 27001:2022 ; § 3, IAM ; § 4, PCA, PRA, RTO et RPO ; § 5, menaces), F13 intelligence artificielle (§ 1, typologie ; § 2, IA en cybersécurité ; § 3, risques ; § 5, AI Act), F14 numérique responsable (§ 1, empreinte ; § 2, loi REEN et RGESN ; § 3, Green IT, IT for green et sobriété ; § 5, centres de données et achats), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les coûts et la performance du système d'information des usines | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord ; `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| 3.2 L'audit des licences des logiciels | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ; `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| 3.3 Les risques du système d'information industriel et la détection par l'IA | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3 |
| 3.4 La sécurité des ateliers, les identités et la continuité du MES de Valcor | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ; `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3 |
| 3.5 Les salles informatiques et la stratégie SI responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ; `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements | 3 |
| **Dossier 3 – Piloter, auditer, sécuriser et rendre plus sobre le système d'information du groupe** |  | **13** |

Répartition indicative : connaissances (équilibre d'un tableau de bord du SI, démarche d'audit, apports de l'IA à la détection, politique de sécurité, PCA et PRA, Green IT, IT for green et sobriété : items 3.1 b-1, 3.2 a-1, 3.3 b-1, 3.4 a-1, 3.4 b-2 et 3.5 a-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – Les coûts et la performance du système d'information des usines (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord » ; `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) ». Limites : les ratios sont donnés et se lisent ; aucune analyse d'écarts, aucun calcul actualisé ; ni coût total de possession, ni retour sur investissement, ni refacturation interne, ni ratio du budget du SI au chiffre d'affaires à commenter.

**Annexes mobilisées** : annexe 3.1 (tableau par usine, budget par nature, commentaires) et annexe 1.1 (effectif par site, dépenses du SI de 6,4 M€, organisation du groupe).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois constats appuyés sur les chiffres de l'annexe 3.1 : le coût par salarié ne dit pas la performance (Brassignac, Portugal, Valcor), une dépense éclatée et en partie hors de la DSI groupe, un pilotage par nature qui ne voit ni les usines, ni le service, ni les risques | 0,5 |
| a-2 | Trois leviers d'optimisation concrets, chacun relié à un constat (support mutualisé aux heures de production, portefeuille d'applications et achats de logiciels, pilotage par usine et par service) | 0,5 |
| b-1 | Ce qu'un tableau de bord du SI équilibre (coûts, performance et qualité du service, risques, lien avec « Cadences 2030 ») ; indicateurs de coût et de disponibilité complets, suivis par usine | 0,5 |
| b-2 | Indicateurs de délai de résolution et de risque complets ; cibles cohérentes avec l'annexe ; la totalité des points est accordée si la formule et la cible sont justes, même si la source ou la fréquence est moins précise | 0,5 |

**Réponse attendue**

*3.1 a) – Trois constats et trois leviers d'optimisation*

Piloter la performance du système d'information, c'est rapprocher ce qu'il coûte, ce qu'il rend aux métiers et ce qui peut l'arrêter, par entité et par service, et non par nature de dépense seulement (F09 § 2 et § 4).

**Trois constats** (a-1) :
1. **Le coût ne dit pas la performance.** Brassignac a la dépense par salarié la plus élevée (2,8 k€) et les plus mauvais résultats : 97 % de disponibilité des applications de production, 10 incidents par poste et par an, 30 h de délai moyen de résolution. L'usine portugaise dépense le moins (1,9 k€ par salarié), mais avec 98 % de disponibilité et 20 h de résolution : la dépense faible y traduit plutôt un sous-investissement. Valcor dépense 2,5 k€ par salarié et obtient les meilleurs résultats (99,5 %, 6 h), avec le seul MES du groupe. Comparer les usines au seul coût par salarié conduirait à prendre le Portugal pour modèle.
2. **Une dépense éclatée, en partie hors de la DSI groupe.** Sur 6 400 k€, 1 350 k€, environ un cinquième, sont engagés par les usines elles-mêmes (500 k€ sur 700 k€ à Brassignac, 400 k€ sur 500 k€ au Portugal). Le support y est assuré à 80 % et à 70 % par des prestataires locaux, aux heures de bureau, alors que les usines travaillent en équipes. Le groupe utilise 215 applications, dont une cinquantaine en double ; Brassignac en compte 55 pour 250 salariés, presque autant que Valcor (60 pour 560).
3. **Un pilotage aveugle.** Le comité exécutif ne reçoit qu'un budget par nature, une fois par an : il ne voit ni les usines, ni la qualité du service, ni les risques, et aucun indicateur de risque n'est suivi alors que « Cadences 2030 » fait de la cybersécurité un objectif. Le tableau par usine a été reconstitué à la main pour la première fois ; le directeur administratif et financier ne peut pas justifier les 6,4 M€ devant le conseil d'administration.

**Trois leviers d'optimisation** (a-2) :

| Levier | Constat | Contenu | Effet attendu |
|---|---|---|---|
| Mutualiser le support dans un centre de services du groupe | 1 et 2 | guichet unique et outil de gestion des incidents commun aux quatre usines ; astreinte calée sur les heures de production (nuit, week-end) ; contrats des prestataires locaux regroupés et assortis de niveaux de service | délais de résolution de Brassignac et du Portugal rapprochés de ceux de Valcor ; moins de contrats locaux à payer et à suivre |
| Rationaliser le portefeuille d'applications et les achats de logiciels | 2 | inventaire des 215 applications, suppression d'une partie de la cinquantaine de doublons ; achats de logiciels et d'abonnements validés par la DSI groupe et la direction des achats (lien avec l'audit de la question 3.2) | moins de licences et de maintenances ; dépense visible |
| Piloter par usine et par service | 3 | budget et suivi présentés par usine et par service (support, applications, infrastructures), dépenses engagées par les usines comprises, sans refacturation ; revue trimestrielle au comité exécutif avec les indicateurs de la question b | le comité exécutif arbitre sur la valeur rendue et les risques, et non sur des natures de dépense |

Conclusion : l'enjeu n'est pas de dépenser moins partout, mais de dépenser mieux là où le service est mauvais (Brassignac, Portugal), et de rendre la dépense visible.

*3.1 b) – Quatre indicateurs suivis par usine*

Un tableau de bord du SI destiné à une direction générale **équilibre** trois regards : ce que coûte le SI, ce qu'il rend aux métiers (performance et qualité du service) et les risques qu'il fait courir ; ses indicateurs, peu nombreux, sont reliés aux objectifs de la stratégie (ici « Cadences 2030 » : cadences et délais, cybersécurité) et répartis sur les axes d'un Balanced Scorecard adapté à la DSI (b-1). Chacun porte une formule, une source, une fréquence, une cible et un axe ; ici, ils sont suivis **par usine**, pour comparer.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Dépense du SI par salarié de l'usine** (b-1) | dépenses du SI de l'usine, y compris celles qu'elle engage elle-même / effectif de l'usine | contrôle de gestion : comptabilité suivie par usine, factures des usines et relevés des cartes d'achat | trimestrielle | au plus 2,5 k€ par salarié dans chaque usine en 2029, à service égal ou meilleur (2,8 k€ à Brassignac en 2026) | financier |
| **Disponibilité des applications de production pendant les heures de production** (b-1) | (heures de production − heures d'indisponibilité du PGI, du MES et des serveurs de programmes) / heures de production × 100 | supervision et registre des incidents | mensuelle | au moins 99,5 % dans chaque usine d'ici fin 2028, le niveau de Valcor (97 % à Brassignac en 2026) | processus |
| **Délai moyen de résolution des incidents qui bloquent une ligne** (b-2) | somme des durées de résolution des incidents bloquants / nombre d'incidents bloquants, de jour comme de nuit | outil de gestion des incidents commun aux quatre usines | mensuelle | au plus 4 h dans chaque usine en 2028 (30 h à Brassignac et 20 h au Portugal pour l'ensemble des incidents en 2026) | client |
| **Taux de comptes nominatifs et à jour** (b-2) | comptes actifs rattachés à une personne présente et revus dans le trimestre / comptes actifs × 100 | annuaire des comptes rapproché du registre du personnel et de la liste des intérimaires | trimestrielle | 100 % fin 2028 | gouvernance |

Le dernier indicateur répond au constat qu'aucun risque n'est suivi : il mesure une cause directe des risques de la question 3.3 et prépare l'évaluation de la cybersécurité demandée par les clients.

**Réponses tolérées**
- Autres constats justes : Brassignac qui garde depuis 2021 ses applications et son prestataire ; Valcor dont le coût s'explique par le MES ; incidents par poste deux fois plus nombreux à Brassignac qu'au siège.
- Autres leviers justes : achats groupés et standardisation des postes et des matériels ; regroupement des infrastructures (développé à la question 3.5) ; convergence des progiciels de gestion, si elle est seulement citée comme levier à long terme.
- Autres indicateurs complets : incidents par poste et par an ; part des dépenses engagées hors de la DSI groupe (cible : au plus 5 %) ; part des applications de production dont la restauration a été essayée avec succès dans l'année ; part des postes d'atelier qui reçoivent encore des mises à jour de sécurité ; satisfaction des usines ; énergie consommée par le SI (axe environnement).
- Axes nommés autrement (utilisateurs pour client ; processus pour l'indicateur de comptes), si le choix est cohérent.

**Erreurs fréquentes**
- *Le Portugal présenté comme l'usine la plus performante* parce que la moins chère par salarié, sans lire la disponibilité et les délais (`JUR-T08`).
- *Indicateurs sans cible ni source*, ou *tableau de bord limité aux indicateurs techniques ou aux coûts* (`ET-18`, `JUR-A02`).
- *Analyse d'écarts budgétaires, refacturation interne ou calcul de ratios supplémentaires* — non demandés (`JUR-T07`).
- *Leviers génériques* (« réduire les coûts », « externaliser ») sans lien avec un constat de l'annexe (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion du SI | coûts par entité et par service, dépense engagée hors de la DSI, pilotage au-delà du budget par nature | F09 § 2 | notion de cours |
| Tableau de bord du SI | équilibre coûts, performance et risques ; Balanced Scorecard (Kaplan et Norton) adapté à la DSI ; indicateurs à cinq champs | F09 § 4 | notion de cours |

---

### 3.2 – L'audit des licences des logiciels (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » ; `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI ». Limites : aucune analyse juridique des contrats de licence ; aucune écriture, aucune règle comptable, aucun audit légal ; aucune note de synthèse ni fiche de constat à rédiger.

**Annexes mobilisées** : annexe 3.2 (courrier de CALVERIX Logiciels, faits connus, mission, réactions), annexe 3.1 (1 350 k€ engagés par les usines, une cinquantaine d'applications en double) et annexe 1.1 (comité d'audit, usines, filiale portugaise, 1 300 postes dont 400 partagés).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Périmètre et objectifs de la mission, étapes (cadrage, prise de connaissance, analyse des risques, tests, restitution, suivi), livrables et échéancier tenus dans le premier trimestre 2028, avant mai | 0,5 |
| a-2 | Cartographie du processus de l'achat à la désinstallation (cinq ou six étapes, acteurs actuels) et risque principal de chaque étape, appuyé sur l'annexe | 0,5 |
| a-3 | Trois contrôles à tester, chacun rattaché à une étape, avec sa nature (préventif ou détectif) et la façon de le tester (sondage, rapprochement refait, observation) | 0,5 |
| b | Trois facteurs de succès et trois points de vigilance propres à la mission (équipe sans spécialiste du SI, usine portugaise, délai, indépendance vis-à-vis de la DSI groupe, adhésion des usines) | 0,5 |

**Réponse attendue**

*3.2 a) – La méthodologie de la mission*

Un audit du SI est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel ou de critères définis, la maîtrise d'un processus et formule des recommandations ; sa méthodologie précise le périmètre, les objectifs, les étapes, les livrables et l'échéancier (F10 § 1.2).

**Périmètre et objectifs** (a-1) :
- *Périmètre* : les quatre usines, dont l'usine de la filiale portugaise, et le siège ; tous les logiciels et abonnements, achetés par les usines ou par la DSI groupe, en priorité le logiciel de CALVERIX Logiciels (60 licences, 85 installations) et les 35 abonnements payés par carte ; postes de bureau et postes d'atelier ; le processus de l'expression du besoin à la désinstallation.
- *Objectifs* : apprécier si le groupe sait ce qu'il a acquis, ce qu'il a installé et qui l'utilise ; repérer les installations sans droit et les droits payés sans usage ; préparer le groupe à la vérification de mai 2028 ; recommander les contrôles qui manquent. Les critères sont ceux d'une gestion maîtrisée des actifs logiciels, à faire valider par le comité d'audit dans la lettre de mission, puisqu'aucune règle interne n'existe.

**Étapes, livrables et échéancier** (premier trimestre 2028, environ douze semaines) :

| Étape | Période | Contenu | Livrable |
|---|---|---|---|
| Cadrage | début janvier | mandat, périmètre, critères, équipe, calendrier | lettre de mission validée par le comité d'audit |
| Prise de connaissance | janvier | entretiens (DSI groupe, achats, directeurs d'usine, programmeurs), factures, contrats, relevés des cartes d'achat, extractions de l'inventaire, recensement d'octobre 2027 | cartographie du processus et des risques |
| Programme et tests | février | tests des trois contrôles dans les quatre usines, dont une visite au Portugal | programme de travail, feuilles de constats |
| Restitution | mars | constats validés avec les audités, recommandations hiérarchisées | rapport, note de synthèse au comité d'audit fin mars |
| Suivi | avril | plan d'action (responsable, échéance) avant la vérification de mai | plan d'action, point de suivi |

**Cartographie du processus et risques** (a-2) :

| Étape du processus | Qui agit aujourd'hui (annexe 3.2) | Risque principal |
|---|---|---|
| 1. Expression du besoin et choix du logiciel | l'usine, seule | doublons (une cinquantaine d'applications en double) ; logiciels inconnus de la DSI groupe, non maintenus ou non sécurisés |
| 2. Achat et paiement | l'usine, le revendeur portugais, les cartes d'achat | achats sans contrat ni validation (35 abonnements, environ 90 k€ par carte) ; factures qui ne détaillent pas les licences |
| 3. Enregistrement des droits acquis | personne | le groupe ne peut pas prouver ce qu'il a acheté ni à quelles conditions (par poste, par utilisateur nommé) |
| 4. Installation et attribution | les usines, les régleurs | installations au-delà des droits (85 pour 60 licences) ; logiciels installés sur des postes partagés utilisés par plusieurs personnes |
| 5. Suivi de l'utilisation et renouvellement | un outil d'inventaire qui couvre 660 postes sur 1 300 | écarts non détectés ; licences et abonnements payés sans usage ou renouvelés sans revue |
| 6. Désinstallation et récupération | personne | licences perdues (30 personnes parties encore titulaires) ; logiciels laissés sur des postes réinstallés ; abonnements qui continuent |

Les risques qui en découlent : régularisation coûteuse lors de la vérification de l'éditeur, dépenses inutiles, logiciels non maîtrisés qui fragilisent la sécurité, et arrêt de la programmation si des installations doivent être retirées dans l'urgence.

**Trois contrôles à tester** (a-3) :

| Contrôle | Étape | Nature | Comment le tester |
|---|---|---|---|
| Toute demande de logiciel ou d'abonnement est validée par la DSI groupe et la direction des achats avant la commande ; les cartes d'achat ne servent pas aux logiciels | 1 et 2 | préventif | sondage sur les commandes de logiciels de 2027 et sur les relevés des cartes d'achat des quatre usines : présence et date de la validation ; factures du revendeur portugais rapprochées des licences livrées |
| Rapprochement, chaque trimestre, des installations relevées et des droits acquis, par logiciel et par usine, et traitement des écarts | 5 | détectif | rapprochement refait par les auditeurs pour le logiciel de CALVERIX Logiciels dans deux usines, dont une hors de l'inventaire (Brassignac ou Portugal) ; observation d'un échantillon de postes d'atelier |
| Désinstallation et récupération des licences à chaque départ et à chaque remplacement de poste, attestées avant la réinstallation ou la destruction | 6 | préventif | sondage sur les départs de 2027 (liste de la direction des ressources humaines) et sur les postes remplacés : licence libérée, poste vidé, compte fermé |

Aujourd'hui, ces contrôles n'existent pas ou ne sont pas formalisés : la mission en constatera d'abord l'absence (conception), puis mesurera l'étendue des écarts par les sondages ; elle ne recense pas elle-même les licences à la place de la DSI groupe.

*3.2 b) – Facteurs de succès et points de vigilance* (b)

**Trois facteurs de succès** :
1. **Un mandat fort** : lettre de mission validée par le comité d'audit et soutenue par le directeur général, qui oblige les quatre usines et la filiale portugaise à donner accès aux factures, aux relevés des cartes d'achat et aux postes.
2. **Les compétences qui manquent** : l'équipe n'a pas de spécialiste du SI ; il faut l'adjoindre pour la durée de la mission (auditeur du SI externe, ou personne compétente extérieure à la DSI groupe), et prévoir un appui en portugais.
3. **L'adhésion des audités** : présenter la mission comme une protection du groupe avant la vérification de l'éditeur, non comme le procès de la DSI groupe ou des usines ; valider les constats avec eux et confier chaque recommandation à un responsable.

**Trois points de vigilance** :
1. **Le délai** : la mission doit être restituée fin mars pour laisser un mois d'action avant mai ; le périmètre doit être hiérarchisé (logiciel de CALVERIX Logiciels et abonnements d'abord).
2. **L'indépendance et la fiabilité des données** : la DSI groupe fournit les extractions et fait partie du processus audité ; les auditeurs vérifient l'exhaustivité de ce qu'on leur remet, sans dépendre du seul inventaire, qui ne couvre que la moitié du parc.
3. **La continuité des ateliers et la diffusion des constats** : aucune installation ne doit être retirée sans solution, sous peine d'arrêter la programmation (crainte de Mme PEYRAMONDE) ; le rapport d'audit interne reste interne et n'est pas transmis à l'éditeur ; les suites à donner à un dépassement relèvent de la direction.

**Réponses tolérées**
- Démarche en six ou sept étapes autrement nommées, si le périmètre, les livrables et l'échéancier y figurent.
- Cartographie en cinq étapes (besoin et achat regroupés), ou sous forme de schéma.
- Autres contrôles justes : registre des licences tenu par la DSI groupe et mis à jour à chaque achat ; revue annuelle des abonnements par leurs utilisateurs ; interdiction technique d'installer un logiciel sur un poste partagé sans validation.
- Autres facteurs ou points de vigilance justes : sponsor nommé au comité exécutif ; suites données aux recommandations ; risque de découvrir d'autres éditeurs dans la même situation ; charge de travail des usines pendant la mission.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, livrables ou échéancier oubliés (`JUR-A01`).
- *Analyse juridique des conditions de licence ou calcul d'une régularisation* — non demandés.
- *Audit du SI confondu avec l'audit légal des comptes*, ou recours aux normes d'exercice professionnel (`ET-34`).
- *Contrôles cités sans dire comment les tester*, ou *mesures techniques sans lien avec le processus* (`JUR-T08`).
- *Facteurs de succès génériques* (« bonne communication ») sans lien avec l'équipe, le délai et l'usine portugaise (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Démarche d'audit du SI | cadrage, prise de connaissance, analyse des risques, programme, tests, restitution, suivi ; livrables | F10 § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles préventifs et détectifs, conception puis effectivité | F10 § 2 | notion de cours |
| Facteurs de succès de l'audit | indépendance, compétences, accès aux données, adhésion, suites | F10 § 0 | notion de cours |

---

### 3.3 – Les risques du système d'information industriel et la détection par l'IA (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : aucun essai technique de sécurité, aucun paramétrage, aucun développement d'apprentissage automatique ; le RGPD et le règlement sur l'intelligence artificielle en principe, sans analyse juridique ni classement d'un système ; aucun droit du travail ; aucune analyse d'impact chiffrée.

**Annexes mobilisées** : annexe 3.3 (constats du RSSI, offre de SENTORAL Cyberdéfense, échelle), annexe 3.6 (RGPD, AI Act, ISO/IEC 27001:2022 en principe), annexe 3.4 (comptes génériques des postes partagés) et annexe 1.1 (210 machines, usines en équipes, deux premiers clients).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois risques de la nature demandée (technologique, réglementaire, éthique), formulés comme des événements redoutés et appuyés sur des faits de l'annexe | 0,5 |
| a-2 | Évaluation cohérente avec l'échelle de l'annexe 3.3 C (probabilité, gravité, criticité, niveau) et hiérarchie qui en découle | 0,5 |
| a-3 | Un traitement justifié pour chaque risque (réduire, éviter, transférer, accepter) et les mesures qui le mettent en œuvre | 0,5 |
| b-1 | Apports de l'IA à la détection (apprentissage du comportement normal, détection des écarts, surveillance continue), distinguée de l'IA générative, et apport de l'offre pour le groupe | 0,5 |
| b-2 | Limites de l'offre appuyées sur l'annexe : angles morts (machines sans journaux, comptes génériques), faux positifs, blocage automatique et disponibilité des lignes, promesse invérifiable, données du personnel | 0,5 |
| b-3 | Trois conditions de réussite et recommandation argumentée | 0,5 |

**Réponse attendue**

*3.3 a) – Trois risques du système d'information industriel*

Un risque se formule comme un **événement redouté**, avec sa cause et sa conséquence ; il s'évalue par sa probabilité et sa gravité, puis reçoit un traitement : le **réduire**, l'**éviter** en renonçant à l'activité qui le crée, le **transférer** en partie à un tiers, ou l'**accepter** en connaissance de cause (F12 § 2 ; démarche d'appréciation et de traitement des risques d'ISO/IEC 27001:2022, annexe 3.6).

| Nature | Risque (événement redouté) | Faits de l'annexe 3.3 | Probabilité | Gravité | Criticité et niveau |
|---|---|---|---|---|---|
| **Technologique** (a-1) | un rançongiciel, entré par un poste de bureau ou par un poste d'atelier qui ne reçoit plus de mises à jour, se propage par le réseau commun jusqu'aux machines et aux serveurs, et arrête une usine plusieurs jours | 120 machines sur le réseau des bureaux ; 70 commandes numériques et 150 postes d'atelier sans mises à jour ; un sous-traitant comparable arrêté trois semaines en 2027 par le même enchaînement | 3 : menace active dans le secteur, dont les causes sont présentes dans le groupe | 3 : usine à l'arrêt plus d'une journée, et nouvelles références menacées par l'évaluation des clients | **9, prioritaire** |
| **Réglementaire** (a-1) | les données de production rattachées à chaque opérateur sont collectées et conservées sans finalité définie, sans limite de durée et sans que les opérateurs le sachent : le groupe ne peut pas montrer que ce traitement respecte les principes du RGPD, ce que révélerait une réclamation d'un opérateur ou une demande de l'autorité de contrôle | temps de cycle, arrêts, pauses et rebuts enregistrés avec l'identifiant de l'opérateur depuis 2026 ; conservation sans limite ; opérateurs non informés | 2 : la collecte et la conservation non conformes sont en place, mais aucune réclamation ni demande n'est connue : une partie des causes seulement est réunie | 2 : données personnelles traitées de façon non conforme | **4, à traiter** |
| **Éthique** (a-1) | le classement hebdomadaire des opérateurs, affiché dans l'atelier, les juge sur des chiffres qui dépendent surtout de leur machine et de leur équipe : il est injuste, entame leur confiance et les pousse à ne plus déclarer arrêts et rebuts, ce qui dégrade les données dont dépend l'objectif de rebut de « Cadences 2030 » | projet de M. CARBONNEL ; machines de deux à trente ans ; opérateurs non informés | 3 : la décision est annoncée par le directeur de l'usine et toutes ses causes sont présentes (données individuelles, machines d'âges différents) | 2 : confiance du personnel entamée | **6, prioritaire** |

Hiérarchie (a-2) : le risque technologique d'abord (9), parce qu'il peut arrêter une usine et faire perdre de nouvelles références ; puis le risque éthique (6), qui peut être évité tout de suite ; enfin le risque réglementaire (4), qui se traite avec le même dispositif.

**Traitements** (a-3) :

| Risque | Traitement retenu et justification | Mesures |
|---|---|---|
| Rançongiciel propagé aux machines (9) | **réduire** : la production ne peut pas se passer du réseau, mais on peut couper le chemin de l'attaque ; le **transfert** d'une partie des conséquences financières par une cyberassurance n'est qu'un complément | cloisonner les bureaux, les ateliers et les machines, avec des échanges limités au nécessaire ; isoler les 70 machines et les 150 postes sans mises à jour jusqu'à leur remplacement ; sauvegardes hors ligne, restaurations essayées ; procédure de réponse à incident (questions 3.4 et 3.3 b) |
| Données des opérateurs (4) | **réduire** : les données de production sont utiles au pilotage, mais leur traitement doit être encadré | finalité définie (pilotage de la production, et non évaluation individuelle) ; données limitées au nécessaire (les pauses entre deux pièces le sont-elles ?) ; durée de conservation fixée ; opérateurs informés ; accès restreints ; analyse d'impact si le traitement présente un risque élevé pour les personnes, avec la personne chargée des données personnelles |
| Classement des opérateurs (6) | **éviter** : renoncer au classement individuel affiché, qui ne mesure pas ce qu'il prétend mesurer | indicateurs agrégés par ligne ou par équipe, tournés vers l'amélioration des machines et des méthodes ; règles d'usage des données de production fixées par le comité exécutif, discutées avec l'encadrement et les opérateurs |

*3.3 b) – L'offre de détection par l'IA de SENTORAL Cyberdéfense*

**Ce que l'IA apporte à la détection** (b-1) : un modèle d'**apprentissage automatique** apprend, à partir des journaux d'activité, le comportement habituel des comptes, des postes et des équipements, puis signale les écarts (analyse comportementale des utilisateurs et des équipements, outils de collecte et de corrélation des événements de sécurité augmentés par l'IA). Il repère des attaques qui ne ressemblent à rien de connu, traite des volumes qu'aucune équipe ne lit, et surveille en continu. Ce n'est pas de l'IA générative : le modèle classe et détecte, il ne produit pas de contenu (F13 § 1 et § 2). Les attaquants utilisent aussi l'IA, ce qui rend la détection plus nécessaire.

**L'apport pour le groupe** (b-1) : un RSSI seul ne peut pas surveiller quatre usines qui travaillent la nuit et le week-end ; le service donnerait une surveillance permanente et repérerait les deux scénarios des attaques de 2027 : un poste qui interroge des machines qu'il ne contacte jamais (propagation vers l'atelier), une copie massive de fichiers (vol de plans d'un client). Il fournirait aussi une capacité de détection à présenter aux clients lors de leur évaluation de 2028.

**Les limites** (b-2) :
- **Des angles morts là où le risque est le plus fort** : les machines anciennes ne produisent pas de journaux et ne sont pas couvertes ; les 400 postes d'atelier s'ouvrent avec des comptes génériques, si bien qu'une alerte ne dira pas qui a agi.
- **Les faux positifs** : les équipes de nuit et la maintenance du week-end ont des horaires « inhabituels » par nature ; pendant les trois mois d'apprentissage, une part importante des alertes sera fausse ; trop d'alertes finissent par ne plus être lues.
- **Le blocage automatique**, activé par défaut, peut isoler un poste d'atelier ou bloquer un compte en pleine production : il oppose la sécurité à la disponibilité des lignes.
- **Une promesse invérifiable** : « 99 % des attaques » ne repose sur aucune mesure présentée ; « aucune compétence interne » est contredit par les conditions (un interlocuteur joignable 24 heures sur 24 décide des actions).
- **Les données du personnel** : les journaux décrivent l'activité de tous les salariés, transmise au prestataire et conservée douze mois ; selon le RGPD, en principe, ils ne servent qu'à la sécurité, sont limités et conservés une durée définie ; ils ne doivent pas devenir un outil d'évaluation des personnes. L'AI Act impose, en principe, que le personnel qui exploite le système en ait une maîtrise suffisante.
- **Une réponse aux symptômes** : l'outil détecte, il ne supprime ni le réseau commun ni les systèmes sans mises à jour.

**Trois conditions de réussite et recommandation** (b-3) :
1. **D'abord les fondamentaux** : comptes nominatifs dans les ateliers (question 3.4), cloisonnement des réseaux, inventaire de ce que le service couvre et ne couvre pas, avec une surveillance du réseau industriel là où les machines ne produisent pas de journaux.
2. **Une organisation de la réponse** : une astreinte de la DSI groupe et un correspondant par usine ; des procédures écrites ; aucun blocage automatique sur les équipements de production, où la décision reste humaine ; un RSSI renforcé.
3. **Un cadre et une mesure** : finalité limitée à la sécurité, durée de conservation, information du personnel, restitution des données en fin de contrat ; indicateurs suivis chaque trimestre (part des fausses alertes, délai de détection, incidents détectés) ; pilote de trois mois dans une usine avant toute extension.

**Recommandation** : accepter le principe d'une détection par l'IA, mais pas l'offre en l'état : la lancer en 2028 dans une usine, sans blocage automatique dans les ateliers, une fois les comptes génériques supprimés et les réseaux cloisonnés ; l'étendre si les indicateurs du pilote sont bons. Elle complète la politique de sécurité, elle ne la remplace pas.

**Réponses tolérées**
- Probabilité 2 pour le risque technologique (criticité 6, toujours prioritaire), si le candidat s'en tient au fait que rien n'est encore survenu dans le groupe ; probabilité 3 pour le risque réglementaire (criticité 6), si le candidat considère que la situation non conforme existe déjà ; toute évaluation cohérente avec l'échelle et justifiée par un fait.
- Autres risques de la bonne nature : postes d'atelier sans mises à jour exploités par un logiciel malveillant (technologique) ; données des clients divulguées (technologique, de gravité 3) ; journaux du personnel conservés par le prestataire sans durée définie (réglementaire) ; détection par l'IA détournée vers l'évaluation des salariés (éthique).
- Traitement du classement par **réduction** (classement non affiché, par équipe), si le candidat justifie qu'il corrige le biais des machines.
- Recommandation de refus, ou d'acceptation immédiate encadrée, si elle est argumentée par les limites et les conditions.

**Erreurs fréquentes**
- *Trois risques de même nature*, ou *risque formulé comme un manque* (« pas de RSSI ») et non comme un événement redouté (`JUR-T08`).
- *Évaluation qui ne suit pas l'échelle fournie*, ou criticité sans conséquence sur la hiérarchie.
- *Analyse juridique du RGPD, classement du service au regard de l'AI Act, ou droit du travail* — hors sujet.
- *IA présentée comme une solution qui dispense des mesures de base* ; *IA générative confondue avec l'apprentissage automatique* (`ET-09`, `ET-19`).
- *Mesures techniques détaillées (paramétrage, essais techniques)* — non attendues (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie et traitement des risques | événement redouté, probabilité, gravité, options de traitement | F12 § 2 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| IA défensive | apprentissage automatique, analyse comportementale, faux positifs, explicabilité | F13 § 1 à § 3 | notion de cours |
| RGPD | finalité, minimisation, durée de conservation, sécurité, analyse d'impact, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| AI Act | approche par les risques, maîtrise de l'IA par le personnel, en principe, sans classement | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |

---

### 3.4 – La sécurité des ateliers, les identités et la continuité du MES de Valcor (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » ; `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucun paramétrage d'équipement, aucune expertise des réseaux, aucune démarche de conformité formelle à une norme ; aucun droit du travail ; aucune architecture détaillée.

**Annexes mobilisées** : annexe 3.4 (identités, règles, arrêt du MES, données pour la continuité), annexe 3.3 (réseau commun, systèmes sans mises à jour, exigences des clients), annexe 3.6 (ISO/IEC 27001:2022 en principe) et annexe 1.1 (usines en équipes, Valcor en continu, organigramme).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (objectifs CID et traçabilité, principes, organisation, règles, contrôle), appliquée aux ateliers ; deux principes justifiés par les annexes | 0,5 |
| a-2 | Deux autres principes justifiés ; l'ensemble est adapté aux ateliers (disponibilité des lignes, machines anciennes, tiers) | 0,5 |
| a-3 | Pilotage entre le siège et les usines : approbation par la direction, rôle du RSSI et autorité, instance, correspondants dans les usines, dérogations, indicateurs, contrôle | 0,5 |
| b-1 | Gestion des identités et des accès pour les quatre populations (permanents, intérimaires, postes partagés, départs), appuyée sur les constats | 0,5 |
| b-2 | PCA et PRA distingués ; mesures de continuité en mode dégradé et de reprise du MES de Valcor | 0,5 |
| b-3 | RTO et RPO chiffrés et justifiés par l'annexe 3.4 ; essais prévus | 0,5 |

**Réponse attendue**

*3.4 a) – Une politique de sécurité adaptée aux ateliers et son pilotage*

**La politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité (confidentialité, intégrité, disponibilité, traçabilité), son périmètre, ses principes, l'organisation et les rôles, les règles et le dispositif de contrôle ; elle se décline en charte d'usage et en procédures (F12 § 1). Dans les ateliers, la **disponibilité** des lignes et l'**intégrité** des programmes et des enregistrements de contrôle passent au premier plan, sans oublier la confidentialité des plans des clients (a-1).

**Quatre principes** (a-1 et a-2) :
1. **Une seule politique pour le groupe, fondée sur l'analyse des risques** : un socle commun obligatoire dans les quatre usines, filiale portugaise comprise, décliné localement ; il remplace les règles de 2019 de Valcor, celles du prestataire de Brassignac et l'absence de règles au Portugal.
2. **Cloisonner et protéger l'atelier** : les bureaux, les ateliers et les machines forment des zones séparées, entre lesquelles seuls les échanges nécessaires passent ; les équipements qui ne reçoivent plus de mises à jour sont recensés et isolés ; tout nouveau raccordement de machine est validé par la DSI groupe. Les mesures sont conçues pour ne pas arrêter les lignes (interventions programmées avec la production), ce qui répond à l'inquiétude des directeurs d'usine.
3. **Des accès nominatifs, au moindre privilège et limités dans le temps** pour tous, salariés, intérimaires et prestataires : ni compte générique pour accéder aux données, ni compte partagé d'administration (question b).
4. **Prévoir la défaillance** : sauvegardes hors ligne et restaurations essayées, plans de continuité et de reprise pour les applications critiques, à commencer par le MES de Valcor, et gestion des incidents.

**Le pilotage entre le siège et les usines** (a-3) :
- **La direction** : la politique est approuvée par le directeur général en comité exécutif et portée par le directeur (la directrice) de la transformation industrielle et numérique ; elle s'appuie sur ISO/IEC 27001:2022 comme cadre de référence (appréciation des risques, mesures, amélioration continue), sans démarche de conformité formelle à ce stade.
- **Le RSSI** : il définit la politique, coordonne et contrôle son application ; il reçoit une autorité fonctionnelle sur les usines, par mandat du directeur général, et un rattachement qui lui laisse son indépendance vis-à-vis de la DSI groupe qu'il contrôle ; il travaille aujourd'hui seul et doit être renforcé.
- **Les usines** : chaque directeur d'usine répond de l'application dans son usine, avec un correspondant sécurité (souvent le responsable maintenance ou un technicien de la DSI groupe sur place).
- **L'instance** : un comité de sécurité trimestriel (directeur de la transformation, RSSI, responsable de la DSI groupe, directeur industriel, directrice de la qualité, quatre directeurs d'usine) arbitre les priorités et les **dérogations**, écrites et limitées dans le temps.
- **La mesure et le contrôle** : indicateurs suivis par usine (taux de comptes nominatifs, restaurations réussies, équipements isolés) dans le tableau de bord du comité exécutif (question 3.1) ; contrôle par l'audit interne ; préparation des preuves demandées par AVERNYS et TORSAVEN Moteurs au premier semestre 2028.

*3.4 b) – Les identités et les accès, et la continuité du MES de Valcor*

**La gestion des identités et des accès** (IAM) organise le cycle de vie des identités (arrivée, mobilité, départ) et des droits, attribués par rôle, au moindre privilège, et revus périodiquement (F12 § 3). Aujourd'hui, 320 des 1 900 comptes actifs n'ont plus de titulaire présent (b-1).

| Population | Constat (annexe 3.4) | Dispositif |
|---|---|---|
| Salariés permanents | comptes créés usine par usine ; aucune revue | identité tirée du registre du personnel, source unique ; compte créé à l'arrivée avec un profil par métier et par usine ; authentification à plusieurs facteurs pour l'accès à distance et l'administration ; revue semestrielle des droits par les responsables |
| Intérimaires (environ 250) | comptes créés par les usines sans date de fin ; 180 comptes de missions terminées | compte demandé par le chef d'équipe, qui en répond, et créé selon le processus du groupe avec une **date de fin obligatoire**, celle de la mission, qui le désactive automatiquement ; profil limité à l'atelier |
| Postes partagés en atelier (400) | session générique ouverte en permanence, mot de passe collé sur l'écran ; matricule sans mot de passe dans le MES | le poste peut rester ouvert, mais chaque opérateur s'identifie dans les applications (MES, logiciel de programmation) par son **badge**, le même que celui qui ouvre l'atelier : badges et comptes rapprochés dans une identité unique ; plus aucun compte générique n'accède aux données |
| Départs | la DSI groupe n'est pas prévenue ; 140 comptes de salariés partis, dont 12 avec des droits d'administration ou un accès à distance ; comptes partagés des prestataires | un seul processus : le départ enregistré par la direction des ressources humaines déclenche le même jour la désactivation du compte, du badge et la récupération des licences ; nettoyage immédiat des 320 comptes, en commençant par les 12 comptes à privilèges ; accès des prestataires nominatifs, ouverts à la demande et tracés |

**PCA et PRA** (b-2) : le **plan de continuité d'activité** maintient les activités critiques pendant la crise, au besoin en mode dégradé ; le **plan de reprise d'activité** organise le rétablissement du système et le retour à la normale après le sinistre (F12 § 4). Ils découlent tous deux d'une analyse de l'impact d'un arrêt sur l'activité : à Valcor, le MES porte les ordres de fabrication, les dossiers de fabrication, les enregistrements des contrôles et l'édition des certificats, dans une usine qui travaille en continu, jusqu'à son remplacement en avril 2030.

| Plan | Mesures pour le MES de Valcor |
|---|---|
| **PCA (continuer en mode dégradé)** | à chaque équipe, impression ou copie sur un poste de secours des dossiers de fabrication des huit heures à venir ; fiches papier d'enregistrement des contrôles, ressaisies au retour du MES ; édition de secours des certificats ; procédure connue des chefs d'équipe et exercée ; astreinte de la DSI groupe la nuit et le week-end, et engagement d'intervention de l'éditeur le week-end |
| **PRA (revenir à la normale)** | serveur de secours hors de la salle de Valcor, alimenté en continu par la copie des données ; sauvegardes hors ligne et hors du site ; procédure de restauration écrite ; au moins quatre personnes formées, au lieu de deux |

**RTO et RPO justifiés** (b-3) :
- **RTO** (durée maximale d'interruption admissible) : **4 heures**. Au-delà, les expéditions du jour ne partent plus et les retards de livraison reprennent, comme en mars 2027 (trois livraisons à AVERNYS, une à TORSAVEN Moteurs) ; le mode dégradé tient une durée de poste, 8 heures, si les dossiers ont été imprimés à l'avance : il couvre largement le RTO. Le RTO est fixé à 4 heures, et non à 8, parce que le mode dégradé n'existe pas encore (dossiers non imprimés), qu'il impose des ressaisies et que les certificats sont édités par le MES : on ne parie pas la tenue des expéditions sur le papier.
- **RPO** (perte de données maximale admissible) : **15 minutes au plus**. Un enregistrement de contrôle perdu ne se reconstitue pas : les trois heures perdues en mars 2027 ont obligé à contrôler de nouveau 300 pièces. Avec une sauvegarde par nuit, la perte peut aujourd'hui atteindre une journée de production ; seule une copie continue des données vers le serveur de secours tient cet objectif.
- **Essais** : restauration complète essayée deux fois par an, et exercice annuel de mode dégradé avec une équipe ; un plan non essayé n'existe pas.

**Réponses tolérées**
- Autres principes justes : maîtrise des tiers (prestataires locaux, revendeur, constructeurs de machines) ; sensibilisation adaptée aux opérateurs et aux régleurs ; traçabilité des actions sur les programmes ; classement des données selon leur sensibilité (plans des clients).
- RSSI rattaché au directeur de la transformation ou au directeur général, si l'indépendance vis-à-vis de la DSI groupe est justifiée.
- Postes partagés : session nominative rapide par badge sur chaque poste, ou comptes nominatifs avec changement rapide d'utilisateur.
- RTO de 2 à 4 heures, ou jusqu'à 8 heures (une durée de poste) si le candidat le subordonne à un mode dégradé effectivement préparé (dossiers imprimés à chaque équipe, édition de secours des certificats) ; RPO de quelques minutes à une heure, si le candidat s'appuie sur la perte des contrôles et sur la limite des expéditions ; RPO « proche de zéro ».

**Erreurs fréquentes**
- *PCA et PRA confondus*, ou *RTO et RPO inversés ou non justifiés* (`ET-02`, `ET-03`, `JUR-S02`).
- *Politique de sécurité réduite à une charte ou à une liste de mesures techniques*, sans organisation ni pilotage (`ET-27`, `JUR-T12`).
- *RSSI présenté comme un technicien*, ou laissé sans autorité sur les usines (`ET-15`).
- *Postes partagés traités par un simple changement de mot de passe*, sans identification individuelle.
- *Paramétrage d'équipements, expertise des réseaux, démarche de conformité formelle à une norme, ou droit du travail* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| PSSI et acteurs | objectifs CID et traçabilité, principes, organisation, RSSI, correspondants | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité fondé sur l'appréciation des risques, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| IAM | cycle de vie des identités, moindre privilège, revues, authentification à plusieurs facteurs | F12 § 3 ; F10 § 3.1 | notion de cours |
| PCA, PRA, RTO, RPO | continuité en mode dégradé, reprise, objectifs de durée et de perte, essais | F12 § 4 | notion de cours |

---

### 3.5 – Les salles informatiques et la stratégie SI responsable (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » ; `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun cadre de durabilité appliqué au groupe ; la souveraineté de l'hébergement n'est pas à traiter ; aucun chiffrage des options.

**Annexes mobilisées** : annexe 3.5 (salles, équipements, options, positions), annexe 3.6 (loi REEN et RGESN), annexe 3.3 (postes d'atelier sans mises à jour) et annexe 1.1 (objectif de − 25 % d'énergie par pièce, une salle par usine, 1 300 postes).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Green IT, IT for green et sobriété numérique distingués et appliqués au cas ; trois axes d'une stratégie SI responsable, dont la gouvernance | 0,5 |
| a-2 | Réponse argumentée à l'objection de M. SAUVETERNE (et à la position de Mme VAUTRINEL) : part des salles dans l'électricité, empreinte qui ne se réduit pas à l'énergie, contribution du SI aux − 25 % | 0,5 |
| b-1 | Les trois options appréciées au regard de l'empreinte (énergie, nombre de serveurs, refroidissement, transparence, effet rebond, contraintes des ateliers) | 0,5 |
| b-2 | Trajectoire de transition en trois étapes, réaliste et compatible avec la continuité de la production | 0,5 |
| c-1 | Une bonne pratique de mutualisation et une sur le cycle de vie des équipements, appuyées sur les constats | 0,5 |
| c-2 | Troisième bonne pratique appuyée sur un constat ; attention à la tension entre durée de vie et sécurité des postes d'atelier | 0,5 |

**Réponse attendue**

*3.5 a) – Les axes d'une stratégie SI responsable*

Le **Green IT** réduit l'empreinte du système d'information lui-même : équipements, salles et centres de données, logiciels, usages. L'**IT for green** met le numérique au service de la réduction de l'empreinte de toute l'entreprise, ici la mesure de l'énergie consommée par machine et par pièce. La **sobriété numérique** interroge d'abord le besoin, avant l'efficacité : éteindre les serveurs qui ne servent plus, ne pas renouveler un poste qui fonctionne ; elle ne se réduit pas à une économie d'énergie (F14 § 3) (a-1).

**Trois axes** (a-1) :
1. **Intégrer le numérique responsable à la gouvernance du SI** : objectifs et indicateurs (énergie du SI, nombre de serveurs, durée de vie des postes) dans le tableau de bord du comité exécutif (question 3.1) ; critères environnementaux dans chaque projet et chaque achat du SI ; une instance qui en répond, puisqu'aucune n'en traite aujourd'hui. La durabilité n'est pas un ajout « pour plus tard ».
2. **Sobriété et Green IT des infrastructures et des équipements** : hébergement regroupé (question b), durée de vie allongée, réemploi, achats responsables (question c), dans l'esprit de la loi REEN (limitation du renouvellement des terminaux, centres de données moins énergivores) et, pour les services numériques que le groupe fait développer, du RGESN (annexe 3.6).
3. **IT for green** : mettre les données du système d'information au service de l'objectif de − 25 % d'énergie par pièce, en mesurant l'énergie consommée par machine et par pièce et en la rendant visible aux usines.

S'y ajoutent la sensibilisation et les compétences de la DSI groupe et des usines.

**La réponse à l'objection** (a-2) : M. SAUVETERNE a raison sur un point : les salles ne représentent qu'environ 1,5 % de l'électricité des usines (900 MWh sur environ 60 000 MWh) ; les moderniser ne fera pas gagner 25 % d'énergie par pièce. Mais :
- l'empreinte du système d'information ne se réduit pas à l'électricité des salles : la fabrication de 130 serveurs et des environ 325 postes achetés chaque année pèse lourd, et ne se voit pas sur la facture d'électricité ;
- la principale contribution du SI à l'objectif de − 25 % passe par l'IT for green : sans mesure de l'énergie par machine et par pièce, l'objectif ne peut être ni piloté ni prouvé ;
- regrouper les salles réduit aussi des risques (climatisations de 2008 et 2009, 30 serveurs inutiles) et le nombre de salles à sécuriser.
À Mme VAUTRINEL, on répond que la durabilité doit être intégrée maintenant aux choix qui engagent le groupe pour des années (hébergement, renouvellement des postes), sans quoi elle coûtera plus cher ensuite.

*3.5 b) – Les trois options d'hébergement et la trajectoire de transition*

| Option | Effet sur l'empreinte | Limites | Appréciation |
|---|---|---|---|
| 1. Moderniser les quatre salles (b-1) | énergie des salles divisée environ par deux ; de 130 à environ 50 serveurs | quatre climatisations neuves à fabriquer et à entretenir ; petites salles toujours peu efficaces à refroidir ; quatre salles à sécuriser et à renouveler | progrès réel mais limité, qui fige l'éparpillement |
| 2. Centre de données régional à faible empreinte (b-1) | de 130 à environ 35 serveurs, donc beaucoup moins de matériel à fabriquer et à renouveler ; refroidissement d'environ un quart de l'électricité au lieu de la moitié ; électricité bas carbone ; chaleur récupérée | petits locaux techniques à garder dans chaque usine pour ce qui doit fonctionner sans liaison (MES, et copie locale des programmes des ordres de fabrication en cours) ; liaisons doublées | meilleure réduction de l'empreinte, compatible avec la production |
| 3. Informatique en nuage d'un grand fournisseur (b-1) | plus de salles ni de serveurs à acheter, mais l'empreinte est déplacée chez le fournisseur et non supprimée | émissions publiées seulement au niveau mondial : le groupe ne peut ni mesurer ni piloter son empreinte ; capacités « illimitées » qui favorisent l'effet rebond ; ateliers dépendants d'une liaison internet (quatre coupures au Portugal en 2027), incompatible avec une production en continu | à réserver à des services sans contrainte d'atelier, et seulement si le fournisseur publie des données par client |

**Trajectoire recommandée, en trois étapes** (b-2) :
1. **2028 – Mesurer et sobriété immédiate** : mesurer l'énergie de chaque salle ; éteindre, après vérification, la trentaine de serveurs inutiles ; regrouper les serveurs par virtualisation dans les salles existantes ; aucun investissement lourd dans les climatisations ; critères environnementaux dans les achats.
2. **2028-2029 – Regrouper dans le centre de données régional**, usine par usine, en commençant par Brassignac (climatisation de 2008, serveurs utilisés à 10 %), puis Saint-Orbès et le Portugal, une fois sa liaison fiabilisée, et Valcor en dernier, où le MES exige la plus grande continuité ; le serveur de secours du MES (question 3.4) peut y être hébergé.
3. **2030 – Fermer les salles** : ne garder dans chaque usine qu'un petit local technique ; recourir à l'informatique en nuage pour des services de bureau, au cas par cas, si le fournisseur rend compte de leur empreinte ; revoir chaque année les indicateurs (énergie du SI, nombre de serveurs, taux d'utilisation).

*3.5 c) – Trois bonnes pratiques Green IT*

| Bonne pratique | Constat de l'annexe 3.5 | Contenu | Indicateur possible |
|---|---|---|---|
| **Mutualiser les serveurs** (c-1) | 130 serveurs utilisés à 10 à 20 % ; une trentaine ne servent plus | virtualisation et regroupement sur une plateforme commune aux quatre usines ; extinction des serveurs inutiles ; capacité dimensionnée au juste besoin | taux moyen d'utilisation des serveurs ; nombre de serveurs |
| **Allonger le cycle de vie des postes** (c-1) | postes renouvelés tous les quatre ans quel que soit leur état ; environ 325 achetés par an ; postes détruits, jamais réemployés | renouvellement selon l'état et non par lots, durée portée à six ans pour les postes de bureau, soit environ un tiers d'achats de postes de bureau en moins (environ 150 par an au lieu de 225) ; réparation, réemploi et reconditionnement plutôt que destruction ; effacement des données et filière de traitement des déchets électroniques tracée. Pour les postes d'atelier, la durée ne s'allonge que tant qu'ils reçoivent des mises à jour de sécurité (150 d'entre eux n'en reçoivent plus, annexe 3.3) | durée de vie moyenne des postes ; part des postes réemployés ou reconditionnés |
| **Acheter de façon responsable** (c-2) | aucun critère de durée de vie ni de réparabilité ; fournisseur en nuage qui ne publie que des émissions mondiales | critères de durée de garantie, de réparabilité et de reprise dans les achats de postes et de serveurs ; dans les contrats d'hébergement, efficacité du refroidissement, origine de l'électricité et données d'émissions par client | part des achats du SI qui comportent des critères environnementaux |

**Réponses tolérées**
- Autres axes justes : sensibilisation des utilisateurs et des usines ; écoconception des services numériques développés (RGESN) ; sobriété des données (purge, archivage) ; achats responsables présentés comme un axe.
- Option 1 retenue pour Valcor seulement, avec l'option 2 pour les trois autres usines, si le candidat la justifie par la continuité du MES.
- Trajectoire en trois étapes autrement découpées, si elle commence par la mesure et la sobriété et ménage la continuité des ateliers.
- Troisième bonne pratique différente : extinction des postes de bureau la nuit et le week-end ; écoconception des applications (RGESN) ; purge des données stockées.
- Durée de vie des postes de bureau portée à cinq ans, si le candidat en tire environ un cinquième d'achats de postes de bureau en moins (180 par an au lieu de 225).

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou *empreinte du SI réduite à l'électricité* (`ET-12`, `ET-38`).
- *Informatique en nuage présentée comme neutre pour l'environnement*, sans voir le déplacement de l'empreinte ni l'effet rebond.
- *Objection de M. SAUVETERNE acceptée telle quelle* (rien à faire), ou *rejetée sans voir qu'il a raison sur la part des salles* (`JUR-T03`).
- *Durabilité traitée comme un ajout marginal*, hors de la gouvernance du SI (`JUR-T11`).
- *Calcul d'empreinte, chiffres de l'étude de l'ADEME et de l'Arcep, ou souveraineté de l'hébergement développée* — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT, IT for green, sobriété | distinction et application ; mutualisation, cycle de vie, achats responsables | F14 § 3 et § 5 | notion de cours |
| Centres de données et informatique en nuage | refroidissement, énergie bas carbone, chaleur récupérée, déplacement de l'empreinte, effet rebond | F14 § 1 et § 5 | notion de cours |
| Loi REEN | limitation du renouvellement des terminaux, centres de données moins énergivores | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | écoconception des services numériques, dont l'hébergement | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
