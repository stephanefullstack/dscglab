# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 111 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0 et § 1.1, définition, types et conditions de réussite de l'audit du SI ; § 2, contrôles généraux et applicatifs ; § 3.1, séparation des tâches et habilitations ; § 3.2, piste d'audit), F11 blockchain (§ 1, registre distribué et différence avec une base de données ; § 2.1, usages : traçabilité, certification, jetons non fongibles, cryptoactifs ; § 2.2, grille d'opportunité ; § 2.3, limites, dont les oracles et l'énergie ; § 3.1 et § 3.4, MiCA et ISO 22739 en principe), F12 sécurité et résilience (§ 1, CID et traçabilité, PSSI, acteurs ; § 2, référentiels ; § 4, sauvegardes et reprise ; § 5, menaces, dont la fraude au changement de coordonnées bancaires), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 2 et § 3, détection, risques, biais, explicabilité, dépendance ; § 4, gouvernance ; § 5, AI Act en principe), F14 numérique responsable (§ 1, empreinte et fabrication des équipements ; § 2, RGESN ; § 3, sobriété et actions par domaine ; § 4, durée de vie et EcoIndex), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 63 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les conditions de réussite de l'audit demandé par l'assureur | `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| 3.2 Les propositions de PROVELYS | `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT | 1,5 |
| 3.3 La fiabilité des comptes des vendeurs et des acheteurs et l'IA de comparaison d'images | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.4 La politique de cybersécurité et les rôles de chacun | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3,5 |
| 3.5 Un numérique sobre, accessible et éthique | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ; `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (audit du SI, chaîne de blocs et base de données partagée, fiabilisation d'un SI de gestion, apprentissage automatique et IA générative, politique de cybersécurité fondée sur les risques, sobriété numérique, gouvernance orientée RSE) environ 2 points (la moitié des items 3.1-1, 3.2-1, 3.3 a-1, 3.3 b-1, 3.4 a-1, 3.5 a-1 et 3.5 b-1, qui mêlent connaissance et application) ; analyse des annexes et recommandations environ 12 points, soit environ 86 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Les conditions de réussite de l'audit demandé par l'assureur (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI » (indépendance, accès aux données, compétences pluridisciplinaires, adhésion des audités, suites données aux recommandations). Limites : aucune démarche complète de mission (étapes, livrables, échéancier détaillé), aucun constat ni diagnostic d'audit ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun droit des assurances (l'exigence de l'assureur est un fait donné) ; aucun test technique de sécurité.

**Annexes mobilisées** : annexe 3.1 (courrier de PROTÉVANE Assurances, note de la secrétaire générale, positions des associés et du responsable des comptes), annexe 3.3 (chaîne des comptes des vendeurs et des acheteurs, incident de septembre 2027) et annexe 1.1 (sept associés égaux, logiciel de gestion des ventes en mode SaaS, agence PIXORANE, ESN TERMOLYS, DSI de six personnes).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, débouchant sur des recommandations) et premier facteur, par exemple l'accès aux données et aux preuves : point de vigilance tiré de l'annexe (données hébergées par l'éditeur du logiciel SaaS, abonnement muet sur l'audit, exports et journaux conservés 30 jours, visites refusées, rapport établi par un cabinet choisi par l'éditeur) et mesure proposée | 0,5 |
| 2 | Deuxième facteur, par exemple la coopération des prestataires : vigilance (PIXORANE qui facturera ses journées, TERMOLYS qui exige de passer par son service commercial, accès d'administrateur inconnus) et mesure (interlocuteurs désignés, demandes écrites dès le lancement, inventaire préalable des accès par la DSI) | 0,5 |
| 3 | Troisième facteur, par exemple un calendrier et un périmètre réalistes : vigilance (12 jours entre le 2 mai et le 9 juin 2028, rapport attendu le 16 juin, grandes ventes des 10 et 17 juin, service des comptes pris du 5 juin au 7 juillet, périmètre de cinq composants fixé par l'assureur) et mesure (entretiens et extractions en mai, travaux sur les données ensuite, priorités du périmètre, rapport d'étape) | 0,5 |
| 4 | Quatrième facteur, par exemple l'adhésion des associés et des audités : vigilance (associés partagés : « faire plaisir à l'assureur », « n'en montrons pas trop » ; équipe des comptes qui se sent accusée) et mesure (mandat porté par le président et approuvé par les associés, objectifs propres à CORMAVEL Enchères, audit présenté comme l'examen d'un système et non la recherche d'un coupable, restitution contradictoire, plan d'action suivi) | 0,5 |

Les items 1 à 4 rémunèrent chacun un facteur appliqué (point de vigilance tiré de l'annexe et mesure), choisi parmi les six du tableau de la réponse attendue, dans n'importe quel ordre ; la définition de l'audit du SI est attendue dans l'item 1.

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (référentiel, politique interne, contrat, exigences réglementaires), la gouvernance, la performance, la sécurité et la conformité d'un système d'information, et qui débouche sur des recommandations hiérarchisées (F10 § 1.1). L'audit exigé par PROTÉVANE Assurances est un **audit externe contractuel** : il est demandé par un tiers, conduit par un cabinet et porte sur un périmètre fixé (sécurité des accès, fiabilité des reversements aux vendeurs, maîtrise des prestataires). Ce n'est pas un audit légal des comptes. Le président veut qu'il « serve » aussi à CORMAVEL Enchères : sa réussite dépend de conditions que l'annexe 3.1 montre fragiles.

| Facteur de succès | Point de vigilance révélé par l'annexe 3.1 | Mesure proposée |
|---|---|---|
| **Accès aux données et aux preuves** (item 1) | Les données du logiciel de gestion des ventes sont hébergées par son éditeur, hors des locaux ; les conditions de l'abonnement ne disent rien d'un audit par un tiers ; l'éditeur ne fournit que des exports et des journaux de connexion conservés 30 jours, refuse les visites et ne remet qu'un rapport sur ses propres contrôles, établi par un cabinet qu'il a choisi. Les journaux de septembre 2027 sont déjà effacés. | Demander à l'éditeur, dès la décision, son rapport annuel et les exports utiles (fiches des vendeurs, coordonnées bancaires, taux des ventes, statuts « payé ») ; extraire et conserver les journaux de connexion avant le début des travaux, puis chaque mois ; apprécier la portée du rapport de l'éditeur (période couverte, périmètre, indépendance du cabinet qu'il a choisi) au lieu de le tenir pour acquis ; noter, pour la suite, qu'un droit d'audit devra être obtenu de l'éditeur. |
| **Coopération des prestataires** (item 2) | L'agence PIXORANE, qui gère les comptes des enchérisseurs, facturera chaque journée consacrée à l'audit ; l'ESN TERMOLYS, qui administre le serveur du tableur des reversements, exige de passer par son service commercial ; personne ne sait quels salariés et quels prestataires disposent d'un accès d'administrateur. | La DSI désigne, pour chaque prestataire, un interlocuteur et adresse une demande écrite, dès le lancement, qui précise ce qui est attendu (listes des comptes d'administrateur, journaux, procédures) et quand ; la DSI dresse elle-même un premier inventaire des accès, pour que les 12 jours du cabinet servent à l'analyse ; le coût éventuel des journées de PIXORANE est prévu et limité à ce qui est nécessaire. |
| **Calendrier et périmètre réalistes** (item 3) | 12 jours de cabinet entre le mardi 2 mai et le vendredi 9 juin 2028 pour cinq composants (logiciel de gestion des ventes, tableur, portail de la banque, application d'enchères, paiements de PAYVERANE) ; rapport dû le vendredi 16 juin, entre les deux grandes ventes des samedis 10 et 17 juin ; le service des comptes (huit personnes) est entièrement pris du lundi 5 juin au vendredi 7 juillet. | Planifier en mai les entretiens avec le service des comptes et les extractions de données, réserver juin à l'analyse et à la rédaction, qui ne mobilisent pas l'équipe ; hiérarchiser le périmètre selon les risques révélés par les incidents (coordonnées bancaires et reversements d'abord, puis encaissements, puis comptes des enchérisseurs) ; prévoir avec l'assureur, si besoin, un rapport d'étape au 16 juin et un rapport définitif ensuite. |
| **Adhésion des associés et des audités** (item 4) | Les associés sont partagés : M. VERNOSSAC y voit trente mille euros « pour faire plaisir à l'assureur », Mme BRAMEVILLE propose de ne « pas trop » montrer les failles ; l'équipe de M. FERRAGUEL se sent accusée depuis septembre et redoute un audit qui chercherait un coupable. | Mandat présenté par le président et approuvé par les associés, avec des objectifs propres à CORMAVEL Enchères (fiabilité des reversements, confiance des vendeurs) en plus de ceux de l'assureur ; rappeler qu'un audit dont on cache les failles ne protège ni les vendeurs ni l'entreprise ; réunion de lancement avec le service des comptes : l'audit examine un système (règles, outils, contrôles), pas des personnes ; restitution contradictoire des constats avant le rapport. |
| **Indépendance de l'auditeur** (item au choix) | CABRELIS Conseil a accompagné CORMAVEL Enchères en 2025 dans le choix du logiciel de gestion des ventes et dans la rédaction de ses règles d'utilisation : il apprécierait en partie ses propres recommandations. | Faire déclarer par CABRELIS Conseil ce conflit d'intérêts et confier l'appréciation des règles d'utilisation à un auditeur qui n'y a pas travaillé, ou retenir l'un des deux autres cabinets proposés par l'assureur ; informer l'assureur du choix. |
| **Suites données aux recommandations** (item au choix) | Depuis septembre 2027, la seule mesure prise est un courriel demandant « d'être vigilant ». | Recommandations hiérarchisées, chacune avec un responsable et une échéance, réunies dans un plan d'action approuvé par les associés et suivi par la secrétaire générale ; point d'avancement à six mois, transmis à l'assureur s'il le demande. |

Les quatre facteurs retenus ne sont acquis que si chacun est relié à un fait de l'annexe et assorti d'une mesure. Le calendrier traverse plusieurs facteurs : il réduit le temps disponible pour obtenir les données de l'éditeur et la disponibilité des audités.

**Réponses tolérées**
- Quatre facteurs choisis parmi les six du tableau, dans n'importe quel ordre ; autre formulation équivalente (appui d'un commanditaire de haut niveau, compétences pluridisciplinaires des deux auditeurs, référentiel partagé), si elle est appuyée sur un fait de l'annexe 3.1.
- Facteurs et points de vigilance présentés séparément, si chaque point de vigilance est rattaché à un facteur et suivi d'une mesure.
- Proposition de demander à l'assureur un report de l'échéance, si elle est justifiée par le calendrier des ventes.
- Mention des mesures de l'annexe A d'ISO/IEC 27001:2022 comme critères possibles de l'audit, sans démarche de reconnaissance formelle.

**Erreurs fréquentes**
- *Démarche complète de la mission* (étapes, livrables, diagramme de Gantt) ou *constats d'audit rédigés* à la place des conditions de réussite demandées (`JUR-T07`).
- *Facteurs récités sans application* au cas (« l'auditeur doit être indépendant ») (`JUR-T01`, `ET-39`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Analyse du contrat d'assurance* ou des droits de l'assureur : hors sujet.
- *Essais d'attaque ou balayages techniques proposés comme travaux* : hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types (audit externe contractuel), conditions de réussite | F10 § 0 et § 1.1 | notion de cours |
| ISO/IEC 27001:2022 | mesures de l'annexe A comme critères possibles de l'audit (réponse tolérée) | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – Les propositions de PROVELYS (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT ». Limites : aucun développement de chaîne de blocs ni de contrat autoexécutable ; aucun jeton à classer dans une catégorie juridique ; MiCA et ISO 22739 cités en principe, d'après l'annexe 3.7 ; aucune règle des comptes ni des impôts ; aucune réglementation des ventes aux enchères ni des biens culturels.

**Annexes mobilisées** : annexe 3.2 (quatre propositions de PROVELYS, réactions du président, de Mme BRAMEVILLE et de l'experte), annexe 3.7 (ISO 22739:2024, MiCA) et annexe 1.1 (deuxième objectif de « CORMAVEL 2032 » : authenticité et provenance des objets, fiabilité des comptes ; enchérisseurs de 95 pays).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de blocs distinguée d'une base de données partagée (registre répliqué entre plusieurs participants, consensus, blocs chaînés par des empreintes, inaltérabilité pratique, confiance entre acteurs sans tiers de confiance, contre un administrateur unique qui peut modifier les données) ; quatre propositions rattachées : certification (1), traçabilité (2), jetons non fongibles (3), cryptoactifs comme moyen de paiement, relevant des usages financiers (4) | 0,5 |
| 2 | Intérêt de chacune pour le deuxième objectif apprécié avec les faits de l'annexe : 1 et 2 servent la confiance dans l'authenticité et la provenance, avec leurs limites (le registre garantit l'intégrité de ce qu'on y inscrit, pas la vérité : remarque de l'experte ; consortium non constitué) ; 3 et 4 n'y contribuent pas (nouvelle activité, effet d'annonce ; paiement qui complique les encaissements et ajoute des risques) | 0,5 |
| 3 | Choix justifié d'une proposition (attendu : la 1, sur les lots de plus de 5 000 €, que CORMAVEL Enchères peut mener seule ; la 2 étudiée ensuite, sous condition de gouvernance du consortium), refus du lancement simultané des quatre « en 2029 », et une condition ou limite (lien entre l'objet et son certificat, qualité de l'expertise, énergie, données personnelles absentes du registre) | 0,5 |

**Réponse attendue**

**Chaîne de blocs et base de données partagée** (item 1). Une **base de données partagée** est tenue par un administrateur unique, qui peut en modifier ou en supprimer le contenu : ses utilisateurs doivent lui faire confiance. Une **chaîne de blocs** est un registre distribué, répliqué entre plusieurs participants, dans lequel les transactions sont regroupées en blocs chaînés par des empreintes numériques et validées selon une règle de consensus : une inscription passée ne peut plus être modifiée sans que cela se voie (inaltérabilité pratique). Elle permet à des acteurs qui ne se font pas confiance, et sans tiers de confiance accepté de tous, de partager une information horodatée (F11 § 1). Si un seul acteur écrit et que les autres lui font confiance, une base de données suffit (F11 § 2.2).

| Proposition | Catégorie d'application (item 1) | Intérêt pour le deuxième objectif de « CORMAVEL 2032 » (item 2) |
|---|---|---|
| 1. Certificat d'authenticité inscrit sur une chaîne de blocs | **certification** : preuve d'existence et d'intégrité d'un document à une date (horodatage de l'empreinte du certificat) | **fort** : les acheteurs étrangers, qui ne viennent jamais à Bressalde, peuvent vérifier, y compris lors d'une revente ailleurs, que le certificat n'a pas été modifié ; la vérification ne dépend pas de la base de CORMAVEL Enchères. **Limite** : le registre garantit l'intégrité du certificat, pas l'authenticité de l'objet ni l'exactitude de l'expertise (« un faux que l'expert n'a pas su voir », Mme DARMANGES) ; le lien entre l'objet physique et son certificat repose sur les photographies et la description. |
| 2. Registre partagé de la provenance | **traçabilité** sur une chaîne de blocs **de consortium** (permissionnée) | **fort en principe** : la provenance concerne plusieurs maisons de ventes et experts qui ne se font pas confiance, cas typique où le registre partagé apporte plus qu'une base ; il protège les vendeurs et les acheteurs en n'inscrivant pas leur nom. **Limites** : aucun participant engagé, règles d'admission et de partage des coûts non écrites, concurrents à faire coopérer ; le registre ne vaut que ce que chacun y inscrit. |
| 3. Vente d'œuvres numériques sous forme de jetons non fongibles | **jetons non fongibles** (NFT) : certificat numérique unique et transférable | **faible** : c'est une nouvelle activité, qui relève plutôt du premier objectif (nouvelles clientèles) ; elle ne renforce ni l'authenticité ni la provenance des objets que vend CORMAVEL Enchères ; risque d'image d'un « effet de mode » ; chaîne publique dont l'énergie n'est pas précisée. |
| 4. Paiement des adjudications en cryptoactifs | **cryptoactifs utilisés comme moyen de paiement**, usage financier des cryptoactifs, par un prestataire agréé et non par la finance décentralisée | **nul, voire négatif** : n'améliore ni l'authenticité ni la fiabilité des comptes ; ajoute une commission, un prestataire et des paiements de plus à rapprocher des bordereaux, alors que les encaissements sont déjà fragiles (annexe 3.3) ; les paiements en cryptoactifs sont irréversibles. MiCA encadre l'agrément du prestataire (annexe 3.7) : c'est une condition, pas un argument. |

**Proposition retenue** (item 3) : la **proposition 1**, d'abord sur les lots adjugés plus de 5 000 € (environ 6 000 par an), où l'enjeu de confiance est le plus fort : CORMAVEL Enchères la maîtrise seule, elle répond directement au deuxième objectif et aux attentes des acheteurs étrangers relevées par le président, et la chaîne publique fonctionnant par preuve d'enjeu limite l'énergie consommée, contrairement à une preuve de travail. Conditions : le certificat ne vaut que par l'expertise, qui reste le cœur de la confiance ; aucune donnée personnelle n'est inscrite, seulement l'empreinte du certificat ; un essai sur quelques ventes en mesure l'usage par les acheteurs. La **proposition 2** est la plus prometteuse à terme pour la provenance, mais elle ne peut être retenue que lorsque le consortium aura écrit ses règles de gouvernance (admission, partage des coûts, qualité des inscriptions). Les propositions 3 et 4 sont écartées : elles ne servent pas l'objectif de confiance. Le lancement des quatre en 2029 « pour faire de CORMAVEL Enchères la première maison de ventes de l'ouest de la France sur la chaîne de blocs » est à refuser : une technologie se juge sur un besoin, pas sur l'effet d'annonce.

**Réponses tolérées**
- Choix de la proposition 2 en premier, s'il est justifié par la provenance comme premier enjeu de confiance et assorti de la condition de gouvernance du consortium ; choix des propositions 1 puis 2 en deux étapes.
- Proposition 1 jugée réalisable aussi par une base de données de CORMAVEL Enchères avec certificats signés, si la limite (vérification dépendante de l'entreprise) est discutée.
- Proposition 4 rattachée à la « finance décentralisée » ou aux usages financiers des cryptoactifs, si l'intermédiation par un prestataire agréé est relevée.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée*, ou présentée comme garantissant la vérité de ce qu'on y inscrit (`ET-08`).
- *Opportunités sans limites* (ou l'inverse) (`ET-19`).
- *Présenter le règlement sur les marchés de crypto-actifs comme un cadre des comptes ou des impôts*, ou classer les jetons dans une catégorie juridique : non attendu (`ET-35`).
- *ISO 22739 présentée comme une norme certifiable* : c'est un vocabulaire.
- *Description technique du fonctionnement* (algorithmes, développement) au lieu de l'appréciation demandée (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de blocs, usages et limites | registre distribué, consensus, différence avec une base, certification, traçabilité, jetons non fongibles, oracles, énergie | F11 § 1, § 2.1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| MiCA | agrément des prestataires de services sur crypto-actifs, en principe | `mica` ; F11 § 3.1 | applicable depuis le 30/12/2024 |

---

### 3.3 – La fiabilité des comptes des vendeurs et des acheteurs et l'IA de comparaison d'images (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels » (contrôles applicatifs, séparation des tâches, piste d'audit, intégrité des interfaces) ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (détection, limites : faux positifs, biais, explicabilité). Limites : aucune écriture, aucune règle comptable, aucun audit légal ; aucune analyse d'impact sur l'activité ; aucun développement d'apprentissage automatique ; aucun classement de l'outil au regard de l'AI Act ; aucune réglementation des biens culturels.

**Annexes mobilisées** : annexe 3.3 (chaîne des bordereaux, des encaissements et des reversements, incidents de 2027), annexe 3.4 (offre d'ICONALYS, réactions), annexe 3.7 (AI Act, RGPD) et annexe 1.1 (110 000 lots adjugés, douze départements, logiciel de gestion des ventes en mode SaaS, PGI, deuxième objectif de « CORMAVEL 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Fiabilisation définie (contrôles, organisation et traçabilité qui garantissent l'exhaustivité, l'exactitude, l'autorisation et la traçabilité des données produites par le SI de gestion) ; première mesure, sur les **contrôles applicatifs** : taux de frais tirés d'une table de référence verrouillée, contrôle bloquant et validation de toute exception, rattachée à l'incident de novembre 2027 (600 bordereaux, 40 k€) | 0,5 |
| a-2 | Deuxième mesure, sur les **interfaces** : référence du bordereau portée par chaque paiement, rapprochement automatique des relevés de la banque et de PAYVERANE, statut « payé » posé par le logiciel seulement quand le solde est nul, écarts tracés et traités, délivrance bloquée, totaux de contrôle vers le PGI ; rattachée à l'incident de mai 2027 (solde de 25 k€) et au transfert mensuel non contrôlé | 0,5 |
| a-3 | Troisième mesure, sur la **séparation des tâches** : modification des coordonnées bancaires retirée aux douze assistant(e)s et réservée à deux personnes qui ne préparent pas les reversements, contre-appel au numéro déjà connu, validation par une seconde personne, préparation et transmission des virements séparées, validation au vu du bénéficiaire ; rattachée à l'incident de septembre 2027 (90 k€) | 0,5 |
| a-4 | Quatrième mesure, sur la **piste d'audit** : journal des modifications activé (auteur, date, ancienne et nouvelle valeur) sur les coordonnées bancaires, les taux et les statuts, reversements calculés dans le logiciel et non dans un tableur non protégé, revue périodique des modifications sensibles ; rattachée à l'impossibilité de savoir qui a saisi le taux ou modifié les coordonnées | 0,5 |
| b-1 | Apprentissage automatique distingué de l'IA générative (le premier apprend à partir de données à classer, prédire ou comparer et produit un score ; la seconde produit des contenus nouveaux) et apport de l'outil d'ICONALYS (comparaison systématique de plus de 110 000 lots par an, impossible à la main, attention des experts concentrée sur les lots signalés, trace des vérifications, protection de la réputation) | 0,5 |
| b-2 | Limites tirées de l'annexe : environ 2 000 alertes pour environ 40 cas réels (une alerte sur cinquante, les autres à écarter par les experts, soit plus de 2 000 alertes par an pour CORMAVEL Enchères), objets manqués inconnus, couverture limitée (tableaux, bijoux et montres ; céramiques non couvertes), objets jamais signalés, images retouchées, explicabilité limitée au rapprochement d'images, excès de confiance (« si la machine ne dit rien »), dépendance et réutilisation des images | 0,5 |
| b-3 | Trois conditions : décision toujours prise par l'expert et absence d'alerte qui ne dispense d'aucune vérification habituelle ; essai limité aux départements couverts, mesurant alertes, cas confirmés et charge, avant décision ; réutilisation des images encadrée (ou refusée) et images sans données personnelles ; formation des experts (maîtrise de l'IA) | 0,5 |

**Réponse attendue**

*3.3 a) – Fiabiliser la chaîne des bordereaux, des encaissements et des reversements*

La **fiabilisation** d'un système d'information de gestion désigne l'ensemble des contrôles (contrôles généraux informatiques et contrôles applicatifs, à la saisie, au traitement, aux interfaces et en sortie), de l'organisation (séparation des tâches incompatibles, habilitations au plus juste) et de la traçabilité (piste d'audit) qui garantissent que les données produites sont **exhaustives**, **exactes**, **autorisées** et **traçables** (F10 § 2, § 3.1 et § 3.2). La chaîne des comptes des vendeurs et des acheteurs de CORMAVEL Enchères transforme 140 M€ d'adjudications en environ 40 000 bordereaux et 12 000 reversements, et alimente le PGI : l'annexe 3.3 montre des saisies sans contrôle, des rapprochements manuels, des droits trop larges et aucune trace (a-1).

| Mesure | Contenu | Incident ou défaut évité |
|---|---|---|
| **1. Contrôles applicatifs à la saisie des taux de frais** (a-1) | Les taux de frais des acheteurs et des vendeurs sont tenus dans une **table de référence** du logiciel de gestion des ventes, par département et par type de vente, mise à jour par une seule personne habilitée et validée par le responsable des comptes ; l'assistant(e) choisit la vente et le taux s'applique ; tout taux différent de la table est **bloqué** ou soumis à validation motivée ; avant l'édition des bordereaux, un état de contrôle liste les ventes dont le taux s'écarte de la table. | Novembre 2027 : taux de 20 % repris d'une autre vente au lieu de 25 % sur environ 600 bordereaux, environ 40 k€ de frais non facturés, repéré deux mois plus tard par un associé. |
| **2. Fiabilité des interfaces d'encaissement et de transfert** (a-2) | Chaque bordereau porte une **référence unique** que l'acheteur reprend dans son virement et que PAYVERANE transmet avec chaque paiement ; les relevés de la banque et de PAYVERANE sont importés et **rapprochés automatiquement** par référence et par montant ; le statut « payé » n'est plus une case cochée à la main : le logiciel le pose seulement quand le cumul encaissé couvre le bordereau ; les paiements non rapprochés ou partiels vont dans une file d'écarts, traitée et tracée chaque jour ; le magasin ne peut délivrer un lot dont le solde n'est pas nul. Le transfert mensuel vers le PGI passe par une interface avec **totaux de contrôle** (nombre de bordereaux, montants encaissés et reversés) rapprochés et rejets tracés. | Mai 2027 : acompte de 5 k€ sur un bordereau de 30 k€ pris pour un paiement complet, montre délivrée, solde de 25 k€ jamais réglé. Fichier mensuel importé à la main dans le PGI sans contrôle des totaux. |
| **3. Séparation des tâches sur les coordonnées bancaires et les reversements** (a-3) | La modification des coordonnées bancaires des vendeurs est retirée aux douze assistant(e)s des départements et réservée à **deux personnes** désignées du service, qui ne préparent ni ne transmettent les reversements ; toute demande est confirmée par un **contre-appel** au numéro déjà enregistré (jamais à celui du message reçu) et validée par une seconde personne ; le premier reversement vers des coordonnées modifiées est retenu tant que la vérification n'est pas faite ; celui qui prépare le fichier des virements n'est pas celui qui le transmet ; la validation de la secrétaire générale au-delà de 50 k€ porte sur le bénéficiaire et signale les coordonnées récemment modifiées, et non sur le seul montant. | Septembre 2027 : coordonnées modifiées le jour même par une assistante sur un simple courriel, sans rappel du vendeur ; reversement de 90 k€ validé au vu du montant ; vingt personnes peuvent modifier ces coordonnées. |
| **4. Piste d'audit** (a-4) | Activer le **journal des modifications** du logiciel (auteur, date et heure, ancienne et nouvelle valeur) sur les coordonnées bancaires, les taux de frais et les statuts de paiement ; calculer les reversements **dans le logiciel** de gestion des ventes, à partir des bordereaux payés, au lieu d'un tableur non protégé que plusieurs personnes modifient sans trace (ou, à titre transitoire, un tableur protégé, versionné, dont les totaux sont rapprochés du logiciel) ; numéroter les reversements et relier chacun au bordereau et au virement ; revue mensuelle des modifications sensibles par le responsable des comptes. | Personne n'a pu dire qui avait saisi le taux de novembre 2027 ni quand ; l'ancienne valeur des coordonnées modifiées en septembre 2027 n'était pas conservée ; le tableur des reversements est modifié sans trace. |

Ces mesures se renforcent : la séparation des tâches n'est contrôlable que si la piste d'audit existe, et le rapprochement automatique supprime la case « payé » cochée à la main. Elles répondent aussi aux points que l'assureur a demandé d'auditer (annexe 3.1).

*3.3 b) – L'IA d'ICONALYS pour repérer les objets volés ou faux*

L'**apprentissage automatique** désigne des modèles qui apprennent, à partir d'un grand nombre d'exemples, à classer, à prédire ou à comparer, et qui produisent un résultat mesurable (score, classe, probabilité) ; l'**IA générative** produit des contenus nouveaux (textes, images) à partir d'instructions, avec un risque de contenus plausibles mais faux (F13 § 1). L'outil d'ICONALYS relève de la première famille : un modèle entraîné sur des millions d'images attribue un **score de similarité** de 0 à 100 ; « il compare », il ne produit rien (b-1).

**Apports** (b-1) :
- **exhaustivité** : comparer chacun des plus de 110 000 lots adjugés chaque année (et davantage de lots présentés) avec les bases d'objets volés et de faux est impossible à la main ; l'outil le fait avant chaque catalogue ;
- **priorisation** : les experts concentrent leur attention sur les lots signalés, avec les images de l'objet rapproché ;
- **prévention** : un objet volé repéré avant la vente évite « la pire atteinte à notre réputation » (président) et sert le deuxième objectif de « CORMAVEL 2032 » ;
- **trace** : chaque lot vérifié et chaque alerte examinée laissent une preuve des diligences de l'entreprise.

**Limites** (b-2) :
- **beaucoup de fausses alertes** : environ 2 000 alertes pour 100 000 lots, dont environ 40 cas réels, soit une alerte utile sur cinquante ; appliqué à CORMAVEL Enchères, plus de 2 000 alertes par an, près d'une dizaine par jour ouvré, à examiner par les experts ;
- **objets manqués inconnus** : ICONALYS ne dit pas combien d'objets volés ou faux l'outil n'a pas repérés ; « 40 cas trouvés » ne mesure pas son efficacité ;
- **couverture partielle** : la base de faux ne couvre que les tableaux, les bijoux et les montres (le département des céramiques n'est pas couvert) ; un objet volé jamais photographié ni signalé ne peut être reconnu ; les images retouchées ou prises sous un angle inhabituel réduisent le score ;
- **biais des bases** : l'outil ne repère que ce que les bases contiennent, alimentées par d'autres maisons ;
- **excès de confiance** : « si la machine ne dit rien, on se croira dispensé de chercher » (Mme DARMANGES) : l'outil n'est pas infaillible ;
- **explicabilité limitée** : le score ne dit pas pourquoi deux objets se ressemblent ; seules les images rapprochées aident l'expert à juger ;
- **dépendance et données** : abonnement de 60 k€ par an ; transmission de toutes les images, dont ICONALYS veut réutiliser les images pour son modèle et sa base de faux ; si des images prises lors d'inventaires chez des particuliers (annexe 1.1) montrent des personnes ou des intérieurs, ce sont des données à protéger (RGPD, annexe 3.7).

**Trois conditions pour le retenir** (b-3) :
1. **Contrôle humain** : l'outil signale, l'expert décide, et une absence d'alerte ne dispense d'aucune des vérifications habituelles de provenance ; la règle est écrite et connue de tous les départements.
2. **Essai mesuré** : un essai de quelques mois sur les départements couverts (tableaux et dessins, bijoux et montres), qui mesure le nombre d'alertes, la part confirmée, le temps des experts et les objets douteux repérés autrement, et permet d'ajuster le seuil de 80, avant toute décision sur les douze départements.
3. **Données encadrées** : réutilisation des images par ICONALYS refusée ou limitée par écrit (finalité, durée, retrait en fin d'abonnement), images transmises sans personnes ni intérieurs identifiables ; formation des experts à l'usage de l'outil, ce qui répond à l'obligation de maîtrise de l'IA de l'AI Act (annexe 3.7), sans qu'aucun classement de l'outil soit nécessaire.

**Réponses tolérées**
- Mesures présentées dans un autre ordre ou sous une autre forme (contrôles préventifs et détectifs), si les quatre domaines demandés sont couverts et chacun rattaché à un incident ou à un défaut.
- Contre-appel présenté dans la mesure sur les contrôles plutôt que dans la séparation des tâches, si la séparation des tâches est par ailleurs traitée.
- Remplacement du tableur par une fonction de reversement de l'éditeur du logiciel, ou par le PGI, si la traçabilité est assurée.
- Autres conditions pertinentes (seuil ajusté avec les experts, suivi d'indicateurs de l'essai, clause de réversibilité des données, information des vendeurs).
- Rejet motivé de l'outil, s'il s'appuie sur le nombre de fausses alertes et sur la couverture partielle, avec une alternative (consultation directe des bases par les experts pour les lots de valeur).

**Erreurs fréquentes**
- *Mesures génériques non rattachées aux incidents* de l'annexe 3.3 (`JUR-T01`, `JUR-T08`).
- *Écritures ou traitement des pertes dans les comptes* : non attendus.
- *Séparation des tâches réduite à « plus de contrôle »*, sans désigner les tâches incompatibles (modifier des coordonnées et préparer les virements).
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`).
- *IA présentée comme infaillible* (« 40 objets trouvés, donc elle trouve tout ») ou *opportunités sans limites* (`ET-19`).
- *Décision automatique proposée* (exclure un lot sur le seul score) : contraire au contrôle humain.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Fiabilisation des SI de gestion | contrôles applicatifs et d'interface, séparation des tâches, habilitations, piste d'audit | F10 § 2, § 3.1 et § 3.2 | notion de cours |
| Fraude au changement de coordonnées bancaires | contre-appel systématique | F12 § 5 | notion de cours |
| Apprentissage automatique et IA générative | typologie, détection, faux positifs, biais, explicabilité, dépendance | F13 § 1, § 2 et § 3 | notion de cours |
| AI Act | maîtrise de l'IA du personnel, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |
| RGPD | protection des données personnelles visibles sur les images, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.4 – La politique de cybersécurité et les rôles de chacun (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » (triade CID et traçabilité, PSSI, sensibilisation, mesures assorties d'un indicateur d'efficacité) ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques » (responsable de la sécurité du SI et son indépendance vis-à-vis du DSI, délégué à la protection des données, direction, utilisateurs, prestataires). Limites : aucun test technique de sécurité, aucun paramétrage d'équipement, aucune mise en œuvre technique ; aucune démarche de reconnaissance formelle d'une norme ; aucun assujettissement à un texte sur la cybersécurité ; aucun type de contrat ; ni dispositif complet de gestion des identités et des accès, ni plan de continuité détaillé.

**Annexes mobilisées** : annexe 3.5 (trois menaces, échelle de cotation, acteurs), annexe 3.3 (reversement de 90 k€, coordonnées modifiables par vingt personnes), annexe 3.7 (ISO/IEC 27001:2022, EBIOS Risk Manager, RGPD) et annexe 1.1 (sept associés, président, secrétaire générale, DSI de six personnes, éditeur, PIXORANE, TERMOLYS, ORBALOT, VENDAVIO, photothèque de 350 000 images, troisième objectif de « CORMAVEL 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de cybersécurité fondée sur l'analyse des risques définie (document approuvé par la direction qui fixe objectifs, périmètre, principes, organisation, règles et contrôle, déduits de l'identification, de la cotation et du traitement des risques ; CID et traçabilité) ; objectifs appliqués aux trois risques (intégrité des comptes d'enchérisseurs et des enchères, intégrité des coordonnées bancaires et des reversements, disponibilité de la photothèque et donc des catalogues) | 0,5 |
| a-2 | Cotation justifiée avec l'échelle : M1 = 4 × 3 = 12, majeur ; M2 = 4 × 3 = 12, majeur ; M3 = 2 × 4 = 8, significatif par le produit mais traité comme majeur car de gravité 4 ; les trois sont à traiter dans les six mois | 0,5 |
| a-3 | Règles face à M1 (authentification renforcée des enchérisseurs, détection et signalement des connexions inhabituelles, revue des accès d'administrateur de PIXORANE, information du délégué à la protection des données) et à M2 (aucun changement de coordonnées sur simple message, contre-appel, double validation, retenue du premier reversement, sensibilisation du service et des départements) | 0,5 |
| a-4 | Règles face à M3 (sauvegarde hors ligne et isolée du réseau, restauration essayée régulièrement, délai de reprise et perte de données admissibles fixés, cellule de crise et exercice) et indicateur d'efficacité complet (formule, source, fréquence, cible, axe) | 0,5 |
| b-1 | Rôles des associés (approuvent la politique, acceptent les risques résiduels, arbitrent les moyens), du président (porte la politique, dirige la cellule de crise) et de la secrétaire générale (propriétaire du processus des comptes des vendeurs et des acheteurs : règles de séparation des tâches et de validation ; relation avec l'assureur) | 0,5 |
| b-2 | Rôles de la DSI (met en œuvre, pilote les prestataires techniques) et du responsable de la sécurité du SI à désigner (rédige et fait vivre la politique, tient la cartographie des risques, contrôle, gère les incidents, sensibilise) ; rattachement hors de la DSI, au président, justifié (pas juge et partie, périmètre au-delà de la DSI, accès aux associés), avec une solution proportionnée à la taille (fonction à temps partiel ou partagée) | 0,5 |
| b-3 | Rôles du délégué à la protection des données (conseil, information sans délai de toute violation, appréciation de la notification, registre), des salariés (charte, signalement, procédure de contre-appel) et des prestataires (éditeur, PIXORANE, TERMOLYS, plateformes, PAYVERANE : mesures, accès nominatifs et revus, signalement des incidents, participation aux exercices) | 0,5 |

**Réponse attendue**

*3.4 a) – Cotation des risques et politique de cybersécurité*

Une **politique de cybersécurité** (politique de sécurité du système d'information) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité, le périmètre, les principes, l'organisation et les responsabilités, les règles et le dispositif de contrôle ; elle se décline en une charte opposable aux utilisateurs et en procédures (F12 § 1). Elle est **fondée sur l'analyse des risques** lorsque ses règles découlent de l'identification des menaces, de leur cotation (vraisemblance et gravité) et d'un choix de traitement (réduire, transférer, éviter ou accepter), comme le propose une méthode telle qu'EBIOS Risk Manager ou le cadre d'ISO/IEC 27001:2022 (annexe 3.7). Elle vise la **disponibilité**, l'**intégrité**, la **confidentialité** et la **traçabilité** de l'information. CORMAVEL Enchères n'a qu'une charte de 2015 et aucun risque n'a jamais été coté (a-1).

**Objectifs appliqués** (a-1) : intégrité et confidentialité des **comptes d'enchérisseurs** et donc des enchères (M1) ; intégrité des **coordonnées bancaires** et des **reversements** aux vendeurs (M2) ; disponibilité de la **photothèque**, sans laquelle aucun catalogue ne peut être publié (M3) ; traçabilité des actions sensibles dans les trois cas.

**Cotation avec l'échelle de l'annexe 3.5 B** (a-2) :

| Menace | Vraisemblance | Gravité | Niveau | Classement |
|---|---|---|---|---|
| M1 – Prise de contrôle de comptes d'enchérisseurs | **4** : environ 150 comptes utilisés par des tiers en 2027, plusieurs fois dans l'année | **3** : enchères frauduleuses sur 30 lots, adjudications annulées et lots remis en vente (ventes perturbées), plus de 100 clients touchés, enchérisseurs de bonne foi perdus | **12** | majeur |
| M2 – Demandes frauduleuses de changement de coordonnées bancaires | **4** : 12 demandes en 2027 et 6 au premier trimestre de 2028, tentées plusieurs fois par an | **3** : 90 k€ perdus en septembre 2027, entre 50 et 500 k€ | **12** | majeur |
| M3 – Rançongiciel sur la photothèque | **2** : jamais survenu chez CORMAVEL Enchères, mais survenu dans la profession en 2027 | **4** : sans copie hors ligne ni restauration éprouvée, la perte des images arrêterait la publication des catalogues, donc les ventes, plus d'une semaine (trois semaines chez la maison touchée en 2027) | **8** | significatif par le produit, mais **traité comme majeur** car de gravité 4 |

Les trois risques sont donc à traiter dans les six mois. Le cas de M3 montre la limite d'une cotation par simple produit : un risque peu fréquent mais critique ne doit pas être relégué derrière des risques fréquents ; c'est pourquoi le comité de direction a prévu la règle de la gravité 4.

**Règles de la politique** (a-3 et a-4) :

| Risque | Règles proposées (dans leur principe) | Traitement |
|---|---|---|
| M1 (a-3) | **Authentification renforcée** des enchérisseurs (second facteur à la création du compte, sur un nouvel appareil et avant une enchère importante), exigée de PIXORANE ; **détection et signalement** des connexions inhabituelles (pays, appareil, rafale d'enchères) et information de l'enchérisseur ; blocage temporaire d'un compte suspect et procédure d'annulation des enchères frauduleuses ; **revue trimestrielle** des accès d'administrateur des trois développeurs de PIXORANE ; information sans délai du délégué à la protection des données, pour apprécier si la prise de contrôle des comptes constitue une violation de données à notifier à l'autorité de contrôle dans les 72 heures (annexe 3.7). | réduire |
| M2 (a-3) | **Aucun changement** de coordonnées bancaires sur un simple courriel ou appel ; **contre-appel** au numéro déjà connu du vendeur ; **double validation** par deux personnes habilitées ; retenue du premier reversement vers des coordonnées nouvelles jusqu'à confirmation ; message au vendeur à son ancienne adresse ; **sensibilisation** du service des comptes et des assistant(e)s des départements aux demandes crédibles (français parfait, numéro de lot et prix publiés sur le site). | réduire ; le contrat de l'assureur transfère une partie du risque résiduel, sans remplacer les mesures |
| M3 (a-4) | **Sauvegarde hors ligne** ou isolée du réseau, en plus de la sauvegarde de la nuit, conservée hors de la salle des serveurs ; **restauration essayée** au moins deux fois par an par TERMOLYS, en présence de la DSI ; délai de reprise et perte de données admissibles fixés pour la photothèque (par exemple, catalogues publiables de nouveau en moins d'une semaine) ; comptes d'administration de la photothèque séparés et nominatifs ; **cellule de crise** prévue (président, DSI, responsable de la sécurité, secrétaire générale, TERMOLYS) et un exercice par an. | réduire |

Pilotage : la politique est approuvée par les associés, revue chaque année et après tout incident majeur ; un point semestriel des risques et des indicateurs leur est présenté. Indicateur d'efficacité (a-4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de modifications de coordonnées bancaires vérifiées avant reversement | nombre de modifications de coordonnées bancaires de vendeurs confirmées par contre-appel et validées par une seconde personne avant le premier reversement / nombre total de modifications de coordonnées bancaires de vendeurs | journal des modifications du logiciel de gestion des ventes et registre des contre-appels du service des comptes | mensuelle | 100 % dès juillet 2028 | processus |

*3.4 b) – Les rôles et les responsabilités dans la gouvernance des systèmes critiques*

| Acteur | Rôles et responsabilités en matière de sécurité des systèmes critiques |
|---|---|
| **Associés** (b-1) | Responsables en dernier ressort : approuvent la politique, fixent le niveau de risque acceptable, acceptent formellement les risques résiduels et arbitrent les moyens ; examinent deux fois par an les risques majeurs, les incidents et les indicateurs ; la sécurité n'est plus abordée seulement après un incident. |
| **Président** (b-1) | Porte la politique et la signe au nom des associés ; nomme le responsable de la sécurité du SI et le reçoit ; dirige la cellule de crise ; la sécurité ne lui est plus « confiée à la DSI ». |
| **Secrétaire générale** (b-1) | Propriétaire du processus des comptes des vendeurs et des acheteurs : fait appliquer les règles de séparation des tâches, de contre-appel et de validation des reversements, valide les virements importants au vu du bénéficiaire ; suit l'audit et la relation avec l'assureur. |
| **DSI** (b-2) | Met en œuvre les mesures dans les systèmes qu'elle administre ou fait administrer, intègre la sécurité dans les projets, pilote les prestataires techniques (exigences, revues d'accès, essais de restauration avec TERMOLYS) et rend compte de l'application des mesures ; elle ne contrôle pas seule ce qu'elle met en œuvre. |
| **Responsable de la sécurité du SI, à désigner** (b-2) | Conduit l'analyse des risques et tient leur cartographie, rédige et fait vivre la politique, conseille les départements et les projets, contrôle l'application des règles (y compris chez les prestataires), pilote la gestion des incidents, organise la sensibilisation et la veille ; rend compte au président et aux associés. |
| **Délégué à la protection des données** (b-3) | Informe et conseille sur les données des vendeurs, des acheteurs, des enchérisseurs et des salariés ; est informé sans délai de tout incident touchant des données personnelles (il ne l'a pas été pour les comptes d'enchérisseurs) et apprécie avec la direction s'il faut notifier l'autorité de contrôle dans les 72 heures ; tient le registre des traitements ; ne se confond pas avec le responsable de la sécurité. |
| **Salariés** (b-3) | Appliquent la charte, mise à jour ; signalent les courriels suspects et les demandes inhabituelles ; respectent la procédure de contre-appel ; suivent une sensibilisation annuelle, absente depuis 2015. |
| **Prestataires** (b-3) | **Éditeur du logiciel de gestion des ventes** : sécurité de l'hébergement, journaux conservés et accessibles, signalement sans délai des incidents, rapport sur ses contrôles ; **PIXORANE** : authentification renforcée des enchérisseurs, accès d'administrateur nominatifs, limités et revus, signalement des incidents ; **TERMOLYS** : sauvegardes hors ligne, essais de restauration, comptes d'administration nominatifs, participation aux exercices ; **ORBALOT et VENDAVIO** : signalement des comptes d'enchérisseurs compromis ; **PAYVERANE** : référence des bordereaux transmise avec les paiements, alertes de fraude. Ces exigences sont écrites et suivies ; les prestataires ne sont pas « payés pour s'occuper de la sécurité » à la place de CORMAVEL Enchères, qui reste responsable de ses données. |

**Rattachement du responsable de la sécurité du SI** (b-2) : il est rattaché au **président**, et non à la DSI. Rattaché à la DSI, il contrôlerait les mesures que sa propre direction met en œuvre et dont elle fixe les priorités : il serait juge et partie. Son périmètre dépasse la DSI (processus des comptes, départements, prestataires, salariés), et il doit pouvoir présenter les risques aux associés. Il garde un lien fonctionnel étroit avec la DSI, qui met en œuvre les mesures. À la taille de CORMAVEL Enchères (150 salariés, DSI de six personnes), la fonction peut être confiée à temps partiel à un salarié formé, hors de la DSI, ou à un responsable de la sécurité partagé avec d'autres entreprises, mais jamais à TERMOLYS, qu'il doit contrôler.

**Réponses tolérées**
- Vraisemblance de M2 cotée 3, si elle est justifiée (niveau 9, majeur) ; gravité de M1 cotée 2, si elle est justifiée, avec la conclusion qui en découle ; toute cotation acceptée si elle est justifiée par les critères de l'échelle et si la règle de la gravité 4 est appliquée à M3.
- Autre indicateur d'efficacité complet lié à l'un des trois risques (part des enchérisseurs actifs protégés par une authentification renforcée, réussite des essais de restauration de la photothèque, part des salariés sensibilisés dans l'année).
- Rattachement du responsable de la sécurité à la secrétaire générale, s'il est justifié par l'indépendance vis-à-vis de la DSI et si le conflit avec son rôle de propriétaire du processus des comptes est discuté.
- Rôles présentés sous forme de matrice de responsabilités (qui décide, réalise, est consulté, est informé), si tous les acteurs sont couverts.
- Mention d'ISO/IEC 27001:2022 comme cadre de la politique ou d'EBIOS Risk Manager comme méthode de cotation, sans démarche de reconnaissance formelle.

**Erreurs fréquentes**
- *Politique réduite à des mesures techniques* ou *confondue avec la charte informatique* (`ET-27`, `JUR-T12`).
- *Cotation sans justification* par les critères de l'échelle, ou M3 laissé en dernier sans appliquer la règle de la gravité 4.
- *Objectifs de sécurité non reliés à la triade CID et à la traçabilité* (`JUR-S01`).
- *Responsable de la sécurité présenté comme un technicien* ou maintenu sous la DSI sans discussion (`ET-15`).
- *Délégué à la protection des données confondu avec le responsable de la sécurité* (`ET-29`).
- *Norme, référentiel et solution confondus* : « installer ISO 27001 » (`ET-01`, `JUR-S06`).
- *Assujettissement à un texte sur la cybersécurité discuté* ou *analyse des contrats des prestataires* : non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité, CID et traçabilité, acteurs | contenu de la politique, rôle du responsable de la sécurité, de la direction et du délégué à la protection des données | F12 § 1 ; F15 § 1 | notion de cours |
| Menaces et sauvegardes | fraude au changement de coordonnées bancaires, rançongiciel, sauvegardes hors ligne, restauration éprouvée | F12 § 4 et § 5 | notion de cours |
| ISO/IEC 27001:2022 | cadre de management de la sécurité de l'information, appréciation et traitement des risques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | appréciation des risques, y compris par l'écosystème | `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| RGPD | notification d'une violation à l'autorité de contrôle dans les 72 heures, rôle du délégué | `rgpd` ; F15 § 1 et § 6 | applicable depuis le 25/05/2018 |

---

### 3.5 – Un numérique sobre, accessible et éthique (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale » ; `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété ». Limites : aucun calcul d'empreinte, aucun chiffre d'étude nationale ; aucun assujettissement à un cadre de durabilité ; aucune obligation d'accessibilité à déterminer ; aucun classement de l'outil d'estimation au regard de l'AI Act ; ni mesure de l'empreinte ni trajectoire chiffrée ; ni organisation des images ni estimation des prix (dossier 2).

**Annexes mobilisées** : annexe 3.6 (note de la responsable du marketing, constats de la DSI, positions), annexe 3.7 (RGESN, EcoIndex, accessibilité numérique, AI Act, RGPD) et annexe 1.1 (quatrième objectif de « CORMAVEL 2032 », photothèque de 350 000 images, application d'enchères de PIXORANE, ESN TERMOLYS, six lots sur dix adjugés en ligne).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Stratégie SI responsable définie (intégrer la durabilité environnementale et sociale dans les choix du SI, de la conception à la fin de vie, au service du quatrième objectif) et sobriété distinguée de l'économie d'énergie (questionner le besoin et dimensionner au juste nécessaire, au lieu de consommer moins à usage inchangé ; la fabrication des équipements et le stockage pèsent autant que l'électricité ; « moins de dépenses » est un effet, pas le but) | 0,5 |
| a-2 | Principes appliqués aux **images** (définition adaptée à l'usage, une seule image maîtresse, déclinaisons produites à la demande au lieu de versions multiples et de copies en pleine définition par canal, durée de conservation, RGESN et EcoIndex pour les pages) et aux **vidéos** (durée de conservation limitée, extraits des lots marquants, suppression ou conservation hors ligne au-delà, lien au lieu de pièce jointe pour les catalogues en réponse tolérée) | 0,5 |
| a-3 | Principe appliqué aux **équipements** (durée de vie allongée de trois à cinq ans ou plus, remplacement selon l'état, réparation, réemploi et reconditionnement tracés des postes retirés, soit environ 36 postes achetés par an au lieu de 60) et intégration de ces principes dans la stratégie (plan « CORMAVEL 2032 », exigences pour les nouveaux projets) | 0,5 |
| b-1 | Gouvernance du SI orientée RSE définie (inclusion, éthique et sobriété intégrées aux instances, aux règles et aux indicateurs du SI, et non ajoutées en marge) ; instance proposée (comité du numérique responsable : composition, fréquence, rôle, avis sur les projets, compte rendu aux associés) | 0,5 |
| b-2 | Règle d'inclusion et d'accessibilité pour l'application d'enchères (exigences d'accessibilité transmises à PIXORANE et vérifiées avant toute mise en service, essais avec des collectionneurs âgés ou malvoyants, solution de remplacement humaine maintenue) | 0,5 |
| b-3 | Deux règles éthiques pour l'estimation assistée (transparence : le particulier sait que la fourchette est produite automatiquement et qu'elle est indicative ; contrôle humain : aucun engagement ni refus sans revue par un expert, objets mal connus orientés vers un expert ; ou minimisation et durée de conservation des photographies et coordonnées ; ou vérification des biais) | 0,5 |
| b-4 | Indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*3.5 a) – Une stratégie SI responsable*

Une **stratégie SI responsable** intègre la durabilité, environnementale et sociale, dans toutes les décisions du système d'information, de la conception des services à la fin de vie des équipements, et la relie aux objectifs de l'organisation : ici le quatrième objectif de « CORMAVEL 2032 », « conduire un numérique responsable ». La **sobriété numérique** consiste à **questionner le besoin** avant de chercher l'efficacité : renoncer à ce qui n'est pas utile, dimensionner au juste nécessaire les données, les fonctionnalités et les équipements (F14 § 3). L'**économie d'énergie** se contente de consommer moins d'électricité pour un usage inchangé ; or l'empreinte du numérique tient d'abord à la **fabrication des équipements** et aussi au stockage et à la duplication des données (F14 § 1). Les économies que voit la secrétaire générale (« moins de dépenses ») sont un effet bienvenu, pas le but (a-1).

| Principe | Application à CORMAVEL Enchères |
|---|---|
| **1. Les images : la juste définition pour chaque usage** (a-2) | Conserver une seule **image maîtresse** par prise de vue, à la définition utile pour l'impression du catalogue ; produire les versions du site, de l'application et des plateformes **à la demande**, à la définition des écrans, au lieu de conserver plusieurs versions de chaque image et d'y ajouter, comme le souhaite le marketing, une copie en pleine définition par canal ; ne pas généraliser la très haute définition, que les écrans des enchérisseurs n'affichent qu'en partie, mais la réserver aux lots qui la justifient (détails d'un tableau, poinçons d'une pièce d'orfèvrerie) ; fixer une durée de conservation des copies et des images des lots invendus et retirés. Les pages du site et de l'application sont conçues selon le RGESN et suivies par leur EcoIndex (annexe 3.7). Le volume stocké, qui a doublé en deux ans, cesse de croître plus vite que l'activité. |
| **2. Les vidéos : conserver ce qui sert** (a-2) | Fixer une **durée de conservation** des vidéos des ventes (par exemple quelques mois en ligne après la vente, puisque moins d'une sur vingt est regardée après la première semaine) ; conserver ensuite seulement des extraits utiles (passage des lots marquants) ; supprimer ou conserver hors ligne le reste ; les quelque 500 vidéos accumulées depuis 2022 sont triées selon la même règle. Dans le même esprit, le catalogue numérique est envoyé par un lien vers le site plutôt qu'en pièce jointe de 50 Mo à 60 000 adresses, et le tirage du catalogue imprimé est ajusté aux destinataires qui le lisent (quatre sur dix ne consultent que le catalogue en ligne). |
| **3. Les équipements : faire durer** (a-3) | Remplacer les 180 postes **selon leur état** et non tous les trois ans, avec une durée cible de cinq ans ou plus, soit environ 36 postes achetés par an au lieu d'environ 60 (deux sur cinq de moins), donc autant d'émissions de fabrication évitées ; réparer avant de remplacer ; exiger de TERMOLYS le **réemploi** ou le **reconditionnement** tracé des postes retirés, dont on ignore aujourd'hui le sort ; l'argument « moins de pannes » de TERMOLYS se traite par la maintenance, pas par le remplacement systématique. |

Ces principes sont inscrits dans le plan « CORMAVEL 2032 » comme déclinaison du quatrième objectif, appliqués à tout nouveau projet (dont l'estimation assistée et la nouvelle application d'enchères) et suivis par des indicateurs : la stratégie n'est pas une liste d'outils.

*3.5 b) – Une gouvernance du SI orientée RSE*

Une **gouvernance du système d'information orientée RSE** intègre l'**inclusion**, l'**éthique** et la **sobriété** dans les instances, les règles de décision et les indicateurs du SI, au même titre que les coûts ou la sécurité, au lieu d'en faire un ajout marginal (F14 § 0 ; limite du programme). À CORMAVEL Enchères, personne n'est chargé du numérique responsable, aucun indicateur n'est suivi et les associés n'en ont jamais été saisis (b-1).

**Instance et acteurs** (b-1) : un **comité du numérique responsable**, réuni chaque semestre, présidé par un associé référent désigné par les associés, avec la DSI, la responsable du marketing, le délégué à la protection des données, un expert, le service client (qui reçoit les réclamations) et, au besoin, PIXORANE et TERMOLYS. Il émet un **avis obligatoire** sur tout nouveau projet numérique au regard de l'inclusion, de l'éthique et de la sobriété (très haute définition, estimation assistée), suit les indicateurs et présente chaque année un bilan aux associés.

**Règle d'inclusion et d'accessibilité** (b-2) : aucune version de l'application d'enchères n'est mise en service sans avoir vérifié son **accessibilité** : caractères agrandissables, contrastes suffisants, boutons d'enchère lus par les logiciels de lecture d'écran, navigation sans souris (annexe 3.7). Ces exigences sont transmises à PIXORANE, qui n'en a jamais reçu, et vérifiées par des essais avec des collectionneurs âgés ou malvoyants, dont les 60 auteurs de réclamations ; une solution de remplacement humaine (enchère par téléphone, ordre d'achat déposé auprès du service client) reste proposée. Une vingtaine de collectionneurs fidèles ont cessé d'enchérir en ligne : l'inclusion sert aussi le premier objectif de « CORMAVEL 2032 », comme le souhaite le président.

**Deux règles éthiques pour l'estimation assistée** (b-3) :
1. **Transparence** : le particulier est informé que la fourchette est **produite automatiquement** par un modèle d'apprentissage automatique, qu'elle est indicative et qu'elle ne vaut ni estimation d'un expert ni engagement de mise en vente ; c'est aussi l'esprit des obligations de transparence de l'AI Act (annexe 3.7), sans qu'aucun classement de l'outil soit nécessaire.
2. **Contrôle humain** : aucun engagement (mandat de vente, prix de réserve) ni aucun refus d'un objet n'est décidé sur la seule fourchette, sans revue par un expert ; les objets que le modèle connaît mal (départements peu représentés dans les résultats, objets rares) sont orientés directement vers un expert.

Autres règles acceptées : **minimisation** des données des particuliers et **durée de conservation** fixée pour leurs photographies et coordonnées (RGPD, annexe 3.7), quand rien n'est prévu ; **vérification des biais** du modèle, entraîné sur les seuls résultats de CORMAVEL Enchères ; **sobriété** : vérifier avec le comité l'utilité réelle des 20 000 demandes attendues avant de lancer l'outil.

**Indicateur** (b-4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'accessibilité des fonctions essentielles de l'application d'enchères | nombre de fonctions essentielles (inscription, consultation d'un lot, dépôt d'une enchère, ordre d'achat, paiement) utilisables avec un agrandissement des caractères et un logiciel de lecture d'écran / nombre total de fonctions essentielles | essais réalisés avec des collectionneurs malvoyants ou âgés et rapport de vérification remis par PIXORANE à chaque version | à chaque nouvelle version, et au moins chaque semestre | 100 % à la fin de 2029 | social |

**Réponses tolérées**
- Autre principe de sobriété pour l'un des trois domaines (mutualisation du stockage, archivage hors ligne, location de longue durée de postes reconditionnés), s'il questionne le besoin et ne se limite pas à l'énergie.
- Catalogues traités comme quatrième principe ou dans le principe des images, si les trois domaines demandés sont couverts.
- Gouvernance RSE intégrée à une instance existante de gouvernance du SI, avec un ordre du jour et des indicateurs RSE identifiés, si l'avis sur les projets et le compte rendu aux associés sont prévus.
- Autre indicateur complet (nombre de réclamations liées à l'accessibilité par semestre ; volume stocké des images et des vidéos par lot vendu ; durée de vie moyenne des postes retirés ; part des postes retirés réemployés ou reconditionnés ; part des estimations assistées revues par un expert avant tout engagement).
- Abandon ou report de l'estimation assistée, s'il est justifié par l'éthique ou la sobriété.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* ou avec la seule réduction des dépenses (`ET-12`).
- *Stratégie réduite à une liste d'outils* ou de gestes, sans lien avec le plan ni la gouvernance (`JUR-T07`).
- *Empreinte limitée à l'électricité* : la fabrication des postes est oubliée (`ET-38`).
- *Chiffres d'études nationales cités* ou empreinte calculée : non attendus.
- *Obligation légale d'accessibilité discutée* ou *assujettissement à un cadre de durabilité* : non demandés (`ET-41`).
- *IA de l'estimation présentée comme infaillible* ou décision automatique acceptée (`ET-19`).
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Sobriété, Green IT, actions par domaine | sobriété distincte de l'efficacité, durée de vie, réemploi, données | F14 § 1, § 3 et § 4 | notion de cours |
| RGESN | écoconception, utilité et juste dimensionnement d'un service | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | outil en ligne |
| Gouvernance orientée RSE, accessibilité | comité du numérique responsable, inclusion, éthique | F14 § 0 ; F13 § 4 | notion de cours |
| AI Act | transparence envers les personnes, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |
| RGPD | minimisation, conservation limitée des données des particuliers | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
