# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 22

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner le système d'information sur « Valbrunois 2030 » et préparer le nouveau système éditorial | 13 | 1.1 à 1.6 | `exercices/ex64_alignement_redaction_maturite_systeme_editorial` |
| 2 – Organiser et exploiter les données des contenus, des lecteurs et des archives | 13 | 2.1 à 2.4 | `exercices/ex65_contenus_conversions_entrepot_archives` |
| 3 – Piloter, sécuriser et rendre plus sobre le numérique du journal | 14 | 3.1 à 3.5 | `exercices/ex66_couts_publication_sources_sobriete_site` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « VALBRUNOIS 2030 » ET PRÉPARER LE NOUVEAU SYSTÈME ÉDITORIAL (13 points)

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

---

## DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DES CONTENUS, DES LECTEURS ET DES ARCHIVES (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des contenus et de leur publication | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 L'entrepôt de données de l'audience, des abonnements et des contenus | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) ; `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 2 |
| 2.3 Ce qui déclenche les abonnements | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 5 |
| 2.4 Les archives et la gouvernance des contenus et des données | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques ; `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression | 3,5 |
| **Dossier 2 – Organiser et exploiter les données des contenus, des lecteurs et des archives** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, entrepôt et lac de données, dimensions de la qualité, chaîne de traitement, analyses descriptive et exploratoire, choix d'une représentation, patrimoine immatériel et valeur des données, gouvernance des données) environ 3 points (la moitié des items 2.1-1, 2.1-5, 2.2 a-1, 2.2 a-2, 2.2 b-1, 2.3 a-1, 2.3 b-1, 2.3 c-2, 2.4 a-1, 2.4 b-1 et 2.4 b-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10 points, soit plus de 75 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Le modèle des contenus et de leur publication (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (sept entités, une association à cardinalité 0,1, deux associations plusieurs à plusieurs, dont une porteuse d'un attribut). Aucune requête ; modèle physique seulement nommé. Le modèle ne décrit ni la relecture ni la validation des articles.

**Annexes mobilisées** : annexe 2.1 (contenus et publications, numéros différents d'un outil à l'autre, communes saisies à la main, 420 communes et neuf éditions, règles de gestion RG1 à RG7) ; annexe 1.1 (neuf éditions locales, site, application, douze lettres d'information, système éditorial et outil du site).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Sept entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; support et commune traités en entités, avec une justification (douze lettres distinctes ; commune rattachée à une édition) | 0,5 |
| 2 | Associations relever, couvrir, diffuser et utiliser, avec leurs cardinalités lues dans les deux sens (article jamais publié, rubrique ou support sans article) | 0,5 |
| 3 | Publication traitée en entité (un article publié plusieurs fois) ; association paraitre à cardinalité 0,1 du côté de la publication (papier seulement), numéro de page dans la publication | 0,5 |
| 4 | Associations plusieurs à plusieurs rediger, porteuse du rôle, et concerner, avec leurs cardinalités (1,n pour l'article dans rediger ; 0,n des deux côtés de concerner) | 0,5 |
| 5 | Règles de passage énoncées ; modèle logique de neuf tables, clés primaires, clés étrangères (#), clé étrangère facultative #code_edition, tables Redaction et Localisation à clé composée | 0,5 |

**Réponse attendue**

**Le modèle conceptuel des données** représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). C'est ce que demande Mme DRAVENAC : décrire les contenus « une fois pour toutes, indépendamment de tout outil », alors qu'aujourd'hui le système éditorial et l'outil du site donnent chacun leur numéro au même article. Les identifiants sont soulignés.

Entités et attributs (item 1) :
- **Article** (<u>num_article</u>, titre, date_creation, type_article) (RG1) ;
- **Rubrique** (<u>code_rubrique</u>, libelle_rubrique) (RG2) ;
- **Auteur** (<u>code_auteur</u>, nom_auteur, categorie_auteur) (RG3) ;
- **Commune** (<u>code_commune</u>, nom_commune) (RG4) ;
- **Edition** (<u>code_edition</u>, nom_edition) (RG5) ;
- **Support** (<u>code_support</u>, libelle_support, type_support) (RG6) ;
- **Publication** (<u>id_publication</u>, date_publication, heure_publication, num_page) (RG7).

Le **support** est une entité, et non un simple attribut de la publication, parce que chacune des douze lettres d'information est un support distinct, qui a son libellé et son type, et qu'un support peut exister sans avoir encore rien diffusé. La **commune** est une entité, parce qu'elle a son code et qu'elle est rattachée à une édition locale (RG5) : un code unique met fin aux « Valbrune », « VALBRUNE » et « Valbrune centre » saisis à la main sur le site (annexe 2.1 A). Le type d'article et la catégorie d'auteur restent des attributs : les règles ne leur donnent aucune propriété propre (F07 § 2).

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| relever | Article **1,1** — Rubrique **0,n** | un article relève d'une seule rubrique ; une rubrique nouvellement créée peut ne compter aucun article (RG2) |
| rediger (rôle) | Article **1,n** — Auteur **0,n** | un article est rédigé par au moins un auteur ; un auteur peut n'avoir signé aucun article ; le rôle (rédaction ou photo) dépend du couple article-auteur (RG3) |
| concerner | Article **0,n** — Commune **0,n** | un article concerne aucune, une ou plusieurs communes ; une commune peut n'être concernée par aucun article (RG4) |
| couvrir | Edition **1,n** — Commune **1,1** | chaque commune est couverte par une seule édition ; une édition couvre plusieurs communes (RG5) |
| diffuser | Publication **1,1** — Article **0,n** | une publication diffuse un seul article ; un article peut être publié plusieurs fois, ou jamais (RG7) |
| utiliser | Publication **1,1** — Support **0,n** | une publication se fait sur un seul support ; un support nouvellement créé peut n'avoir rien diffusé (RG6, RG7) |
| paraitre | Publication **0,1** — Edition **1,n** | une publication papier paraît dans une seule édition ; une publication en ligne n'est rattachée à aucune ; une édition reçoit de nombreuses publications (RG7) |

Trois points font la qualité du modèle (items 2 à 4) :
- la **publication est une entité** (item 3), avec son propre identifiant, sa date et son heure : c'est elle qui permet de publier le même article plusieurs fois (papier dans deux éditions, site, application, lettres, mise à jour), et de mesurer le délai entre la création d'un article et sa première publication en ligne, comme le souhaite Mme DRAVENAC ;
- l'association **paraitre** a une cardinalité **0,1** du côté de la publication : seule une publication papier paraît dans une édition ; le **numéro de page** est un attribut de la publication, vide en ligne. Une publication papier ne paraît que dans une édition : un article repris dans deux éditions fait l'objet de deux publications ;
- le **rôle** est un attribut de l'association **rediger**, car il dépend à la fois de l'article et de l'auteur (le même correspondant est photographe d'un article, rédacteur d'un autre) ; RG3 limite chaque auteur à un rôle par article, ce qui permet une clé composée du seul couple article-auteur.

Le modèle n'exprime pas par ses seules clés qu'une publication papier doit avoir une édition et une page, ni qu'une publication en ligne n'en a pas : c'est une règle de contrôle à programmer (valorisé, non exigé).

**Le modèle logique** (item 5) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (relever, couvrir, diffuser, utiliser, paraitre), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée si la cardinalité est 1,1, et peut rester vide si elle est 0,1 (paraitre) ;
3. une association dont toutes les pattes ont une cardinalité maximale n (rediger, concerner) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; les attributs de l'association (le rôle) en deviennent des colonnes.

- Rubrique (<u>code_rubrique</u>, libelle_rubrique)
- Article (<u>num_article</u>, titre, date_creation, type_article, #code_rubrique)
- Auteur (<u>code_auteur</u>, nom_auteur, categorie_auteur)
- Edition (<u>code_edition</u>, nom_edition)
- Commune (<u>code_commune</u>, nom_commune, #code_edition)
- Support (<u>code_support</u>, libelle_support, type_support)
- Publication (<u>id_publication</u>, date_publication, heure_publication, num_page, #num_article, #code_support, #code_edition)
- Redaction (<u>#num_article, #code_auteur</u>, role)
- Localisation (<u>#num_article, #code_commune</u>)

Dans Publication, `#code_edition` et `num_page` sont **facultatives** : elles restent vides pour une publication sur le site, dans l'application ou dans une lettre. Le modèle physique (types, index sur les clés étrangères, listes fermées des types d'articles, des catégories d'auteurs, des rôles et des types de supports) se déduirait du modèle logique ; il n'est pas demandé. Les noms des auteurs sont des données personnelles : le modèle s'en tient à ce que demande la gestion des contenus.

**Réponses tolérées**
- Publication modélisée par une association ternaire entre l'article, le support et une entité Date (ou Calendrier), si le candidat montre comment il distingue deux publications du même article sur le même support le même jour ; il perd alors en lisibilité, et l'édition reste à rattacher.
- Édition rattachée à toutes les publications avec une valeur « en ligne », si le candidat le dit et le justifie ; la cardinalité 0,1 reste préférable.
- Rôle placé dans la clé de Redaction (un auteur à la fois rédacteur et photographe du même article), si le candidat écarte explicitement la restriction de RG3.
- Cardinalité minimale 1 pour la rubrique, l'édition ou le support (1,n), si le candidat la justifie : elle ne change pas le modèle logique.
- Noms différents pour les tables d'association (Signature, Concerne), notation Merise ou « pattes de corbeau », dès lors que le schéma est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou clé étrangère placée du mauvais côté (#id_publication dans Article).
- *Publication réduite à des attributs de l'article* (date et support de publication dans Article) — un article ne pourrait être publié qu'une fois, contrairement à RG7.
- *Cardinalité 1,1 de la publication dans paraitre* — elle imposerait une édition aux publications en ligne.
- *Rôle placé dans Auteur ou dans Article* — le rôle dépend du couple article-auteur.
- *Table d'association oubliée* pour rediger ou concerner, ou clé composée incomplète.
- *Relecture ou validation modélisée* — l'annexe 2.1 l'exclut expressément ; *requêtes écrites* (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, attribut d'association, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |

---

### 2.2 – L'entrepôt de données de l'audience, des abonnements et des contenus (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », architecture d'un entrepôt en quatre couches et choix entre entrepôt et lac ; `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », rapprochement des identifiants et qualité des données des lecteurs ; `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », dimensions de la qualité appliquées aux constats de doublons de l'annexe 2.2. Pas de schéma en faits et dimensions, aucun dimensionnement technique, aucun nom de logiciel ; les protocoles ne sont pas détaillés.

**Annexes mobilisées** : annexe 2.2 (note de M. TRÉMOULAS : cinq sources, identifiants, contrôle de 1 000 abonnés, extractions mensuelles, deux chiffres d'août 2027, demandes des directions, proposition d'un lac) ; annexe 2.5 (RGPD, en principe) ; annexe 1.1 (outils du système d'information, 30 000 abonnés numériques, 150 000 inscrits, équipe produit).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Entrepôt défini ; architecture en quatre couches appliquée au cas : cinq sources, alimentation (extraction, nettoyage, rapprochement, chargement), entrepôt par sujets, restitution par destinataire | 0,5 |
| a-2 | Choix de l'entrepôt justifié par les besoins de l'annexe 2.2 (indicateurs stables et partagés, données structurées, chiffres incontestés) ; lac défini et écarté, avec la limite de la conservation sans limite de chaque clic ; place éventuelle d'un lac plus tard | 0,5 |
| b-1 | Deux mesures précises : rapprochement des identifiants (identifiant unique, table de correspondance, règles) et prévention à la source (compte unique relié au numéro d'abonné, définitions communes) ; dimensions de la qualité nommées | 0,5 |
| b-2 | Un indicateur complet (formule, source, fréquence, cible, axe), relié aux constats de l'annexe 2.2 | 0,5 |

**Réponse attendue**

*2.2 a) – L'architecture de l'entrepôt et le choix de l'entrepôt*

**Un entrepôt de données** (item a-1) est une base orientée sujet, intégrée, historisée et non volatile, structurée pour l'analyse et la décision ; ses données sont extraites des applications de gestion, contrôlées et transformées à l'alimentation selon un schéma défini à l'avance (F07 § 1 et 6). Pour VALBRUNE MÉDIAS, il réunirait une fois pour toutes, avec les mêmes définitions, ce que les deux analystes rapprochent à la main chaque mois.

| Couche | Ce qu'elle fait à VALBRUNE MÉDIAS |
|---|---|
| **Sources** | outil des abonnements et de la facturation (abonnés, offres, canal et date de souscription) ; site et application (comptes, lectures des lecteurs connectés) ; outil d'envoi des lettres (inscrits, ouvertures, clics) ; outil de mesure d'audience (visites agrégées par article, jour, moment, appareil) ; système éditorial (articles, rubriques, auteurs, communes, publications, selon le modèle de la question 2.1) |
| **Alimentation** (extraction, transformation, chargement) | extraction automatique chaque nuit ; **nettoyage** (formats de courriel, doublons, communes écrites de plusieurs façons) ; **rapprochement** : un identifiant unique du lecteur et un numéro unique de l'article, communs au système éditorial et au site ; **transformation** selon des définitions écrites (nouvel abonné, abonnement déclenché, visite) ; **pseudonymisation** des lecteurs pour les analyses ; chargement, avec un journal des rejets |
| **Entrepôt** | données organisées par sujets (audience, abonnements, contenus et publications, lecteurs pseudonymisés), historisées depuis 2026, non modifiées après chargement ; magasins de données pour la rédaction (audience par rubrique, édition et commune), le marketing (parcours des inscrits aux lettres et des lecteurs jusqu'à l'abonnement) et la direction (plan « Valbrunois 2030 ») ; droits d'accès selon les besoins |
| **Restitution** | relevé quotidien de l'audience de la veille pour la conférence de rédaction ; analyses du marketing ; tableau de bord mensuel du plan pour le comité de direction, avec un seul chiffre des nouveaux abonnés |

Gains attendus : les huit jours de rapprochement mensuel des analystes sont libérés pour l'analyse ; les chiffres d'un mois sont connus le lendemain, et non vers le 20 du mois suivant ; le comité de direction ne reçoit plus deux chiffres (520 et 470) pour le même mois.

**Le choix de l'entrepôt plutôt que d'un lac** (item a-2). Un **lac de données** stocke des données brutes et hétérogènes, dont le schéma n'est défini qu'à la lecture, pour l'exploration ; sans gouvernance, il devient un « marécage » (F07 § 1 et 6.2). Ici, l'entrepôt l'emporte :
- **les besoins** sont des indicateurs récurrents, définis et partagés (audience par rubrique, abonnements déclenchés, tableau de bord du plan), et la directrice générale veut « des chiffres que personne ne conteste » : c'est la finalité d'un entrepôt, dont les données sont contrôlées et transformées avant d'être chargées ; un lac laisserait chaque direction calculer ses propres chiffres, comme aujourd'hui ;
- **les données** sont des tables structurées (annexe 2.2) ; la difficulté n'est pas leur variété, mais l'absence d'identifiant commun, que l'alimentation de l'entrepôt traite ;
- **verser « chaque clic de chaque lecteur, sans limite de durée »** pour « voir plus tard » contredit les principes de l'annexe 2.5 : des données personnelles collectées pour des finalités déterminées, limitées au nécessaire et conservées pendant une durée limitée ; et le plan demande de valoriser les données des lecteurs « sans trahir leur confiance ».

Un lac pourrait servir plus tard, pour un usage précis et gouverné : par exemple les pages et les photos des archives, données non structurées (question 2.4), ou des analyses exploratoires ponctuelles.

*2.2 b) – Cohérence et qualité des données des lecteurs*

**Deux mesures** (item b-1), qui visent l'**unicité**, la **cohérence** entre les outils et l'**exactitude** des données des lecteurs (F07 § 8.3) :
1. **Le rapprochement des identifiants dans l'alimentation de l'entrepôt.** Chaque lecteur reçoit un identifiant unique, et une table de correspondance relie son numéro d'abonné, ses comptes du site, ses courriels d'inscription aux lettres et, s'il l'accepte, son témoin de navigation. Les règles de rapprochement sont écrites (courriel identique, puis nom et adresse postale de l'abonnement), et les cas douteux sont vérifiés par la relation avec les abonnés. Le contrôle de l'annexe 2.2 en montre l'enjeu : sur 1 000 abonnés, 150 ont plusieurs comptes, 100 ont un courriel différent d'un outil à l'autre et 50 sont inscrits deux fois à la même lettre.
2. **La prévention à la source et des définitions communes.** À la souscription en ligne, le compte du site est créé ou relié au numéro d'abonné, sans second compte possible ; les comptes en double repérés sont fusionnés avec l'accord du lecteur ; le courriel est vérifié à la création ; l'inscription à une lettre reconnaît un courriel déjà inscrit. Les notions sont définies une fois pour toutes : un nouvel abonné est compté à la date de souscription de l'outil des abonnements, ce qui met fin aux deux chiffres d'août. La directrice des abonnements et du marketing est responsable de ces données ; la DSI applique les contrôles.

**L'indicateur** (item b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'abonnés numériques en doublon | nombre d'abonnés numériques ayant plus d'un compte sur le site / nombre d'abonnés numériques × 100 | table de correspondance des identifiants de l'entrepôt, contrôlée à chaque chargement | mensuelle, présentée au comité de direction avec le tableau de bord du plan | moins de 2 % à la fin de 2028, contre 15 % dans le contrôle de septembre 2027 | processus (BSC) |

**Réponses tolérées**
- Architecture présentée en schéma plutôt qu'en tableau, ou avec une couche de stockage intermédiaire (zone de préparation), dès lors que les quatre couches sont appliquées au cas (`JUR-T10`).
- Choix d'un « lakehouse » (lac doté d'une zone structurée et contrôlée), si le candidat montre que la zone structurée joue le rôle de l'entrepôt et qu'il limite la conservation des données brutes.
- Rapprochement présenté comme un référentiel unique des lecteurs, s'il reste appliqué aux identifiants de l'annexe 2.2.
- Autre seconde mesure précise : contrôle mensuel d'un échantillon d'abonnés, règles de saisie au guichet et au téléphone, nettoyage initial des 150 000 inscrits aux lettres.
- Autre indicateur complet : taux de rapprochement des abonnés numériques à un compte du site, écart entre le nombre de nouveaux abonnés de l'outil des abonnements et celui de l'entrepôt, délai de mise à disposition des chiffres du mois.

**Erreurs fréquentes**
- *Entrepôt et lac confondus* (`ET-24`), ou lac retenu parce qu'il est « plus moderne », sans rapport avec les besoins.
- *Décisionnel réduit à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'un logiciel de tableaux de bord », sans alimentation ni rapprochement.
- *Architecture générique* (`JUR-T01`) — quatre couches récitées sans les cinq sources, les identifiants ni les demandes des directions.
- *Détail technique* (`JUR-T12`) — serveurs, volumes, protocoles ou logiciels nommés : non demandés.
- *Données personnelles ignorées* (`JUR-D04`) — conservation sans limite de chaque clic acceptée sans discussion.
- *Indicateur incomplet* (`ET-18`) — sans formule, sans source ou sans cible.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt et lac de données, alimentation | définitions et choix | F07 § 1 et 6 ; F08 § 1 | notion de cours |
| Dimensions de la qualité des données | définitions | F07 § 8.3 | notion de cours |
| Fiche d'indicateur à cinq champs | méthode | F08 § 3 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : finalités, minimisation, durée de conservation limitée | principe donné en annexe 2.5 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.3 – Ce qui déclenche les abonnements (5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique […] » ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model » ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun algorithme, aucun outil à choisir ; lecture critique des corrélations et des biais, reliée au plan « Valbrunois 2030 ».

**Annexes mobilisées** : annexe 2.3 (abonnements souscrits en 2026, tableaux par rubrique, par moment et par appareil, parcours d'abonnement, limites, affirmation de M. LAMBERNE) ; annexe 2.2 (identifiants, extractions en tableurs) ; annexe 1.1 (30 000 abonnés numériques, objectif de 50 000 en 2030, abonnements numériques 7 M€ contre 31 M€ pour le papier).

**Barème indicatif (5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement définie ; collecte et nettoyage, chacun avec une limite de l'annexe 2.3 (témoins refusés, abonnements non rattachés ; rapprochement à la main dans un tableur) | 0,5 |
| a-2 | Structuration et analyse, chacune avec une limite (découpage des rubriques de juin 2026 ; attribution au dernier article lu) | 0,5 |
| a-3 | Restitution, avec une limite (parts lues comme exhaustives, sans note de méthode) ; conclusion | 0,5 |
| b-1 | Analyses descriptive et exploratoire distinguées, chacune appliquée à l'annexe 2.3 | 0,5 |
| b-2 | Constat sur l'écart entre visites et abonnements, argumenté et lu dans les tableaux (faits divers, enquêtes, vie des communes), avec sa portée | 0,5 |
| b-3 | Deuxième constat argumenté (articles réservés aux abonnés, rendement des enquêtes, moments ou appareils) | 0,5 |
| b-4 | Troisième constat argumenté, présenté comme une piste à vérifier | 0,5 |
| c-1 | Affirmation appréciée : audience et abonnement distingués, biais de l'attribution et des articles réservés, corrélation et causalité, risque pour le plan ; conclusion nuancée | 0,5 |
| c-2 | Représentation choisie et justifiée (barres horizontales appariées par rubrique, triées par écart), avec ce qu'il faut éviter | 0,5 |
| c-3 | Diagnostic de dix lignes au plus : constat, cause probable, fragilité des chiffres, recommandations reliées au plan | 0,5 |

**Réponse attendue**

*2.3 a) – La chaîne de traitement des abonnements déclenchés*

**La chaîne de traitement des données** (item a-1) est la suite des étapes par lesquelles des données brutes deviennent une information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Ce n'est pas un outil, mais une démarche, avec des règles écrites et des responsables à chaque étape ; une limite non traitée à une étape se retrouve dans la décision. Pour les abonnements déclenchés :

| Étape | Ce que fera la chaîne | Limite de l'annexe 2.3 qu'elle traite |
|---|---|---|
| **Collecte** | chargement automatique des visites (outil de mesure d'audience), des lectures des lecteurs connectés (site), des souscriptions et de leur canal (outil des abonnements) et des articles avec leur rubrique (système éditorial) ; au téléphone et au guichet, une question posée à la souscription (« qu'est-ce qui vous a décidé ? ») | un visiteur sur trois refuse le témoin : ses visites et son abonnement échappent à l'analyse ; 2 000 abonnements sur 6 000, soit un tiers, ne sont rattachés à aucun article, dont ceux des lecteurs âgés qui s'abonnent par téléphone |
| **Nettoyage** | rapprochement automatique et tracé des lecteurs, des abonnements et des articles par les identifiants uniques de la question 2.2, journal des rejets | les chiffres viennent d'extractions rapprochées à la main dans un tableur, sans trace des choix faits |
| **Structuration** | nomenclature des rubriques écrite et datée ; reclassement tracé article par article (articles sur les commerces) et correspondance des rubriques (« Associations et loisirs »), qui permettent de recalculer 2025 ; définition écrite de l'abonnement déclenché | depuis le 1er juin 2026, « Vie des communes » a absorbé une rubrique et une partie d'une autre ; les articles de janvier à mai ont été reclassés à la main ; 2026 n'est pas comparable à 2025 |
| **Analyse** | attribution comparée selon plusieurs règles : dernier article, premier article, ensemble des articles lus dans le mois ; distinction entre articles gratuits et réservés aux abonnés ; parts rapportées au nombre d'articles de chaque rubrique | seul le dernier article lu compte, alors que les lecteurs ont lu une douzaine d'articles dans le mois qui précède leur abonnement ; une rubrique où tout est réservé déclenche mécaniquement l'offre d'abonnement |
| **Restitution** | tableau de bord qui affiche la part des abonnements non rattachés et une note de méthode, mis à jour chaque jour | des parts présentées sans ces limites ont nourri l'affirmation de M. LAMBERNE au comité de direction |

**Conclusion** (item a-3) : les limites de l'annexe 2.3 ne sont pas des erreurs de calcul, mais des choix de mesure et des trous de collecte non documentés. La chaîne les traite par des règles écrites et des contrôles, une fois pour toutes, et non par le tableur des analystes ; c'est la condition pour arbitrer les moyens de la rédaction sur des chiffres fiables.

*2.3 b) – Analyse descriptive, analyse exploratoire et trois constats*

**Les deux démarches** (item b-1) (F08 § 2) :
- l'**analyse descriptive** dit ce qui s'est passé, par des totaux, des parts et des évolutions : en 2026, 6 000 abonnements numériques ont été souscrits, dont 4 000 rattachés à un article ; les faits divers font 35 % des visites ;
- l'**analyse exploratoire** recherche, en croisant les variables, des profils, des écarts, des anomalies et des liens, pour formuler des **hypothèses** à vérifier : ici, comparer la part des visites et la part des abonnements de chaque rubrique, de chaque moment et de chaque appareil, et rapprocher ces écarts de la part d'articles réservés aux abonnés ou du parcours d'abonnement. Elle ne prouve rien par elle-même : elle oriente les analyses et les tests suivants.

**Trois constats** parmi les suivants (item b-2 pour le premier, items b-3 et b-4 pour les deux autres : le fait lu dans les tableaux, son interprétation et sa portée) :
1. **L'audience et l'abonnement ne viennent pas des mêmes rubriques** (constat sur l'écart, obligatoire). Les faits divers font 35 % des visites, mais seulement 10 % des abonnements déclenchés : l'écart le plus fort, 25 points. À l'inverse, la vie des communes fait 15 % des visites et 30 % des abonnements, et les enquêtes 5 % et 20 %. La vie des communes, les enquêtes et l'économie locale, c'est-à-dire l'information locale propre au journal, font 30 % des visites et 65 % des abonnements ; les faits divers et les services pratiques, la moitié des visites et 15 % des abonnements. Le sport local est à l'équilibre (20 % et 20 %). Portée : ce qui attire le visiteur n'est pas ce qui le fait payer.
2. **Les enquêtes ont un rendement exceptionnel, mais en partie mécanique.** Avec 3 % des articles publiés en ligne, elles déclenchent 20 % des abonnements. Mais elles sont toutes réservées aux abonnés, contre 10 % des faits divers et aucun service pratique : un lecteur arrêté par un article réservé se voit proposer l'abonnement, ce qui gonfle la part des rubriques les plus réservées. Le lien n'est pas mécanique pour autant : rapportée aux visites, l'économie locale, réservée à 60 %, déclenche une fois et demie sa part des visites (15 % contre 10 %), et la vie des communes, réservée à 50 %, deux fois (30 % contre 15 %). Hypothèse à vérifier : la valeur perçue des contenus exclusifs, et pas seulement la barrière de l'abonnement.
3. **On s'abonne le soir et en fin de semaine.** Le soir, la nuit et la fin de semaine font 40 % des visites, mais 60 % des abonnements ; le matin en semaine, 35 % des visites et 20 % des abonnements. Le matin, on vient chercher l'information rapide ; le soir et le week-end, on a le temps de lire et de décider. Portée : publier et mettre en avant les contenus réservés à ces moments.
4. **Le téléphone convertit mal.** Il fait 70 % des visites mais 45 % des abonnements, alors que l'ordinateur fait 20 % des visites et 40 % des abonnements. Une piste : le parcours d'abonnement en six écrans sur téléphone, contre une seule page sur ordinateur. Mais les lecteurs sur ordinateur peuvent aussi être plus âgés ou plus attachés au journal : l'hypothèse se vérifie en simplifiant le parcours et en comparant avant et après.

*2.3 c) – L'affirmation de M. LAMBERNE, la représentation et le diagnostic*

**L'affirmation** (item c-1) « les faits divers font notre audience, donc ils font nos abonnés » est à moitié vraie, et sa conclusion ne suit pas :
- la prémisse est exacte : les faits divers sont la première rubrique de l'audience, 35 % des visites, avec 15 % des articles ;
- le « donc » confond **audience** et **abonnement** : les faits divers ne déclenchent que 10 % des abonnements, la part la plus faible après les services pratiques ; plus de faits divers, c'est sans doute plus de visites, pas forcément plus d'abonnés, alors que le plan vise 50 000 abonnés numériques en 2030 et non une audience ;
- les chiffres la tempèrent dans les deux sens : la règle du dernier article lu peut sous-estimer les faits divers, si un lecteur les découvre par eux avant de s'abonner après une enquête ; seuls 10 % d'entre eux sont réservés, ce qui leur laisse peu d'occasions de déclencher l'offre ; un tiers des abonnements n'est pas rattaché ;
- une relation observée n'est pas une cause (`ET-26`) : on ne peut conclure ni que les faits divers font les abonnés, ni l'inverse, sans tester, par exemple en réservant une partie des faits divers sur une période et en mesurant les abonnements selon plusieurs règles d'attribution.

Conclusion : l'affirmation n'est pas fondée en l'état ; les faits divers ont un rôle d'appel, mais l'abonnement vient de l'information locale propre au journal. Publier davantage de faits divers risque de détourner des moyens de la rédaction des enquêtes et de la vie des communes, qui font les abonnés.

**La représentation** (item c-2) : un **graphique en barres horizontales appariées**, une ligne par rubrique, avec deux barres côte à côte (part des visites, part des abonnements déclenchés), de couleurs distinctes, triées par écart, des faits divers (- 25 points) aux enquêtes et à la vie des communes (+ 15 points), sur un axe commun qui part de zéro. Il montre d'un coup d'œil, pour chaque rubrique, si elle attire plus qu'elle ne convertit ; un graphique en haltères (deux points reliés par un trait) ou un nuage de points (visites en abscisse, abonnements en ordonnée, avec la diagonale où les deux parts sont égales) conviennent aussi. Une note rappelle que les parts ne portent que sur les abonnements rattachés et les visiteurs qui acceptent le témoin. À éviter : deux graphiques en secteurs côte à côte, qui empêchent la comparaison rubrique par rubrique, la 3D et un axe tronqué (F08 § 5).

**Le diagnostic** (item c-3), en dix lignes au plus, par exemple :

<!-- note -->
L'audience et l'abonnement ne viennent pas des mêmes contenus. Les faits divers font 35 % des visites mais 10 % des abonnements ; la vie des communes, les enquêtes et l'économie locale, 30 % des visites, en déclenchent 65 %. On s'abonne pour l'information locale introuvable ailleurs, surtout le soir et le week-end. Ces chiffres sont fragiles : un tiers des abonnements n'est rattaché à aucun article, et seul le dernier lu compte. Je recommande de ne pas augmenter les faits divers, de renforcer enquêtes et vie des communes, de simplifier l'abonnement sur téléphone et de fiabiliser la mesure avant d'arbitrer les moyens de 2028.
<!-- /note -->

**Réponses tolérées**
- Autres découpages de la chaîne (stockage distinct de la structuration, décision en étape propre), si chaque étape porte une limite de l'annexe 2.3.
- Constat lu par article : la part des abonnements rapportée à la part des articles croît avec la part réservée, des services pratiques aux enquêtes ; il est accepté s'il est présenté comme une piste (effet de la barrière d'abonnement) et non comme une preuve.
- Constats différents (sport local à l'équilibre, services pratiques gratuits mais déclencheurs de 5 % des abonnements), s'ils sont lus dans les tableaux et interprétés ; ordres de grandeur (« deux fois », « sept fois plus de visites ») acceptés.
- Analyse diagnostique présentée comme une variante de l'analyse exploratoire, si la recherche d'hypothèses est bien dite.
- Appréciation plus sévère ou plus nuancée de l'affirmation, si elle distingue audience et abonnement et tient compte d'au moins deux limites.
- Représentation en barres verticales groupées ou en tableau à cellules colorées, si le choix est justifié par le message (écart par rubrique).
- Diagnostic d'une autre forme (constat, causes, recommandations), s'il tient en dix lignes et se relie au plan.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — « les enquêtes font les abonnés » ou « les faits divers ne servent à rien », sans les limites de l'attribution ni l'effet des articles réservés.
- *Chiffres lus sans leurs limites* (`JUR-D06`) — parts lues comme si tous les abonnements étaient rattachés, ou 2026 comparé à 2025 malgré le nouveau découpage.
- *Analyses descriptive et exploratoire confondues*, ou exploratoire présentée comme une preuve.
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) — « un tableau de bord suffit ».
- *Calcul statistique ou algorithme* (`JUR-T07`) — corrélations calculées, modèle d'attribution à programmer : hors attente ; *outil décisionnel à choisir* : non demandé.
- *Diagnostic sans lien avec la stratégie* (`JUR-T03`) — constats juxtaposés sans conséquence pour l'objectif de 50 000 abonnés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement et chaîne décisionnelle (collecte, nettoyage, structuration, analyse, restitution) | définitions et méthode | F08 § 1 | notion de cours |
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 | notion de cours |
| Choix d'une représentation, biais, corrélation et causalité | méthode | F08 § 5 | notion de cours |

---

### 2.4 – Les archives et la gouvernance des contenus et des données (3,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », archives du journal comme actif, valeur d'usage et d'échange, risques ; `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques » ; `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », cycle de vie des archives. Limites : monétisation abordée de façon critique ; ni calcul de valeur, ni traitement comptable ; aucun droit d'auteur ni droit voisin (les droits incertains sur les photos sont un fait) ; RGPD et AI Act en principe, d'après l'annexe 2.5 ; gouvernance illustrative, non normative.

**Annexes mobilisées** : annexe 2.4 (fonds, qualité, photos d'auteurs extérieurs, personnes, conservation, usages, absence de responsable, proposition de MNÉSYRA, positions) ; annexe 2.5 (RGPD, AI Act, DAMA-DMBOK) ; annexe 1.1 (archives numérisées, trois collèges de sociétaires, conseil d'administration, plan « Valbrunois 2030 », chiffre d'affaires, résultat proche de l'équilibre).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Patrimoine immatériel défini ; valeur d'usage, d'échange et stratégique des archives appliquée au cas | 0,5 |
| a-2 | Au moins trois risques tirés de l'annexe 2.4 (perte, obsolescence, qualité, données personnelles, droits incertains donnés comme un fait, confiance, absence de responsable) | 0,5 |
| a-3 | Apports et limites de la proposition de MNÉSYRA (somme, texte corrigé et index ; irréversibilité, perte d'exclusivité, copie complète en un lieu non précisé, photos et personnes, confiance des sociétaires), AI Act en principe | 0,5 |
| a-4 | Conclusion argumentée : ne pas signer en l'état, préalables et conditions d'une éventuelle licence | 0,5 |
| b-1 | Un principe pour chacun des quatre enjeux, appliqué au cas | 0,5 |
| b-2 | Cycle de vie des archives, étape par étape, appliqué au cas ; stockage et archivage distingués | 0,5 |
| b-3 | Instance qui décide d'une licence, sa composition et sa façon de décider (critères, avis, consultation des sociétaires lecteurs) | 0,5 |

**Réponse attendue**

*2.4 a) – Les archives, un patrimoine immatériel : valeur, risques et proposition de MNÉSYRA*

**Un patrimoine immatériel** (item a-1) est un ensemble d'actifs sans substance physique (données, contenus, savoirs, marques) que l'organisation maîtrise et dont elle attend des avantages futurs ; sa valeur tient à ses usages et à sa rareté, et elle se perd si l'actif est mal conservé, mal décrit ou cédé sans maîtrise (F07 § 8.6 ; aucun traitement comptable n'est attendu). Les archives du *Valbrunois*, 1,3 million de pages et 2,5 millions de photos depuis 1945, en sont un :
- **valeur d'usage** : 2 000 recherches par an pour les journalistes ; la rubrique « Il y a cinquante ans », réservée aux abonnés et parmi les dix plus lues par eux, qui sert directement l'objectif d'abonnement du plan ;
- **valeur d'échange** : 1 500 commandes de reproductions par an (60 k€), le livre des 80 ans vendu à 8 000 exemplaires, et désormais l'intérêt d'une entreprise d'IA (400 k€ proposés) ;
- **valeur stratégique** : quatre-vingts ans de vie locale « qu'aucun concurrent n'a » (M. LAMBERNE), et un lien affectif avec les lecteurs, devenus sociétaires pour que le journal « reste celui de la vallée » : un actif de différenciation et de confiance.

Cette valeur reste en grande partie **latente** : un fonds mal décrit se cherche mal et se valorise mal.

**Les risques** (item a-2), parmi :
- **perte** : la base tourne sur deux serveurs dont la maintenance a cessé en 2024, et la seule sauvegarde est rangée dans la même salle : un sinistre détruirait à la fois les données et leur copie ; la panne de 2026 en est un signal ;
- **obsolescence** : les images sont dans un format propre au logiciel de 2010 ; si plus rien ne sait le lire, le fonds devient inutilisable ;
- **qualité** : un mot sur cinq mal reconnu dans les pages de 1945 à 1980, 45 % seulement des pages indexées par commune, aucune par personne, un million de photos anciennes de la base des archives sans légende ni date (seule la photothèque, depuis 2009, enregistre l'auteur et la date) : le fonds existe, mais une grande partie en est introuvable ;
- **usages incertains** : pour la plupart des 700 000 photos d'auteurs extérieurs, plus d'un quart des photos, le journal ne sait pas dans quelles conditions il peut les réutiliser (fait donné par l'annexe, sans analyse juridique) ;
- **données personnelles** : les pages et les photos citent ou montrent des centaines de milliers d'habitants ; toute réutilisation nouvelle doit respecter les principes de l'annexe 2.5 (finalités compatibles, minimisation) ;
- **confiance et gouvernance** : aucun responsable n'est désigné, personne ne sait qui peut autoriser un usage nouveau (« Je ne sais pas qui pourrait signer une licence », dit Mme OSSELANGE), et 1 200 sociétaires lecteurs demandent à être consultés ; une décision mal conduite abîmerait la confiance que le plan veut préserver.

**La proposition de MNÉSYRA** (item a-3) :
- **apports** : 400 k€ en une fois, soit, comme le relève Mme MONTESSAC, plus de six années de ventes de reproductions, pour un journal dont le résultat est proche de l'équilibre ; surtout, le texte corrigé de toutes les pages et un index par commune et par personne, qui rendraient le fonds enfin exploitable ; une licence non exclusive, qui n'interdit pas d'autres usages ;
- **limites** :
  - **irréversibilité** : les contenus « ne pourront pas être retirés des modèles » : la décision engage le fonds au-delà des dix ans de la licence ;
  - **perte d'exclusivité et concurrence** : l'assistant de MNÉSYRA répondrait sur l'histoire de la zone depuis 1945, c'est-à-dire sur ce qui fait la rubrique « Il y a cinquante ans » et la différence du journal ; la licence pourrait détourner des lecteurs de l'abonnement ;
  - **prix** : une somme forfaitaire, sans lien avec l'usage qui sera fait du fonds ; sur dix ans, elle représente 40 k€ par an, moins que les seules reproductions, et moins de 1 % du chiffre d'affaires d'une année ;
  - **maîtrise des données** : une copie complète, chez un fournisseur en nuage, en un lieu non précisé, sans règle de sécurité ni de restitution ;
  - **périmètre** : la proposition porte sur toutes les photos, dont les 700 000 dont le journal ignore s'il peut les réutiliser, et sur les données de centaines de milliers d'habitants, réutilisées pour une finalité sans rapport avec leur publication ;
  - **confiance** : la position de Mme PELLESTRAN et des 1 200 signataires montre que la licence, décidée sans eux, contredirait l'objectif de valoriser les contenus « sans trahir la confiance » des lecteurs ;
  - **AI Act** (annexe 2.5, en principe) : MNÉSYRA, fournisseur de modèles d'IA à usage général, a des obligations de documentation depuis le 02/08/2025, que le journal peut lui demander de justifier ; le règlement ne règle pas pour autant la décision du journal, qui reste un choix de gouvernance.

**Conclusion** (item a-4) : ne pas signer en l'état avant le 31/12/2027. L'échéance imposée ne laisse le temps ni de désigner qui décide, ni de connaître le fonds, ni de consulter les sociétaires. Il est recommandé : d'abord, de désigner l'instance qui décide (question b) et de dresser l'inventaire du fonds (ce qui est décrit, ce dont l'usage est connu, ce qui contient des données personnelles) ; ensuite, de répondre à MNÉSYRA par une contre-proposition, si l'instance le décide : un périmètre limité aux pages dont le journal maîtrise l'usage, sans les photos d'auteurs extérieurs ; une durée courte ; des copies hébergées dans l'Union européenne, sécurisées et supprimées en fin de licence ; aucune réponse de l'assistant qui se substitue au journal, ou des réponses qui citent et renvoient vers lui ; une rémunération liée à l'usage ; la remise du texte corrigé et de l'index dans tous les cas, au besoin achetée comme une prestation distincte. Le refus pur reste une option légitime si l'instance juge que l'exclusivité et la confiance valent plus que la somme.

*2.4 b) – Une politique de gouvernance stratégique des contenus et des données*

**La gouvernance stratégique des données** fixe qui décide de quoi, selon quels principes et avec quels contrôles, pour que les données soient traitées comme un actif au service de la stratégie (F07 § 8). Le DAMA-DMBOK (annexe 2.5), référentiel de bonnes pratiques et non norme, place la gouvernance au centre de onze domaines, dont la qualité, la sécurité, les métadonnées, les documents et contenus : il sert de cadre, sans être appliqué tel quel (F07 § 8.2).

**Quatre principes** (item b-1), un par enjeu :

| Enjeu | Principe | Application à VALBRUNE MÉDIAS |
|---|---|---|
| **Qualité** | toute donnée et tout contenu sont décrits dès leur création, et un responsable répond de leur qualité | métadonnées obligatoires au versement (date, auteur, rubrique, communes, légende, conditions d'usage connues) ; programme de correction du texte et d'indexation des pages anciennes ; indicateurs de qualité suivis (part des pages indexées, part des photos légendées, taux de doublons des lecteurs) |
| **Conformité** | aucune donnée n'est utilisée hors des finalités pour lesquelles elle a été collectée, et l'organisme sait ce qu'il traite | registre des traitements (lecteurs, archives, entrepôt) ; minimisation et durées de conservation (pas de « chaque clic sans limite ») ; délégué(e) à la protection des données désigné(e) et consulté(e) sur tout usage nouveau ; aucun usage d'une photo dont les conditions de réutilisation ne sont pas connues |
| **Sécurité** | les données sont classées selon leur valeur et protégées en conséquence | archives classées comme actif critique : deux copies, dont une hors du siège, sur des matériels maintenus, contrôles d'intégrité réguliers ; droits d'accès à l'entrepôt selon les besoins ; données des lecteurs pseudonymisées pour l'analyse ; toute copie remise à un tiers encadrée |
| **Valorisation** | la valeur des contenus et des données sert d'abord la mission et l'abonnement ; toute valorisation externe est décidée, réversible et transparente | archives d'abord au service des abonnés (« Il y a cinquante ans », dossiers locaux, livres) ; licence externe instruite selon des critères écrits (exclusivité, réversibilité, données personnelles, usages connus, confiance) ; information des sociétaires |

**Le cycle de vie des archives** (item b-2), selon les étapes du programme (`2.3.b`, F07 § 8.4) :
1. **Création** : chaque page bouclée et chaque photo sont versées avec leurs métadonnées (auteur, date, légende, communes, conditions d'usage) ; les fonds anciens sont décrits par la correction du texte et l'indexation.
2. **Stockage** : deux copies au moins, dont une hors du siège, dans des formats ouverts et durables ; migration des images du format de 2010.
3. **Usage** : recherches de la rédaction, rubrique pour les abonnés, reproductions, livres, licences éventuelles, chacun selon des droits d'accès et des règles écrites.
4. **Archivage** : le fonds patrimonial est conservé sans limite de durée, car il est la mémoire du journal ; l'archivage n'est pas un simple stockage : il garantit l'intégrité, la lisibilité dans le temps et la traçabilité, par des contrôles réguliers et des migrations de formats.
5. **Suppression** : elle ne vise pas le fonds, mais les copies de travail, les doublons de photos, les extractions, les copies remises à un licencié à la fin de la licence, et les données dérivées sur les personnes (index par personne) qui ne servent plus une finalité.

**L'instance qui décide d'une licence** (item b-3) : un **comité des contenus et des données**, présidé par la directrice générale, réunit le rédacteur en chef, la directrice des abonnements et du marketing, la directrice administrative et financière, le directeur (la directrice) des opérations et du numérique, la documentaliste et le (la) délégué(e) à la protection des données. Le comité instruit toute demande de licence selon une grille écrite (valeur et prix, exclusivité, réversibilité, périmètre et usages connus, données personnelles, sécurité et localisation, effet sur l'abonnement et sur la confiance), recueille l'avis du (de la) délégué(e) à la protection des données, puis propose une décision. Une licence qui engage le fonds patrimonial, comme celle de MNÉSYRA, est décidée par le **conseil d'administration**, qui a adopté le plan « Valbrunois 2030 » et où siègent des représentants des lecteurs, après présentation aux sociétaires lecteurs, comme le demandent les 1 200 signataires. La décision est motivée, publiée auprès des sociétaires et revue à son échéance.

**Réponses tolérées**
- Autres formulations de la valeur (valeur informationnelle, de réputation, de connaissance), si elles s'appuient sur les usages de l'annexe 2.4.
- Recommandation d'accepter la licence avec de fortes conditions, ou de la refuser, si l'argumentation pèse les apports et les limites de l'annexe 2.4 ; une licence restreinte aux seules pages anciennes corrigées, ou un partenariat limité à la correction et à l'indexation, sont acceptés.
- Cycle de vie en sept étapes (collecte, stockage, traitement, partage, archivage, destruction…), s'il est appliqué aux archives.
- Instance différente (comité du numérique, comité de direction élargi), si sa composition associe la rédaction, les métiers, la protection des données et le numérique, et si les décisions engageant le fonds remontent au conseil d'administration.

**Erreurs fréquentes**
- *Monétisation sans regard critique* (limite du programme, partie 2.3 : « monétisation abordée de façon critique ») — « 400 k€, il faut signer », sans l'irréversibilité, l'exclusivité ni la confiance des sociétaires.
- *Analyse du droit d'auteur ou des contrats* (`JUR-T07`) — discussion de la propriété des photos ou de la validité des clauses : non demandée ; les droits incertains sont un fait.
- *Valeur chiffrée ou traitement comptable des archives* — aucun calcul de valeur n'est demandé.
- *Stockage et archivage confondus* — une sauvegarde dans la même salle n'est pas un archivage.
- *Référentiel confondu avec une norme ou un logiciel* (`ET-01`) — le DAMA-DMBOK est un corpus de bonnes pratiques.
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`) — MNÉSYRA entraîne des modèles qui génèrent du texte et des images.
- *Gouvernance purement technique ou générique* (`JUR-T01`, `JUR-T03`) — principes récités sans les archives, les sociétaires ni la proposition.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données comme actif, valeur d'usage et d'échange, monétisation critique | définitions | F07 § 8.6 | notion de cours |
| Gouvernance des données, qualité, cycle de vie et archivage | définitions et méthode | F07 § 8, 8.3 et 8.4 | notion de cours |
| DAMA-DMBOK : onze domaines autour de la gouvernance | principe donné en annexe 2.5 | `dama_dmbok2` / F07 § 8.2 | en vigueur (2e édition, 2017 ; révision 2024) |
| Règlement (UE) 2016/679 (RGPD) : finalités, minimisation, durée de conservation, registre, délégué à la protection des données | principe donné en annexe 2.5 | `rgpd` / F15 | applicable depuis le 25/05/2018 |
| Règlement (UE) 2024/1689 (AI Act) : obligations de documentation des fournisseurs de modèles d'IA à usage général | principe donné en annexe 2.5 | `ai_act` / F13 | en vigueur ; application échelonnée (02/08/2025 pour les modèles à usage général) |
| IA générative et apprentissage automatique | définitions | F13 | notion de cours |

---

## DOSSIER 3 – PILOTER, SÉCURISER ET RENDRE PLUS SOBRE LE NUMÉRIQUE DU JOURNAL (14 points)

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
