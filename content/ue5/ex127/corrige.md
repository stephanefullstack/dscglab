# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 127 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, définition de l'alignement ; § 2, chaîne de valeur et système d'information ; § 1 et § 8, risques de désalignement et pièges ; § 6, structure du tableau de bord), F02 gouvernance et référentiels (§ 1, norme, référentiel, solution ; § 2, gouvernance et management ; § 5, ITIL ; § 6, comitologie), F03 architecture et urbanisation (§ 1, zones, quartiers, îlots et règles d'urbanisme ; § 6, architecture cible ; § 7, pièges), F04 ESN et contrats (§ 3, niveaux de service et pénalités ; § 4, clause d'audit ; § 5, gouvernance de la relation ; § 6, risques de la relation), F05 projets (§ 1, acteurs ; § 6, plan d'assurance qualité et recette), F06 connaissances (§ 1, savoirs tacites et explicites ; § 2, dispositif, gouvernance et appropriation ; § 6, pièges), F09 performance du SI (§ 4, tableau de bord et indicateurs à cinq champs), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 4, gouvernance ; § 5, AI Act), F14 numérique responsable (§ 3 et § 4, en appui des indicateurs environnementaux), F15 RGPD opérationnel (en principe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La chaîne de valeur du groupe et l'alignement du système d'information sur le modèle d'agent | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) | 3,5 |
| 1.2 Le tableau de bord du système d'information du comité des associés | `1.2.e` Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) | 3 |
| 1.3 L'architecture du système d'information et les deux projets | `1.3.a` Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes | 2,5 |
| 1.4 La gouvernance de la relation avec ORBELTIS | `1.4.e` Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) | 2 |
| 1.5 Le plan qualité du logiciel de concession unique | `1.5.f` Mise en œuvre et contrôle du plan qualité | 1,5 |
| 1.6 Les connaissances des ateliers sur les véhicules électriques et hybrides | `1.6.a` Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle | 1,5 |
| **Dossier 1 – Aligner, gouverner et faire évoluer le système d'information** |  | **14** |

Répartition indicative : connaissances (alignement stratégique et chaîne de valeur, tableau de bord du système d'information, urbanisation, gouvernance de la relation avec un prestataire, plan qualité, gestion des connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, 1.4 a-1, 1.5 a-1, et la part de définition des items 1.1 a-2 et 1.6 a) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés n'est attendu : la société par actions simplifiée, sa détention par le fondateur et les six directeurs associés et le comité des associés sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Le modèle d'agent et les contrats de concession sont aussi des faits donnés : aucun droit de la distribution, aucune analyse juridique du contrat d'ORBELTIS ou de celui de QUINSORAL, aucune procédure de choix d'un prestataire, aucune analyse stratégique générale du secteur, aucune part de marché, aucun chiffrage du projet, aucune analyse d'écarts et aucune gestion des compétences ne sont demandés.

---

### 1.1 – La chaîne de valeur du groupe et l'alignement du système d'information sur le modèle d'agent (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (écho dans la presse, note du président, répartition du chiffre d'affaires et de la marge, témoignages), 1.1 (activités, système d'information, plan « BRESCALIN 2032 ») et 1.8 (alignement stratégique, chaîne de valeur).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (mise en cohérence permanente de la stratégie du SI et de celle du groupe, dynamique, non réduite à un choix de logiciel) et appliqué au groupe, dont la stratégie change avec « BRESCALIN 2032 » et le modèle d'agent | 0,5 |
| a-2 | Chaîne de valeur présentée : activités principales (approvisionnement en véhicules et en pièces, préparation et remise en état, vente, livraison, après-vente) et de soutien (direction et finance, ressources humaines, développement technologique et SI, achats), chacune avec le rôle du SI (automatiser, informer, transformer) et sa situation actuelle (1 pt si les deux catégories sont complètes et le SI situé dans chaque activité ; 0,5 si une catégorie manque ou si le SI n'est pas situé) | 1 |
| b | Deux désalignements entre le SI actuel et le modèle d'agent, chacun appuyé sur des faits et des chiffres de l'annexe 1.2 et relié à un objectif du plan (0,5 par désalignement) | 1 |
| c | Deux orientations de réalignement, qui disent ce que le SI doit apporter au groupe et non quels outils acheter, reliées aux désalignements et au plan (0,5 par orientation) | 1 |

**Réponse attendue**

*L'alignement stratégique* (0,5 pt)

L'**alignement stratégique** du système d'information est la mise en cohérence **permanente** de la stratégie du système d'information avec celle de l'organisation : le SI doit soutenir les activités qui créent la valeur et rendre possibles les choix stratégiques ; l'alignement se refait à chaque changement de stratégie et ne se réduit ni à une adéquation technique ni au choix d'un logiciel (annexe 1.8 ; F01 § 1 ; ET-06). Le groupe BRESCALIN est exactement dans ce cas : le plan « BRESCALIN 2032 » (2028) et l'annonce du modèle d'agent par les constructeurs A et B, à partir du 1er janvier 2030, changent la façon dont le groupe gagne sa vie, alors que son SI a été construit, depuis vingt ans, à la demande des constructeurs et pour vendre et facturer des véhicules neufs.

*La chaîne de valeur du groupe et le rôle du système d'information* (1 pt)

La **chaîne de valeur** (Porter, 1985) décrit l'organisation en **activités principales**, qui créent directement la valeur pour le client, et en **activités de soutien**, qui les rendent possibles ; le SI **automatise** une activité (productivité), l'**informe** (pilotage, connaissance du client) ou la **transforme** (nouveau service), et il **relie** les activités entre elles et avec les partenaires (annexe 1.8 ; F01 § 2).

| Activité | Contenu chez BRESCALIN | Rôle du SI | Situation actuelle (annexes 1.2 et 1.4 en appui) |
|---|---|---|---|
| **Principale : approvisionnement** (logistique amont) | commandes de véhicules neufs aux constructeurs, achats et reprises de véhicules d'occasion, approvisionnement en pièces | automatiser les commandes et les réceptions ; relier le groupe aux constructeurs | portails des quatre constructeurs ressaisis dans les logiciels de concession ; reprise sur tablette non reliée |
| **Principale : préparation et remise en état** (production) | préparation des véhicules neufs, remise en état des véhicules d'occasion, atelier central de carrosserie | planifier, suivre les travaux et leur coût | modules des logiciels ; planning de la carrosserie dans un tableur |
| **Principale : vente** (commercialisation) | accueil, essais, conseil, vente de véhicules neufs (14 000) et d'occasion (9 000), site des véhicules d'occasion et annonces | informer (connaissance du client, du stock) ; transformer (vente en ligne) | tout part du bon de commande et de la facture du véhicule neuf ; stock commun d'occasion dans un tableur ; outil de relation client alimenté par des exports |
| **Principale : livraison** (logistique aval) | livraison du véhicule, reprise de l'ancien | automatiser la préparation de la livraison ; informer le client | rattachée à la facture du véhicule neuf |
| **Principale : services** (après-vente) | entretien, réparation, pièces, garanties, carrosserie : 160 000 interventions | automatiser l'ordre de réparation et la facturation ; informer (historique du véhicule) ; transformer (rendez-vous proposés à partir des alertes des véhicules connectés) | module d'atelier de chaque logiciel ; client inconnu d'une concession à l'autre ; diagnostic et garanties dans les portails |
| **Soutien : infrastructure de l'organisation** | direction, comité des associés, secrétariat général, finance | informer le pilotage | progiciel de comptabilité et de paie ; les associés ne reçoivent qu'un tableau des ventes (annexe 1.3) |
| **Soutien : ressources humaines** | 820 salariés, paie, formation | automatiser la paie, suivre les formations | progiciel de paie ; formations peu suivies (annexe 1.3) |
| **Soutien : développement technologique** | système d'information (service de neuf personnes, ESN ORBELTIS), outils de diagnostic | concevoir et faire évoluer le SI | projets lancés à la demande des constructeurs |
| **Soutien : achats** | achats de services et de matériels, prestataires | suivre les contrats et les fournisseurs | contrat d'ORBELTIS non piloté (annexe 1.5) |

Conclusion : le SI soutient surtout le maillon de la **vente du véhicule neuf** ; les maillons de l'**occasion** et des **services**, qui portent 70 % de la marge brute (35 % + 35 %), ne sont soutenus que par des modules annexes et des tableurs, et le SI ne relie ni les maillons entre eux (le client et le véhicule ne suivent pas d'une activité à l'autre) ni le groupe à ses constructeurs (ressaisies).

*Deux désalignements entre le SI actuel et le modèle d'agent* (1 pt)

1. **Un SI bâti autour d'un acte que le groupe ne fera plus** : les trois logiciels de concession partent du bon de commande et de la facture du véhicule neuf. Or, à partir de 2030, les constructeurs A et B fixeront le prix et factureront eux-mêmes le client ; leurs marques, représentées par sept des douze concessions, pèsent environ 8 000 des 14 000 véhicules neufs, soit plus de la moitié. Le groupe sera rémunéré par une **commission** que ses logiciels ne savent pas calculer (elle sera suivie dans un tableur), pour des ventes souvent conclues **en ligne** par le constructeur, que ses logiciels ne savent pas enregistrer, auprès de clients qu'il n'a pas facturés, donc qu'il ne sait pas suivre. Le premier objectif du plan (se préparer au modèle d'agent et à la vente en ligne) n'est soutenu par aucune application : le SI est aligné sur le modèle de distributeur qui disparaît (« il ne saura plus rien de mon métier », M. DUBREUVAL).
2. **Un SI qui ne soutient pas les activités que la stratégie veut développer** : le véhicule neuf représente 63 % du chiffre d'affaires mais seulement 30 % de la marge brute ; l'occasion et l'après-vente, 37 % du chiffre d'affaires, en portent 70 %, et le modèle d'agent les rend plus importantes encore, puisque le distributeur garde la reprise et l'entretien. Pourtant, la reprise n'est qu'une ligne de la facture du véhicule neuf, le stock commun des deux centres de véhicules d'occasion est suivi dans un tableur, et un client est inconnu de l'atelier d'une autre concession du groupe. Le deuxième objectif du plan (développer l'après-vente et l'occasion) n'a pas de support dans le SI.

Ces désalignements ont une cause commune : la stratégie du SI n'a jamais été fixée par le groupe, mais **subie** (« Chaque marque nous dit quoi installer », Mme LORVALIN). Le SI suit les exigences des constructeurs, et non la stratégie du groupe.

*Deux orientations pour réaligner le système d'information* (1 pt)

1. **Faire du client et de son véhicule, et non plus de la facture du véhicule neuf, le centre du SI** : un référentiel des clients et des véhicules commun à tout le groupe, partagé par la vente, l'occasion et l'atelier, pour suivre un client de sa commande en ligne à la livraison, puis à chaque entretien, quelle que soit la concession ; les opérations de l'agent (vente conclue par le constructeur, livraison, reprise, commission à suivre et à rapprocher des versements du constructeur) inscrites dans les exigences du logiciel de concession unique en cours de paramétrage (annexe 1.6), avant 2030. Le SI **informe** de nouveau le groupe sur ses clients, que le modèle d'agent risque de lui retirer, et la relation client reste un atout du groupe face aux constructeurs qui en demandent les données.
2. **Orienter les priorités du SI vers l'occasion et l'après-vente** : un stock d'occasion commun aux concessions et aux deux centres, une reprise reliée au reste du système, une prise de rendez-vous et un suivi des interventions communs, l'exploitation des alertes des véhicules connectés pour proposer l'entretien ; ces priorités sont arrêtées par le groupe dans un **schéma directeur** à trois ou quatre ans, validé par le comité des associés, qui reprend la main sur la stratégie du SI et arbitre les demandes des constructeurs au regard du plan.

Ces orientations disent **ce que le SI doit apporter** au groupe (connaître et garder ses clients, développer ses activités les plus rentables) ; les outils en découleront.

**Réponses tolérées**
- Chaîne de valeur présentée sous forme de schéma ou avec d'autres découpages des activités principales (vente de véhicules neufs, vente d'occasion et après-vente comme trois maillons), si les activités de soutien figurent et si le rôle du SI est situé dans chacune.
- Autres désalignements tirés de l'annexe 1.2 : données des clients dispersées concession par concession, que les constructeurs veulent récupérer (relation client qui échappe au groupe, sans analyse de la valeur des données ni de leurs risques) ; stratégie du SI dictée par les constructeurs (projets lancés à leur demande, logiciels imposés) ; pilotage qui ne suit que les ventes.
- Lecture par le modèle SAM (Henderson et Venkatraman, 1993) : la stratégie de l'organisation change (domaine externe métier) sans que l'infrastructure et les processus du SI suivent ; perspective d'exécution de la stratégie à rétablir. La chaîne de valeur reste attendue.
- Autres orientations : gouvernance du SI confiée au comité des associés (schéma directeur, arbitrage des demandes des constructeurs) ; parcours du client unifié entre le site du constructeur, la concession et l'atelier, si l'orientation est justifiée par un désalignement.

**Erreurs fréquentes**
- *Alignement réduit au choix d'un logiciel* (« acheter un nouveau logiciel de concession ») ou à une liste d'outils, sans dire ce que le SI doit apporter au groupe (ET-06 ; `JUR-G02`).
- *Chaîne de valeur récitée sans le cas*, sans activités de soutien ou sans rôle du SI dans chaque activité (`JUR-T01` ; ET-39).
- *Désalignements affirmés sans les chiffres de l'annexe 1.2* (30 % de la marge pour le neuf, 70 % pour l'occasion et l'après-vente, plus de la moitié des véhicules neufs chez A et B) (`JUR-T08`).
- *Analyse stratégique générale du secteur automobile, calcul de parts de marché ou analyse juridique du modèle d'agent* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique | mise en cohérence permanente ; risques de désalignement | F01 § 1 ; ET-06 | notion de cours |
| Chaîne de valeur (Porter, 1985) | activités principales et de soutien ; automatiser, informer, transformer | `porter_chaine_valeur_1985` ; F01 § 2 | modèle théorique, publié [S] |
| Modèle SAM (Henderson et Venkatraman, 1993) | réponse tolérée | `henderson_venkatraman_1993` ; F01 § 1 | modèle théorique, publié [S] |
| Schéma directeur | planification du SI à trois à cinq ans | F01 § 3.1 | notion de cours |

---

### 1.2 – Le tableau de bord du système d'information du comité des associés (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.e` « Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (demandes des associés, charte du constructeur A, questionnaire de l'établissement financier, informations disponibles), 1.1 (plan « BRESCALIN 2032 ») et 1.8 (tableau de bord du système d'information, IT Balanced Scorecard, gouvernance).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Structure du tableau de bord : destinataire (comité des associés), axes adaptés de l'IT Balanced Scorecard et reliés au plan, indicateurs ESG intégrés aux axes, nombre limité d'indicateurs, cible, valeur et commentaire | 0,5 |
| a-2 | Trois indicateurs complets (formule, source, fréquence, cible, axe), un par dimension E, S et G, chacun relié à une demande de l'annexe 1.3 (charte, questionnaire, associés) (0,5 par indicateur) | 1,5 |
| b | Pilotage : responsable (le secrétaire général ou la secrétaire générale, avec la responsable des SI), fréquence (trimestrielle), revue annuelle des indicateurs et des cibles, décisions attendues du comité | 0,5 |
| c | Deux limites du tableau de bord, appliquées au cas | 0,5 |

**Réponse attendue**

*La structure du tableau de bord* (0,5 pt)

Un **tableau de bord du système d'information** donne à ceux qui gouvernent une vue courte et régulière de la contribution du SI à la stratégie, de sa qualité, de ses risques et de son avenir ; selon l'**IT Balanced Scorecard** (Van Grembergen, 2001), il équilibre plusieurs perspectives, et le programme demande d'y **intégrer** les indicateurs environnementaux, sociaux et de gouvernance, et non de les isoler (annexe 1.8 ; F01 § 6 ; F09 § 4).

- **Destinataire et rythme** : le comité des associés, qui se réunit chaque trimestre ; une page, préparée par le service des SI et présentée par vous ; il complète le tableau mensuel des ventes, qui reste le seul document reçu aujourd'hui.
- **Axes** reliés au plan :

| Axe (IT Balanced Scorecard) | Ce qu'il montre aux associés | Objectif du plan | Indicateur ESG intégré |
|---|---|---|---|
| Contribution au plan | avancement des projets qui préparent le modèle d'agent et le développement de l'occasion et de l'après-vente (logiciel de concession unique) | 1 et 2 | — |
| Utilisateurs et clients | service rendu aux concessions et aux clients, formation des utilisateurs | 2 et 3 | social : vendeurs et réceptionnaires formés |
| Excellence opérationnelle et risques | incidents majeurs, suivi d'ORBELTIS, équipements | 3 et 4 | gouvernance : incidents majeurs analysés ; environnement : durée d'usage des équipements |
| Orientation future | connaissances des ateliers, préparation aux nouveaux usages (IA, véhicules connectés) | 1 et 2 | — |

- **Règles** : huit indicateurs au plus ; pour chacun la cible, la valeur, l'évolution et un commentaire de deux lignes ; des sources du groupe, et non les seuls rapports d'ORBELTIS. Le comité des associés exerce ainsi sa fonction de gouvernance (évaluer, orienter, surveiller), distincte du management quotidien du SI par le service des SI (COBIT 2019 ; ISO/IEC 38500:2024 ; F02 § 2).

*Trois indicateurs, un par dimension* (1,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Durée moyenne d'usage des ordinateurs et des tablettes réformés** | somme des durées d'usage, en années, des équipements réformés depuis le début de l'année / nombre d'équipements réformés depuis le début de l'année, pour les ordinateurs et pour les tablettes | inventaire des équipements tenu par le service des SI (dates de mise en service et de réforme), à créer en 2029 | semestrielle, au comité des associés | au moins 5 ans pour les ordinateurs et 4 ans pour les tablettes en 2031 (3 ans et 2 ans par habitude en 2028) | environnement |
| **Part des vendeurs et des réceptionnaires formés dans l'année aux outils numériques et à l'usage des données** | vendeurs et réceptionnaires ayant suivi la formation dans les 12 derniers mois / vendeurs et réceptionnaires en poste × 100 | registre des formations du secrétariat général, rapproché de la liste des comptes des logiciels de concession | trimestrielle, au comité des associés | 80 % fin 2029 et 100 % fin 2030 (environ 20 % des 250 en 2028, soit environ 50) | social |
| **Part des incidents majeurs analysés et dotés d'un plan d'action suivi** | incidents majeurs du trimestre dont les causes ont été analysées et dont le plan d'action a un responsable et une échéance / incidents majeurs du trimestre × 100 | registre des incidents majeurs tenu par le service des SI, alimenté par l'outil de suivi des demandes d'ORBELTIS | trimestrielle, au comité des associés | 100 % dès le deuxième semestre 2029 (aucun des 14 incidents majeurs de 2028) | gouvernance |

Le premier indicateur répond à la charte du constructeur A (« durée d'usage des équipements numériques ») et à l'objectif 4 du plan sans exiger une mesure de l'empreinte : le renouvellement « par habitude », tous les trois ans pour les ordinateurs et tous les deux ans pour les tablettes, devient une décision suivie. Le deuxième répond à la charte (formation des collaborateurs) et à la question 4 de l'établissement financier (usage éthique des données et de l'IA) : un vendeur ou réceptionnaire sur cinq seulement a été formé en 2028. Le troisième répond aux associés (« sauf quand il tombe en panne ») et à la question 2 du questionnaire : les incidents ne sont plus seulement subis, ils sont analysés et présentés.

*Le pilotage du tableau de bord* (0,5 pt)

- **Responsable** : vous, secrétaire général(e), qui présentez le tableau au comité et répondez de sa fiabilité ; Mme LORVALIN le prépare ; chaque indicateur a un propriétaire de sa donnée (service des SI pour l'inventaire et les incidents, secrétariat général pour les formations), et les chiffres d'ORBELTIS sont contre-vérifiés.
- **Fréquence** : chaque trimestre au comité des associés ; une synthèse annuelle sert de réponse unique à la charte du constructeur A et aux questionnaires des financeurs, au lieu de réponses improvisées.
- **Revue** : une fois par an, le comité revoit la liste des indicateurs et leurs cibles au regard du plan « BRESCALIN 2032 » (indicateurs abandonnés, ajoutés, cibles relevées).
- **Décisions attendues** : fixer une règle de groupe pour la durée d'usage des équipements, au lieu d'habitudes par concession ; financer et suivre la formation des vendeurs et des réceptionnaires ; exiger un plan d'action après chaque incident majeur et désigner un responsable de l'usage des données des clients, qui n'existe pas ; arbitrer les priorités du SI.

*Deux limites* (0,5 pt)

1. **Des indicateurs qui mesurent des moyens, non l'effet recherché** : une durée d'usage plus longue ne dit pas l'empreinte réelle du numérique, une formation suivie ne garantit pas un usage maîtrisé, et un incident analysé ne fait pas baisser à lui seul le nombre d'incidents ; on risque de piloter l'indicateur pour lui-même, en particulier sous la pression du constructeur A, qui en fera un critère d'évaluation.
2. **Des données encore peu fiables** : l'inventaire des équipements n'existe pas, les incidents viennent des outils d'ORBELTIS, que le groupe ne peut pas vérifier tant qu'aucune clause d'audit n'existe (annexe 1.5), et les comptes des utilisateurs sont dispersés dans trois logiciels ; les premiers chiffres seront déclaratifs, et la fiabilité des sources doit être construite avant de fixer des objectifs aux concessions.

**Réponses tolérées**
- Autres axes (structure en quatre axes du sujet zéro : performance financière, qualité de service, projets et innovation, durabilité et ESG), si les indicateurs ESG restent reliés aux autres axes et au plan.
- Autres indicateurs complets : environnement : part des équipements réformés remis en réemploi ou confiés à une filière de recyclage tracée (charte du constructeur A) ; social : part des services en ligne aux clients conformes aux règles d'accessibilité retenues par le groupe ; gouvernance : part des prestataires informatiques critiques évalués dans l'année, part des usages de données des clients et d'outils d'IA validés avant leur lancement.
- Indicateur placé sur un axe de l'IT Balanced Scorecard (« utilisateurs » pour l'indicateur social, « processus » pour les indicateurs environnemental et de gouvernance) si sa dimension ESG est précisée.
- Autres limites : nombre limité d'indicateurs qui ne couvre pas tout le SI ; comparaison difficile entre concessions ; tableau de bord construit pour répondre aux tiers plutôt qu'au plan, s'il est justifié.

**Erreurs fréquentes**
- *Indicateurs ESG isolés dans un axe à part, génériques, ou limités à des indicateurs techniques* (limite du programme ; ET-18).
- *Indicateur incomplet* (sans source, sans cible ou sans fréquence), ou liste d'indicateurs sans justification par les demandes de l'annexe 1.3 (`JUR-A02`).
- *Calcul d'émissions, chiffres d'empreinte inventés, assujettissement à un cadre de publication ou indicateurs de coûts* (`JUR-T07`) — non demandés.
- *Confusion entre gouvernance et management*, ou COBIT 2019 présenté comme une norme (ET-01 ; `JUR-S06`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| IT Balanced Scorecard (Van Grembergen, 2001) | perspectives du tableau de bord appliqué au système d'information | `van_grembergen_it_bsc` ; F01 § 6 ; F09 § 4 | modèle théorique, publié [V] (référence) |
| Indicateurs à cinq champs | formule, source, fréquence, cible, axe ; ESG intégré | F09 § 4 ; F14 § 4 ; ET-18 | notion de cours |
| COBIT 2019 (ISACA) | gouvernance distincte du management | `cobit_2019` ; F02 § 2 | en vigueur [V] |
| ISO/IEC 38500:2024 | évaluer, diriger, surveiller | `iso_38500_2024` ; F02 § 4 | en vigueur [S] |

---

### 1.3 – L'architecture du système d'information et les deux projets (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.a` « Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes (blockchain, IA, registres distribués,…) ». Limites : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. » « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (applications, échanges, constats, deux projets), 1.1 (système d'information) et 1.8 (urbanisation, IA générative et AI Act, données personnelles).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Urbanisation définie (zones, quartiers, îlots, zone d'échange, une fonction une fois, une donnée de référence un propriétaire ; démarche stratégique) | 0,5 |
| a-2 | Architecture actuelle évaluée selon les trois critères demandés (cohérence, redondance, dépendance envers les constructeurs), chacun appuyé sur l'annexe 1.4 | 0,5 |
| b | Architecture cible en zones et en quartiers, justifiée : relation avec les clients, opérations (véhicules neufs, occasion, après-vente), référentiels (clients et véhicules), zone d'échange avec les constructeurs et les partenaires, pilotage, support ; l'assistant d'IA générative et la plateforme des véhicules connectés placés dans leur quartier (1 pt si les deux projets sont placés et la cible justifiée ; 0,5 si un projet manque ou sans justification) | 1 |
| c | Deux conditions d'intégration précises des deux projets, appliquées au cas | 0,5 |

**Réponse attendue**

*L'urbanisation* (0,5 pt)

**Urbaniser** le système d'information, c'est l'organiser, comme une ville, en **zones**, **quartiers** et **îlots** faiblement dépendants, reliés par une **zone d'échange**, pour qu'il évolue avec la stratégie sans être reconstruit à chaque changement ; ses règles : une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire, les échanges passent par la zone d'échange plutôt que par des ressaisies ou des liens improvisés, chaque îlot est remplaçable sans toucher aux autres (annexe 1.8 ; F03 § 1). C'est une démarche stratégique, et non un inventaire : chez BRESCALIN, elle doit rendre le SI capable d'absorber le modèle d'agent et les exigences changeantes des constructeurs.

*L'évaluation de l'architecture actuelle* (0,5 pt)

| Critère | Constat (annexe 1.4) | Appréciation |
|---|---|---|
| **Cohérence** | aucune cartographie ; applications juxtaposées selon les marques et non selon les processus du groupe ; outil de relation client alimenté chaque semaine par des exports chargés à la main ; stock commun d'occasion, planning de carrosserie et futures commissions dans des tableurs | faible : le SI ne suit ni un client ni un véhicule d'un bout à l'autre ; chaque concession a son système |
| **Redondance** | trois logiciels qui assurent les mêmes fonctions (vente, atelier, pièces, facturation), trois fichiers des clients et des véhicules ; un client existe deux fois ; tout ce qui passe par un portail est ressaisi ; la fiche de reprise est ressaisie | forte : fonctions et données en triple, ressaisies sources d'erreurs et de temps perdu |
| **Dépendance envers les constructeurs** | logiciels n° 1 et n° 2 imposés par A et B ; quatre portails qui changent de version plusieurs fois par an sans préavis ; chaque changement se répercute sur un logiciel ; alertes des véhicules connectés transmises par chaque constructeur à sa façon | forte et non maîtrisée : une partie est inévitable (portails imposés), mais rien ne l'isole du reste du SI |

*L'architecture cible* (1 pt)

| Zone | Quartiers et îlots | Justification |
|---|---|---|
| **Relation avec les clients** | quartier « canaux » (concessions, site des véhicules d'occasion, demandes reçues des sites des constructeurs) ; quartier « relation client » (outil de relation client commun, messages aux clients) ; l'**assistant d'IA générative** y prépare les réponses aux clients de l'atelier, validées par le réceptionnaire | un seul point de vue sur le client, quel que soit le canal (objectif 1) |
| **Opérations** | quartier « véhicules neufs » (commande, livraison, commission de l'agent) ; quartier « véhicules d'occasion » (reprise, stock commun, remise en état, annonces) ; quartier « après-vente » (rendez-vous, ordre de réparation, atelier, carrosserie, pièces, garanties), où l'assistant rédige le projet d'ordre de réparation et où la **plateforme des véhicules connectés** transforme les alertes en propositions de rendez-vous ; le logiciel de concession unique (annexe 1.6) porte l'essentiel de ces îlots | une fonction une fois, au lieu de trois logiciels ; l'occasion et l'après-vente deviennent des quartiers à part entière (objectif 2) |
| **Référentiels** | référentiel des clients et des véhicules du groupe, avec un propriétaire désigné ; référentiel des concessions et des collaborateurs | une donnée de référence, un propriétaire ; fin des doublons de clients |
| **Échanges** | zone d'échange entre les applications et avec les partenaires extérieurs (portails des constructeurs, plateformes d'annonces, financeurs, données des véhicules connectés), supervisée, sans ressaisie | les changements des constructeurs sont absorbés à un seul endroit et ne se répercutent plus sur tout le SI |
| **Pilotage** | tableau de bord du comité des associés, suivi de l'activité des concessions | fondé sur les référentiels communs |
| **Support** | comptabilité et paie, formation, base de connaissances de l'après-vente | inchangés, alimentés par la zone d'échange |

La cible se construit par étapes : le référentiel des clients et des véhicules et la zone d'échange d'abord, avec le logiciel de concession unique ; les deux projets ensuite, raccordés à ces fondations. Une instance d'architecture vérifie que chaque nouveau projet, y compris ceux que demandent les constructeurs, respecte la cible (F02 § 6). L'application de reprise y est seulement placée, dans le quartier « véhicules d'occasion ».

*Deux conditions d'intégration* (0,5 pt)

1. **L'assistant d'IA générative lit les données réelles et ne décide rien** : il accède, en lecture seule et par la zone d'échange, au dossier du client, à l'historique du véhicule, au planning de l'atelier et aux méthodes des constructeurs ; chaque projet d'ordre de réparation et chaque réponse est validé par le réceptionnaire avant d'être envoyé. Une IA générative produit des contenus **plausibles mais non garantis exacts** : la démonstration de février 2029 l'a montré (opération d'entretien inexistante) ; ce n'est pas un modèle qui apprend à classer des données, et il n'est pas infaillible (F13 § 1 et § 3). Le groupe informe les clients de l'usage de l'IA dans ses échanges, dans l'esprit des obligations de transparence de l'AI Act applicables depuis le 2 août 2026 (information des personnes qui interagissent avec un système d'IA), et les réceptionnaires sont formés à son usage (maîtrise de l'IA depuis le 2 février 2025) ; les données personnelles des clients sont protégées par le RGPD, en principe.
2. **La plateforme des véhicules connectés est raccordée au référentiel des véhicules et au quartier « après-vente »**, et non installée à côté : les alertes des constructeurs A et B, transmises chacune à sa façon, arrivent par la zone d'échange, sont rattachées au véhicule et au client du référentiel et créent une proposition de rendez-vous dans l'outil de l'atelier ; une seule plateforme pour tous les constructeurs, prête à recevoir C et D. Les données des conducteurs ne sont utilisées que pour l'entretien, pour lequel ils ont donné leur accord, et sont protégées par le RGPD, en principe.

**Réponses tolérées**
- Autre découpage en zones (zone « pilotage » fusionnée avec le support, zone « partenaires » séparée de la zone d'échange), s'il couvre l'existant et les deux projets.
- Schéma d'architecture cible en blocs à la place du tableau, lisible, légendé et commenté.
- Autres conditions : réversibilité et maîtrise du fournisseur de l'assistant, journalisation des propositions de l'IA, propriété des données des véhicules connectés clarifiée avec les constructeurs, en principe.
- Mention de The TOGAF Standard (10e édition, The Open Group) comme référentiel d'architecture d'entreprise, en principe.

**Erreurs fréquentes**
- *Urbanisation réduite à une liste d'applications ou à une cartographie*, sans règles ni cible (ET-20 ; `JUR-G07`).
- *Projets ajoutés à côté de l'existant*, sans référentiel ni zone d'échange, ou IA décrite comme un outil technique sans effet sur le métier des réceptionnaires (limite du programme ; `JUR-T09`).
- *IA générative présentée comme infaillible* ou confondue avec l'apprentissage automatique (ET-09 ; ET-19).
- *Schéma technique, modèle de données, choix de formats d'échange ou analyse juridique de l'AI Act* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Urbanisation et architecture cible | zones, quartiers, îlots ; règles d'urbanisme ; méthode de la cible | F03 § 1 et § 6 ; ET-20 | notion de cours |
| IA générative et AI Act | contenus plausibles non garantis ; transparence depuis le 02/08/2026, maîtrise de l'IA depuis le 02/02/2025 | `ai_act` ; F13 § 1, § 3 et § 5 | en vigueur ; application échelonnée [V] |
| RGPD | données des clients et des conducteurs, en principe | `rgpd` ; F15 | en vigueur [V] |
| The TOGAF Standard (10e édition) | référentiel d'architecture d'entreprise, en principe (réponse tolérée) | `togaf_10` ; F02 § 5 | en vigueur [V] |

---

### 1.4 – La gouvernance de la relation avec ORBELTIS (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.e` « Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du contrat, constats), 1.1 (rôle d'ORBELTIS) et 1.8 (relation avec un prestataire, ITIL 4).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance de la relation définie (instances, rôles, indicateurs et règles par lesquels le client oriente, pilote et contrôle la prestation ; le client reste responsable), distinguée du suivi technique, et appliquée aux constats de l'annexe 1.5 | 0,5 |
| a-2 | Trois instances de niveaux différents (stratégique, pilotage, opérationnel), chacune avec sa composition des deux côtés et sa fréquence, et la règle du point d'entrée unique | 0,5 |
| b | Deux indicateurs de suivi complets (formule, source, fréquence, cible, axe), mesurés par le groupe | 0,5 |
| c | Contenu de la clause d'audit : objet, auditeur, fréquence et préavis, accès, suites (au moins quatre éléments appliqués au cas) | 0,5 |

**Réponse attendue**

*La gouvernance de la relation* (0,5 pt)

La **gouvernance de la relation** avec un prestataire est l'ensemble des instances, des rôles, des indicateurs et des règles par lesquels le client oriente, pilote et contrôle la prestation tout au long du contrat ; elle ne se confond pas avec la gestion quotidienne des demandes, et elle part d'un principe : **externaliser une activité ne transfère pas la responsabilité** du SI ni des données au prestataire (annexe 1.8 ; F04 § 5 et § 7). Chez BRESCALIN, elle n'existe pas : niveaux de service écrits mais jamais mesurés, pénalités jamais appliquées faute de manquement « constaté », rapports d'une quarantaine de pages non lus, trois réunions sur quatre prévues, sans compte rendu, une demande sur quatre (3 000 sur 12 000) passée par le téléphone du technicien, hors de tout suivi, et aucune clause d'audit, alors que le groupe devra décider du renouvellement en 2030.

*Trois instances* (0,5 pt)

| Instance | Composition (groupe / ORBELTIS) | Fréquence | Rôle |
|---|---|---|---|
| **Comité stratégique** | le président ou vous, Mme LORVALIN, un directeur de concession associé / un dirigeant d'ORBELTIS et le directeur du compte | annuelle, et en 2030 avant la décision de renouvellement | orientations, satisfaction des concessions, évolution du périmètre, résultats de l'audit, préparation du renouvellement |
| **Comité de pilotage** | vous (présidence) ou Mme LORVALIN, le responsable du contrat au service des SI / le directeur du compte et le responsable du centre de services | trimestrielle, avec un compte rendu écrit et un relevé de décisions | niveaux de service mesurés par le groupe, pénalités appliquées, plan d'amélioration, risques, incidents majeurs |
| **Comité opérationnel** | le responsable du contrat et un référent par concession / le responsable du centre de services et les techniciens | mensuelle | demandes et incidents du mois, demandes passées hors du centre de services, changements programmés |

Règle associée : le **centre de services est le seul point d'entrée** ; les directeurs de concession cessent d'appeler directement le technicien, et chaque concession a un référent. Ce dispositif applique les bonnes pratiques de gestion des services d'ITIL 4 (niveaux de service, gestion des incidents et des changements), référentiel de bonnes pratiques et non norme (F02 § 5).

*Deux indicateurs de suivi* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Taux de respect du délai de résolution des incidents bloquants** | incidents bloquants du mois résolus en 4 heures ouvrées au plus / incidents bloquants du mois × 100 | outil de suivi des demandes d'ORBELTIS, extrait chaque mois par le service des SI et rapproché des signalements des concessions | mensuelle, au comité opérationnel ; trimestrielle, au comité de pilotage | 100 % (engagement du contrat) ; chaque incident bloquant résolu au-delà de 4 heures ouvrées est constaté au comité de pilotage, qui applique les pénalités prévues | processus |
| **Part des demandes enregistrées dans l'outil de suivi du centre de services** | demandes enregistrées dans l'outil / (demandes enregistrées + demandes reçues hors de l'outil, déclarées par le technicien) × 100 | outil de suivi des demandes et relevé mensuel des appels directs remis par ORBELTIS | mensuelle, au comité opérationnel | 95 % fin 2029 (environ 75 % en 2028 : 9 000 demandes dans l'outil, 3 000 hors de l'outil) | client |

Le premier rend mesurable un engagement écrit et jamais suivi ; le second fiabilise toutes les autres mesures : une demande traitée au téléphone n'entre dans aucun niveau de service.

*La clause d'audit* (0,5 pt)

À introduire d'un commun accord dès 2029 ou, au plus tard, au renouvellement, sans analyse juridique (F04 § 4) :
- **objet** : l'exactitude des rapports et des mesures des niveaux de service ; l'exploitation et la protection des serveurs qui portent les données des clients (sauvegardes, accès, gestion des changements) ; le respect des engagements de sécurité et de protection des données personnelles, en principe ; les sous-traitants éventuels d'ORBELTIS ;
- **auditeur** : le groupe ou un auditeur qu'il mandate, tenu à la confidentialité ;
- **fréquence et préavis** : un audit par an au plus en temps normal, avec un préavis fixé, et un audit possible après tout incident majeur ;
- **accès** : aux outils de suivi des demandes et aux données brutes, aux documents d'exploitation, aux personnes et aux locaux concernés ;
- **suites** : rapport remis au comité de pilotage, plan d'actions correctives d'ORBELTIS avec échéances, suivi jusqu'à leur clôture ; résultats présentés au comité stratégique.

**Réponses tolérées**
- Autres compositions ou fréquences cohérentes (comité de pilotage mensuel la première année), si les trois niveaux sont distincts et si le groupe y est représenté par ceux qui décident.
- Autres indicateurs complets : satisfaction des utilisateurs après la clôture d'une demande, disponibilité mensuelle des serveurs et du réseau mesurée par le groupe, part des demandes courantes traitées en 2 jours ouvrés, part des pénalités dues effectivement appliquées.
- Mention d'un accord de niveau de service interne (entre le service des SI et les concessions) qui prolonge les engagements d'ORBELTIS, en principe.

**Erreurs fréquentes**
- *Gouvernance de la relation confondue avec le suivi technique des tickets*, ou externalisation présentée comme un transfert de responsabilité (F04 § 7 ; `JUR-A05`).
- *Niveaux de service sans mesure par le client*, indicateurs repris des seuls rapports du prestataire, ou SLA et OLA confondus (ET-22).
- *Analyse juridique du contrat, procédure de choix d'un nouveau prestataire ou choix d'un autre type de contrat* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance de la relation | trois niveaux de comités ; rôle du client | F04 § 5 ; F02 § 6 | notion de cours |
| Niveaux de service et pénalités | engagements mesurables, mesure par le client | F04 § 3 ; ET-22 | notion de cours |
| Clause d'audit | objet, accès, fréquence, suites | F04 § 4 | notion de cours |
| ITIL 4 (PeopleCert) | gestion des services, des incidents et des changements, en principe | `itil_4` ; F02 § 5 | en vigueur [V] |

---

### 1.5 – Le plan qualité du logiciel de concession unique (1,5 point)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.f` « Mise en œuvre et contrôle du plan qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (projet, extrait du plan qualité, compte rendu de la revue de projet) et 1.8 (plan qualité d'un projet).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Rôle du plan qualité : document de référence, validé par le client et le prestataire, qui fixe les exigences de qualité et la façon de les atteindre et de les vérifier ; instrument de pilotage et de contrôle pour le groupe | 0,5 |
| a-2 | Trois insuffisances du plan de QUINSORAL, chacune appuyée sur l'extrait du plan et sur une conséquence constatée à la revue de projet | 0,5 |
| b | Deux moyens de contrôler l'application du plan jusqu'à la mise en service dans les concessions pilotes, précis et confiés au groupe | 0,5 |

**Réponse attendue**

*Le rôle du plan qualité* (0,5 pt)

Le **plan qualité** (ou plan d'assurance qualité) d'un projet est le document de référence, établi pour le projet et **validé par le client et par le prestataire**, qui fixe les objectifs de qualité et la façon de les atteindre et de les vérifier : organisation et responsabilités des deux parties, gestion des documents et des versions, revues, tests et recette, traitement des anomalies, critères d'acceptation et indicateurs (annexe 1.8 ; F05 § 6). Il sert au client à **piloter et contrôler** le prestataire, et aux deux parties à trancher un désaccord. Pour le logiciel de concession unique, qui remplacera les trois logiciels au cœur de l'activité des douze concessions, il conditionne la mise en service d'octobre 2029 dans les deux concessions pilotes.

*Trois insuffisances du plan de QUINSORAL* (0,5 pt)

1. **Des objectifs non mesurables et aucun critère d'acceptation** : « assurer un projet de qualité et la satisfaction du client » ne se vérifie pas, et le plan ne comporte ni critère d'acceptation ni indicateur ; rien ne permet de décider si le logiciel peut être mis en service en octobre 2029.
2. **Les rôles du groupe absents** : « le client désignera ses interlocuteurs » ; aucun responsable du projet au groupe, aucun utilisateur clé, personne pour arbitrer. Conséquence à la revue de mars : les deux concessions pilotes sont en désaccord sur le paramétrage de l'ordre de réparation et des remises, et personne ne tranche. Rédigé par l'intégrateur seul et jamais validé par le groupe, le plan ne l'engage pas et ne protège pas ses intérêts.
3. **Une recette et des anomalies non tracées** : la recette « effectuée par les utilisateurs » n'a ni cahier de recette, ni cas de test reliés aux exigences, ni procès-verbal ; les anomalies sont corrigées « dans les meilleurs délais ». Conséquence : 40 anomalies notées dans un tableur de QUINSORAL, sans gravité ni responsable de correction.

*Deux moyens de contrôler son application* (0,5 pt)

1. **Un plan revu, validé, puis vérifié à chaque jalon par le groupe** : le groupe désigne un chef de projet (maîtrise d'ouvrage) et des utilisateurs clés dans les deux concessions pilotes ; le plan est complété avec QUINSORAL (critères d'acceptation, rôles, gestion des versions, recette, classement des anomalies) et validé par le groupe ; à chaque comité de pilotage, puis lors d'une revue de passage avant la mise en service d'octobre 2029, le chef de projet du groupe vérifie, sur une liste de contrôle tirée du plan, que ce qui est prévu est fait ; la mise en service n'est décidée que si les critères d'acceptation sont atteints.
2. **Un suivi des anomalies et une recette tracés par le groupe** : un registre des anomalies partagé, où chaque anomalie a une gravité (bloquante, majeure, mineure), un responsable et une échéance, examiné à chaque comité ; une recette par les utilisateurs clés des deux concessions pilotes à partir d'un cahier de recette, conclue par un procès-verbal signé par le groupe, avec ou sans réserves ; une seule version du dossier de paramétrage, datée, dans un espace documentaire commun. La prochaine revue de projet est fixée sans attendre.

**Réponses tolérées**
- Autre insuffisance : documents échangés par courriel, sans gestion des versions (deux versions du dossier de paramétrage circulent), si elle est rattachée à une conséquence de l'annexe.
- Autres moyens de contrôle : revue qualité par un tiers ou par un audit interne à mi-parcours ; ISO 9001:2026 citée comme norme de management de la qualité, en principe, sans démarche à conduire.
- Contrôle formulé par des indicateurs de suivi des anomalies, s'il reste un moyen de contrôle de l'application du plan.

**Erreurs fréquentes**
- *Rédaction complète d'un nouveau plan qualité* au lieu de sa critique et du contrôle de son application (`JUR-T07`).
- *Plan qualité confondu avec le planning du projet*, ou maîtrise d'ouvrage et maîtrise d'œuvre inversées (ET-32).
- *Chiffrage du projet, analyse d'écarts ou choix d'une méthode de projet* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Plan d'assurance qualité, recette | contenu, critères d'acceptation, recette, classement des anomalies, procès-verbal | F05 § 6 | notion de cours |
| Acteurs du projet | maîtrise d'ouvrage, maîtrise d'œuvre, utilisateurs clés, comités | F05 § 1 ; F02 § 6 ; ET-32 | notion de cours |
| ISO 9001:2026 | management de la qualité, en principe (réponse tolérée) | `iso_9001_2026` ; F05 § 6 | en vigueur [S] |

---

### 1.6 – Les connaissances des ateliers sur les véhicules électriques et hybrides (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.a` « Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (constats, témoignages), 1.4 (assistant d'IA générative), 1.1 (plan « BRESCALIN 2032 ») et 1.8 (gestion des connaissances, IA générative).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a | Gestion des connaissances définie (outils, processus, culture ; savoirs tacites et explicites), objectif relié au plan « BRESCALIN 2032 » et aux constats de l'annexe 1.7, dispositif, et gouvernance (rôles du commanditaire, de l'animateur, des experts valideurs, des contributeurs et du service des SI ; règles de validation et de mise à jour) | 0,5 |
| b | Deux indicateurs de pilotage complets (formule, source, fréquence, cible, axe), reliés aux constats | 0,5 |
| c | Deux leviers d'appropriation appliqués aux ateliers | 0,5 |

**Réponse attendue**

*Objectif, dispositif et gouvernance* (0,5 pt)

La **gestion des connaissances** organise l'identification, la formalisation, le partage, la mise à jour et la réutilisation des connaissances, tacites (dans la tête des personnes) et explicites (formalisées) ; elle combine **outils, processus et culture**, et ne se réduit pas à un espace documentaire : celui de l'après-vente, créé en 2027 et abandonné, le montre (annexe 1.8 ; F06 § 1 et § 2 ; ET-21).

- **Objectif**, relié à l'objectif 2 du plan (développer l'après-vente) : que d'ici 2031 tout technicien des douze concessions trouve rapidement la solution **validée** d'une panne de véhicule électrique ou hybride déjà résolue dans le groupe, et que les trois experts se consacrent aux cas nouveaux. L'enjeu grandit vite : 9 % des véhicules entrés à l'atelier en 2026, 22 % en 2028, soit environ 35 000 interventions ; le savoir tient aujourd'hui dans la tête de trois experts pour douze concessions, et les retours d'expérience se perdent (« je l'ai notée dans mon téléphone »).
- **Dispositif** : une **base de connaissances de l'après-vente**, point d'entrée unique, classée par marque, modèle et symptôme, qui renvoie aux méthodes des constructeurs dans leurs portails (sans les recopier) et contient des **fiches de solution** issues des retours d'expérience des ateliers, validées par un expert ; un **formulaire de demande d'aide** aux experts relié à la base, qui remplace une partie des appels ; une **communauté des ateliers** (chefs d'atelier et techniciens), qui partage chaque mois les cas nouveaux. L'assistant d'IA générative n'y entre qu'ensuite, pour rechercher dans les fiches validées en citant ses sources, sous le contrôle d'un technicien : il ne répond pas seul aux questions techniques, car ses réponses plausibles peuvent être fausses (annexe 1.4).

*La gouvernance* (dans l'item a)

| Rôle | Titulaire | Responsabilités |
|---|---|---|
| Commanditaire | M. Gilles MONTARGUEL, directeur de l'après-vente | fixe l'objectif, donne le temps nécessaire, arbitre, suit les indicateurs |
| Animateur (gestionnaire des connaissances) | un chef d'atelier désigné, avec du temps réservé | anime la communauté, relance les contributions, veille à la mise à jour |
| Experts valideurs | M. Damien FERNASSE et les deux autres experts des batteries | valident chaque fiche de solution et la revoient chaque année ou à chaque changement de méthode d'un constructeur |
| Contributeurs | techniciens et chefs d'atelier des douze concessions | rédigent un retour d'expérience après chaque panne nouvelle résolue |
| Service des SI | Mme Sophie LORVALIN | outil, accès depuis l'atelier, lien avec le logiciel de concession unique, règles d'usage de l'IA |

Règles : chaque fiche a un auteur, un valideur, une date de validation et une date de revue ; une fiche non revue depuis un an est signalée ; une fiche devenue fausse est retirée.

*Deux indicateurs de pilotage* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des fiches de solution validées et revues depuis moins de 12 mois** | fiches de solution validées par un expert et revues depuis moins de 12 mois / fiches de solution publiées × 100 | base de connaissances de l'après-vente (date de validation, date de dernière revue, valideur) | trimestrielle, au comité de direction de l'après-vente | au moins 90 % à partir de 2030 (aucune mise à jour depuis 2027 dans l'espace documentaire) | apprentissage |
| **Part des demandes d'aide aux experts résolues par la base de connaissances** | demandes d'aide sur l'électrique closes par un renvoi à une fiche existante / demandes d'aide sur l'électrique adressées aux experts × 100 | formulaire de demande d'aide aux experts, relié à la base de connaissances | mensuelle, au directeur de l'après-vente | 50 % fin 2030 (aucune aujourd'hui : toutes les questions passent par le téléphone des trois experts) | processus |

*Deux leviers d'appropriation* (0,5 pt)

1. **Intégrer la base au travail quotidien** : elle s'ouvre depuis l'ordre de réparation du logiciel de concession unique et depuis les postes de l'atelier ; une demande d'aide passe d'abord par la base, et l'expert qui résout un cas nouveau le fait écrire en fiche : il répond une fois au lieu de cent (« je passe ma journée au téléphone »).
2. **Donner du temps et de la reconnaissance** : du temps réservé chaque semaine aux experts et à l'animateur pour rédiger et valider ; les auteurs des fiches cités et remerciés lors de la réunion mensuelle de la communauté ; l'exemplarité de M. MONTARGUEL, qui fait des fiches validées la référence des ateliers.

**Réponses tolérées**
- Autre objectif chiffré ou formulé autrement (réduire l'attente des véhicules électriques, garder le savoir des experts), s'il est relié au plan et aux constats.
- Autres indicateurs complets : délai moyen de réponse à une demande d'aide, part des concessions qui ont publié au moins une fiche dans le trimestre, nombre de consultations utiles des fiches par technicien.
- Autres leviers : communauté de pratique animée, valorisation des contributions dans les objectifs des chefs d'atelier, binômes entre un expert et un technicien de chaque concession, si la gestion des compétences n'est pas traitée.
- Lecture par les savoirs tacites et explicites (le retour d'expérience rend explicite un savoir tacite), sans développement du modèle SECI.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil documentaire* (« rouvrir l'espace documentaire », « installer un wiki ») (ET-21 ; limite du programme).
- *Assistant d'IA présenté comme la solution qui remplace les experts*, sans validation ni sources (ET-19).
- *Gestion des compétences traitée* (recrutement, plan de formation, habilitations) : non demandée ; limite du programme (`JUR-T07`).
- *Stratégie sans lien avec les constats et les témoignages* (`JUR-T01` ; `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des connaissances | savoirs tacites et explicites ; dispositif, gouvernance, appropriation | F06 § 1 et § 2 ; ET-21 | notion de cours |
| IA générative et AI Act | recherche dans une base validée, contrôle humain ; maîtrise de l'IA depuis le 02/02/2025 | `ai_act` ; F13 § 3 et § 4 | en vigueur ; application échelonnée [V] |
