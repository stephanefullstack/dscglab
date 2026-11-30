# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 64 — Dossier 1 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et modèle SAM ; § 4, organisation de la DSI ; § 5, maturité numérique), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 5, CMMI ; § 6, comitologie), F03 architecture et urbanisation (§ 4, progiciel et solution « tout en un » ; § 5, service en ligne, responsabilité partagée, réversibilité ; § 6, architecture cible), F04 ESN et contrats (§ 1, service en ligne ; § 4, clauses critiques ; § 6, risques de la relation), F06 gestion des connaissances (§ 2, dispositif, gouvernance et appropriation), F11 registres distribués (§ 1, fonctionnement ; § 2, grille d'opportunité et limites ; § 3, MiCA et ISO 22739), glossaire, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 L'alignement du système d'information sur « Valbrunois 2030 » | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3 |
| 1.2 L'organisation de la fonction numérique et la maturité numérique de la rédaction | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) ; `1.2.d` Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) | 3,5 |
| 1.3 L'architecture cible et les impacts du système éditorial ENCRIVE | `1.3.a` Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes (blockchain, IA, registres distribués,…) ; `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 2 |
| 1.4 La préparation de la négociation avec PAGINOR | `1.4.d` Méthodologie de négociation contractuelle et analyse des risques | 1,5 |
| 1.5 La gouvernance de la documentation et des connaissances locales | `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) ; `1.6.a` Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle | 1,5 |
| 1.6 La proposition de certifier les photos par une chaîne de blocs | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 1,5 |
| **Dossier 1 – Aligner le système d'information sur « Valbrunois 2030 » et préparer le nouveau système éditorial** |  | **13** |

Répartition indicative : connaissances (modèle SAM et perspectives d'alignement, modèle bimodal, évaluation de la maturité, architecture d'un service en ligne, préparation d'une négociation, gestion des connaissances, chaîne de blocs, objet de MiCA et d'ISO 22739) environ 3 points (items 1.1 a-1, 1.2 a-1 et b-1 pour moitié, 1.5-1 pour moitié, 1.6 a-1 pour moitié, 1.6 b-1 pour moitié, et les définitions incluses dans les autres items) ; analyse des annexes et recommandations environ 10 points, soit environ 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 1.1 – L'alignement du système d'information sur « Valbrunois 2030 » (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (témoignages, extraits du plan, chiffres 2024-2026), 1.1 (chiffre d'affaires, système d'information ; plan « Valbrunois 2030 » dans la présentation), 1.3 (fenêtres de mise en production) et 1.7 (SAM).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement défini (cohérence permanente entre stratégie de l'organisation et stratégie du SI) ; SAM présenté : deux axes (ajustement stratégique entre externe et interne, intégration fonctionnelle entre métier et technologies), quatre domaines, perspectives d'alignement | 0,5 |
| a-2 | Domaines externes analysés avec les faits de l'annexe 1.2 : stratégie de l'entreprise (abonnement numérique comme première ressource, rythme insuffisant de 3 000 abonnés par an contre 5 000) et stratégie des technologies (aucune, SI construit pour le papier) | 0,5 |
| a-3 | Domaines internes analysés : organisation (bouclage, agences qui écrivent pour le papier, 20 % en ligne d'abord, 18 heures) et infrastructure et processus du SI (système de 2012 à une seule sortie, ressaisies, DSI de maintenance, 110 demandes en attente) ; conclusion : un SI aligné sur l'ancienne stratégie du papier | 0,5 |
| a-4 | Perspective de transformation technologique identifiée et justifiée par l'extrait du plan (stratégie de l'entreprise → stratégie des technologies → infrastructure et processus du SI) | 0,5 |
| b-1 | Première orientation, formulée comme un choix de stratégie du SI, justifiée par un objectif du plan et un constat chiffré | 0,5 |
| b-2 | Seconde orientation, même exigence ; orientations distinctes d'un achat de logiciel | 0,5 |

**Réponse attendue**

*1.1 a) – Le modèle SAM, l'alignement actuel et la perspective du plan*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation ; il se refait à chaque changement de stratégie et ne se réduit pas à un choix technique. Le **modèle d'alignement stratégique (SAM)** de Henderson et Venkatraman (1993, annexe 1.7) le décrit sur deux axes : l'**ajustement stratégique**, entre les choix tournés vers l'extérieur (positionnement, offre) et l'organisation interne qui les réalise ; l'**intégration fonctionnelle**, entre le domaine du métier et celui des technologies de l'information. Leur croisement donne **quatre domaines** : la stratégie de l'entreprise, la stratégie des technologies de l'information, l'infrastructure et les processus organisationnels, l'infrastructure et les processus du SI. L'alignement est atteint quand les quatre sont cohérents ; une **perspective d'alignement** décrit le chemin par lequel on les remet en cohérence, à partir du domaine qui donne l'impulsion (0,5 pt).

**L'alignement actuel, domaine par domaine** (0,5 pt pour les domaines externes, 0,5 pt pour les domaines internes) :

| Domaine du SAM | Constats (annexe 1.2, sauf mention) | Appréciation |
|---|---|---|
| **Stratégie de l'entreprise** (métier, externe) | le plan fait de l'abonnement numérique « la première ressource du journal » ; aujourd'hui, 7 M€ contre 31 M€ pour le papier (annexe 1.1) ; les abonnés numériques progressent de 3 000 par an (24 000 en 2024, 30 000 en 2026) alors qu'il en faudrait 5 000 par an pour atteindre 50 000 en 2030 ; les ventes papier baissent d'environ 5 % par an (53 000 puis 48 000 exemplaires par jour) | stratégie claire, mais encore affichée plutôt que réalisée : la valeur promise aux lecteurs, l'information locale au moment où elle se produit, n'est pas encore livrée |
| **Stratégie des technologies de l'information** (TI, externe) | « Personne ne m'a demandé ce que le système d'information devait devenir » (DSI) ; le SI « s'est construit pour le journal papier », le numérique « ajouté outil par outil » (présentation) | **absence de stratégie du SI** : c'est la rupture principale, entre la stratégie de l'entreprise et celle des technologies (intégration fonctionnelle au niveau externe) |
| **Infrastructure et processus organisationnels** (métier, interne) | journée organisée autour du bouclage de 22 h 30 ; conférence de 10 heures qui choisit « les pages du lendemain » ; agences qui écrivent pour le papier ; 20 % des articles publiés en ligne avant le papier en 2026 (10 % en 2024), pour une cible de 80 % ; délai moyen de mise en ligne d'une information locale de 18 heures, pour une cible de moins de 2 heures | organisation cohérente avec le papier, pas avec la stratégie : l'ajustement entre la stratégie de l'entreprise et l'organisation est rompu ; les progrès sont lents (2 heures gagnées en deux ans) |
| **Infrastructure et processus du SI** (TI, interne) | système éditorial de 2012, sur les serveurs du siège, qui n'a « qu'une sortie, la page papier » ; outil du site séparé ; copie du texte, ressaisie des titres et des légendes, photos rechargées à la main ; une DSI qui « passe l'essentiel de son temps à maintenir » ; 110 demandes de l'équipe produit en attente fin 2026, contre 40 en 2024 (près de trois fois plus) ; une mise en production par mois (annexe 1.3) | infrastructure bien ajustée à l'organisation du papier (le bouclage fonctionne), mais incapable de servir une publication continue et multisupport |

**Conclusion** : le système d'information est **aligné sur l'ancienne stratégie**, celle d'un quotidien papier : l'organisation du bouclage et le système éditorial de 2012 se tiennent l'un l'autre. Le plan a changé la stratégie de l'entreprise sans que les trois autres domaines suivent : l'alignement est rompu sur les deux axes.

**La perspective d'alignement du plan** (0,5 pt) : la **transformation technologique**. Le point de départ est la **stratégie de l'entreprise** (l'abonnement numérique et l'information locale publiée vite) ; elle « exige de nouveaux choix technologiques », donc une **stratégie des technologies** nouvelle (un système éditorial en ligne et multisupport, payé comme un service) ; ces choix « transformeront ensuite l'infrastructure et les processus du système d'information » (fin des serveurs du siège pour le système éditorial, nouveaux liens entre les outils). C'est le chemin stratégie de l'entreprise → stratégie des technologies → infrastructure et processus du SI, que décrit l'extrait du plan (annexe 1.2 B). L'organisation (rédaction unique) devra suivre, faute de quoi le nouvel outil servirait encore le bouclage du soir.

*1.1 b) – Deux orientations du système d'information*

| Orientation du SI | Objectif de « Valbrunois 2030 » servi | Constats des annexes |
|---|---|---|
| **1. Écrire une fois, publier partout, d'abord en ligne** : un système éditorial unique et multisupport, utilisable depuis le siège, les agences et le terrain, où le contenu est saisi une fois et publié sur le site, l'application et les lettres avant d'alimenter la page papier, relié à la photothèque, aux abonnements et à l'audience (0,5 pt) | objectif 2 : la rédaction unique « numérique d'abord » avec un nouveau système éditorial | 20 % des articles en ligne avant le papier pour une cible de 80 % ; 18 heures de délai pour une cible de 2 heures ; système de 2012 à une seule sortie, ressaisies (annexe 1.2) |
| **2. Mettre le SI au service de la conquête des abonnés** : faire évoluer le site et l'application en continu, et donner à la rédaction les données d'audience et d'abonnement dont elle a besoin pour ses choix (0,5 pt) | objectif 1 : 50 000 abonnés numériques en 2030 | 3 000 abonnés de plus par an contre 5 000 nécessaires ; 110 demandes de l'équipe produit en attente ; 12 mises en production pour 26 cycles (annexes 1.2 et 1.3) |

Ces orientations disent ce que le système d'information doit permettre au journal de faire ; ENCRIVE n'est qu'un moyen de la première.

**Réponses tolérées**
- Perspective d'**exécution de la stratégie** (stratégie de l'entreprise → organisation → infrastructure du SI), si le candidat la justifie par le passage à la rédaction unique, qui doit précéder le choix des outils, et s'il voit que l'extrait du plan met en avant les choix technologiques ; sans cette justification, l'item a-4 n'est pas accordé.
- Orientation tirée de l'objectif 3 (valoriser les contenus et les archives) ou de l'objectif 4 (disponibilité du site lors des grands événements, sobriété), si elle est justifiée par un constat des annexes, par exemple la base des archives restée à part (annexe 1.4) ou les soirs d'élection sans garantie.
- Analyse des domaines présentée sous la forme d'un schéma du SAM, si chaque domaine est rempli avec les faits du cas.

**Erreurs fréquentes**
- *SAM récité sans les faits du cas, ou domaines confondus* (`JUR-T01` contextualiser ; `JUR-G03` avis motivé fondé sur la théorie) — chaque domaine reçoit un constat de l'annexe 1.2.
- *Alignement réduit au choix d'ENCRIVE* (`JUR-G02` alignement réduit à un choix technique ; ET-06) — l'outil ne réalise pas seul la stratégie : l'organisation du bouclage doit changer.
- *Chiffres de l'annexe 1.2 ignorés* (`JUR-T08` exploiter toutes les annexes) — l'écart entre 3 000 et 5 000 abonnés par an, et entre 20 % et 80 %, fonde le diagnostic.
- *Développements sur le droit de la presse, le statut coopératif ou un chiffrage* (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle d'alignement stratégique (SAM), Henderson et Venkatraman, 1993 | deux axes, quatre domaines, perspectives d'alignement | `henderson_venkatraman_1993` ; F01 § 1 | modèle théorique |

---

### 1.2 – L'organisation de la fonction numérique et la maturité numérique de la rédaction (3,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) » ; `1.2.d` « Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) ».

**Annexes mobilisées** : annexes 1.3 (DSI, équipe produit, mises en production, incident, arbitrages ; grille et observations), 1.1 (effectif, organigramme), 1.2 (demandes en attente) et 1.7 (modèles d'organisation, CMMI).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèle bimodal présenté (mode 1 de stabilité, mode 2 d'exploration, dans une même fonction SI) et appliqué : DSI en mode 1, équipe produit en mode 2 | 0,5 |
| a-2 | Intérêt (bouclage protégé, site qui évolue vite) et limites (dépendance du mode 2 au mode 1, incident de mars 2027, absence d'arbitrage, cultures opposées, frontière brouillée par ENCRIVE), appuyés sur les faits | 0,5 |
| a-3 | Deux règles d'articulation précises (arbitrage commun des priorités ; règles de mise en production selon le risque, ou engagement de service interne) | 0,5 |
| b-1 | Évaluation de la maturité définie (échelle de niveaux de pratiques de plus en plus organisées ; niveaux du CMMI) ; règle de la dimension la moins avancée appliquée | 0,5 |
| b-2 | Rédaction du siège : chaque dimension positionnée et justifiée par un fait ; niveau 2 (géré), malgré le niveau 3 de l'usage des outils | 0,5 |
| b-3 | Agences : chaque dimension positionnée et justifiée ; niveau 1 (initial), l'agence de la vallée restant au niveau 1 malgré sa production | 0,5 |
| b-4 | Deux actions qui portent chacune des dimensions au niveau 2, couvrant ensemble les quatre dimensions | 0,5 |

**Réponse attendue**

*1.2 a) – Le modèle bimodal : intérêt, limites et deux règles*

Le **modèle bimodal** (F01 § 4 ; annexe 1.7) fait coexister, dans une même fonction système d'information, deux modes de travail : un **mode 1**, tourné vers la **stabilité**, la fiabilité et la sécurité des applications cœur, avec des changements planifiés et peu fréquents ; un **mode 2**, tourné vers l'**exploration** et la rapidité, avec des cycles courts, des essais et des ajustements fréquents. VALBRUNE MÉDIAS est bimodale de fait depuis 2023 : la **DSI** (22 personnes) est le mode 1, qui fait tourner le système éditorial, l'outil des abonnements et la facturation, la paie et les postes, avec une mise en production par mois ; l'**équipe produit numérique** (18 personnes) est le mode 2, qui fait évoluer le site, l'application et les lettres par cycles de deux semaines. Depuis juin 2027, les deux sont réunies sous votre direction (0,5 pt).

**Intérêt et limites pour VALBRUNE MÉDIAS** (0,5 pt) :

| Intérêt | Limites |
|---|---|
| protéger ce qui ne doit pas tomber : le bouclage de 22 h 30, sept jours sur sept, et la facturation des abonnés (31 M€ de ventes papier, annexe 1.1) | **le mode 2 dépend du mode 1** : le site s'appuie sur l'outil des abonnements de la DSI ; l'incident de mars 2027 (connexion de tous les abonnés bloquée pendant quatre heures) montre ce que coûte un changement mal coordonné |
| laisser l'équipe produit expérimenter vite sur le site et l'application, là où se joue l'objectif de 50 000 abonnés | **deux vitesses que personne n'arbitre** : 26 cycles mais 12 mises en production ; 110 demandes en attente ; « c'est celui qui insiste le plus qui est servi » |
| répartir les compétences : exploitation et sécurité d'un côté, conception de produits numériques de l'autre | **deux cultures qui s'opposent** (« la stabilité d'abord » contre « nous perdons des semaines ») : le risque est une DSI perçue comme un frein et une équipe produit tentée de contourner les règles |
| | **une frontière qui se brouille** : avec ENCRIVE, le même outil sert le bouclage du papier et la publication en ligne ; on ne peut plus séparer les deux modes par les outils |

Le modèle reste pertinent pour le journal, à condition d'organiser le lien entre les deux modes au lieu de les juxtaposer.

**Deux règles d'articulation** (0,5 pt) :
1. **Un arbitrage commun des priorités** : toutes les demandes (rédaction, abonnements et marketing, publicité, DSI) entrent dans une liste unique, ordonnée tous les quinze jours, au rythme des cycles, par une instance que vous présidez, avec le rédacteur en chef, la directrice des abonnements et du marketing, le DSI et la responsable du produit ; une part fixe de la capacité de la DSI est réservée aux demandes de l'équipe produit, avec un délai de traitement annoncé.
2. **Des règles de mise en production selon le risque** : une amélioration qui ne touche ni l'outil des abonnements ni le système éditorial (une page éditoriale du site, une rubrique de l'application) peut être livrée à la fin de chaque cycle, après des essais validés ensemble ; une modification qui touche le cœur (connexion des abonnés, bouclage) passe par la fenêtre de la DSI, avec son accord ; aucune mise en production les soirs de bouclage sensibles ni les soirs de grands événements.

*1.2 b) – La maturité numérique de la rédaction et des agences*

**Évaluer la maturité numérique** consiste à situer les pratiques d'une organisation sur une échelle de niveaux, du plus improvisé au plus organisé, dimension par dimension, pour mesurer l'écart à une cible et fixer une progression. La grille de l'annexe 1.3 s'inspire des **cinq niveaux de maturité du CMMI** (initial, géré, défini, quantitativement géré, en optimisation ; annexe 1.7) : au niveau 2, les pratiques sont organisées équipe par équipe ; au niveau 3, elles sont communes à toute l'organisation. Selon la règle de l'annexe, une entité n'atteint un niveau que si **toutes ses dimensions** l'atteignent (0,5 pt).

**Positionnement** (0,5 pt pour le siège, 0,5 pt pour les agences) :

| Dimension | Rédaction du siège | Agences |
|---|---|---|
| Usage des outils numériques | **3** : les 100 journalistes publient eux-mêmes sur le site, avec les mêmes outils et un guide écrit pour toute la rédaction | **1** : 6 journalistes sur 60 publient en ligne, « chacun à sa manière » ; textes et photos des correspondants par messagerie |
| Production pour le numérique | **2** : publication en ligne d'abord aux sports et à la locale de Valbrune, « à l'initiative » des chefs de service ; les autres services écrivent pour le papier | **1** : les agences écrivent pour le papier, mises en ligne le lendemain par d'autres ; seule l'agence de la vallée atteint le niveau 2 (résultats du dimanche en ligne le soir même) |
| Données d'audience | **2** : relevé hebdomadaire lu par trois chefs de service, sans présentation en conférence de rédaction | **1** : aucune donnée reçue, aucun accès à l'outil de mesure |
| Formation au numérique | **2** : formations à la demande des chefs de service, 35 journalistes formés depuis 2025 | **1** : aucune formation depuis 2023 |
| **Niveau retenu** | **2 – Géré** : l'usage des outils est au niveau 3, mais trois dimensions restent au niveau 2 | **1 – Initial** : toutes les dimensions au niveau 1 ; l'agence de la vallée reste au niveau 1, faute d'avancée sur les trois autres dimensions |

Cet écart pèse sur le plan : l'information locale, qui fait s'abonner les lecteurs, naît surtout dans les agences, qui sont les moins avancées.

**Deux actions pour porter les agences au niveau 2** (0,5 pt) : il faut porter **les quatre dimensions** au niveau 2, sinon le niveau ne change pas.
1. **Équiper et former chaque agence à la publication en ligne** (usage des outils, formation) : accès à l'outil du site, puis à ENCRIVE, pour tous les journalistes d'agence ; consignes de publication écrites par agence ; sessions de formation à la demande des chefs d'agence, animées par les éditeurs web de l'équipe produit, qui connaissent déjà les articles des agences.
2. **Étendre la pratique de l'agence de la vallée à toutes les agences** (production, données d'audience) : chaque chef d'agence désigne chaque jour les informations publiées en ligne avant le papier (résultats, faits locaux) ; il reçoit le relevé d'audience hebdomadaire de son édition et un accès à l'outil de mesure d'audience, pour juger ce qui intéresse ses lecteurs.

**Réponses tolérées**
- Présentation d'autres modèles d'organisation (centralisé, décentralisé, fédéré, externalisé), si le modèle bimodal est développé et appliqué.
- Règle d'articulation sous la forme d'un engagement de service interne entre la DSI et l'équipe produit (délai de traitement des demandes, fenêtres supplémentaires, essais communs), ou d'une petite équipe mixte qui gère les liens entre le site et l'outil des abonnements.
- Positionnement de l'agence de la vallée à part, si la règle de la dimension la moins avancée est appliquée (niveau 1).
- Production des agences positionnée au niveau 2, au motif que l'agence de la vallée publie certaines informations en ligne avant le papier à l'initiative de son chef d'agence, si le candidat conclut que les agences restent au niveau 1 global (règle de la dimension la moins avancée).
- Actions qui visent la rédaction du siège en plus des agences (par exemple, présenter l'audience chaque jour en conférence de rédaction pour atteindre le niveau 3), si les deux actions demandées portent les agences au niveau 2.

**Erreurs fréquentes**
- *Bimodal confondu avec une organisation hybride entre interne et externe* (F01 § 8) — les deux modes sont internes à la fonction SI.
- *Modèle présenté sans les faits de l'annexe 1.3, ou recommandation de supprimer l'un des deux modes sans justification* (`JUR-G05` analyser les déséquilibres organisationnels et recommander de façon réaliste).
- *Niveau global donné par la meilleure dimension ou par une moyenne* (règle de l'annexe) — le siège est au niveau 2, pas au niveau 3.
- *Niveau affirmé sans fait de l'annexe* (`JUR-T08`).
- *CMMI présenté comme une certification obligatoire, ou maturité confondue avec la capacité des processus de COBIT 2019* (F01 § 8) ; *formation traitée comme un plan de gestion des compétences ou sous l'angle du droit du travail* (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles d'organisation de la DSI, dont le modèle bimodal | mode 1 et mode 2, forces et limites | F01 § 4 | notion de cours |
| CMMI, version 3.0 (2023), CMMI Institute (ISACA) | cinq niveaux de maturité ; grille inspirée de ses niveaux | `cmmi_v3` ; F01 § 5, F02 § 5 | en vigueur |
| Comitologie du SI | instance d'arbitrage des priorités | F02 § 6 | notion de cours |

---

### 1.3 – L'architecture cible et les impacts du système éditorial ENCRIVE (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.a` « Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente […] » ; `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (note de cadrage, schéma de l'existant, projet de contrat, positions internes), 1.1 (système d'information) et 1.7 (service en ligne).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Architecture cible lisible : ENCRIVE au centre, en ligne chez PAGINOR ; liens avec la photothèque, les abonnements, l'audience, les lettres, l'imprimeur, les correspondants ; ce qui disparaît (système de 2012, outil du site, ressaisies) ; base des archives à part | 0,5 |
| a-2 | Appréciation selon la cohérence (saisie unique, contenu unique pour tous les supports ; mais liens avec les abonnements et l'audience non inclus, archives à part) et la dépendance (un seul éditeur pour tout le cycle, versions imposées, assistance, localisation, réversibilité, prix) | 0,5 |
| b-1 | Impacts organisationnels : maquettistes, secrétaires de rédaction, journalistes, DSI qui pilote un service au lieu d'exploiter des serveurs ; accompagnement du changement | 0,5 |
| b-2 | Impacts juridiques (en principe : contrat de service, données personnelles hébergées et traitées par un tiers, ce qui appelle un accord sur leur protection (RGPD, en principe), réversibilité, localisation) et comptables (en principe : dépense d'investissement remplacée par une dépense d'exploitation annuelle et révisable) | 0,5 |

**Réponse attendue**

*1.3 a) – L'architecture cible et son appréciation*

**L'architecture cible** (0,5 pt) peut être présentée en tableau :

| Élément | Rôle dans la cible | Liens |
|---|---|---|
| **ENCRIVE** (service en ligne de PAGINOR, hébergé chez un fournisseur d'informatique en nuage) | écrire une fois ; publier d'abord en ligne ; mettre en page le papier à partir de modèles ; fiches de référence | référentiel unique des contenus du journal |
| Correspondants et journalistes, au siège, en agence ou en reportage | saisie et dépôt dans ENCRIVE, depuis un navigateur | espace de dépôt des correspondants, à la place de la messagerie |
| Site, application, lettres d'information | alimentés par ENCRIVE, sans ressaisie | ENCRIVE → site et application ; ENCRIVE → outil d'envoi des lettres |
| Imprimeur | reçoit les pages produites par ENCRIVE | ENCRIVE → imprimeur, chaque soir |
| Photothèque | fournit les photos et leurs légendes | photothèque ↔ ENCRIVE (inclus au contrat) |
| Outil des abonnements | ouvre les articles réservés aux abonnés | outil des abonnements → ENCRIVE et site (à développer ou sur devis) |
| Outil de mesure d'audience | affiche l'audience de chaque article dans ENCRIVE | site et application → mesure → ENCRIVE (à développer ou sur devis) |
| Base des archives numérisées | reste à part | aucun lien prévu |
| **Disparaissent** | système éditorial de 2012 et ses serveurs du siège ; outil de gestion des contenus du site ; copies, ressaisies et chargements manuels de photos ; liens copiés à la main pour les lettres | — |

**Appréciation** (0,5 pt) :
- **Cohérence** : forte sur le cœur. Un seul référentiel des contenus, une saisie unique et un circuit unique de la rédaction à tous les supports suppriment les ruptures de l'existant (annexe 1.4 B) et servent la rédaction « numérique d'abord ». La cohérence reste incomplète là où se joue l'objectif 1 : les liens avec l'outil des abonnements et la mesure d'audience ne sont pas inclus au contrat, et la base des archives reste à part. Sans ces liens, la rédaction ne verrait pas l'audience de ses articles dans son outil, et chaque lien serait développé au coup par coup.
- **Dépendance** : très forte. Tout le cycle de production, papier comme numérique, dépendrait d'un seul éditeur et de son hébergeur : versions installées à la date choisie par PAGINOR, assistance de 9 heures à 18 heures en semaine alors que le bouclage a lieu à 22 h 30 tous les jours, disponibilité mesurée en heures ouvrées, aucune garantie les soirs d'élection, localisation des données non précisée, réversibilité réduite à une phrase, prix révisable sans plafond. Le journal dépendait déjà d'un petit éditeur, mais il gardait ses serveurs et ses données au siège.

La cible est cohérente avec la stratégie ; elle n'est acceptable que si la dépendance est encadrée par la négociation (question 1.4) et si les liens avec les abonnements et l'audience sont prévus.

*1.3 b) – Les impacts du passage à ENCRIVE*

**Impacts organisationnels** (0,5 pt) :
- **Maquettistes** (12) : ils ne dessinent plus chaque page ; ils conçoivent et ajustent les modèles, et gardent la main sur les pages spéciales ; le métier passe de la production à la conception.
- **Secrétaires de rédaction** (18) : ils relisent et hiérarchisent pour tous les supports, tout au long de la journée ; leur rythme quitte le seul soir du bouclage, ce qui suppose de revoir l'organisation des équipes.
- **Journalistes** : tous, agences comprises, publient eux-mêmes en ligne et d'abord en ligne, depuis le siège, les agences ou le terrain ; la conférence de rédaction ne peut plus raisonner seulement en pages du lendemain.
- **DSI** : elle n'exploite plus de serveurs pour le système éditorial ; elle pilote un service fourni par un tiers (suivi des niveaux de service, des versions, des liens avec les autres outils) et désigne un administrateur fonctionnel d'ENCRIVE.
- Ces changements, source d'inquiétude (annexe 1.4 D), exigent un accompagnement : explication des nouveaux rôles, formation à l'outil, calendrier de bascule par étapes.

**Impacts juridiques et comptables, en principe** (0,5 pt) :
- **Juridiques** : le journal ne possède plus l'outil ; il en a l'usage par un contrat de service, dont les clauses (niveaux de service, versions, réversibilité, localisation des données, prix) deviennent le seul moyen de maîtriser l'outil. Ses données, articles non publiés compris, sont hébergées par PAGINOR et par son hébergeur : PAGINOR traite pour le journal des données personnelles (comptes des utilisateurs, personnes citées dans les contenus) ce qui appelle un accord sur leur protection (RGPD, en principe). Le journal reste responsable de ses données, de ses accès et de ses usages, même dans un service en ligne (annexe 1.7).
- **Comptables** : la dépense change de nature. Le système de 2012 était une **dépense d'investissement**, renouvelée tous les dix ans environ et étalée sur sa durée d'utilisation ; ENCRIVE est une **dépense d'exploitation** annuelle, fonction du nombre d'utilisateurs et révisable chaque année. La dépense est lissée, mais elle devient permanente et son montant dépend des révisions de prix (inquiétude de la directrice administrative et financière). La transition fera coexister un temps les deux dépenses (maintenance du système de 2012, abonnement d'ENCRIVE).

**Réponses tolérées**
- Schéma en couches (utilisateurs, applications, données, hébergement) ou en blocs reliés par des flèches légendées, s'il porte les mêmes éléments et un commentaire.
- Mention du terme anglais *vendor lock-in* pour la dépendance, ou d'autres critères en complément (sécurité, souveraineté, coût), si la cohérence et la dépendance sont traitées.
- Impacts comptables formulés comme un passage de dépenses d'investissement (CAPEX) à des dépenses d'exploitation (OPEX), sans règle comptable.
- Mention de nouveaux métiers (administrateur fonctionnel, responsable du contrat) dans les impacts organisationnels.
- Qualification de PAGINOR comme sous-traitant au sens du RGPD, en principe ; elle n'est pas exigée (la qualification des parties relève de l'UE 1).

**Erreurs fréquentes**
- *Cartographie de l'existant recopiée à la place de la cible, ou schéma sans légende ni commentaire* (`JUR-T10` schéma lisible ; F03 § 7).
- *« En service en ligne, le fournisseur est responsable de tout »* (ET-30 ; F03 § 5.2) — le journal reste responsable de ses données et de ses accès.
- *Architecture réduite à une liste technique de serveurs* (ET-20 ; limite du programme).
- *Analyse juridique du contrat, développement sur le droit d'auteur des contenus, écritures ou règles comptables détaillées* (`JUR-T07` ; limites du programme 1.4) — le principe suffit.
- *Impacts organisationnels traités comme un plan social ou sous l'angle du droit du travail* (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Service en ligne, responsabilité partagée, réversibilité, dépendance | modèle SaaS ; dépense d'exploitation au lieu d'investissement | F03 § 5 ; F04 § 1 et § 6 | notion de cours |
| Architecture cible et solution « tout en un » | schéma commenté ; intégration et dépendance | F03 § 4 et § 6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | accord sur la protection des données hébergées par un tiers, en principe ; sous-traitant en réponse tolérée | `rgpd` ; F04 § 4 | applicable depuis le 25/05/2018 |

---

### 1.4 – La préparation de la négociation avec PAGINOR (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.d` « Méthodologie de négociation contractuelle et analyse des risques ». Limites : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.4 (projet de contrat, conditions commerciales, positions internes, maintenance du système de 2012), 1.2 (bouclage de 22 h 30) et 1.7 (négociation).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois objectifs hiérarchisés et justifiés par l'annexe 1.4 : service adapté au bouclage et aux grands événements, puis sortie et données maîtrisées, puis coût encadré | 0,5 |
| 2 | Une concession acceptable, échangée contre un objectif ; un point de rupture et la solution de repli qui le rend crédible (maintenance du système de 2012 jusqu'à la fin de 2029) | 0,5 |
| 3 | Deux risques que la négociation doit couvrir, chacun relié à une proposition du projet de contrat | 0,5 |

**Réponse attendue**

Préparer une négociation, c'est fixer avant de rencontrer l'autre partie ce que l'on veut obtenir, dans quel ordre, ce que l'on peut céder et en échange de quoi, ce en deçà de quoi on ne signe pas, et ce que l'on fera si l'on ne signe pas (solution de repli) ; c'est aussi constituer l'équipe (DSI, rédaction en chef, direction administrative et financière, sous votre conduite) et maîtriser le calendrier.

**Trois objectifs hiérarchisés** (0,5 pt) :
1. **Un service adapté au métier d'un quotidien** (priorité absolue) : disponibilité mesurée et assistance pendant les heures de bouclage, jusqu'à 23 h 30 au moins, sept jours sur sept ; capacité renforcée garantie, sur demande préalable, les soirs d'élection et de grands événements ; aucune nouvelle version installée la veille ou le soir d'un tel événement, et un calendrier des versions annoncé à l'avance. Sans cela, l'outil menace le cœur de l'activité.
2. **Une sortie et des données maîtrisées** : un plan de réversibilité (restitution de tous les articles, pages, photos et données associées dans un format ouvert et documenté, assistance, délai, essai de restitution), la localisation des données précisée dans l'Union européenne, et les liens avec l'outil des abonnements et la mesure d'audience inclus dans le service. C'est la réponse à la dépendance relevée en question 1.3.
3. **Un coût encadré** : révision annuelle du prix plafonnée, par exemple selon un indice public ; durée initiale plus courte ou possibilité de sortie à mi-parcours. C'est la demande de la directrice administrative et financière.

**Une concession et un point de rupture** (0,5 pt) :
- **Concession acceptable** : accepter la durée de cinq ans souhaitée par PAGINOR, en échange d'un prix dont la révision est plafonnée et d'un plan de réversibilité ; ou renoncer à la remise de 15 % liée à une signature avant le 31 décembre 2027, pour ne pas négocier sous la pression du calendrier, puisque la signature n'est visée qu'au premier trimestre 2028.
- **Point de rupture** : pas de signature sans assistance et disponibilité couvrant le bouclage, ni sans réversibilité écrite. **Solution de repli** : rester sur le système de 2012, dont la maintenance est assurée jusqu'à la fin de 2029, le temps de trouver un autre accord, au prix d'un retard du plan. Ce repli rend le point de rupture crédible.

**Deux risques que la négociation doit couvrir** (0,5 pt ; deux parmi les suivants) :

| Risque | Ce qui le crée dans le projet de contrat | Ce que la négociation doit obtenir |
|---|---|---|
| **Dépendance à PAGINOR** (*lock-in*) | réversibilité « à convenir », versions imposées, liens avec les autres outils « sur devis » | plan de réversibilité, formats ouverts, liens inclus |
| **Indisponibilité au moment du bouclage ou d'un grand événement** | assistance de 9 heures à 18 heures en semaine, disponibilité mesurée en heures ouvrées, aucune garantie les soirs d'élection | niveaux de service couvrant le bouclage et les grands événements |
| **Dérive du coût** | engagement de cinq ans, reconduction tacite, prix révisé sans plafond | plafond de révision, durée ou sortie encadrée |
| **Perte de maîtrise des données** | localisation non précisée, hébergeur inconnu, contenus non publiés hébergés hors du siège | localisation dans l'Union européenne, accord sur les traitements de données personnelles |

**Réponses tolérées**
- Autre hiérarchie, si elle est justifiée par l'annexe : par exemple la réversibilité en premier, au motif qu'elle conditionne tout le reste, pourvu que le service du bouclage figure parmi les trois objectifs.
- Concession portant sur les quatre versions par an, acceptées si leur calendrier est convenu avec la rédaction, ou sur le lien avec la mesure d'audience, développé plus tard.
- Point de rupture fixé sur le prix (révision sans plafond refusée), s'il est justifié par la position de la directrice administrative et financière.

**Erreurs fréquentes**
- *Liste de clauses rédigées comme un juriste, ou analyse de la validité du contrat* (`JUR-T07` ; limite du programme 1.4) — la question porte sur la préparation de la négociation.
- *Objectifs non hiérarchisés, ou sans lien avec les faits de l'annexe 1.4* (`JUR-T08`).
- *Point de rupture sans solution de repli*, ou solution de repli qui consiste à organiser une procédure de choix d'un autre prestataire (non demandée) (`JUR-T07`).
- *Choix d'un autre type de contrat (régie, forfait, infogérance)* — le service en ligne est choisi en principe.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Préparation de la négociation ; clauses critiques (niveaux de service, réversibilité, durée et prix) | objectifs, concession, point de rupture ; points à négocier | F04 § 0, § 3 et § 4 | notion de cours |
| Risques de la relation avec un prestataire | dépendance, dérive de coûts, non-conformité | F04 § 6 | notion de cours |

---

### 1.5 – La gouvernance de la documentation et des connaissances locales (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) » ; `1.6.a` « Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.5 (note de la documentaliste), 1.1 (correspondants, agences), 1.4 (module de fiches de référence d'ENCRIVE) et 1.7 (gestion des connaissances).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Gestion des connaissances définie (connaissances tacites et explicites ; identifier, formaliser, partager, mettre à jour, réutiliser ; pas la seule numérisation) ; stratégie du journal servie : connaissance du territoire comme actif commun, au service de la publication rapide et de la continuité après les départs | 0,5 |
| 2 | Trois rôles avec leurs responsabilités, adaptés au cas (sponsor, responsable du dispositif, référents locaux), et règles de mise à jour | 0,5 |
| 3 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats | 0,5 |

**Réponse attendue**

La **gestion des connaissances** est l'ensemble des démarches, des règles, des outils et des pratiques par lesquels une organisation identifie ses connaissances, celles qui sont écrites (explicites) comme celles que les personnes portent en elles (tacites), les formalise, les partage, les tient à jour et les réutilise. Elle ne se réduit pas à la numérisation des documents : un module de fiches, comme celui d'ENCRIVE, n'est qu'un support.

**La stratégie servie** (0,5 pt avec la définition) : pour *Le Valbrunois*, la connaissance du territoire (420 communes, leurs élus, leurs associations, leurs fêtes) est un **actif commun** dont dépend l'information locale, celle qui fait s'abonner les lecteurs. Aujourd'hui, elle est dispersée (14 tableurs, des carnets personnels), en partie fausse (un même maire avec trois numéros, un tiers des fiches des maires non à jour un an et demi après les élections municipales de 2026) et elle se perd à chaque départ (45 correspondants partis en 2026, 30 communes restées plus de trois mois sans correspondant). La gouvernance proposée sert trois buts de la stratégie : **rendre explicites** les savoirs des correspondants, **les partager** entre le siège et les neuf agences dans un outil unique, consultable depuis l'écran de rédaction, et **les tenir à jour** sous la responsabilité de personnes désignées. Elle sert directement la rédaction « numérique d'abord » : les 20 minutes passées à chercher un contact retardent d'autant la mise en ligne.

**Trois rôles et leurs responsabilités** (0,5 pt) :

| Rôle | Titulaire proposé | Responsabilités |
|---|---|---|
| **Sponsor** | le rédacteur en chef, M. Gaëtan LAMBERNE | porte le dispositif devant la rédaction ; inscrit la tenue des fiches dans l'organisation des agences ; fixe les objectifs annuels ; arbitre les moyens |
| **Responsable du dispositif** (gestionnaire des connaissances) | Mme Martine OSSELANGE et le service de la documentation | conçoit le modèle commun de fiche et le classement par commune ; fixe les règles de création et de mise à jour ; reprend les 14 tableurs dans le module d'ENCRIVE en supprimant les doublons ; contrôle la qualité ; calcule les indicateurs ; anime le réseau des référents |
| **Référent local** | un par agence, le chef d'agence ou un journaliste qu'il désigne | valide les fiches des communes de son agence ; organise leur mise à jour après chaque changement (élections, nouvelle présidence d'association) et au moins une fois par an ; recueille, à l'arrivée et au départ de chaque correspondant, le calendrier des manifestations et ses contacts publics |

**Règles** : toute fiche a un référent et une date de dernière revue ; une fiche non revue depuis un an est signalée ; les carnets personnels sont versés dans le module, pour leur seule partie publique ; les contacts confidentiels des journalistes n'y figurent jamais.

**Deux indicateurs de pilotage** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de fiches locales à jour | fiches revues depuis moins de 12 mois / fiches actives × 100 | module de fiches de référence d'ENCRIVE (date de dernière revue de chaque fiche), après la reprise des 14 tableurs | mensuelle | au moins 90 % à la fin de 2028 | processus |
| Taux de communes couvertes par une fiche complète | communes dont la fiche a un référent, un contact local désigné et un calendrier des manifestations à jour / 420 communes × 100 | module de fiches de référence d'ENCRIVE, contrôlé par le service de la documentation | trimestrielle | 100 % à la fin de 2028 | processus |

**Réponses tolérées**
- Quatrième rôle de contributeur (journalistes et correspondants, qui complètent les fiches) ou rôle de la DSI (administration du module), en complément ; sponsor confié à la directrice générale.
- Autres indicateurs, s'ils sont complets :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Délai moyen de recherche d'un contact local | somme des durées de recherche relevées / nombre de recherches relevées | enquête menée deux semaines par an auprès des journalistes d'agence | semestrielle | moins de 5 minutes en 2028 | processus |
| Taux de consultation des fiches par les journalistes | journalistes ayant consulté au moins une fiche dans le mois / journalistes × 100 | journaux de consultation du module de fiches d'ENCRIVE | mensuelle | au moins 80 % | apprentissage |
| Part des communes sans contact local depuis plus de trois mois | communes sans correspondant ni contact local désigné depuis plus de trois mois / 420 communes × 100 | module de fiches et liste des correspondants tenue par les agences | trimestrielle | 0 % | client |

**Erreurs fréquentes**
- *Gestion des connaissances réduite à l'installation du module d'ENCRIVE ou à la numérisation des tableurs* (ET-21 ; limite du programme) — sans responsables, règles et indicateurs, le module se viderait comme les tableurs.
- *Indicateurs incomplets ou génériques* (ET-18 ; `JUR-A02` justifier chaque choix).
- *Rôles génériques sans titulaire du cas, ou responsabilités confondues* (`JUR-T01`).
- *Développement du modèle SECI, de la gestion des compétences ou du statut des correspondants* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des connaissances : connaissances tacites et explicites ; gouvernance (rôles, règles, indicateurs) ; appropriation | dispositif et gouvernance | F06 § 1 et § 2 | notion de cours |

---

### 1.6 – La proposition de certifier les photos par une chaîne de blocs (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations » ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO ». Limites : aucun développement de chaîne de blocs ni de contrat intelligent ; effets environnementaux intégrés à l'analyse.

**Annexes mobilisées** : annexes 1.6 (courriel, éléments de la DSI), 1.7 (ISO 22739, MiCA) et la présentation (objectif 4 : empreinte environnementale).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de blocs définie (registre répliqué, blocs chaînés par des empreintes, consensus, publique) ; apports de la proposition (preuve d'existence et d'intégrité à une date, vérifiable par tous) | 0,5 |
| a-2 | Limites tirées de l'annexe (versions et empreintes multiples, photos non vérifiées avant publication, lecteurs qui ne vérifient pas, preuve de travail et objectif 4, crypto-actifs à acheter et à détenir, un seul acteur qui écrit) ; alternative du registre centralisé ; avis motivé ; affirmation finale corrigée | 0,5 |
| b-1 | MiCA : ce qu'il régit (l'agrément du prestataire auquel le journal achèterait et confierait les crypto-actifs des frais ; aucune obligation propre au journal) et ce qu'il ne régit pas (inscription des empreintes, certification des photos, la chaîne elle-même) ; ISO 22739 : vocabulaire commun, sans exigence | 0,5 |

**Réponse attendue**

*1.6 a) – Opportunité, limites, alternative et affirmation corrigée*

Une **chaîne de blocs** est un registre distribué, répliqué entre de nombreux nœuds sans administrateur central, où les transactions sont regroupées en blocs chaînés par des empreintes : modifier un bloc passé changerait toutes les empreintes suivantes et serait rejeté (inaltérabilité pratique). Les nouveaux blocs sont validés selon une règle de **consensus** ; une chaîne **publique** est ouverte à tous. L'**empreinte** d'une photo est une courte suite de caractères calculée à partir du fichier : la moindre modification du fichier change l'empreinte (vocabulaire de l'ISO 22739:2024 ; F11 § 1).

**Les apports** (0,5 pt avec la définition) : l'inscription prouverait qu'un fichier précis a été enregistré par le journal à une date donnée, sans que le lecteur ait à faire confiance au journal ni au prestataire ; elle afficherait une démarche contre les images falsifiées, préoccupation réelle après la photo d'inondation partagée 20 000 fois.

**Les limites** (0,5 pt avec l'alternative et la correction) :
- **La preuve porte sur le fichier, pas sur la vérité de l'image** : une photo envoyée par un correspondant, dont l'origine n'est pas vérifiée avant publication, serait « certifiée » même si c'était un montage ; la chaîne garantit ce qu'on y inscrit, pas ce qui est juste.
- **Les empreintes ne correspondront presque jamais** : chaque photo existe en plusieurs versions (recadrées, compressées), et une image partagée sur les réseaux sociaux est de nouveau compressée ; son empreinte ne sera plus celle qui a été inscrite. Le montage de l'inondation n'a jamais été publié : la chaîne aurait seulement montré son absence du registre, ce qui suppose qu'un lecteur aille vérifier.
- **Les lecteurs ne vérifient pas** : sans outil simple sur le site ou dans l'application, la preuve reste théorique.
- **Coût et environnement** : même regroupées une fois par heure, ce qui limite leur poids propre, les inscriptions associent le journal à une chaîne publique à preuve de travail, mécanisme très consommateur d'énergie, à rebours de l'objectif 4 du plan ; les frais, payés en crypto-actifs au cours variable, obligent le journal à en acheter, à les détenir et à protéger les clés qui y donnent accès.
- **Aucun besoin de confiance partagée** : un seul acteur, le journal, inscrit ses propres photos ; selon la grille d'opportunité (F11 § 2.2), une chaîne de blocs n'est utile que si plusieurs acteurs qui ne se font pas confiance écrivent dans un même registre.

**L'alternative** : un **registre centralisé** tenu par le journal, à partir de la photothèque, qui enregistre déjà l'auteur, la date et l'empreinte de chaque photo : le registre des photos publiées, toutes versions comprises, horodaté et signé électroniquement, est consultable par tous sur le site, avec un outil de vérification simple. Il coûte peu, ne consomme pas d'énergie supplémentaire notable et ne demande aucun crypto-actif ; sa valeur repose sur la confiance accordée au journal, qui est justement ce que les lecteurs lui accordent, et sur la protection du registre contre toute modification.

**Avis** : la proposition n'est pas opportune en l'état ; le registre centralisé répond mieux au besoin, à condition de vérifier l'origine des photos avant publication et d'apprendre aux lecteurs à vérifier.

**Affirmation corrigée** : « Avec la chaîne de blocs, nous pourrons prouver qu'une photo identique à celle que nous avons publiée a été enregistrée par le journal à une date donnée. Elle n'empêchera ni la fabrication ni la diffusion de fausses photos, et elle ne dira pas si une photo publiée est vraie. »

*1.6 b) – MiCA et ISO 22739*

**MiCA** (0,5 pt avec ISO 22739) : d'après l'annexe 1.7, le règlement encadre l'offre au public de crypto-actifs et leur admission à la négociation, l'émission de jetons qui visent une valeur stable et l'agrément des prestataires de services sur crypto-actifs. Dans ce projet :
- il **ne régit pas** l'inscription des empreintes des photos, la certification de leur origine, ni la chaîne de blocs elle-même : le journal n'émet ni n'offre au public aucun crypto-actif ;
- il **intervient** de façon indirecte, pour les frais : MiCA ne vise pas le journal, simple acheteur et détenteur de crypto-actifs ; il régit le prestataire auquel le journal s'adresserait pour échanger des euros contre des crypto-actifs et, le cas échéant, pour les conserver. Ce prestataire doit être agréé : depuis le 02/07/2026, seuls les prestataires agréés selon MiCA peuvent exercer en France. Si le prestataire de Valbrune achetait et conservait ces crypto-actifs pour le compte du journal, il devrait lui-même être agréé.

**ISO 22739:2024** : norme de **vocabulaire** ; elle fixe le sens des termes (registre distribué, bloc, nœud, consensus, jeton…) et permet au journal, au prestataire et aux administrateurs de parler des mêmes choses. Elle ne fixe aucune exigence, ne se certifie pas et ne dit pas si le projet est pertinent.

**Réponses tolérées**
- Limite environnementale nuancée par l'effet du regroupement (environ 24 inscriptions par jour, de faible poids marginal), si le candidat relève l'image donnée par l'usage d'une chaîne à preuve de travail.
- Variante hybride : registre centralisé dont une empreinte d'ensemble est ancrée de temps en temps sur une chaîne publique économe en énergie, si le candidat montre que l'essentiel de la preuve reste le registre du journal.
- Mention du rôle des règles de vérification des photos avant publication, sans développement sur les outils de détection.
- Pour MiCA, réponse qui s'interroge sur la situation du prestataire, si celle du journal est traitée ; aucune analyse juridique n'est attendue.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (ET-08) ; *inaltérabilité présentée comme une garantie de vérité de la donnée inscrite* (F11 § 2.3, oracles).
- *Opportunités sans limites, effets énergétiques oubliés* (ET-19 ; limite du programme).
- *MiCA présenté comme cadre comptable ou fiscal, ou comme applicable à toute utilisation d'une chaîne de blocs* (ET-35) ; *ISO 22739 présentée comme une norme d'exigences ou certifiable* (F11 § 6).
- *Développement technique de la chaîne, d'un contrat intelligent, ou analyse juridique de la valeur de la preuve* (`JUR-T07` ; limites du programme 3.3).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués : fonctionnement, grille d'opportunité, limites | chaîne publique, consensus, empreinte, oracles, énergie | F11 § 1 et § 2 | notion de cours |
| ISO 22739:2024, vocabulaire des chaînes de blocs et des registres distribués | termes du domaine | `iso_22739_2024` / F11 § 3.4 | en vigueur (2e édition, 2024) |
| Règlement (UE) 2023/1114 (MiCA) : offre au public, jetons visant une valeur stable, prestataires agréés, en principe | principe donné en annexe 1.7 | `mica` / F11 § 3.1 | applicable depuis le 30/12/2024 |
| Fin de la période transitoire des anciens prestataires français (depuis le 02/07/2026, seuls les prestataires agréés selon MiCA exercent) | principe donné en annexe 1.7 | `mica_transition_psan` / F11 § 3.1 | période transitoire close le 01/07/2026 |
