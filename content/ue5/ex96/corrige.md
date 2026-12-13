# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 96 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0 et § 1.1, définition et conditions de réussite de l'audit du SI ; § 0 et § 4, impact des risques du SI sur les états financiers, sans calcul comptable), F11 blockchain (§ 1, chaîne de blocs et registre distribué ; § 2.1, usages : traçabilité, certification, jetons non fongibles ; § 2.2, critères de pertinence ; § 2.3, limites, dont les oracles et l'énergie), F12 sécurité et résilience (§ 1, CID et traçabilité, PSSI, acteurs ; § 2, référentiels ; § 4, analyse d'impact sur l'activité et continuité ; § 5, menaces et gestion d'incident), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 2 et § 3, détection de la fraude, risques, biais, explicabilité, dépendance, coût énergétique ; § 4, gouvernance ; § 5, AI Act en principe), F14 numérique responsable (§ 2, CSRD et ESRS côté SI, RGESN ; § 3, sobriété et IA ; § 5, cloud et centres de données), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre ; § 7, transferts hors de l'Union en principe), la fiche commune `commun/fiches/CSRD_ESRS_omnibus.md` (§ 1, § 2 et § 5), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 59 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les conditions de réussite de l'audit du système d'information de PÉTALUNE | `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| 3.2 La blockchain au service de l'origine des ingrédients et de l'authenticité des produits | `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT | 1,5 |
| 3.3 La panne des fêtes et la détection de la fraude | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3 |
| 3.4 La politique de sécurité du groupe élargi et les rôles de chacun | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3 |
| 3.5 Les données de durabilité et une IA générative responsable | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information du groupe** |  | **13** |

Répartition indicative : connaissances (audit du SI, catégories d'applications de la blockchain, analyse d'impact sur l'activité, apprentissage automatique et ses limites, politique de sécurité et résilience organisationnelle, rôles des acteurs de la sécurité, CSRD et ESRS, sobriété et transition numérique responsable) environ 2,5 points (la moitié des items 3.1-1, 3.2-1, 3.3 a-1, 3.3 b-1, 3.3 b-2, 3.4 a-1, 3.4 b-1, 3.5 a-1, 3.5 b-1 et 3.5 b-3, qui mêlent connaissance et application) ; analyse des annexes et recommandations environ 10,5 points, soit environ 81 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – Les conditions de réussite de l'audit du système d'information de PÉTALUNE (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI » (indépendance, accès aux données, compétences pluridisciplinaires, adhésion des audités, suites données aux recommandations). Limites : aucune démarche complète de mission (étapes, livrables, calendrier détaillé), aucun constat ni diagnostic d'audit ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun essai technique de sécurité.

**Annexes mobilisées** : annexe 3.1 (lettre de mission, note du responsable de l'audit interne), annexe 3.6 (ISO/IEC 27001:2022) et annexe 1.1 (rachat d'avril 2028, deux fondateurs restés à la tête de PÉTALUNE, 70 salariés, logiciels en ligne loués, saisonnalité des ventes en ligne).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, débouchant sur des recommandations) et premier facteur, par exemple l'indépendance : point de vigilance tiré de l'annexe (auditeur rattaché au directeur administratif et financier, qui utilise les chiffres de ventes et veut les voir « confirmés » ; ingénieurs de la DSI qui auditeraient les comptes qu'ils ont eux-mêmes créés) et mesure proposée | 0,5 |
| 2 | Deuxième facteur, par exemple les compétences pluridisciplinaires : vigilance (auditeur venu du contrôle de gestion, sans expérience des logiciels loués ni de la sécurité ; huit jours de cabinet) et mesure (huit jours ciblés sur la sécurité et la dépendance aux éditeurs, critères d'audit communs) | 0,5 |
| 3 | Troisième facteur, par exemple l'accès aux données et aux personnes : vigilance (données chez quatre éditeurs, comptes d'administrateur des seuls fondateurs, journaux conservés trente jours, éditeur qui refuse les visites, conditions d'abonnement non lues) et mesure (droits d'accès écrits dans la lettre de mission, accès de consultation, extraction immédiate des journaux, rapport de l'éditeur apprécié de façon critique) | 0,5 |
| 4 | Quatrième facteur, par exemple l'adhésion des audités ou les suites données : vigilance (« contrôle du siège », aucune heure disponible en novembre, salariés non informés, travaux en pleine saison ; ou deux recommandations sur douze appliquées en 2025, sans responsable ni échéance) et mesure (lancement avec les fondateurs, objectifs partagés, calendrier déplacé, restitution contradictoire ; ou plan d'action suivi par le comité de direction) | 0,5 |

Les items 1 à 4 rémunèrent chacun un facteur appliqué (point de vigilance tiré de l'annexe et mesure), choisi parmi les cinq du tableau de la réponse attendue, dans n'importe quel ordre ; la définition de l'audit du SI est attendue dans l'item 1.

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (référentiel, politique interne, contrat, exigences réglementaires), la gouvernance, la performance, la sécurité et la conformité d'un système d'information, et qui débouche sur des recommandations hiérarchisées (F10 § 1.1). L'audit demandé par M. FERRANDAC est un **audit interne** : il porte sur la sécurité du SI de PÉTALUNE, la fiabilité des données de ventes qu'il produit et la dépendance envers les éditeurs de ses logiciels loués. Ses résultats ne vaudront que si certaines conditions sont réunies ; l'annexe 3.1 montre que plusieurs manquent aujourd'hui.

| Facteur de succès | Point de vigilance révélé par l'annexe 3.1 | Mesure proposée |
|---|---|---|
| **Indépendance de l'auditeur** (item 1) | M. TESSALIER est rattaché au directeur administratif et financier, dont les équipes reprennent chaque mois les ventes de PÉTALUNE dans le reporting et qui souhaite que l'audit « confirme » ces chiffres : son supérieur est partie prenante d'un des objectifs. Les deux ingénieurs proposés par la DSI auditeraient les comptes et les messageries qu'ils ont eux-mêmes créés depuis avril 2028 : ils seraient juges et parties. | Mandat signé par le directeur général et rapport présenté directement au comité de direction, sans validation préalable par le directeur administratif et financier ; liberté de l'auditeur dans ses conclusions. Les ingénieurs de la DSI fournissent des informations mais ne mènent aucun travail sur les comptes qu'ils gèrent ; les travaux techniques sont confiés à VARENSIS Conseil. À plus long terme, rattacher l'audit interne au directeur général. |
| **Compétences pluridisciplinaires** (item 2) | Un auditeur seul, venu du contrôle de gestion, qui n'a jamais audité de logiciels en ligne ni la sécurité d'un SI ; huit jours de cabinet seulement pour quatre logiciels loués, la sécurité et la dépendance aux éditeurs. | Partage des rôles : M. TESSALIER traite la fiabilité des données de ventes (rapprochements entre les logiciels de PÉTALUNE et le reporting) et l'organisation ; les huit jours de VARENSIS Conseil sont concentrés sur les accès d'administration, les rapports de contrôle des éditeurs, la réversibilité et la localisation des données. Critères d'audit écrits dans la lettre de mission, par exemple les mesures de l'annexe A d'ISO/IEC 27001:2022 relatives au contrôle d'accès et aux fournisseurs, utilisées comme critères et non pour une démarche de reconnaissance formelle (annexe 3.6). |
| **Accès aux données et aux personnes** (item 3) | Les données sont hébergées par quatre éditeurs ; seuls les fondateurs détiennent les comptes d'administrateur ; deux éditeurs ne fournissent que des exports et des journaux conservés trente jours ; l'éditeur du logiciel de comptabilité refuse toute visite et ne remet qu'un rapport établi par un auditeur qu'il a choisi ; personne au siège n'a lu les conditions d'abonnement. | Écrire dans la lettre de mission les accès dus à l'auditeur (documents, données, personnes) ; obtenir des fondateurs, dès le lancement, des accès de consultation nominatifs plutôt que le partage de leurs comptes ; extraire immédiatement les journaux de connexion avant qu'ils ne s'effacent ; lire les conditions d'abonnement (accès aux données, audit, réversibilité, localisation) ; exploiter le rapport de l'éditeur de comptabilité en appréciant sa portée (période, périmètre, indépendance de l'auditeur qu'il a choisi) plutôt que de le tenir pour acquis. |
| **Adhésion des audités** (item 4) | Les fondateurs y voient « un contrôle du siège » qui chercherait à prouver que leurs outils « ne valent rien » ; M. COURBEYRE n'aura « pas une heure » en novembre ; les 70 salariés n'ont pas été informés ; les travaux sur place, du 6 au 24 novembre 2028, tombent en pleine saison des ventes en ligne. | Réunion de lancement avec Mme TRÉVISOL et M. COURBEYRE, présidée par le directeur général : présenter l'audit comme un moyen de protéger PÉTALUNE et son agilité, et non comme un jugement sur ses choix ; recueillir leurs propres questions ; informer les salariés. Avancer les entretiens en octobre et réserver novembre aux travaux sur les données, qui ne mobilisent pas les équipes, ou décaler la fin des travaux et la restitution en janvier 2029. Restitution contradictoire des constats aux fondateurs avant le comité de direction. |
| **Suites données aux recommandations** (item 4, au choix) | L'audit des accès au PGI de 2025 : douze recommandations, deux mises en œuvre ; aucun responsable, aucune échéance ; rapport jamais présenté au comité de direction. | Recommandations hiérarchisées, chacune assortie d'un responsable et d'une échéance, inscrites dans un plan d'action approuvé par le comité de direction du 14 décembre 2028 ; point d'avancement à six mois et audit de suivi ; reprise des dix recommandations de 2025 restées sans suite. |

Les quatre facteurs retenus ne sont acquis que si chacun est relié à un fait de l'annexe et assorti d'une mesure. Le calendrier serré (de la lettre du 2 octobre au comité de direction du 14 décembre 2028) traverse plusieurs facteurs : il réduit l'adhésion des audités et le temps disponible pour obtenir les données.

**Réponses tolérées**
- Quatre facteurs choisis parmi les cinq du tableau, dans n'importe quel ordre ; autre formulation équivalente (posture critique vis-à-vis de la gouvernance, appui d'un commanditaire de haut niveau, périmètre réaliste, référentiel partagé), si elle est appuyée sur un fait de l'annexe 3.1.
- Facteurs et points de vigilance présentés séparément, si chaque point de vigilance est rattaché à un facteur et suivi d'une mesure.
- Proposition de recourir davantage au cabinet ou de confier une partie des travaux à un auditeur externe, si elle est justifiée par l'indépendance ou les compétences.
- Maintien de l'échéance du 14 décembre 2028 avec un rapport d'étape, puis un rapport définitif en janvier 2029.

**Erreurs fréquentes**
- *Démarche complète de la mission* (étapes, livrables, diagramme de Gantt) ou *constats d'audit rédigés* à la place des conditions de réussite demandées (`JUR-T07`).
- *Facteurs récités sans application* à PÉTALUNE (« l'auditeur doit être indépendant ») (`JUR-T01`, `ET-39`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Essais d'attaque ou balayages techniques proposés comme travaux* : hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, conditions de réussite | F10 § 0 et § 1.1 | notion de cours |
| ISO/IEC 27001:2022 | mesures de l'annexe A comme critères d'audit | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – La blockchain au service de l'origine des ingrédients et de l'authenticité des produits (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT ». Limites : aucune explication du fonctionnement d'un registre et aucune comparaison détaillée avec une base de données centralisée ; aucun développement de chaîne de blocs ni de contrat autoexécutable ; aucune analyse juridique de la contrefaçon ; aucune réglementation des cryptoactifs.

**Annexes mobilisées** : annexe 3.2 (ingrédients importés, incidents, contrefaçons, positions, trois propositions de SCELLORA), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (troisième et quatrième objectifs d'« OLMIRÈNE 2032 », Cercle OLMIRÈNE de 1,2 million de membres, export par des distributeurs dans une trentaine de pays).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Catégories d'applications présentées (traçabilité, certification ou authentification, jetons non fongibles, tokenisation et finance décentralisée, contrats autoexécutables en principe) avec le critère de pertinence (plusieurs acteurs qui écrivent dans un même registre sans tiers de confiance) ; proposition 1 rattachée à la traçabilité, pertinence appréciée (apport face aux certificats photocopiés ; limites : qualité des données saisies, négociants réticents, coopératives peu équipées) | 0,5 |
| 2 | Proposition 2 rattachée à la certification de l'authenticité d'un produit, pertinence appréciée (réponse directe aux contrefaçons et à la demande des distributeurs ; code lu deux fois détecté ; limites : lecture par le client, copie du code, le registre prouve le code et non le contenu du flacon) | 0,5 |
| 3 | Proposition 3 rattachée aux jetons non fongibles, pertinence faible appréciée (ne prouve ni l'origine ni l'authenticité du produit physique ; objectif de marketing ; chaîne publique : énergie, sobriété, données des membres) et ordre de priorité justifié (2, puis 1, la 3 écartée ou reportée ; essais limités plutôt que lancement simultané) | 0,5 |

**Réponse attendue**

Une **chaîne de blocs** (blockchain) est un registre partagé entre plusieurs participants, horodaté et pratiquement inaltérable, qui permet à des acteurs qui ne se font pas pleinement confiance de partager une même information sans dépendre d'un tiers (F11 § 1 ; vocabulaire d'ISO 22739:2024, annexe 3.6). Ses **applications** se rangent en quelques catégories (F11 § 2.1) : la **traçabilité** d'une filière (chaque acteur inscrit les étapes d'un lot) ; la **certification** ou l'authentification (preuve qu'un document ou un objet existe, est intègre et provient bien de son émetteur, à une date donnée) ; les **jetons non fongibles** (NFT), certificats numériques uniques et transférables attachés à un actif, souvent numérique ; la **tokenisation** d'actifs et la **finance décentralisée** ; les **contrats autoexécutables**, qui appliquent automatiquement des règles « si… alors », cités en principe. Une chaîne de blocs n'est pertinente que si plusieurs acteurs écrivent dans le même registre, sans tiers de confiance accepté de tous, et ont besoin d'un horodatage infalsifiable ; elle garantit l'intégrité de ce qui est inscrit, non la vérité de la donnée saisie (F11 § 2.2 et § 2.3). Le troisième objectif d'« OLMIRÈNE 2032 » porte sur deux besoins distincts : garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons.

| Proposition | Catégorie | Pertinence au regard du troisième objectif |
|---|---|---|
| **1. Registre partagé de traçabilité des ingrédients** (item 1) | **Traçabilité** d'une filière, dans une chaîne de blocs de consortium réservée aux participants autorisés | **Pertinente sur le principe** : plusieurs acteurs indépendants (six négociants, coopératives, laboratoire, OLMIRÈNE) interviennent sur un même lot, et la confiance fait défaut (attestation photocopiée pour trois lots, vanille mélangée en 2027) ; chaque étape horodatée et l'empreinte des certificats rendent la falsification après coup visible. **Limites** : la chaîne ne garantit que ce qu'on y inscrit, comme le dit M. PALUSSIÈRE (une analyse en laboratoire reste nécessaire pour vérifier le contenu du sac) ; les négociants refusent de révéler leurs coopératives, ce qui oblige à définir qui voit quoi et qui gouverne le consortium ; les coopératives sont peu équipées ; le projet a un coût et suppose de relier le registre au suivi des lots. À essayer sur un ingrédient sensible, la vanille, avec les négociants volontaires. |
| **2. Certificat d'authenticité de chaque flacon** (item 2) | **Certification** de l'authenticité d'un produit, par un code unique inscrit dans le registre | **La plus pertinente face aux contrefaçons** : un client ou un distributeur vérifie un flacon « en dix secondes », comme le demande M. ORSELLAC ; un même code lu dans deux pays signale une copie ; la proposition ne dépend que d'OLMIRÈNE, qui inscrit les codes à la fabrication. **Limites** : la protection suppose que le client lise le code ; un contrefacteur peut recopier un code authentique (la double lecture le révèle, mais après coup) ; le registre atteste le code, non le contenu du flacon ; aucune donnée personnelle des clients qui lisent le code ne doit y être inscrite (RGPD, annexe 3.6). Le lien avec la proposition 1 permettrait d'afficher aussi l'origine des ingrédients. |
| **3. Jetons non fongibles pour le Cercle OLMIRÈNE** (item 3) | **Jetons non fongibles** | **Faible pertinence** : le jeton prouve la détention d'une illustration numérique, non l'origine des ingrédients ni l'authenticité du produit physique ; il relève d'un objectif de marketing (« ce qui fera parler de nous »). Il est émis sur une chaîne publique, dont la consommation d'énergie dépend du mécanisme de validation et qui heurte l'objectif d'un SI sobre (quatrième objectif) ; il impose aux membres un portefeuille numérique ; aucune donnée des membres du Cercle ne devrait être inscrite sur une chaîne publique, inaltérable. |

**Ordre retenu** (item 3) : d'abord la **proposition 2**, sur les deux produits copiés et les deux marchés d'Asie, parce qu'elle répond au risque le plus visible (atteinte à l'image et plaintes de clientes) et qu'OLMIRÈNE la maîtrise seule ; ensuite la **proposition 1**, par un essai sur la vanille avec les négociants volontaires, une fois la gouvernance du consortium définie ; la **proposition 3** est écartée ou renvoyée à une réflexion du marketing, hors de l'objectif de traçabilité. Le lancement simultané des trois « pour l'effet d'annonce » est à refuser : la technologie se juge sur un besoin, non sur l'effet de mode.

**Réponses tolérées**
- Proposition 2 rattachée à la traçabilité (traçabilité du produit fini) si l'authentification est bien identifiée comme son apport principal.
- Proposition 1 classée en premier, si le candidat justifie la priorité donnée à l'origine des ingrédients par la mission de l'entreprise et l'incident de la vanille.
- Proposition 3 retenue à titre secondaire, si elle est liée au code d'authenticité (jeton remis à la lecture d'un flacon authentique) et si ses limites (énergie, données) sont traitées.
- Mention d'une base de données centralisée auditée comme solution de repli pour la proposition 1 si les négociants refusent d'y participer, sans développement.

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données distribuée*, ou présentée comme garantissant la vérité des données saisies (`ET-08`).
- *Fonctionnement technique développé* (blocs, hachage, consensus) alors qu'il n'est pas demandé (`JUR-T07`).
- *Opportunités sans limites* : effet d'annonce, coût, énergie et gouvernance du consortium oubliés (`ET-19`).
- *Analyse juridique de la contrefaçon* ou *réglementation des cryptoactifs* développée — non attendues.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Applications de la blockchain | traçabilité, certification, jetons non fongibles, tokenisation, finance décentralisée ; critères de pertinence ; limites | F11 § 2.1 à § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | aucune donnée personnelle dans un registre inaltérable | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – La panne des fêtes et la détection de la fraude (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : aucun plan de continuité ni de reprise détaillé ; aucune écriture, aucune règle comptable, aucun audit légal, aucun calcul (la quantification des impacts sur les comptes relève de l'UE 4) ; aucun développement de modèle ; AI Act en principe, sans classement de l'outil.

**Annexes mobilisées** : annexe 3.3 (dépendances, panne de décembre 2027, fraude en ligne, offre de SOLDAVIA Paiements, positions, échelle d'impact), annexe 3.6 (ISO 22301:2019, RGPD, AI Act) et annexe 1.1 (vente en ligne directe : 17 % de 340 M€ ; 35 % des ventes en ligne en novembre et décembre ; 1,2 million de membres du Cercle ; PGI dans la salle informatique du siège ; objectif de doubler les ventes en ligne).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (conséquences d'une interruption sur plusieurs axes et dans le temps, avec une échelle, pour désigner les processus critiques et fonder les mesures de continuité) ; processus touchés identifiés à partir des dépendances (prise de commande et paiement en ligne, préparation et expédition, facturation, service clients, points de fidélité, commandes des clients professionnels) ; PGI point unique de défaillance ; PÉTALUNE épargnée | 0,5 |
| a-2 | Trois axes évalués et justifiés par les faits : processus et clients niveau 3 (plusieurs processus arrêtés, environ 25 000 clients, aucun écho dans la presse) ; continuité de service niveau 4 (36 heures en décembre) ; états financiers niveau 3 (environ 1,5 M€ de livraisons de décembre facturées en janvier, environ 2 000 commandes reconstituées à la main, exhaustivité établie avant l'arrêté des comptes), sans écriture ni règle comptable | 0,5 |
| a-3 | Conclusion : niveau 4, critique ; processus critiques désignés ; pour les fêtes de 2028, rien n'a changé et les ventes de fin d'année augmentent : impact au moins équivalent ; mesures de prévention, de continuité et de reprise à prévoir avant novembre, en principe | 0,5 |
| b-1 | Apports du module (apprentissage automatique, distinct de l'IA générative : note de risque fondée sur de nombreux signaux et sur les fraudes vues chez de nombreux marchands, traitement en temps réel des volumes de décembre, moins de refus à tort que des règles fixes, extension aux points, allègement de l'examen manuel) | 0,5 |
| b-2 | Limites appliquées (« 99 % » invérifiable et sans taux de refus à tort ; fraude rare, donc risque de refuser beaucoup plus de clientes de bonne foi que de fraudeurs ; refus automatique et inexpliqué, seuil fixé par le prestataire ; volet des points jamais éprouvé ; biais et évolution des fraudes ; dépendance ; données des membres transmises en continu ; IA non infaillible) | 0,5 |
| b-3 | Trois conditions de mise en œuvre (essai mesuré avant décision, avec taux de détection et taux de refus à tort ; contrôle humain : seuil fixé par OLMIRÈNE, zone d'examen manuel, motif et recours ; données limitées et déléguée à la protection des données consultée ; maîtrise de l'IA des équipes ; mesures complémentaires sur les points) | 0,5 |

**Réponse attendue**

*3.3 a) – L'analyse d'impact d'un arrêt du PGI et du site marchand pendant les fêtes*

L'**analyse d'impact sur l'activité** identifie les processus d'une organisation et apprécie, pour chacun, les conséquences de son interruption sur plusieurs axes (clients, continuité, finances, image) et selon sa durée, à l'aide d'une échelle partagée ; elle désigne les processus critiques et fonde les durées d'interruption et les pertes de données admissibles, puis les mesures de continuité et de reprise (F12 § 4 ; ISO 22301:2019, annexe 3.6, en principe). Elle se distingue de l'analyse des risques, qui croise vraisemblance et gravité : ici, seul l'impact est apprécié, à partir de la panne réellement survenue (a-1).

**Processus touchés, lus sur les dépendances** (a-1) : le PGI est au centre de tout. Son arrêt bloque la **prise de commande en ligne et le paiement** (le site lui transmet les commandes payées ; il a encaissé environ 2 000 paiements dont les commandes ont été perdues), la **préparation et l'expédition** (le logiciel de gestion de l'entrepôt ne reçoit ses commandes que du PGI), la **facturation**, le **service clients** (réclamations), le **calcul des points** du Cercle (transmis la nuit par le PGI) et les **commandes des clients professionnels** (pharmacies, parfumeries, filiales, distributeurs). Le PGI, installé dans une seule salle informatique, sans installation de secours, est un **point unique de défaillance**. PÉTALUNE, dont le site ne dépend pas du PGI, a continué de vendre : son indépendance a limité l'impact.

**Évaluation avec l'échelle de l'annexe 3.3 D** (a-2) :

| Axe | Faits de l'annexe 3.3 | Niveau |
|---|---|---|
| **Processus et clients** | plusieurs processus arrêtés (prise de commande, préparation, facturation, points) ; environ 25 000 clients touchés, entre 10 000 et 50 000 ; environ 6 000 réclamations en dix jours, contre 1 500 habituellement ; environ 2 000 colis livrés après Noël ; quelques centaines d'avis négatifs, mais aucun écho dans la presse : l'image n'est pas « durablement atteinte » au sens de l'échelle | **3 – grave** |
| **Continuité de service** | interruption de 36 heures en décembre, plus de 24 heures en novembre ou en décembre ; le site a même continué d'encaisser sans enregistrer les commandes pendant quatre heures (des données perdues, à reconstituer) ; entrepôt sans commande à préparer un samedi de décembre | **4 – critique** |
| **États financiers** | environ 1,5 M€ de livraisons de décembre 2027 facturées en janvier 2028, entre 0,5 et 2 M€ « facturés sur l'exercice suivant », avec un encaissement retardé ; environ 2 000 commandes payées reconstituées et rapprochées à la main, des « milliers d'opérations à reprendre avant l'arrêté des comptes » ; ventes perdues d'environ 0,2 M€ et bons d'achat d'environ 20 k€, qui seuls relèveraient du niveau 2 ; le dernier rapprochement, fait à la mi-février 2028 avant l'arrêté des comptes de 2027, a permis d'établir l'exhaustivité des ventes : le niveau 4 n'est pas atteint. Rubriques exposées : chiffre d'affaires et rattachement des ventes de décembre à l'exercice 2027, créances sur les clients professionnels, trésorerie (encaissements retardés, remboursements), charges des gestes commerciaux, calendrier d'arrêté des comptes ; aucune écriture n'est à exposer | **3 – grave** |

**Conclusion** (a-3) : le niveau d'impact du scénario est le plus élevé des trois axes, soit **4, critique**. La prise de commande en ligne et son paiement, la préparation des commandes et la facturation, qui dépendent toutes du PGI, sont des **processus critiques** au sens de l'échelle. Pour les **fêtes de 2028**, l'impact serait au moins le même : rien n'a changé depuis la panne (PGI dans une seule salle, sans installation de secours, sans procédure en cas d'arrêt), alors que les ventes en ligne de novembre et décembre devraient augmenter d'environ 20 % et que le plan vise à doubler les ventes en ligne directes. L'analyse appelle, avant novembre 2028 et dans leur principe :
- **prévention** : supprimer le point unique de défaillance du PGI (installation de secours ou hébergement redondant), et ne pas faire de changement risqué pendant les fêtes ;
- **continuité** : un mode dégradé du site qui cesse d'encaisser quand le PGI ne reçoit plus les commandes, ou qui les conserve sans les perdre ; une procédure de préparation de secours à l'entrepôt ; une cellule de crise prévenue dès la première heure ;
- **reprise** : une durée maximale d'interruption admissible fixée bien en deçà de 24 heures pour novembre et décembre, et aucune commande payée perdue ; un exercice de reprise avant les fêtes.

Le temps aggrave l'impact : une panne un vendredi soir de décembre touche le pic des commandes, puis la préparation du samedi, puis la facturation de fin d'exercice.

*3.3 b) – Le module d'IA de SOLDAVIA Paiements*

Le module repose sur l'**apprentissage automatique** (F13 § 1) : un modèle apprend, à partir d'exemples de paiements frauduleux et légitimes, à attribuer une note de risque ; ce n'est pas une **IA générative**, qui produit du contenu.

**Apports** (b-1) :
- une note fondée sur de nombreux signaux combinés (montant, pays, appareil, historique, rythme des créations de comptes) plutôt que sur deux règles fixes (montant de plus de 400 €, pays de la carte), qui ont bloqué à tort environ 2 000 commandes de bonne foi en décembre 2027 ;
- un apprentissage sur les fraudes vues chez de nombreux marchands, utile contre des fraudeurs qui passent d'un site à l'autre ;
- un traitement en temps réel d'environ un million de commandes par an, dont plus du tiers en novembre et décembre, que deux personnes ne peuvent plus examiner à la main ;
- une extension aux **points de fidélité** (créations de comptes en série, environ 4 000 comptes ; environ 300 comptes vidés), aujourd'hui sans aucun contrôle ;
- un levier contre une fraude en hausse (environ 1 200 commandes payées avec des cartes volées, 150 k€ de paiements contestés, + 50 % en un an).

**Limites** (b-2) :
- l'annonce de « **99 % de fraudes bloquées** » est invérifiable : ni période, ni marchands, ni surtout taux de commandes de bonne foi refusées. Or la fraude est rare (environ 0,1 % des commandes) : si le module refusait à tort une commande de bonne foi sur cent, il refuserait environ 10 000 commandes de bonne foi par an, environ huit fois plus que de commandes frauduleuses — exactement ce que redoute Mme MARQUENTIN en décembre ;
- le **refus est automatique et inexpliqué**, sur un seuil fixé par le prestataire : OLMIRÈNE ne maîtrise ni l'arbitrage entre fraude évitée et ventes perdues, ni la réponse à une cliente refusée ; M. DORMESSAC le refuse à juste titre ;
- le volet des **points de fidélité** n'a jamais été utilisé : le modèle n'a pas appris ce type de fraude ;
- **biais et dérive** : un modèle appris sur d'autres marchands et d'autres clientèles peut pénaliser certaines clientes (par exemple les achats depuis l'étranger, alors que l'export se développe) ; les fraudeurs s'adaptent et le modèle vieillit ;
- **dépendance** envers SOLDAVIA Paiements (modèle, seuil, coût à la commande analysée) ;
- **données personnelles** : l'historique d'achat, les adresses et les caractéristiques des appareils de 1,2 million de membres seraient transmis en continu ; leur usage doit rester limité à la finalité de lutte contre la fraude et au nécessaire (RGPD, annexe 3.6, en principe) ;
- une IA n'est **jamais infaillible** : elle réduit le risque, elle ne le supprime pas.

**Trois conditions pour le retenir** (b-3) :
1. **Mesurer avant de décider** : faire tourner le module en observation pendant plusieurs semaines, sans refus automatique, ou sur l'historique de décembre 2027, et comparer aux règles actuelles le taux de fraudes détectées et le taux de commandes de bonne foi qui auraient été refusées ; ne l'activer que si les deux s'améliorent.
2. **Garder la main** : seuil fixé et revu par OLMIRÈNE ; refus automatique réservé aux notes les plus élevées, examen par le service clients d'une zone intermédiaire ; motif du refus communiqué à OLMIRÈNE ; possibilité pour la cliente de faire réexaminer sa commande ; suivi mensuel des deux taux.
3. **Encadrer les données et former** : la déléguée à la protection des données consultée avant la décision ; données transmises limitées au nécessaire et réservées à la lutte contre la fraude chez OLMIRÈNE ; formation des équipes qui utiliseront l'outil (maîtrise de l'IA exigée par l'AI Act depuis le 2 février 2025, annexe 3.6, en principe).

Le module ne dispense pas de mesures simples sur les points, que l'IA ne remplace pas : plafond de points pour un compte nouveau, vérification de l'adresse électronique, authentification renforcée avant d'utiliser des points.

**Réponses tolérées**
- Niveau 4 pour l'axe des processus et des clients seulement si le candidat pose explicitement l'hypothèse d'une image de la marque durablement atteinte (quelques centaines d'avis négatifs) ; l'arrêt de plusieurs processus relève, lui, du niveau 3 ; le niveau du scénario reste 4.
- Analyse d'impact présentée dans le temps (premières heures, samedi, semaine de Noël, arrêté des comptes) ou par processus, si les trois axes de l'échelle sont évalués.
- Mention de la durée maximale d'interruption et de la perte de données admissibles (RTO et RPO), sans plan détaillé.
- Pour b), conditions formulées autrement (essai sur une période limitée, contrat précisant l'usage des données et la réversibilité, indicateur de refus à tort) si elles répondent aux limites relevées ; ordre de grandeur des refus à tort exprimé qualitativement (« même un faible taux d'erreur porte sur beaucoup plus de clientes que de fraudeurs »).

**Erreurs fréquentes**
- *Analyse d'impact confondue avec l'analyse des risques* (vraisemblance × gravité) ou niveaux affirmés sans faits de l'annexe ; niveaux des axes additionnés au lieu de retenir le plus élevé (`JUR-T01`, `JUR-T08`).
- *Écritures comptables, provisions ou règles de rattachement exposées* — non attendues (`ET-34`).
- *Plan de continuité et plan de reprise détaillés*, ou *confondus* (`ET-02`, `JUR-S02`) : seules les orientations sont attendues.
- *IA présentée comme infaillible*, chiffre de « 99 % » repris sans critique (`ET-19`).
- *Apprentissage automatique confondu avec l'IA générative* (`ET-09`).
- *Classement de l'outil au regard de l'AI Act* ou analyse juridique du RGPD — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité, continuité | processus critiques, durée d'interruption et perte de données admissibles | F12 § 4 | notion de cours |
| Impact des risques SI sur les états financiers | rubriques exposées, calendrier d'arrêté, sans calcul comptable | F10 § 0 et § 4 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |
| IA de détection | apprentissage automatique, détection de fraude, biais, explicabilité, dépendance | F13 § 1 à § 3 | notion de cours |
| RGPD | finalité et minimisation des données transmises, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| AI Act | maîtrise de l'IA du personnel depuis le 02/02/2025, sans classement | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |

---

### 3.4 – La politique de sécurité du groupe élargi et les rôles de chacun (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : aucun paramétrage d'équipement, aucune mise en œuvre technique ; aucune démarche de reconnaissance formelle d'une norme ; aucun essai technique de sécurité ; aucun assujettissement à un texte sur la cybersécurité ; ni architecture de confiance ni dispositif de gestion des identités détaillés ; aucun droit des contrats.

**Annexes mobilisées** : annexe 3.4 (note du responsable de la sécurité du SI, organisation de la sécurité), annexe 3.3 (panne de décembre 2027, fraude aux points), annexe 3.6 (ISO/IEC 27001:2022, EBIOS Risk Manager, ISO 22301:2019, RGPD) et annexe 1.1 (groupe, filiales, PÉTALUNE et ses logiciels loués, agence web CORALVIS, comité de direction, objectif d'un SI sûr).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction : objectifs, périmètre, principes, organisation, règles, contrôle ; déclinée en charte et en procédures) et résilience organisationnelle définie (capacité de l'organisation à anticiper, absorber une crise et reprendre son activité) ; principes appliqués au cas (approche par les risques, y compris ceux des prestataires ; disponibilité, intégrité, confidentialité et traçabilité appliquées ; moindre privilège et comptes nominatifs ; responsabilité partagée avec les éditeurs ; socle commun proportionné pour PÉTALUNE) | 0,5 |
| a-2 | Périmètre du groupe élargi (OLMIRÈNE et ses sites, trois filiales, PÉTALUNE et ses quatre logiciels loués, site marchand, application et outil de gestion de la relation client, prestataires, utilisateurs, données des clients et des membres) justifié par les lacunes de la politique de 2019 | 0,5 |
| a-3 | Dispositions de résilience organisationnelle (cellule de crise, escalade vers la direction, contacts d'urgence, procédures dégradées pour les fêtes, exercices, retours d'expérience, sensibilisation) et pilotage (approbation par le comité de direction avant fin mars 2029, comité de sécurité, revue annuelle, plan d'action, audit), avec un indicateur complet | 0,5 |
| b-1 | Rôles et responsabilités de la direction générale et du comité de direction, de la DSI et du responsable de la sécurité du SI, distingués et appliqués | 0,5 |
| b-2 | Rôles et responsabilités de la déléguée à la protection des données, des fondateurs de PÉTALUNE et des prestataires, appliqués | 0,5 |
| b-3 | Rattachement du responsable de la sécurité du SI hors de la DSI (directeur général ou responsable de la gouvernance du SI du groupe), justifié (conflit d'intérêts, temps consacré, périmètre du groupe, accès au comité de direction), avec un lien fonctionnel avec la DSI | 0,5 |

**Réponse attendue**

*3.4 a) – La politique de sécurité du SI du groupe élargi*

La **politique de sécurité du système d'information** est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité de l'organisation, son périmètre, ses principes, l'organisation et les responsabilités, les règles et le dispositif de contrôle ; elle se décline en une charte opposable aux utilisateurs et en procédures (F12 § 1). Elle vise la **disponibilité**, l'**intégrité**, la **confidentialité** et la **traçabilité** de l'information. La **résilience organisationnelle** est la capacité de l'organisation, et non du seul système technique, à anticiper une crise, à l'absorber en continuant ses activités essentielles, puis à reprendre et à en tirer des leçons : décisions, rôles, procédures et exercices. La politique de 2019 d'OLMIRÈNE ne remplit plus ce rôle : rédigée par la DSI, jamais mise à jour, elle ignore le commerce en ligne, les logiciels loués et PÉTALUNE (a-1).

**Principes** (a-1) :
- **approche par les risques**, conduite avec une méthode comme EBIOS Risk Manager (annexe 3.6), qui part des scénarios réels, y compris ceux qui passent par l'écosystème : agence web, éditeurs, prestataire de paiement ; ISO/IEC 27001:2022 sert de cadre de référence, sans démarche de reconnaissance formelle ;
- **engagement de la direction** : la sécurité n'est pas « l'affaire de l'informatique » ; la politique est approuvée et suivie par le comité de direction ;
- **les quatre critères appliqués au cas** : disponibilité du commerce en ligne et du PGI en novembre et décembre (panne de 36 heures) ; intégrité des commandes, des paiements et des chiffres de ventes ; confidentialité des données des 1,2 million de membres du Cercle ; traçabilité des actions des administrateurs et des prestataires ;
- **moindre privilège et comptes nominatifs** : aucun compte d'administration partagé (comptes uniques de PÉTALUNE, accès permanents de CORALVIS), accès retirés au départ ;
- **responsabilité partagée avec les éditeurs** : l'éditeur sécurise sa plateforme, le client reste responsable de ses comptes, de ses données et de leurs usages — contrairement à ce que pense Mme TRÉVISOL ;
- **proportionnalité** : un socle commun de règles simples pour tout le groupe, que PÉTALUNE applique avec ses propres outils, afin de préserver sa rapidité.

**Périmètre** (a-2) : tout le **groupe élargi** — OLMIRÈNE (siège, usine, laboratoire et entrepôt d'Ambrevent), les **trois filiales** de distribution, **PÉTALUNE** et ses quatre logiciels loués ; les applications, qu'elles soient installées au siège ou louées (PGI, logiciel de gestion de l'entrepôt, site marchand et application hébergés par CORALVIS, outil de gestion de la relation client, logiciels de PÉTALUNE) ; les **prestataires** qui y accèdent (CORALVIS, éditeurs, SOLDAVIA Paiements) ; les **utilisateurs** des deux sociétés ; les **informations** à protéger, au premier rang les données des clients et des membres du Cercle, les commandes et les paiements, les données de ventes. Ce périmètre comble les angles morts de 2019.

**Résilience organisationnelle** (a-3) : une **cellule de crise** (directeur général, DSI, responsable de la sécurité du SI, directrice du commerce en ligne, communication, déléguée à la protection des données, fondateurs de PÉTALUNE si elle est touchée), réunie dès la première heure d'un incident grave, quand la direction n'a été prévenue que le samedi matin en décembre 2027 ; une **liste des contacts d'urgence** de l'agence web, des éditeurs et du prestataire de paiement ; des **procédures dégradées** pour les fêtes, issues de l'analyse d'impact (question 3.3) ; un **exercice** chaque année avant novembre ; un **retour d'expérience** après chaque incident (la panne de 2027 et la fraude aux points n'ont donné lieu à aucun) ; une **sensibilisation** de tous, y compris chez PÉTALUNE (faux courriel de changement de coordonnées bancaires de mars 2028), et une charte signée dans tout le groupe.

**Pilotage** (a-3) : politique approuvée par le **comité de direction** avant la fin de mars 2029, comme le demande le directeur général ; un **comité de sécurité** trimestriel (responsable de la sécurité du SI, DSI, déléguée à la protection des données, un fondateur de PÉTALUNE, directions métiers concernées) qui suit les risques, le plan d'action et les incidents ; une **revue annuelle** de la politique, et après tout incident majeur ou tout rachat ; un contrôle par l'audit interne. Indicateur :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de comptes d'administration nominatifs et revus | nombre de comptes d'administration (OLMIRÈNE, PÉTALUNE, CORALVIS, éditeurs) nominatifs et revus au cours du trimestre / nombre total de comptes d'administration | inventaire des comptes d'administration tenu par le responsable de la sécurité du SI | trimestrielle | 100 % à la fin de 2029 | processus |

*3.4 b) – Les rôles et les responsabilités*

| Acteur | Rôles et responsabilités en matière de sécurité |
|---|---|
| **Direction générale et comité de direction** (b-1) | Responsables en dernier ressort : approuvent la politique, fixent le niveau de risque acceptable et arbitrent les moyens ; examinent chaque trimestre les risques, les incidents et les indicateurs ; le directeur général dirige la cellule de crise ; chaque directeur fait appliquer la politique dans sa direction. |
| **DSI** (b-1) | Met en œuvre les mesures dans les systèmes qu'elle exploite (sauvegardes, redondance du PGI, accès, mises à jour, continuité) et rend compte de leur application ; ne rédige plus seule les règles ni ne contrôle seule leur respect. |
| **Responsable de la sécurité du SI** (b-1) | Conduit l'analyse des risques, rédige et fait vivre la politique, conseille les directions et les projets, contrôle l'application des règles (dont la revue des accès des prestataires), pilote la gestion des incidents et la sensibilisation, assure la veille ; rend compte au comité de direction. |
| **Déléguée à la protection des données** (b-2) | Informe et conseille sur les données personnelles des clients, des membres du Cercle et des salariés ; tient le registre des traitements du groupe, élargi à PÉTALUNE ; est informée sans délai de tout incident touchant des données personnelles (comptes vidés de leurs points) pour apprécier avec la direction les suites à donner ; est consultée sur les projets (module de SOLDAVIA Paiements, conseiller beauté) ; dispose du temps et de l'indépendance nécessaires ; elle n'exploite pas la sécurité. |
| **Fondateurs de PÉTALUNE** (b-2) | Responsables de la sécurité de leur société dans le cadre de la politique du groupe : comptes nominatifs, retrait des accès au départ, désignation d'un correspondant sécurité, application du socle commun, signalement des incidents ; ils gardent le choix de leurs outils, dans le respect de ces règles. |
| **Prestataires : CORALVIS et éditeurs des logiciels loués** (b-2) | Accèdent par des comptes nominatifs, limités au besoin et tracés, revus au moins chaque trimestre ; signalent sans délai tout incident ; respectent les exigences de sécurité du groupe ; l'éditeur sécurise sa plateforme, OLMIRÈNE et PÉTALUNE restent responsables de leurs comptes et de leurs données. |

**Rattachement du responsable de la sécurité du SI** (b-3) : il doit quitter le service de l'exploitation de la DSI pour être rattaché au **directeur général**, ou au responsable de la gouvernance du SI du groupe, lui-même rattaché au directeur général. Aujourd'hui, il est juge et partie : il propose des mesures que son propre service met en œuvre et dont il fixe les priorités, et il consacre 60 % de son temps à administrer des serveurs, c'est-à-dire à faire ce qu'il devrait contrôler. Son périmètre dépasse la DSI (PÉTALUNE, prestataires, directions métiers), et il doit pouvoir porter les risques devant le comité de direction. Il garde un lien fonctionnel étroit avec la DSI, qui met en œuvre les mesures, et un poste à temps plein consacré à la sécurité.

**Réponses tolérées**
- Rattachement au directeur administratif et financier ou à une fonction de gestion des risques, s'il est justifié par l'indépendance vis-à-vis de la DSI ; rattachement maintenu à la DSI refusé s'il n'est pas assorti d'une garantie d'indépendance.
- Autre indicateur complet et pertinent (taux de salariés sensibilisés dans le groupe, réalisation de l'exercice annuel de crise, délai de retrait des accès au départ, part des mesures du plan d'action réalisées).
- Rôles présentés sous forme de matrice de responsabilités (qui décide, réalise, est consulté, est informé), si les six acteurs sont couverts.
- Mention d'ISO/IEC 27001:2022 comme cadre de la politique et d'ISO 22301:2019 pour la continuité, sans démarche de reconnaissance formelle.

**Erreurs fréquentes**
- *Politique réduite à des mesures techniques* (outils, paramétrages) ou *confondue avec la charte informatique* (`ET-27`, `JUR-T12`).
- *Résilience réduite aux sauvegardes*, sans dimension organisationnelle (décisions, crise, exercices) (`JUR-S08`).
- *Responsable de la sécurité présenté comme un technicien* ou maintenu sous la DSI sans discussion (`ET-15`).
- *Déléguée à la protection des données confondue avec le responsable de la sécurité* (`ET-29`).
- *Norme, référentiel et solution confondus* : « installer ISO 27001 », démarche de reconnaissance formelle décrite (`ET-01`, `JUR-S06`).
- *Assujettissement à un texte sur la cybersécurité discuté* — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité, CID et traçabilité, acteurs | contenu de la politique, rôle du responsable de la sécurité, de la direction et du délégué à la protection des données | F12 § 1 ; F15 § 1 | notion de cours |
| ISO/IEC 27001:2022 | cadre de management de la sécurité de l'information, engagement de la direction | `iso_27001_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | appréciation des risques, y compris par l'écosystème | `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | continuité, exercices | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | registre des traitements, rôle du délégué à la protection des données | `rgpd` ; F15 § 1 et § 2 | applicable depuis le 25/05/2018 |

---

### 3.5 – Les données de durabilité et une IA générative responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données ESG, rôle du SI et de la DSI) ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (tension entre IA et sobriété, choix d'hébergement, modèles frugaux, trajectoire). Limites : aucun assujettissement à déterminer, aucun code d'exigence ni point de données des ESRS ; aucune donnée ni aucune empreinte à calculer ; aucun chiffre d'étude nationale sur l'empreinte du numérique ; AI Act et RGPD en principe, sans analyse juridique.

**Annexes mobilisées** : annexe 3.5 (demandes des deux distributeurs, état des données, projet du marketing, positions), annexe 3.6 (CSRD, ESRS révisées, RGESN, AI Act, RGPD), annexe 3.2 (certificats papier des ingrédients) et annexe 1.1 (environ 900 références d'OLMIRÈNE et 120 de PÉTALUNE, parts des canaux, société à mission, comité de mission, quatrième objectif d'« OLMIRÈNE 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Exigences de la CSRD et des ESRS présentées en principe et appliquées : état de durabilité des distributeurs fondé sur la double matérialité et couvrant leur chaîne de valeur ; normes thématiques concernées (climat et émissions de la chaîne de valeur, ressources et économie circulaire pour les emballages, origine des ingrédients au regard de la biodiversité et des travailleurs de la chaîne de valeur) ; vérification par un tiers indépendant ; conséquence : les données d'OLMIRÈNE entrent dans le reporting de ses clients, avec un enjeu de référencement | 0,5 |
| a-2 | Implications pour la collecte : données par produit (environ 300 références pour la seule chaîne de parfumeries), récurrentes, issues de sources dispersées (achats, formules, PGI, fournisseurs d'emballages, transporteurs), PÉTALUNE comprise ; saisie manuelle intenable (trois semaines pour 50 références) | 0,5 |
| a-3 | Implications pour la traçabilité et la fiabilité : chaque donnée reliée à sa source et à son justificatif, méthode documentée et datée, contrôles de complétude et de cohérence, propriétaire de chaque donnée, mêmes données pour les deux distributeurs ; lacunes actuelles relevées (tableur non daté, un tiers des emballages sans source, pays inconnus, aucun lien entre lot d'ingrédient, certificats et produits) | 0,5 |
| a-4 | Rôle du SI et de la DSI : architecte de la collecte (données de durabilité rattachées aux codes des produits du PGI, lien entre lots d'ingrédients, certificats dématérialisés et lots de production, intégration des fiches d'emballages et des données des transporteurs, production des deux formats à partir des mêmes données) et garante de la qualité et de la traçabilité (contrôles, droits, historique), en lien avec la responsable RSE et les achats | 0,5 |
| b-1 | Sobriété d'abord (besoin questionné : visuels limités, questionnaire sans IA générative pour les questions simples) ; modèle frugal spécialisé plutôt qu'un grand modèle généraliste ; hébergement dans l'Union chez un hébergeur transparent sur son énergie, souveraineté distinguée de la seule localisation ; données des membres limitées et non transférées hors de l'Union hors des conditions du RGPD ; transparence de l'AI Act en principe | 0,5 |
| b-2 | Trajectoire en étapes (mesure et cadrage, essai, généralisation sous condition, revue annuelle avec le comité de mission) et indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |
| b-3 | Deux limites justifiées (effet rebond, mesure partielle de l'empreinte, qualité moindre d'un petit modèle, coût, dépendance, pression concurrentielle) | 0,5 |

**Réponse attendue**

*3.5 a) – Ce que la CSRD et les ESRS impliquent pour les données demandées*

La **CSRD** (annexe 3.6) impose aux entreprises qui y sont soumises de publier un **état de durabilité**, établi selon les **ESRS**, fondé sur la **double matérialité** : leurs impacts sur l'environnement et les personnes, y compris dans leur **chaîne de valeur**, et les effets des enjeux de durabilité sur leur activité ; cet état est vérifié par un **tiers indépendant**. Les ESRS comprennent deux normes transversales et des normes thématiques ; plusieurs touchent directement les produits d'OLMIRÈNE vendus par les deux distributeurs : le **climat**, dont les émissions de gaz à effet de serre comprennent celles de la chaîne de valeur (scope 3), dont celles des produits achetés ; les **ressources et l'économie circulaire**, pour les emballages ; la **biodiversité** et les **travailleurs de la chaîne de valeur**, auxquels se rattache l'origine des ingrédients naturels. L'assujettissement d'OLMIRÈNE n'est pas à déterminer ; ses données deviennent en tout cas une partie du reporting de ses clients, et elles doivent être assez fiables pour résister à la vérification du tiers indépendant. L'enjeu est aussi commercial : environ 11 % du chiffre d'affaires et le prochain référencement chez le groupe de parapharmacies (a-1). Il rejoint la mission de l'entreprise et le troisième objectif d'« OLMIRÈNE 2032 ».

**Collecte** (a-2) : les données sont demandées **par produit** (environ 300 références pour la seule chaîne de parfumeries, sur environ 900 pour OLMIRÈNE et 120 pour PÉTALUNE), **chaque année** ou chaque trimestre, sous deux formats différents (fichier, portail). Elles viennent de sources dispersées, internes (achats et certificats, logiciel de gestion des formules pour la composition, PGI pour les lots de production) et externes (fournisseurs d'emballages, transporteurs, cabinet du bilan de 2025). La saisie à la main par le service achats — trois semaines pour 50 références, sans justification possible — ne peut pas être généralisée : la collecte doit être organisée, répétable et couvrir PÉTALUNE, qui ne suit rien.

**Traçabilité et fiabilité** (a-3) : chaque chiffre transmis doit pouvoir être **relié à sa source et à son justificatif** (le certificat du lot, la fiche technique de l'emballage, le relevé du transporteur), à une **méthode documentée et datée** (pour l'empreinte carbone : périmètre, facteurs utilisés, date), à un **propriétaire** qui en répond, et passer des **contrôles** de complétude et de cohérence ; les deux distributeurs doivent recevoir les mêmes valeurs. Les données actuelles n'y satisfont pas : empreinte connue à l'échelle de l'entreprise seulement et non mise à jour depuis 2025 ; pays d'origine parfois inconnu ; aucun lien entre un lot d'ingrédient, ses certificats et les produits fabriqués ; tableur des emballages non daté, sans source pour un tiers d'entre eux ; données de transport jamais collectées.

**Rôle du SI et de la DSI** (a-4) : la DSI est l'**architecte de la collecte** et la **garante de la qualité et de la traçabilité** des données de durabilité (F14 § 2), la responsable RSE fixant les méthodes et les achats étant propriétaires des données des ingrédients et des emballages :
- rattacher les données de durabilité aux **codes des produits** déjà tenus dans le PGI, sans tableur parallèle ;
- **relier les lots d'ingrédients à leurs certificats dématérialisés et aux lots de production** du PGI, ce que pourrait prolonger le registre de traçabilité de la question 3.2 ;
- intégrer les fiches des fournisseurs d'emballages et collecter les données des transporteurs plutôt que de les ressaisir ;
- stocker les éléments de calcul de l'empreinte par produit (composition, emballages, transport) et la méthode utilisée, avec leur historique ;
- appliquer des contrôles automatiques, des droits d'accès et une piste d'audit (qui a saisi ou modifié quoi, quand) ;
- produire le fichier trimestriel et la saisie dans le portail à partir des **mêmes données**, et étendre la collecte à PÉTALUNE.
C'est une démarche d'« IT for green » : le numérique au service de la stratégie de durabilité.

*3.5 b) – Une transition numérique responsable pour l'IA générative du marketing*

La **sobriété numérique** consiste à questionner le besoin avant de chercher l'efficacité ; elle ne se réduit pas à économiser l'énergie (F14 § 3). L'IA générative consomme de l'énergie et des ressources à chaque usage ; le comité de mission rappelle que le plan veut un SI sobre.

**Hébergement et modèles frugaux** (b-1) :
- **questionner le besoin** : environ 20 000 visuels par an, chacun choisi parmi une dizaine d'essais, soit environ 200 000 générations : limiter la génération aux déclinaisons utiles, réutiliser les photos existantes, plafonner le nombre d'essais ; pour les questions simples des clientes, le **questionnaire de diagnostic sans IA générative** proposé par la DSI suffit ;
- **modèle frugal** : pour le conseiller, un **modèle plus petit, spécialisé** sur le catalogue et les conseils d'OLMIRÈNE, plutôt qu'un grand modèle généraliste facturé à la requête ; il consomme moins et répond sur ce qui est vendu ;
- **hébergement** : dans l'Union européenne, chez un hébergeur qui publie l'énergie consommée par ses centres de données et son origine ; la **souveraineté** ne tient pas seulement à la localisation des serveurs, mais aussi au droit applicable au fournisseur et à la possibilité d'en changer ;
- **données des clientes** : l'historique d'achat des membres du Cercle n'est utilisé que s'il est nécessaire, et il n'est pas transféré hors de l'Union hors des conditions prévues par le RGPD (annexe 3.6, en principe) ;
- **transparence** : les clientes sont informées qu'elles échangent avec une IA et les visuels générés sont marqués (AI Act, annexe 3.6, en principe) ; le RGESN sert de grille d'écoconception, notamment pour l'algorithmie et l'IA.

**Trajectoire** (b-2) :
1. **Premier semestre 2029 — mesurer et cadrer** : mesure de référence de l'empreinte des services numériques du marketing, critères de choix (utilité, énergie, hébergement, données) ; règle de sobriété pour les visuels.
2. **Second semestre 2029 — essayer** : essai du conseiller sur une gamme, avec le petit modèle hébergé dans l'Union, avant les fêtes de 2029 ; comparaison de la satisfaction des clientes et de l'énergie consommée avec le questionnaire.
3. **2030 à 2032 — généraliser sous condition** : extension à toutes les gammes et à PÉTALUNE si la valeur est prouvée ; revue annuelle avec le comité de mission, qui suit un indicateur :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Énergie consommée par conversation du conseiller beauté | énergie consommée par le modèle du conseiller sur le mois (kWh) / nombre de conversations du mois | relevés de consommation fournis par l'hébergeur ; journaux du conseiller | mensuelle | mesure de référence pendant l'essai de 2029, puis baisse d'au moins 30 % d'ici 2031 | environnement |

**Deux limites** (b-3) :
- l'**effet rebond** : un conseiller ouvert jour et nuit et des visuels faciles à produire peuvent multiplier les usages, si bien que la consommation totale augmente même si chaque conversation consomme moins ;
- une **mesure partielle** : l'hébergeur ne fournit que l'énergie de l'usage, sans la fabrication des serveurs ni l'énergie dépensée pour construire le modèle ; l'indicateur sous-estime l'empreinte réelle ;
- autres limites acceptées : un petit modèle peut répondre moins bien et pénaliser les ventes face à des concurrents qui « le font déjà » ; coût et compétences nécessaires pour spécialiser un modèle ; dépendance envers un hébergeur ; risque de réponses fausses sur des conseils de soin.

**Réponses tolérées**
- Exigences de la CSRD présentées par les trois qualités de données (exactitude, complétude, traçabilité) plutôt que par normes thématiques, si le lien avec la chaîne de valeur et la vérification est établi.
- Outil dédié aux données de durabilité, relié au PGI, proposé à la place d'un enrichissement du PGI, si la traçabilité jusqu'aux sources est assurée.
- Abandon pur et simple du conseiller conversationnel au profit du questionnaire, s'il est justifié par la sobriété et le besoin réel, avec une trajectoire pour les visuels.
- Autre indicateur complet (nombre de visuels générés par visuel publié, part des conversations traitées par le questionnaire sans IA générative, énergie mensuelle des services d'IA du marketing).

**Erreurs fréquentes**
- *Assujettissement d'OLMIRÈNE déterminé* — non demandé, l'annexe 3.6 l'exclut (`ET-41`).
- *CSRD réduite à un rapport annuel*, ou *rôle de la DSI confondu avec celui du vérificateur* (`ET-17`).
- *Sobriété confondue avec l'économie d'énergie*, sans questionner le besoin (`ET-12`).
- *Souveraineté réduite à la localisation des serveurs* (`ET-37`).
- *Empreinte limitée à l'électricité de l'usage* (`ET-38`).
- *Chiffres d'études nationales cités sans source* ou empreinte calculée — non attendus.
- *Analyse juridique de l'AI Act ou du RGPD* — non attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD, modifiée par Omnibus I | état de durabilité, double matérialité, chaîne de valeur, vérification ; assujettissement non déterminé | `csrd`, `csrd_omnibus` ; F14 § 2 ; fiche commune § 1 et § 5 | en vigueur ; Omnibus I non transposé en France |
| ESRS révisées | architecture : normes transversales et thématiques (climat, ressources et économie circulaire, biodiversité, travailleurs de la chaîne de valeur) | `esrs_2026` ; fiche commune § 2 | applicable aux exercices ouverts à compter du 01/01/2027 |
| GHG Protocol | émissions indirectes de la chaîne de valeur (scope 3), en principe | `ghg_protocol` ; F14 § 4 | en vigueur |
| RGESN | écoconception, utilité du service, algorithmie et IA | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| AI Act | transparence (information des personnes, marquage des contenus), maîtrise de l'IA, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |
| RGPD | minimisation, transferts hors de l'Union en principe | `rgpd` ; F15 § 7 | applicable depuis le 25/05/2018 |
| Sobriété, cloud, centres de données | sobriété distincte de l'efficacité, souveraineté, tension IA et sobriété | F14 § 3 et § 5 | notion de cours |
