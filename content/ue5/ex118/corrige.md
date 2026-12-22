# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 118 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et SAM ; § 4, rôle et positionnement du DSI, relations DSI / DG / métiers ; § 7, gabarit de réponse ; § 8, pièges), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 3, COBIT 2019 ; § 5, ITIL ; § 6, comitologie), F03 architecture (§ 1, couches ; § 2, cartographies ; § 3, intégration point à point ; § 4, logiciel spécifique ; § 7, pièges), F04 ESN et contrats (§ 1, typologie, TMA ; § 3, niveaux de service et pénalités ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 6, risques de la relation ; § 7, pièges), F05 projets et changement (§ 1, acteurs ; § 5, risques projet ; § 6, maintenance ; § 7, conduite du changement, ADKAR), F06 connaissances (§ 1, savoirs tacites et SECI ; § 2.3, appropriation ; § 6, pièges), F15 RGPD opérationnel (principes), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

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
