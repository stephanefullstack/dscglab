# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 89 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire ; § 6.2, entrepôt, lac et données de référence ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie et archivage ; § 8.6, pseudonymisation et anonymisation), F08 décisionnel et visualisation (§ 1, chaîne de traitement ; § 2, méthodes d'analyse ; § 3, indicateurs ; § 4, qualité des données ; § 7, pièges), F09 performance du SI (§ 4, tableau de bord et indicateurs à cinq champs ; § 4.3, revue et amélioration continue), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre des traitements ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 L'architecture des données des bateaux connectés | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 3,5 |
| 2.2 Les pannes des moteurs électriques | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model | 4 |
| 2.3 Le cycle de vie des données de navigation | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression | 2 |
| 2.4 Le pilotage de l'offre « Bord Sérénité » | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2,5 |
| **Dossier 2 – Organiser, analyser et gouverner les données des bateaux connectés** |  | **12** |

Répartition indicative : connaissances (architecture orientée données, lac, entrepôt et données de référence, étapes de la chaîne de traitement, méthodes d'analyse descriptive, exploratoire et prédictive, cycle de vie et distinction entre stockage et archivage, principes du RGPD, revue d'un dispositif de pilotage et amélioration continue) environ 2 points (l'item 2.1-1 et la moitié des items 2.2 a-1, 2.2 c-1, 2.3-1, 2.4 a-1 et 2.4 b-4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10 points, soit plus de 80 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

Aucune règle de droit n'est attendue : les garanties accordées aux propriétaires et les durées de conservation sont des faits donnés par l'énoncé ; aucun droit de la consommation, du travail ou des contrats, aucune analyse juridique des données personnelles, aucun calcul statistique, aucun algorithme, aucune requête, aucun chiffrage et aucune analyse d'écarts ne sont demandés.

---

### 2.1 – L'architecture des données des bateaux connectés (3,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », appliquée à des flux massifs de capteurs embarqués et à des sources de gestion structurées : zones de stockage, données de référence, traitements en continu et par lots, restitutions par public, limites. Limites : aucun schéma technique d'infrastructure, aucun dimensionnement, aucun choix d'éditeur, aucun modèle de données ni aucune requête ; ce n'est pas la comparaison générale de l'entrepôt et du lac.

**Annexes mobilisées** : annexe 2.1 (sources, fréquences et volumes ; base unique de la plateforme de NIMBARELLE ; identifiants différents et 150 boîtiers non rattachés ; consolidation manuelle de quatre jours ; extractions de trois semaines ; équipe de deux personnes ; besoins de la directrice des services, du bureau d'études, du comité de direction et des propriétaires) ; annexe 1.1 (5 000 bateaux connectés, PGI de 2012, portail des concessionnaires, plateforme en nuage, application des propriétaires) ; annexe 2.5 (DAMA-DMBOK) ; annexe 2.3 (positions, données personnelles).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Architecture orientée données définie (sources, zones, traitements, restitutions, gouvernance) ; lac, entrepôt et données de référence situés comme complémentaires et reliés aux sources du cas | 0,5 |
| 2 | Zones du lac appliquées aux messages des boîtiers et aux extraits des autres sources (données brutes, nettoyées, préparées par usage), avec le rôle de chacune | 0,5 |
| 3 | Référentiel des bateaux (numéro de coque, boîtiers successifs, propriétaire, concessionnaire) et zone de pilotage structurée pour l'entrepôt de données, justifiés par les identifiants différents et la consolidation manuelle | 0,5 |
| 4 | Traitement en continu réservé aux alarmes et à la position actuelle, justifié par l'alerte du concessionnaire en quelques minutes | 0,5 |
| 5 | Traitements par lots (nettoyage, rattachement, sources de gestion, historique, rapport mensuel, purges), justifiés par les besoins du bureau d'études et du comité de direction | 0,5 |
| 6 | Restitutions adaptées à chaque public : concessionnaires, propriétaires, ingénieurs, comité de direction, direction des services | 0,5 |
| 7 | Deux limites argumentées et tirées du cas | 0,5 |

**Réponse attendue**

**La définition** (0,5 pt) : une **architecture orientée données** organise le système d'information autour des données et de leurs usages : elle précise les sources, les zones où les données sont conservées selon leur degré de préparation, les traitements qui les font passer d'une zone à l'autre, les restitutions destinées à chaque public et les règles de gouvernance (qualité, accès, conservation) qui s'appliquent à chaque zone (F07 § 6.2 ; l'architecture des données est l'un des domaines du DAMA-DMBOK, annexe 2.5). Elle combine trois briques complémentaires, et non concurrentes :
- le **lac de données** conserve des données brutes et variées, dont la structure est définie à la lecture : il convient aux messages des boîtiers, nombreux (environ 90 millions en 2027, 1 000 bateaux de plus chaque année) et hétérogènes (positions, mesures, alarmes) ;
- l'**entrepôt de données** intègre, historise et structure à l'avance des données choisies pour le pilotage : il convient au rapport du comité de direction ;
- le **référentiel des données de référence** gère une seule fois les données partagées par toutes les applications : ici, l'identité de chaque bateau.

**Les zones de stockage** (0,5 pt pour les zones, 0,5 pt pour le référentiel et la zone de pilotage), sur la plateforme en nuage de NIMBARELLE, qui reçoit déjà les messages :
- **zone des données brutes** : chaque message est conservé tel qu'il arrive, avec sa date de réception, ainsi que les extraits quotidiens du PGI, du portail et de l'application ; elle sert de point de départ et permet de refaire un traitement ; accès réservé à l'équipe des données ; durée de conservation courte, fixée par les règles du cycle de vie (question 2.3) ;
- **zone des données nettoyées** : messages dédoublonnés, datés de l'heure de la mesure, valeurs impossibles signalées, chaque message rattaché au numéro de coque ; les positions y sont séparées des données techniques des moteurs et des batteries, pour que chaque usage n'accède qu'à ce dont il a besoin ;
- **zone des données préparées par usage** : la **zone de pilotage**, structurée comme un entrepôt de données (faits : alarmes, pannes, heures de fonctionnement, abonnements ; axes d'analyse : bateau, modèle, moteur, concessionnaire, pays, mois), qui alimente le rapport du comité de direction ; l'**espace d'analyse de fiabilité** du bureau d'études (deux ans d'historique technique en ligne, l'historique plus ancien étant restitué depuis l'archive, rapprochées des modèles, des options et des demandes de garantie, sans identité des propriétaires) ; les **données de navigation agrégées** sans moyen d'identification (heures et zones par modèle, par pays et par mois) ;
- le **référentiel des bateaux** : un identifiant unique, le numéro de coque, auquel sont rattachés les boîtiers successifs (numéros de série, dates de pose et de remplacement), le propriétaire actuel (compte de l'application) et le concessionnaire ; il est mis à jour à chaque événement (livraison, pose ou remplacement d'un boîtier, revente), remplace le tableur de l'usine du site intérieur et commence par le rattachement des 150 boîtiers orphelins. Sans lui, aucun rapprochement entre les boîtiers, le PGI et l'application n'est fiable, et la consolidation manuelle de quatre jours continuerait.

**Les traitements** (0,5 pt pour le continu, 0,5 pt pour les lots) se choisissent selon l'urgence du besoin :
- **en continu**, au fil de l'arrivée des messages, seulement pour ce qui ne peut pas attendre : une **alarme grave** (surchauffe, eau dans la cale) est reconnue dès son arrivée, rattachée au bateau par le référentiel, puis transmise en quelques minutes au concessionnaire du bateau, avec le propriétaire et l'historique technique, en plus de la notification au propriétaire ; la **position actuelle** est mise à jour pour l'application. Traiter tout en continu serait inutile et coûteux ;
- **par lots**, à intervalles réguliers (chaque nuit, chaque mois) : nettoyage et rattachement des messages de la veille, chargement des extraits du PGI (livraisons, options, demandes de garantie), du portail (concessionnaires) et de l'application (comptes, souscriptions), mise à jour de l'historique de fiabilité et de la zone de pilotage, production automatique du rapport mensuel, purges prévues par le cycle de vie. Les analyses de fiabilité et le rapport du comité de direction ont besoin de données complètes et contrôlées, pas instantanées.

**Les restitutions** (0,5 pt), par public :
- **concessionnaires** : alertes en quelques minutes et fiche technique du bateau, dans le portail ;
- **propriétaires** : position, alarmes et historique des sorties dans l'application, qui lit désormais les données nettoyées et non plus la base brute ;
- **ingénieurs du bureau d'études** : espace d'analyse en libre accès pour eux, sans attendre trois semaines une extraction de NIMBARELLE ; les deux dernières années y sont en ligne, l'historique plus ancien est restitué depuis l'archive (question 2.3) ou conservé sous forme d'indicateurs agrégés ;
- **comité de direction** : rapport mensuel produit sans ressaisie, dès le début du mois, avec des définitions communes qui rendent les chiffres comparables d'un mois sur l'autre ;
- **direction des services** : suivi des abonnés à « Bord Sérénité » et des alertes transmises (question 2.4).

**Deux limites** (0,5 pt) parmi :
- **les compétences et la charge** : l'équipe des données compte deux personnes ; un lac sans catalogue, sans propriétaires ni règles devient un « marécage » de données que personne ne sait exploiter : l'architecture suppose une gouvernance et des compétences qu'il faut prévoir ;
- **les coûts et la dépendance** : les coûts du nuage croissent avec le nombre de bateaux et le volume des messages ; tout concentrer chez NIMBARELLE accroît la dépendance à cet hébergeur (réversibilité, maîtrise de la localisation des données) ;
- **la qualité à la source** : l'architecture ne répare ni les boîtiers muets, ni l'horodatage des messages renvoyés, ni les boîtiers non rattachés ; des données fausses à l'entrée restent fausses à la sortie ;
- **le délai réel des alertes** : un bateau hors de portée du réseau mobile n'envoie ses alarmes qu'au retour à la côte : le « quasi temps réel » ne peut pas être promis en mer ;
- **l'exposition des données personnelles** : réunir positions et identités dans une même plateforme augmente l'enjeu d'une fuite ; accès par usage et séparation des positions sont indispensables (question 2.3).

**Réponses tolérées**
- Plateforme unique qui combine le lac et l'entrepôt (souvent appelée *lakehouse*), si les zones, les traitements et les usages sont décrits.
- Autres noms des zones (atterrissage, données conformées, données d'exploitation ; ou zones « bronze, argent, or »), si leur rôle est expliqué.
- Entrepôt distinct du lac, hébergé ailleurs, si le choix est justifié.
- Référentiel des bateaux porté par la dimension « bateau » de l'entrepôt, si son rôle de référence unique pour toutes les applications est expliqué.

**Erreurs fréquentes**
- *Entrepôt et lac confondus* (`ET-24`), ou présentés comme des solutions concurrentes dont il faudrait choisir une seule.
- *Schéma d'infrastructure* (serveurs, réseaux, débits) au lieu d'une architecture des données (`JUR-T12`) — exclu par l'énoncé.
- *Tout en temps réel* — sans distinguer ce qui doit être traité en continu (alarmes) de ce qui peut l'être par lots.
- *Oubli du référentiel des bateaux* — alors que les identifiants différents et les boîtiers orphelins empêchent tout rapprochement.
- *Architecture réduite à un outil ou à un éditeur* (`ET-05`, `JUR-D02`).
- *Modèle de données ou requête* (`JUR-T07`) — non demandés.
- *Comparaison générale sans application aux sources et aux besoins du cas* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt, lac et données de référence : définitions et choix | définitions et méthode | F07 § 1 et 6.2 | notion de cours |
| Chaîne de traitement et restitutions | méthode | F08 § 1 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | l'architecture des données parmi les domaines de la gestion des données | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |

---

### 2.2 – Les pannes des moteurs électriques (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », appliquée aux données des capteurs des vedettes électriques, avec un nettoyage décrit et non exécuté (capteurs muets, valeurs aberrantes, doublons) ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », constats tirés de deux tableaux et choix justifié de la méthode qui sert un nouveau service. Limites : aucun calcul statistique, aucun algorithme, aucun modèle construit ; aucune marque d'outil ; aucune expertise mécanique ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.2 (parc de 300 vedettes électriques, dont 280 connectées ; deux moteurs ; pannes connues par les demandes de garantie et rapprochées à la main ; capteurs muets, valeurs impossibles, doublons, horodatage, compteur remis à zéro ; loueurs ; hypothèse du bureau d'études ; demande du président-directeur général ; projet d'abonnement d'entretien ; tableaux B et C) ; annexe 2.1 (circuit des messages, référentiel absent) ; annexe 1.1 (« VORTANEL 2031 » : services de 8 % à 20 % du chiffre d'affaires, retours sous garantie divisés par deux).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Étapes de la chaîne de traitement rappelées ; collecte appliquée (sources, horodatage à la mesure, contrôle de réception) | 0,5 |
| a-2 | Nettoyage décrit : capteurs muets signalés et traités comme données manquantes, valeurs aberrantes repérées, vérifiées et tracées, doublons supprimés par une clé ; correction à la source | 0,5 |
| a-3 | Structuration (rattachement au bateau, aux pannes, au moteur et à l'usage), analyse et restitution appliquées, avec les responsables | 0,5 |
| b-1 | Premier constat tiré du rapprochement d'au moins deux informations et interprété | 0,5 |
| b-2 | Deuxième constat argumenté de même | 0,5 |
| b-3 | Troisième constat argumenté de même | 0,5 |
| c-1 | Analyses descriptive, exploratoire et prédictive distinguées ; analyse prédictive recommandée, appuyée sur l'exploration, limitée d'abord au moteur de 60 kW et reliée à la demande du président-directeur général et à l'abonnement d'entretien | 0,5 |
| c-2 | Deux conditions de réussite argumentées et tirées du cas | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.2 a) – La chaîne de traitement des données des capteurs*

**Les étapes** (0,5 pt avec la collecte) : une chaîne de traitement des données conduit des données brutes à la décision par étapes successives : **collecte**, **nettoyage**, **structuration** (intégration, rapprochement, stockage organisé), **analyse** et **restitution**, avant la décision et l'action (F08 § 1). C'est une démarche, avec ses règles et ses responsables, et non un outil (`JUR-D01`).

- **Collecte** : messages des boîtiers des 280 vedettes connectées (température, régime et heures de fonctionnement du moteur, alarmes), complétés par le PGI (modèle, moteur, date de livraison, demandes de garantie qui révèlent les pannes), l'application (propriétaire, abonnement) et le portail (concessionnaire). Deux règles dès la collecte : chaque message porte l'heure de la mesure, et non celle de l'envoi, et un identifiant unique ; la réception est surveillée, et un boîtier silencieux en saison est signalé.

**Le nettoyage** (0,5 pt), décrit et non exécuté :
- **messages en double** (environ 8 % des messages) : repérés par une clé, numéro du boîtier, heure de la mesure et type de message ; un seul exemplaire est gardé. Sinon, les alarmes et les heures sont comptées deux ou trois fois, et les alertes partent en double, ce que reprochent déjà les avis des utilisateurs (annexe 2.4) ;
- **capteurs muets** (environ 10 % des vedettes connectées) : un boîtier sans message depuis un délai fixé est classé « muet » ; sa période de silence est une **donnée manquante**, jamais une absence d'alarme ni un bon état ; le concessionnaire et le propriétaire sont prévenus pour réparer. Cinq des 39 pannes sont survenues pendant un tel silence ;
- **valeurs aberrantes** (environ 5 % des vedettes envoient des températures impossibles) : repérées par une plage de valeurs possibles fixée par le bureau d'études ; elles sont signalées, écartées des analyses et conservées avec leur motif, et **vérifiées avant d'être exclues** : une température très élevée mais possible peut annoncer une panne ; le capteur défaillant est remplacé ;
- **compteur d'heures remis à zéro** : les heures cumulées de la vedette sont reconstituées à partir des boîtiers successifs du référentiel des bateaux ;
- chaque rejet ou correction est noté dans un **journal**, et les causes sont corrigées à la source (horodatage du boîtier, abonnements de communication, capteurs) plutôt que chaque mois dans les données.

**Structuration, analyse et restitution** (0,5 pt) :
- **structuration** : chaque message est rattaché au numéro de coque, donc au moteur, à la date de livraison, au type de propriétaire (loueur ou plaisancier) et aux pannes, automatiquement et non plus à la main ; on obtient, pour chaque vedette et chaque jour, les heures de fonctionnement, la température la plus haute et les alarmes, et pour chaque panne les données des 30 jours qui la précèdent ;
- **analyse** : taux de pannes par moteur et par tranche d'heures, alarmes avant les pannes, comparaison à heures égales des loueurs et des plaisanciers (questions b et c) ;
- **restitution** : tableau de fiabilité par moteur pour le bureau d'études et la directrice des services, alertes aux concessionnaires, indicateurs du rapport mensuel ;
- **responsables** : l'équipe des données de la DSI fait fonctionner la chaîne ; le bureau d'études fixe la définition d'une panne et les plages de valeurs possibles ; la direction des services décide des suites données aux alertes.

*2.2 b) – Trois constats*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations rapprochées, leur interprétation, la conséquence) :

1. **Le moteur de 60 kW concentre les pannes.** Il équipe la moitié des vedettes connectées (140 sur 280), mais compte 31 des 39 pannes, environ huit sur dix : 22 pannes pour 100 vedettes, contre 6 pour le moteur de 30 kW. *Conséquence* : la prévention et le futur abonnement d'entretien doivent viser d'abord le moteur de 60 kW.
2. **Pour le moteur de 60 kW, les pannes augmentent nettement avec l'usage ; pour celui de 30 kW, non.** Le taux passe de 6 à 20 puis à 45 pannes pour 100 vedettes quand les heures de fonctionnement passent de moins de 200 h à plus de 400 h : c'est le profil d'une usure, compatible avec l'hypothèse du refroidissement, qui reste à démontrer. Pour le moteur de 30 kW, le taux reste de 5 à 6 pour 100 quelle que soit la durée d'usage : ses pannes paraissent accidentelles. *Conséquence* : les pannes du moteur de 60 kW sont en partie prévisibles par les heures de fonctionnement, celles du moteur de 30 kW ne le sont pas avec ces données.
3. **L'alarme de température est un signal utile mais imparfait.** Elle précède 22 des 31 pannes du moteur de 60 kW, environ sept sur dix ; mais une seule des vedettes de 60 kW qui l'émettent sur trois tombe en panne dans le mois (22 sur 70). Pour le moteur de 30 kW, 6 pannes sur 8 surviennent sans aucune alarme, et une seule des 30 vedettes qui ont émis une alarme est tombée en panne. *Conséquence* : intervenir à chaque alarme multiplierait les visites inutiles ; il faut combiner l'alarme avec les heures de fonctionnement et l'évolution des températures.
4. **Les données sont trop fragiles pour conclure sans précaution.** Cinq pannes sur 39 n'ont aucune donnée (boîtier muet), environ 10 % des vedettes sont muettes, 5 % envoient des valeurs impossibles, 8 % des messages sont en double, et le compteur d'heures repart à zéro au remplacement du boîtier, ce qui peut classer une vedette dans une mauvaise tranche ; 39 pannes en trois ans forment un petit échantillon. *Conséquence* : fiabiliser la chaîne (question a) avant de bâtir un service sur ces chiffres.
5. **L'effet « loueur » est sans doute un effet d'usage.** Les loueurs possèdent un quart des vedettes électriques connectées et ont subi la moitié des pannes, mais leurs vedettes naviguent trois fois plus d'heures : à heures égales, l'écart pourrait disparaître. *Conséquence* : comparer à heures égales avant de conclure ; un lien entre deux chiffres n'est pas une cause (F08 § 7).

*2.2 c) – La méthode d'analyse et ses conditions de réussite*

**Les méthodes et le choix** (0,5 pt) (F08 § 2) :
- l'**analyse descriptive** dit ce qui s'est passé : nombre de pannes, taux par moteur et par tranche d'heures ; c'est le niveau des tableaux de l'annexe ;
- l'**analyse exploratoire** cherche à comprendre pourquoi : elle croise les données (heures, alarmes, usage) pour repérer des motifs et formuler des hypothèses, comme celle de l'usure du refroidissement ;
- l'**analyse prédictive** estime ce qui va se passer à partir des données passées, par exemple la probabilité qu'une vedette tombe en panne dans les semaines à venir ; elle s'interprète et se discute, elle ne se construit pas à l'examen.

La demande du président-directeur général (« savoir quelles pannes on peut prévoir avant que le client ne les subisse ») et la promesse de l'abonnement d'entretien (intervenir avant la panne) appellent une **analyse prédictive**. Elle s'appuie sur l'exploration déjà engagée, qui a révélé un motif pour le moteur de 60 kW (usure liée aux heures, alarmes de température) : chaque jour, un **score de risque** par vedette de 60 kW, tiré des heures de fonctionnement, des alarmes, de l'évolution des températures et de l'usage, signale au concessionnaire les vedettes à visiter en priorité ; le concessionnaire et le bureau d'études décident de l'intervention. Elle est limitée d'abord au moteur de 60 kW : pour celui de 30 kW, les données ne montrent aucun signal annonciateur. La science des données qui construit cette prévision se distingue de l'informatique décisionnelle qui décrit l'existant (`ET-25`). Elle sert « VORTANEL 2031 » : un service nouveau qui fait croître les services, et moins de pannes subies sous garantie.

**Deux conditions de réussite** (0,5 pt) parmi :
- **des données fiables et en nombre suffisant** : la chaîne de la question a) en état de marche (doublons, boîtiers muets, horodatage, heures reconstituées) ; des pannes enregistrées systématiquement et rattachées au bateau, y compris après la fin de la garantie et pour les réparations faites par les ateliers des concessionnaires ; un historique plus long, car 39 pannes ne suffisent pas pour une prévision robuste : commencer par des règles simples, validées par le bureau d'études, puis les enrichir ;
- **une prévision validée et dont les erreurs sont mesurées** : la tester sur les pannes passées, mesurer les pannes manquées et les fausses alertes (aujourd'hui, deux vedettes de 60 kW sur trois qui ont émis une alarme de température ne sont pas tombées en panne dans le mois), la réviser régulièrement ; une prévision n'est jamais infaillible : l'abonnement doit promettre de réduire le risque de panne, et non l'absence de panne ;
- **une organisation qui transforme l'alerte en intervention** : des concessionnaires prévenus, disposant des pièces et d'un créneau d'atelier, qui enregistrent ensuite ce qu'ils ont trouvé, ce qui améliore la prévision ; un responsable désigné (le bureau d'études pour la prévision, la direction des services pour le service) ;
- **des données techniques séparées des positions** : la prévision n'a besoin ni de l'identité des propriétaires ni de leurs trajets (question 2.3).

**Réponses tolérées**
- Analyse exploratoire recommandée comme première étape, puis analyse prédictive, si le candidat montre que la prévision est le but.
- Analyse prescriptive citée en prolongement (planifier les visites des ateliers), si elle n'est pas présentée comme la réponse immédiate.
- Expression « maintenance prédictive », si la méthode d'analyse est bien expliquée.
- Autres constats (part des pannes des vedettes de plus de 400 h, boîtiers muets avant la panne), s'ils rapprochent au moins deux informations de l'annexe et débouchent sur une conséquence.
- Remarque que les vedettes aux heures élevées ont eu plus de temps pour tomber en panne (effet d'exposition) : elle est juste, et c'est pourquoi le profil plat du moteur de 30 kW sert de point de comparaison.

**Erreurs fréquentes**
- *Valeurs aberrantes supprimées sans vérification* (F08 § 7) — une température élevée peut être le signe de la panne.
- *Boîtier muet compté comme « aucune alarme »* — il fausse la part des pannes sans signal annonciateur.
- *Corrélation présentée comme causalité* (`ET-26`) — « les loueurs abîment les moteurs », sans voir l'effet des heures de fonctionnement ; ou l'hypothèse du refroidissement tenue pour démontrée.
- *Prévision présentée comme infaillible* (`ET-19`) — « plus aucune panne avec l'abonnement ».
- *Prévision étendue au moteur de 30 kW* — aucune donnée ne la permet.
- *Calcul statistique, algorithme ou outil imposé* (`JUR-T07`) — non demandés.
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) ou *constat sans conséquence* (`JUR-T03`).
- *Données passées extrapolées sans précaution* (`JUR-D06`) — 39 pannes en trois ans.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement : collecte, nettoyage, structuration, analyse, restitution | méthode | F08 § 1 | notion de cours |
| Qualité des données : doublons, valeurs manquantes, valeurs aberrantes, correction à la source | méthode | F08 § 4 ; F07 § 8.3 | notion de cours |
| Analyses descriptive, exploratoire, prédictive et prescriptive | définitions | F08 § 2 | notion de cours |
| Corrélation et causalité, prudence d'interprétation | méthode | F08 § 7 | notion de cours |

---

### 2.3 – Le cycle de vie des données de navigation (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », appliquées aux positions des bateaux, avec les durées de conservation fixées par l'énoncé, l'événement de la revente et les principes du RGPD. Limites : RGPD en principe d'après l'annexe 2.5, sans base légale à qualifier ni droits des personnes à détailler ; aucune durée légale ; aucun historique partagé du bateau ; aucune sécurité technique.

**Annexes mobilisées** : annexe 2.3 (positions conservées sans limite, usages, 12 tableurs dont 3 nominatifs, 300 reventes en 2027, accès de l'ancien et du nouveau propriétaire, archivage froid de NIMBARELLE, trois courriels, charte de 2024, durées fixées par le comité de direction) ; annexe 2.5 (principes du RGPD) ; annexe 2.1 (base unique de la plateforme, identifiants).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Cycle de vie défini (cinq étapes, durée, sort final et responsable pour chaque catégorie de données) ; stockage et archivage distingués ; principes du RGPD appliqués aux positions (finalités, minimisation, conservation limitée), charte de 2024 critiquée | 0,5 |
| 2 | Création et stockage : collecte limitée aux finalités, catégorie et date de fin attachées à chaque donnée, positions séparées des données techniques, accès par usage, copies dans des tableurs supprimées | 0,5 |
| 3 | Usage et archivage : chaque usage relié à sa finalité (propriétaire, bureau d'études, service commercial) ; archivage froid réservé aux données techniques, refus de « tout mettre sans limite » | 0,5 |
| 4 | Suppression : purge à 12 mois, revente (accès de l'ancien propriétaire coupé, ses trajets supprimés dans le mois, données techniques gardées avec le bateau), suppression des archives au terme, preuve ; réponse aux courriels | 0,5 |

**Réponse attendue**

**Le cycle de vie et les principes** (0,5 pt) : le **cycle de vie des données** décrit les étapes par lesquelles passe une donnée : **création**, **stockage**, **usage**, **archivage** et **suppression** ; pour chaque catégorie de données, il fixe une durée de conservation, un sort final (archivage puis suppression, ou suppression directe) et un responsable (F07 § 8.4). **Stocker n'est pas archiver** : le stockage conserve les données actives, accessibles pour l'usage courant ; l'archivage les met à part, avec un accès restreint, pour un besoin défini (garantie, analyse de fiabilité) et pendant une durée fixée, à l'issue de laquelle elles sont supprimées. Les positions d'un bateau rattachées à son propriétaire sont des **données personnelles** (annexes 2.3 et 2.5) : elles ne sont collectées que pour des finalités définies (l'application, les alarmes), limitées à ce qui est nécessaire et conservées pendant une durée limitée. La charte de 2024 (« tant que le boîtier est actif ») ne respecte pas ce principe : plus de 100 millions de positions sont conservées depuis 2024 sans limite.

**Création et stockage** (0,5 pt) :
- *Création* : les positions ne sont collectées que pour les finalités de l'application (position, historique des sorties, alarmes de sortie de zone) ; le propriétaire en est informé ; dès son arrivée, chaque donnée reçoit sa **catégorie** (position rattachée au propriétaire, donnée technique rattachée au numéro de coque, donnée agrégée) et sa **date de fin de conservation**. Les positions sont séparées des données techniques dès l'entrée dans la plateforme : c'est la protection des données dès la conception (F15 § 4). La revente devient un **événement enregistré** dans le référentiel des bateaux, déclaré par le vendeur, par l'acheteur quand il rattache le bateau à son compte ou par le concessionnaire.
- *Stockage* : positions détaillées en ligne pendant 12 mois au plus, dans une zone dont l'accès est réservé à l'application et au personnel qui en a besoin ; données techniques rattachées au numéro de coque, sans position ni identité, dans l'espace de fiabilité ; aucune copie dans des tableurs : les 12 tableurs sont recensés, les 3 qui contiennent des noms et des adresses sont supprimés, les autres remplacés par des données agrégées ; le registre des traitements est mis à jour avec la déléguée à la protection des données (F15 § 2).

**Usage et archivage** (0,5 pt) :
- *Usage* : chaque usage est relié à sa finalité. Le propriétaire ne voit que les positions de la période où le bateau lui appartient. Le bureau d'études travaille sur les données techniques et sur les heures et zones de navigation agrégées, sans savoir à qui appartient le bateau, ce que demande lui-même l'ingénieur. Le service commercial reçoit des zones de navigation par pays, agrégées et sans aucun moyen d'identification. Tout nouvel usage est soumis à l'avis de la déléguée à la protection des données.
- *Archivage* : seules les **données techniques** de plus de 2 ans passent dans l'archivage froid de NIMBARELLE, jusqu'à 10 ans après la livraison du bateau : moins cher, avec un délai de restitution de 48 heures acceptable pour une analyse de fiabilité ou une garantie. Les **positions détaillées ne sont jamais archivées** : leur finalité prend fin au bout de 12 mois. La proposition de « tout mettre, sans limite de durée » est refusée : un faible coût ne justifie pas de conserver des données personnelles au-delà de leur finalité, et une archive sans fin n'est qu'un stockage moins cher.

**Suppression** (0,5 pt) :
- purge automatique des positions détaillées 12 mois après leur enregistrement ;
- **à la revente** : l'accès de l'ancien propriétaire au bateau est coupé dès que la vente est connue ; ses positions sont supprimées, ou transformées en données agrégées sans moyen d'identification, dans le mois qui suit le changement de propriétaire ; le nouveau propriétaire ne voit que les positions enregistrées depuis son achat ; les **données techniques restent attachées au bateau**, par son numéro de coque, car elles servent la fiabilité et les garanties ;
- suppression des données techniques 10 ans après la livraison, archives comprises ; réexamen des données agrégées tous les 5 ans ;
- suppression aussi dans les copies et les extraits, et **preuve** de chaque purge (journal) ;
- réponse aux courriels : le nouveau propriétaire ne verra plus les trajets de l'ancien, et l'ancien ne voit plus le bateau ; les trajets de l'ancien propriétaire du voilier sont supprimés dans le mois et ne sont pas montrés à l'acheteur, tandis que son compte reste ouvert pour son nouveau bateau.
- *Responsables* : la direction des services, propriétaire des données de l'application, fait appliquer les règles ; la DSI programme les purges ; la déléguée à la protection des données conseille et vérifie.

**Réponses tolérées**
- Positions de l'ancien propriétaire transformées en données agrégées plutôt que supprimées, si plus rien ne permet d'identifier le bateau ni le propriétaire.
- Réduction de la fréquence ou de la précision des positions conservées, proposée au titre de la minimisation.
- Étapes plus détaillées (collecte, traitement, partage, destruction), si les cinq étapes du programme s'y retrouvent.
- Analyse d'impact relative à la protection des données citée en principe pour la géolocalisation des bateaux à grande échelle (F15 § 3), sans formalité détaillée.

**Erreurs fréquentes**
- *Stockage et archivage confondus*, ou archivage présenté comme un moyen de tout garder sans limite.
- *Durée légale inventée* — les durées sont des règles internes données par l'annexe 2.3.
- *Analyse juridique* (bases légales, droits des personnes) (`JUR-T07`) — exclue par l'énoncé.
- *Données techniques supprimées à la revente* — elles appartiennent au bateau et servent la fiabilité.
- *Pseudonymisation présentée comme une anonymisation* — remplacer le nom par un code laisse des données personnelles (annexe 2.5).
- *Oubli des copies dans les tableurs* et des archives dans les règles de suppression.
- *Délégué à la protection des données présenté comme responsable du traitement* (`ET-29`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : finalités, minimisation, conservation limitée, sécurité, protection dès la conception, registre, pseudonymisation, en principe | `rgpd` ; F15 § 1, 2 et 4 ; F07 § 8.6 ; annexe 2.5 | en vigueur |
| Cycle de vie, durées de conservation, archivage et suppression | définitions et méthode | F07 § 8.4 | notion de cours |

---

### 2.4 – Le pilotage de l'offre « Bord Sérénité » (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », critique d'un reporting existant, améliorations, indicateurs à cinq champs et rythme de revue selon la roue de Deming. Limites : aucun calcul de coût, aucun coût complet, aucune analyse d'écarts, aucun calcul actualisé ; ce n'est ni la revue du tableau de bord du SI de l'entreprise, ni le pilotage des coûts du SI.

**Annexes mobilisées** : annexe 2.4 (offre gratuite lancée en 2026, 1 700 abonnés sur 5 300 bateaux connectés, environ un abonné sur quatre non renouvelé, note de 3 sur 5, aucune donnée sur les pannes évitées, environ 120 € par bateau connecté, concessionnaires non informés, tableau de bord de quatre indicateurs techniques jamais revu, témoignages) ; annexe 1.1 (« VORTANEL 2031 ») ; annexe 2.2 (abonnement d'entretien de 2029) ; annexe 2.1 (consolidation manuelle).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Revue d'un dispositif de pilotage définie ; trois faiblesses du tableau de bord actuel tirées de l'annexe 2.4 | 0,5 |
| b-1 | Trois améliorations du dispositif (contenu relié aux objectifs, propriétaire et destinataires, production fiable et automatique) | 0,5 |
| b-2 | Premier indicateur complet (formule, source, fréquence, cible, axe), relié à un fait de l'annexe | 0,5 |
| b-3 | Second indicateur complet, relié de même | 0,5 |
| b-4 | Rythme de la revue : production mensuelle et trimestrielle, revue annuelle et à chaque changement de l'offre, selon la roue de Deming | 0,5 |

**Réponse attendue**

*2.4 a) – La revue et les faiblesses du tableau de bord actuel*

**La revue** (0,5 pt avec les faiblesses) d'un dispositif de pilotage est son examen périodique, avec ses utilisateurs : les indicateurs sont-ils reliés aux objectifs, assortis de cibles, fondés sur des données fiables, adressés aux bons destinataires et réellement utilisés pour décider ? Elle débouche sur des décisions (supprimer, ajouter, corriger) et s'inscrit dans une démarche d'amélioration continue (F09 § 4.3 ; périmètre 3.1.e).

**Trois faiblesses** parmi :
1. **Des indicateurs techniques et de volume, sans lien avec l'offre** : 5 300 bateaux connectés ne sont pas 1 700 abonnés ; les messages et le volume de données mesurent l'activité de la plateforme, et ce qui fait croître ses coûts, pas la valeur de l'offre, et ils comptent même les messages en double ; la disponibilité de 99,9 % dit que « la plateforme fonctionne » (Mme PERDRIAC). Rien sur le renouvellement (environ un abonné sur quatre est parti), la satisfaction (3 sur 5, alertes en retard ou en double), les pannes évitées ou le coût par bateau connecté (environ 120 €).
2. **Ni cible, ni commentaire, ni décision** : le tableau décrit sans dire si l'offre sert les objectifs de « VORTANEL 2031 » (part des services, par la préparation d'un abonnement payant, et retours sous garantie) ni si elle prépare l'abonnement d'entretien de 2029.
3. **De mauvais destinataires** : il est envoyé au comité de direction et à la DSI, mais ni à la directrice des services, qui porte l'offre, ni aux concessionnaires, qui sont au contact des propriétaires et interviennent ; le président-directeur général veut une vue trimestrielle sur les promesses de l'offre.
4. **Aucune revue ni aucun responsable depuis 2026** : jamais modifié, son auteur est parti, sa production manuelle prend une journée par mois.

*2.4 b) – Les améliorations, les indicateurs et la revue*

**Trois améliorations** (0,5 pt) :
1. **Recentrer le contenu sur les objectifs de l'offre** : des indicateurs de fidélité et de satisfaction des abonnés, d'efficacité du service (alertes utiles, pannes anticipées) et de coût, chacun avec une cible, un seuil d'alerte, un commentaire et une action prévue ; les indicateurs techniques (disponibilité, volumes) restent utiles, mais dans le tableau de pilotage de la DSI. Une enquête annuelle de satisfaction et l'enregistrement de la suite donnée à chaque alerte fournissent les données qui manquent.
2. **Désigner un propriétaire et des destinataires** : la directrice des services devient propriétaire du tableau de bord ; le comité de direction reçoit une synthèse trimestrielle ; la direction des services suit le détail chaque mois ; chaque concessionnaire reçoit la vue de ses clients (abonnés, échéances à venir, alertes) ; le contrôleur de gestion fournit les coûts.
3. **Fiabiliser et automatiser la production** : alimenter le tableau par la zone de pilotage de l'architecture des données (question 2.1), après nettoyage, avec des définitions écrites et validées (abonné actif, abonnement non renouvelé, panne anticipée) ; la journée de production manuelle disparaît.

**Deux indicateurs** (0,5 pt chacun) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Taux de non-renouvellement des abonnements « Bord Sérénité »** | abonnements arrivés à échéance dans le mois et non renouvelés / abonnements arrivés à échéance dans le mois × 100 | souscriptions de l'application des propriétaires, par la zone de pilotage | mensuelle pour la direction des services, trimestrielle pour le comité de direction | au plus 15 % des échéances de 2029, contre environ un abonné sur quatre parmi ceux de 2026 | client |
| **Part des pannes immobilisantes anticipées** | pannes immobilisantes des bateaux abonnés précédées d'une alerte transmise au concessionnaire dans les 30 jours / pannes immobilisantes des bateaux abonnés × 100 | journal des alertes de la plateforme, rapproché des demandes de garantie et des réparations enregistrées par les concessionnaires | trimestrielle | mesure de référence en 2028, puis au moins 80 % pour les vedettes de 60 kW au printemps 2029, contre environ sept pannes sur dix précédées aujourd'hui d'une alarme de température (annexe 2.2) | processus |

Le premier dit si les clients restent, ce que le tableau actuel ignore ; le second dit si l'offre tient la promesse qui fondera l'abonnement d'entretien, et répond au président-directeur général (« savoir chaque trimestre si elle tient ses promesses »). Il suppose que les pannes soient enregistrées et rattachées au bateau (question 2.2).

**Le rythme de la revue** (0,5 pt), selon la roue de Deming (planifier, réaliser, vérifier, agir) appliquée au dispositif de pilotage lui-même :
- *Planifier* : relier chaque indicateur à un objectif de l'offre et de « VORTANEL 2031 », fixer les cibles, les seuils, les sources, les définitions et les responsables ;
- *Réaliser* : produire le tableau chaque mois pour la direction des services et les concessionnaires, chaque trimestre pour le comité de direction, avec un commentaire et des propositions de décision ;
- *Vérifier* : une **revue annuelle** par la directrice des services, le contrôleur de gestion, la DSI et quelques concessionnaires (chaque indicateur a-t-il servi à décider ? les données sont-elles fiables ? les cibles sont-elles encore pertinentes ?), et une **revue exceptionnelle** à chaque changement de l'offre, d'abord au lancement de l'abonnement d'entretien au printemps 2029 ; une première revue six mois après la mise en place du nouveau tableau ;
- *Agir* : supprimer, ajouter ou redéfinir des indicateurs, relever les cibles, corriger les sources ; puis recommencer le cycle.
L'écart à la cible se lit et déclenche une action ; aucune analyse d'écarts n'est attendue.

**Réponses tolérées**
- Autres indicateurs, s'ils portent leurs cinq champs et répondent à une faiblesse relevée : note moyenne de satisfaction des abonnés (cible : au moins 4 sur 5), coût par bateau connecté (cible : pas plus de 120 € malgré la croissance du parc), part des bateaux connectés abonnés, part des alertes graves transmises au concessionnaire en quelques minutes.
- Axe financier pour un indicateur de coût, axe client pour la part des pannes anticipées, si le choix est justifié.
- Revue semestrielle plutôt qu'annuelle, si les décisions qu'elle prend sont précisées.

**Erreurs fréquentes**
- *Indicateurs sans formule, source, fréquence, cible ou axe*, ou génériques (`ET-18`, `JUR-A02`).
- *Tableau de bord gardé purement technique* — la disponibilité et les volumes ne disent rien de la valeur de l'offre.
- *Améliorations sans destinataire* — oublier la directrice des services et les concessionnaires.
- *Amélioration continue réduite à « mettre le tableau à jour »* (`JUR-T03`) — sans revue des cibles, des définitions ni des décisions.
- *Coût complet, analyse d'écarts budgétaires ou rentabilité calculée* — non demandés.
- *Confusion avec le tableau de bord de l'ensemble du système d'information* — la question porte sur le pilotage d'une offre de services.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord, indicateur à cinq champs, axes du tableau de bord équilibré | définitions et méthode | F09 § 4 ; F08 § 3 | notion de cours |
| Revue et amélioration continue, roue de Deming | méthode | F09 § 4.3 ; périmètre 3.1.e (notions incluses) | notion de cours |
