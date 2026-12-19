# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 100 — Dossier 1 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement ; § 4, organisation de la DSI ; § 8, pièges), F02 gouvernance et référentiels (§ 5, ITIL ; § 6, comitologie), F03 architecture et cloud (§ 5.1, modèles de service ; § 5.2, responsabilité partagée ; § 5.3, réversibilité ; § 7, pièges), F04 ESN et contrats (§ 1, typologie ; § 3, niveaux de service ; § 4, clauses critiques ; § 6, risques de la relation ; § 7, pièges), F05 projets (§ 1, acteurs ; § 2.2, priorisation MoSCoW ; § 3, cahier des charges), F06 connaissances (§ 1, modèle SECI ; § 2.2, gouvernance), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 5, AI Act), F15 RGPD opérationnel (§ 5, contrat avec un prestataire ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Les orientations du système d'information et les technologies émergentes | `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3 |
| 1.2 L'organisation de la fonction système d'information | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) | 2,5 |
| 1.3 Le passage de la billetterie en mode SaaS | `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 2,5 |
| 1.4 Le projet de contrat d'infogérance du progiciel | `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD | 1,5 |
| 1.5 Le cahier des charges de l'application « quatre saisons » | `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique | 1,5 |
| 1.6 La gouvernance du wiki technique | `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) | 2 |
| **Dossier 1 – Orienter, organiser et faire évoluer le système d'information** |  | **13** |

Répartition indicative : connaissances (stratégie du SI alignée, modèles d'organisation, mode SaaS, structure du cahier des charges, gouvernance d'un dispositif de connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, 1.5 a-1 et 1.6 a-1, ainsi que la part de définition des autres items) ; analyse des annexes et recommandations environ 10 points, soit plus des trois quarts. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

Aucun droit des collectivités territoriales, des sociétés publiques locales ni des sociétés n'est attendu : le statut, les actionnaires et le conseil d'administration sont des faits donnés par l'énoncé. Aucun droit des contrats au-delà du principe, aucun droit du travail, aucune règle comptable au-delà du principe, aucune analyse stratégique générale du modèle de la station, aucun chiffrage et aucune procédure de choix d'un prestataire ne sont demandés.

---

### 1.1 – Les orientations du système d'information et les technologies émergentes (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limites : « Ne pas confondre alignement stratégique et simple adéquation technique. » « Ne pas se limiter à une veille passive : intégrer l'analyse prospective dans l'évaluation des opportunités SI. »

**Annexes mobilisées** : annexes 1.2 (extraits du plan, note du directeur général, notes de veille), 1.1 (système d'information, plan « ALTEVANE 2032 ») et 1.8 (stratégie du système d'information, AI Act, RGPD).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Stratégie du SI alignée définie : orientations déduites de la stratégie de l'organisation, priorités et moyens, cohérence permanente avec les objectifs métiers, technologies émergentes intégrées par leurs apports et non par effet de mode ; constat qu'ALTEVANE Montagne n'en a pas (priorités fixées au fil des demandes et des pannes) | 0,5 |
| a-2 | Quatre orientations, chacune reliée à un objectif d'« ALTEVANE 2032 » et à un constat de l'annexe 1.2 (1,5 pt pour quatre orientations reliées ; 1 pour trois ; 0,5 pour deux) | 1,5 |
| a-3 | Deux technologies appréciées : opportunité au regard d'une orientation, limites tirées des notes de veille et du cas, conditions de mise en œuvre (0,5 par technologie) | 1 |

**Réponse attendue**

*La stratégie du système d'information alignée* (0,5 pt)

La **stratégie du système d'information** est l'ensemble des orientations, déduites de la stratégie de l'organisation, qui fixent ce que le système d'information doit permettre, ses priorités et ses moyens (annexe 1.8). Elle est **alignée** lorsqu'elle est en cohérence permanente avec les objectifs métiers : elle se révise quand la stratégie change, et elle est organisationnelle autant que technique (F01 § 1). Elle intègre les **technologies émergentes** pour ce qu'elles apportent à ces objectifs, en mesurant leurs limites et leurs conditions, et non pour elles-mêmes.

En l'espèce, ALTEVANE Montagne n'a **pas de stratégie écrite** : environ 40 demandes d'évolution ont été traitées dans l'ordre d'arrivée, interrompues par les pannes, sans examen par le comité de direction, et les trois quarts portaient sur l'hiver, alors que le plan veut des « destinations de quatre saisons ». Le système d'information sert le modèle d'hier.

*Quatre orientations reliées au plan* (1,5 pt)

| Orientation | Objectif d'« ALTEVANE 2032 » servi | Constat de l'annexe 1.2 | Contenu |
|---|---|---|---|
| **1. Un système d'information de vente « quatre saisons »** | objectif 1 (activités hors de l'hiver, surtout à Combrelaz) | billetterie qui ne connaît que des forfaits ; activités d'été vendues aux guichets et par téléphone, aucune en ligne | une billetterie capable de vendre toute activité, en toute saison, avec des créneaux et des capacités ; l'application et le site ouverts toute l'année |
| **2. Une vente directe et unifiée, ouverte aux partenaires** | objectif 2 (vendre directement et simplement toute l'offre, avec les partenaires) | partenaires reliés par des tableurs envoyés par courriel ; aucune offre combinée achetable en un seul paiement | un parcours d'achat unique (forfait, cours, location, activité) ; des échanges automatisés avec les écoles de ski, les loueurs et l'office de tourisme au lieu des fichiers ; un compte client unique |
| **3. Un système d'information fiable et sûr, y compris industriel** | objectif 3 (sécurité et fiabilité des installations et du SI) | réponse aux pannes au fil de l'eau ; priorités dictées par les incidents | une fonction SI organisée pour la pointe de l'hiver et les deux stations (question 1.2), des niveaux de service maîtrisés avec les prestataires (question 1.4), une gouvernance qui couvre l'informatique de gestion et l'informatique industrielle |
| **4. Piloter l'exploitation par des données fiables, pour une montagne plus sobre** | objectif 4 (réduire l'eau, l'énergie et les ressources numériques) | ouverture des pistes, damage et production de neige décidés sur une soixantaine de relevés à la perche notés sur papier | des données mesurées et partagées pour ouvrir les pistes et produire la neige « au plus juste » ; des choix numériques eux-mêmes sobres |

Ces orientations sont **arrêtées par le comité de direction**, sur votre proposition, puis traduites en un portefeuille de projets arbitré selon leur contribution au plan : c'est la réponse à la demande du directeur général (« dites-moi où aller »). Le système d'information cesse d'être piloté par les demandes et les pannes.

*Deux technologies émergentes appréciées* (1 pt)

Le candidat en choisit deux ; chacune est notée 0,5 si l'opportunité est reliée à une orientation et si les limites et les conditions viennent du cas.

| Technologie | Opportunité | Limites | Conditions |
|---|---|---|---|
| **Mesure de la hauteur de neige par les engins de damage** | orientation 4 : remplacer les relevés manuels par une carte continue de la hauteur de neige ; environ 10 % de neige de culture en moins selon les exploitants équipés, donc moins d'eau et d'énergie ; ouverture et damage décidés sur des données à jour | résultats annoncés par des offreurs, non vérifiés ; précision qui dépend du relevé du terrain l'été et doit être contrôlée sur le terrain ; données stockées par le fournisseur de l'équipement (dépendance, accès aux données) | essai sur un secteur avant d'équiper les 22 engins ; formation des conducteurs ; contrat qui garantit à ALTEVANE Montagne l'accès à ses données ; décision d'ouverture qui reste au service des pistes |
| **Forfait dématérialisé dans le téléphone** | orientations 1 et 2 : achat et rechargement jusqu'à la dernière minute, moins de passages en caisse le samedi matin, moins de cartes fabriquées | 250 des 420 bornes ne lisent pas un téléphone ; batteries sensibles au froid ; clients sans téléphone compatible ; dépendance aux systèmes des fabricants de téléphones | à coupler au renouvellement de la billetterie (question 1.3) ; carte à puce maintenue comme alternative (inclusion) ; bornes adaptées par étapes |
| **Assistant conversationnel d'IA générative** | orientation 2 : répondre jour et nuit, dans plusieurs langues, à une clientèle dont un tiers vient de l'étranger à Altevane 1800 ; environ 40 % des questions écrites traitées sans intervention humaine | l'IA générative **produit** des réponses plausibles mais **non garanties exactes** : une piste annoncée ouverte alors qu'elle est fermée engage la station ; elle n'apprend pas seule l'état des pistes, il faut la relier à des données fiables ; questions qui contiennent des données personnelles | réponses sur l'ouverture des pistes tirées d'une source unique et à jour, non « inventées » ; possibilité de joindre un agent ; transparence : les visiteurs sont informés qu'ils échangent avec une IA (AI Act, depuis le 2 août 2026) ; maîtrise de l'IA du personnel (depuis le 2 février 2025) ; données personnelles protégées (RGPD, en principe) |
| **Jumeau numérique du domaine** | orientations 1 et 4 : simuler l'ouverture des pistes, la production de neige ou une nouvelle activité d'été avant de décider ; support de dialogue avec les élus | coût annoncé d'environ 2 M€ sur trois ans, plus de la moitié des dépenses annuelles du système d'information ; suppose des données fiables et reliées, qui n'existent pas (relevés papier, fichiers) ; technologie encore à l'essai chez quelques grands domaines | à reporter : il ne vient qu'après les orientations 2 et 4, une fois les données mesurées et partagées ; veille active à poursuivre |

**Recommandation** : la mesure de la neige par les engins de damage et le forfait dans le téléphone servent directement le plan et s'appuient sur des projets déjà nécessaires ; l'assistant d'IA générative est utile s'il est relié aux données d'ouverture et gouverné ; le jumeau numérique est prématuré.

**Réponses tolérées**
- Orientations formulées autrement (par exemple « relation client unique toute l'année », « gouvernance du système d'information et priorisation des demandes », « numérique responsable »), si chacune est reliée à un objectif et à un constat.
- Analyse de deux autres technologies que celles retenues dans la recommandation, si l'opportunité, les limites et les conditions sont tirées du cas ; conclusion favorable au jumeau numérique si le préalable des données est traité.
- Référence au modèle SAM ou à la chaîne de valeur en appui, si la réponse reste centrée sur les orientations et les technologies.

**Erreurs fréquentes**
- *Stratégie réduite à une liste d'outils* (« acheter un jumeau numérique et un assistant d'IA ») sans objectifs ni constats (ET-06 ; `JUR-G02`).
- *Technologie présentée sans limites* ou IA générative présentée comme infaillible ; IA générative confondue avec l'apprentissage automatique (ET-19 ; ET-09).
- *Orientations sans lien avec les objectifs d'« ALTEVANE 2032 »* ou définition récitée sans application (`JUR-T01`).
- *Analyse stratégique générale du modèle quatre saisons, bilan ou structure d'un schéma directeur, démarche de veille, calcul de rentabilité d'une technologie* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Stratégie du SI et alignement | cohérence permanente avec la stratégie, technologies émergentes appréciées | F01 § 1 ; ET-06 | notion de cours |
| IA générative | contenus plausibles mais non garantis exacts, risques, conditions | F13 § 1 et § 3 ; ET-09 ; ET-19 | notion de cours |
| AI Act (règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744) | maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026, en principe | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée [V] |
| RGPD | données personnelles des visiteurs, en principe | `rgpd` | en vigueur [V] |

---

### 1.2 – L'organisation de la fonction système d'information (2,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) ».

**Annexes mobilisées** : annexes 1.3 (organigramme simplifié, constats de la DSI, options, témoignages), 1.1 (deux stations, effectif, DSI, automaticiens) et 1.8 (organisation de la fonction SI).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèles présentés (centralisé, décentralisé, fédéral ; bimodal, s'il est cité, sans confusion) avec leurs forces et leurs limites ; les trois options rattachées à un modèle | 0,5 |
| a-2 | Comparaison des trois options selon les trois critères de la question (systèmes industriels, saisonnalité, deux stations), appuyée sur les faits de l'annexe 1.3 (1 pt si les trois options sont comparées sur les trois critères ; 0,5 si la comparaison est partielle) | 1 |
| a-3 | Recommandation justifiée, avec la place des automaticiens (rattachement à l'exploitation, règles communes de la DSI) et celle des correspondants (rôle reconnu, pôle de proximité l'hiver, assistance le week-end) (1 pt si les deux places sont précisées ; 0,5 sinon) | 1 |

**Réponse attendue**

*Les modèles d'organisation de la fonction SI* (0,5 pt)

Une fonction SI **centralisée** confie à une DSI unique la décision et l'exploitation pour toute l'organisation : cohérence, sécurité homogène, économies d'échelle, mais éloignement des métiers et du terrain. Une fonction **décentralisée** laisse chaque entité gérer son informatique : proximité et réactivité, mais redondances, hétérogénéité et sécurité inégale. Le modèle **fédéral** combine une DSI centrale, qui fixe la gouvernance, l'architecture, la sécurité et le socle commun, et des relais locaux, qui servent les besoins de proximité ; il exige des rôles clairs et de la coordination (annexe 1.8 ; F01 § 4). Le modèle **bimodal** sépare, dans la DSI, un mode stable et un mode exploratoire : il ne répond pas à la question posée ici, qui porte sur la répartition entre informatique de gestion, informatique industrielle et proximité.

L'option 1 relève du modèle **centralisé**, l'option 2 d'un modèle **décentralisé** par nature d'informatique (gestion et industrielle), l'option 3 du modèle **fédéral**.

*Comparaison des trois options* (1 pt)

| Critère | Option 1 : tout à la DSI | Option 2 : deux fonctions séparées | Option 3 : organisation hybride |
|---|---|---|---|
| **Systèmes industriels** | règles et inventaire communs pour toute l'informatique ; mais les automaticiens, éloignés de l'exploitation, perdent leur réactivité sur les remontées et la neige, ce que refuse M. CASTELVOIX | les automaticiens restent proches des installations, mais ils continuent de gérer seuls leurs postes de supervision ; la DSI apprend les changements lors des incidents, sans inventaire commun : l'objectif 3 du plan (fiabilité et sécurité, y compris industrielles) n'est pas tenu | les automaticiens restent à l'exploitation, mais appliquent les règles communes fixées par la DSI (architecture, inventaire, sécurité) : proximité et cohérence |
| **Saisonnalité** | une DSI de 11 personnes au siège, sans astreinte, ne suit pas une demande triplée l'hiver (environ 900 demandes par mois contre 300), ni les incidents du samedi matin | rien ne change pour la pointe : assistance téléphonique improvisée le samedi par M. CALMONDIN | un pôle de proximité ouvert l'hiver, y compris le week-end, dimensionné sur la pointe et allégé en intersaison |
| **Deux stations** | tout part du siège, à Combrelaz : 40 minutes de route jusqu'à Altevane 1800, qui compte 38 des 50 remontées (« trente skieurs devant une caisse en panne à Altevane 1800 ») | chaque station dépend de correspondants informels, que personne n'a formés | un relais dans chaque station l'hiver, adossé au siège |
| **Bilan** | cohérente mais éloignée du terrain | proche du terrain mais incohérente et fragile | équilibre cohérence et proximité ; exige des rôles écrits et une coordination réelle |

*Recommandation : l'option 3, une organisation fédérale* (1 pt)

L'option 3 répond aux trois contraintes : la DSI garde la **cohérence** (règles, architecture, sécurité, socle commun, prestataires) pour toute l'informatique, y compris industrielle, et le **terrain** est servi au plus près, en saison et dans chaque station.

- **Les automaticiens** restent rattachés hiérarchiquement à la direction de l'exploitation : leur premier métier est le fonctionnement des remontées et de la production de neige. Ils sont rattachés **fonctionnellement** à la DSI pour les règles communes : inventaire partagé des postes de supervision, règles d'architecture et de sécurité fixées par la DSI pour toute l'informatique (leur contenu détaillé n'est pas l'objet de la question), information de la DSI avant tout changement. Un référent automaticien, par exemple M. SORBELLAZ, siège avec la DSI dans une instance mensuelle de coordination de l'informatique industrielle, présidée par vous et M. CASTELVOIX.
- **Les correspondants** deviennent des **relais reconnus** : leur rôle est écrit (assistance de premier niveau, remontée des incidents, relais des formations auprès des saisonniers), ils sont formés et disposent d'un temps dédié l'hiver ; ils travaillent avec le **pôle de proximité** de leur station.
- **Le pôle de proximité** : de décembre à avril, un technicien de la DSI présent dans chaque station, notamment le samedi matin, et une **astreinte organisée le week-end** remplaçant la disponibilité improvisée de M. CALMONDIN.
- **La coordination** : un comité trimestriel de l'informatique réunit la DSI, l'exploitation et les responsables des stations ; vous y rendez compte au comité de direction.

**Réponses tolérées**
- Recommandation de l'option 1, si la réponse organise la proximité (techniciens détachés dans les stations, astreinte) et garde les automaticiens au plus près des installations ; recommandation de l'option 2 seulement si elle est complétée par des règles communes et un inventaire partagé, ce qui la rapproche de l'option 3.
- Mention d'un rôle de responsable de la sécurité des systèmes d'information pour toute l'informatique, sans en faire l'objet de la réponse.
- Comparaison présentée sous forme rédigée plutôt qu'en tableau, si les trois critères sont traités.

**Erreurs fréquentes**
- *Modèle fédéral confondu avec le modèle décentralisé*, ou *bimodal confondu avec « hybride entre interne et externe »* (F01 § 8).
- *Comparaison sans les faits de l'annexe* (demande triplée l'hiver, samedi matin, 40 minutes de route, postes de supervision gérés seuls) (`JUR-G05` ; `JUR-T03`).
- *Recommandation sans place précise des automaticiens ni des correspondants* (`JUR-T01`).
- *Gestion des compétences, masse salariale, droit du travail de l'astreinte, détail des mesures de sécurité des systèmes industriels* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles d'organisation de la DSI | centralisé, décentralisé, fédéral, bimodal ; forces et limites | F01 § 4 et § 8 | notion de cours |
| Comitologie | instances de coordination | F02 § 6 | notion de cours |

---

### 1.3 – Le passage de la billetterie en mode SaaS (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (proposition de l'éditeur, note du responsable de la billetterie), 1.1 (logiciel de 2014, 420 bornes, saisonniers) et 1.8 (mode SaaS, réversibilité, RGPD).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Mode SaaS défini (application fournie en service sur abonnement, exploitée et mise à jour par l'éditeur) ; le client reste responsable de ses données, de ses accès, de son paramétrage et de ses usages | 0,5 |
| a-2 | Impacts organisationnels sur au moins trois métiers (DSI, service commercial, caisses, exploitation des remontées et contrôle d'accès, activités d'été et partenaires), tirés de l'annexe 1.4 et reliés à la saisonnalité (1 pt pour trois métiers ou plus ; 0,5 pour deux) | 1 |
| a-3 | Impacts juridiques, en principe : un service régi par un contrat au lieu d'un logiciel détenu ; données des clients et des passages hébergées par l'éditeur, dont ALTEVANE Montagne garde la responsabilité (RGPD, en principe) ; dépendance et réversibilité insuffisante | 0,5 |
| a-4 | Impacts comptables, en principe : un abonnement en charge d'exploitation, récurrent et proportionné à l'activité, au lieu d'investissements ; fin d'utilisation du logiciel et des serveurs de 2014, déjà largement amortis | 0,5 |

**Réponse attendue**

*Le mode SaaS* (0,5 pt)

En **mode SaaS**, l'éditeur fournit une application complète en service, sur abonnement : il l'exploite sur son infrastructure et la met à jour pour tous ses clients ; le client y accède par un navigateur. Le client ne délègue pas tout : il reste responsable de ses **données**, des **accès** de ses utilisateurs, de son **paramétrage** et de ses **usages** (annexe 1.8 ; F03 § 5.1 et § 5.2). Avec « GLACERNE en ligne », les serveurs de billetterie du siège disparaissent ; les 420 bornes restent, reliées au service distant par le réseau des stations.

*Impacts organisationnels sur les métiers* (1 pt)

| Métier | Ce qui change |
|---|---|
| **DSI** | fin de l'exploitation des serveurs de billetterie et de leurs mises à jour ; nouveau métier de pilotage du contrat et des niveaux de service, de gestion des accès, d'intégration avec le site, l'application et les partenaires, et de préparation des deux mises à jour annuelles imposées (tests, information des caisses) |
| **Service commercial et marketing** | il paramètre lui-même tarifs et produits : plus d'autonomie, mais une responsabilité nouvelle ; il faut une règle de double validation avant publication et des droits limités, pour éviter « une erreur de prix un vendredi soir » |
| **Caisses** | caisses par navigateur ; saisonniers recrutés en décembre à former chaque hiver, d'autant que la mise à jour de décembre peut changer les écrans en pleine saison ; dépendance au réseau : une procédure de secours est à écrire |
| **Exploitation des remontées et contrôle d'accès** | les bornes dépendent d'un service distant : en cas de coupure, elles lisent les forfaits déjà vendus pendant 12 heures seulement ; une mise à jour pendant les vacances de Noël fait peser un risque sur les passages un jour de pointe : il faut obtenir un calendrier hors des périodes de pointe |
| **Activités d'été et partenaires** | le module « multi-activités » permet enfin de vendre l'été et les prestations des partenaires : la responsable des activités d'été et les partenaires deviennent utilisateurs du système, ce qui sert les objectifs 1 et 2 d'« ALTEVANE 2032 » |

Le passage au SaaS transforme moins la technique que les métiers : la DSI passe de l'exploitation au pilotage, le service commercial devient gestionnaire de l'offre, les caisses et l'exploitation deviennent dépendantes d'un service extérieur et de son calendrier.

*Impacts juridiques, en principe* (0,5 pt)

ALTEVANE Montagne ne détient plus un logiciel installé : elle consomme un **service**, dont ses garanties ne tiennent plus qu'au **contrat** (disponibilité, calendrier des mises à jour, responsabilité). Les données des clients (comptes en ligne, achats, photos des forfaits saison) et des passages aux bornes sont **hébergées par l'éditeur**, dans l'Union européenne : ALTEVANE Montagne garde la responsabilité de leur protection et le contrat doit encadrer le traitement qu'en fait l'éditeur pour son compte (RGPD, en principe ; annexe 1.8). La **réversibilité** n'est pas organisée (« restituées sur demande, dans un format à préciser ») : les 300 000 comptes clients rendent la sortie difficile ; la **dépendance** envers l'éditeur augmente, d'autant que la version installée s'arrête en 2030.

*Impacts comptables, en principe* (0,5 pt)

Le logiciel et les serveurs acquis en 2014 étaient des **investissements**, déjà largement amortis : leur utilisation prend fin et ils sortent de l'actif pour une valeur nette comptable faible. L'abonnement (environ 220 000 € par an au niveau d'activité de 2027-2028) est une **charge d'exploitation** récurrente, proportionnée aux journées-skieur vendues : elle baisse lors d'une mauvaise saison, mais elle est due chaque année, tant que dure le contrat. La comparaison doit porter sur le coût complet sur la durée du contrat, et non sur la seule disparition des achats de serveurs.

**Réponses tolérées**
- Impacts comptables présentés comme un passage de dépenses d'investissement (CAPEX) à des dépenses d'exploitation (OPEX), sans règle comptable.
- Autres métiers concernés : direction administrative et financière (suivi de l'abonnement), délégué à la protection des données, office de tourisme ; valorisés dans la limite de l'item.
- Mention de la localisation des données et de la souveraineté, sans analyse juridique.

**Erreurs fréquentes**
- *« En SaaS, les données et la sécurité sont l'affaire de l'éditeur »* (ET-30 ; F03 § 7) — le client reste responsable de ses données et de ses accès.
- *Impacts réduits à la technique* (serveurs, réseau), sans les métiers (`JUR-G11` ; `JUR-T03`).
- *CAPEX et OPEX inversés* (ET-33).
- *Écritures, règles comptables détaillées, analyse des clauses du contrat ou calcul comparé du coût* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Mode SaaS et responsabilité partagée | application en service, responsabilité du client | F03 § 5.1 et § 5.2 ; ET-30 | notion de cours |
| Réversibilité et dépendance | reprise des données en fin de contrat | F03 § 5.3 ; F04 § 6 | notion de cours |
| RGPD | données des clients hébergées par un prestataire, en principe | `rgpd` | en vigueur [V] |
| CAPEX et OPEX | dépense d'investissement, dépense d'exploitation | ET-33 | notion de cours |

---

### 1.4 – Le projet de contrat d'infogérance du progiciel (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du projet de contrat, note de la directrice administrative et financière), 1.1 (progiciel de gestion intégré, effectif) et 1.8 (contrat de services numériques, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Responsabilité : plafond d'un mois de redevance, toutes causes confondues, hors de proportion avec le risque (incident de janvier 2028) ; principe de la clause : plafond proportionné au risque, et dommages les plus graves (manquement à la confidentialité, violation de données) hors du plafond | 0,5 |
| a-2 | Niveaux de service : 98 % par mois, mesurés par le prestataire, sans engagement aux dates de paie ni conséquence ; principe de la clause : SLA renforcé pendant la préparation de la paie, délai de rétablissement garanti, mesure contrôlable par le client, pénalités | 0,5 |
| a-3 | Confidentialité et données personnelles : sous-traitants libres et non tenus à la confidentialité, hébergement imprécis, rien sur les violations ; principe de la clause : contrat qui encadre le traitement des données de paie (sous-traitants autorisés et tenus à la confidentialité, hébergement localisé dans l'Union européenne, aide et information sans délai en cas de violation, sort des données) | 0,5 |

**Réponse attendue**

Un contrat d'infogérance confie durablement à un prestataire tout ou partie du système d'information avec des engagements de niveaux de service ; le client reste responsable de ce qu'il confie, et ses garanties tiennent aux clauses du contrat (F04 § 1 et § 7). Pour le progiciel qui produit la paie de près de 1 000 personnes l'hiver, le projet de BRUMANDE Informatique présente trois insuffisances.

| Domaine | Insuffisance (annexe 1.5) | Principe de la clause à obtenir |
|---|---|---|
| **Responsabilité** (0,5 pt) | article 9 : responsabilité limitée à un mois de redevance (15 000 €), « toutes causes confondues » ; en janvier 2028, le coût subi par ALTEVANE Montagne a déjà dépassé ce montant ; une fuite des données de paie coûterait bien davantage | un plafond proportionné au risque réel (par exemple fondé sur la redevance annuelle) ; les dommages les plus graves, comme un manquement à la confidentialité ou une violation de données imputable au prestataire, exclus du plafond ; une assurance du prestataire qui couvre ces risques |
| **Niveaux de service** (0,5 pt) | article 4 : disponibilité de 98 % par mois, soit environ 14 heures d'interruption admises, que le prestataire « s'efforce » d'atteindre et mesure lui-même ; aucun engagement aux dates de paie, aucune conséquence : en janvier 2028, 12 heures d'interruption ont retardé la paie de trois jours alors que le contrat était respecté (98,4 %) | une convention de niveaux de service (SLA) adaptée au calendrier : disponibilité renforcée et délai de rétablissement garanti pendant les trois jours ouvrés de préparation de la paie ; temps de réponse mesuré ; mesure contrôlable par ALTEVANE Montagne et rapport mensuel ; pénalités effectivement appliquées en cas de manquement |
| **Confidentialité et données personnelles** (0,5 pt) | article 11 : le prestataire confie librement ses prestations à des sous-traitants, que la clause de confidentialité ne couvre pas ; article 12 : données hébergées « dans l'Union européenne ou chez tout partenaire », sans localisation précise ; rien sur l'aide du prestataire en cas de violation des données (salaires, coordonnées bancaires, numéros de sécurité sociale) | le contrat encadre le traitement que le prestataire fait des données personnelles pour le compte d'ALTEVANE Montagne (RGPD, en principe) : recours à un sous-traitant seulement avec l'accord préalable d'ALTEVANE Montagne et confidentialité imposée à toute la chaîne ; hébergement localisé dans l'Union européenne et nommé ; information sans délai et aide en cas de violation, pour permettre la notification à l'autorité de contrôle dans les 72 heures ; restitution puis suppression des données en fin de contrat |

Ces trois clauses sont à obtenir avant la fin du contrat en cours, le 30 juin 2029 ; la directrice administrative et financière sait ainsi « quoi demander ».

**Réponses tolérées**
- Insuffisance de confidentialité et insuffisance relative aux données personnelles traitées séparément, si la réponse en retient trois au total et couvre les trois domaines demandés.
- Mention d'une clause d'audit, d'une clause de réversibilité ou d'ITIL pour la gestion des niveaux de service, en complément.
- Valeur cible de disponibilité proposée librement (par exemple 99,5 % ou plus pendant la paie), si elle est justifiée par l'incident de janvier 2028.

**Erreurs fréquentes**
- *SLA sans mesure contrôlable ni conséquence* ; SLA confondu avec un accord interne entre équipes (OLA) (ET-22 ; F04 § 7).
- *Externalisation présentée comme un transfert de responsabilité* (« c'est à BRUMANDE de gérer ») (F04 § 7 ; `JUR-A05`).
- *Clause RGPD oubliée*, ou données présentées comme appartenant au prestataire (F04 § 7).
- *Analyse juridique approfondie du contrat, qualification des parties au regard du RGPD, conduite de la négociation ou choix d'un autre prestataire* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Niveaux de service, pénalités | SLA mesurables, conséquences du non-respect | F04 § 3 ; ET-22 | notion de cours |
| Clauses critiques | responsabilité et plafond, confidentialité, sous-traitance, localisation | F04 § 4 | notion de cours |
| ITIL | gestion des services et des niveaux de service, en principe | `itil` ; F02 § 5 | en vigueur [V] |
| RGPD | contrat avec un prestataire qui traite des données ; violation notifiée dans les 72 heures, en principe | `rgpd` ; F15 § 5 et § 6 | en vigueur [V] |

---

### 1.5 – Le cahier des charges de l'application « quatre saisons » (1,5 point)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (compte rendu de l'atelier), 1.1 (stations, plan « ALTEVANE 2032 ») et 1.8 (cahier des charges).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Structure du cahier des charges présentée et appliquée au cas : contexte et objectifs, périmètre, acteurs, exigences fonctionnelles priorisées, exigences techniques, contraintes, critères de recette, livrables et modalités de réponse | 0,5 |
| a-2 | Deux exigences fonctionnelles tirées de l'annexe 1.6, formulées de façon vérifiable, chacune avec son critère de vérification | 0,5 |
| a-3 | Deux exigences techniques tirées de l'annexe 1.6, formulées de façon vérifiable, chacune avec son critère de vérification | 0,5 |

**Réponse attendue**

*La structure du cahier des charges* (0,5 pt)

Le **cahier des charges** exprime le besoin, ce que la solution doit faire (partie fonctionnelle), et les contraintes de son environnement (partie technique), sous forme d'exigences **priorisées** et **vérifiables** ; il est rédigé par la maîtrise d'ouvrage avec les utilisateurs et validé par le commanditaire (annexe 1.8 ; F05 § 3).

| Partie | Contenu pour l'application « quatre saisons » |
|---|---|
| **1. Contexte et objectifs** | plan « ALTEVANE 2032 » (objectifs 1 et 2) ; application de 2019 limitée au ski ; objectifs mesurables (part des ventes d'été en ligne, part des forfaits rechargés depuis l'application) |
| **2. Périmètre** | inclus : achat et rechargement des forfaits, réservation des activités d'été et des cours, information en temps réel, paiement ; exclus : billetterie elle-même, logiciels des écoles de ski |
| **3. Acteurs et utilisateurs** | clients skieurs et visiteurs d'été, dont étrangers et personnes handicapées ; services commercial, activités d'été, billetterie ; écoles de ski, office de tourisme ; DSI ; agence web |
| **4. Exigences fonctionnelles** | par processus (acheter, réserver, s'informer, payer, gérer son compte), priorisées (par exemple selon MoSCoW) |
| **5. Exigences techniques** | réseau mobile faible en altitude, pointe du samedi matin de février, accessibilité, langues, sécurité du paiement, interfaces avec la billetterie, le site et les logiciels des partenaires, hébergement et réversibilité, protection des données personnelles |
| **6. Contraintes** | mise en service en juin 2030 ; RGPD, en principe |
| **7. Critères de recette et livrables** | critère de vérification de chaque exigence ; documentation, formation, maintenance |
| **8. Modalités de réponse** | cadre de réponse des prestataires et critères d'évaluation (sans organiser ici le choix) |

*Deux exigences fonctionnelles* (0,5 pt)

| Exigence | Critère de vérification |
|---|---|
| **EF1 – Panier unique toutes saisons** : le client achète, en un seul paiement, un forfait ou une activité d'été avec un cours d'une école partenaire et une location ; l'achat est transmis à la billetterie et au partenaire concerné | en recette, une série de scénarios d'achat combinés (hiver et été) aboutit sans erreur : un seul paiement, forfait ou créneau enregistré dans la billetterie, réservation reçue par le partenaire |
| **EF2 – Ouverture des remontées et des pistes en temps réel** : l'application affiche l'état de chaque remontée et de chaque piste des deux stations, mis à jour dès qu'il change | lors de la recette, l'état affiché est mis à jour en moins de cinq minutes après chaque changement saisi par le service des pistes, sur une série de changements contrôlés |

*Deux exigences techniques* (0,5 pt)

| Exigence | Critère de vérification |
|---|---|
| **ET1 – Usage avec un réseau mobile faible** : le forfait acheté, les réservations et l'état des pistes au dernier chargement restent consultables sans connexion ; les écrans d'achat fonctionnent avec un faible débit | essais sur le terrain à Altevane 1800, au-dessus de 2 000 mètres, dans les zones de réseau faible : forfait et réservations affichés sans connexion ; achat d'un rechargement abouti dans un délai fixé au cahier des charges |
| **ET2 – Accessibilité aux personnes handicapées** : l'application est utilisable avec les fonctions d'accessibilité des téléphones (lecteur d'écran, agrandissement des caractères, contrastes) | audit d'accessibilité avant la mise en service et parcours d'achat réalisé de bout en bout, sans aide, par des testeurs malvoyants |

**Réponses tolérées**
- Autres exigences fonctionnelles : réservation d'un créneau d'été dans la limite des places ; rechargement d'un forfait existant ; affichage en quatre langues ; informations de l'office de tourisme.
- Autres exigences techniques : sécurité du paiement en ligne ; tenue de la pointe du samedi matin de février avec un temps de réponse fixé ; interfaces documentées avec la billetterie et les logiciels des écoles ; hébergement et réversibilité ; protection des données personnelles dès la conception.
- Priorisation des exigences selon une autre méthode que MoSCoW, si elle est justifiée.

**Erreurs fréquentes**
- *Exigence non vérifiable* (« l'application doit être rapide et agréable ») ou sans critère de vérification (F05 § 3).
- *Exigence fonctionnelle et exigence technique confondues* (l'accessibilité présentée comme une fonction de vente, le paiement présenté sans exigence de sécurité).
- *Choix de méthode, diagramme de Gantt, chiffrage du projet, organisation d'un appel d'offres ou détail technique des échanges avec la billetterie* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cahier des charges | structure, exigences fonctionnelles et techniques, critères de recette | F05 § 3 | notion de cours |
| Priorisation MoSCoW | exigences priorisées | F05 § 2.2 | notion de cours |
| Acteurs du projet | maîtrise d'ouvrage, utilisateurs, commanditaire | F05 § 1 | notion de cours |

---

### 1.6 – La gouvernance du wiki technique (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (note du chef des pistes, extrait de l'outil), 1.1 (saisonniers, automaticiens) et 1.8 (gouvernance d'un dispositif de connaissances).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance d'un dispositif de connaissances définie (rôles, règles, indicateurs ; démarche systémique, non un outil) et diagnostic du wiki tiré de l'annexe 1.7 (aucun responsable, 60 % des pages jamais modifiées, saisonniers exclus, savoirs oraux) | 0,5 |
| a-2 | Rôles et responsabilités : propriétaire, responsable de l'animation, référents qui valident par rubrique, contributeurs, DSI (0,5 si les quatre fonctions de la question sont attribuées à des acteurs du cas) | 0,5 |
| a-3 | Règles de mise à jour : un propriétaire et une date de validation par page, circuit de validation des procédures critiques, revue avant chaque saison, retrait des pages et des fiches imprimées périmées, accès des saisonniers | 0,5 |
| a-4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats (0,5 pour deux indicateurs complets ; 0 si un seul) | 0,5 |

**Réponse attendue**

*La gouvernance d'un dispositif de connaissances et le diagnostic du wiki* (0,5 pt)

**Gouverner** un dispositif de gestion des connaissances, c'est fixer qui en répond, qui produit, qui valide et qui anime, selon quelles règles de publication et de mise à jour, et le piloter par des indicateurs ; c'est une démarche **systémique** (outils, processus, culture), et non le seul choix d'un outil (annexe 1.8 ; F06 § 2.2 ; ET-21).

Le wiki d'ALTEVANE Montagne en est dépourvu : créé en 2025 par un automaticien parti depuis, il n'a **ni responsable ni validation** ; **240 des 400 pages (60 %)** n'ont jamais été modifiées, alors que le matériel a changé (fiche de damage fausse depuis 2026, à l'origine d'un mauvais réglage en janvier 2028) ; 15 comptes sur 120 ont contribué en 2027-2028 ; les **saisonniers**, qui font une grande part du travail des pistes l'hiver, n'y ont pas accès et suivent des procédures imprimées dont personne ne sait si elles sont à jour ; les savoirs des anciens restent **tacites** et trois d'entre eux partent d'ici 2031. Les rubriques les plus sensibles (évacuation d'un télésiège, déclenchement préventif des avalanches) n'ont pas été modifiées depuis décembre 2026 et février 2027.

*Rôles et responsabilités* (0,5 pt)

| Rôle | Titulaire proposé | Responsabilités |
|---|---|---|
| **Propriétaire** (sponsor) | M. Thierry CASTELVOIX, directeur de l'exploitation | répond du dispositif devant le comité de direction ; fixe les priorités (procédures critiques d'abord) ; arbitre les moyens et le temps des contributeurs |
| **Responsable de l'animation** | un responsable désigné à l'exploitation, par exemple M. Gilles TERMAVOZ, chef des pistes d'Altevane 1800 | anime le dispositif, organise la revue avant chaque saison, suit les indicateurs, accueille les contributions des saisonniers, relance les référents |
| **Référents qui valident** | un référent par rubrique : chef des pistes de chaque station (damage), responsable du déclenchement préventif des avalanches, responsable de l'exploitation des remontées (évacuation), chef nivoculteur (enneigeurs) | sont propriétaires des pages de leur rubrique ; valident toute création ou modification avant publication ; revoient leurs pages chaque année et après tout changement de matériel ou de procédure |
| **Contributeurs** | pisteurs, conducteurs d'engins de damage, nivoculteurs, automaticiens, et les anciens, avec l'aide du responsable pour mettre leurs savoirs par écrit | proposent des pages et des corrections ; les saisonniers signalent une procédure fausse ou incomplète |
| **DSI** | votre direction | met à disposition et maintient l'outil, ouvre des accès aux saisonniers (consultation sur poste partagé ou téléphone), gère les droits (seuls les référents publient), sauvegarde, historique des versions |

*Règles de mise à jour* (0,5 pt)

- **Une page, un propriétaire, une date de validation** affichée sur la page et sur toute version imprimée ; une page sans référent n'est pas publiée.
- **Circuit de validation** : une modification proposée n'est visible qu'après validation par le référent ; les procédures de sécurité (évacuation, avalanches) sont validées en plus par le responsable de l'exploitation des remontées ou des pistes concerné.
- **Revue avant chaque saison** : en octobre et en novembre, chaque référent revoit toutes les pages de sa rubrique ; les pages non revues sont marquées « à vérifier », puis retirées si elles ne sont pas validées avant l'ouverture.
- **Mise à jour à chaque changement** de matériel ou de procédure, avant la remise en service.
- **Fiches imprimées tirées du wiki**, datées, retirées et remplacées à chaque revue : plus aucune fiche « orpheline » dans les cabanes.
- **Externalisation des savoirs des anciens** : chaque hiver, des procédures rédigées avec les plus expérimentés avant leur départ (conversion du tacite vers l'explicite, au sens du modèle SECI).

*Deux indicateurs de pilotage* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des procédures critiques validées pour la saison** | procédures critiques (damage, avalanches, évacuation, enneigeurs) validées par leur référent depuis le 1er septembre / procédures critiques publiées × 100 | wiki (date de dernière validation de chaque page, rubrique) | mensuelle de septembre à décembre, puis à chaque saison | procédures d'évacuation d'un télésiège et de déclenchement préventif des avalanches validées avant l'ouverture de la saison 2028-2029 ; 100 % avant l'ouverture de la saison 2029-2030 (aujourd'hui aucune page n'est validée) | processus |
| **Part des saisonniers des pistes et des remontées ayant consulté les procédures de leur secteur** | saisonniers des pistes et des remontées ayant consulté au moins une procédure de leur secteur dans leur premier mois / saisonniers des pistes et des remontées recrutés × 100 | journaux de consultation du wiki, agrégés par secteur, rapprochés de la liste des saisonniers recrutés | mensuelle, de décembre à avril | au moins 80 % pour la saison 2029-2030 (aujourd'hui 0 %, faute d'accès) | apprentissage |

Les journaux de consultation portent sur des salariés : leur exploitation est limitée au pilotage du dispositif et les données personnelles sont protégées (RGPD, en principe).

**Réponses tolérées**
- Propriétaire différent (directeur général, chef des pistes), si une seule personne en répond et si les fonctions de validation et d'animation sont distinguées.
- Autres indicateurs complets : part des pages jamais modifiées (60 % aujourd'hui, cible inférieure à 10 %) ; nombre de contributeurs actifs par saison ; délai moyen de validation d'une modification ; nombre de signalements de procédures fausses traités dans la semaine ; axe client accepté pour un indicateur de consultation.
- Mention de communautés de pratique, de binômes entre anciens et saisonniers ou du modèle SECI en appui, si la réponse reste centrée sur la gouvernance.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à l'outil* (« changer de wiki ») ou à la numérisation (ET-21 ; limite du programme).
- *Rôles sans responsabilités précises*, ou un seul « administrateur » qui fait tout (`JUR-T01`).
- *Indicateurs incomplets ou génériques* (« nombre de pages »), sans formule, source, fréquence, cible et axe (ET-18 ; `JUR-A02`).
- *Gestion des compétences des saisonniers, choix d'un outil, cartographie des savoirs ou réglementation des remontées et des pistes* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance des dispositifs de connaissances | rôles, règles, indicateurs | F06 § 2.2 ; ET-21 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi, 1995) | externalisation des savoirs tacites, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
| RGPD | données de consultation des salariés, en principe | `rgpd` | en vigueur [V] |
