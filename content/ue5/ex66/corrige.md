# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 66 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F03 architecture et cloud, F09 performance du SI, F10 audit et fiabilisation, F12 sécurité et résilience, F13 intelligence artificielle, F14 numérique responsable, F15 RGPD opérationnel, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les coûts de l'hébergement et le tableau de bord du système d'information | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord ; `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2,5 |
| 3.2 Le processus de publication en ligne | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ; `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 2 |
| 3.3 La panne du bouclage et l'IA face aux faux | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3 |
| 3.4 La protection des sources et la continuité des soirées électorales | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3,5 |
| 3.5 Les indicateurs environnementaux et la stratégie SI responsable | `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI ; `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale | 3 |
| **Dossier 3 – Piloter, sécuriser et rendre plus sobre le numérique du journal** |  | **14** |

Répartition indicative : connaissances (facturation à l'usage, analyse d'impact sur l'activité, IA générative et apprentissage automatique, politique de sécurité fondée sur les risques, PCA et PRA, origine de l'empreinte du numérique, sobriété et efficacité : items 3.1 a-1, 3.3 a-1, 3.3 b-1, 3.4 a-1, 3.4 b-1, 3.5 a-1 et 3.5 b-1, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Les coûts de l'hébergement et le tableau de bord du système d'information (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord » ; `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) ». Limites : aucune analyse d'écarts ; aucun calcul au-delà de la lecture d'un tableau en sommes rondes ; ni coût total de possession, ni refacturation interne, ni retour sur investissement.

**Annexes mobilisées** : annexe 3.1 (facture par poste de 2024 à 2026, visites et abonnés, ce que l'on sait de chaque poste, mesures suivies par chacun) et annexe 1.1 (0,6 M€ d'hébergement en nuage sur 3,4 M€ de dépenses du SI, organigramme).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Facturation à l'usage expliquée (coût variable, qui suit les ressources réservées ou consommées et non les besoins) et ses conséquences sur le pilotage (suivi fréquent, ressources rattachées à des responsables, arbitrage entre coût, performance et risque) ; constat qu'à VALBRUNE MÉDIAS la facture est payée sans être pilotée | 0,5 |
| a-2 | Causes tirées du tableau : facture doublée quand l'audience croît d'un tiers ; vidéos (× 4) et environnements de test (× 3), 180 k€ des 300 k€ de hausse ; calcul fixe utilisé à 20 % ; sauvegardes de tout ; aucune gouvernance de la facture | 0,5 |
| a-3 | Trois leviers d'optimisation, chacun avec un responsable nommé dans l'organisation du cas | 0,5 |
| b-1 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés à un constat de l'annexe | 0,5 |
| b-2 | Deux autres indicateurs complets ; équilibre performance, risques et coûts justifié (le destinataire et le rythme de présentation sont valorisés, non exigés) | 0,5 |

**Réponse attendue**

*3.1 a) – La facturation à l'usage, les causes de la hausse et trois leviers*

**La facturation à l'usage** (a-1) : l'informatique en nuage transforme une dépense d'investissement, décidée une fois et amortie, en une dépense de fonctionnement **variable**, facturée chaque mois selon les ressources **réservées ou consommées** (capacité de calcul, volume stocké, données transférées). Elle apporte l'élasticité, mais le coût ne suit plus une décision : il suit des usages et des oublis (une ressource allumée et inutile se paie tous les mois). Piloter ces coûts suppose donc un suivi **fréquent** (mensuel, voire continu), des ressources **rattachées** à un projet et à un responsable, des règles d'usage (extinction, durée de conservation) et un **arbitrage explicite** entre le coût, la performance et le risque (F03 § 5 ; F09 § 2).

Application : à VALBRUNE MÉDIAS, la facture est **payée sans être pilotée** : une ligne par poste, aucun rattachement aux projets, aucun responsable, un seul point par an au budget, ni la DSI ni l'équipe produit ne la voient. Personne ne peut donc expliquer la hausse à Mme MONTESSAC.

**Les causes de la hausse** (a-2) : la facture est passée de 300 à 600 k€ (× 2) quand les visites ont crû d'un tiers (6 à 8 millions par mois) et les abonnés numériques d'un quart : la hausse **ne vient pas de l'audience**.
1. **Le stockage des vidéos** a été multiplié par quatre (40 à 160 k€) : 25 000 vidéos conservées sans durée, en cinq formats chacune, dont les trois quarts ne sont plus regardées. C'est du stockage sans cycle de vie.
2. **Les environnements de test** ont triplé (30 à 90 k€) : six environnements allumés en permanence pour environ 50 heures d'usage sur 168, dont deux sans projet depuis 2025.
3. Ces deux postes expliquent à eux seuls **180 k€ des 300 k€ de hausse, soit 60 %**, et pèsent plus de 40 % de la facture de 2026 (250 k€ sur 600 k€).
4. **Le calcul** n'a crû que d'environ 40 % (130 à 180 k€), mais il est réservé à un niveau fixe, utilisé à 20 % en moyenne, relevé à la main et parfois oublié (trois mois après l'été 2026) : on paie toute l'année une capacité qui ne sert que les soirs de pointe, et qui ne suffit même pas les soirs d'élection (trafic × 10 pour une capacité prévue à × 3).
5. **La diffusion** a presque doublé (60 à 110 k€) plus vite que l'audience : les pages s'alourdissent et les vidéos démarrent seules (annexe 3.5) ; **les sauvegardes** (+ 50 %) copient chaque nuit tout, y compris les tests et tous les formats des vidéos, sans durée de conservation.
6. Cause commune : **aucune gouvernance de la facture** (pas de responsable, pas de rattachement, pas de suivi infra-annuel, pas de tableau de bord).

**Trois leviers d'optimisation** (a-3) :

| Levier | Responsable | Effet attendu |
|---|---|---|
| **Politique de conservation des vidéos** : un format maître conservé, les versions d'écran régénérées à la demande ; durée de conservation par type de vidéo ; déplacement des vidéos anciennes vers un stockage d'archives moins coûteux, ou suppression de celles sans valeur | Mme VALDEROUX, responsable du produit numérique, avec la rédaction en chef pour la durée de conservation | plus fort levier : premier poste de hausse ; réduit aussi les sauvegardes |
| **Extinction des environnements de test hors des heures d'usage**, suppression des deux environnements inutiles, création à la demande pour chaque projet | M. TRÉMOULAS, DSI, avec les chefs de produit qui les utilisent | environ 70 % des heures payées, celles où personne ne s'en sert, disparaissent, ainsi que deux environnements entiers |
| **Capacité de calcul ajustée à la demande** (montée en charge automatique dans des limites fixées, capacité renforcée planifiée pour chaque grand événement puis redescendue) | M. TRÉMOULAS, DSI | on paie la pointe quand elle a lieu, et elle est mieux absorbée (lien avec 3.4) |
| **Gouvernance de la facture** : ressources rattachées par projet et par équipe, budget par responsable, revue mensuelle, seuil d'alerte | le directeur (la directrice) des opérations et du numérique, avec Mme MONTESSAC | condition des trois autres : chaque euro a un responsable |

Trois leviers suffisent ; la gouvernance de la facture peut en être un, à condition d'avoir un responsable.

*3.1 b) – Un tableau de bord du système d'information en quatre indicateurs* (b-1, b-2)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Coût d'hébergement par abonné numérique** (coût) | facture annuelle d'hébergement du site et de l'application / abonnés numériques au 31 décembre | factures du fournisseur, rattachées par projet ; outil des abonnements | mensuelle, en cumul annualisé | au plus 15 € en 2028 et 12 € en 2030 (20 € en 2026 : 600 k€ pour 30 000 abonnés), soit une facture stable pour 50 000 abonnés | financier |
| **Disponibilité du site et de l'application, y compris les soirs de grands événements** (performance et risque) | minutes de disponibilité / minutes de la période × 100, et nombre d'interruptions de plus d'un quart d'heure | console de supervision du fournisseur et surveillance externe du site | mensuelle, et après chaque grand événement | au moins 99,9 % et aucune interruption de plus d'un quart d'heure un soir d'événement (99,8 % et cinq interruptions en 2026) | client |
| **Temps moyen d'affichage d'une page d'article sur téléphone** (performance) | somme des temps d'affichage mesurés / nombre de pages mesurées | outil de mesure de la vitesse des pages | mensuelle | au plus 2,5 secondes fin 2028 (5 secondes en 2026, 2 en 2024) | client |
| **Taux de restaurations réussies** (risque) | restaurations réussies dans le délai cible / restaurations essayées × 100 | comptes rendus des essais de restauration de la DSI | trimestrielle | 100 %, avec au moins un essai par trimestre (aucun essai depuis 2024) | processus |

L'**équilibre** : un indicateur de coût, deux de performance rendue aux lecteurs, un de risque ; le deuxième relie performance et risque, car c'est les soirs d'événements que la disponibilité compte le plus. Le tableau de bord évite ainsi qu'une baisse du coût se paie par une panne ou une lenteur, et réciproquement (la crainte de M. TRÉMOULAS). Il est présenté chaque mois au directeur (à la directrice) des opérations et du numérique et chaque trimestre au comité de direction, avec des seuils d'alerte (F09 § 4).

**Réponses tolérées**
- Facturation à l'usage présentée par l'opposition entre dépenses d'investissement et de fonctionnement (CAPEX / OPEX), ou par l'élasticité, si la conséquence sur le pilotage est tirée.
- Autres leviers justes : durée de conservation des sauvegardes ; allègement des pages et lecture des vidéos à la demande (qui réduit la diffusion) ; engagement de capacité auprès du fournisseur pour la base, à condition de rester ajustable. Trois leviers suffisent.
- Autres indicateurs complets : part de la facture rattachée à un projet et à un responsable (0 % en 2026, cible 100 % en 2028 ; axe processus) ; taux d'utilisation de la capacité de calcul réservée (20 % en 2026) ; part des environnements de test éteints hors des heures d'usage ; délai moyen de rétablissement après incident. Axe gouvernance admis pour la part de la facture rattachée.
- Indicateur de coût rapporté aux visites plutôt qu'aux abonnés, s'il est justifié.

**Erreurs fréquentes**
- *Facturation à l'usage définie sans conséquence sur le pilotage* (`JUR-T01`, `ET-39`).
- *Hausse attribuée à l'audience* — elle croît d'un tiers quand la facture double (`JUR-T08`).
- *Coût total de possession, retour sur investissement ou analyse d'écarts développés* — non demandés (`JUR-T07`).
- *Leviers sans responsable, ou responsabilité confiée à « la DSI » en général* — l'annexe montre justement que personne ne répond de la facture.
- *Indicateurs sans cible ni source, ou tous techniques, ou tous de coût* (`ET-18`, `JUR-A02`) — juste : cinq champs, un équilibre performance, risques et coûts.
- *Baisse du coût recommandée sans mesurer le risque pour les soirées électorales* (`JUR-T11`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Informatique en nuage | élasticité, paiement à l'usage, coûts variables mal maîtrisés | F03 | notion de cours |
| Pilotage des coûts du SI | coûts par poste, responsables, leviers d'optimisation | F09 § 2 | notion de cours |
| Tableau de bord du SI | axes du *Balanced Scorecard* adaptés à la DSI, indicateurs à cinq champs, seuils | F09 § 4.1 et 4.2 | notion de cours |

---

### 3.2 – Le processus de publication en ligne (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » ; `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. ». Limites : ni méthodologie complète d'audit, ni essai technique ; aucune appréciation juridique du contenu publié ; la règle de relecture est une règle interne de la rédaction, sans obligation légale.

**Annexes mobilisées** : annexe 3.2 (note de Mme DRAVENAC : processus en cinq temps, incident du 19 septembre 2027, enquête interne), annexe 3.6 (RGPD en principe) et annexe 1.1 (160 journalistes, neuf agences, 280 correspondants, outil de gestion des contenus du site).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cartographie lisible : acteurs (journalistes du siège et des agences, correspondants, éditeurs web, chefs d'édition, outil du site, application, réseaux sociaux, lettres, lecteurs) et étapes (rédaction, relecture, mise en ligne, diffusion, correction), avec les trois chemins d'entrée | 0,5 |
| a-2 | Points de contrôle existants (relecture prévue mais contournable, mot de passe, signalement des lecteurs) et manquants (relecture bloquante, droits par rôle et revue des comptes, trace de la relecture, historique des versions, relecture la nuit, contrôle avant diffusion automatique) | 0,5 |
| b-1 | Fiabilité et efficacité : un fait de l'annexe et une recommandation pour chacune | 0,5 |
| b-2 | Sécurité et conformité : un fait de l'annexe et une recommandation pour chacune | 0,5 |

**Réponse attendue**

*3.2 a) – La cartographie du processus de publication*

Un **processus** est un enchaînement d'activités qui transforme une entrée (une information, un texte) en un résultat pour un client (un contenu en ligne lu par les lecteurs). Le **cartographier**, c'est représenter ses acteurs, ses étapes, ses flux et ses **points de contrôle** — préventifs (qui empêchent l'erreur) ou détectifs (qui la repèrent) — pour y situer les risques : c'est la première étape de toute évaluation (F10 § 1.2).

| Étape | Acteurs et outils | Ce qui se passe | Point de contrôle existant | Point de contrôle manquant |
|---|---|---|---|---|
| 1. Rédaction | journalistes du siège (dans l'outil du site) ; journalistes d'agence (dans le système éditorial, recopié par un éditeur web, sauf six qui publient eux-mêmes) ; correspondants (messagerie ou formulaire vers l'agence) ; 25 correspondants de l'agence de la vallée (directement dans l'outil du site) | trois chemins d'entrée, dont deux sans intermédiaire | authentification par mot de passe ; reprise par un journaliste pour la plupart des correspondants | comptes nominatifs ; droits attribués selon le rôle (un correspondant propose, il ne publie pas) ; désactivation au départ ; revue périodique des comptes |
| 2. Relecture | quatre chefs d'édition, de 6 heures à 23 heures | relecture prévue par le guide de 2025 ; état « à relire » facultatif | relecture par un chef d'édition, **quand elle a lieu** (contrôle préventif mais contournable) | relecture **bloquante** dans l'outil pour les contenus des correspondants et ceux qui mettent en cause une personne ; **trace** de la relecture (qui, quand) ; relecture ou astreinte après 23 heures |
| 3. Mise en ligne | tout titulaire de l'un des 140 comptes de publication | publication directe sur le site | aucun, en dehors du droit de publier | séparation entre celui qui rédige et celui qui valide |
| 4. Diffusion | outil du site, vers l'application et les réseaux sociaux (automatique) ; éditeurs web, vers les lettres (à la main, le lendemain) | diffusion immédiate et sans contrôle | le choix manuel des contenus des lettres | diffusion automatique réservée aux contenus relus |
| 5. Correction | tout compte de publication | modification sans historique | signalement par les lecteurs (contrôle détectif, tardif) | historique des versions ; journal de qui a modifié quoi |

Le schéma retient que le seul contrôle préventif du processus, la relecture, n'est ni imposé, ni tracé, ni assuré la nuit.

*3.2 b) – L'évaluation au regard de quatre critères*

| Critère | Ce qui est attendu | Fait de l'annexe 3.2 | Recommandation |
|---|---|---|---|
| **Fiabilité** (b-1) | le processus produit des contenus exacts et validés, à chaque fois | 420 contenus sur 1 400 (30 %) mis en ligne sans passer par « à relire » ; le contenu du 19 septembre a été publié et diffusé sans relecture | relecture bloquante pour les contenus des correspondants, ceux qui mettent en cause nommément une personne et ceux publiés la nuit ; diffusion automatique seulement après relecture |
| **Efficacité** (b-1) | le contrôle atteint son but sans freiner la publication que veut le plan | 50 minutes de la fin de la rédaction à la mise en ligne, dont 40 d'attente d'un chef d'édition ; des journalistes contournent la relecture pour cette raison | relecture proportionnée au risque (préalable pour les contenus sensibles, a posteriori rapide pour les résultats et les brèves) ; planning des chefs d'édition calé sur les pics ; délai de relecture suivi |
| **Sécurité** (b-2) | seules les personnes autorisées publient, et chaque action est imputable | 140 comptes publient sans validation, dont sept de correspondants partis et trois comptes partagés ; mot de passe jamais changé ; on ne sait pas qui a publié le 19 septembre | gestion des identités et des accès : comptes nominatifs, suppression des comptes partagés, droits par rôle, désactivation au départ, revue trimestrielle, double authentification pour les comptes de publication |
| **Conformité** (b-2) | le processus respecte les règles internes (guide de publication) et les principes du RGPD, et l'on peut le prouver | la règle de relecture du guide n'est pas appliquée et aucune trace ne permet de le vérifier ; les comptes des correspondants partis gardent leur nom, leur courriel et leur téléphone sans durée de conservation | journal des relectures et historique des versions (piste d'audit) ; règle de suppression des comptes et des données des personnes parties ; règles de publication intégrées à l'outil plutôt que laissées au guide |

Conclusion : le risque principal vient moins de l'outil que de l'absence de règles d'accès et de validation **inscrites dans l'outil** ; avec le volume de 2027, la relecture ne peut tenir que si elle est ciblée.

**Réponses tolérées**
- Cartographie en schéma de flux, en diagramme en couloirs ou en tableau, si les acteurs, les étapes et les contrôles y figurent (`JUR-T10`).
- Le guide de publication cité comme référentiel interne de l'évaluation ; COBIT 2019 ou ISO/IEC 27001:2022 cités en principe pour la sécurité, s'ils sont distingués (`JUR-G04`).
- Efficience distinguée de l'efficacité (moyens consommés : temps des chefs d'édition) si les quatre critères demandés sont traités.
- Autre fait pour un critère, s'il est tiré de l'annexe 3.2 (contenu modifié deux fois sans trace pour la fiabilité ; 280 corrections après mise en ligne).

**Erreurs fréquentes**
- *Cartographie réduite à une liste d'outils, sans contrôles* (`JUR-G07`) ; *cartographie confondue avec un modèle des données* (`ET-23`).
- *Critères cités sans fait de l'annexe ni recommandation* (`JUR-T01`, `JUR-T08`).
- *Appréciation du contenu publié au regard du droit, droit de la presse, responsabilité du journal ou droit de réponse* — hors sujet : le sujet l'exclut.
- *Règle de relecture présentée comme une obligation légale* — c'est une règle interne de la rédaction.
- *Recommandation de méthodologie complète d'audit ou d'essais techniques* — non demandée (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cartographie des processus et contrôles | processus, contrôles préventifs et détectifs, séparation des tâches, piste d'audit | F10 § 1.2, § 2 et § 3 | notion de cours |
| Critères d'évaluation du SI | fiabilité, efficacité, sécurité, conformité | F10 § 0 et § 1.1 | notion de cours |
| Gestion des identités et des accès | comptes nominatifs, rôles, revue des droits, départs | F12 § 3 | notion de cours |
| RGPD | limitation de la conservation, sécurité, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.3 – La panne du bouclage et l'IA face aux faux (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : l'UE 5 identifie les processus et les postes exposés, sans quantification ni écriture (UE 4) ; aucun développement d'apprentissage automatique ; l'AI Act en principe seulement.

**Annexes mobilisées** : annexe 3.3 (panne du 20 octobre 2027, faux reçus en 2027, essai de l'outil de détection, faux courriels), annexe 3.6 (AI Act et RGPD en principe) et annexe 1.1 (neuf éditions, 36 000 abonnés papier, chiffre d'affaires par nature, imprimeur et société de portage extérieurs).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (processus critiques, impacts dans le temps, durées tolérables qui fixent les objectifs de reprise) ; processus touchés par la panne identifiés, avec leur dépendance au système éditorial | 0,5 |
| a-2 | Continuité de service : point unique de défaillance, secours non maintenu, sauvegarde de la veille, dépendance à l'éditeur et à une personne, absence de mode dégradé ; impact qui croît brutalement avec l'heure (créneau de l'imprimeur, portage) | 0,5 |
| a-3 | Produits touchés (éditions, édition numérique, site, publicité, confiance) et postes du compte de résultat exposés (ventes papier, publicité et petites annonces, abonnements, charges externes, charges de personnel), sans chiffrage | 0,5 |
| b-1 | IA générative et apprentissage automatique distingués et appliqués : l'outil de détection classe (apprentissage automatique), les faux ont été produits par une IA générative | 0,5 |
| b-2 | Deux apports et deux limites de l'outil, tirés de l'essai (36 fausses alertes sur 45, deux faux manqués, score inexpliqué, fichiers envoyés au fournisseur) ; conclusion : aide à la vérification, pas substitut | 0,5 |
| b-3 | IA au service des attaquants (courriels sans faute et personnalisés, voix imitée, volume) et conséquences pour le journal (procédure de vérification par un autre canal, sensibilisation, double authentification) | 0,5 |

**Réponse attendue**

*3.3 a) – L'impact de la panne du 20 octobre 2027*

**L'analyse d'impact sur l'activité** (a-1) : démarche qui recense les **processus critiques** de l'organisation, mesure les **conséquences de leur interruption dans le temps** (opérationnelles, financières, d'image, de conformité) et en déduit, pour chacun, la **durée maximale d'interruption** et la **perte de données** tolérables ; ces seuils fixent ensuite les priorités du plan de continuité (F12 § 4). Pour un quotidien, le temps critique est celui du bouclage : un retard de quelques heures le soir peut coûter une édition entière le matin.

**Les processus touchés** :

| Processus | Dépendance au système éditorial | Ce que la panne a produit |
|---|---|---|
| Bouclage et mise en page du papier | totale | quatre éditions non bouclées à 21 heures ; pages reconstituées ; pagination réduite |
| Impression (imprimeur extérieur) | indirecte : créneau horaire fixe | trois éditions imprimées avec deux heures de retard ; une hors créneau |
| Portage (société de portage) | indirecte | trois éditions livrées jusqu'à 9 heures ; une non distribuée, environ 4 000 abonnés privés de journal |
| Publication en ligne et édition numérique | forte : les contenus viennent du système éditorial | 35 contenus recopiés à la main, deux erreurs ; édition numérique à 10 heures |
| Publicité | parution des annonces dans les pages | 18 annonceurs et 60 petites annonces non parus |
| Relation avec les abonnés | conséquence | 700 appels le lendemain |

**La continuité de service** (a-2) : la panne révèle un **point unique de défaillance** (un serveur de base de données, un secours abandonné depuis 2019) ; une **perte de données** d'une journée de travail, puisque la dernière sauvegarde datait de 2 heures du matin ; une **dépendance** à un éditeur joignable seulement jusqu'à 19 heures et à un seul technicien, joint par hasard ; enfin, l'**absence de mode dégradé** : ni procédure, ni ordre de priorité des éditions, ni décideur désigné. L'impact n'est pas linéaire : tant que les pages partent dans le créneau de l'imprimeur, la panne retarde le journal ; au-delà, elle supprime une édition. La durée tolérable d'interruption du système éditorial un soir de bouclage se compte donc en dizaines de minutes, et non en heures.

**Les produits et les postes exposés** (a-3) : les **éditions papier** (une perdue, trois en retard), l'**édition numérique** et le **site** (retard, erreurs), la **publicité** et la **confiance** des abonnés et des annonceurs, qui est au cœur du plan. Postes du compte de résultat exposés, sans les chiffrer :
- **chiffre d'affaires des ventes papier** : ventes au numéro perdues pour l'édition non distribuée, mois d'abonnement offert envisagé ;
- **chiffre d'affaires de la publicité et des petites annonces** : nouvelle parution gratuite, soit une recette non perçue ou un espace donné ;
- **abonnements numériques** : risque de résiliation si les retards se répètent ;
- **charges externes** : créneau de nuit de l'imprimeur, heures des porteurs ;
- **charges de personnel** : heures de nuit des journalistes, de la fabrication et de la DSI.

L'incident ne met pas en cause la continuité de l'exploitation de la coopérative, mais il en montre la fragilité à un serveur près.

*3.3 b) – L'outil d'IA de détection et l'IA des attaquants*

**Distinguer** (b-1) : l'**apprentissage automatique** désigne des modèles qui apprennent, à partir d'exemples, à **classer ou prédire** (ici : « authentique » ou « probablement falsifié », avec un score) ; ses performances se mesurent par ses erreurs. L'**IA générative** **produit** des contenus nouveaux (texte, image, voix) plausibles mais non garantis exacts (F13 § 1). L'outil proposé par la DSI relève de l'apprentissage automatique ; la fausse photo de l'incendie, et sans doute les faux courriels et la voix imitée, relèvent de l'IA générative. Les deux s'affrontent : l'une fabrique les faux, l'autre tente de les reconnaître.

**Deux apports** (b-2) :
1. **Le tri à grande échelle et l'alerte avant publication** : environ 1 500 contributions par mois ne peuvent pas toutes être expertisées ; l'outil signale en quelques secondes celles qui méritent une vérification, y compris le soir, quand le temps manque (la photo de juin a été publiée faute de vérification).
2. **La détection de ce que l'œil ne voit pas** : traces de génération ou de retouche invisibles ; neuf faux repérés pendant l'essai ; le score peut être conservé comme trace de la vérification faite.

**Deux limites** (b-2) :
1. **Les erreurs** : 45 alertes pour neuf faux, soit **36 fausses alertes, quatre sur cinq**, qui chargent les journalistes et peuvent faire écarter un document authentique ; et deux faux non signalés, qui donnent une fausse assurance. Le « 99 % » annoncé n'est pas confirmé par l'essai (neuf faux sur onze repérés). Les générateurs évoluent plus vite que les détecteurs.
2. **L'opacité et la dépendance** : un score sans explication, qu'un journaliste ne peut pas discuter ; des fichiers envoyés sur des serveurs non localisés et réutilisés pour entraîner le modèle, alors que certaines images montrent des personnes ou viennent de sources (RGPD en principe, annexe 3.6 ; protection des sources).

Conclusion : l'outil est une **aide** à la vérification, jamais un verdict ; la vérification journalistique (contacter l'auteur, la mairie, les pompiers ; recouper) reste la règle, avec un humain qui décide. Le contrat doit exclure la réutilisation des fichiers et préciser leur localisation ; le journal veille, comme utilisateur d'un système d'IA, à un niveau suffisant de **maîtrise de l'IA** de ses journalistes (AI Act, en principe, annexe 3.6).

**L'IA au service des attaquants** (b-3) : les faux courriels de « Solène DARBORIEUX » montrent ce que l'IA générative apporte aux attaquants : des messages **sans faute, dans le style de la personne imitée, personnalisés** (la conférence du matin) et produits en nombre (douze journalistes visés), et même une **voix imitée**. Les indices habituels de l'hameçonnage (fautes, ton impersonnel) ne suffisent plus, et deux journalistes ont commencé à répondre. Ce que le journal doit en tirer :
- une **règle de vérification** : toute demande inhabituelle (documents d'enquête, contacts, urgence, discrétion) se vérifie par un autre canal connu (appel au numéro habituel, question à la personne), quel que soit l'expéditeur ;
- une **sensibilisation renouvelée**, avec ces exemples réels et des exercices ;
- des **mesures techniques en principe** : double authentification, signalement des adresses proches de celle du journal, filtres de messagerie qui s'appuient eux-mêmes sur l'apprentissage automatique ;
- un **lien avec la protection des sources** (question 3.4) : la cible était une enquête.

**Réponses tolérées**
- Analyse d'impact présentée avec ses impacts opérationnels, financiers, d'image et de conformité, ou par une échelle de gravité dans le temps, si elle est appliquée aux processus du journal.
- Postes exposés présentés par grandes natures (produits, charges) sans terminologie comptable précise ; mention du risque de litige avec les annonceurs, en principe.
- Autres apports : homogénéité des vérifications entre siège et agences ; formation des journalistes par les cas signalés. Autres limites : coût par image, réversibilité, biais d'entraînement (images d'un type surreprésenté). Deux suffisent.
- Mention de l'obligation de transparence de l'AI Act (marquage des contenus générés) pour expliquer que les faux circulent sans marquage, en principe.

**Erreurs fréquentes**
- *IA générative et apprentissage automatique confondus* (`ET-09`) ; *l'outil de détection présenté comme une IA générative*.
- *Apports sans limites ou l'inverse* (`ET-19`) ; *« 99 % » repris sans le confronter à l'essai* (`JUR-T08`, `JUR-D06`).
- *Impact chiffré, écritures ou provisions proposées* — hors sujet (UE 4) : le sujet demande les postes exposés.
- *Panne analysée comme une cyberattaque* — l'annexe décrit une panne matérielle.
- *Analyse du futur système éditorial* — non demandée : la question porte sur la panne de celui de 2012.
- *Conception d'un modèle de détection proposée* — hors programme : seuls les usages, les apports et les limites sont attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité | processus critiques, impacts dans le temps, durées tolérables | F12 § 4 ; F10 § 0 et § 4 (postes exposés) | notion de cours |
| Typologie de l'IA | apprentissage automatique, IA générative, risques | F13 § 1 et § 3 | notion de cours |
| IA et menaces | hameçonnage rendu crédible, voix imitée, IA défensive | F12 § 5 ; F13 § 2 | notion de cours |
| AI Act | maîtrise de l'IA, transparence, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée |
| RGPD | fichiers transmis à un prestataire, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.4 – La protection des sources et la continuité des soirées électorales (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » ; `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucune mise en œuvre technique ni paramétrage ; aucune démarche de conformité formelle à une norme ; ni droit de la presse ni protection légale du secret des sources ; le RGPD en principe.

**Annexes mobilisées** : annexe 3.4 (terminaux, messagerie, dossier partagé, hameçonnage ciblé, soirée électorale du printemps 2027, surveillance, astreinte, attentes de la rédaction), annexe 3.1 (capacité de calcul fixe, aucun essai de restauration), annexe 3.6 (RGPD, ISO/IEC 27001:2022, ISO 22301:2019) et annexe 1.1 (470 portables, 300 téléphones, messagerie et bureautique en ligne, système éditorial au siège).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de cybersécurité définie (objectifs de confidentialité, d'intégrité, de disponibilité et de traçabilité ; périmètre, principes, rôles, règles, contrôle ; approuvée par la direction) et fondée sur l'analyse des risques ; actifs essentiels du journal identifiés (sources et enquêtes, site, bouclage) | 0,5 |
| a-2 | Deux mesures, chacune reliée à un risque de l'annexe 3.4 | 0,5 |
| a-3 | Deux autres mesures, chacune reliée à un risque de l'annexe 3.4 | 0,5 |
| a-4 | Quatre indicateurs d'efficacité complets (formule, source, fréquence, cible, axe) | 0,5 |
| b-1 | PCA et PRA distingués ; durée maximale d'interruption et perte de données maximale définies et fixées pour le site et pour le système éditorial, à partir des attentes de la rédaction | 0,5 |
| b-2 | Surveillance continue pendant les événements et astreinte organisée | 0,5 |
| b-3 | Mode dégradé du site et du bouclage, reprise, exercices avant chaque soirée | 0,5 |

**Réponse attendue**

*3.4 a) – La politique de cybersécurité et quatre mesures de protection des sources*

**La politique** (a-1) : une politique de sécurité des systèmes d'information est le document, **approuvé par la direction**, qui fixe les **objectifs** de sécurité (confidentialité, intégrité, disponibilité, et traçabilité), le **périmètre**, les **principes**, l'**organisation** (rôles), les **règles** et le **contrôle** de leur application ; elle se décline en une charte d'utilisation opposable et en procédures (F12 § 1). Elle est **fondée sur l'analyse des risques** quand on part des actifs essentiels et des menaces qui pèsent sur eux, qu'on évalue chaque risque (vraisemblance, gravité) et qu'on choisit un traitement proportionné, plutôt que d'empiler des outils (ISO/IEC 27001:2022, en principe, annexe 3.6).

Application : pour *Le Valbrunois*, les actifs essentiels sont l'**identité des sources et les documents des enquêtes** (confidentialité, dont dépend la confiance que le plan veut protéger), le **site les soirs de grands événements** (disponibilité) et le **bouclage** (disponibilité et intégrité). La politique, portée par la directrice générale, associe la rédaction en chef, la DSI, la déléguée à la protection des données, Mme VESCOMBRE (les sources sont des personnes, et le registre doit mentionner les fichiers des enquêtes) et un responsable de la sécurité désigné.

**Quatre mesures, reliées aux risques de l'annexe 3.4** (a-2, a-3) :

| Risque (annexe 3.4) | Mesure |
|---|---|
| Vol ou perte d'un terminal qui contient des sources (sept en 2027, dont le téléphone volé en juillet ; aucun portable chiffré) | **chiffrement** de tous les portables et téléphones de la rédaction et **gestion de la flotte mobile** (verrouillage robuste, effacement à distance) ; terminaux professionnels fournis aux journalistes qui travaillent avec des sources |
| Échanges avec les sources sur une messagerie grand public et sauvegarde dans un service personnel | **messagerie chiffrée de bout en bout fournie et administrée par le journal**, sur terminal professionnel, sans sauvegarde vers un service personnel ; règles d'usage dans la charte et formation des journalistes d'enquête |
| Documents d'enquête ouverts à 190 personnes, douze correspondants et des liens publics | **espaces d'enquête cloisonnés** : accès nominatif réservé à l'équipe de l'enquête (moindre privilège), suppression des liens publics, revue trimestrielle des droits, journaux d'accès conservés et consultés |
| Hameçonnage ciblé réussi contre l'auteure de l'enquête ; double authentification pour 30 % des comptes | **double authentification pour tous les comptes**, en commençant par la rédaction ; sensibilisation à l'hameçonnage ciblé, avec exercices, et procédure de signalement immédiat |

**Quatre indicateurs d'efficacité** (a-4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Taux de terminaux de la rédaction chiffrés et gérés** | terminaux de la rédaction chiffrés et inscrits dans l'outil de gestion de la flotte / terminaux utilisés par la rédaction × 100 | outil de gestion de la flotte et inventaire du parc | mensuelle | 100 % fin 2028 (aucun en 2027) | processus |
| **Part des journalistes équipés de la messagerie chiffrée du journal et formés à son usage** | journalistes équipés et formés / journalistes × 100 | console d'administration de la messagerie et registre des formations | trimestrielle | 100 % des 160 journalistes fin 2028, ceux qui mènent des enquêtes d'abord | apprentissage |
| **Nombre d'accès non justifiés aux espaces d'enquête** | personnes ayant accès hors de l'équipe de l'enquête + liens de partage publics actifs | revue des droits de la bureautique en ligne | trimestrielle | 0 (en 2027 : le reste de la rédaction et douze correspondants, au-delà de l'équipe, et trois liens publics) | processus |
| **Taux de comptes protégés par la double authentification** | comptes avec double authentification / comptes actifs × 100 | console d'administration de la bureautique en ligne | mensuelle | 100 % mi-2028 (30 % en 2027) | processus |

*3.4 b) – Surveillance et continuité pour les soirées électorales*

**PCA et PRA** (b-1) : le **plan de continuité d'activité** maintient les activités critiques **pendant** la crise, au besoin en **mode dégradé** ; le **plan de reprise d'activité** rétablit le système et ramène au **fonctionnement normal après** l'incident (restauration, bascule, retour). La **durée maximale d'interruption admissible** (RTO) et la **perte de données maximale admissible** (RPO) en fixent les objectifs (F12 § 4 ; ISO 22301:2019 en principe, annexe 3.6).

Objectifs tirés des attentes de M. LAMBERNE :

| Service, un soir d'événement | Durée maximale d'interruption (RTO) | Perte de données maximale (RPO) | Aujourd'hui |
|---|---|---|---|
| Site et application (résultats) | 15 minutes, avec un mode dégradé disponible en quelques minutes | quasi nulle : quelques minutes de saisie au plus | 40 minutes d'interruption ; douze minutes de saisies perdues ; sauvegarde une fois par nuit |
| Système éditorial (bouclage) | moins d'une heure, pour que les pages partent avant 1 heure | 15 minutes au plus | 2 h 30 le 20 octobre ; sauvegarde de la veille |

**La surveillance et l'astreinte** (b-2) :
- une **surveillance continue** du site, de l'application et du système éditorial les soirs d'événements, et en dehors des heures ouvrées : mesure du temps de réponse de la page des résultats, du taux d'erreurs et de la charge, avec des **seuils** qui déclenchent une alerte **téléphonique** et non un courriel lu le lendemain ; les journaux de connexion sont centralisés et conservés plus longtemps (lien avec a) ;
- une **astreinte organisée** : planning nominatif, liste des numéros, rôles (qui décide de passer en mode dégradé), escalade vers le fournisseur avec ses contacts d'urgence ; une **cellule** réunit, le soir d'élection, la DSI, l'équipe produit et la rédaction en chef ;
- une **capacité de calcul renforcée planifiée** pour l'événement, et ajustable automatiquement (lien avec 3.1).

**Le mode dégradé, la reprise et les exercices** (b-3) :
- **PCA du site** : une **page des résultats allégée** (texte, sans vidéos ni traceurs), prête à l'avance, servie par le réseau de diffusion même si l'outil du site sature ; liste des contenus qui restent en ligne en priorité ; saisie des résultats doublée (copie continue de la base, ou relevé de secours) pour ne rien perdre ;
- **PCA du bouclage** : procédure écrite (qui décide, ordre de départ des éditions, pagination réduite, modèles de pages de secours), contacts de nuit de l'imprimeur et du portage ;
- **PRA** : serveur de secours du système éditorial remis en état et maintenu, sauvegardes plus fréquentes, restauration de la base de l'outil du site documentée et **essayée** (aucun essai depuis 2024) ;
- **exercices** avant chaque soirée électorale et retour d'expérience après chaque incident : un plan non exercé ne protège pas.

**Réponses tolérées**
- Politique présentée par ses rubriques, ou en s'appuyant sur EBIOS Risk Manager (version 1.5, 2024) ou l'ISO/IEC 27005:2022 cités comme démarches d'analyse des risques, sans le détail des ateliers.
- Autres mesures justes, si elles sont reliées à un risque de l'annexe 3.4 : charte d'utilisation et règles écrites ; conservation et revue des journaux de connexion ; procédure en cas de vol d'un terminal. Une mesure de sensibilisation peut être un indicateur de taux de clic aux exercices d'hameçonnage (cible inférieure à 5 %, axe apprentissage).
- Objectifs de RTO et de RPO différents de ceux proposés, s'ils sont justifiés par les attentes de la rédaction et l'heure du bouclage.
- Mention d'un centre de supervision de la sécurité, en principe, pour la surveillance des journaux de connexion.
- Astreinte décrite sans ses aspects de droit du travail.

**Erreurs fréquentes**
- *PCA et PRA confondus* (`ET-02`, `JUR-S02`) ; *RTO et RPO inversés ou absents* (`ET-03`).
- *Politique de sécurité confondue avec la charte* (`ET-27`) ; *triade CID oubliée* (`JUR-S01`).
- *Mesures sans lien avec un risque de l'annexe, ou sans indicateur* (`JUR-T01`) ; *indicateurs sans cible* (`ET-18`).
- *Paramétrage d'équipements ou essais techniques de sécurité proposés* — hors programme.
- *Protection légale du secret des sources ou droit de la presse développés* — hors sujet.
- *Réponse limitée à « acheter plus de serveurs »* — la capacité fixe coûte déjà toute l'année sans tenir les pics (annexe 3.1).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité fondée sur les risques | objectifs CID et traçabilité, rubriques, rôles | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité fondé sur l'appréciation des risques, 93 mesures de l'annexe A | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27005:2022 | lignes directrices de gestion des risques (réponses tolérées) | `iso_27005_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | méthode d'appréciation des risques de l'ANSSI, version 1.5 (réponses tolérées) | `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| Gestion des identités, double authentification, gestion de la flotte mobile | mesures et indicateurs d'efficacité | F12 § 3 | notion de cours |
| RGPD | sécurité des données, registre, déléguée à la protection des données, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.5 – Les indicateurs environnementaux et la stratégie SI responsable (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI » ; `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ». Limites : aucun calcul d'empreinte ; aucun chiffre de l'étude de l'ADEME et de l'Arcep ; aucun cadre de durabilité appliqué à la coopérative ; la durabilité intégrée à la gouvernance du SI, non en ajout marginal.

**Annexes mobilisées** : annexe 3.5 (poids des pages, requêtes, traceurs, vidéos, EcoIndex, application et téléphones anciens, portables renouvelés tous les trois ans, estimation du fournisseur, question des sociétaires), annexe 3.6 (RGESN, loi REEN, EcoIndex) et annexe 1.1 (plan « Valbrunois 2030 », 470 portables, sociétaires lecteurs).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Origine de l'empreinte (terminaux d'abord, surtout leur fabrication, puis centres de données et réseaux) et indicateur du site complet | 0,5 |
| a-2 | Indicateurs de l'application et des équipements complets | 0,5 |
| a-3 | Une limite juste pour chacun des trois indicateurs | 0,5 |
| b-1 | Sobriété distinguée de l'efficacité ; trois axes de stratégie appliqués aux constats de l'annexe | 0,5 |
| b-2 | Alignement de chaque axe sur un objectif de « Valbrunois 2030 », y compris la tension avec les recettes publicitaires | 0,5 |
| b-3 | Intégration à la gouvernance du SI (instance, responsables, tableau de bord, décisions de projet et d'achat, compte rendu aux sociétaires) ; RGESN situé comme référentiel d'écoconception | 0,5 |

**Réponse attendue**

*3.5 a) – Trois indicateurs de l'impact environnemental et leurs limites*

**L'origine de l'empreinte** (a-1) : l'empreinte environnementale du numérique vient d'abord des **terminaux**, surtout de leur **fabrication** (extraction des matières, énergie de production), puis des **centres de données** et des **réseaux** ; elle ne se réduit ni à l'électricité ni au carbone (ressources, déchets) (F14 § 1). Pour un journal, les leviers sont donc à la fois chez lui (ses 470 portables) et chez ses lecteurs, dont un service lourd ou incompatible use la batterie ou pousse à changer de téléphone.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Site : score EcoIndex moyen des vingt pages les plus consultées** | moyenne des notes EcoIndex des vingt pages les plus consultées du mois, suivie avec le poids moyen d'une page d'article | EcoIndex (outil en ligne), liste des pages tirée de l'outil de mesure d'audience | mensuelle | C en 2029 (F en 2026, D en 2024), avec un poids moyen ramené à 2 Mo (4 Mo en 2026) | environnement |
| **Application : part des utilisateurs exclus par l'absence de prise en charge de leur téléphone** | utilisateurs de l'application dont le téléphone n'est plus pris en charge / utilisateurs de l'application × 100 | outil de mesure d'audience (type et version des appareils) et réclamations reçues | à chaque mise à jour, et trimestrielle | moins de 1 % en 2028 (environ 10 % depuis mars 2027) | environnement |
| **Équipements : durée de vie moyenne des portables** | somme des durées d'utilisation des portables retirés du parc / nombre de portables retirés | inventaire du parc de la DSI | annuelle | 5 ans en 2030 (3 ans en 2026), avec tous les portables retirés réemployés ou reconditionnés | environnement |

**Une limite pour chacun** (a-3) :
- **EcoIndex** : indicateur **relatif**, calculé page par page sur le poids, les requêtes et la complexité ; il ne mesure ni la fabrication des téléphones des lecteurs, ni les serveurs, ni le nombre de pages vues (une page plus légère consultée deux fois plus n'est pas un gain) ; il ne couvre pas l'application.
- **Utilisateurs exclus** : il mesure l'**obsolescence induite par le logiciel**, pas l'empreinte ; il ne voit que les utilisateurs encore actifs, et ignore ceux qui ont abandonné ou changé de téléphone ; il mêle un enjeu environnemental et un enjeu d'inclusion (abonnés âgés).
- **Durée de vie** : elle ne dit rien de la **fin de vie** (la moitié des portables remplacés est détruite, l'autre stockée), ni des 300 téléphones ; elle peut pousser à garder des postes inadaptés ; elle ne mesure pas les émissions évitées.

*3.5 b) – Une stratégie SI responsable en trois axes*

**Sobriété et efficacité** (b-1) : l'**efficacité énergétique** fait la même chose avec moins d'énergie (serveurs mieux utilisés, pages plus rapides) ; la **sobriété numérique** questionne d'abord le **besoin** : faut-il une vidéo qui démarre seule, vingt traceurs, cinq formats de chaque vidéo, un portable neuf tous les trois ans ? Elle porte sur les usages, les fonctionnalités et les équipements, et pas seulement sur l'énergie (F14 § 3). Sans sobriété, les gains d'efficacité nourrissent l'effet rebond.

| Axe | Contenu (annexes 3.5 et 3.1) | Objectif de « Valbrunois 2030 » servi (b-2) |
|---|---|---|
| **1. Des services numériques écoconçus** | pages allégées (cible de poids), vidéos lancées par le lecteur, traceurs réduits à ceux qui servent, application utilisable sur des téléphones anciens, déclaration d'écoconception | 1er objectif (abonnés) : des pages deux fois plus rapides sur téléphone (70 % des visites) servent l'abonnement ; 3e objectif (confiance des lecteurs) ; arbitrage explicite avec la direction de la publicité sur les recettes des vidéos et des traceurs |
| **2. Des données et un hébergement sobres** | cycle de vie des vidéos et des sauvegardes, extinction des environnements de test, capacité ajustée à la demande ; estimation des émissions du fournisseur suivie et exigée dans le contrat | 4e objectif (empreinte) et maîtrise des coûts : la sobriété et la baisse de la facture vont dans le même sens (3.1) |
| **3. Des équipements durables** | portables gardés cinq ans, réparés, réemployés ou reconditionnés en fin d'usage, critères de durabilité dans les achats ; fin du stockage des portables inutilisés | 4e objectif (empreinte) ; la fabrication des terminaux est la première source d'empreinte |

La tension avec la publicité (M. ROCHEMARIN) n'est pas à taire : la stratégie fixe une trajectoire (moins de traceurs, vidéos à la demande) en mesurant son effet sur les recettes, au lieu de trancher par principe.

**Intégrer plutôt qu'ajouter** (b-3) :
- **une instance** : le comité de direction arbitre chaque semestre la stratégie numérique responsable, sur proposition du directeur (de la directrice) des opérations et du numérique ;
- **des responsables** : la responsable du produit numérique pour l'axe 1, le DSI pour les axes 2 et 3 ;
- **le tableau de bord** : les trois indicateurs de a) entrent dans le tableau de bord du SI (3.1) sur un axe ESG, à côté des coûts, de la performance et des risques ;
- **les décisions** : chaque projet (y compris le futur système éditorial) et chaque achat informatique porte des critères environnementaux, au même titre que le coût et le risque ;
- **la transparence** : un compte rendu annuel aux sociétaires, qui répond à la question restée sans réponse en juin 2027.

**Le RGESN** : référentiel général d'écoconception de services numériques (version 2 de 2024, annexe 3.6), publié par l'Arcep et l'Arcom en lien avec l'ADEME ; c'est un **référentiel de critères**, ni une norme certifiable ni un logiciel. Il sert de **grille** à l'axe 1 : évaluer le site et l'application, prioriser les critères (équipements anciens, poids, vidéos), publier une déclaration d'écoconception. Il s'inscrit dans la politique publique issue de la loi REEN (écoconception des services, limitation du renouvellement des terminaux), sans qu'il soit utile d'en tirer une obligation pour la coopérative.

**Réponses tolérées**
- Origine de l'empreinte présentée par les trois tiers du numérique (terminaux, centres de données, réseaux), sans chiffre, ou par l'analyse du cycle de vie en principe.
- Autres indicateurs complets : poids moyen d'une page d'article (4 Mo en 2026, cible 2 Mo) pour le site ; émissions estimées de l'hébergement rapportées aux visites, source : estimation mensuelle du fournisseur, avec pour limite une méthode propre au fournisseur et invérifiable ; part des portables retirés réemployés ou reconditionnés (cible 100 %). Axe social admis pour les utilisateurs exclus de l'application, s'il est justifié par l'inclusion.
- Axes de stratégie découpés autrement (sensibilisation des journalistes et des lecteurs ; achats responsables), s'ils sont appliqués aux constats et alignés sur le plan.

**Erreurs fréquentes**
- *Sobriété réduite à l'économie d'énergie* (`ET-12`) ; *empreinte réduite à l'électricité* (`ET-38`).
- *Chiffres de l'étude de l'ADEME et de l'Arcep, ou calcul d'empreinte* — non demandés et non fournis.
- *Indicateurs sans cible ni limite, ou génériques* (`ET-18`).
- *Stratégie ajoutée à côté, sans instance, ni responsable, ni place dans le tableau de bord* (limite du programme).
- *RGESN présenté comme une norme ou une obligation de la coopérative* (`ET-01`) ; *assujettissement à un cadre de durabilité discuté* — hors sujet.
- *IT for green développé* (le numérique au service de l'empreinte de l'organisation) — la question porte sur l'empreinte du numérique lui-même.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Empreinte du numérique, sobriété, indicateurs | origine de l'empreinte, sobriété et efficacité, durée de vie, EcoIndex | F14 § 1, § 3 et § 4 | notion de cours |
| RGESN | référentiel d'écoconception, version 2 (2024) | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| Loi REEN | loi n° 2021-1485 du 15 novembre 2021, écoconception et renouvellement des terminaux | `loi_reen` ; F14 § 2 | en vigueur |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | outil en ligne |
