# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 34

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Orienter, organiser et faire évoluer le système d'information | 13 | 1.1 à 1.6 | `exercices/ex100_orientations_organisation_billetterie_saas_infogerance_application_connaissances` |
| 2 – Modéliser, analyser et gouverner les données et piloter la performance du système d'information | 13 | 2.1 à 2.4 | `exercices/ex101_neige_culture_affluence_donnees_forfaits_tableau_bord` |
| 3 – Auditer, sécuriser et rendre durable le système d'information | 14 | 3.1 à 3.6 | `exercices/ex102_maintenance_jetons_risques_recettes_systemes_critiques_hebergement` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (13 points)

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

---

## DOSSIER 2 – MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données de la production de neige de culture | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 4 |
| 2.2 La prévision de l'affluence journalière | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4,5 |
| 2.3 La gouvernance des données des forfaits | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 2,5 |
| 2.4 La revue du tableau de bord du système d'information | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2 |
| **Dossier 2 – Modéliser, analyser et gouverner les données et piloter la performance du système d'information** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel, cardinalités, règles de passage, modèle relationnel ; analyses descriptive et prédictive ; outils décisionnels et entrepôt de données ; gouvernance des données, propriétaire et intendant, dimensions de la qualité, anonymisation et pseudonymisation, cycle de vie ; tableau de bord du SI, indicateur à cinq champs, amélioration continue) environ 3,5 points (la moitié des items 2.1-1, 2.1-2, 2.1-4, 2.2-1, 2.2-2, 2.3-1, 2.3-2 et 2.4-2, le tiers des items 2.2-6 et 2.4-3, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit 73 %. Durée conseillée : 13 points × 4,5 minutes = 58 minutes.

---

### 2.1 – Les données de la production de neige de culture (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle relationnel faits à la main à partir de sept règles de gestion écrites (six entités, cinq associations hiérarchiques dont une à cardinalité 0,1 qui donne une clé étrangère facultative, une association plusieurs à plusieurs porteuse de données), puis usage du modèle pour un besoin de pilotage de l'eau. Limites : aucune requête ; modèle physique seulement nommé ; ni station, ni niveau de difficulté, ni type d'enneigeur, ni statut en entités ; aucun détail technique des échanges avec le logiciel de supervision ; aucun droit de l'eau ni de l'environnement ; la mesure de la hauteur de neige par les engins de damage n'est pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (5 retenues pour 1,2 million de m³, 14 secteurs dont 2 sans enneigeur, 900 enneigeurs sur 70 pistes, 30 nivoculteurs, 75 nuits et 1,5 million de m³ en 2027-2028, logiciel de supervision qui ne garde que trente jours, tableur et feuilles ; besoin de Mme PRAVOZIN ; règles de gestion RG1 à RG7) ; annexe 1.1 (deux stations, 900 enneigeurs, logiciel de supervision fourni par l'intégrateur, objectif 4 d'« ALTEVANE 2032 » : réduire les consommations d'eau).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Six entités avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7, sans attribut répété ni calculé ; la nuit de production comme nuit d'un secteur (température du secteur) ; station, niveau, type et statut en attributs | 1 |
| 2 | Cinq associations hiérarchiques (alimenter, rattacher, installer, concerner, confier) avec leurs cardinalités lues dans les deux sens, dont alimenter (secteur 0,1, retenue 1,n) et les cardinalités minimales nulles | 1 |
| 3 | Association fonctionner (enneigeur 0,n, nuit de production 1,n) porteuse de l'heure de mise en route, de l'heure d'arrêt et du volume d'eau | 0,5 |
| 4 | Règles de passage énoncées ; modèle relationnel de sept tables : clés primaires, clés étrangères (#), #code_retenue facultative dans Secteur, table Fonctionnement à clé composée portant les trois attributs | 1 |
| 5 | Chemin du volume d'eau par retenue et par hiver (Fonctionnement → Nuit_production → Secteur → Retenue, filtré sur les dates de l'hiver) ; une règle de cohérence non garantie par le modèle, avec son contrôle | 0,5 |

**Réponse attendue**

**Le modèle conceptuel** (1 pt pour les entités, 1 pt pour les associations hiérarchiques, 0,5 pt pour l'association fonctionner) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Retenue** (<u>code_retenue</u>, nom_retenue, capacite_m3) (RG1) ;
- **Secteur** (<u>code_secteur</u>, nom_secteur, station) (RG2) ;
- **Piste** (<u>code_piste</u>, nom_piste, niveau, longueur_m) (RG3) ;
- **Enneigeur** (<u>num_enneigeur</u>, type_enneigeur, annee_mise_service) (RG4) ;
- **Nivoculteur** (<u>matricule</u>, nom, prenom, statut) (RG5) ;
- **Nuit de production** (<u>num_nuit</u>, date_nuit, temperature_relevee) (RG6).

Quatre choix font la qualité du modèle :
- la **nuit de production est celle d'un secteur** (RG6) : la température est relevée par la station météorologique du secteur, et le nivoculteur est désigné secteur par secteur ; une entité « nuit » commune aux deux stations ne pourrait porter ni la température de chaque secteur, ni le nivoculteur responsable de chacun ;
- le **fonctionnement est une association**, et non une entité : il n'existe que pour un couple (enneigeur, nuit de production), qui l'identifie ; ses trois données dépendent de ce couple et de lui seul (RG7) ;
- la **retenue est reliée au secteur**, et non à la piste ou à l'enneigeur : c'est la règle RG2 ; l'eau consommée par une retenue se déduit alors de ses secteurs ;
- **aucune donnée calculée n'est stockée** : la durée de fonctionnement se déduit des heures de mise en route et d'arrêt, les volumes par nuit, par piste, par secteur ou par retenue se déduisent des volumes enregistrés pour chaque enneigeur (consigne de l'annexe 2.1).

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| alimenter | Secteur **0,1** — Retenue **1,n** | un secteur équipé est alimenté par une seule retenue, un secteur sans enneigeur par aucune ; une retenue alimente au moins un secteur, le plus souvent plusieurs (RG1, RG2) |
| rattacher | Piste **1,1** — Secteur **1,n** | une piste est rattachée à un seul secteur ; un secteur compte au moins une piste (RG3) |
| installer | Enneigeur **1,1** — Piste **0,n** | un enneigeur est installé sur une seule piste ; une piste peut n'en compter aucun (RG4) |
| concerner | Nuit de production **1,1** — Secteur **0,n** | une nuit de production concerne un seul secteur ; un secteur peut n'en avoir connu aucune, ou en connaître une par nuit enneigée (RG6) |
| confier | Nuit de production **1,1** — Nivoculteur **0,n** | une nuit de production est confiée à un seul nivoculteur ; un nivoculteur peut en avoir plusieurs, même deux la même nuit, ou aucune s'il vient d'être recruté (RG6) |
| fonctionner (heure_mise_en_route, heure_arret, volume_eau_m3) | Enneigeur **0,n** — Nuit de production **1,n** | un enneigeur fonctionne au cours de plusieurs nuits de production, ou d'aucune s'il est neuf ou en panne ; au cours d'une nuit de production, au moins un enneigeur fonctionne (RG7) |

**Le modèle relationnel** (1 pt) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1, l'identifiant de l'entité de l'autre côté migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est obligatoire si la cardinalité est 1,1, facultative (valeur nulle admise) si elle est 0,1 : c'est le cas de #code_retenue dans Secteur, vide pour les deux secteurs de haute altitude ;
3. pour une association dont les deux pattes ont une cardinalité maximale n, une table est créée ; sa clé primaire est composée des identifiants des deux entités, qui sont aussi des clés étrangères, et elle porte les attributs de l'association : c'est la table Fonctionnement, dont la clé interdit d'enregistrer deux fois le même enneigeur pour la même nuit (RG7).

- Retenue (<u>code_retenue</u>, nom_retenue, capacite_m3)
- Secteur (<u>code_secteur</u>, nom_secteur, station, #code_retenue)
- Piste (<u>code_piste</u>, nom_piste, niveau, longueur_m, #code_secteur)
- Enneigeur (<u>num_enneigeur</u>, type_enneigeur, annee_mise_service, #code_piste)
- Nivoculteur (<u>matricule</u>, nom, prenom, statut)
- Nuit_production (<u>num_nuit</u>, date_nuit, temperature_relevee, #code_secteur, #matricule)
- Fonctionnement (<u>#num_enneigeur, #num_nuit</u>, heure_mise_en_route, heure_arret, volume_eau_m3)

Le modèle physique (types des colonnes, index sur les clés étrangères de Fonctionnement, qui comptera plusieurs milliers de lignes par hiver) se déduirait du modèle relationnel ; il n'est pas demandé.

**Le chemin du volume d'eau par retenue** (0,5 pt avec la règle de cohérence) : on part des volumes de la table **Fonctionnement** ; chaque ligne mène, par #num_nuit, à la **nuit de production** (sa date permet de ne garder que les nuits de l'hiver, du début de la production à sa fin), puis, par #code_secteur, au **secteur**, puis, par #code_retenue, à la **retenue** ; on additionne les volumes par retenue. Le même chemin donne l'eau consommée par secteur et par nuit ; l'eau reçue par une piste passe, elle, par l'enneigeur (Fonctionnement → Enneigeur → Piste). Rapportés à la capacité de la retenue (Retenue, capacite_m3), ces volumes montrent quelle retenue est la plus sollicitée, question que personne ne sait trancher aujourd'hui.

**Une règle de cohérence** que le modèle ne garantit pas à lui seul, parmi :
- l'**enneigeur d'un fonctionnement doit être installé sur une piste du secteur de la nuit de production** : le modèle offre deux chemins vers le secteur (par la nuit, par l'enneigeur et sa piste) que rien n'oblige à concorder ; sinon, l'eau d'un enneigeur serait imputée à une autre retenue ;
- **une seule nuit de production par secteur et par date** : la clé num_nuit n'empêche pas d'ouvrir deux fois la même nuit pour le même secteur ; il faut une contrainte d'unicité sur le couple (date_nuit, #code_secteur) ;
- un **secteur qui a des nuits de production doit être alimenté par une retenue** : la clé étrangère facultative ne l'impose pas ;
- les **cardinalités minimales 1** (une retenue alimente au moins un secteur, une nuit de production compte au moins un fonctionnement) ;
- l'**heure d'arrêt est postérieure à l'heure de mise en route**, en tenant compte du passage de minuit (une nuit commencée à 20 h 30 s'achève le lendemain).

Ces règles se contrôlent à l'enregistrement, lors de l'alimentation quotidienne par le logiciel de supervision, ou par un contrôle de cohérence chaque matin.

**Réponses tolérées**
- Entité « Nuit » commune (date, température) et association ternaire Nuit – Secteur – Nivoculteur porteuse de la règle « un seul nivoculteur par secteur et par nuit », si le candidat signale que la clé de la table issue de cette ternaire se réduit au couple (date, secteur), et s'il place la température dans la nuit en posant l'hypothèse d'une température unique pour le domaine ; la table Fonctionnement est alors identifiée par (#num_enneigeur, #date_nuit).
- Identifiant composé (date et secteur) pour la nuit de production, présenté comme une hypothèse.
- Association alimenter notée 1,1 du côté du secteur, si le candidat ignore les deux secteurs sans enneigeur en le disant (pénalité légère : la clé étrangère devient obligatoire, ce que contredit RG2).
- Station modélisée en entité, si le candidat le justifie par un besoin ; contraire à la consigne de l'annexe 2.1 (pénalité légère).
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle relationnel confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle relationnel non dérivé du modèle conceptuel.
- *Fonctionnement traité en entité sans lien avec le couple enneigeur – nuit*, ou *heures et volume placés dans l'enneigeur* — un enneigeur fonctionne plusieurs nuits : ses heures et son volume changent chaque nuit.
- *Volumes cumulés ou durées stockés* (volume par secteur dans la nuit, durée dans le fonctionnement) — contraire à la consigne ; risque d'incohérence avec les volumes enregistrés.
- *Retenue reliée à l'enneigeur ou à la piste* — contraire à RG2 ; l'information serait répétée sur chaque enneigeur.
- *Clé étrangère #code_retenue déclarée obligatoire* — elle empêcherait d'enregistrer les deux secteurs de haute altitude.
- *Table Fonctionnement oubliée* — l'association plusieurs à plusieurs ne se traduit pas par une clé étrangère.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée : le chemin se décrit.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle relationnel | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Clé étrangère facultative ; association porteuse de données | méthode | F07 § 3 et 4 | notion de cours |

---

### 2.2 – La prévision de l'affluence journalière (4,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », appliquée à la prévision de la fréquentation journalière de deux stations dont l'activité dépend du calendrier et de la météo ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », comparaison de trois options d'outil décisionnel décrites par catégorie. Limites : aucun calcul statistique, aucun développement d'apprentissage automatique, aucune manipulation d'outil, aucun nom de logiciel exigé ; aucun choix de prestataire à organiser ; l'attente aux remontées et les caméras de comptage ne sont pas en cause (dossier 3), ni les recettes.

**Annexes mobilisées** : annexe 2.2 (fréquentation de l'hiver 2027-2028 par type de journée : 130 jours, de 1 500 à 17 000 journées-skieur, 63 % de la fréquentation pendant les 56 jours de vacances, samedis de 3 000 à 15 000, neige fraîche qui double la fréquentation d'une journée de beau temps hors vacances ; deux samedis mal prévus ; décisions et leurs échéances ; prévision au jugé ; deux tableurs qui ne concordent pas ; six sources de données ; trois options d'outil) ; annexe 1.1 (1,1 million de journées-skieur, 45 % des forfaits vendus en ligne, 650 saisonniers, 50 remontées, logiciel de billetterie de 2014, DSI de 11 personnes, objectifs 1 et 4 d'« ALTEVANE 2032 »).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | a) Analyse descriptive (ce qui s'est passé : le tableau A) et analyse prédictive (ce qui va se passer, avec une marge) distinguées et appliquées au cas | 0,5 |
| 2 | a) Variable à prévoir (journées-skieur par jour et par station, horizon de deux à neuf jours) et quatre variables explicatives tirées de l'annexe | 0,5 |
| 3 | a) Données mobilisées avec leurs défauts (passages à transformer en journées-skieur, prévisions météorologiques non conservées, remplissage hebdomadaire) et étapes de la démarche (cadrage, collecte et préparation, analyse exploratoire, construction et test sur un hiver passé, mise en service, suivi de la précision) | 1 |
| 4 | a) Deux limites (passé moins représentatif avec le changement climatique, incertitude de la météo, ventes aux caisses inconnues à l'avance, corrélation et causalité, prévision qui ne remplace pas le jugement) | 0,5 |
| 5 | a) Trois décisions éclairées, chacune reliée à son échéance (planning des saisonniers le jeudi, remontées à ouvrir, secteurs à enneiger, commandes des restaurants le mercredi) | 0,5 |
| 6 | b) Comparaison des trois options selon quatre critères appliqués aux données de l'annexe (données couvertes, capacité de prévision, délai, coût, compétences, dépendance, autonomie des utilisateurs) ; recommandation argumentée, avec ses conditions | 1,5 |

**Réponse attendue**

*2.2 a) – Une démarche d'analyse prédictive de l'affluence*

**Descriptive et prédictive** (0,5 pt) : l'**analyse descriptive** dit ce qui s'est passé, à partir de données agrégées (totaux, moyennes, répartitions, évolutions) ; l'**analyse prédictive** estime ce qui va se passer, à partir des régularités observées dans l'historique et de données connues à l'avance, avec une marge d'erreur (F08 § 2). Entre les deux, l'**analyse exploratoire** cherche pourquoi (facteurs, anomalies). Le tableau A de l'annexe 2.2 est descriptif : il montre que la fréquentation dépend des vacances, du jour et du temps, mais il ne dit pas combien de skieurs viendront samedi prochain. Le directeur de l'exploitation a besoin d'une prévision : « savoir le jeudi, avec une marge, combien nous aurons de skieurs ».

**La variable à prévoir et quatre variables explicatives** (0,5 pt) :
- *variable à prévoir* : le nombre de **journées-skieur par jour et par station** (et non le nombre de forfaits vendus, qui ne dit pas combien de skieurs sont présents un jour donné), à un horizon de deux à neuf jours (du jeudi au samedi, et à la semaine suivante), mis à jour chaque jour ;
- *variables explicatives*, parmi : les **vacances scolaires** (et le nombre de zones en vacances), le **jour de la semaine** (samedi ou non), le **temps prévu** (beau ou mauvais), les **chutes de neige récentes** et la hauteur de neige, les **forfaits déjà vendus en ligne** pour la date (45 % des forfaits), le **taux de remplissage des hébergements** transmis par l'office de tourisme, et, en complément, la période de l'hiver ou les remontées et pistes ouvertes. L'annexe montre déjà leur poids : 63 % de la fréquentation en 56 jours de vacances ; un rapport de un à cinq entre samedis ; deux fois plus de skieurs après une chute de neige.

**Les données mobilisées et les étapes** (1 pt) :
- *Données* : l'historique des **passages aux bornes depuis 2014**, transformé en journées-skieur (un forfait passé au moins une fois dans la journée), plus fiable que le tableur saisi à la main ; les **ventes en ligne** (date d'achat, premier jour et durée du forfait), qui donnent, pour chaque date future, les forfaits déjà vendus ; la **météo** : les prévisions à cinq jours pour prévoir, et le temps observé par les pisteurs pour l'historique, puisque les prévisions passées n'ont pas été conservées (à conserver désormais) ; la **hauteur de neige** ; le **remplissage des hébergements**, disponible depuis 2020 seulement et chaque lundi ; le **calendrier des vacances**. Les données sont agrégées par jour et par station : aucune donnée nominative n'est nécessaire.
- *Étapes* :
  1. **cadrer** avec M. CASTELVOIX et le service commercial : les décisions à éclairer, l'horizon, la précision utile, la définition commune de la journée-skieur (les deux tableurs ne concordent pas) ;
  2. **collecter et préparer** les données : une ligne par jour et par station depuis 2014, avec les variables explicatives ; nettoyer (jours de fermeture, hivers atypiques à écarter ou à signaler) ;
  3. **explorer** : vérifier et mesurer le poids de chaque facteur, repérer les journées exceptionnelles ;
  4. **construire et tester** la prévision sur un hiver passé : prévoir l'hiver 2027-2028 avec les seules données antérieures, puis comparer aux journées réelles pour mesurer l'erreur (par exemple sur les samedis) ;
  5. **mettre en service** : prévision publiée le mercredi et le jeudi, avec une fourchette basse et haute, puis mise à jour chaque matin avec les nouvelles ventes et la nouvelle météo ;
  6. **suivre** la précision chaque semaine et revoir la méthode à chaque fin d'hiver.
  Les rôles : la DSI organise les données, un analyste de données construit et suit la prévision, l'exploitation et le service commercial valident et décident.

**Deux limites** (0,5 pt) parmi :
- le **passé est de moins en moins représentatif** : avec le changement climatique, l'enneigement de Combrelaz diminue (objectif 1 du plan) ; une prévision apprise sur les hivers 2014 à 2028 peut se tromper ;
- la **météo prévue est incertaine** au-delà de deux ou trois jours, alors que le planning des saisonniers est fixé le jeudi pour la semaine suivante ;
- les **forfaits vendus aux caisses** (plus de la moitié) ne sont connus que le jour même : la prévision repose sur les ventes en ligne et le remplissage des hébergements, qui ne disent rien des skieurs de la région venus pour la journée, à l'origine des grands samedis ;
- une **corrélation n'est pas une causalité** (F08 § 5) : un lien observé peut tenir à un facteur commun (les vacances amènent à la fois plus de skieurs et plus d'hébergements remplis) ;
- les **ruptures** (nouvelle offre, nouveaux tarifs, remontée fermée, événement) ne figurent pas dans l'historique ;
- la prévision donne une **fourchette, pas une certitude** : elle aide la décision humaine, elle ne la remplace pas (`JUR-D06`).

**Trois décisions éclairées** (0,5 pt), parmi :
- le **planning des saisonniers** aux caisses et aux remontées, fixé le jeudi : appeler davantage de saisonniers pour un grand samedi, moins pour un samedi de pluie ;
- les **remontées à ouvrir** et leurs horaires : ne pas ouvrir toutes les remontées pour 3 000 skieurs, ce qui économise de l'énergie (objectif 4) ;
- les **secteurs où produire de la neige** avant un week-end : enneiger d'abord les secteurs qui recevront le plus de skieurs, au lieu de produire partout, ce qui ménage l'eau ;
- les **commandes des restaurants d'altitude**, passées le mercredi : éviter les ruptures (trois restaurants sans repas à 13 h) et le gaspillage.

*2.2 b) – Le choix de l'outil décisionnel*

Un outil décisionnel n'est qu'une partie d'une démarche : collecte, préparation, stockage, restitution et décision (F08 § 1 ; `JUR-D02`). Les trois options se comparent selon quatre critères appliqués au cas (1 pt), par exemple :

| Critère | Option 1 : tableurs améliorés | Option 2 : module de l'éditeur de billetterie | Option 3 : entrepôt et visualisation en libre-service |
|---|---|---|---|
| Données couvertes | celles que l'on extrait ou saisit : risques d'erreur et de versions multiples, comme aujourd'hui | billetterie seulement : ni météo, ni neige, ni remplissage des hébergements, qui expliquent les écarts entre samedis | toutes les sources de l'annexe, historisées, et d'autres demain (production de neige, tableau de bord du SI) |
| Capacité de prévision | aucune : prévision faite à la main | comparaison avec l'hiver précédent : une simple description, pas une prévision | fonctions de prévision mises en œuvre par un analyste, croisant toutes les variables |
| Délai et coût | 1 mois, 10 k€ par an : prêt pour l'hiver 2028-2029 | 3 mois, 40 k€ | 9 mois, 90 k€ : prêt pour l'hiver 2029-2030 ; moins de 3 % des dépenses du SI |
| Compétences et organisation | à la portée de tous, mais dépend de chacun | paramétrage par l'éditeur : dépendance à GLACERNE Solutions et à son logiciel | un analyste de données à recruter ou à former ; entrepôt à administrer par une DSI de 11 personnes |
| Autonomie des utilisateurs et définitions communes | chacun garde ses chiffres | tableaux prédéfinis, peu adaptables | libre-service : chaque service construit ses tableaux sur des définitions communes, à condition de les gouverner |

**Recommandation** (0,5 pt) : l'**option 3**, conduite par étapes, est la seule qui permette une vraie prévision, car l'affluence dépend de données que la billetterie ne contient pas (météo, neige, hébergements) ; elle sert aussi d'autres besoins (suivi de l'eau de la question 2.1, tableau de bord du SI). Conditions : commencer par un périmètre réduit (passages, ventes en ligne, météo, vacances) ; fixer une définition commune de la journée-skieur entre l'exploitation et le service commercial ; désigner un propriétaire des données de fréquentation ; disposer d'un analyste de données ; former les utilisateurs. Pour l'hiver 2028-2029, l'**option 1** sert de transition : un tableur commun, alimenté par une extraction automatique des passages et des ventes, et une prévision faite le jeudi selon une méthode écrite, dont on mesure l'erreur. L'option 2 n'est pas retenue : elle décrit le passé de la seule billetterie et accroît la dépendance à l'éditeur.

**Réponses tolérées**
- Variable à prévoir exprimée en nombre de skieurs présents par station et par demi-journée, ou en passages par secteur, si elle est reliée aux décisions.
- Distinction entre analyses descriptive, exploratoire, prédictive et prescriptive (recommandation d'action), si la prédictive est bien distinguée.
- Option 2 recommandée pour l'hiver 2028-2029, si le candidat la justifie par la taille de la DSI et le délai, et indique qu'elle ne couvre ni la météo ni les hébergements.
- Option 3 recommandée sans étape de transition, si les conditions (analyste, définitions, gouvernance) sont posées.
- Exemples de logiciels cités par le programme (tableur avancé, outil de visualisation), s'ils ne tiennent pas lieu de démarche.

**Erreurs fréquentes**
- *Analyse prédictive confondue avec une simple description* (`ET-25`) — reprendre le tableau A ou comparer à l'hiver précédent n'est pas prévoir.
- *Méthode statistique développée ou calcul attendu* — exclus par l'énoncé ; la démarche se décrit.
- *Corrélation présentée comme causalité* (`ET-26`), *prévision présentée comme certaine* (`JUR-D06`).
- *Outil décisionnel recommandé sans démarche* (`ET-05`, `JUR-D02`) — sans données, définitions communes ni compétences, un outil ne prévoit rien.
- *Données nominatives des skieurs mobilisées* pour prévoir une affluence — inutile : des données agrégées par jour suffisent (minimisation).
- *Critères génériques* sans les chiffres de l'annexe (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive, prescriptive | définitions | F08 § 2 | notion de cours |
| Chaîne décisionnelle, entrepôt de données | collecte, préparation, stockage, restitution | F08 § 1 ; F07 § 6 | notion de cours |
| Outils décisionnels en principe | tableur avancé, outils de visualisation, critères de choix | F08 § 6 | notion de cours |
| Corrélation et causalité | prudence d'interprétation | F08 § 5 | notion de cours |

---

### 2.3 – La gouvernance des données des forfaits (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée aux données des skieurs, des forfaits et des passages, quel que soit leur hébergement. Limites : RGPD et guide d'anonymisation en principe d'après l'annexe 2.5, sans fondement des traitements, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucune analyse juridique de la cession de données ; aucune valorisation financière ni aucun traitement comptable ; aucune donnée de santé ni biométrique ; la billetterie en mode SaaS et la réversibilité ne sont pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.3 (note de M. SALVENTAZ : 180 000 skieurs identifiés, un forfait nominatif sur quatre pour un enfant, 9 000 photos contrôlées à l'œil et conservées depuis 2015, 15 millions de passages par hiver conservés depuis 2014, 15 % de comptes en double, 10 % d'adresses invalides, aucun responsable, une quarantaine de tableurs par courriel, registre incomplet, aucune durée de conservation ; trois demandes) ; annexe 2.5 (RGPD, anonymisation, ISO/IEC 25012, DAMA-DMBOK) ; annexe 1.1 (87 % du chiffre d'affaires en forfaits, 45 % des ventes en ligne, objectif 2 d'« ALTEVANE 2032 » : vendre directement avec les partenaires).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance des données définie (organisation des responsabilités, des règles et des décisions sur les données, au service de la stratégie) ; rôles appliqués au cas : propriétaire, intendant, délégué à la protection des données, DSI, instance de décision | 0,5 |
| 2 | Qualité : dimensions de la qualité appliquées (unicité : 15 % de doublons ; exactitude : 10 % d'adresses invalides), compte unique, contrôles à la saisie, indicateur suivi | 0,5 |
| 3 | Conformité et sécurité : registre complété, finalités et minimisation, prudence sur les données d'enfants et les passages ; accès limités, fin des extractions par courriel, données des passages pseudonymisées pour l'analyse | 0,5 |
| 4 | Valorisation, réponse à chacune des trois demandes : oui pour des statistiques agrégées et anonymisées (office de tourisme) ; non à la cession de la liste nominative (groupe de résidences), alternative possible ; offres ciblées sous conditions (service commercial) | 0,5 |
| 5 | Cycle de vie : durées de conservation par catégorie (comptes, photos, passages nominatifs, données agrégées), purge et archivage, depuis la collecte jusqu'à la suppression | 0,5 |

**Réponse attendue**

**La gouvernance des données et les rôles** (0,5 pt) : la gouvernance des données est l'organisation des **responsabilités, des règles et des décisions** qui font des données un actif maîtrisé au service de la stratégie : qui décide de leur définition, de leur qualité, de leurs usages, de leur protection et de leur durée de vie (F07 § 8 ; le DAMA-DMBOK la place au centre de ses onze domaines, annexe 2.5). Elle est stratégique ici : 87 % du chiffre d'affaires vient des forfaits et le plan veut vendre directement toute l'offre avec les partenaires (objectif 2). Or « personne n'est responsable de ces données ». Rôles à attribuer (illustratifs, F07 § 8.1) :
- un **propriétaire des données des clients et des forfaits** : le directeur commercial et marketing, qui fixe les définitions, les usages autorisés et la qualité attendue ; un propriétaire des **données des passages** : le directeur de l'exploitation ;
- un **intendant des données** (par exemple le responsable de la billetterie), qui tient le dictionnaire, les contrôles et les corrections au quotidien ;
- le **délégué à la protection des données**, qui conseille et contrôle la conformité et tient le registre avec les métiers (F15 § 1 et 2) ;
- la **DSI**, qui met en œuvre les accès, la sécurité, les purges et l'entrepôt ;
- une **instance de décision** : un comité des données réuni chaque trimestre (propriétaires, délégué, DSI), qui arbitre les demandes comme celles de l'annexe B.

**Les cinq enjeux** (une mesure appliquée par enjeu au moins) :
- **Qualité** (0,5 pt) : la qualité se mesure selon des caractéristiques comme l'exactitude, la complétude, la cohérence, l'actualité et l'unicité (ISO/IEC 25012, annexe 2.5). Ici, l'unicité fait défaut (15 % des comptes en double, parce qu'un skieur achète en ligne puis aux caisses) et l'exactitude aussi (10 % d'adresses invalides). Mesures : un **compte client unique** partagé par le site, l'application et les caisses (recherche du compte existant à la caisse), une **fusion des doublons** selon une règle de rapprochement, des **contrôles à la saisie** (adresse vérifiée par un message de confirmation), un indicateur suivi chaque mois (part des comptes en double, cible inférieure à 2 %), et la fin des corrections faites par chacun dans son tableur.
- **Conformité** (0,5 pt avec la sécurité) : les données des skieurs sont des données personnelles protégées par le RGPD (annexe 2.5). Mesures : **compléter le registre** (contrôle des passages, photos, extractions), fixer pour chaque traitement sa **finalité** et les seules données nécessaires (minimisation), associer le délégué à tout nouvel usage dès sa conception (F15 § 4) ; une **prudence particulière pour les forfaits d'enfants** (un sur quatre) et pour les **passages nominatifs**, qui retracent les déplacements d'une personne sur le domaine. La photo des forfaits saison, comparée à l'œil par un agent, ne sert qu'au contrôle du titulaire : elle n'a pas d'autre usage.
- **Sécurité** : des **accès limités** selon le besoin de chaque fonction, la **fin des extractions envoyées par courriel** (une quarantaine de tableurs avec des noms), remplacées par des accès contrôlés et journalisés, et des **données des passages pseudonymisées** (le numéro de forfait remplacé par un code) pour les analyses de fréquentation, qui n'ont pas besoin des noms.
- **Valorisation** (0,5 pt) : la valeur des données tient à leur usage, et leur monétisation s'apprécie de façon critique : les données personnelles ne sont pas une marchandise et la confiance des skieurs est un actif (F07 § 8.6). Réponses aux trois demandes :
  1. **Office de tourisme intercommunal** : **oui**, sous forme de **statistiques agrégées et anonymisées** (fréquentation par station, par jour et par grande zone de résidence, sans case de trop petit effectif qui permettrait de reconnaître un skieur) ; aucune donnée personnelle n'est transmise ; un partenaire du plan « ALTEVANE 2032 » (objectif 2) en tire une promotion mieux ciblée.
  2. **Groupe de résidences de tourisme** : **non** à la remise de la liste nominative, même rémunérée : les adresses ont été collectées pour vendre des forfaits, non pour être cédées à un tiers ; la cession heurterait la finalité de la collecte et la confiance des clients. Une alternative : ALTEVANE Montagne adresse elle-même une offre commune aux seuls clients qui ont accepté de recevoir des offres de partenaires, sans transmettre leurs données.
  3. **Service commercial (M. ROCHEBRAZ)** : **oui sous conditions** : offres envoyées aux seuls clients qui ont accepté de recevoir des offres ; segments simples et compréhensibles (fidèles, familles) plutôt que le suivi détaillé des remontées empruntées ; aucun ciblage fondé sur les passages des enfants ; finalité et données validées avec le délégué et inscrites au registre.
- **Cycle de vie** (0,5 pt) : les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4) ; le RGPD veut une conservation limitée (annexe 2.5). Mesures : fixer une **durée par catégorie**, avec le délégué et les propriétaires, par exemple : passages nominatifs conservés le temps de l'hiver et du traitement des réclamations, puis **anonymisés** ou agrégés par jour (la série depuis 2014 garde alors sa valeur pour la prévision, sans données personnelles) ; photos des forfaits saison supprimées à la fin de la validité du forfait ou au départ du client, et non conservées depuis 2015 ; comptes inactifs depuis plusieurs hivers supprimés après information ; **purges programmées** et tracées par la DSI.

**Réponses tolérées**
- Rôle de responsable des données de l'entreprise (*Chief Data Officer*) confié au directeur des systèmes d'information et du numérique ou à un cadre du comité de direction, présenté comme illustratif.
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Demande du service commercial refusée en l'état, si le candidat propose une version minimisée.
- Demande de l'office de tourisme satisfaite par un accès à un tableau de bord agrégé plutôt que par un envoi.

**Erreurs fréquentes**
- *Gouvernance réduite à la conformité au RGPD*, ou *à un outil* — elle couvre aussi la qualité, la valeur et la durée de vie, et elle repose sur des rôles.
- *Délégué à la protection des données présenté comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Pseudonymisation présentée comme anonymisation* — un numéro remplacé par un code reste une donnée personnelle (annexe 2.5).
- *Vente de la liste nominative acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions) — hors du champ de l'UE 5 et exclue par l'énoncé.
- *Photo présentée comme donnée biométrique* — elle est comparée à l'œil, sans reconnaissance automatique (annexe 2.3).
- *Mesures sans lien avec les chiffres de l'annexe* (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, exactitude, conservation limitée, sécurité, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.5 | en vigueur |
| Autorité de contrôle française, « L'anonymisation de données personnelles », 19/05/2020 | anonymisation et pseudonymisation | `cnil_anonymisation_2020` ; F07 § 8.6 ; annexe 2.5 | publié |
| ISO/IEC 25012 (2008), modèle de qualité des données | caractéristiques de la qualité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Cycle de vie des données ; valeur et monétisation critique | création, stockage, usage, archivage, suppression | F07 § 8.4 et 8.6 | notion de cours |

---

### 2.4 – La revue du tableau de bord du système d'information (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », appliquée à la critique d'un tableau de bord mensuel existant et à sa revue, avec deux indicateurs à cinq champs. Limites : aucune analyse d'écarts, aucun coût complet, aucun calcul exigeant une calculatrice ; pas de construction d'un tableau de bord complet ; l'audit des remontées et la sécurité des bornes ne sont pas en cause (dossier 3).

**Annexes mobilisées** : annexe 2.4 (24 indicateurs mensuels sans cible ni responsable, présentés de la même façon toute l'année, jamais revus ; diffusion par courriel, deux lecteurs sur neuf ; deux jours de production par mois ; disponibilité de 99,6 % sur douze mois, soit environ 35 heures d'arrêt, dont trois heures de vente en ligne un samedi de vacances ; 70 % du chiffre d'affaires de décembre à mars ; rien sur la vente en ligne, les 420 bornes et leurs 300 pannes, les samedis ; dépenses connues une fois par an ; demande du directeur général) ; annexe 2.5 (tableau de bord prospectif appliqué au SI) ; annexe 1.1 (45 % des forfaits vendus en ligne, 420 bornes, dépenses du SI d'environ 3,6 M€, objectifs 2 et 3 d'« ALTEVANE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois insuffisances tirées de l'annexe 2.4 (indicateurs de moyens et de volumes, sans cible ni responsable ; disponibilité annuelle qui masque les arrêts de la saison et des samedis ; aucun indicateur sur la vente en ligne, les bornes, les samedis ni les coûts ; diffusion sans examen, jamais revu) | 0,5 |
| 2 | Revue et amélioration continue définies (cycle planifier, faire, vérifier, agir) et trois améliorations appliquées : réduire et relier aux objectifs du plan, cibles et responsables, axes du tableau de bord prospectif appliqué au SI, saisonnalité, présentation en comité | 0,5 |
| 3 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats de l'annexe | 0,5 |
| 4 | Rythme de revue adapté à la saison : suivi hebdomadaire pendant l'hiver, revue mensuelle en comité de direction, bilan de fin de saison, revue complète avant l'hiver | 0,5 |

**Réponse attendue**

**Trois insuffisances** (0,5 pt) parmi :
1. **Un tableau de moyens et de volumes, sans cible ni responsable** : postes, stockage, processeurs, courriels, pages vues ; 24 indicateurs, aucun relié aux objectifs d'« ALTEVANE 2032 » ni aux skieurs ; sans cible, aucun chiffre ne dit si la situation est bonne ou mauvaise ; sans responsable, aucun n'appelle d'action.
2. **Une disponibilité qui masque l'essentiel** : 99,6 % sur douze mois, calculée sur l'année, paraît excellent, mais ces 35 heures d'arrêt pèsent très différemment selon le moment : trois heures de vente en ligne un samedi de vacances, six heures de billetterie aux caisses de Combrelaz à Noël, alors que 70 % du chiffre d'affaires se fait de décembre à mars ; la moyenne annuelle et la présentation identique toute l'année ignorent la saison.
3. **Les risques majeurs absents** : rien sur la vente en ligne (45 % des forfaits), sur les 420 bornes (300 pannes notées dans un cahier) ni sur les samedis ; les dépenses du SI ne sont connues qu'une fois par an.
4. **Un dispositif qui ne vit pas** : envoyé par courriel, ouvert par deux destinataires sur neuf, jamais examiné en comité ni revu depuis 2026, et qui coûte deux jours de travail par mois.

**La revue et trois améliorations** (0,5 pt) : un dispositif de pilotage s'améliore par une **boucle continue** : planifier (objectifs, indicateurs, cibles), faire (mesurer, diffuser), vérifier (examiner les résultats et l'utilité des indicateurs), agir (décider des actions, supprimer ou ajouter des indicateurs, revoir les cibles) ; la critique d'un reporting et le plan de revue suivent F09 § 4.3. Trois améliorations, parmi :
- **réduire et relier** : garder une douzaine d'indicateurs au plus, chacun relié à un objectif du plan (vendre en ligne, fiabilité, sobriété) et à une décision ; supprimer les volumes sans usage (courriels, processeurs), qui restent dans les outils de l'exploitation de la DSI ;
- **donner à chaque indicateur une cible, un seuil d'alerte et un responsable**, et un commentaire d'action quand le seuil est franchi ;
- **équilibrer les axes** selon le tableau de bord prospectif appliqué au SI (annexe 2.5) : contribution à l'entreprise (dépenses du SI suivies chaque trimestre et non une fois par an), orientation vers les utilisateurs et les skieurs (vente en ligne, bornes), excellence opérationnelle (incidents et délais de rétablissement), orientation vers le futur (avancement des projets du plan) ;
- **tenir compte de la saison** : mesurer la disponibilité sur les heures et les jours qui comptent (matinées de saison, samedis, vacances) plutôt que sur l'année ; un tableau d'hiver et un tableau d'intersaison ;
- **le présenter en comité** au lieu de l'envoyer : une page, quelques minutes en comité de direction, des décisions notées ; production automatisée, qui libère les deux jours mensuels.

**Deux indicateurs** (0,5 pt), chacun avec ses cinq champs :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| client (orientation vers les utilisateurs) | Disponibilité de la vente en ligne aux heures de pointe de la saison | minutes de disponibilité du site et de l'application de 7 h à 11 h pendant la saison / minutes de ces plages horaires × 100 | supervision du site et de l'application (agence web) ; journal des incidents de la DSI | hebdomadaire pendant la saison, présentée le lundi ; mensuelle hors saison | au moins 99,5 % chaque semaine de la saison 2028-2029 (environ 8 minutes d'arrêt) et aucun arrêt de plus de 15 minutes un samedi, à toute heure | trois heures d'arrêt un samedi de vacances ; 45 % des forfaits vendus en ligne |
| processus (excellence opérationnelle) | Taux de bornes en service à l'ouverture des remontées | bornes en état de fonctionner à l'ouverture / 420 bornes × 100, moyenne de la semaine et valeur du samedi | état des bornes dans le logiciel de billetterie et de contrôle d'accès ; cahier de l'exploitation, puis outil commun de suivi des incidents | quotidienne pendant la saison, consolidée chaque semaine | au moins 99 % chaque jour (quatre bornes hors service au plus), 100 % le samedi | 300 pannes l'hiver dernier, notées hors de tout tableau de bord |

**Le rythme de revue adapté à la saison** (0,5 pt) :
- **pendant l'hiver** (de décembre à avril) : un point **chaque lundi** sur le week-end écoulé (vente en ligne, bornes, incidents du samedi), avec l'exploitation et le service commercial, comme le demande M. SEVRANDIER ; une **revue mensuelle** en comité de direction ;
- **à la fin de l'hiver** (mai) : un **bilan de saison** : cibles atteintes ou non, indicateurs utiles ou inutiles, actions pour l'hiver suivant ;
- **avant l'hiver** (octobre) : la **revue complète** du tableau de bord (indicateurs, cibles, responsables) en comité de direction, pour qu'il soit prêt à l'ouverture ;
- **hors saison** : un suivi mensuel allégé, tourné vers les activités d'été de Combrelaz et l'avancement des projets.

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : nombre d'incidents majeurs un samedi ou un jour de vacances, délai moyen de rétablissement des bornes, part des paiements en ligne refusés, dépenses du SI suivies chaque trimestre par rapport au budget de l'exercice (sans analyse d'écarts).
- Axe « processus » pour la vente en ligne, ou axe « client » pour les bornes, si le choix est justifié.
- Rythme de revue différent (tous les quinze jours pendant l'hiver), s'il est relié à la saison et aux samedis.
- Cycle d'amélioration continue présenté sous un autre nom, s'il comporte la mesure, l'examen, la décision et la mise à jour des indicateurs.

**Erreurs fréquentes**
- *Indicateurs génériques ou techniques* (`ET-18`), *sans les cinq champs* (`JUR-A02`).
- *Disponibilité annuelle reprise comme une preuve de performance* — 99,6 % sur l'année cache les heures qui comptent.
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts budgétaires* — exclue par l'énoncé.
- *Insuffisances citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord prospectif appliqué aux SI (*IT Balanced Scorecard*), Van Grembergen, 2001 | quatre perspectives : contribution à l'entreprise, orientation vers les utilisateurs, excellence opérationnelle, orientation vers le futur | `van_grembergen_it_bsc` ; F09 § 4.1 ; F01 ; annexe 2.5 | publié (modèle théorique) |
| Tableau de bord du SI, indicateurs à cinq champs, revue et amélioration continue | structure, critique d'un reporting, plan de revue | F09 § 4.1 à 4.3 ; F08 § 3 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La note de synthèse de l'audit flash | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 Des forfaits saison en jetons ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques des installations connectées et du projet de caméras | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA | 2,5 |
| 3.4 Fiabiliser la chaîne des recettes des forfaits | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 1,5 |
| 3.5 La gouvernance et l'architecture de confiance des systèmes critiques | `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ; `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 3,5 |
| 3.6 Un système d'information responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (note de synthèse et rapport d'audit, jeton non fongible, dimensions d'un risque, fiabilisation, système critique, architecture de confiance et modèle Zero Trust, stratégie du SI responsable, loi REEN et RGESN) environ 2 points (la moitié des items 3.1-1, 3.2-1, 3.3-1, 3.4-1, 3.5 a-1, 3.5 b-1, 3.6 a-1 et 3.6 a-3) ; analyse des annexes et recommandations environ 12 points, soit environ 86 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – La note de synthèse de l'audit flash (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, responsable, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'audit, ni facteurs de succès, ni diagnostic en tableau ; aucune réglementation technique des remontées mécaniques ; aucun audit légal.

**Annexes mobilisées** : annexe 3.1 (mission, huit constats, appréciation de l'auditrice) et annexe 1.1 (deux stations et 50 remontées, logiciel de gestion de la maintenance, troisième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Note de synthèse définie (document court, hiérarchisé, adressé à un décideur, qui donne l'appréciation d'ensemble, les constats majeurs, leurs risques et les recommandations priorisées) et distinguée du rapport d'audit (exhaustif, détaillé, preuves et constats complets) ; note adressée au directeur général, objet, appréciation d'ensemble qui reconnaît les points forts (planification, fiches de visite), vingt lignes au plus | 0,5 |
| 2 | Constats majeurs choisis et regroupés, et non recopiés un à un (traçabilité : comptes partagés, contrôles quotidiens ressaisis en retard et carnets perdus, historique incomplet ; préventif en retard sans suivi ; stock hors logiciel ; logiciel sans correctif), chacun avec son risque (preuve impossible en cas d'accident ou de litige, défaut non détecté, arrêt d'une remontée en pleine saison, faille exploitable) | 0,5 |
| 3 | Recommandations précises et hiérarchisées (priorité 1 avant l'ouverture du 16 décembre 2028 : comptes nominatifs, contrôles quotidiens saisis le jour même, historique des trois télésièges reconstitué, état des retards revu chaque semaine ; priorité 2 : stock dans le logiciel, mise à jour du logiciel à l'intersaison) | 0,5 |
| 4 | Responsable et échéance pour chaque recommandation, cohérents avec le calendrier (comité du 4 décembre, ouverture le 16 décembre, intersaison 2029) ; responsabilité partagée entre l'exploitation et la DSI ; suite donnée (plan d'action, suivi) | 0,5 |

**Réponse attendue**

*Note de synthèse et rapport d'audit* (item 1). La **note de synthèse d'audit** est un document court, adressé au décideur qui a commandé l'audit, qui donne l'appréciation d'ensemble, les constats majeurs et leurs risques, et des recommandations hiérarchisées assorties d'un responsable et d'une échéance, pour lui permettre de décider. Le **rapport d'audit** est le document complet : il présente le périmètre, la méthode, tous les constats et leurs preuves, et sert de base au plan d'action (F10 § 1.2 et § 5).

La note regroupe les huit constats en trois ensembles, du plus grave au moins urgent, et ne s'attarde pas sur la méthode. Elle reconnaît les points forts (constats 1 et 2) : ils montrent que la faiblesse n'est pas la préparation de la maintenance, mais la **trace** de son exécution. Le critère de priorité est l'ouverture de la saison : ce qui peut se corriger en deux semaines est en priorité 1.

<!-- note -->
Au directeur général – Synthèse de l'audit flash de la maintenance des remontées
Appréciation : maintenance bien préparée (plan annuel complet de 6 000 opérations,
fiches de visite à jour), mais exécution mal tracée : ce qui a été fait, par qui et
quand ne se prouve pas toujours, à deux semaines de l'ouverture.
1. Priorité 1 – Traçabilité : 3 comptes pour 30 techniciens, mots de passe affichés ;
contrôles quotidiens sur papier, un tiers ressaisis après dix jours, 3 carnets perdus ;
inspections de 3 télésièges absentes. Risque : aucune preuve en cas d'accident ou de
litige, anomalie non suivie. Recommandations : comptes nominatifs, contrôles saisis le
jour même, historique reconstitué. Exploitation et DSI ; avant le 16 décembre 2028.
2. Priorité 1 – Préventif en retard : 20 % des opérations, la moitié de plus d'un mois,
sans suivi. Risque : défaut non détecté, arrêt en pleine saison. Recommandation : état
des retards revu chaque semaine, retards critiques arbitrés par le directeur de
l'exploitation. Responsable de la maintenance ; dès décembre 2028.
3. Priorité 2 – Stock hors logiciel (télésiège arrêté deux jours en janvier 2028) et
logiciel de 2021 sans correctif depuis janvier 2026. Risque : arrêts prolongés, faille
exploitable. Recommandations : stock et pièces dans le logiciel ; mise à jour pendant
l'intersaison 2029, sous un responsable désigné. Exploitation et DSI ; mai 2029.
Suite : plan d'action validé le 4 décembre, suivi chaque mois en comité de direction.
<!-- /note -->

Points d'appui de la correction :
- la priorité 1 se justifie par la **sécurité des personnes transportées** et par l'**imputabilité** : sans compte nominatif ni contrôle saisi à temps, ALTEVANE Montagne ne peut pas démontrer que les contrôles ont été faits (critère de traçabilité de la sécurité de l'information, F12 § 1) ;
- les comptes partagés et le logiciel sans correctif relèvent aussi de la DSI : la note doit faire apparaître que la responsabilité du logiciel n'est attribuée à personne (constat 8), ce qui explique les autres faiblesses ;
- la saisie le jour même suppose un moyen simple (tablette ou poste dans chaque gare de départ), sans projet lourd avant la saison.

**Réponses tolérées**
- Autre regroupement (par exemple : preuve et traçabilité ; disponibilité des installations ; obsolescence du logiciel), si chaque ensemble porte un risque, une recommandation, un responsable et une échéance.
- Stock des pièces classé en priorité 1, au vu de l'arrêt de janvier 2028 pendant les vacances, si la priorité est justifiée.
- Note présentée en paragraphes plutôt qu'en liste numérotée, si elle reste dans les vingt lignes et hiérarchisée.
- Recommandation de faire signer les contrôles quotidiens par le conducteur et un chef d'atelier en attendant la saisie électronique.

**Erreurs fréquentes**
- *Liste des huit constats recopiés sans hiérarchie* ni regroupement, ou note qui dépasse les vingt lignes (`JUR-T03`, `JUR-S07`).
- *Recommandations sans responsable ni échéance*, ou échéances incompatibles avec l'ouverture de la saison (`JUR-T01`).
- *Points forts oubliés* : une note d'audit équilibrée reconnaît ce qui fonctionne.
- *Démarche ou méthodologie d'audit décrite* à la place de la note (`JUR-T07`) ; *audit légal* ou réglementation technique des remontées invoqués (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Note de synthèse d'audit | appréciation, constats prioritaires, risque, recommandation, responsable, échéance, suite | F10 § 1.2 et § 5 | notion de cours |
| Traçabilité | imputabilité des actions, quatrième critère de la sécurité avec la confidentialité, l'intégrité et la disponibilité | F12 § 1 | notion de cours |

---

### 3.2 – Des forfaits saison en jetons ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, solution centralisée possible, intégration au SI existant, consommation d'énergie selon le mode de validation). Limites : ni offre de cryptoactifs ni règlement MiCA à développer, ni typologie des applications, ni fonctionnement d'un registre distribué ; aucun jeton à classer dans une catégorie juridique ; aucune règle fiscale ni des comptes ; aucun développement de chaîne de blocs.

**Annexes mobilisées** : annexe 3.2 (proposition de TRAZÉLIS, note du directeur commercial et marketing), annexe 3.7 (ISO 22739:2024, MiCA, RGPD) et annexe 1.1 (420 bornes à puce, logiciel de billetterie de 2014, quatrième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Jeton non fongible défini (jeton unique, non interchangeable, inscrit sur une chaîne de blocs, qui représente un droit ou un objet et peut être transféré ; vocabulaire normalisé par ISO 22739, qui n'est pas une norme d'exigences) ; valeur ajoutée appréciée au regard du besoin réel (revente encadrée et tracée de 9 000 forfaits saison, environ 150 forfaits détournés, image) et de la solution centralisée possible (bourse de revente dans le site et la billetterie existants) | 0,5 |
| 2 | Coûts (150 k€ puis 60 k€ par an pour environ 40 k€ de commissions annoncées ; frais de transaction des skieurs) et limites (photo du titulaire, bornes et billetterie à relier, portefeuille numérique, données personnelles sur une chaîne publique inaltérable, énergie selon le mode de validation non précisé et multiplication des jetons « souvenirs », dépendance envers une jeune pousse) ; conclusion motivée (projet à ne pas retenir en l'état, besoin traité autrement) | 0,5 |

**Réponse attendue**

*Le jeton non fongible et la valeur ajoutée* (item 1). Un **jeton non fongible** est un jeton numérique **unique**, qui ne peut pas être remplacé par un autre jeton équivalent, inscrit sur une chaîne de blocs : il représente un droit ou un objet (ici un forfait saison nominatif) et peut être transféré d'un détenteur à un autre, chaque transfert étant enregistré de façon pratiquement inaltérable (F11 § 1 et § 2.1). La norme ISO 22739:2024 en fixe le vocabulaire ; elle n'impose aucune exigence (annexe 3.7). La valeur ajoutée se juge au **besoin réel** (grille d'opportunité, F11 § 2.2) :
- le projet répond à un usage qui existe déjà hors de la société : environ 150 forfaits saison utilisés par d'autres que leur titulaire ; une revente encadrée, tracée et rémunérée (commission de 10 %) ferait entrer ce marché parallèle dans le circuit de la société ; il donne aussi une image innovante auprès des jeunes skieurs ;
- mais un seul acteur, ALTEVANE Montagne, émet et contrôle les forfaits, et c'est un tiers de confiance accepté par tous les skieurs : rien n'exige un registre partagé entre des acteurs qui ne se font pas confiance. Une **bourse de revente** proposée dans le site et l'application actuels, qui réaffecte le forfait au nouveau titulaire dans le logiciel de billetterie, atteindrait le même but sans chaîne de blocs.

*Coûts, limites et conclusion* (item 2).
- **Coûts** : 150 k€ de mise en place puis 60 k€ par an, pour environ 40 k€ de commissions annoncées par TRAZÉLIS elle-même : le projet ne couvre pas son abonnement, sans compter l'adaptation du logiciel de billetterie ; les frais de transaction, refacturés aux skieurs à chaque revente et à chaque jeton émis, renchérissent le service.
- **Intégration** : les 420 bornes ne lisent que des cartes à puce ; le jeton resterait rattaché à une carte et le logiciel de billetterie de 2014 devrait être relié à la chaîne de blocs, ce que son éditeur n'a jamais fait.
- **Contrôle du titulaire** : la photo, comparée à l'œil par les agents, devrait changer à chaque revente ; l'inscrire, ou inscrire le nom, sur une chaîne de blocs publique et inaltérable exposerait des données personnelles à tous, sans durée de conservation possible, contrairement au RGPD (annexe 3.7 ; F11 § 2.3) : seule une empreinte pourrait y figurer, la photo restant dans la billetterie.
- **Usages** : beaucoup de clients (familles, skieurs âgés) n'ouvriront pas de portefeuille numérique ; la perte du téléphone ou de la clé du portefeuille pose la question du service après-vente.
- **Énergie et sobriété** : la consommation dépend du mode de validation, non précisé ; une validation par preuve de travail serait très consommatrice, une preuve d'enjeu bien moins (F11 § 1). Surtout, un jeton « souvenir » chaque soir pour chaque skieur multiplie les transactions, les données et les notifications sans besoin réel, à rebours du quatrième objectif.
- **Dépendance** : une jeune pousse créée en 2026 porterait la place de marché et l'historique des forfaits.

**Conclusion** : la chaîne de blocs n'apporte ici ni confiance supplémentaire ni gain qui justifie ses coûts et ses risques : je recommande de **ne pas retenir le projet en l'état**. Le besoin réel, une revente encadrée des forfaits saison, peut être étudié dans le site et la billetterie existants ; les « souvenirs numériques » sont à abandonner au nom de la sobriété.

**Réponses tolérées**
- Conclusion favorable à un essai limité (quelques centaines de forfaits, sans jeton « souvenir », chaîne validée par preuve d'enjeu, aucune donnée personnelle inscrite), si les coûts et les limites sont discutés.
- Mention, en une phrase, de ce que le règlement MiCA ne régit pas les cryptoactifs uniques et non fongibles (annexe 3.7), sans classer le jeton.
- Analyse présentée en tableau (valeur ajoutée, coûts, limites, conclusion).

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme nécessaire sans examen d'une solution centralisée (`ET-08`).
- *Avantages sans limites* ou énergie oubliée alors que le directeur commercial la demande (`ET-19`).
- *Jeton classé dans une catégorie juridique*, analyse du règlement sur les cryptoactifs, règle fiscale ou des comptes — non attendus (`JUR-T07`).
- *ISO 22739 présentée comme une norme d'exigences* ou permettant une reconnaissance formelle.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Jetons non fongibles, grille d'opportunité, limites | unicité, transfert, tiers de confiance, solution centralisée, énergie, données personnelles sur un registre inaltérable | F11 § 1, § 2.1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| MiCA | cryptoactifs uniques et non fongibles hors de son champ, en principe | `mica` ; F11 § 3.2 | applicable depuis le 30/12/2024 |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques des installations connectées et du projet de caméras (2,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (identification, évaluation par probabilité et gravité, traitement : réduire, éviter, transférer, accepter). Limites : ni typologie seule, ni analyse d'impact, ni règlement sur la résilience du secteur financier, ni règlement sur la cyber-résilience des produits ; aucune reconnaissance des personnes ; aucun droit de la vidéoprotection ; aucun test technique de sécurité ; l'architecture du réseau relève de la question 3.5.

**Annexes mobilisées** : annexe 3.3 (note du chef d'équipe des automaticiens, projet de caméras, échelle d'évaluation), annexe 3.7 (RGPD, AI Act) et annexe 1.1 (900 enneigeurs, logiciel de supervision fourni par l'intégrateur, 130 écrans, troisième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Dimensions définies (réglementaire : manquement à une règle applicable ; éthique : atteinte aux personnes, à leur autonomie ou à leur confiance, au-delà de ce que la règle impose ; technologique : défaillance, obsolescence, intrusion ou dépendance d'un système) ; risque formulé comme un événement redouté, avec sa cause et sa conséquence ; échelle appliquée correctement (niveau = probabilité × gravité) ; les trois dimensions couvertes par les quatre risques | 0,5 |
| 2 | Premier risque identifié, dimension, évaluation justifiée par l'annexe et traitement organisationnel (par exemple l'accès permanent du constructeur : technologique, 3 × 4 = 12, critique) | 0,5 |
| 3 | Deuxième risque, même exigence (par exemple les postes de supervision sans correctif : technologique, 3 × 3 = 9, élevé) | 0,5 |
| 4 | Troisième risque, même exigence (par exemple les images conservées sans durée ni information : réglementaire, 4 × 3 = 12, critique) | 0,5 |
| 5 | Quatrième risque, même exigence (par exemple un temps d'attente faux affiché aux skieurs : éthique, 4 × 2 = 8, élevé ; ou la dépendance envers un seul intégrateur : technologique, 3 × 3 = 9) | 0,5 |

Les items 2 à 5 rémunèrent quatre risques, dans n'importe quel ordre, parmi les cinq ci-dessous ou d'autres tirés de l'annexe. Une évaluation différente d'un niveau est acceptée si elle est justifiée ; un risque sans traitement ou sans évaluation vaut au plus la moitié de l'item.

**Réponse attendue**

*Les trois dimensions* (item 1). Un risque lié au SI est un événement redouté, défini par sa cause, sa probabilité et sa gravité. Il est **réglementaire** quand il naît d'un manquement à une règle applicable (ici le RGPD) ; **éthique** quand il touche les personnes, leur autonomie ou leur confiance au-delà de ce que la règle impose (information loyale, surveillance ressentie, décision fondée sur une IA présentée comme infaillible) ; **technologique** quand il tient à la défaillance, à l'obsolescence, à l'intrusion ou à la dépendance d'un système. Un même risque peut avoir plusieurs dimensions : on retient la principale. L'échelle de l'annexe 3.3 multiplie la probabilité et la gravité.

| Risque (cause → événement → conséquence) | Dimension | Probabilité | Gravité | Niveau | Traitement organisationnel |
|---|---|---|---|---|---|
| **R1 – Accès permanent du constructeur** : accès ouvert jour et nuit aux automates de 20 remontées, identifiant unique inchangé depuis 2019, connu de tous les techniciens de CORVAZIN → modification non annoncée ou intrusion par un identifiant divulgué → arrêt ou fonctionnement anormal d'une remontée (item 2) | technologique | 3 : une modification non annoncée est probable, personne ne sait quand le constructeur se connecte | 4 : les automates commandent des installations qui transportent des personnes | **12, critique** | **réduire** : accès ouvert seulement à la demande, après accord de l'exploitation et information des automaticiens, pour une durée limitée ; compte rendu des modifications remis après chaque intervention ; engagement écrit de CORVAZIN dans son contrat (l'authentification des accès à distance relève de la question 3.5) |
| **R2 – Postes de supervision sans correctif** : système d'exploitation non corrigé depuis 2020, postes utilisés aussi pour la messagerie et les clés USB → infection par un logiciel malveillant → arrêt de la production de neige avant l'ouverture ou un week-end (item 3) | technologique | 3 : postes exposés chaque jour par la messagerie et les clés USB | 3 : arrêt d'un secteur, pistes non ouvertes un jour de pointe | **9, élevé** | **réduire** en attendant la version de 2030 : postes réservés à la supervision (ni messagerie ni clé USB), sauvegarde de leur configuration, procédure de production en mode manuel ; date de remplacement fixée avec FRIMAZEL ; le cloisonnement du réseau relève de la question 3.5 |
| **R3 – Dépendance envers un seul intégrateur** : paramétrage des 900 enneigeurs connu du seul technicien de FRIMAZEL, sans document → indisponibilité de ce technicien → production arrêtée (déjà trois nuits en novembre 2027) | technologique | 3 : l'événement s'est produit en novembre 2027 | 3 : pistes non enneigées un jour de pointe, surtout à Combrelaz | **9, élevé** | **réduire** : documentation du paramétrage remise à ALTEVANE Montagne, formation de deux automaticiens, délai d'intervention et suppléance du technicien inscrits au contrat ; **transférer** une partie du risque par ces engagements |
| **R4 – Images conservées sans durée ni information** : images des skieurs, où une personne peut être reconnue même si le logiciel ne la reconnaît pas, gardées « au cas où » chez le fournisseur, sans information des skieurs ni avis du délégué → manquement aux principes du RGPD (finalité, minimisation, durée limitée, information, protection dès la conception) → mise en cause par l'autorité de contrôle ou par les skieurs (item 4) | réglementaire | 4 : le projet, tel qu'il est conçu, ne respecte pas ces principes dès sa mise en service (3, soit 3 × 3 = 9, élevé, est accepté si l'événement retenu est la mise en cause de la société) | 3 : atteinte aux données personnelles et à la confiance | **12, critique** | **réduire, voire éviter** : ne conserver que les comptages, les images étant supprimées aussitôt après le comptage ou floutées ; si une conservation est justifiée, durée courte fixée ; information des skieurs aux départs et dans l'application ; avis du délégué à la protection des données avant le lancement ; inscription au registre ; contrat avec le fournisseur sur la localisation, la réutilisation interdite des images et leur suppression |
| **R5 – Temps d'attente faux affiché aux skieurs** : comptage par IA qui se trompe sous la neige et à contre-jour (cinq minutes affichées pour vingt minutes réelles) → skieurs envoyés vers des files pleines par une information présentée comme exacte → files mal réparties, défiance, sentiment d'être surveillé sans le savoir (item 5) | éthique | 4 : l'erreur se reproduira chaque jour de neige ou de contre-jour | 2 : gêne et réclamations, sans atteinte à la sécurité | **8, élevé** | **réduire** : afficher une estimation en fourchette, signalée comme produite automatiquement ; contrôle humain par les agents des remontées, qui peuvent corriger ou masquer l'affichage ; nouvel essai par mauvais temps avant la généralisation ; formation des agents (maîtrise de l'IA, annexe 3.7) ; information des skieurs sur le dispositif |

Le traitement de R1 et R4, critiques, est à engager avant l'ouverture de la saison ; R4 conditionne le lancement du projet de caméras. L'IA de comptage n'est **pas infaillible** : elle reste une aide à l'information, sous contrôle humain (F13 § 3 et § 4).

**Réponses tolérées**
- Autres risques tirés de l'annexe et justifiés : par exemple la réutilisation des images par le fournisseur pour entraîner son logiciel (réglementaire ou éthique) ; la saturation du réseau des stations par les flux vidéo (technologique) ; l'absence de maîtrise de l'IA par les agents (réglementaire, annexe 3.7).
- Dimension différente, si elle est argumentée (par exemple R4 présenté comme éthique, la surveillance des skieurs, avec sa dimension réglementaire mentionnée).
- Pour R1, comptes nominatifs et enregistrement des connexions cités en renvoi à la question 3.5, sans pénalité ni double rémunération.
- Traitements présentés selon les quatre options (réduire, éviter, transférer, accepter), si chacun est appliqué au risque.

**Erreurs fréquentes**
- *Typologie récitée sans application* ni évaluation, ou risques sans cause ni conséquence (`JUR-T01`, `JUR-T03`).
- *IA de comptage présentée comme fiable par principe* (`ET-19`).
- *Reconnaissance des personnes ou droit de la vidéoprotection développés* ; *analyse d'impact rédigée* ; *test technique de sécurité proposé* — non attendus (`JUR-T07`).
- *Traitement purement technique* (paramétrage, architecture détaillée) à la place d'un traitement organisationnel ; *catégorie de risque de l'AI Act déterminée* alors que l'annexe l'exclut.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques du SI, évaluation et traitement | événement redouté, probabilité, gravité, options de traitement ; dépendance envers un prestataire | F10 § 1.2 (étape 3) ; F12 § 0 (4.1.b), § 2 (ISO/IEC 27005) et § 5 | notion de cours |
| Risques de l'IA | erreurs, contrôle humain, dépendance, confidentialité | F13 § 3 et § 4 | notion de cours |
| RGPD | finalité, minimisation, durée limitée, information, protection dès la conception, registre, délégué | `rgpd` ; F15 § 1, § 2 et § 4 | applicable depuis le 25/05/2018 |
| AI Act | maîtrise de l'IA depuis le 02/02/2025, transparence depuis le 02/08/2026, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |

---

### 3.4 – Fiabiliser la chaîne des recettes des forfaits (1,5 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels » (contrôles applicatifs, intégrité des interfaces, séparation des tâches, piste d'audit). Limites : aucune écriture, aucune règle comptable, aucun audit légal ; ni comptes de tiers à analyser ; la billetterie actuelle est conservée.

**Annexes mobilisées** : annexe 3.4 (note de la directrice administrative et financière) et annexe 1.1 (chiffre d'affaires de 62 M€ dont 87 % de forfaits, 45 % vendus en ligne, logiciel de billetterie de 2014, progiciel de gestion intégré hébergé par une entreprise de services du numérique).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Fiabilisation définie (ensemble des contrôles qui garantissent que les données de gestion sont exhaustives, exactes, autorisées et traçables, de l'opération à sa restitution) ; mesure de contrôle applicatif justifiée par l'annexe (gratuité et annulation soumises à un motif, au nom du bénéficiaire et à une validation ; plafonds ; état quotidien des gratuités et des annulations) | 0,5 |
| 2 | Mesure sur l'interface : transfert automatisé des ventes de la billetterie vers le progiciel, sans retraitement dans un tableur, avec totaux de contrôle, rejets tracés et corrigés à la source ; rapprochement quotidien, par canal, des ventes et des encaissements (caisses, prestataire de paiement, revendeurs) pour expliquer l'écart de 150 k€ | 0,5 |
| 3 | Mesure de séparation des tâches (paramétrage des tarifs retiré aux chefs de caisse, confié à une personne qui n'encaisse pas et validé par une autre ; comptes nominatifs à la place du compte d'administration partagé) et mesure de piste d'audit (journal horodaté et nominatif des changements de tarif, des gratuités et des annulations ; conservation des fichiers d'export ; lien de chaque vente à son encaissement et à sa saisie dans le progiciel) | 0,5 |

**Réponse attendue**

*La fiabilisation* (item 1). Fiabiliser un SI comptable et de gestion, c'est mettre en place les contrôles qui garantissent que les données produites sont **exhaustives, exactes, autorisées et traçables**, depuis l'opération (la vente d'un forfait) jusqu'à sa restitution dans le progiciel de gestion intégré (F10 § 2 et § 3). Les recettes des forfaits pèsent environ 54 M€ et passent par trois canaux, trois tableurs et une saisie manuelle : chaque rupture de la chaîne est une occasion d'erreur ou de fraude.

| Nature | Mesure proposée | Constat de l'annexe 3.4 qui la justifie |
|---|---|---|
| **Contrôle applicatif** (item 1) | dans le logiciel de billetterie : tarif « gratuit » et annulation soumis à un motif choisi dans une liste, au nom du bénéficiaire et du demandeur, et à la validation du chef de caisse ; justificatif pour les enfants ; plafond quotidien d'annulations par caisse ; état quotidien des gratuités et des annulations, revu par le responsable de la billetterie | environ 30 000 forfaits gratuits par hiver sans justificatif ni nom ; tout caissier peut annuler une vente sans validation ni motif : une vente encaissée puis annulée disparaît des recettes |
| **Interface** (item 2) | transfert automatisé quotidien des ventes de la billetterie vers le progiciel, par tarif et par canal, sans retraitement dans un tableur ; totaux de contrôle (nombre et montant des ventes) comparés à chaque transfert ; rejets tracés et corrigés dans la billetterie, à la source ; **rapprochement quotidien** par canal des ventes et des encaissements (comptage des caisses, reversements du prestataire de paiement, factures et règlements des revendeurs) | export retravaillé dans un tableur, « corrections » faites hors du logiciel, saisie à la main, fichiers non conservés ; rapprochement mensuel seulement ; environ 150 k€ d'écart inexpliqué au 30 septembre 2028 |
| **Séparation des tâches** (item 3) | le paramétrage des tarifs et des promotions est retiré aux chefs de caisse et confié au service commercial ou à la billetterie, une autre personne validant chaque changement avant sa mise en vente ; un compte nominatif par personne, aux droits limités à sa fonction ; le compte d'administration commun est supprimé | les trois chefs de caisse paramètrent les tarifs **et** encaissent ; un compte d'administration partagé ; un forfait de six jours vendu au prix d'une journée sans qu'on sache qui avait modifié le tarif |
| **Piste d'audit** (item 3) | journal horodaté et nominatif des changements de tarif, des gratuités et des annulations, conservé et revu chaque mois ; conservation des exports et des états de rapprochement ; chaque vente rattachée à son encaissement et à sa ligne dans le progiciel, pour pouvoir remonter de l'écart à ses causes | fichiers retravaillés non conservés ; auteur des changements inconnu ; écart que « personne ne sait expliquer » |

Ces mesures, simples à mettre en œuvre avec le logiciel actuel, permettent de **réduire puis d'expliquer l'écart** et donnent à la directrice administrative et financière des chiffres vérifiables à présenter au conseil d'administration.

**Réponses tolérées**
- Rapprochement quotidien présenté comme une mesure de contrôle applicatif ou de piste d'audit, si chacune des quatre natures est couverte par une mesure.
- Revue périodique des droits d'accès à la billetterie au titre de la séparation des tâches.
- Contrôle des caisses par un tiers (comptage en présence du chef de caisse, écarts de caisse suivis par caissier) au titre des contrôles applicatifs ou de la séparation des tâches.

**Erreurs fréquentes**
- *Écritures ou règles comptables proposées* (`JUR-T07`) — non attendues ; *audit légal invoqué* (`ET-34`).
- *Mesures génériques sans lien avec les constats* (« sécuriser la billetterie ») (`JUR-T01`).
- *Changement de logiciel de billetterie proposé* alors que l'annexe le conserve.
- *Séparation des tâches réduite à un changement de mot de passe* : le cumul des fonctions incompatibles (paramétrer et encaisser) demeure.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôles applicatifs et des interfaces | contrôles à la saisie, au traitement, aux interfaces (totaux de contrôle, rejets tracés), en sortie | F10 § 2 | notion de cours |
| Séparation des tâches et habilitations | fonctions incompatibles, comptes nominatifs, moindre privilège | F10 § 3.1 | notion de cours |
| Piste d'audit | reconstitution du chemin d'une donnée de l'opération au progiciel ; faiblesses typiques (retraitements sous tableur, comptes partagés) | F10 § 3.2 | notion de cours |

---

### 3.5 – La gouvernance et l'architecture de confiance des systèmes critiques (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques » (direction, responsable de la sécurité du SI et son indépendance, délégué à la protection des données, utilisateurs, prestataires) ; `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre, authentification multifacteur, segmentation contre les mouvements latéraux, chiffrement). Limites : ni politique de sécurité complète, ni gestion détaillée des identités, ni plans de continuité, ni surveillance ; aucun paramétrage d'équipement ; aucun test technique de sécurité ; aucune démarche de certification ; aucun assujettissement à déterminer ; ni organisation générale de la DSI.

**Annexes mobilisées** : annexe 3.5 (chronologie, constats, compte rendu du comité de direction), annexe 3.3 (accès permanent de CORVAZIN, postes de supervision, dépendance envers FRIMAZEL, projet de caméras), annexe 3.7 (ISO/IEC 27001:2022, modèle Zero Trust, RGPD) et annexe 1.1 (DSI de 11 personnes, 9 automaticiens rattachés à l'exploitation, troisième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Système critique défini (système dont l'arrêt, l'altération ou la prise de contrôle porterait une atteinte grave à la sécurité des personnes, à la continuité de l'activité ou à la confiance) et identifié dans le cas (automates des remontées, supervision de la neige, billetterie et bornes) ; sécurité présentée comme une responsabilité de direction, partagée entre informatique de gestion et systèmes industriels, et non comme un sujet technique | 0,5 |
| a-2 | Direction générale (fixe la politique de sécurité commune, arbitre entre exploitation et DSI, donne les moyens, accepte les risques résiduels, rend compte au conseil d'administration chaque année) et directeur de l'exploitation (propriétaire des systèmes industriels, répond de la sécurité des installations et des personnes, autorise toute intervention sur un automate, fixe avec le responsable de la sécurité les exigences de disponibilité) | 0,5 |
| a-3 | DSI (réseau commun, comptes et accès, point d'accès à distance, sécurité de l'informatique de gestion, appui aux automaticiens) et responsable de la sécurité du SI : rattachement au directeur général, indépendant de la DSI et de l'exploitation, compétent pour les deux mondes ; analyse des risques, règles communes, contrôle des accès des prestataires, gestion des incidents, compte rendu au comité de direction | 0,5 |
| a-4 | Automaticiens (exploitent, tiennent l'inventaire des automates et des postes, appliquent les règles, demandent et accompagnent les interventions), constructeur et intégrateur (interventions planifiées, autorisées et tracées, comptes nominatifs, information préalable, engagements de sécurité dans les contrats) et délégué à la protection des données (avis sur les caméras et tout traitement de données personnelles, registre, moyens suffisants ; il n'est pas responsable de la sécurité des automates) ; instance ou procédure de coordination (comité de sécurité, autorisation des changements) | 0,5 |
| b-1 | Architecture de confiance définie et modèle Zero Trust présenté comme un cadre d'architecture, non comme un produit (aucune confiance implicite liée à la place dans le réseau ; chaque accès authentifié, autorisé selon le besoin, contrôlé) ; appliquée au réseau unique où tout poste de bureau joint un automate | 0,5 |
| b-2 | Segmentation : zones séparées (bureautique, caisses et bornes, supervision de la neige, automates des remontées), échanges limités aux seuls flux nécessaires, automates inaccessibles depuis la bureautique ; postes obsolètes isolés ; principe du moindre privilège | 0,5 |
| b-3 | Authentification des accès à distance (point d'entrée unique contrôlé par la DSI, accès ouvert à la demande et pour une durée limitée après accord de l'exploitation, comptes nominatifs, authentification multifacteur, connexions enregistrées) et chiffrement (connexions à distance chiffrées, échanges entre zones et sauvegardes des programmes des automates protégés) ; fin des comptes et mots de passe communs | 0,5 |

**Réponse attendue**

*3.5 a) – Les rôles et les responsabilités*

**Système critique** (a-1). Un **système critique** est un système dont l'arrêt, l'altération ou la prise de contrôle porterait une atteinte grave à la sécurité des personnes, à la continuité de l'activité ou à la confiance des clients. Chez ALTEVANE Montagne, ce sont d'abord les **automates des remontées** (ils commandent des installations qui transportent des personnes), puis la **supervision de la production de neige** (sans elle, des pistes n'ouvrent pas) et la **billetterie avec ses 420 bornes** (sans elle, on ne vend ni ne contrôle les forfaits). L'incident du 19 février 2028 montre que leur sécurité ne relève ni de la seule DSI ni de la seule exploitation : la mise à jour venait d'un prestataire, passait par le réseau commun et n'était connue de personne. La gouvernance de ces systèmes est une **responsabilité de direction** (F12 § 1 ; annexe 3.7 : ISO/IEC 27001:2022 exige l'engagement de la direction et des rôles définis).

| Acteur | Rôle et responsabilités proposés |
|---|---|
| **Direction générale et comité de direction** (a-2) | fixe une **politique de sécurité commune** à l'informatique de gestion et aux systèmes industriels ; désigne le responsable de la sécurité du SI et lui donne autorité et moyens ; arbitre entre l'exploitation et la DSI ; accepte formellement les risques résiduels ; présente chaque année la sécurité des systèmes industriels au conseil d'administration, comme décidé le 6 mars 2028 |
| **Directeur de l'exploitation, M. CASTELVOIX** (a-2) | **propriétaire** des systèmes industriels : il répond de la sécurité des installations et des personnes transportées (fait donné) ; il **autorise** toute intervention sur un automate ou un poste de supervision, en particulier les mises à jour, et décide de l'arrêt ou de la remise en service ; il fixe avec le responsable de la sécurité les exigences de disponibilité. Sa crainte qu'une « décision prise au siège » arrête un télésiège est levée : la DSI ne décide pas sur les automates, elle sécurise les accès |
| **DSI** (a-3) | administre le **réseau commun**, les comptes et le **point d'accès à distance** des prestataires ; sécurise l'informatique de gestion (billetterie, caisses, bornes, progiciel) ; apporte son appui aux automaticiens (comptes, sauvegardes, remplacement des postes) ; applique les règles fixées par la politique de sécurité ; ne modifie jamais un automate |
| **Responsable de la sécurité du SI, à désigner** (a-3) | **rattaché au directeur général**, et non à la DSI ni à l'exploitation, pour pouvoir arbitrer et contrôler les deux sans conflit d'intérêts ; compétent pour l'informatique de gestion et les systèmes industriels ; il conduit l'analyse des risques, rédige les règles communes, tient l'inventaire des systèmes critiques et de leurs accès, contrôle les accès des prestataires, organise la gestion des incidents et le retour d'expérience, et rend compte au comité de direction ; il anime un **comité de sécurité** mensuel (exploitation, DSI, chef d'équipe des automaticiens, délégué à la protection des données) |
| **Automaticiens** (a-4) | exploitent et maintiennent les automates et les postes de supervision ; tiennent l'**inventaire** à jour ; appliquent les règles (comptes nominatifs, aucune clé USB, aucune messagerie sur les postes de supervision) ; demandent, préparent et accompagnent chaque intervention d'un prestataire ; signalent tout incident au responsable de la sécurité |
| **Constructeur et intégrateur, CORVAZIN et FRIMAZEL** (a-4) | n'interviennent que sur **demande ou autorisation préalable** de l'exploitation, dans un créneau convenu, avec un compte nominatif par technicien ; informent des mises à jour avant de les installer et remettent un compte rendu ; s'engagent par contrat sur la sécurité des accès, l'information en cas d'incident et la documentation des installations |
| **Délégué à la protection des données, M. SALVENTAZ** (a-4) | conseille et contrôle la conformité des traitements de données personnelles (caméras, billetterie, jetons) : avis avant le lancement du projet de caméras, inscription au registre ; il n'est pas responsable de la sécurité des automates. Son mi-temps doit lui laisser des moyens suffisants pour ces projets |

Un circuit d'**autorisation des changements** formalise ces rôles : toute intervention sur un système critique fait l'objet d'une demande, d'un accord de l'exploitation, d'une ouverture d'accès par la DSI et d'une trace conservée.

*3.5 b) – Les principes d'une architecture de confiance*

**Le principe** (b-1). Une **architecture de confiance** organise le SI pour que chaque accès à une ressource soit justifié, vérifié et tracé. Le **modèle Zero Trust** en est un cadre, et non un produit à acheter : aucune confiance n'est accordée par défaut du seul fait de la place dans le réseau ; chaque accès est authentifié, autorisé selon le besoin et contrôlé ; il complète la défense en profondeur (annexe 3.7 ; F12 § 3). ALTEVANE Montagne est à l'opposé : un **réseau unique** où, depuis n'importe quel poste de bureau, on joint l'automate d'un télésiège, des comptes communs et des accès à distance permanents. Un logiciel malveillant arrivé par la messagerie d'un poste de bureau pourrait atteindre les automates.

**Segmentation** (b-2). Découper le réseau en **zones** séparées selon leur criticité : bureautique ; caisses et bornes ; supervision de la neige ; automates des remontées, la plus protégée. Entre les zones, seuls les échanges nécessaires sont autorisés et contrôlés : aucun accès de la bureautique aux automates ; les postes de supervision obsolètes, isolés dans leur zone en attendant leur remplacement ; le Wi-Fi public reste séparé. Chaque utilisateur et chaque prestataire n'accèdent qu'à ce dont ils ont besoin (**moindre privilège**). La segmentation limite la propagation d'une attaque d'une zone à l'autre.

**Authentification des accès à distance et chiffrement** (b-3).
- Les accès à distance de CORVAZIN et de FRIMAZEL passent par un **point d'entrée unique**, géré par la DSI, ouvert **à la demande** et pour une durée limitée, après accord de l'exploitation ; chaque technicien dispose d'un **compte nominatif** protégé par une **authentification multifacteur** ; chaque connexion est **enregistrée**. Les comptes et mots de passe communs des automates et des postes de supervision sont remplacés par des comptes individuels.
- Les connexions à distance sont **chiffrées**, pour qu'un tiers ne puisse ni lire ni modifier ce qui transite ; les échanges entre zones qui le permettent et les sauvegardes des programmes des automates sont protégés de la même façon.

Ainsi, la mise à jour du 18 février 2028 n'aurait pu être installée qu'après accord de l'exploitation, par un technicien identifié, à un moment connu des automaticiens et de la DSI.

**Réponses tolérées**
- Responsable de la sécurité du SI rattaché au directeur général par un lien fonctionnel tout en étant placé auprès de la DSI, si son indépendance vis-à-vis de l'exploitation et de la DSI est discutée.
- Mention de la norme ISO/IEC 27001:2022 comme cadre possible de la politique de sécurité commune, en principe et sans démarche de certification.
- Présentation des rôles sous forme de matrice des responsabilités (qui décide, qui exécute, qui est consulté, qui est informé), si chaque acteur demandé y figure.
- Chiffrement présenté comme un principe général de protection des échanges et des données sensibles, sans détail technique.

**Erreurs fréquentes**
- *Responsable de la sécurité du SI rattaché à la DSI sans discussion* de son indépendance, ou présenté comme un technicien (`ET-15`).
- *Délégué à la protection des données chargé de la sécurité des automates* ou confondu avec le responsable de la sécurité (`ET-29`).
- *Zero Trust présenté comme un produit* (`ET-04`, `JUR-S03`) ; *norme, référentiel et solution confondus* (`JUR-S06`).
- *Authentification réduite à un mot de passe complexe* (`ET-28`) ; *paramétrage d'équipement ou test technique de sécurité détaillés* — non attendus (`JUR-T07`).
- *Organisation générale de la DSI ou rattachement des automaticiens rediscutés* au lieu des rôles de sécurité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Acteurs de la sécurité | direction, responsable de la sécurité du SI et son indépendance, délégué à la protection des données, prestataires | F12 § 1 ; F15 § 1 | notion de cours |
| ISO/IEC 27001:2022 | engagement de la direction, rôles et responsabilités, relations avec les fournisseurs, contrôle des accès, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Modèle Zero Trust | cadre d'architecture : aucune confiance implicite, accès authentifiés et contrôlés, moindre privilège, segmentation | `zero_trust_anssi` ; F12 § 3 | en vigueur (avis de 2021) |
| Authentification multifacteur, micro-segmentation | au moins deux facteurs de nature différente ; cloisonnement contre les mouvements latéraux | F12 § 3 | notion de cours |
| RGPD | délégué à la protection des données, registre, en principe | `rgpd` ; F15 § 1 et § 2 | applicable depuis le 25/05/2018 |

---

### 3.6 – Un système d'information responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (choix d'hébergement : énergie, localisation, mutualisation, dépendance ; trajectoire de transition). Limites : ni bonnes pratiques Green IT en liste, ni état de durabilité, ni gouvernance de la RSE, ni mesure d'impact ; aucun chiffre d'étude nationale ; aucun calcul d'empreinte ; aucune procédure de choix d'un prestataire.

**Annexes mobilisées** : annexe 3.6 (note de la responsable RSE et positions, inventaire, trois options d'hébergement), annexe 3.7 (loi REEN, RGESN) et annexe 1.1 (société publique locale détenue par des collectivités, 130 écrans, quatrième objectif d'« ALTEVANE 2032 », saisonnalité des deux stations).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Stratégie du SI responsable définie (orientations du SI qui intègrent la durabilité et la sobriété à la gouvernance, aux choix d'architecture, d'achat et d'usage, et non un ajout marginal ; sobriété distincte de la seule économie d'énergie) ; premier principe appliqué (sobriété : questionner le besoin, par exemple écrans allumés toute l'année, salle de secours jamais éprouvée mais toujours allumée, contenus vidéo en boucle) | 0,5 |
| a-2 | Deux autres principes appliqués (durabilité des équipements et cycle de vie : postes de caisse renouvelés tous les trois ans par lot complet, réemploi au lieu de la collecte ; mutualisation et hébergement efficace : un tiers de serveurs peu ou pas utilisés, petite salle mal refroidie) | 0,5 |
| a-3 | Exigences mobilisables en principe : loi REEN (sensibiliser, limiter le renouvellement des terminaux, écoconcevoir, centres de données moins énergivores) et RGESN (utilité, juste dimensionnement, contenus allégés, équipements anciens) appliquées aux écrans, aux caisses et aux services ; stratégie portée par le comité de direction et présentée aux élus | 0,5 |
| b-1 | Options 1 et 2 appréciées (rénovation : maîtrise complète mais petite salle moins efficace, travaux, salle de secours jamais éprouvée ; hébergeur mondial : efficacité et résilience, mais empreinte déplacée et peu transparente, données soumises aussi au droit d'un pays hors de l'Union, dépendance) | 0,5 |
| b-2 | Option 3 appréciée (centre récent et mutualisé, chaleur récupérée, consommations publiées, opérateur public proche, cohérent avec les attentes des élus ; mais capacité limitée et réservation jusqu'au printemps 2029, un seul site, pas de support la nuit, liaison avec les stations à renforcer) | 0,5 |
| b-3 | Recommandation motivée (par exemple l'option 3 avec ses conditions : réserver la place avant le printemps 2029, consolider et réduire les serveurs avant la migration, garder une solution de secours éprouvée, engagements de service et de support, liaison réseau renforcée) | 0,5 |
| b-4 | Transition de l'affichage dynamique : extinction programmée la nuit et pendant la fermeture des stations, nombre d'écrans réduit aux emplacements utiles, luminosité et contenus allégés, écrans de 2017 gardés et réparés plutôt que remplacés, contenus utiles aux skieurs ; tension avec la vitrine commerciale et les partenaires traitée | 0,5 |

**Réponse attendue**

*3.6 a) – Stratégie du SI responsable, principes et exigences*

**Définition** (a-1). Une **stratégie du système d'information responsable** intègre la durabilité et la sobriété à toutes les décisions du SI (gouvernance, architecture, achats, usages), au même titre que la sécurité ou le coût, au lieu d'en faire un ajout marginal. Elle vise à réduire l'empreinte environnementale du SI sur tout le cycle de vie des équipements et des services, dont la **fabrication**, qui pèse lourd pour les équipements, et ne se réduit pas à une économie d'énergie (F14 § 1 et § 3). Chez ALTEVANE Montagne, elle découle du quatrième objectif d'« ALTEVANE 2032 », qui vise explicitement les ressources numériques.

| Principe | Application au cas |
|---|---|
| **1. Sobriété : questionner le besoin avant d'équiper** (a-1) | 130 écrans allumés jour et nuit toute l'année, même quand les stations sont fermées, en luminosité maximale, avec des vidéos en boucle ; 8 serveurs de secours allumés en permanence pour une copie jamais éprouvée ; à appliquer aussi aux projets (les jetons « souvenirs » de la question 3.2 ne répondent à aucun besoin) |
| **2. Durabilité des équipements et cycle de vie** (a-2) | les 20 postes de caisse sont renouvelés tous les trois ans par lot complet, quel que soit leur état : passer à un renouvellement au cas par cas, viser cinq à six ans, réparer, et confier les postes retirés au réemploi ou au reconditionnement plutôt qu'à un collecteur de déchets ; même logique pour les écrans de 2017 |
| **3. Mutualiser et héberger efficacement** (a-2) | un tiers des 25 serveurs du siège est peu ou pas utilisé, dans une petite salle à la climatisation d'origine : consolider, retirer les serveurs inutiles, puis héberger dans un centre plus efficace (question b) |

**Exigences mobilisables en principe** (a-3) : la **loi REEN** porte la sensibilisation au numérique responsable, la limitation du renouvellement des terminaux (postes de caisse), l'écoconception des services numériques et des centres de données moins énergivores (hébergement) ; le **RGESN** fournit des critères d'écoconception applicables au site, à l'application et aux contenus des écrans : vérifier l'utilité, dimensionner au juste besoin, alléger les contenus, rester utilisable sur des équipements anciens (annexe 3.7 ; F14 § 2). Ces textes sont mobilisés comme cadre de référence, sans analyse juridique. La stratégie est portée par le comité de direction, intégrée au schéma d'évolution du SI et présentée chaque année aux élus, ce qui répond à la présidente qui refuse « un choix de façade ».

*3.6 b) – Hébergement et affichage dynamique*

**Les trois options** (b-1 et b-2) :

| Option | Atouts | Limites |
|---|---|---|
| **1. Rénover la salle du siège** (b-1) | maîtrise complète des données et des serveurs ; pas de dépendance nouvelle ; la consolidation par virtualisation réduit le nombre de machines | une petite salle reste refroidie moins efficacement qu'un grand centre ; nouveaux équipements à fabriquer (climatisation) ; compétences d'exploitation à garder à la DSI ; résilience qui repose sur une salle de secours jamais éprouvée depuis 2022 |
| **2. Hébergeur en nuage de dimension mondiale** (b-1) | centres très efficaces, mutualisés ; plusieurs sites avec bascule automatique : meilleure résilience ; plus de salle à entretenir | empreinte **déplacée et non supprimée**, mal connue (électricité « majoritairement renouvelable » sans détail, rien sur la fabrication des serveurs) ; données soumises aussi au droit d'un pays hors de l'Union : un hébergement dans l'Union ne suffit pas à garantir la souveraineté ; dépendance aux conditions et aux prix ; applications à adapter ; choix peu cohérent avec l'ancrage public et territorial de la société |
| **3. Centre public mutualisé du Département** (b-2) | centre récent et efficace, mutualisé entre collectivités ; **chaleur récupérée** pour chauffer une piscine ; **consommations publiées** chaque année, donc une empreinte connue ; opérateur public, à 50 km, dans le territoire : maîtrise et cohérence avec les attentes des élus actionnaires | capacité limitée, place réservée seulement jusqu'au printemps 2029 ; un seul site : il faut une solution de secours ; pas de support la nuit, alors que la billetterie doit être disponible tôt le matin, sept jours sur sept pendant la saison ; liaison réseau avec les stations à renforcer |

**Recommandation** (b-3) : je recommande l'**option 3**, sous conditions. Elle concilie l'efficacité d'un centre mutualisé, une empreinte transparente et réduite par la récupération de chaleur, et la maîtrise des données par un opérateur public du territoire. Ce n'est pas un choix de façade si :
- la place est **réservée avant le printemps 2029** et la migration faite à l'automne 2029, en dehors de la saison ;
- les serveurs sont **consolidés et le tiers inutile retiré avant la migration**, pour n'héberger que le nécessaire ;
- une **solution de secours éprouvée** est prévue : la salle d'Altevane 1800, réduite au strict nécessaire et essayée chaque année, ou un second site ; la liaison réseau avec les stations est doublée ;
- un **engagement de service** précise la disponibilité, l'astreinte de nuit et du week-end pendant la saison, et la réversibilité.

L'option 2 reste envisageable pour un service ponctuel, si la souveraineté et la transparence de l'empreinte sont garanties ; l'option 1 n'est qu'une solution d'attente.

**La transition de l'affichage dynamique** (b-4), en trois temps :
1. **Dès cet hiver** : extinction programmée des 130 écrans la nuit et pendant la fermeture des stations (Altevane 1800 de fin avril à début décembre ; à Combrelaz, seuls les écrans utiles aux activités d'été restent allumés l'été) ; luminosité adaptée à l'éclairage ambiant ; contenus allégés (images fixes plutôt que vidéos en boucle), selon les critères du RGESN.
2. **À la prochaine saison** : réduire le nombre d'écrans aux emplacements où l'information sert vraiment les skieurs (départs des remontées, caisses), en s'appuyant sur l'application pour le reste ; les écrans retirés servent de pièces ou sont réemployés.
3. **Ensuite** : garder et réparer les écrans de 2017 tant qu'ils fonctionnent, sans renouvellement par lot ; tout achat futur intègre des critères de durabilité et de consommation.

La tension avec le directeur commercial et marketing se traite par les contenus : l'ouverture des pistes, la météo et les temps d'attente sont utiles et restent affichés aux heures d'ouverture ; les publicités des partenaires sont regroupées et diffusées seulement quand les stations sont ouvertes. L'image d'une station sobre répond aussi aux habitants et aux élus.

**Réponses tolérées**
- Option 1 recommandée à titre transitoire, puis option 3 lorsque la capacité du centre le permettra, si la rénovation reste limitée et la consolidation faite.
- Option 2 recommandée pour la résilience, si la dépendance, la souveraineté et la transparence de l'empreinte sont discutées et si la cohérence avec les attentes des élus est traitée.
- Autres principes justifiés : écoconception des services numériques (site, application, contenus des écrans), achats responsables, sensibilisation des salariés et des saisonniers.
- Transition de l'affichage en deux temps, si elle comporte extinction, réduction du parc et durée de vie.

**Erreurs fréquentes**
- *Sobriété réduite à l'extinction des écrans*, ou confondue avec la seule économie d'énergie (`ET-12`).
- *Empreinte réduite à l'électricité*, fabrication des équipements oubliée (`ET-38`).
- *Hébergement dans l'Union présenté comme souverain par nature* (`ET-37`) ; *empreinte supposée nulle* après le passage dans le nuage.
- *Stratégie réduite à une liste d'outils* ou durabilité traitée comme un ajout marginal (`JUR-T01`) ; *chiffre d'étude nationale ou calcul d'empreinte introduits* sans source dans l'énoncé — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT et sobriété | distinction, cycle de vie, fabrication des équipements, actions par domaine | F14 § 1 et § 3 | notion de cours |
| Loi REEN | sensibiliser, limiter le renouvellement des terminaux, écoconception, centres de données moins énergivores | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN | utilité, juste dimensionnement, contenus allégés, équipements anciens | `rgesn_2024` ; F14 § 2 | en vigueur (version 2, 17/05/2024) |
| Cloud et centres de données | mutualisation, empreinte déplacée, localisation, chaleur récupérée, transparence | F14 § 5 | notion de cours |
