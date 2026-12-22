# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 40

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner, organiser et faire évoluer le système d'information | 14 | 1.1 à 1.6 | `exercices/ex118_alignement_fonds_relations_metiers_cartographie_tma_embarque_savoir_faire` |
| 2 – Échanger, analyser et gouverner les données et piloter le système d'information | 12 | 2.1 à 2.5 | `exercices/ex119_echanges_clients_referentiel_conteneurs_tournees_outils_cycle_vie_tableau_bord` |
| 3 – Auditer, sécuriser et rendre responsable le système d'information | 14 | 3.1 à 3.5 | `exercices/ex120_audit_pesee_facturation_registre_matieres_vision_securite_tri_numerique_responsable` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Le plan de création de valeur au regard de l'alignement stratégique | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) | 3 |
| 1.2 Les relations entre la DSI, la présidence, le fonds et les directions métiers | `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 3 |
| 1.3 La cartographie du système d'information de la demande du client à la facture | `1.3.b` Cartographie applicative et fonctionnelle des SI | 2,5 |
| 1.4 La renégociation du contrat de maintenance applicative | `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques | 1,5 |
| 1.5 Les risques du projet NOMADE | `1.5.a` Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable ; `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) | 2 |
| 1.6 L'appropriation d'un dispositif de partage des savoir-faire du terrain | `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 2 |
| **Dossier 1 – Aligner, organiser et faire évoluer le système d'information** |  | **14** |

Répartition indicative : connaissances (modèle SAM et perspectives, enjeux relationnels et instances, vues fonctionnelle et applicative, démarche de gestion des risques, appropriation) environ 3,5 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, la part de définition de 1.5 a-1 et de 1.6 a-1) ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés ni du capital-investissement n'est attendu : le fonds, sa participation de 65 % et le comité de suivi sont des faits donnés par l'énoncé. Aucune valorisation, aucun calcul de rentabilité, aucun droit des contrats au-delà du principe, aucune réglementation des déchets, aucune règle de sécurité des machines, aucun droit du travail, aucune analyse stratégique générale du secteur, aucun chiffrage du projet, aucune méthode de projet, aucune procédure de choix d'un prestataire et aucune gestion des compétences ne sont demandés.

---

### 1.1 – Le plan de création de valeur au regard de l'alignement stratégique (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (leviers du plan de création de valeur, commentaires du directeur des systèmes d'information), 1.1 (plan « QUENTREVAL 2030 », système d'information) et 1.8 (alignement stratégique, modèle SAM).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement défini (mise en cohérence permanente de la stratégie du SI avec celle de l'organisation) ; modèle SAM présenté : deux axes (ajustement stratégique externe / interne, intégration fonctionnelle métier / technologies), quatre domaines et perspectives d'alignement, chacune décrite par son point de départ et son enchaînement (1 pt si les quatre perspectives sont expliquées ; 0,5 si les axes et domaines seulement) | 1 |
| a-2 | Perspective implicite du plan identifiée et justifiée par l'annexe 1.2 : exécution de la stratégie (la stratégie métier commande l'organisation, le SI suit et n'est vu que comme un coût) | 0,5 |
| a-3 | Deux désalignements entre la stratégie et le SI, chacun situé entre les domaines du modèle, comme le demande la question, et appuyé sur un fait de l'annexe 1.2 (1 pt pour deux désalignements situés et appuyés ; 0,5 pour un seul, ou pour deux désalignements sans les domaines du modèle) | 1 |
| a-4 | Perspective recommandée et justifiée par le cas : transformation technologique (une stratégie du SI explicite au service de la traçabilité et des matières recyclées), avec ses conditions | 0,5 |

**Réponse attendue**

*Le modèle SAM et ses perspectives* (1 pt)

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; il est dynamique, il peut aller dans les deux sens (la technologie peut aussi ouvrir une stratégie nouvelle) et il est organisationnel autant que technique (annexe 1.8 ; F01 § 1).

Le **modèle d'alignement stratégique** (SAM) de Henderson et Venkatraman (1993) le décrit selon **deux axes** : l'**ajustement stratégique**, entre le niveau externe (le positionnement de l'entreprise sur son marché) et le niveau interne (structures et processus) ; l'**intégration fonctionnelle**, entre le domaine métier et le domaine des technologies de l'information. Ces axes définissent **quatre domaines** : la stratégie de l'entreprise, la stratégie des technologies de l'information, l'infrastructure et les processus organisationnels, l'infrastructure et les processus du système d'information. Une **perspective d'alignement** est un chemin qui part d'un domaine moteur et en entraîne deux autres :
- **exécution de la stratégie** : la stratégie de l'entreprise fixe l'organisation, qui fixe à son tour l'infrastructure du SI ; le SI suit et la DSI est jugée sur ses coûts et son efficacité ;
- **transformation technologique** : la stratégie de l'entreprise conduit à définir une stratégie des technologies, qui oriente l'infrastructure du SI ; la DSI conçoit les capacités technologiques qui servent la stratégie ;
- **potentiel concurrentiel** : la stratégie des technologies ouvre des possibilités nouvelles, qui modifient la stratégie de l'entreprise puis l'organisation ; la technologie crée l'opportunité ;
- **niveau de service** : la stratégie des technologies oriente l'infrastructure du SI, qui sert l'organisation ; l'objectif est la qualité du service rendu aux utilisateurs.

*La perspective implicite du plan de création de valeur* (0,5 pt)

Le plan relève implicitement de l'**exécution de la stratégie**, dans sa version la plus étroite : les leviers sont fixés par le fonds et les directions métiers (matières recyclées, tournées, traçabilité premium), l'organisation suit, et le SI n'intervient qu'à la fin, comme un moyen supposé disponible (« le logiciel d'optimisation est déjà en place », « les données existent déjà dans les logiciels ») et comme un **poste de coût** à réduire (dépenses ramenées d'environ 7 M€ à 6 M€, « un poste de frais généraux »). Aucune stratégie des technologies n'est formulée : « personne ne s'est demandé ce qu'il devait rendre possible ».

*Deux désalignements* (1 pt)

| Désalignement | Domaines du modèle en cause | Faits de l'annexe 1.2 |
|---|---|---|
| **1. La stratégie promet une traçabilité que l'infrastructure du SI ne sait pas produire** | stratégie de l'entreprise (offre de traçabilité premium, objectif 3 du plan) / infrastructure et processus du SI | le rapport mensuel par site suppose de relier passages, pesées et tonnages triés par matière ; le logiciel métier de 2009 ne le fait pas et chaque évolution demande des mois ; offre lancée en janvier 2028 sans la DSI, qui l'apprend par un client |
| **2. Une stratégie des technologies réduite à une baisse de coûts, face à une stratégie de croissance par la valeur** | stratégie de l'entreprise (valorisation des matières, traçabilité facturée) / stratégie des technologies (absente, remplacée par un objectif de 1 M€ d'économies) | le SI n'apparaît que comme un coût ; projets décidés à partir des besoins des métiers sans examen des capacités du SI ; 70 % du temps de la DSI absorbé par la maintenance, peu de capacité pour les leviers du plan |
| Autre désalignement admis : **des capacités technologiques ignorées par la stratégie** | stratégie des technologies / stratégie de l'entreprise (potentiel non exploité) | capteurs sur 30 % des conteneurs, dont les mesures restent sur la plateforme du fabricant ; le plan n'en parle pas alors qu'ils serviraient les tournées (levier 2) et de nouveaux services |
| Autre désalignement admis : **un levier de vente sans support d'information** | stratégie de l'entreprise (matières recyclées, objectif 1) / infrastructure du SI | le plan ne dit rien du SI pour ce levier (part valorisée de 58 % en 2027 pour une cible de 70 %), alors que vendre des matières suppose de connaître les tonnages triés par matière, aujourd'hui notés dans des tableurs dans cinq centres sur six |

*La perspective recommandée* (0,5 pt)

**Recommandation : la transformation technologique.** La stratégie de QUENTREVAL est claire et partagée avec le fonds ; ce qui manque, c'est une **stratégie des technologies** qui en découle et dise ce que le SI doit rendre possible : relier, pour chaque client, le passage, la pesée et la matière triée (traçabilité premium, objectif 3), connaître les tonnages par matière (objectif 1), exploiter les mesures des capteurs dans les tournées (objectif 2). L'infrastructure du SI (logiciel métier, interfaces, données) se décide ensuite à partir de cette stratégie, et non plus au fil des demandes. Le coût du SI se juge alors au regard de ce qu'il rend possible, et non comme des frais généraux. Conditions : que la DSI participe à la définition des offres (question 1.2), que le comité de suivi examine la capacité du SI avant de lancer un levier, et que les économies demandées épargnent les capacités nécessaires au plan.

**Réponses tolérées**
- **Potentiel concurrentiel** recommandé, si la réponse l'appuie sur les capteurs de remplissage et sur la traçabilité comme sources d'offres nouvelles (collecte à la demande, services de données aux clients), et si elle reconnaît que le SI actuel ne permet pas encore cette perspective.
- Perspective implicite qualifiée d'exécution de la stratégie « sans stratégie des technologies » ou de logique de « DSI centre de coûts » : acceptée.
- Désalignements formulés comme des écarts entre objectifs du plan et constats, sans les domaines du modèle que demande la question : 0,5 sur 1.
- Mention de la chaîne de valeur (le SI ne relie pas les maillons collecte, tri et vente) en appui.

**Erreurs fréquentes**
- *Alignement réduit à un choix technique* (« il suffit de remplacer le logiciel métier ») (ET-06 ; `JUR-G02`).
- *Modèle SAM récité sans application* au plan du fonds (`JUR-T01`) ou cité sans être utilisé (`JUR-G03`).
- *Perspectives confondues* : potentiel concurrentiel attribué au plan du fonds, alors que la technologie n'y est à l'origine d'aucun levier.
- *SAM attribué à un autre auteur ou daté de sa réimpression* (F01 § 8).
- *Analyse stratégique générale du secteur des déchets, calcul de rentabilité des leviers ou valorisation de l'entreprise* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique ; modèle SAM (Henderson et Venkatraman, 1993) | deux axes, quatre domaines, perspectives d'alignement | `henderson_venkatraman_1993` ; F01 § 1 et § 7 | publié [V pour la référence, S pour le contenu] |
| Pièges de l'alignement | adéquation technique, modèle non appliqué | F01 § 8 ; ET-06 ; `JUR-G01` à `JUR-G03` | notion de cours |

---

### 1.2 – Les relations entre la DSI, la présidence, le fonds et les directions métiers (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers » ; le périmètre y rattache les instances de gouvernance, les rôles, les arbitrages et les conflits de priorités.

**Annexes mobilisées** : annexes 1.3 (verbatims, constats du cabinet), 1.2 (plan de création de valeur, offre lancée sans la DSI) et 1.8 (relations entre la DSI et les métiers, COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Positionnements possibles de la DSI présentés (DSI « fournisseur » ou « partenaire », rattachement du DSI) et appliqués au cas : DSI cantonnée au rôle de fournisseur, rattachée à la directrice financière, hors du comité de direction | 0,5 |
| a-2 | Trois sources de tension analysées, chacune avec les acteurs, les faits de l'annexe 1.3 et sa cause (1 pt pour trois ; 0,5 pour deux) | 1 |
| a-3 | Trois dispositifs de relation (instance, rôle, règle d'arbitrage) décrits avec le cas (composition, fréquence ou fonctionnement) et reliés chacun à la tension qu'il traite (0,5 par dispositif) | 1,5 |

**Réponse attendue**

*Les positionnements de la DSI* (0,5 pt)

Les relations entre la DSI, la direction générale et les métiers dépendent de la place donnée à la DSI : une DSI **« fournisseur »** répond aux demandes et rend compte de ses coûts ; une DSI **« partenaire »** participe aux décisions, construit les solutions avec les métiers et rend compte de la valeur produite (annexe 1.8 ; F01 § 4). Les tensions naissent quand les attentes, les priorités et les circuits de décision ne sont pas partagés. Chez QUENTREVAL, la DSI est cantonnée au rôle de fournisseur, sans en avoir les instruments (catalogue, engagements de délai, arbitrage) : le DSI est rattaché à la directrice financière et ne siège pas au comité de direction, ce qui l'éloigne des décisions stratégiques (F01 § 4).

*Trois sources de tension* (1 pt)

| Tension | Acteurs | Faits de l'annexe 1.3 | Cause |
|---|---|---|---|
| **1. Économies et résultats rapides contre capacité de faire évoluer le SI** | fonds et présidence / DSI | l'associée opérationnelle veut 1 M€ d'économies et des résultats à chaque comité ; la présidente reçoit des réponses « en termes techniques et en mois » ; la DSI consacre 70 % de son temps à l'existant (annexe 1.2) | une DSI jugée sur ses coûts et absente des décisions : le DSI est rattaché à la directrice financière, ne siège pas au comité de direction et n'est invité au comité de suivi que pour le budget ; personne ne traduit les attentes en possibilités, délais et coûts |
| **2. Des métiers qui contournent une DSI jugée lente** | direction de l'exploitation et agences / DSI | dix agences ont acheté deux outils de planification des bennes sur leur budget, sans avis de la DSI ; ces outils ne communiquent pas avec le logiciel métier | aucune instance ni règle pour traiter les demandes : 120 demandes « urgentes » en attente, arrivées par courriel ou dans un couloir ; aucun interlocuteur désigné ; aucun délai annoncé ; les achats des agences échappent à la DSI |
| **3. Des engagements pris envers les clients sans la DSI, et des priorités que personne n'explique** | direction commerciale, centres de tri / DSI, fonds | traçabilité premium vendue à 40 grands clients sans consulter la DSI ; rapports construits à la main ; la DSI découvre les projets au comité de suivi ; les centres de tri ne savent pas pourquoi leurs demandes passent après les autres | aucun arbitrage collectif et transparent : chacun croit que la DSI fixe seule ses priorités (« qui fixe ses priorités ? »), alors qu'elle les subit |

*Trois dispositifs de relation* (1,5 pt)

| Dispositif | Contenu pour QUENTREVAL | Tension traitée |
|---|---|---|
| **1. Instance : un comité stratégique du SI**, réuni chaque trimestre avant le comité de suivi | présidé par Mme MALVERTIN, avec l'associée opérationnelle du fonds, les directeurs de l'exploitation, du commerce, des centres de tri, la directrice financière et le DSI ; il examine les leviers du plan au regard des capacités du SI, fixe les priorités de l'année et la part des dépenses consacrée à l'évolution du SI (et non à la seule maintenance) ; ses décisions sont présentées au comité de suivi par la présidente et le DSI (F02 § 6) | tension 1 : le fonds et la présidence décident en connaissant ce qui est possible, quand et à quel coût ; tension 3 : aucun levier n'est plus lancé sans examen par la DSI |
| **2. Règle d'arbitrage : un comité d'arbitrage des demandes**, mensuel, et un guichet unique | toute demande (y compris tout achat de logiciel par une agence) est déposée dans un guichet unique, décrite par son objectif ; le comité (DSI et interlocuteurs des directions) la classe selon des critères connus de tous : contribution aux objectifs de « QUENTREVAL 2030 », obligation, risque, charge ; la liste des priorités et les délais sont publiés ; aucune offre n'est vendue à un client sans avis de faisabilité de la DSI | tension 2 : les agences obtiennent une réponse et un délai, et n'achètent plus d'outil en dehors ; tension 3 : les centres de tri savent pourquoi leurs demandes sont classées ainsi |
| **3. Rôles : un DSI au comité de direction et des interlocuteurs désignés** | rattachement du DSI à la présidente et siège au comité de direction (F01 § 4) ; dans chaque direction (exploitation, commerce, centres de tri), un interlocuteur métier qui porte les besoins ; à la DSI, un correspondant par direction (« partenaire » des métiers) qui les traduit en solutions et en délais, dans le langage des métiers | tension 1 : la présidente a un interlocuteur qui parle de possibilités et de délais ; tension 2 : les agences ont un correspondant ; tension 3 : la direction commerciale associe la DSI avant de promettre |

Les trois dispositifs relèvent de la gouvernance du SI : la direction **évalue, oriente et surveille**, la DSI exécute (COBIT 2019, en appui ; F02 § 2).

**Réponses tolérées**
- Autres dispositifs pertinents : contrats de service internes ou catalogue de services avec des délais annoncés (tension 2) ; comité de pilotage de l'offre de traçabilité réunissant commerce, centres de tri et DSI ; présentation par la DSI, à chaque comité de suivi, de la contribution du SI aux leviers du plan ; référents SI dans les agences.
- Tensions regroupées autrement (par exemple fonds / DSI, métiers / DSI, métiers entre eux), si chacune est appuyée sur les verbatims et rapportée à une cause.
- Mention de la DSI « partenaire » comme cible générale, si elle est traduite en dispositifs concrets.

**Erreurs fréquentes**
- *Tensions décrites sans cause* (« les métiers se plaignent de la DSI ») ou réduites à des personnes (`JUR-T03`).
- *Dispositifs génériques* (« améliorer la communication ») ou sans lien avec la tension traitée (`JUR-T01`).
- *Refonte de l'organisation de la DSI, organigramme ou gestion des compétences des informaticiens* (`JUR-T07`) — non demandés.
- *Droit des sociétés* : pouvoirs du fonds, du comité de suivi ou de la présidente — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Relations DSI / DG / métiers ; positionnement du DSI | DSI fournisseur ou partenaire, rattachement à la direction générale | F01 § 4 | notion de cours |
| Comitologie du SI | comité stratégique, comité d'arbitrage du portefeuille | F02 § 6 | notion de cours |
| COBIT 2019 | gouvernance (évaluer, orienter, surveiller) et management, en appui | `cobit_2019` ; F02 § 2 et § 3 | en vigueur [V] |

---

### 1.3 – La cartographie du système d'information de la demande du client à la facture (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.b` « Cartographie applicative et fonctionnelle des SI ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (description de la commande à la facture), 1.1 (système d'information) et 1.8 (cartographie du système d'information).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Vues fonctionnelle et applicative distinguées ; cartographie fonctionnelle en blocs, de la demande du client à la facture (relation client et contrats, prise des demandes, planification, collecte, pesée, tri, facturation, comptabilité, rapports aux clients), indépendante des logiciels | 0,5 |
| a-2 | Cartographie applicative : applications de l'annexe 1.4 (logiciel métier, logiciel d'optimisation, deux outils d'agences, application embarquée, plateforme des capteurs, ponts-bascules, système de pilotage de la chaîne, tableurs, PGI, portail, outil de relation client) et flux principaux légendés (sens, nature, mode : automatique, fichier, ressaisie) (1 pt si les principales applications (logiciel métier, logiciel d'optimisation, application embarquée, ponts-bascules, plateforme des capteurs, système de pilotage et tableurs du tri, PGI) et les flux principaux sont légendés, les ressaisies et les absences de flux étant repérées, sans exhaustivité exigée ; 0,5 si les flux manuels ne sont pas distingués des flux automatiques) | 1 |
| a-3 | Trois faiblesses tirées de la cartographie, chacune avec sa conséquence (ressaisies, rupture entre pesée et client, doublons de planification, îlot des capteurs, rapports faits à la main, dépendance au logiciel métier) (1 pt pour trois ; 0,5 pour deux) | 1 |

**Réponse attendue**

*La cartographie fonctionnelle* (0,5 pt)

La **cartographie fonctionnelle** représente les fonctions du SI, regroupées en blocs, indépendamment des logiciels qui les portent ; la **cartographie applicative** représente les applications et les flux qui les relient (nature, sens, fréquence, mode) ; leur rapprochement fait apparaître ressaisies, doublons et ruptures (annexe 1.8 ; F03 § 1 et § 2).

| Bloc fonctionnel | Fonctions |
|---|---|
| **Relation client et contrats** | prospection, négociation et gestion des contrats, réclamations ; dépôt des demandes par les clients |
| **Prise des demandes et ordres de collecte** | enregistrement des demandes (portail, téléphone, courriel), création des ordres de collecte |
| **Planification des tournées** | calcul des tournées, planification des bennes de chantier ; exploitation des niveaux de remplissage |
| **Exécution de la collecte** | ordres de passage, preuve du passage (photographie, signature), retour des passages réalisés |
| **Pesée et réception** | pesée des camions à l'entrée des centres |
| **Tri et valorisation** | enregistrement des tonnages triés par matière |
| **Facturation** | répartition des tonnages entre clients, calcul et envoi des factures au poids et au passage |
| **Comptabilité** | intégration des écritures de facturation |
| **Rapports aux clients** | rapports mensuels de traçabilité de l'offre premium |

*La cartographie applicative* (1 pt)

Représentation attendue : des boîtes pour les applications, des flèches légendées. Une présentation en tableau est acceptée.

| Flux | De → vers | Nature | Mode |
|---|---|---|---|
| F1 | portail des clients → agence (courriel) → **logiciel métier** | demandes de collecte (20 %) | **ressaisie** |
| F2 | téléphone et courriel (50 % et 30 %) → **logiciel métier** | demandes de collecte | **ressaisie** |
| F3 | outil de gestion de la relation client → **logiciel métier** | contrats négociés | **ressaisie** |
| F4 | logiciel métier → logiciel d'optimisation des tournées (SaaS) | ordres de collecte du lendemain | fichier quotidien chargé par la DSI |
| F5 | deux outils de planification d'agences (6 et 4 agences) → **logiciel métier** | ordres de bennes | **ressaisie** |
| F6 | logiciel d'optimisation ↔ application embarquée (tablettes) | tournées ; passages réalisés, avec photographies et signatures | automatique |
| F7 | logiciel d'optimisation → logiciel métier | passages réalisés | automatique, chaque nuit |
| F8 | ponts-bascules → logiciel métier | pesées par camion (sans client) | automatique |
| F9 | capteurs → plateforme du fabricant | mesures de remplissage | automatique ; **aucun flux** vers le logiciel métier ni le logiciel d'optimisation (consultation à la demande) |
| F10 | système de pilotage de la chaîne et tableurs de cinq centres → (rien) | tonnages triés par matière | **aucun flux** vers le logiciel métier |
| F11 | logiciel métier → tableur de rapprochement → logiciel métier | pesées et passages, tonnages répartis par client | **manuel**, mensuel (quatre personnes, environ dix jours) |
| F12 | logiciel métier → PGI | écritures de facturation | fichier mensuel contrôlé puis chargé |
| F13 | logiciel métier, tableurs des centres, système de pilotage de la chaîne → tableurs des rapports → 40 grands clients | données de traçabilité | **exports et construction manuelle**, mensuelle |

Commentaire attendu : le **logiciel métier** est le pivot de toute la chaîne ; autour de lui, les échanges sont soit automatiques mais limités (passages, pesées), soit faits par fichier, soit ressaisis ; les capteurs et le tri forment des îlots isolés. Le détail technique des échanges n'est pas attendu.

*Trois faiblesses* (1 pt)

| Faiblesse | Où elle apparaît | Conséquence |
|---|---|---|
| **1. Des ressaisies à l'entrée de la chaîne** | F1, F2, F3, F5 : toutes les demandes, y compris celles du portail, les contrats de la relation client et les ordres des outils d'agences sont ressaisis dans le logiciel métier | charge des assistantes, erreurs et retards ; un portail qui ne sert qu'à envoyer un courriel ; risque de passages non facturés quand un ordre d'agence n'est pas ressaisi |
| **2. Une rupture entre la pesée et le client** | F8 et F11 : la pesée est rattachée au camion, pas au client ; la répartition se fait chaque mois dans un tableur | facturation au poids lente et fragile (quatre personnes, environ dix jours par mois) ; erreurs possibles sans trace ; la traçabilité par client, cœur de l'offre premium, est impossible sans travail manuel |
| **3. Des données de tri et de capteurs isolées, d'où des rapports faits à la main** | F9, F10, F13 : tonnages par matière hors du logiciel métier, mesures des capteurs sur la plateforme du fabricant | rapports de traçabilité construits à la main pour 40 clients, non reproductibles à l'échelle ; part valorisée et ventes de matières pilotées sans données reliées ; capteurs d'environ 13 500 conteneurs payés mais inexploités par les tournées |
| Autres faiblesses admises : **doublons de planification** (deux outils d'agences à côté du logiciel d'optimisation, sans lien avec le logiciel métier) ; **dépendance à un logiciel pivot ancien** (logiciel métier de 2009, seul point de passage de tous les flux, que chaque évolution rend plus coûteux) ; **échanges par fichiers** avec le logiciel d'optimisation et le PGI (décalages, contrôles manuels) | | |

**Réponses tolérées**
- Blocs regroupés autrement (par exemple « opérations de collecte » réunissant planification et collecte, ou un bloc « pilotage » pour les rapports), s'ils restent indépendants des logiciels et couvrent la chaîne jusqu'à la facture.
- Cartographie présentée sous forme de schéma en couches (fonctionnelle au-dessus, applicative au-dessous) ou de tableau.
- Mention de l'urbanisation (une fonction implantée une seule fois, des échanges par une zone d'échange plutôt que par fichiers et ressaisies) en appui de la conclusion, sans architecture cible détaillée.

**Erreurs fréquentes**
- *Vues fonctionnelle et applicative confondues* : blocs portant des noms de logiciels (F03 § 7).
- *Schéma sans légende*, ou flux manuels non distingués des flux automatiques (F03 § 7 ; `JUR-T10`).
- *Vue technique* (serveurs, réseau, formats ou détails des échanges) ou cartographie réduite à la technique (ET-20) — non demandée.
- *Architecture cible urbanisée, choix d'un outil décisionnel, d'une solution du marché ou démarche d'audit de la chaîne* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Couches et cartographies | vues métier, fonctionnelle, applicative, technique ; flux, ressaisies, ruptures | F03 § 1 et § 2 | notion de cours |
| Intégration point à point et logiciel spécifique | fragilité des liaisons, dépendance à quelques personnes | F03 § 3 et § 4 | notion de cours |

---

### 1.4 – La renégociation du contrat de maintenance applicative (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du contrat, notes de la DSI), 1.6 (interface du projet NOMADE confiée à CORVEZAN Informatique) et 1.8 (contrat de maintenance applicative, ITIL).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois objectifs de QUENTREVAL, classés par priorité comme le demande la question et appuyés sur l'annexe 1.5 : réduire le coût d'environ 20 %, obtenir des délais garantis, réduire la dépendance (code source, documentation, connaissance du code partagée) ; pilotage de la prestation admis | 0,5 |
| a-2 | Deux contreparties envisageables pour l'ESN, réalistes au regard de la dépendance réciproque (environ un quart du chiffre d'affaires de l'ESN) : durée pluriannuelle, volume ou forfait garanti, programme d'évolutions planifié, interface du projet NOMADE | 0,5 |
| a-3 | Deux mesures de sécurisation, l'une opérationnelle (comités et indicateurs, documentation, second développeur formé), l'autre juridique en principe (niveaux de service et pénalités, remise du code source ou dépôt chez un tiers, réversibilité, préavis) | 0,5 |

**Réponse attendue**

La **tierce maintenance applicative** (TMA) confie à un prestataire la maintenance corrective et évolutive d'une application (F04 § 1). Le contrat de QUENTREVAL en a toutes les faiblesses : facturé au temps passé, sans niveau de service (« dans les meilleurs délais »), sans clause sur le code source, la documentation, le suivi ni la fin du contrat, reconduit tacitement depuis 2012. La dépendance est forte : une seule personne connaît le code et part en 2030 ; QUENTREVAL n'a ni le code ni la documentation. Mais elle est **réciproque** : QUENTREVAL représente environ un quart du chiffre d'affaires de CORVEZAN Informatique. Préparer la négociation, c'est fixer ses objectifs et leurs priorités, ses marges, les contreparties que l'on peut offrir et ce que l'on fera en cas d'échec (dénonciation possible avant la fin juin 2028) (annexe 1.8).

*Trois objectifs de QUENTREVAL* (0,5 pt)

| Priorité | Objectif | Appui dans l'annexe 1.5 |
|---|---|---|
| 1 | **Réduire la dépendance** : obtenir le code source et la documentation à jour, et que la connaissance du code ne repose plus sur une seule personne | une seule personne connaît le code et part en 2030 ; ni code ni documentation chez QUENTREVAL ; remplacement du logiciel envisagé, qu'il faudra pouvoir préparer |
| 2 | **Obtenir des délais garantis** sur les corrections, selon leur gravité | « dans les meilleurs délais » ; 9 jours ouvrés en moyenne pour une anomalie bloquante, alors que le logiciel porte la facturation |
| 3 | **Réduire le coût d'environ 20 %** (environ 180 000 € par an sur 900 000 €) et le rendre prévisible | facturation au temps passé, 1 200 jours en 2027 ; évolutions au devis, au cas par cas |

La réduction de coût est l'attente du fonds, mais la priorité de QUENTREVAL est la maîtrise du risque : une réduction obtenue sans code source ni délai garanti laisserait l'entreprise aussi dépendante qu'avant.

*Deux contreparties pour l'ESN* (0,5 pt)

- **Une durée ferme de deux ou trois ans**, au lieu d'une reconduction annuelle révocable : l'ESN gagne de la visibilité sur environ un quart de son chiffre d'affaires, ce qui justifie une baisse de prix. Cette durée ferme est assortie d'une clause de réversibilité et d'une sortie possible si le remplacement du logiciel métier est décidé, pour ne pas renforcer la dépendance.
- **Un forfait annuel pour la maintenance corrective et un volume d'évolutions planifié** (par exemple un programme annuel validé), au lieu de devis au cas par cas : l'ESN lisse sa charge et son chiffre d'affaires ; QUENTREVAL paie moins et prévoit ses dépenses.
- Autres contreparties admises : l'attribution du développement de l'interface du projet NOMADE (annexe 1.6) ; un rôle reconnu dans la trajectoire du logiciel métier (accompagnement d'un éventuel remplacement, maintenance pendant la transition) ; des délais de paiement plus courts.

*Deux mesures qui sécurisent la relation* (0,5 pt)

- **Sur le plan opérationnel** : un **comité de pilotage** trimestriel (DSI et directeur de compte de l'ESN) et un comité opérationnel mensuel, avec un rapport sur des **indicateurs** (délai de correction par gravité, anomalies réouvertes, jours consommés sur le forfait, évolutions livrées) ; un **second développeur** de l'ESN formé au code avant 2030, et la **documentation** du logiciel mise à jour et remise chaque année (F04 § 5).
- **Sur le plan juridique, en principe** : des **niveaux de service** chiffrés (délai de prise en charge et de correction par gravité) assortis de **pénalités** effectivement appliquées ; la **remise du code source** et de la documentation à QUENTREVAL, ou leur dépôt mis à jour chez un tiers, accessible si l'ESN cesse d'assurer la maintenance ; une clause de **réversibilité** (assistance au transfert vers un autre prestataire ou vers la DSI) ; une durée et un préavis adaptés au calendrier du remplacement (F04 § 4). Aucune analyse juridique de ces clauses n'est attendue.

**Réponses tolérées**
- Objectifs classés dans un autre ordre de priorité, si ce classement est justifié par le cas.
- Mention d'une solution de repli préparée en parallèle (reprise de la maintenance par un autre prestataire ou par la DSI, remplacement accéléré du logiciel), comme position de négociation, sans procédure de choix d'un prestataire.
- Facturation par unités d'œuvre (prix unitaire par correction ou par jour d'évolution) au lieu d'un forfait.
- Clause d'audit de la prestation comme mesure juridique.

**Erreurs fréquentes**
- *Négociation réduite au prix* : la baisse de 20 % obtenue sans code source ni délai garanti (F04 § 6).
- *Contreparties irréalistes ou absentes* (« imposer la baisse à l'ESN »), sans tenir compte de la dépendance réciproque (`JUR-T03`).
- *SLA sans mesure ni conséquence*, ou confondu avec un accord interne entre équipes (ET-22 ; F04 § 7).
- *Régie, forfait et infogérance confondus* (ET-31).
- *Analyse juridique des clauses, régime de la reconduction tacite, procédure de choix d'un nouveau prestataire* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TMA ; typologie des contrats | maintenance corrective et évolutive, temps passé, forfait, unités d'œuvre | F04 § 1 ; ET-31 | notion de cours |
| Niveaux de service et pénalités | SLA mesurables, pénalités appliquées | F04 § 3 ; ET-22 | notion de cours |
| Clauses critiques ; risques de la relation | propriété et code source, réversibilité, durée ; dépendance et défaillance | F04 § 4 et § 6 | notion de cours |
| Gouvernance de la relation | comités, indicateurs | F04 § 5 | notion de cours |
| ITIL | gestion des services et des niveaux de service, en principe | `itil` ; F02 § 5 | en vigueur [V] |

---

### 1.5 – Les risques du projet NOMADE (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.a` « Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable » ; `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (fiche de lancement, échelle), 1.5 (dépendance à CORVEZAN Informatique), 1.7 (chauffeurs peu à l'aise avec l'écrit) et 1.8 (risques d'un projet, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Étapes de la gestion des risques rappelées (identifier, évaluer, traiter, suivre) et quatre risques identifiés dans l'annexe 1.6, dont au moins un de maintenance, un d'évolutivité et un de sécurité, chacun formulé par sa cause et son effet (1 pt pour la démarche et quatre risques dont les trois types ; 0,5 si un type ou la démarche manque) | 1 |
| a-2 | Évaluation de chaque risque avec l'échelle fournie (probabilité, impact, criticité lue dans la matrice), justifiée par un fait de l'annexe | 0,5 |
| a-3 | Une mesure de traitement par risque (éviter, réduire, transférer, accepter) et son responsable, choisi parmi les acteurs du cas | 0,5 |

**Réponse attendue**

*La démarche et les quatre risques* (1 pt)

Un **risque projet** est un événement incertain qui, s'il survient, compromet les objectifs du projet (délai, qualité, sécurité, adoption). Sa gestion suit quatre temps : **identifier** les risques et leurs causes, les **évaluer** (probabilité et impact sur l'échelle retenue), les **traiter** (éviter, réduire, transférer ou accepter) et les **suivre** dans un registre revu en comité de pilotage, chaque risque ayant un **responsable** (annexe 1.8 ; F05 § 5). Pour NOMADE, projet piloté par une date (avant l'été 2029) et par l'obsolescence de l'application actuelle, l'analyse des risques est d'autant plus nécessaire qu'aucune n'a été faite au lancement.

*Évaluation, mesures et responsables* (0,5 + 0,5 pt)

| Risque (type) | Cause et effet (annexe 1.6) | Probabilité | Impact | Criticité | Mesure de traitement | Responsable |
|---|---|---|---|---|---|---|
| **R1 – Défaillance ou saturation de l'éditeur** (maintenance) | PIXALBE, créé en 2023, 15 salariés, dont QUENTREVAL serait de loin le plus gros client : il peut ne pas suivre les corrections et les évolutions, être racheté ou disparaître ; l'application, indispensable à chaque collecte, ne serait plus maintenue | 2 – moyenne | 3 – fort | **élevée** | **réduire** : vérifier la solidité financière de l'éditeur avant le contrat de juin 2028 ; niveaux de service de maintenance et pénalités ; code source déposé chez un tiers ; **transférer** une partie du risque par ces clauses | DSI (M. CASTERMONT), avec la cheffe de projet |
| **R2 – Intégration avec le logiciel métier** (évolutivité) | interface développée par CORVEZAN Informatique, dont une seule personne connaît le code, sur un logiciel de 2009 qui sera peut-être remplacé : retard du déploiement, et interface spécifique à refaire au remplacement du logiciel métier | 3 – forte | 3 – fort | **élevée** | **réduire** : interface spécifiée et documentée dès 2028, découplée du logiciel métier (échanges par une couche d'échange réutilisable plutôt que par un lien direct), essais de bout en bout avant le déploiement ; l'interface inscrite dans la renégociation du contrat de maintenance (question 1.4) | DSI (cheffe de projet NOMADE) |
| **R3 – Données exposées par les tablettes** (sécurité) | 400 tablettes mobiles, souvent hors réseau, qui stockent localement positions, photographies, signatures et identité des chauffeurs : perte ou vol d'une tablette ; pendant la transition, application actuelle sans mises à jour de sécurité depuis 2027 | 2 – moyenne | 3 – fort | **élevée** | **réduire** : exigences de sécurité dans le contrat et la recette (chiffrement des données stockées, accès par identifiant, effacement à distance, gestion centralisée de la flotte de tablettes) ; données personnelles limitées aux finalités de la collecte (RGPD, en principe) ; transition courte et sans prolongation de l'ancienne application | responsable de la sécurité du SI, avec la DSI ; délégué(e) à la protection des données consulté(e) |
| **R4 – Rejet par les chauffeurs et fonctionnement hors réseau** (adoption et fonctionnel) | chauffeurs non consultés, un tiers peu à l'aise avec l'écrit, 15 % des points de collecte sans réseau où l'application actuelle perd des passages : application inadaptée, passages perdus, contournements, déploiement en quatre mois dans 22 agences compromis | 3 – forte | 3 – fort | **élevée** | **réduire** : chauffeurs et chefs d'équipe associés à la définition des écrans (pictogrammes, photographie plutôt que saisie) ; mode hors connexion exigé et éprouvé dans les zones sans réseau ; pilote dans deux agences avant la généralisation ; chauffeurs référents dans chaque agence | sponsor : M. BALANDRAC, directeur de l'exploitation |

Les quatre risques sont de criticité élevée : ils justifient de les inscrire dès maintenant au registre des risques, revu à chaque comité de pilotage, et de conditionner la signature avec PIXALBE (juin 2028) aux mesures R1 et R3.

**Réponses tolérées**
- Autres risques pertinents : délai de déploiement très court (22 agences en quatre mois, juste avant l'été) ; dépendance au logiciel d'optimisation en mode SaaS pour l'intégration ; reprise des passages en cours lors de la bascule ; tablettes livrées en retard.
- Cotations différentes, si elles sont justifiées par un fait de l'annexe et lues correctement dans la matrice (une probabilité 2 et un impact 2 donnent une criticité moyenne).
- Le risque de sécurité formulé comme celui de l'application actuelle sans mises à jour (prolonger NOMADE expose QUENTREVAL plus longtemps), avec une mesure de transition.
- Responsable désigné par sa fonction (le sponsor, la cheffe de projet, la DSI) plutôt que par son nom.

**Erreurs fréquentes**
- *Risques génériques* (« risque technique », « risque humain ») sans cause ni effet tirés du cas (`JUR-T01`).
- *Évaluation non conforme à l'échelle fournie*, ou criticité calculée au lieu d'être lue dans la matrice.
- *Mesures sans responsable*, ou toutes confiées à la DSI.
- *Gestion du projet en général* : méthode de projet, planning détaillé, plan qualité ou chiffrage (`JUR-T07`) — non demandés.
- *Test technique de sécurité des tablettes ou paramétrage des équipements* — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques projet | identifier, coter (probabilité × impact), traiter, suivre ; maintenance, évolutivité, sécurité | F05 § 5 | notion de cours |
| Acteurs du projet | sponsor, chef de projet, utilisateurs clés | F05 § 1 | notion de cours |
| Maintenance corrective et évolutive | maintenance après déploiement | F05 § 6 ; F04 § 1 | notion de cours |
| RGPD | positions des camions, photographies, identité des chauffeurs, en principe | `rgpd` | en vigueur [V] |

---

### 1.6 – L'appropriation d'un dispositif de partage des savoir-faire du terrain (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (témoignages, constat de la responsable qualité-sécurité-environnement), 1.6 (nouvelles tablettes des camions) et 1.8 (appropriation, SECI, ADKAR, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Appropriation définie (le dispositif est intégré dans les pratiques et utilisé par ceux à qui il est destiné ; démarche qui ne se réduit pas à un outil) et au moins trois causes de l'échec de l'intranet tirées de l'annexe 1.7 | 0,5 |
| a-2 | Quatre leviers d'appropriation adaptés à des personnels peu à l'aise avec l'écrit, chacun appliqué au cas (1 pt pour quatre ; 0,5 pour deux ou trois) | 1 |
| a-3 | Un indicateur d'appropriation complet (formule, source, fréquence, cible, axe), relié au constat de 4 % de connexions (0 si un champ manque) | 0,5 |

**Réponse attendue**

*L'appropriation et l'échec de l'intranet* (0,5 pt)

L'**appropriation** d'un dispositif de gestion des connaissances est le processus par lequel ceux à qui il est destiné le comprennent, l'adoptent et l'intègrent à leurs pratiques, au point qu'il transforme leur manière de travailler ; elle tient aux outils, aux processus et à la culture, et non à la seule mise en ligne de documents (F06 § 2.3 ; ET-21). Les savoir-faire en jeu ici sont surtout **tacites** : accès difficiles, consignes propres à chaque client, gestes des trieurs (« ça ne s'écrit pas ») (F06 § 1).

L'intranet a échoué (4 % des chauffeurs et équipiers connectés au moins une fois en 2027) parce que :
- **il a été conçu sans les utilisateurs et par le siège** : 350 documents rédigés au siège ; « personne n'a demandé aux chauffeurs ce dont ils avaient besoin » ; ses contenus ne correspondent pas aux savoirs qui comptent sur le terrain ;
- **il est hors du flux de travail** : accès depuis les ordinateurs des agences, avec un identifiant que les chauffeurs n'utilisent pas, alors qu'ils passent leur journée dans le camion ;
- **il repose sur l'écrit** (« lire des pages »), alors qu'un tiers des chauffeurs est peu à l'aise avec l'écrit et que les savoirs gestuels ne s'écrivent pas ;
- **personne n'en a expliqué l'utilité** ni animé l'usage ; à l'inverse, les vidéos courtes de M. LOMBRAIL, faites par un pair, visuelles et diffusées là où les chauffeurs se trouvent déjà, sont regardées par tous.

En termes d'ADKAR, l'intranet a été livré sans que la **conscience** du besoin ni le **désir** d'y contribuer aient été construits, et sans **capacité** réelle d'y accéder (F05 § 7).

*Quatre leviers d'appropriation* (1 pt)

| Levier | Application à QUENTREVAL |
|---|---|
| **1. Des formats oraux et visuels, intégrés au travail quotidien** | des fiches vidéo d'une minute, des photographies annotées et des pictogrammes, rattachés à chaque point de collecte et à chaque client, consultables dans le camion sur les nouvelles tablettes (annexe 1.6) au moment du passage, ou sur la chaîne de tri pour les gestes ; sans identifiant supplémentaire (la connexion de la tournée sur la tablette suffit) ni lecture de longs textes |
| **2. Des relais de proximité et l'exemple des pairs** | M. LOMBRAIL et un chef d'équipe par agence et par centre de tri deviennent référents : ils filment, montrent, aident leurs collègues ; les vidéos existantes sont reprises dans le dispositif de l'entreprise, avec du temps dédié pour les produire |
| **3. La participation et la reconnaissance des détenteurs des savoir-faire** | les chauffeurs et trieurs expérimentés, dont environ 120 partiront à la retraite d'ici 2030, enregistrent leurs savoir-faire avant leur départ (passage du tacite à l'explicite, externalisation au sens du modèle SECI) et transmettent les gestes en binôme aux nouveaux (socialisation) ; leur nom figure sur leurs vidéos ; les contributions sont valorisées par la direction |
| **4. Le sens, porté par le sponsor** | le directeur de l'exploitation explique pourquoi partager : les remplaçants causent environ 60 % des passages manqués, les départs à la retraite vont emporter des savoirs ; les premiers contenus produits sont ceux qui servent tout de suite (accès difficiles des tournées des remplaçants) ; les progrès sont montrés aux équipes (étapes de conscience et de désir d'ADKAR) |
| Autre levier admis : **un cadre de confiance** | un outil fourni par l'entreprise remplace le groupe de messagerie personnel ; une validation simple par les référents et la responsable qualité-sécurité-environnement ; des règles de tournage qui évitent les visages et les plaques d'immatriculation, ces images étant des données personnelles (RGPD, en principe) |

*Un indicateur d'appropriation* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des chauffeurs et équipiers qui consultent les fiches vidéo des savoir-faire chaque mois** | chauffeurs et équipiers ayant consulté au moins une fiche vidéo dans le mois / chauffeurs et équipiers en poste × 100 | journaux de consultation de l'application des savoir-faire, agrégés par agence, rapprochés de l'effectif des chauffeurs et équipiers de chaque agence | mensuelle | au moins 70 % dans chaque agence fin 2029, contre 4 % de connexions à l'intranet en 2027 | apprentissage |

Les journaux de consultation portent sur des salariés : ils sont agrégés par agence et servent seulement à piloter le dispositif (RGPD, en principe).

**Réponses tolérées**
- Autres leviers pertinents : formation par l'usage au moment du déploiement des tablettes ; communauté de pratique entre agences ; recueil des besoins des chauffeurs avant la production des contenus ; contenus consultables aussi en agence sur un écran commun.
- Autres indicateurs complets : part des points de collecte difficiles dotés d'une fiche vidéo ; nombre de contributeurs actifs par mois ; part des passages manqués imputables aux remplaçants (environ 60 % en 2027), en indicateur de résultat ; axe processus accepté pour un indicateur relié aux passages manqués.
- Mention de la stratégie de gestion des connaissances ou de la cartographie des savoirs critiques en appui, si la réponse reste centrée sur l'appropriation.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil* (« refaire l'intranet » ou « acheter une plateforme de vidéos ») (ET-21 ; limite du programme).
- *Leviers génériques* (« communiquer », « former ») sans lien avec des personnels peu à l'aise avec l'écrit ni avec le terrain (`JUR-T01`).
- *Indicateur incomplet ou sans cible* (ET-18 ; `JUR-A02`).
- *Quadrants du modèle SECI inversés* : l'externalisation va du tacite à l'explicite (F06 § 6).
- *Règles de sécurité des machines, droit du travail, gestion des compétences des chauffeurs ou choix d'un produit* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Appropriation d'un dispositif de connaissances | outils, processus, culture ; leviers | F06 § 2.3 ; ET-21 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi, 1995) | savoirs tacites, socialisation, externalisation, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V pour les quatre modes, S pour l'ouvrage de 1995] |
| ADKAR (Prosci) | conscience, désir, connaissance, capacité, renforcement, en appui | `adkar` ; F05 § 7 | publié [V] |
| RGPD | images des vidéos, journaux de consultation des salariés, en principe | `rgpd` | en vigueur [V] |

---

## DOSSIER 2 – ÉCHANGER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LE SYSTÈME D'INFORMATION (12 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les échanges de données avec les grands clients | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 2 |
| 2.2 La qualité du référentiel des points de collecte et des conteneurs | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 2 |
| 2.3 Les méthodes d'analyse et les outils décisionnels des tournées | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.4 Le cycle de vie et la gouvernance des données des tournées | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2 |
| 2.5 Le tableau de bord du système d'information pour le comité de suivi | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| **Dossier 2 – Échanger, analyser et gouverner les données et piloter le système d'information** |  | **12** |

Répartition indicative : connaissances (interopérabilité et ses niveaux, formats ouverts et API ; dimensions de la qualité des données et dictionnaire de données ; méthodes d'analyse descriptive, exploratoire et prédictive, corrélation et causalité ; outils décisionnels et informatique décisionnelle comme démarche ; étapes du cycle de vie ; rôles de la gouvernance des données et DAMA-DMBOK ; tableau de bord du SI et indicateur à cinq champs) environ 3,5 points (l'item 2.1-1, l'item 2.3 a-4, la moitié des items 2.2-2, 2.4-1, 2.4-2 et 2.5-2, le quart des items 2.2-1, 2.3 b-1 et 2.5-3) ; analyse des annexes et recommandations environ 8,5 points, soit plus de 70 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les échanges de données avec les grands clients (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », choix d'un mode d'échange pour deux demandes de clients (une transmission quotidienne, une consultation à tout moment) et conditions sémantiques et organisationnelles de l'interopérabilité. Limites : aucun détail technique des échanges, aucun schéma de données, aucun nom de logiciel ; la cartographie interne du système d'information et le remplacement du logiciel métier relèvent du dossier 1 ; la traçabilité des lots de matières entre recycleurs et industriels relève du dossier 3.

**Annexes mobilisées** : annexe 2.1 (CORBELLANE : 300 supermarchés, pesées de la veille et taux de valorisation par magasin et par matière, chaque jour, dans son outil de pilotage environnemental ; 300 PDF recopiés chaque mois par deux personnes ; libellés et unités différents ; bennes pesées magasin par magasin ; SOLMARDEN Plastiques : balles disponibles à tout moment, par matière, qualité, date ; tableur du lundi périmé le mardi ; échanges actuels : PDF construits à la main, environ 300 heures par mois, trois semaines de délai ; fichiers tableur aux libellés différents ; portail sans téléchargement structuré ; stocks dans un tableur par centre ; huit grands clients et deux industriels demandeurs ; logiciel métier sans interface d'accès) ; annexe 1.1 (objectifs 1 et 3 de « QUENTREVAL 2030 », portail des clients, six centres de tri).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Interopérabilité définie, avec ses niveaux (technique, syntaxique, sémantique, organisationnel) ; rôle des formats ouverts et des API | 0,5 |
| 2 | Mode d'échange adapté et justifié pour chaque demande : transmission quotidienne automatisée en format ouvert (ou API) pour CORBELLANE ; API de consultation pour SOLMARDEN Plastiques, avec le préalable des stocks tenus dans un système (0,5 par demande) | 1 |
| 3 | Deux conditions, sémantiques ou organisationnelles, appliquées au cas : nomenclature commune des matières et des unités, correspondance des magasins et des points de collecte, contrat d'interface, responsable, confidentialité | 0,5 |

**Réponse attendue**

**L'interopérabilité, les formats ouverts et les API** (0,5 pt) : l'interopérabilité est la capacité de systèmes hétérogènes, ici ceux de QUENTREVAL et de ses clients, à **échanger des données et à les utiliser sans intervention manuelle** (F07 § 7). Elle se joue à quatre niveaux : **technique** (le moyen d'échange), **syntaxique** (le format), **sémantique** (le même sens des données : nomenclatures, unités, codes) et **organisationnel** (processus, responsabilités, engagements entre les parties). Un **format ouvert** (CSV, XML, JSON) a une spécification publique : n'importe quel système peut le lire sans dépendre d'un éditeur. Une **API** est une interface documentée par laquelle un système interroge un autre, ou lui transmet des données, de façon automatique, avec des droits d'accès et des versions annoncées. Aujourd'hui, QUENTREVAL n'est interopérable avec aucun client : des PDF faits pour être lus par un humain, des tableurs aux colonnes variables, et des clients qui recopient.

**Le mode d'échange adapté à chaque demande** (1 pt) :
- **CORBELLANE : une transmission quotidienne automatisée** des pesées de la veille et des taux de valorisation, magasin par magasin et par matière, dans un **format ouvert et structuré** (fichier CSV, XML ou JSON), déposée chaque nuit sur un espace d'échange sécurisé ou envoyée par une API vers l'outil de l'enseigne. Justification : le besoin est **quotidien et non instantané**, le volume est régulier (300 magasins), l'enseigne veut intégrer les données dans son propre outil, comme le font ses fournisseurs d'énergie et d'eau ; un envoi programmé suffit et reste simple à mettre en place, puisque les données du logiciel métier sortent déjà chaque nuit par des exports. La pesée étant propre à chaque magasin (bennes et compacteurs pesés un par un), le rattachement est possible. Effet : la fin de 300 PDF recopiés chaque mois par deux personnes chez le client, et une partie des quelque 300 heures mensuelles que les assistantes commerciales consacrent aux rapports ; un même dispositif peut servir les huit autres grands clients demandeurs. Le rapport mensuel en PDF peut rester comme document de synthèse.
- **SOLMARDEN Plastiques : une API de consultation**, que le système d'achats de l'industriel interroge **à tout moment** pour connaître les balles disponibles par centre et par matière, avec leur qualité et leur date de disponibilité, et, à terme, pour réserver. Justification : la donnée change en permanence ; un fichier hebdomadaire est périmé le lendemain, et l'industriel menace d'acheter ailleurs, alors que vendre davantage de matières recyclées est le premier objectif de « QUENTREVAL 2030 ». **Préalable** : une API ne publie que ce qui existe ; or les stocks de balles sont tenus dans un tableur par centre, mis à jour le lundi, sauf au principal centre. Il faut d'abord **enregistrer les balles dans un système** (le système de pilotage de la chaîne pour le principal centre, un enregistrement commun pour les cinq autres), sinon l'API diffusera des stocks faux. Le logiciel métier n'ayant aucune interface d'accès, l'API est publiée à partir de cet enregistrement des stocks, et non du logiciel métier.

**Deux conditions sans lesquelles les échanges ne fonctionneront pas** (0,5 pt), parmi :
- **sémantique : une nomenclature commune des matières, des qualités et des unités** pour les 22 agences et les six centres (aujourd'hui « cartons », « carton-papier », « emballages carton », en kilogrammes ou en tonnes) ; sans elle, l'API ou le fichier transmettent les ambiguïtés actuelles ;
- **sémantique : une table de correspondance entre les magasins de CORBELLANE et les points de collecte** du référentiel, lui-même fiabilisé (un même magasin y figure aujourd'hui sous deux codes : annexe 2.2) ;
- **organisationnelle : un contrat d'interface** avec chaque client raccordé : données transmises, fréquence et heure, format et version, traitement des corrections (une pesée rectifiée), interlocuteurs, niveau de service ;
- **organisationnelle : un responsable désigné** des échanges (la direction commerciale pour la relation, la DSI pour le service) et un catalogue des échanges ouverts aux clients ;
- **organisationnelle : la confidentialité** : chaque client n'accède qu'à ses propres données ; les données transmises ne comportent pas de données personnelles (pesées par magasin), sauf les contacts des interlocuteurs, protégés par le RGPD (annexe 2.6).

**Réponses tolérées**
- API proposée aussi pour CORBELLANE, si le candidat montre que le besoin quotidien la permet sans l'exiger et qu'elle sert d'autres clients.
- Échange de données informatisé entre entreprises cité pour CORBELLANE, s'il est présenté en principe, avec un format normalisé et sans détail technique.
- Téléchargement d'un fichier structuré sur le portail des clients proposé en complément pour les clients moins équipés.
- Plateforme d'échange commune à tous les clients (couche d'intégration) proposée comme cible, si les deux demandes y trouvent leur mode d'échange.

**Erreurs fréquentes**
- *Interopérabilité traitée sur le seul plan technique* (`ET-36`) : une API sans nomenclature commune transmet des données que le client ne peut pas utiliser.
- *Même mode d'échange pour les deux demandes, sans justification par la fréquence et l'usage* — analyser et argumenter, ne pas décrire (`JUR-T03`).
- *API proposée pour SOLMARDEN Plastiques sans voir que les stocks sont dans des tableurs* — lire et exploiter toutes les annexes (`JUR-T08`).
- *Détail technique des échanges ou schéma de données* — exclus par l'énoncé ; répondre à la seule question posée (`JUR-T07`).
- *Remplacement du logiciel métier proposé comme réponse* — hors de la question (dossier 1).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité : niveaux technique, syntaxique, sémantique, organisationnel ; formats ouverts ; API | principes, sans détail technique | F07 § 7 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaine de l'intégration et de l'interopérabilité ; données de référence | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.6 | en vigueur |
| Règlement (UE) 2016/679 (RGPD) | contacts des clients protégés, en principe | `rgpd` ; annexe 2.6 | en vigueur |

---

### 2.2 – La qualité du référentiel des points de collecte et des conteneurs (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », diagnostic d'un référentiel selon les dimensions de la qualité (ISO/IEC 25012), dictionnaire de données de deux attributs, règles de maintien de la qualité. Limites : aucune requête, aucun calcul, aucun modèle de données ; les contrôles de la chaîne pesée – facturation relèvent du dossier 3.

**Annexes mobilisées** : annexe 2.2 (extrait de dix lignes : magasin 112 de CORBELLANE sous deux codes et deux graphies d'adresse ; restaurant 40213 sous deux codes, adresse « zone d'activités » ; capteur rattaché au conteneur C-11-30551 retiré le 15/03/2027, conteneur de remplacement sans capteur ; adresse vide du chantier 52004 ; « Benne 30m3 », « bne 30 », « BAC 770 », « bac 660 l » ; dates de mise à jour vides ou de 2021 ; trois formats de code ; bureaux 60321 sous « 17/0088 » et « 17/0088-A » ; constats sur 2 000 points : 12 % d'adresses incomplètes, 5 % de doublons, 35 libellés pour 9 types, environ 400 capteurs rattachés à des conteneurs retirés, 30 % de dates vides, aucune définition partagée, saisie par les 22 agences sans responsable) ; annexe 2.6 (ISO/IEC 25012, DAMA-DMBOK) ; annexe 1.1 (45 000 conteneurs dont 30 % équipés de capteurs, 22 agences, logiciel d'optimisation des tournées).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Quatre défauts, chacun rattaché à une dimension de la qualité, illustré par l'extrait ou les constats et assorti de sa conséquence pour l'exploitation (0,25 par défaut) | 1 |
| 2 | Dictionnaire de données de deux attributs : nom, définition, type et format, domaine de valeurs ou règle, caractère obligatoire, source, propriétaire | 0,5 |
| 3 | Deux règles de maintien de la qualité, appliquées au cas (contrôle à la saisie, liste fermée, unicité, cohérence conteneur – capteur, responsable, revue périodique) | 0,5 |

**Réponse attendue**

**Quatre défauts du référentiel** (1 pt), parmi les suivants ; la qualité des données s'apprécie selon des dimensions (exactitude, complétude, cohérence, actualité, accessibilité : ISO/IEC 25012, annexe 2.6 ; unicité, dimension usuelle : F07 § 8.3) :

| Défaut constaté | Dimension | Illustration | Conséquence pour l'exploitation |
|---|---|---|---|
| Adresses vides, sans numéro ou réduites à « zone d'activités » | complétude et exactitude | chantier 52004, restaurant 40213 ; 12 % des points contrôlés | le logiciel d'optimisation place mal les points, les remplaçants ne les trouvent pas : passages manqués, kilomètres perdus |
| Même point de collecte saisi deux fois | unicité | magasin 112 de CORBELLANE sous « 03-001245 » et « 03-001246 », avec deux graphies d'adresse ; 5 % des points | deux arrêts planifiés pour un même lieu, données d'un client éclatées (pesées et taux de valorisation par magasin faux) |
| Type de conteneur en saisie libre | cohérence (et exactitude) | « Benne 30m3 », « bne 30 », « BAC 770 » ; 35 libellés pour 9 types ; volume parfois absent | impossible de calculer un taux de remplissage fiable ou d'affecter le bon camion |
| Capteur rattaché à un conteneur retiré | exactitude et cohérence | C-11-30551 retiré le 15/03/2027 avec son capteur, remplaçant sans capteur ; environ 400 cas | mesures attribuées à un conteneur qui n'existe plus ; données des capteurs inutilisables pour anticiper les remplissages |
| Date de dernière mise à jour vide ou ancienne | actualité | 30 % de dates vides, une mise à jour de 2021 | impossible de savoir si une ligne est encore vraie |
| Codes différents selon les agences et aucune définition partagée du « point de collecte » | cohérence | « 03-001245 », « PT11-0457 », « 17/0088 » ; bureaux 60321 sous « 17/0088 » et « 17/0088-A » (un site ou deux emplacements ?) | consolidation entre agences impossible, comptages non comparables, correspondance avec les magasins d'un client incertaine |

La cause commune est **organisationnelle** : 22 agences créent et modifient les lignes, sans définition commune ni responsable au niveau de l'entreprise.

**Le dictionnaire de données de deux attributs** (0,5 pt) : le dictionnaire décrit chaque donnée par son nom, sa définition, son type et son format, son domaine de valeurs ou sa règle, sa source et son propriétaire (F07 § 1). Exemple :

| Rubrique | Point de collecte (code du point) | Type de conteneur |
|---|---|---|
| Définition | emplacement unique, à une adresse donnée, où un camion s'arrête pour vider un ou plusieurs conteneurs d'un même client ; un site qui a deux emplacements distincts (cour et quai) a deux points | modèle de conteneur, défini par sa catégorie et son volume |
| Type et format | texte, format unique pour toute l'entreprise (par exemple « PC-agence-numéro », attribué par le système) | code choisi dans une liste fermée de 9 valeurs (« benne 30 m3 », « bac 770 L »…), volume en m3 ou en litres déduit du code |
| Règle | unique ; obligatoire ; non réutilisable ; rattaché à un client et à une adresse complète et contrôlée | obligatoire ; aucune saisie libre ; un nouveau type n'est créé que par l'intendant des données |
| Source | créé dans le logiciel métier par l'agence, à la signature du contrat | catalogue des conteneurs tenu par la direction de l'exploitation |
| Propriétaire | direction de l'exploitation | direction de l'exploitation |

**Deux règles de maintien de la qualité** (0,5 pt), parmi :
- **contrôle à la saisie** : adresse vérifiée et complète obligatoire (numéro, voie, commune, position du point), liste fermée des types de conteneurs, code attribué par le système et non par l'agence ;
- **unicité** : avant toute création, recherche d'un point existant pour le même client à la même adresse ; fusion des doublons existants par l'intendant ;
- **cohérence conteneur – capteur** : le retrait d'un conteneur oblige à détacher son capteur ou à le rattacher au conteneur de remplacement, dans la même opération ;
- **responsabilités** : un propriétaire (la direction de l'exploitation) et un intendant des données par agence, qui valide les créations et corrige les anomalies ;
- **revue périodique** : contrôle trimestriel des lignes non mises à jour depuis un an et suivi d'indicateurs de qualité (part d'adresses complètes, part de doublons, capteurs rattachés à des conteneurs retirés), avec une cible.

**Réponses tolérées**
- Dimension différente pour un même défaut (adresse incomplète classée en exactitude, codes différents classés en unicité), si le rattachement est justifié.
- Autres attributs du dictionnaire (adresse du point, statut du conteneur, capteur), si les rubriques sont renseignées.
- Définition du point de collecte comme le site du client, si elle est unique et appliquée par toutes les agences.
- Projet de données de référence (gestion des données de référence, écrite en toutes lettres) évoqué en complément.

**Erreurs fréquentes**
- *Défauts listés sans dimension ni conséquence pour l'exploitation* — contextualiser chaque notion (`JUR-T01`).
- *Correction ponctuelle des dix lignes proposée comme solution* — sans règle à la source ni responsable, les défauts reviennent.
- *Dictionnaire de données confondu avec un modèle conceptuel* ; *requête ou modèle de données* — exclus par l'énoncé (`ET-23`).
- *Abréviation « MDM » employée seule* (`ET-13`).
- *Contrôles de la facturation traités* — hors de la question (dossier 3).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012 (2008), modèle de qualité des données | dimensions de la qualité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.6 | en vigueur |
| Dictionnaire de données | rubriques d'un attribut | F07 § 1 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines de la qualité, des données de référence et des métadonnées | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.6 | en vigueur |

---

### 2.3 – Les méthodes d'analyse et les outils décisionnels des tournées (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », association de trois demandes à trois méthodes, avec les données et une limite, dans une entreprise largement payée au passage ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », comparaison de trois outils et recommandation, l'informatique décisionnelle étant une démarche et non un outil. Limites : aucun calcul statistique, aucun modèle de prévision à construire, aucun nom de produit ; la chaîne de traitement et les représentations graphiques ne sont pas demandées ; la gestion des compétences n'est pas à traiter.

**Annexes mobilisées** : annexe 2.3 (remplissage de 72 % en 2025 à 69 % en 2027 ; cartons et papiers de 64 % à 57 %, plastiques de 58 % à 51 % ; 20 % et 24 % de passages « à vide » ; 11 % au total, environ 120 000 passages, dont près de 100 000 pour les cartons, papiers et plastiques ; biodéchets à 86 % ; environ 1,1 million de passages ; remplissage mesuré par capteur pour 13 500 conteneurs, déclaré par le chauffeur pour les autres ; conteneurs à capteur aussi peu remplis que les autres ; mesures des capteurs horaires depuis 2024, historique des tournées depuis 2023, pesées et contrats depuis 2009 ; trois demandes ; hypothèse des 1 500 contrats de bureaux ; contrats facturés au passage ; 25 tableurs à macros d'un seul contrôleur, quatre jours par mois, trois semaines de délai, six semaines sans analyse ; 15 rapports standards rigides, à jour chaque matin ; outil en libre-service : environ 50 000 € par an pour 60 utilisateurs, aucun utilisateur formé, aucune définition commune) ; annexe 2.2 (qualité du référentiel, capteurs rattachés à des conteneurs retirés) ; annexe 1.1 (objectif 2 de « QUENTREVAL 2030 », 380 camions, 45 000 conteneurs, logiciel d'optimisation en mode SaaS).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Demande 1 « comprendre ce qui s'est passé » : analyse descriptive (et diagnostique), données (historique des tournées, remplissage, contrats, référentiel), limite (corrélation n'est pas causalité, remplissage déclaré) | 0,5 |
| a-2 | Demande 2 « repérer des profils » : analyse exploratoire (segmentation, recherche de groupes), données (contrats, volumes, fréquences, remplissage observé, activité), limite (couverture des capteurs, qualité du référentiel, profils à interpréter) | 0,5 |
| a-3 | Demande 3 « anticiper les remplissages » : analyse prédictive, données (historique horaire des capteurs, calendrier, historique des tournées), limite (30 % de conteneurs équipés, fiabilité à mesurer, prévision non infaillible) | 0,5 |
| a-4 | Usage des analyses orienté par le mode de facturation (question posée) et méthodes situées l'une par rapport à l'autre : moins de passages réduit les coûts mais aussi le chiffre d'affaires facturé au passage ; offres à revoir | 0,5 |
| b-1 | Comparaison des trois outils selon quatre critères, avec les faits de l'annexe | 1,5 |
| b-2 | Recommandation (outil en libre-service, à titre principal, avec les rapports standards pour l'opérationnel) et ses conditions de réussite (données préparées et définitions communes, référentiel fiabilisé, formation, gouvernance, rôle du contrôleur) | 0,5 |

**Réponse attendue**

*2.3 a) – Trois demandes, trois méthodes*

| Demande | Méthode | Données mobilisées | Une limite |
|---|---|---|---|
| 1. Comprendre ce qui s'est passé (baisse du remplissage des cartons, papiers et plastiques depuis 2025) (0,5 pt) | **descriptive**, prolongée par une analyse diagnostique : agréger, comparer et décomposer (par agence, client, activité, mois) pour dire **ce qui s'est passé** et où | historique des tournées depuis 2023 (passages, remplissage déclaré), mesures des capteurs, contrats (activité, fréquence, date de signature), référentiel des points de collecte | **corrélation n'est pas causalité** : si la baisse coïncide avec les 1 500 contrats de bureaux, cela ne prouve pas qu'ils en sont la cause ; il faut comparer, à fréquence égale, les bureaux et les autres clients, et vérifier les autres explications (saisonnalité, baisse d'activité des clients, conteneurs agrandis). Autre limite : pour 70 % des conteneurs, le remplissage est **déclaré par le chauffeur** en quarts, donc approximatif |
| 2. Repérer des profils de clients (0,5 pt) | **exploratoire** : rechercher, sans hypothèse posée à l'avance, des groupes de clients aux comportements semblables (segmentation, fouille de données) : conteneurs surdimensionnés, passages trop fréquents, clients qui débordent | contrats (type et volume des conteneurs, fréquence prévue, activité), remplissage observé (capteurs, déclarations), pesées des clients collectés un par un, historique des débordements (photographies) | les profils dépendent de la **qualité des données** (doublons, types de conteneurs en saisie libre, capteurs rattachés à des conteneurs retirés : annexe 2.2) et de la part de conteneurs équipés ; un groupe n'a de sens que s'il est interprété avec l'exploitation et les commerciaux |
| 3. Anticiper les remplissages (0,5 pt) | **prédictive** : estimer, à partir de l'historique, le remplissage de chaque conteneur le lendemain, pour planifier les passages là où il le faut (le passage à une recommandation automatique des tournées relève de l'analyse prescriptive) | mesures horaires des capteurs depuis 2024, calendrier (jours ouvrés, saisons, fêtes), historique des tournées et des pesées, activité du client | seuls **30 % des conteneurs** (environ 13 500) ont un capteur, et depuis peu : pour les autres, la prévision s'appuie sur des déclarations approximatives ; une prévision **n'est pas infaillible** (événement inhabituel chez le client) : elle doit être mesurée (part des conteneurs prévus pleins effectivement pleins) et laisser un recours aux agences ; une erreur coûte un débordement et une réclamation |

**Des méthodes adaptées au modèle d'affaires** (0,5 pt) : les trois méthodes se suivent, de la question « que s'est-il passé ? » (descriptive) à « quels groupes se dessinent ? » (exploratoire) puis à « que va-t-il se passer ? » (prédictive) (F08 § 2). Elles servent l'objectif 2 de « QUENTREVAL 2030 » : environ 120 000 passages « à vide » en 2027, dont près de 100 000 pour les cartons, papiers et plastiques, sont autant de kilomètres et d'heures de camion à économiser. Mais **la plupart des contrats sont facturés au passage** : passer moins souvent réduit les coûts **et** le chiffre d'affaires. L'analyse doit donc être reliée à l'offre (fréquence ajustée, facturation à la levée réellement utile ou au poids, conteneur mieux dimensionné) et conduite avec la direction commerciale, comme le demande M. BALANDRAC.

*2.3 b) – Trois outils comparés*

**Comparaison** (1,5 pt), quatre critères parmi ceux-ci (outils présentés en principe, sans produit : F08 § 6) :

| Critère | Tableurs à macros | Rapports standards du logiciel d'optimisation | Outil décisionnel en libre-service |
|---|---|---|---|
| Sources de données croisées | exports du logiciel métier et du logiciel d'optimisation, sans les capteurs | données des tournées seulement : ni pesées, ni contrats, ni capteurs | logiciel métier, logiciel d'optimisation et plateforme des capteurs : les trois demandes deviennent possibles |
| Autonomie et souplesse | souples, mais pour une seule personne | aucune : 15 rapports prédéfinis, non modifiables | élevée : les responsables d'agence construisent leurs analyses et descendent dans le détail |
| Fraîcheur des résultats | trois semaines après la fin du mois, quatre jours de travail mensuel | chaque matin | rafraîchissement automatique, quotidien ou plus fréquent |
| Fiabilité, traçabilité et dépendance | dépendance à une personne (six semaines sans analyse en 2027), formules et macros non documentées, versions multiples | fiables mais limités au périmètre de l'éditeur | dépend de définitions communes et de données préparées ; sans elles, chaque utilisateur calcule « son » taux de remplissage |
| Coût et charge | faible coût apparent, mais quatre jours par mois et un risque élevé | inclus dans l'abonnement SaaS | environ 50 000 € par an pour 60 utilisateurs, plus la préparation des données et la formation (aucun utilisateur formé) |

Conclusion de la comparaison : les tableurs ne passent pas à l'échelle et concentrent le savoir sur une personne ; les rapports standards sont fiables mais aveugles aux pesées, aux contrats et aux capteurs ; l'outil en libre-service est le seul qui réponde aux trois demandes, à condition d'être gouverné.

**Recommandation et conditions de réussite** (0,5 pt) : retenir l'**outil décisionnel en libre-service** comme outil principal d'analyse des tournées, en conservant les **rapports standards** pour le suivi opérationnel quotidien des tournées, et abandonner progressivement les tableurs à macros. Conditions :
- **l'informatique décisionnelle est une démarche, pas un outil** : un jeu de données préparé et partagé (alimenté par le logiciel métier, le logiciel d'optimisation et les capteurs) et des **définitions communes** (taux de remplissage, passage « à vide ») documentées, avant d'ouvrir l'outil aux 60 utilisateurs ;
- **un référentiel fiabilisé** (question 2.2) : sans points de collecte uniques ni rattachement exact des capteurs, les analyses seront fausses ;
- **la formation** des responsables d'agence et une montée en charge progressive (direction de l'exploitation et quelques agences pilotes, puis toutes) ;
- **une gouvernance** : droits d'accès par agence, indicateurs certifiés distingués des analyses personnelles, propriétaire des données d'exploitation ;
- **le rôle de M. TRESSAUD** évolue : sa connaissance des analyses est précieuse ; il devient référent de l'outil et garant des définitions, et ses tableurs sont documentés avant d'être abandonnés.

**Réponses tolérées**
- Demande 1 rattachée à une analyse « diagnostique », présentée comme variante de l'exploratoire, si la dimension descriptive est vue.
- Demande 3 rapprochée de l'analyse prescriptive (recommander les passages), si la prévision est d'abord identifiée.
- Autres critères pertinents : sécurité et droits d'accès, montée en charge, capacité à partager les résultats, adoption par les utilisateurs.
- Recommandation d'un entrepôt de données alimentant l'outil, si elle est présentée comme une condition et non comme une réponse à la place de la comparaison.
- Recommandation d'une phase pilote avant l'abonnement pour 60 utilisateurs.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) : conclure que les contrats de bureaux expliquent la baisse sans le vérifier ; les données d'avant ne s'extrapolent pas sans précaution (`JUR-D06`).
- *Informatique décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`) : choisir l'outil sans données préparées, définitions communes ni formation.
- *Science des données confondue avec l'informatique décisionnelle* (`ET-25`) ou *prévision présentée comme infaillible*.
- *Modèle de prévision décrit techniquement* ou *calcul statistique* — exclus par l'énoncé.
- *Modèle d'affaires oublié* : réduire les passages sans voir l'effet sur le chiffre d'affaires facturé au passage.
- *Nom de produit cité comme solution* — exclu par l'énoncé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Méthodes d'analyse descriptive, exploratoire, prédictive (et prescriptive) | définitions et choix | F08 § 2 | notion de cours |
| Corrélation et causalité | prudence d'interprétation | F08 § 7 ; `erreurs_types.md` | notion de cours |
| Outils décisionnels : tableur avancé, outils en libre-service, informatique décisionnelle comme démarche | fonctions, limites, critères de choix | F08 § 1 et 6 | notion de cours |

---

### 2.4 – Le cycle de vie et la gouvernance des données des tournées (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », appliquées à deux catégories de données des tournées à partir des usages et des durées données comme faits ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) », attribution des rôles de propriétaire, d'intendant et de dépositaire. Limites : RGPD en principe d'après l'annexe 2.6, sans fondement des traitements, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucun droit du travail ; aucune donnée de santé ; les risques des caméras embarquées et la sobriété du stockage relèvent du dossier 3.

**Annexes mobilisées** : annexe 2.4 (positions toutes les 30 secondes, conservées sans limite depuis 2023, plus de 100 millions par an, utilisées dans les trois mois des réclamations, puis seulement kilomètres et durées ; photographies, environ 1,1 million par an, sans limite, utilisées dans les trois mois ; images des caméras de dix camions, durée réglée par défaut par le fournisseur ; pesées sans limite, à conserver aussi longtemps que les factures ; fichiers des clients sans règle ; environ 3 000 tableurs ; personne ne décide ; données des chauffeurs, des équipiers, de passants et des contacts ; aucune donnée de santé) ; annexe 2.6 (RGPD, DAMA-DMBOK) ; annexe 1.1 (logiciel métier, logiciel d'optimisation en mode SaaS, application embarquée, ponts-bascules, 700 chauffeurs et équipiers, DSI de 28 personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Étapes du cycle de vie rappelées et appliquées à deux catégories de données des tournées, de la création à la suppression, avec des durées fondées sur les usages de l'annexe, les copies dans les tableurs et le principe de conservation limitée | 1 |
| 2 | Rôles de propriétaire, d'intendant et de dépositaire attribués au sein de QUENTREVAL (propriétaire et intendant d'après le DAMA-DMBOK, dépositaire comme notion de cours) ; l'instance qui décide est appréciée en complément | 1 |

Deux catégories traitées à chaque étape et les trois rôles demandés suffisent pour la note entière ; les autres catégories sont appréciées en complément.

**Réponse attendue**

**Le cycle de vie de deux catégories de données** (1 pt) : les données passent par cinq étapes, **création, stockage, usage, archivage et suppression** (F07 § 8.4) ; pour chaque catégorie, on fixe une durée d'usage courant, une durée de conservation, un sort final et un responsable. Aujourd'hui, le cycle s'arrête à l'usage : tout est gardé « sans limite », personne ne décide, et des copies circulent dans environ 3 000 tableurs. Exemple, avec des durées illustratives à arrêter par les propriétaires :

| Étape | Positions des camions | Photographies des conteneurs |
|---|---|---|
| Création | boîtier de géolocalisation, toutes les 30 secondes, rattachées à la tournée et au chauffeur | application embarquée, au passage, rattachées au point de collecte |
| Stockage | logiciel d'optimisation des tournées (SaaS), chez l'éditeur | serveurs du logiciel métier |
| Usage | suivi en direct par les agences ; réponse aux réclamations des clients, déposées dans les trois mois | preuve du passage et litiges, dans les trois mois |
| Archivage | au-delà de trois mois, seules les données agrégées sont gardées (kilomètres et durées par tournée), seules utilisées par l'exploitation ; les positions liées à une réclamation en cours sont conservées jusqu'à son règlement | photographies liées à un litige ouvert conservées jusqu'à son règlement |
| Suppression | positions détaillées supprimées au-delà de trois mois, purge programmée et tracée, y compris dans les copies (tableurs) ; fin de la conservation sans limite (plus de 100 millions de positions par an) | supprimées au-delà de trois mois, sauf litige ; fin de la conservation sans limite (environ 1,1 million par an) |

Les positions se rapportent aux chauffeurs et aux équipiers : ce sont des données personnelles, que le RGPD veut limitées à ce qui est nécessaire et **conservées pendant une durée limitée** (annexe 2.6) ; garder sans limite des positions toutes les 30 secondes ne correspond à aucun usage constaté. Pour les **pesées**, la durée est celle des factures, fixée par la direction financière : archivage en lecture seule après la période d'usage courant, puis suppression au terme. Pour les **images des caméras** en test, la durée doit être **choisie** par un propriétaire, et non laissée au réglage par défaut du fournisseur. Pour les **fichiers des clients**, les contacts des clients partis sont supprimés dans un délai fixé.

**Les rôles de la gouvernance des données** (1 pt) : le DAMA-DMBOK, référentiel de bonnes pratiques et non norme (annexe 2.6 ; F02 § 1), place la gouvernance au centre de la gestion des données et distingue celui qui **décide** des données de celui qui les **tient** au quotidien (F07 § 8.1 et 8.2) ; le dépositaire, notion de cours qui ne figure pas dans l'annexe 2.6, en assure la **garde technique**. Répartition proposée, illustrative et non normative :
- **propriétaires** (décident des définitions, de la qualité attendue, des accès, des durées et des suppressions) : le **directeur de l'exploitation**, M. BALANDRAC, pour les positions, les photographies, les images des caméras et les tournées ; la **direction financière** pour les pesées facturées ; la **direction commerciale** pour les fichiers des clients ;
- **intendants des données** (appliquent les règles au quotidien : dictionnaire, contrôles de qualité, déclenchement des purges, recensement et nettoyage des copies dans les tableurs) : un référent par agence pour les données d'exploitation, coordonnés au siège (par exemple par le contrôleur de gestion de l'exploitation ou une personne de la DSI chargée des données) ;
- **dépositaires** (stockent, sécurisent, sauvegardent et exécutent les archivages et les suppressions décidés, sans décider de l'usage) : la **DSI** de M. CASTERMONT pour le logiciel métier et les dossiers partagés ; l'**éditeur du logiciel d'optimisation** et le **fournisseur des caméras** pour les données qu'ils hébergent, la DSI veillant à ce que leurs réglages de conservation appliquent les durées décidées ;
- **une instance** (comité des données, réuni chaque trimestre, présidé par un membre de la direction) arbitre les durées, les réutilisations et les définitions communes ; le délégué à la protection des données, s'il est désigné, est consulté sur les données personnelles, sans être propriétaire des données (F15 § 1).

**Réponses tolérées**
- Autres catégories traitées (pesées, images des caméras, fichiers des clients), si chaque étape est renseignée.
- Durées différentes, si elles sont justifiées par les usages de l'annexe (trois mois pour les réclamations et les litiges).
- Anonymisation ou agrégation des positions au-delà de trois mois au lieu de leur suppression, si les données gardées ne permettent plus de retrouver le chauffeur.
- Responsable des données de l'entreprise (*Chief Data Officer*) proposé pour coordonner les intendants, à titre illustratif.
- Présidente de QUENTREVAL proposée pour présider l'instance.

**Erreurs fréquentes**
- *Cycle de vie réduit à l'archivage* ou *durées fixées sans lien avec les usages de l'annexe*.
- *Conservation illimitée défendue « au cas où »* — contraire à une gestion du cycle de vie et au principe de conservation limitée.
- *DSI présentée comme propriétaire des données* : elle en est dépositaire ; *délégué à la protection des données présenté comme propriétaire ou responsable de la sécurité* (`ET-29`).
- *Gouvernance réduite à un outil ou à la seule conformité au RGPD*.
- *Analyse juridique* (fondement des traitements, droits des personnes, surveillance des salariés) ou *analyse des risques des caméras* — exclues par l'énoncé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données | création, stockage, usage, archivage, suppression | F07 § 8.4 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.6 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, conservation limitée, sécurité, en principe | `rgpd` ; F15 § 1 ; annexe 2.6 | en vigueur |

---

### 2.5 – Le tableau de bord du système d'information pour le comité de suivi (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », critique d'un reporting limité aux coûts et aux tickets, structure d'un tableau de bord du SI pour le comité de suivi et quatre indicateurs complets. Limites : aucune analyse d'écarts, aucun calcul de coûts complets, aucun calcul exigeant une calculatrice ; la politique de sécurité et le numérique responsable relèvent du dossier 3 ; la relation entre la DSI et le fonds relève du dossier 1.

**Annexes mobilisées** : annexe 2.5 (dépenses de 6,6 M€ en 2026 et 7,0 M€ en 2027, environ 2,9 % du chiffre d'affaires, par nature ; tickets reçus 9 600 puis 10 800, résolus 9 400 puis 10 500 ; interruptions du logiciel d'optimisation et de l'application embarquée vers 5 h, non mesurées, tournées sur papier ; aucun recensement des incidents de sécurité ni liste des risques ; aucun suivi des projets ; satisfaction jamais mesurée ; demande de Mme ROSTERVAL : tableau équilibré, cinq minutes, huit indicateurs au plus, cible et tendance, chaque comité trimestriel) ; annexe 1.1 (comité de suivi trimestriel, objectifs de « QUENTREVAL 2030 », 22 agences, 380 camions, DSI de 28 personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Reporting actuel apprécié avec les chiffres de l'annexe : moyens seulement, nombre de tickets ambigu, ni performance, ni risques, ni projets, ni cibles | 0,5 |
| 2 | Structure équilibrant performance, risques et coûts : perspectives, huit indicateurs au plus, cible, tendance et seuil d'alerte, responsable, rythme trimestriel, détail mensuel à la DSI | 0,5 |
| 3 | Quatre indicateurs complets (formule, source, fréquence, cible, axe), couvrant performance, risques et coûts, chacun relié à un constat de l'annexe (0,25 par indicateur) | 1 |

**Réponse attendue**

**Le reporting actuel** (0,5 pt) : un tableau de bord du SI est un **ensemble restreint d'indicateurs**, reliés aux objectifs, assortis de cibles, de seuils d'alerte et de responsables, présentés pour décider (F08 § 3 ; F09 § 4.1). La page actuelle n'en est pas un :
- elle ne mesure que des **moyens** : des dépenses par nature (7,0 M€ en 2027, environ 2,9 % du chiffre d'affaires) et des volumes de tickets, sans cible ni lien avec le plan ;
- le **nombre de tickets** est ambigu : une hausse de plus de 10 % (de 9 600 à 10 800) peut traduire plus de pannes ou plus d'usages ; il ne dit ni le délai de résolution ni la satisfaction, jamais mesurée ;
- elle ignore la **performance** qui compte pour l'exploitation : les interruptions au départ des camions, vers 5 h, ne sont ni comptées ni mesurées, et les tournées partent sur papier ;
- elle ignore les **risques** (aucun incident de sécurité recensé, aucune liste des risques) et l'**avancement des projets** de « QUENTREVAL 2030 ».
C'est un reporting de coûts, non un outil de pilotage : il ne répond pas à la question du fonds, « le SI tient-il et sert-il le plan ? » (F09 § 4.3).

**La structure du tableau de bord** (0,5 pt) : une page, **huit indicateurs au plus**, organisée selon les perspectives du tableau de bord prospectif appliqué au SI (F09 § 4.1), qui équilibrent :
- **coûts** (contribution à l'entreprise) : ce que coûte le SI rapporté à l'activité, et la part consacrée aux projets du plan ;
- **performance** (utilisateurs, excellence opérationnelle et orientation vers le futur) : disponibilité des applications critiques pour l'exploitation, résolution des demandes, satisfaction, avancement des projets du plan ;
- **risques** (excellence opérationnelle et gouvernance) : incidents de sécurité, traitement des risques majeurs.
Chaque indicateur porte sa **valeur, sa cible, sa tendance** (flèche sur quatre trimestres) et un **seuil d'alerte** (code couleur), avec un **responsable** et, en cas d'alerte, l'action décidée. Le tableau est présenté à **chaque comité de suivi trimestriel** ; la DSI suit chaque mois un tableau de pilotage plus détaillé, dont il est tiré.

Les axes des indicateurs ci-dessous reprennent ceux du tableau de bord prospectif (financier, client, processus, apprentissage) et, pour la liste des risques, l'axe de gouvernance.

**Quatre indicateurs** (1 pt, 0,25 par indicateur complet et justifié), parmi :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Constat de l'annexe 2.5 |
|---|---|---|---|---|---|---|
| processus | Disponibilité des applications critiques de la collecte | minutes de fonctionnement du logiciel d'optimisation et de l'application embarquée entre 4 h et 20 h / minutes prévues sur la même plage × 100 | supervision des applications et journal des incidents de la DSI | mensuelle, présentée chaque trimestre | au moins 99,5 % chaque mois et aucune tournée partie sur papier faute d'application | interruptions vers 5 h, non mesurées |
| client | Part des tickets résolus dans le délai convenu | tickets résolus dans le délai fixé pour leur priorité / tickets reçus × 100 | outil de gestion des tickets | mensuelle, présentée chaque trimestre | au moins 90 % fin 2028 | tickets comptés sans délai ni priorité |
| financier | Dépenses du SI rapportées au chiffre d'affaires | dépenses du SI des douze derniers mois / chiffre d'affaires des douze derniers mois × 100 | progiciel de gestion intégré | trimestrielle | au plus 3 % (environ 2,9 % en 2027) pendant la mise en œuvre du plan | dépenses présentées sans rapport à l'activité ni cible |
| processus | Nombre d'incidents de sécurité, dont incidents ayant arrêté la collecte ou exposé des données | nombre d'incidents de sécurité recensés sur le trimestre, dont nombre d'incidents ayant arrêté une agence ou exposé des données | registre des incidents de sécurité, à créer par la DSI | mensuelle, présentée chaque trimestre | tous les incidents recensés et analysés dès le troisième trimestre 2028 ; aucun incident ayant arrêté une agence plus d'une demi-journée | incidents non recensés |
| gouvernance | Part des risques majeurs du SI dotés d'un plan de traitement à jour | risques majeurs dotés d'un plan de traitement revu dans le trimestre / risques majeurs recensés × 100 | liste des risques du SI tenue par la DSI | trimestrielle | liste établie fin 2028 ; 100 % des risques majeurs traités ou acceptés par la direction en 2029 | aucune liste des risques |
| apprentissage | Part des projets du plan dont les jalons du trimestre sont tenus | projets du plan ayant atteint leurs jalons du trimestre / projets du plan en cours × 100 | portefeuille des projets de la DSI | trimestrielle | au moins 80 % | aucun suivi de l'avancement des projets |

Le nombre de tickets n'est pas retenu comme indicateur de performance : il devient un indicateur de suivi à la DSI, rapporté au nombre d'utilisateurs.

**Réponses tolérées**
- Autres indicateurs complets et reliés à l'annexe : satisfaction des utilisateurs des agences (note moyenne d'une enquête semestrielle), durée moyenne de rétablissement des applications critiques, part des dépenses du SI consacrées aux projets du plan, coût du SI par camion ou par client.
- Perspectives nommées comme les axes du tableau de bord prospectif (financier, clients, processus internes, apprentissage), si performance, risques et coûts sont couverts.
- Indicateur d'incidents classé en gouvernance, ou indicateur de projets classé en processus, si le choix est justifié.
- Un indicateur environnemental, social ou de gouvernance ajouté, au titre du reporting demandé par le fonds, s'il reste dans la limite de huit.

**Erreurs fréquentes**
- *Indicateurs génériques ou seulement techniques* (`ET-18`), *sans les cinq champs ni justification* ; ne pas distinguer performance et qualité du SI (`JUR-A02`).
- *Tableau de bord limité aux coûts*, ou *plus de huit indicateurs*, contre la demande de Mme ROSTERVAL.
- *Nombre de tickets présenté comme une mesure de la performance*.
- *Analyse d'écarts budgétaires* ou *coûts complets* — exclus par l'énoncé.
- *Constats cités sans les chiffres de l'annexe* (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord prospectif appliqué aux SI (*IT Balanced Scorecard*), Van Grembergen, 2001 | perspectives : contribution à l'entreprise, orientation vers les utilisateurs, excellence opérationnelle, orientation vers le futur | `van_grembergen_it_bsc` ; F09 § 4.1 | publié (modèle théorique) |
| Tableau de bord du SI, indicateurs à cinq champs, critique d'un reporting | structure, cibles, destinataires, revue | F09 § 4.1 à 4.3 ; F08 § 3 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La méthodologie de l'audit de la chaîne pesée – facturation | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2,5 |
| 3.2 Le registre distribué des matières recyclées | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) | 1 |
| 3.3 L'IA pour détecter et prévenir les risques, et son encadrement | `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ; `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3,5 |
| 3.4 Une politique de sécurité qui intègre les systèmes critiques | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3,5 |
| 3.5 Une gouvernance du SI orientée RSE et une stratégie de numérique responsable | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (audit du SI, registre distribué et base partagée, nature des outils d'IA, exigences de principe du RGPD, de l'AI Act et d'ISO/IEC 27001:2022, politique de sécurité du SI, gouvernance orientée RSE) environ 3 points (la moitié des items 3.1-1, 3.2-1, 3.3 a-1, 3.3 b-1, 3.3 b-2, 3.4 a-1 et 3.5 a-1) ; analyse des annexes et recommandations environ 11 points, soit environ 79 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – La méthodologie de l'audit de la chaîne pesée – facturation (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » (méthodologie complète : périmètre, objectifs, étapes, livrables, échéancier ; cartographie du processus audité ; risques par étape ; contrôles clés et manière de les tester). Limites : ni diagnostic rédigé, ni critères d'évaluation, ni facteurs de succès ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; aucun test technique de sécurité ; aucune méthode d'échantillonnage statistique.

**Annexes mobilisées** : annexe 3.1 (chaîne pesée – facturation, constats du service de facturation, note de Mme ESTARDIN) et annexe 1.1 (logiciel métier développé en 2009, ponts-bascules connectés des six centres, nombreux tableurs, comité de suivi trimestriel, chiffre d'affaires de 240 M€).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Audit du SI défini (examen indépendant et méthodique du SI au regard d'un référentiel, qui apprécie la maîtrise des risques et débouche sur des recommandations) ; périmètre (six centres et leurs ponts-bascules, logiciel métier pour les contrats, les pesées, la facturation et les avoirs, bons papier, tableur de répartition, agences) et objectifs (exactitude et intégrité des poids et des prix facturés, traçabilité des corrections, causes des réclamations et des avoirs) appliqués au cas | 0,5 |
| 2 | Cartographie du processus en étapes ordonnées, du prix du contrat et de la pesée à l'avoir, avec pour chaque étape l'acteur, l'outil et la donnée, et les ruptures (bon papier, export, tableur, ressaisie) | 0,5 |
| 3 | Risques évalués étape par étape (événement redouté, appréciation de sa probabilité et de sa gravité justifiée par un chiffre ou un fait de l'annexe) et étapes prioritaires pour le programme de travail (corrections de pesée, prix modifiés, répartition) | 0,5 |
| 4 | Trois contrôles clés à tester, chacun relié à un risque, avec la façon de le tester (conception, puis efficacité sur un échantillon de 2027 : extraction, rapprochement, réexécution, observation) | 0,5 |
| 5 | Étapes (cadrage, prise de connaissance, analyse des risques et programme de travail, tests, restitution contradictoire, suivi), livrables (lettre de mission, cartographie, programme de travail, feuilles de constats, rapport, note de synthèse, plan d'action) et calendrier tenant compte du ralentissement d'août et du comité de suivi du 28 septembre 2028 | 0,5 |

Un risque sans justification tirée de l'annexe ou un contrôle sans manière de le tester vaut au plus la moitié de sa part d'item.

**Réponse attendue**

*Audit du SI, périmètre et objectifs* (item 1). Un **audit du système d'information** est un examen **indépendant et méthodique** qui apprécie, au regard d'un **référentiel** (règles internes, contrats, bonnes pratiques de contrôle interne du SI, COBIT 2019 en appui), la manière dont le SI maîtrise ses risques (exactitude, intégrité, disponibilité, traçabilité, conformité) et qui débouche sur des **recommandations** (F10 § 1.1). Ici, c'est un **audit externe contractuel** (F10 § 1.1) : la présidente le confie à votre cabinet à la demande de la directrice financière, et la lettre de mission en fixe le périmètre et les livrables. Il est distinct de l'audit légal des comptes.
- **Objectifs** : établir si les **poids** et les **prix** facturés sont exacts et justifiés ; vérifier l'**intégrité** des pesées, du pont-bascule à la facture, et la **traçabilité** de toute correction ; expliquer le triplement des réclamations (300 en 2025, 900 en 2027) et des avoirs (0,8 M€ à 2,4 M€, environ 1 % du chiffre d'affaires) ; distinguer erreurs, manipulations possibles et défauts de la répartition ; recommander les contrôles à mettre en place.
- **Périmètre** : les six centres de tri et leurs ponts-bascules connectés, les pesées sur bons papier, le logiciel métier (contrats et prix, pesées et corrections, facturation, avoirs), les exports et le tableur de répartition du service de facturation, les agences qui saisissent les contrats, les prix et les avoirs ; les droits d'accès et la gestion des changements du logiciel métier pour ces fonctions. **Exclus** : les comptes, la qualité du référentiel des conteneurs et les autres processus ; période examinée : 2027 et début 2028.

*Cartographie du processus* (item 2).

| Étape | Acteur | Outil | Donnée produite | Rupture ou faiblesse |
|---|---|---|---|---|
| 1. Prix à la tonne du contrat | commercial, puis assistante d'agence | outil de gestion de la relation client, puis logiciel métier | prix par matière | ressaisie ; prix modifiable par l'agence sans validation |
| 2. Pesée à l'entrée (et à la sortie, pour la tare) | agent d'accueil | pont-bascule connecté → logiciel métier | pesée (camion, date, heure, poids) | pesée rattachée au camion, non au client |
| 2 bis. Pesée en cas de panne | agent d'accueil, puis assistante d'agence | bon papier, puis saisie | pesée saisie à la main | environ 4 500 pesées en 2027 ; bons non conservés |
| 3. Correction d'une pesée | toute personne des agences et des centres | logiciel métier | poids corrigé | environ 6 000 corrections ; dernière valeur seule, sans auteur ni motif |
| 4. Répartition du poids entre les clients | service de facturation (quatre personnes, dix jours par mois) | exports du logiciel métier → tableur | poids par client | formules recopiées, non documentées ; passages manquants répartis « à l'estime » |
| 5. Facturation mensuelle | service de facturation | logiciel métier | facture au poids | dépend des étapes 1 à 4 |
| 6. Réclamation et avoir | assistante d'agence, responsable d'agence | logiciel métier | avoir | aucun rapprochement avec les pesées corrigées et les prix modifiés |

*Évaluation des risques* (item 3).

| Étape | Risque (événement redouté) | Probabilité | Gravité | Priorité |
|---|---|---|---|---|
| 1 | prix modifié par erreur ou par complaisance, facturé sans être conforme au contrat | forte : 1 200 modifications en 2027, sans validation ni revue | forte : touche toutes les factures du client jusqu'à détection | 1 |
| 2 | pesée fausse ou non transmise (pont-bascule déréglé, transmission interrompue) | faible à moyenne : pesée automatique, mais 45 jours de panne en 2027 | forte : toute la facturation au poids en dépend | 2 |
| 2 bis | pesée perdue, mal saisie ou inventée pendant une panne | moyenne : 45 jours de panne, 4 500 pesées, bons détruits | moyenne : 3 % des pesées environ, mais aucune preuve | 2 |
| 3 | poids modifié sans justification, erreur ou fraude indétectable | forte : 6 000 corrections, accès ouvert à tous, aucune trace | forte : intégrité de la donnée facturée, contestations impossibles à trancher | 1 |
| 4 | répartition fausse entre les clients (formule erronée, passage manquant) | forte : tableur recopié chaque mois, répartition « à l'estime » | forte : chaque client facturé au poids d'un autre ; source probable des réclamations | 1 |
| 5 | facture calculée sur un prix ou un poids erroné issu des étapes 1 à 4 | forte : l'annexe ne décrit aucun contrôle de cohérence avant l'envoi (poids facturé égal au poids pesé) | forte : 900 réclamations en 2027 | 2 |
| 6 | avoir injustifié, ou cause réelle de l'erreur jamais corrigée | moyenne : avoirs validés par l'agence, sans analyse | moyenne : 2,4 M€ en 2027, en hausse | 2 |

Les étapes 1, 3 et 4 concentrent le programme de travail : elles sont à la fois les plus ouvertes (droits larges, absence de trace, tableur) et les plus susceptibles d'expliquer le triplement des réclamations.

*Trois contrôles clés à tester* (item 4).
- **C1 – Les corrections de pesée sont autorisées, motivées et tracées** (risque de l'étape 3). Conception : vérifier dans le logiciel métier qui détient le droit de corriger, si l'ancienne valeur, l'auteur et le motif sont conservés, si une correction au-delà d'un seuil exige une validation. Efficacité : extraire les pesées corrigées de 2027 et, sur un échantillon, rapprocher le poids facturé du poids transmis par le pont-bascule (si le pont-bascule ou son fabricant en garde un journal) et de la justification disponible ; l'absence de trace est en elle-même un constat.
- **C2 – Toute modification de prix est validée par une autre personne que celle qui la saisit et revue périodiquement** (risque de l'étape 1, séparation des tâches : F10 § 3.1). Conception : matrice des droits du logiciel métier, procédure de validation. Efficacité : extraire les 1 200 modifications de 2027 et, sur un échantillon, comparer le prix facturé au prix du contrat signé dans l'outil de gestion de la relation client ; repérer les clients dont le prix a varié plusieurs fois et les auteurs les plus fréquents.
- **C3 – La répartition est exhaustive et exacte** (risque de l'étape 4). Conception : règle de répartition écrite, totaux de contrôle (poids réparti = poids pesé, chaque pesée répartie une fois). Efficacité : **réexécuter** la répartition d'un échantillon de camions et de mois à partir des exports, comparer au tableur ; recenser les camions répartis « à l'estime » ; rapprocher les réclamations de 2027 de ces cas.

D'autres contrôles sont acceptés (conservation et double contrôle des pesées sur bons, analyse des avoirs par cause).

*Étapes, livrables et calendrier* (item 5).

| Étape | Période | Livrable |
|---|---|---|
| 1. Cadrage | semaine du 5 juin 2028 | lettre de mission (objectifs, périmètre, référentiel, équipe d'auditeurs SI et métier, accès aux données, calendrier) ; réunion de lancement avec Mme ESTARDIN, M. CASTERMONT et le responsable des centres de tri |
| 2. Prise de connaissance | juin | cartographie du processus et des flux, inventaire des droits du logiciel métier ; entretiens en agence et dans deux centres, observation de pesées |
| 3. Analyse des risques et programme de travail | fin juin | cartographie des risques et programme de travail validés par la directrice financière |
| 4. Tests | juillet (sur place), août (exploitation des extractions au cabinet, les centres tournant au ralenti) | dossier de travail, feuilles de constats (constat, cause, risque, recommandation) |
| 5. Restitution contradictoire | début septembre, puis mi-septembre | projets de constats validés avec les audités ; rapport détaillé et note de synthèse |
| 6. Présentation | comité de suivi du 28 septembre 2028 | note de synthèse et plan d'action priorisé (responsable, échéance) |
| 7. Suivi | début 2029 | audit de suivi de la mise en œuvre du plan d'action |

**Réponses tolérées**
- Référentiel présenté autrement (COBIT 2019 pour la gouvernance, ISO/IEC 27001:2022 pour la gestion des accès), s'il est distingué des règles internes de QUENTREVAL.
- Cartographie présentée en schéma (format libre, BPMN admis) plutôt qu'en tableau, si les acteurs, les outils et les ruptures sont lisibles.
- Autres contrôles clés tirés de l'annexe et testables (pesées sur bons, avoirs).
- Calendrier découpé autrement, s'il tient dans la période et prévoit la restitution contradictoire.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, livrables ou échéancier oubliés (`JUR-A01`) ; *démarche récitée sans application* aux étapes et aux chiffres de l'annexe (`JUR-T01`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou analyse comptable des avoirs (`ET-34`).
- *Diagnostic rédigé ou recommandations détaillées* à la place de la méthodologie demandée ; *tests techniques de sécurité* proposés comme diligences (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, démarche et livrables | cadrage, prise de connaissance, analyse des risques, programme de travail, collecte et évaluation, restitution, suivi | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôles du SI, séparation des tâches, piste d'audit | contrôles applicatifs et généraux ; validation par une autre personne ; journal des modifications | F10 § 2, § 3.1 et § 3.2 | notion de cours |
| COBIT 2019 | référentiel de gouvernance et de management de l'informatique, mobilisable en appui | `cobit_2019` ; F10 § 2 | en vigueur |

---

### 3.2 – Le registre distribué des matières recyclées (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » (registre partagé et synchronisé, blocs chaînés par empreintes, nœuds, consensus, registre à permission ; distinction avec une base de données partagée). Limites : ni valeur ajoutée ni coûts d'un projet comparés à une solution centralisée, ni typologie des applications ; aucun développement, aucun contrat intelligent, aucun cryptoactif.

**Annexes mobilisées** : annexe 3.2 (besoin de VIRMALDE, registre proposé), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (vente de matières recyclées aux industriels, troisième objectif de « QUENTREVAL 2030 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Fonctionnement expliqué et appliqué : registre copié dans les quatre nœuds des participants identifiés (à permission), inscriptions regroupées en blocs, chaque bloc portant l'empreinte du précédent, ajout par consensus de trois nœuds sur quatre, sans calcul intensif ; correction par nouvelle inscription ; distinction avec une base de données partagée, tenue par un administrateur qui peut modifier les données | 0,5 |
| 2 | Promesse nuancée : le registre garantit l'intégrité et l'antériorité des inscriptions, non la justesse des données saisies (tonnage repris de pesées contestées, qualité estimée à l'œil, 120 lots contestés) ni la correspondance entre l'inscription et le lot physique ; consensus entre quatre participants seulement ; noms des clients producteurs à ne pas inscrire ; conclusion pour le comité de direction | 0,5 |

**Réponse attendue**

*Le fonctionnement* (item 1). Le dispositif proposé est un **registre distribué** au sens d'ISO 22739:2024, qui en fixe le vocabulaire sans fixer d'exigences (annexe 3.6) :
- **nœuds** : chacun des quatre participants (VIRMALDE, QUENTREVAL et les deux autres recycleurs) tient un nœud qui conserve une **copie complète** du registre : il n'y a pas d'exemplaire central ;
- **à permission** : seuls ces quatre participants, identifiés, lisent et écrivent ; c'est un registre de consortium, et non une chaîne publique ouverte à tous (F11 § 1) ;
- **blocs et empreintes** : les inscriptions d'une heure (lots de carton et de papier : centre, date, matière, tonnage, qualité, origine) sont regroupées dans un **bloc** ; chaque bloc contient l'**empreinte** du bloc précédent, une valeur courte calculée à partir de son contenu, que toute modification change ; modifier une inscription passée changerait l'empreinte et romprait la chaîne, ce que les autres nœuds verraient aussitôt ;
- **consensus** : un bloc n'est ajouté que si **trois nœuds sur quatre** le valident ; la règle est fondée sur l'identité des participants et non sur un calcul coûteux, d'où une consommation faible ;
- **ajout seul** : une erreur ne s'efface pas, elle se corrige par une nouvelle inscription, ce qui garde l'historique.

Une **base de données partagée** serait tenue par un **administrateur** (VIRMALDE, par exemple), qui pourrait corriger ou supprimer des données ; les autres devraient lui faire confiance. Le registre distribué organise la confiance entre des acteurs qui ne se font pas spontanément confiance (un client et ses fournisseurs, des recycleurs concurrents), au prix de la performance et de la gouvernance du consortium (F11 § 1).

*Nuancer « infalsifiable »* (item 2). Le registre rend une inscription **pratiquement inaltérable après son ajout** et en prouve la date ; il ne rend pas la traçabilité infalsifiable :
- **la donnée saisie n'est pas garantie** (problème de l'« oracle » : F11 § 2.1 et § 2.3) : le tonnage est repris des pesées du logiciel métier, que l'on sait corriger sans trace ; la qualité est un taux d'impuretés **estimé à l'œil** ; VIRMALDE a contesté 120 lots en 2027 : une erreur inscrite devient une erreur durable ;
- **le lien avec le lot physique** dépend d'un identifiant porté par la balle et des contrôles au chargement : rien n'empêche d'inscrire un lot sous une autre origine ;
- **le consensus entre quatre participants** suppose qu'ils ne s'entendent pas : trois d'entre eux pourraient valider ensemble des inscriptions fausses ; les règles d'admission, de validation et de sortie restent à écrire ; la sécurité des comptes et des clés de chaque participant conditionne l'ensemble ;
- **les données commerciales et, le cas échéant, personnelles** : le nom des clients producteurs, que souhaite VIRMALDE, exposerait la clientèle de QUENTREVAL à deux recycleurs concurrents et ne pourrait plus être effacé. Si le producteur est un commerçant en nom propre, ou si le nom d'un contact est inscrit, ce serait en outre une donnée personnelle inaltérable, contraire aux principes de minimisation et de durée limitée (annexe 3.6). Le type de producteurs suffit.

**Conclusion pour le comité de direction** : le registre peut servir le troisième objectif de « QUENTREVAL 2030 » en offrant une preuve partagée et datée de chaque lot, à condition de **fiabiliser d'abord les données saisies** (pesées tracées, contrôle qualité mesuré), de fixer la **gouvernance du consortium** et de n'inscrire **aucun nom de client**. « Infalsifiable » qualifie l'enregistrement, pas la réalité qu'il décrit.

**Réponses tolérées**
- Mention de la signature des inscriptions par la clé privée de chaque participant, ou de l'horodatage, sans détail cryptographique.
- Mention de l'empreinte d'un document (bon de pesée, certificat de qualité) inscrite à la place du document lui-même.
- Comparaison brève avec une chaîne publique, si elle reste au service de l'explication.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la vérité des données saisies (`ET-08`).
- *ISO 22739 présentée comme une norme d'exigences* ; *développement technique*, jetons ou cryptoactifs — non attendus (`JUR-T07`).
- *Fonctionnement récité sans application* aux quatre participants et à la règle des trois nœuds sur quatre (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué | nœuds, blocs, empreintes, consensus, registre à permission, distinction avec une base partagée | F11 § 1 | notion de cours |
| Traçabilité et limites | oracle, gouvernance du consortium, données personnelles dans un registre inaltérable | F11 § 2.1 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation et durée limitée, si une personne physique est identifiable | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – L'IA pour détecter et prévenir les risques, et son encadrement (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (détection d'écarts par vision, alertes, maintenance prédictive ; fausses alertes, non-détections, biais des données d'apprentissage, explicabilité, contrôle humain) ; `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (exigences de principe du RGPD, de l'AI Act et d'ISO/IEC 27001:2022, distinction entre règlement et norme, mesures qui en découlent). Limites : aucun développement d'apprentissage automatique ; aucune analyse juridique ; aucun droit du travail ni de la surveillance des salariés au-delà du principe ; aucun système d'IA à classer au-delà de ce qu'indique l'annexe 3.6 ; ni tarification, ni détection de faux.

**Annexes mobilisées** : annexe 3.3 (note de M. DESCARVIL, tests, option de l'éditeur, position de Mme LARQUEMIN), annexe 3.6 (RGPD, AI Act, ISO/IEC 27001:2022) et annexe 1.1 (380 camions, chaîne de tri automatisée du principal centre, 700 chauffeurs et équipiers, premier, deuxième et quatrième objectifs de « QUENTREVAL 2030 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Outils situés comme de l'apprentissage automatique (vision et prédiction à partir de données, et non IA générative) ; apport pour les erreurs de tri apprécié avec les chiffres du test (1 500 conteneurs signalés sur environ 30 000, 8 alertes vérifiées sur 10 justes, erreurs divisées par deux chez les 40 clients avertis), relié aux balles déclassées (8 %) et au premier objectif | 0,5 |
| a-2 | Apport pour la conduite à risque apprécié (alerte sur des comportements précurseurs, prévention des 70 accidents annuels ; 240 alertes, un tiers injustifiées ; aucun accident des dix camions au premier trimestre 2028 contre deux un an plus tôt, sans valeur de preuve) | 0,5 |
| a-3 | Apport de la maintenance prédictive apprécié (6 arrêts sur 9 de la chaîne annoncés deux à cinq jours à l'avance, 20 alertes sans suite ; 900 pannes de camions et 300 heures d'arrêt de la chaîne en 2027 ; intervention planifiée plutôt que subie ; extension aux camions freinée par un historique sur papier) | 0,5 |
| a-4 | Trois limites justifiées par l'annexe (fausses alertes et non-détections ; données d'apprentissage incomplètes ou non représentatives, conditions de nuit et de pluie ; corrélation présentée comme une preuve ; surveillance permanente et acceptabilité ; opacité des alertes et dépendance envers l'éditeur), et refus de l'idée d'une IA infaillible | 0,5 |
| b-1 | Exigences de principe du RGPD appliquées aux caméras (finalités déterminées, minimisation pour les passants, les plaques et la cabine, durée limitée au lieu de douze mois par défaut, information des chauffeurs et des personnes filmées, sécurité et accès limités, protection dès la conception, contrat avec l'éditeur qui stocke les images, rôle de la déléguée) | 0,5 |
| b-2 | Exigences de principe de l'AI Act (approche par les risques ; option d'analyse du stress et de la colère des chauffeurs écartée, la reconnaissance des émotions sur le lieu de travail figurant parmi les pratiques interdites ; maîtrise de l'IA du personnel des agences) et d'ISO/IEC 27001:2022 (norme volontaire de management de la sécurité : appréciation des risques, contrôle des accès, journalisation, cryptographie, relations avec les fournisseurs), règlement et norme distingués | 0,5 |
| b-3 | Deux mesures qui découlent de ces exigences, précises et applicables avant la généralisation (par exemple floutage à la source des passants et des plaques, caméra de cabine limitée aux événements, conservation courte ; accès nominatifs et journalisés, contrat avec l'éditeur, alerte vérifiée par une personne formée avant toute transmission) | 0,5 |

**Réponse attendue**

*a) Les apports de l'IA pour détecter et prévenir les risques.*

Les deux outils relèvent de l'**apprentissage automatique** : l'un reconnaît dans des images des situations apprises (déchet indésirable, comportement de conduite), l'autre prédit une panne à partir de mesures ; aucun ne relève de l'**IA générative**, qui produit des contenus (F13 § 1). Leur intérêt est de **surveiller en continu** ce qu'aucune équipe ne pourrait observer (des dizaines de milliers de levées, des vibrations en permanence) et d'**alerter avant le dommage**.

| Risque | Apport (annexe 3.3) | Appréciation |
|---|---|---|
| **Erreurs de tri des clients** (item a-1) | environ 30 000 conteneurs vidés, **1 500** signalés mal triés ; sur 500 alertes vérifiées, **400 justes** (8 sur 10) ; les **40 clients** avertis par une photographie ont fait **deux fois moins d'erreurs** le mois suivant | l'outil transforme un constat tardif au centre de tri (8 % des balles de carton et de plastique déclassées) en **prévention chez le client**, photographie à l'appui ; il sert le premier objectif (valorisation, vente de matières de qualité) ; mais on ignore combien de conteneurs mal triés échappent à l'outil |
| **Conduite à risque** (item a-2) | **240 alertes** (freinage brusque, téléphone en main, distance trop courte), dont environ **un tiers injustifiées** ; aucun accident des dix camions au premier trimestre 2028, contre **deux** un an plus tôt | l'outil repère des **comportements précurseurs** d'accidents (environ 70 accidents matériels en 2027, dont la moitié en manœuvre) et permet un accompagnement des chauffeurs ; l'absence d'accident sur dix camions et trois mois ne prouve rien : l'effectif est trop petit et d'autres causes sont possibles |
| **Pannes des camions et de la chaîne** (item a-3) | sur la chaîne de tri, **6 des 9 arrêts imprévus** annoncés deux à cinq jours à l'avance ; **20 alertes sans suite** | l'intervention devient **planifiée**, hors des heures de production, au lieu d'être subie (40 arrêts et environ 300 heures en 2027) : apport réel pour le deuxième objectif (productivité des centres) ; pour les camions (environ 900 pannes d'une journée), l'outil manque de données fiables : l'historique est noté sur papier dans la moitié des agences |

*Trois limites* (item a-4) :
- **des erreurs dans les deux sens** : 2 alertes vérifiées sur 10 sont fausses pour le tri (sacs opaques, pluie, nuit), un tiers pour la conduite, 20 alertes sans suite pour la chaîne ; à l'inverse, les non-détections ne sont pas mesurées (conteneurs mal triés non signalés, 3 arrêts sur 9 non annoncés) ; à l'échelle de 380 camions, le volume d'alertes à vérifier serait considérable, et les chefs d'équipe transmettent déjà certaines alertes aux clients sans les vérifier ;
- **des données d'apprentissage incomplètes ou non représentatives** : conditions de nuit et de pluie mal reconnues ; historique des pannes de camions sur papier ; un modèle n'est pas meilleur que les données qui l'ont formé (biais) ;
- **une corrélation lue comme une causalité** : la baisse des erreurs chez 40 clients et l'absence d'accident sur dix camions peuvent tenir à d'autres causes (saison, attention portée par le test lui-même) ;
- **la surveillance et l'acceptabilité** : la caméra de cabine filme le chauffeur toute la journée ; 150 chauffeurs ont signé une pétition ; un outil rejeté sera contourné ;
- **l'opacité et la dépendance** : une alerte ne dit pas pourquoi elle est émise ; les images et les modèles sont chez l'éditeur.

L'affirmation de la note, « l'IA ne se trompe pas », est **fausse** : l'IA détecte et alerte, elle ne décide pas ; elle exige un **contrôle humain** et une mesure continue de ses erreurs (F13 § 3 et § 4).

*b) Les exigences qui encadrent les caméras embarquées et deux mesures.*

**RGPD** (item b-1 ; annexe 3.6 ; F15 § 1, § 4 et § 5). Les images des chauffeurs, des passants et des plaques sont des **données personnelles**. En principe : **finalités déterminées** (prévenir les erreurs de tri et les accidents, pas surveiller la productivité des chauffeurs) ; **minimisation** (les passants, les plaques et l'intérieur des cours ne sont pas utiles ; la cabine n'a pas à être filmée toute la journée) ; **durée de conservation limitée**, fixée par QUENTREVAL et non laissée à douze mois par défaut ; **information** des chauffeurs (aujourd'hui une information orale la veille) et des personnes filmées ; **sécurité** (huit personnes voient tout, sans trace) ; **protection des données dès la conception**, avant de généraliser ; **contrat** avec l'éditeur, qui stocke les images pour le compte de QUENTREVAL et ne doit pas en faire un autre usage ; **délégué à la protection des données** consulté, comme le fait Mme LARQUEMIN.

**AI Act et ISO/IEC 27001:2022** (item b-2). L'**AI Act** est un **règlement** européen fondé sur une **approche par les risques** (annexe 3.6 ; F13 § 5) :
- depuis le 2 février 2025, la **reconnaissance des émotions sur le lieu de travail** figure parmi les **pratiques interdites** : l'option de l'éditeur, qui analyserait le visage du chauffeur pour repérer son stress ou sa colère, est à **écarter** ;
- depuis la même date, QUENTREVAL doit assurer un niveau suffisant de **maîtrise de l'IA** de son personnel : les chefs d'équipe qui reçoivent les alertes n'ont reçu aucune formation et en transmettent certaines sans les vérifier.

**ISO/IEC 27001:2022** est une **norme** internationale **volontaire**, et non un règlement : elle fixe les exigences d'un système de management de la sécurité de l'information fondé sur l'**appréciation des risques** ; ses mesures couvrent le **contrôle des accès** (huit personnes voient toutes les images), la **journalisation** (aucune trace des consultations), la **cryptographie** (images stockées et transmises) et les **relations avec les fournisseurs** (l'éditeur qui stocke les images : exigences de sécurité dans le contrat). Elle ne crée aucune obligation légale ; elle donne une méthode pour traiter ces risques.

**Deux mesures à prendre avant toute généralisation** (item b-3) :
1. **Des caméras sobres en données dès la conception** : floutage à la source des passants, des plaques et des cours ; caméra de cabine déclenchée par un événement de conduite et non en continu, ou supprimée ; conservation courte fixée par QUENTREVAL (quelques semaines, sauf alerte confirmée) ; information écrite des chauffeurs avant le déploiement et signalétique sur les camions ; option d'analyse des émotions refusée ; avis de la déléguée à la protection des données.
2. **Des accès maîtrisés et un contrôle humain** : accès nominatifs aux images limités à quelques personnes habilitées, consultations journalisées et revues ; contrat avec l'éditeur qui encadre le traitement, la sécurité, la localisation et la suppression des images ; chaque alerte vérifiée par une personne **formée** avant toute transmission à un client ou tout échange avec un chauffeur ; mesure suivie des fausses alertes et des non-détections avant d'étendre le test.

**Réponses tolérées**
- Mention d'une analyse d'impact relative à la protection des données, en principe, sans la conduire.
- Mention, en principe, que l'outil qui signale le comportement des chauffeurs touche à l'évaluation des salariés, visée par les règles du haut risque applicables depuis le 2 décembre 2027 (annexe 3.6), d'où un contrôle humain et une information renforcés, sans classement détaillé : valorisée dans l'item b-2 au même titre que l'option d'analyse des émotions écartée.
- Mention de l'obligation de transparence de l'AI Act, si le candidat précise qu'elle vise les systèmes qui interagissent avec des personnes et que l'information des chauffeurs découle ici surtout du RGPD.
- Autres mesures découlant des exigences présentées (charte d'usage des images, comité d'éthique de l'IA, association des chauffeurs au test).
- Apports présentés sous la forme d'un tableau risque par risque, si les chiffres des tests sont exploités.

**Erreurs fréquentes**
- *IA présentée comme infaillible*, ou apports sans limites (`ET-19`) ; *apprentissage automatique confondu avec l'IA générative* (`ET-09`) ; *corrélation présentée comme une causalité* (`ET-26`).
- *Règlement, norme et solution confondus* : ISO/IEC 27001 présentée comme une obligation légale, l'AI Act comme une norme (`JUR-S06`, `ET-01`).
- *Analyse juridique*, droit du travail, base légale ou classement des systèmes au-delà de l'annexe — non attendus (`JUR-T07`) ; *développement d'un modèle* (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Intelligence artificielle | apprentissage automatique et IA générative ; détection ; biais, fausses alertes, dépendance ; contrôle humain ; maîtrise de l'IA | F13 § 1 à § 4 | notion de cours |
| AI Act | approche par les risques ; pratiques interdites et maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026 ; haut risque de l'annexe III depuis le 02/12/2027, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.1 et § 5.2 | en vigueur, application échelonnée |
| RGPD | finalités, minimisation, durée limitée, information, sécurité, protection dès la conception, contrat avec le prestataire, délégué | `rgpd` ; F15 § 1, § 4 et § 5 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; accès, journalisation, cryptographie, fournisseurs | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.4 – Une politique de sécurité qui intègre les systèmes critiques (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » (politique de sécurité : objectifs, périmètre, principes, organisation ; identification et gouvernance des systèmes critiques, y compris industriels et confiés à des prestataires ; pilotage, cellule de crise, exercices, indicateurs). Limites : ni cotation de risques sur une échelle, ni sécurité des bâtiments, ni architecture de confiance détaillée ; aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de reconnaissance formelle d'une norme ; NIS 2 non mobilisée.

**Annexes mobilisées** : annexe 3.4 (récit de M. GASPELLE, constats du cabinet, arrêt supportable des systèmes, demande de Mme ROSTERVAL), annexe 3.6 (ISO/IEC 27001:2022, ISO 22301:2019) et annexe 1.1 (systèmes de QUENTREVAL, comité de suivi trimestriel, quatrième objectif de « QUENTREVAL 2030 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction qui fixe, à partir des risques, les objectifs, le périmètre, les principes, l'organisation et les règles de sécurité, décliné en charte et en procédures) ; situation de QUENTREVAL appréciée (aucune politique écrite, responsable de la sécurité à 20 % et subordonné aux infrastructures, systèmes des centres hors de la DSI, accès permanents des prestataires) | 0,5 |
| a-2 | Systèmes critiques identifiés et justifiés par l'arrêt supportable et les conséquences (pilotage de la chaîne de tri, ponts-bascules, logiciel d'optimisation des tournées et application embarquée, logiciel métier), distingués des systèmes non critiques (PGI, portail, gestion de la relation client) ; dépendance envers les fabricants relevée | 0,5 |
| a-3 | Objectifs (disponibilité des systèmes de production, intégrité des pesées et des configurations, confidentialité, traçabilité, reliés au quatrième objectif) et périmètre (tout le SI, y compris les systèmes industriels des centres, les services en mode SaaS, les prestataires et leurs accès) | 0,5 |
| a-4 | Principes appliqués au cas : inventaire des systèmes critiques avec un propriétaire ; accès des prestataires nominatifs, autorisés, limités dans le temps et tracés ; mises à jour des systèmes critiques planifiées, validées et réversibles, configuration sauvegardée par QUENTREVAL ; cloisonnement des systèmes industriels ; procédures de secours écrites ; exigences de sécurité dans les contrats ; gestion des incidents ; sensibilisation | 0,5 |
| b-1 | Instances et rôles : présidente et comité de direction qui approuvent et arbitrent ; responsable de la sécurité du SI renforcé, rattaché à la présidence et indépendant de l'exploitation ; comité de sécurité ; propriétaires métier des systèmes critiques ; DSI, déléguée à la protection des données, prestataires ; compte rendu au comité de suivi du fonds | 0,5 |
| b-2 | Résilience organisationnelle : cellule de crise (composition, déclenchement, interlocuteur unique du fabricant, communication aux clients et aux industriels) ; procédures de secours écrites et testées ; exercice sur table annuel à partir du scénario de février 2028 ; retours d'expérience ; ISO 22301:2019 en principe | 0,5 |
| b-3 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés à la politique et aux systèmes critiques | 0,5 |

**Réponse attendue**

*a) La politique de sécurité qui intègre les systèmes critiques.*

**Définition et situation** (item a-1). Une **politique de sécurité du système d'information** est le document de référence, **approuvé par la direction**, qui fixe, à partir de l'analyse des risques, les **objectifs** de sécurité, le **périmètre**, les **principes**, l'**organisation** (rôles et responsabilités) et le **dispositif de contrôle** ; elle se décline en charte opposable aux utilisateurs et en procédures (F12 § 1). QUENTREVAL n'en a pas : quelques notes de la DSI, ignorées des centres ; un responsable de la sécurité qui y consacre **20 %** de son temps et dépend du responsable des infrastructures, donc de ceux qu'il devrait contrôler ; des systèmes de production gérés **hors de la DSI**, qui n'en tient pas la liste ; **cinq prestataires** dotés d'un accès permanent, non nominatif et non tracé. L'arrêt de février 2028 en est la conséquence directe : une mise à jour installée à distance, sans prévenir, par un compte partagé, et une configuration de secours vieille de trois ans détenue par le seul fabricant (attaque ou erreur par la chaîne d'approvisionnement : F12 § 5).

**Les systèmes critiques** (item a-2). Est critique un système dont l'arrêt, au-delà d'une durée courte, arrête l'activité ou cause un dommage grave :

| Système | Pourquoi il est critique (annexes 3.4 et 3.1) |
|---|---|
| Système de pilotage de la chaîne de tri | une journée d'arrêt supportable ; environ un cinquième des tonnages ; février 2028 : deux jours d'arrêt, 1 000 tonnes accumulées, 60 camions détournés, pénalités, environ 250 k€ ; entièrement dépendant du fabricant |
| Ponts-bascules connectés | quelques heures ; sans pesée, ni facturation au poids (environ 5 000 clients) ni suivi des tonnages ; trois jours d'arrêt en mars 2028 ; procédure sur bons improvisée |
| Logiciel d'optimisation des tournées et application embarquée | deux heures ; sans eux, les tournées de 5 h ne partent pas : toute la collecte s'arrête |
| Logiciel métier | une journée ; ordres de collecte, pesées enregistrées, facturation |

Le PGI, le portail des clients et l'outil de gestion de la relation client supportent plusieurs jours d'arrêt : ils restent dans la politique, sans le même niveau d'exigence. Deux des quatre systèmes critiques sont des **systèmes industriels** gérés hors de la DSI, qui n'en tient pas la liste, et qui dépendent entièrement de leurs **fabricants** : la politique doit d'abord combler cet angle mort.

**Objectifs et périmètre** (item a-3).
- **Objectifs** : la **disponibilité** des systèmes de production (tri, pesée, tournées) ; l'**intégrité** des pesées, des prix et des configurations ; la **confidentialité** des données des clients et des images ; la **traçabilité** de toute intervention, en particulier celles des prestataires. Ils traduisent le quatrième objectif de « QUENTREVAL 2030 » : sécuriser l'exploitation.
- **Périmètre** : tout le SI, et pas seulement celui de la DSI : siège, 22 agences, six centres et leurs **systèmes industriels** (pilotage de la chaîne, ponts-bascules), camions et tablettes, services en mode SaaS, données hébergées, **prestataires** et fabricants qui interviennent à distance.

**Principes** (item a-4).
1. Politique **approuvée par la présidente**, fondée sur l'analyse des risques et **revue chaque année** et après tout incident majeur.
2. **Inventaire des systèmes critiques**, chacun doté d'un **propriétaire métier** (le responsable des centres de tri pour la chaîne et les ponts-bascules) et d'une durée d'arrêt supportable.
3. **Accès des prestataires** : aucun accès permanent ; accès **nominatif**, ouvert sur **autorisation** pour une intervention, limité dans le temps, protégé par une authentification forte et **tracé** ; moindre privilège.
4. **Gestion des changements** : toute mise à jour d'un système critique est annoncée, planifiée hors production, validée par son propriétaire, précédée d'une **sauvegarde de la configuration détenue par QUENTREVAL** et réversible.
5. **Cloisonnement** des systèmes industriels du reste du réseau, en principe, sans paramétrage détaillé.
6. **Continuité** : procédures de secours écrites (pesées sur bons conservés, tournées sur papier), sauvegardes testées.
7. **Exigences de sécurité dans les contrats** des fabricants et prestataires (accès, mises à jour, configuration, délai d'intervention), en principe.
8. **Gestion des incidents** et **sensibilisation** des personnels des centres et des agences ; déclinaison en charte et en procédures.

ISO/IEC 27001:2022 peut servir de cadre de référence en principe (engagement de la direction, appréciation et traitement des risques, inventaire des actifs, gestion des changements, relations avec les fournisseurs : annexe 3.6), sans viser de reconnaissance formelle.

*b) Pilotage et résilience organisationnelle.*

**Instances et rôles** (item b-1).
- **Présidente et comité de direction** : approuvent la politique, arbitrent les moyens, reçoivent un tableau de bord de sécurité ; un compte rendu est présenté au **comité de suivi** trimestriel, ce qui répond à Mme ROSTERVAL (quels systèmes, qui en répond, comment réagir).
- **Responsable de la sécurité du SI** : poste renforcé (à temps plein ou presque), **rattaché à la présidence** et non aux infrastructures, pour éviter d'être juge et partie ; il rédige et pilote la politique, tient l'inventaire des systèmes critiques et le registre des accès des prestataires, suit les incidents (F12 § 1 ; `ET-15`).
- **Comité de sécurité** trimestriel : responsable de la sécurité, DSI, responsable des centres de tri, direction de l'exploitation, direction financière, déléguée à la protection des données, responsable qualité-sécurité-environnement.
- **Propriétaires métier** des systèmes critiques : responsables de leur disponibilité, de l'autorisation des interventions et des procédures de secours.
- **DSI** : met en œuvre les mesures, y compris pour les systèmes industriels désormais inventoriés ; **prestataires** : engagements contractuels et interlocuteur désigné.

**Cellule de crise et exercices** (item b-2).
- **Cellule de crise** : déclenchée par le propriétaire ou le responsable de la sécurité dès qu'un système critique dépasse la moitié de son arrêt supportable ; composée de la présidente (ou de son représentant), du responsable de la sécurité, du DSI, du responsable des centres de tri, de la direction de l'exploitation, de la direction financière et d'un responsable de la communication ; **un interlocuteur unique** pour le fabricant (au lieu de cinq appels), décisions consignées dans un journal, **communication** aux clients et aux industriels avant qu'ils ne l'apprennent par d'autres, comme la présidente l'a appris par un client.
- **Continuité** : procédures de secours **écrites et testées** pour chaque système critique (mode dégradé du PCA), plan de reprise avec la configuration à restaurer (PRA) ; détournement des camions vers les autres centres préparé à l'avance.
- **Exercices** : un **exercice sur table** par an à partir du scénario de février 2028 (mise à jour défaillante, fabricant injoignable), un test annuel des pesées sur bons et des tournées sur papier, un test de restauration de la configuration de la chaîne ; **retour d'expérience** après chaque incident et chaque exercice. ISO 22301:2019 décrit, en principe, cette démarche de continuité (analyse des effets d'une interruption, plans, exercices, amélioration : annexe 3.6).

**Deux indicateurs** (item b-3).

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des systèmes critiques dotés d'un propriétaire et d'une procédure de secours testée dans l'année | nombre de systèmes critiques dotés d'un propriétaire désigné et d'une procédure de secours testée dans les douze derniers mois / nombre de systèmes critiques inscrits à l'inventaire | inventaire des systèmes critiques et comptes rendus d'exercices tenus par le responsable de la sécurité | trimestrielle | 100 % fin 2028 | processus |
| Part des accès à distance de prestataires nominatifs, autorisés et tracés | nombre d'accès à distance de prestataires nominatifs, ouverts sur autorisation et tracés / nombre total d'accès à distance de prestataires | registre des accès des prestataires tenu par le responsable de la sécurité | mensuelle | 100 % fin 2028 (aucun accès permanent) | processus |

**Réponses tolérées**
- Systèmes critiques regroupés autrement (logiciel métier et ponts-bascules réunis dans la chaîne pesée – facturation), si le choix est justifié par l'arrêt supportable.
- Rattachement du responsable de la sécurité à la direction générale ou à un membre du comité de direction autre que le DSI, s'il garantit son indépendance.
- Indicateurs différents, s'ils sont complets et mesurent l'application de la politique (durée d'arrêt des systèmes critiques par rapport à l'arrêt supportable ; part des mises à jour de systèmes critiques réalisées selon la procédure).
- Mention de la distinction entre PCA et PRA ou des notions de durée maximale d'interruption et de perte de données admissibles, appliquées aux systèmes critiques.

**Erreurs fréquentes**
- *Politique réduite à une liste de mesures techniques* ou à la charte informatique (`ET-27`, `JUR-T01`) ; *systèmes industriels oubliés*, alors que l'arrêt de février 2028 les concerne.
- *Responsable de la sécurité présenté comme un technicien* ou maintenu sous l'autorité des infrastructures (`ET-15`).
- *PCA et PRA confondus* (`JUR-S02`, `ET-02`) ; *paramétrage d'équipements, test technique de sécurité ou démarche de reconnaissance formelle d'une norme* — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI et acteurs | objectifs, périmètre, principes, organisation ; direction, responsable de la sécurité, délégué | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | engagement de la direction, appréciation et traitement des risques, inventaire, changements, fournisseurs | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Continuité et gestion de crise | PCA, PRA, procédures de secours, cellule de crise, exercices, chaîne d'approvisionnement | F12 § 4 et § 5 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |

---

### 3.5 – Une gouvernance du SI orientée RSE et une stratégie de numérique responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » (instance et responsable, charte, intégration aux décisions du SI et au reporting demandé par le fonds) ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (engagements suivis sur l'empreinte de fabrication des équipements, l'hébergement, les données et l'IA, l'inclusion). Limites : aucun calcul d'émissions, aucun chiffre d'étude nationale, aucun assujettissement à déterminer, ni CSRD ni ESRS ; ni trajectoire chiffrée d'empreinte ; ni bonnes pratiques Green IT détaillées (n° 38) ; ni cycle de vie des données décrit.

**Annexes mobilisées** : annexe 3.5 (questions du fonds, constats de la DSI), annexe 3.6 (RGESN, RGPD, AI Act), annexe 3.3 (caméras contestées) et annexe 1.1 (reporting ESG demandé par le fonds, quatrième objectif de « QUENTREVAL 2030 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI orientée RSE définie (intégration des enjeux environnementaux, sociaux et éthiques dans les décisions sur le SI, au sein de la gouvernance globale et non en ajout marginal) ; organisation proposée : responsable au comité de direction, comité du numérique responsable associant la DSI, la QSE, les métiers, la déléguée et des représentants des chauffeurs, charte, critères dans les choix du SI, rubrique du reporting ESG | 0,5 |
| a-2 | Mesure pour l'inclusion (accès simplifié au portail des salariés pour les 250 chauffeurs et équipiers jamais connectés, accompagnement, accessibilité des portails) et mesure pour l'éthique (règles d'usage de l'IA et des caméras, association des chauffeurs, contrôle humain), chacune appliquée au cas | 0,5 |
| a-3 | Mesure pour la sobriété appliquée au cas et distinguée de la seule économie d'énergie (questionner le besoin : généralisation des caméras aux 380 camions conditionnée à la preuve de leur utilité, renouvellement des équipements selon leur état et non tous les deux ans) | 0,5 |
| b-1 | Premier engagement avec son indicateur complet (par exemple réduire l'empreinte liée à la fabrication des équipements, premier poste de l'empreinte des terminaux, en mettant fin au renouvellement systématique des 900 ordinateurs et téléphones tous les deux ans) | 0,5 |
| b-2 | Deuxième engagement avec son indicateur complet, sur l'hébergement (exiger des informations et des engagements environnementaux de l'hébergeur et des six services SaaS, critères au renouvellement de fin 2029 : énergie, localisation, réversibilité) | 0,5 |
| b-3 | Troisième engagement avec son indicateur complet, sur les données et l'IA (stabiliser le volume stocké malgré la généralisation des caméras : durées de conservation fixées, traitement à bord, seuls les événements conservés ; tension entre IA et sobriété) | 0,5 |
| b-4 | Quatrième engagement avec son indicateur complet (par exemple une transition numérique inclusive : aucun chauffeur ni équipier tenu à l'écart des services numériques, 250 jamais connectés au portail des salariés) ; cohérence d'ensemble et rattachement au reporting ESG | 0,5 |

**Réponse attendue**

*a) La gouvernance du SI orientée RSE.*

**Définition et organisation** (item a-1). Une **gouvernance du SI orientée RSE** intègre les enjeux **environnementaux**, **sociaux** (inclusion) et **éthiques** dans les décisions sur le système d'information (projets, achats, usages des données et de l'IA), au sein de la gouvernance globale de l'entreprise, et non comme un ajout marginal confié à une seule personne (F14 § 0 et § 8). Pour QUENTREVAL, où « personne n'est chargé du numérique responsable » :
- un **membre du comité de direction responsable** (la présidente ou la directrice financière), qui rend compte au comité de suivi et répond au fonds ;
- un **comité du numérique responsable**, deux ou trois fois par an : DSI, Mme VARDOUSSE (qualité-sécurité-environnement, qui prépare le reporting ESG), exploitation, centres de tri, ressources humaines, déléguée à la protection des données et **représentants des chauffeurs** ; il fixe les engagements, examine les projets et suit les indicateurs ;
- une **charte du numérique responsable** et des **critères environnementaux, sociaux et éthiques** dans toute décision du SI (renouvellement de l'hébergeur, généralisation des caméras, choix d'un service SaaS) ;
- une **rubrique numérique** du reporting ESG demandé par le fonds, alimentée par les indicateurs de la question b.

**Inclusion et éthique** (item a-2).
- **Inclusion** : environ **250 chauffeurs et équipiers**, plus d'un sur trois, ne se sont jamais connectés au portail des salariés ; donner à chacun un accès simple (connexion depuis la tablette du camion ou une borne en agence, identifiant sans adresse électronique, parcours guidé par pictogrammes et vidéo), un accompagnement par des référents en agence, et maintenir une voie humaine par le chef d'équipe ; évaluer l'accessibilité du portail des salariés et du portail des clients.
- **Éthique** : écrire des **règles d'usage de l'IA et des caméras**, examinées par le comité avec la déléguée et les représentants des chauffeurs : finalités limitées, pas de surveillance permanente du chauffeur, aucune analyse des émotions, alerte vérifiée par une personne avant toute suite ; répondre à la pétition des 150 chauffeurs en les associant au test.

**Sobriété** (item a-3). La **sobriété** consiste à **questionner le besoin** avant de chercher l'efficacité, et ne se réduit pas à économiser l'énergie (F14 § 3 ; `ET-12`) : le comité conditionne la **généralisation des caméras aux 380 camions** (volume stocké multiplié par environ quatre) à la preuve de leur utilité, camion par camion ou usage par usage ; il remplace le **renouvellement systématique tous les deux ans** des 900 équipements par un renouvellement selon leur état ; il fait supprimer les données que personne n'utilise.

*b) La stratégie de transition numérique responsable en quatre engagements.*

La stratégie vise d'abord les leviers les plus lourds de la transition : la **fabrication des équipements**, qui domine l'empreinte des terminaux (F14 § 1), l'**hébergement** (cloud et centres de données) et la croissance des **données et de l'IA**, sans oublier l'effet rebond ; elle reste **inclusive**. Les engagements fixent un cap et un suivi, sans détailler les bonnes pratiques Green IT.

| Engagement | Contenu appliqué au cas | Indicateur |
|---|---|---|
| **E1 – Réduire l'empreinte de fabrication des équipements** (item b-1) | la fabrication domine l'empreinte des terminaux (F14 § 1) : le levier principal est d'en faire fabriquer moins ; mettre fin au renouvellement systématique des 900 ordinateurs et téléphones tous les deux ans, quel que soit leur état, en renégociant la location pour des durées d'au moins quatre ans, soit environ moitié moins d'équipements neufs chaque année ; exiger du loueur la preuve du devenir des équipements repris | **durée moyenne d'usage des ordinateurs et téléphones** = somme des durées d'usage des équipements retirés dans l'année / nombre d'équipements retirés ; source : inventaire du parc de la DSI ; annuelle ; cible au moins 4 ans en 2030 ; axe environnement |
| **E2 – Un hébergement et des services responsables** (item b-2) | demander dès 2028 à l'hébergeur régional et aux six services SaaS leur consommation d'énergie, l'origine de leur électricité et leur localisation ; au renouvellement de fin 2029, retenir des critères environnementaux (énergie bas carbone, efficacité du centre de données, localisation dans l'Union européenne) et de réversibilité, et des engagements mesurés dans le contrat ; aucune procédure de choix d'un prestataire n'est détaillée | **part des contrats d'hébergement et de services SaaS assortis d'engagements environnementaux mesurés** = nombre de contrats comportant des engagements environnementaux chiffrés et un compte rendu annuel / nombre total de contrats d'hébergement et de services SaaS ; source : registre des contrats de la DSI ; annuelle ; cible 100 % en 2030 ; axe environnement |
| **E3 – Des données et une IA sobres** (item b-3) | fixer une durée de conservation pour les positions, les photographies et les images, supprimer les copies inutiles ; pour les caméras, traiter les images à bord et ne conserver que les événements ; préférer des modèles d'IA dimensionnés au besoin ; c'est la tension entre l'IA et la sobriété : sans règle, la généralisation des caméras quadruplerait le volume stocké, déjà doublé de 2025 à 2027 | **volume de données stockées** = somme des volumes stockés par QUENTREVAL et par ses fournisseurs, en téraoctets ; source : rapports de stockage de la DSI et des fournisseurs ; trimestrielle ; cible au plus 120 To fin 2029, malgré la généralisation éventuelle des caméras ; axe environnement |
| **E4 – Une transition numérique inclusive** (item b-4) | la transition ne doit laisser personne de côté : environ 250 chauffeurs et équipiers ne se sont jamais connectés au portail des salariés ; accès sans adresse électronique depuis la tablette du camion ou une borne en agence, parcours guidé, référents en agence, voie humaine maintenue ; tout nouveau service numérique destiné aux salariés est conçu avec eux | **part des chauffeurs et équipiers connectés au portail des salariés** = nombre de chauffeurs et équipiers connectés au moins une fois dans le trimestre / nombre de chauffeurs et équipiers ; source : journal des connexions du portail des salariés ; trimestrielle ; cible 90 % fin 2029 ; axe social |

Ces engagements sont portés par le comité du numérique responsable, suivis chaque année et publiés dans la rubrique numérique du reporting ESG : ils répondent à la demande de Mme ROSTERVAL et au quatrième objectif de « QUENTREVAL 2030 ».

**Réponses tolérées**
- Engagement d'écoconception à la place de E4 (portail des clients et portail des salariés évalués selon le RGESN, utilisables sur des équipements anciens, déclaration d'écoconception ; indicateur : part des services numériques évalués selon le RGESN et dotés d'un plan d'amélioration), ou engagement éthique, s'il est assorti d'un indicateur complet.
- Indicateur d'efficacité énergétique du centre de données (rapport entre l'énergie totale du centre et celle des équipements informatiques) pour E2, si le candidat en signale les limites (ni fabrication, ni origine de l'électricité).
- Mention de la loi REEN, en principe, comme cadre français du numérique responsable.
- Gouvernance confiée à une autre instance existante (comité de direction élargi), si elle associe les parties prenantes et décide réellement.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* ; empreinte réduite à l'électricité, fabrication oubliée (`ET-12`, `ET-38`).
- *Durabilité traitée en ajout marginal*, sans responsable ni instance ; *liste de bonnes pratiques* sans engagement ni suivi (`JUR-T01`).
- *Indicateurs incomplets ou génériques* (`ET-18`) ; *calcul d'émissions, chiffres d'étude nationale, CSRD ou assujettissement* — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance orientée RSE | intégration aux décisions et au reporting, comité, charte, inclusion, éthique | F14 § 0 et § 8 ; F13 § 4 | notion de cours |
| Green IT, sobriété, cloud et achats responsables | durée de vie, fabrication des terminaux, hébergement, données, IA, effet rebond | F14 § 1, § 3 et § 5 | notion de cours |
| RGESN | écoconception des services numériques, équipements anciens, déclaration d'écoconception (réponse tolérée) | `rgesn_2024` ; F14 § 2 | version 2024, en vigueur |
| RGPD et AI Act | finalités et durée limitée des images ; pratiques interdites | `rgpd`, `ai_act` ; F15 § 4 ; F13 § 5 | voir question 3.3 |
