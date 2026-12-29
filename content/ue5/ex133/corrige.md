# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 133 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 schéma directeur et portefeuille (§ 3.1 et § 3.2 ; § 8, pièges), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 3, COBIT 2019 ; § 5, ArchiMate ; § 6, comitologie), F03 architecture (§ 1, couches ; § 2, cartographies ; § 3, intégration point à point), F04 ESN et contrats (§ 1, typologie ; § 4, clauses critiques ; § 6, risques de la relation ; § 7, pièges), F05 projets et changement (§ 1, acteurs ; § 5, risques projet ; § 6, recette, mise en production et maintenance ; § 7, conduite du changement et ADKAR, avec renvoi à la fiche F07 de l'UE 3 pour les huit étapes de Kotter ; § 8, erreurs de gestion de projet par phase), F06 connaissances (§ 1, savoirs tacites ; § 2.3, appropriation ; § 6, pièges), F15 RGPD opérationnel (principes), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Du « schéma directeur » de la DSI à un véritable schéma directeur du système d'information | `1.1.c` Méthodologies de planification stratégique du SI | 3,5 |
| 1.2 L'arbitrage des projets entre la DSI, la gérance et les directions métiers | `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 2,5 |
| 1.3 La cartographie du parcours du client | `1.3.b` Cartographie applicative et fonctionnelle des SI | 2,5 |
| 1.4 La relation avec l'ESN TORVANEL Numérique | `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques | 1,5 |
| 1.5 Le projet de remplacement des caisses | `1.5.a` Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable ; `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) | 2 |
| 1.6 La conduite du changement autour du guide d'ouverture et de fermeture des domaines | `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 2 |
| **Dossier 1 – Planifier, gouverner et faire évoluer le système d'information** |  | **14** |

Répartition indicative : connaissances (schéma directeur et démarche, gouvernance et gestion courante, quatre couches de la cartographie, régie et forfait, types de maintenance, modèle de Kotter, ou ADKAR) environ 4 points (items 1.1 a-1, la part de définition de 1.2 a-2, 1.3 a-1, 1.4 a-1, la part de définition de 1.5 a-3 et de 1.6 a-1 et a-2) ; analyse des annexes et recommandations environ 10 points, soit plus de 70 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés n'est attendu : la commandite par actions, la gérance, l'associé commandité et le conseil de surveillance sont des faits donnés par l'énoncé. Aucun calcul de rentabilité, aucun chiffrage de projet, aucune analyse stratégique générale du secteur, aucun droit des contrats au-delà du principe, aucun droit du travail, aucune règle comptable, aucune règle d'hygiène ou de sécurité des piscines, aucune procédure de choix d'un prestataire et aucune gestion des compétences ne sont demandés.

---

### 1.1 – Du « schéma directeur » de la DSI à un véritable schéma directeur du système d'information (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI ». Le périmètre y rattache le schéma directeur du SI (diagnostic, vision cible, axes, feuille de route, indicateurs), distingué du plan de projet opérationnel.

**Annexes mobilisées** : annexes 1.2 (document de la DSI, constats du diagnostic), 1.1 (plan « Horizon 2033 », système d'information) et 1.8 (schéma directeur).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Schéma directeur défini (planification du SI sur trois à cinq ans, à partir de la stratégie) et distingué d'un plan de projet (un objet, un livrable, des tâches et des dates) ; étapes de la démarche et leurs productions : cadrage, diagnostic, orientations et vision cible, axes, feuille de route priorisée, pilotage par des indicateurs et révision (1 pt si la distinction et au moins quatre étapes avec leurs productions sont présentées ; 0,5 si la distinction ou les étapes manquent) | 1 |
| a-2 | Trois insuffisances du document de la DSI, appuyées sur l'annexe 1.2 (absence de diagnostic, de vision cible, de lien avec « Horizon 2033 », de priorités ou d'indicateurs ; projets techniques et métiers mêlés ; calendrier sans rapport avec la capacité ; projets clés absents) | 0,5 |
| a-3 | Trois axes du schéma directeur, chacun rattaché à un ou plusieurs objectifs du plan et justifié par un constat de l'annexe 1.2 (1 pt pour trois axes rattachés et justifiés ; 0,5 pour deux, ou pour trois axes non rattachés aux objectifs) | 1 |
| a-4 | Feuille de route en trois étapes datées et ordonnées (fiabiliser d'abord, puis développer, puis étendre), qui reprend des projets de l'annexe et en ajoute ceux qui manquent | 0,5 |
| a-5 | Un indicateur par axe, complet (formule, source, fréquence, cible, axe de pilotage), cohérent avec les objectifs du plan (0,5 si les trois indicateurs sont complets ; 0 sinon) | 0,5 |

**Réponse attendue**

*Le schéma directeur, la démarche et ses productions* (1 pt)

Un **schéma directeur du système d'information** est un document de planification qui fixe, pour **trois à cinq ans** et à partir de la stratégie de l'organisation, les orientations du SI, la cible à atteindre et la trajectoire pour y parvenir : un **portefeuille de projets priorisé**, des moyens et un dispositif de pilotage (annexe 1.8 ; F01 § 3.1). Un **plan de projet** organise la réalisation d'**un** projet déjà décidé : un objet, des livrables, des tâches, des ressources, des dates et un chef de projet. Le schéma directeur dit **pourquoi** et **dans quel ordre** on lance des projets ; le plan de projet dit **comment** on en conduit un.

| Étape | Production |
|---|---|
| 1. Cadrage | commanditaire (le gérant), comité qui suit la démarche, périmètre et calendrier |
| 2. Diagnostic de l'existant | cartographies, forces et faiblesses du SI, incidents, satisfaction des utilisateurs, capacité de la DSI |
| 3. Orientations et vision cible | traduction de la stratégie (« Horizon 2033 ») en besoins ; description du SI visé en 2033 (applications, données, organisation) |
| 4. Axes | trois à cinq grandes orientations, chacune reliée à un objectif stratégique |
| 5. Feuille de route | projets priorisés et ordonnés par étapes, jalons, ordre de grandeur des moyens, risques |
| 6. Pilotage | indicateurs par axe, revue annuelle en comité stratégique, révision du schéma |

*Trois insuffisances du document de la DSI* (0,5 pt)

- **Une liste de projets, pas un schéma directeur** : quatorze projets datés avec un chef de projet, sans diagnostic de l'existant ni description du SI visé en 2033 (« ni état des lieux, ni description du système d'information visé »).
- **Aucun lien avec « Horizon 2033 »** : le document ne cite pas le plan ; des objectifs n'ont aucun projet (rien pour l'ouverture de mars à novembre : hivernage des équipements, contrats de support annuels ; rien pour l'accessibilité) ou un projet tardif (télérelève des compteurs d'eau en 2031-2032, alors que les consommations par domaine sont inconnues) ; le programme de fidélité, central pour les ventes directes, est absent.
- **Ni priorités ni indicateurs** : projets techniques internes (messagerie, postes de travail) placés en tête au même rang que les projets métiers ; sept projets commencent ou se poursuivent en 2029, sans rapport avec la capacité de la DSI (annexe 1.3) ; aucun indicateur ne permet de savoir si le SI sert la stratégie.
- Autres insuffisances admises : document de quatre pages dont deux sans contenu ; aucun sponsor métier, des chefs de projet presque tous de la DSI ; aucun risque ni moyen indiqué ; site de réservation refondu en 2030-2031 seulement, alors que sa lenteur sur téléphone freine les ventes directes.

*Trois axes rattachés aux objectifs d'« Horizon 2033 »* (1 pt)

| Axe | Objectifs du plan | Constats de l'annexe 1.2 | Contenu |
|---|---|---|---|
| **Axe 1. Vendre en direct sur tous les écrans** | 1 (ventes directes de 58 % à 70 %) ; 4 (accessibilité) | 70 % des visites sur téléphone mais 25 % des réservations du site ; 8 secondes par page ; 30 000 séjours ressaisis ; 600 réservations en double | site et application rapides sur téléphone et accessibles ; disponibilités envoyées aux plateformes sans délai ; réservations des voyagistes intégrées sans ressaisie ; programme de fidélité intégré au SI |
| **Axe 2. Un SI fiable et ouvert de mars à novembre** | 2 (saison de mars à novembre) ; 3 (moderniser et fiabiliser) | équipements non conçus pour le froid ; contrats de support d'avril à octobre ; 120 incidents des caisses ; logiciel de réservation inaccessible deux samedis | caisses et logiciel de réservation fiabilisés ; équipements des domaines inventoriés et rendus utilisables hors saison ; contrats de support couvrant toute la période d'ouverture ; liaisons des domaines de l'arrière-pays sécurisées |
| **Axe 3. Piloter l'eau et l'énergie domaine par domaine** | 4 (réduire les consommations) ; 3 | 9 domaines sur 34 avec des compteurs connectés, relevés non centralisés ; consommations connues à la facture annuelle | compteurs connectés dans tous les domaines, relevés centralisés, suivi des consommations par domaine et par mois, alertes en cas de fuite |

*Une feuille de route en trois étapes* (0,5 pt)

| Étape | Période | Contenu |
|---|---|---|
| **1. Fiabiliser et gouverner** | 2029 | seconde phase des caisses conditionnée à la correction des anomalies (question 1.5) ; fiabilité du logiciel de réservation avant l'été ; instances de gouvernance (question 1.2) ; sécurisation de la relation avec l'ESN (question 1.4) ; inventaire des équipements des domaines et de leurs contrats de support ; messagerie et postes de travail différés |
| **2. Développer les ventes directes et préparer l'allongement de la saison** | 2030-2031 | refonte du site et de l'application, accessibles, en un seul projet ; gestionnaire de canaux mis à jour sans délai et intégration des voyagistes ; contrats de support annuels ; équipements adaptés dans dix domaines pilotes ouverts en mars et en novembre ; compteurs connectés dans tous les domaines |
| **3. Étendre et piloter** | 2032-2033 | ouverture de mars à novembre étendue aux autres domaines ; programme de fidélité relié aux séjours et aux achats ; suivi des consommations par domaine ; révision du schéma directeur pour la période suivante |

*Un indicateur par axe* (0,5 pt)

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Axe de pilotage |
|---|---|---|---|---|---|---|
| 1 | **Part des séjours vendus en direct** | séjours vendus en direct (site, application, centre d'appels, accueil) / séjours vendus × 100 | logiciel de réservation (canal d'origine de chaque séjour) | trimestrielle | 70 % en 2033, contre 58 % sur l'exercice 2027-2028 | client |
| 2 | **Part des domaines dont le SI est prêt à fonctionner de mars à novembre** | domaines dont les équipements connectés sont utilisables hors saison et dont les contrats de support couvrent mars à novembre / 34 domaines × 100 | inventaire des équipements et des contrats tenu par la DSI avec le service technique | semestrielle | 10 domaines pilotes en 2031, 100 % des 34 domaines en 2033 | processus |
| 3 | **Part des domaines dont la consommation d'eau est relevée automatiquement chaque jour** | domaines dont les relevés des compteurs d'eau connectés sont centralisés chaque jour / 34 domaines × 100 | relevés centralisés des compteurs d'eau connectés | trimestrielle | 100 % en 2031, contre 9 domaines sur 34 en 2028 | environnement |

**Réponses tolérées**
- Autres découpages en axes (par exemple un axe « fiabiliser le SI » séparé d'un axe « allonger la saison », ou un axe « gouverner le SI et ses prestataires »), dès lors que chaque axe est rattaché à un objectif du plan et appuyé sur un constat de l'annexe 1.2.
- Démarche présentée en cinq étapes (diagnostic, vision cible, axes, feuille de route, indicateurs) sans étape de cadrage : acceptée.
- Feuille de route en trois étapes de durée différente (par exemple 2029, 2030-2032, 2033), si l'ordre est justifié : fiabiliser avant de développer.
- Autres indicateurs complets : part des réservations du site faites depuis un téléphone (25 % en 2028) ; nombre de réservations en double par saison (600 en 2028) ; consommation d'eau par séjour et par domaine, en indicateur de résultat de l'axe 3 ; part des pages du site et de l'application jugées accessibles, en appui de l'axe 1.
- Mention du portefeuille applicatif (conserver, faire évoluer, remplacer, retirer) en appui du diagnostic.

**Erreurs fréquentes**
- *Schéma directeur confondu avec un plan de projet ou réduit à une liste de projets ou d'outils* : reprendre ou réordonner les quatorze projets sans diagnostic ni vision cible (ET-07 ; F01 § 8).
- *Axes sans rattachement à la stratégie* (« moderniser l'informatique ») ou démarche récitée sans application au cas (`JUR-T01`).
- *Indicateurs incomplets ou sans cible* (ET-18).
- *Chiffrage des projets, calcul de rentabilité ou analyse stratégique générale du secteur de l'hôtellerie de plein air* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Schéma directeur du SI | horizon de trois à cinq ans, démarche en six étapes, axes, feuille de route, pilotage | F01 § 3.1 ; ET-07 | notion de cours |
| Portefeuille applicatif et de projets | arbitrage par la valeur, le risque et le coût | F01 § 3.2 | notion de cours |
| Pièges du schéma directeur | confusion avec un plan de projet, horizon d'un an, absence de priorisation | F01 § 8 ; ET-07 | notion de cours |

---

### 1.2 – L'arbitrage des projets entre la DSI, la gérance et les directions métiers (2,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers » ; le périmètre y rattache les instances de gouvernance, les rôles, les arbitrages et les conflits de priorités.

**Annexes mobilisées** : annexes 1.3 (demandes de 2029, témoignages, constats), 1.2 (liste de projets de la DSI) et 1.8 (gouvernance du SI, COBIT 2019, RGPD).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux conflits de priorités analysés, chacun avec ses acteurs, les faits de l'annexe 1.3 et sa cause (0,5 par conflit) | 1 |
| a-2 | Gouvernance du SI distinguée de la gestion courante du service des SI ; trois instances (comité stratégique, comité d'arbitrage du portefeuille, comités de pilotage des projets), chacune avec sa composition, sa fréquence et son rôle, appliquées au cas (1 pt si la distinction et les trois instances sont complètes ; 0,5 si la distinction manque ou si une instance est incomplète) | 1 |
| a-3 | Trois règles d'arbitrage, dont une qui fixe le sort des projets menés hors de la DSI (programme de fidélité) | 0,5 |

**Réponse attendue**

*Deux conflits de priorités* (1 pt)

Les demandes de 2029 représentent **3 500 jours** de travail de la DSI pour une capacité de **2 500 jours** consacrée aux projets : il manque **1 000 jours**, soit environ **40 %** de la capacité. Il faut donc choisir, et personne n'est en position de le faire collectivement.

| Conflit | Acteurs | Faits de l'annexe 1.3 | Cause |
|---|---|---|---|
| **1. Développer les ventes ou fiabiliser l'exploitation** | direction commerciale (refonte de l'application, gestionnaire de canaux : 1 100 jours) / direction de l'exploitation (caisses, fiabilité du logiciel de réservation : 900 jours) / directeurs de domaine (Wi-Fi : 700 jours), arbitrés par le gérant | chaque directeur obtient l'accord du gérant, « qui dit oui à chacun » ; le gérant « donne souvent raison au dernier qui est venu » ; le DSI « ne peut pas tout faire en même temps » ; promesses répétées sur le Wi-Fi (« on nous répond que c'est prévu ») | aucune instance ni aucun critère commun : les arbitrages se font en tête-à-tête, au cas par cas ; aucune priorité n'est rattachée aux objectifs d'« Horizon 2033 » ni à la capacité de la DSI ; la liste de la DSI (annexe 1.2) n'ordonne rien |
| **2. Un projet lancé hors de la DSI** | direction commerciale et agence de communication / DSI | programme de fidélité commandé sur le budget de la direction commerciale, sans avis de la DSI, lancé en mai 2029 ; le DSI l'apprend quand l'agence demande un accès à la base des clients ; l'agence attend un fichier des clients et de leurs achats chaque nuit | la DSI est vue comme un goulet (« la DSI n'a jamais le temps ») et contournée ; aucune règle n'oblige à déclarer un projet numérique ; conséquences : charge imprévue pour la DSI, liaison avec les caisses que le SI ne permet pas encore (annexe 1.4), données personnelles des clients confiées à un tiers sans cadre (RGPD, en principe) |
| Autre conflit admis : **les domaines contre le siège** | directeurs de domaine / DSI et gérance | Wi-Fi demandé depuis trois ans, prévu de 2029 à 2031 dans la liste de la DSI | les besoins des domaines ne sont portés par aucun représentant dans une instance |

*La gouvernance du SI et ses instances* (1 pt)

La **gouvernance du système d'information** est le dispositif par lequel la direction **évalue** les besoins et les options, **oriente** par des priorités et des décisions, et **surveille** les résultats du SI au service de la stratégie ; la **gestion courante** du service des SI (exploitation, support, conduite des projets décidés, relations quotidiennes avec les prestataires) est du ressort du DSI et de ses équipes (annexe 1.8 ; F02 § 2 ; COBIT 2019, en appui). Arbitrer entre la refonte de l'application et le Wi-Fi est une décision de gouvernance ; organiser le travail des seize personnes du service ne l'est pas.

| Instance | Composition | Fréquence | Rôle |
|---|---|---|---|
| **Comité stratégique du SI** | présidé par le gérant ; directrice commerciale, directeur de l'exploitation, direction administrative et financière, deux directeurs de domaine (un du littoral, un de l'arrière-pays), DSI ; la présidente du conseil de surveillance informée de ses décisions | deux fois par an (avant la saison et à la fin de la saison) | valide le schéma directeur et ses révisions (question 1.1) ; fixe chaque année les priorités et la répartition de la capacité de la DSI entre les axes ; examine les indicateurs des axes |
| **Comité d'arbitrage du portefeuille de projets** | DSI, un représentant de chaque direction (commerciale, exploitation, administrative et financière, directeurs de domaine), contrôleur de gestion | mensuelle | reçoit toutes les demandes, les classe selon les règles ci-dessous, lance, reporte ou arrête les projets dans l'enveloppe fixée par le comité stratégique ; publie la liste des priorités |
| **Comité de pilotage de chaque projet** | sponsor métier (par exemple le directeur de l'exploitation pour les caisses), chef de projet, DSI, prestataires, utilisateurs clés des domaines | mensuelle, plus souvent avant un déploiement | suit l'avancement, les risques et la qualité ; décide des étapes (lancement de la recette, déploiement) ; remonte au comité d'arbitrage ce qui dépasse son mandat |

*Trois règles d'arbitrage* (0,5 pt)

1. **Un guichet unique et des critères connus de tous** : toute demande est déposée auprès du comité d'arbitrage, décrite par son objectif et son sponsor ; elle est classée selon sa contribution aux objectifs d'« Horizon 2033 », le risque qu'elle réduit pour l'exploitation et la charge pour la DSI ; le gérant ne tranche plus en tête-à-tête.
2. **Une capacité réservée à la fiabilité** : une part de la capacité de la DSI (par exemple 900 jours sur 2 500, un peu plus d'un tiers) est réservée en priorité au maintien en condition et à la fiabilité (caisses, logiciel de réservation avant l'été) ; le reste est réparti entre les axes du schéma directeur ; ce qui n'entre pas dans la capacité est reporté et le report est annoncé.
3. **Aucun projet numérique hors du portefeuille** : tout projet qui utilise des données du groupe ou se relie au SI, même financé par une direction et réalisé par un tiers, est déclaré au comité d'arbitrage avant toute commande, reçoit un avis de la DSI (liaisons avec le SI, sécurité, données personnelles) et entre dans le portefeuille. Le programme de fidélité est déclaré dès maintenant : son calendrier est réexaminé avec la DSI, la transmission des données des clients à l'agence est encadrée (finalité, données limitées au nécessaire, engagement de confidentialité : RGPD, en principe) et sa liaison avec les caisses est rattachée à la seconde phase du projet des caisses.

**Réponses tolérées**
- Autres conflits pertinents : DSI contre direction commerciale sur le site et l'application (dépendance à l'ESN) ; DSI juge et partie, qui place ses propres projets (messagerie, postes de travail) en tête de sa liste.
- Comité stratégique trimestriel, comité d'arbitrage bimestriel : acceptés si la fréquence est justifiée par la saison.
- Autres règles : un projet sans sponsor métier n'est pas lancé ; aucune promesse aux domaines sans inscription au portefeuille ; enveloppe annuelle par axe ; un projet en retard est revu avant d'en lancer un autre.
- Interlocuteurs désignés à la DSI pour chaque direction, en appui des instances.

**Erreurs fréquentes**
- *Gouvernance confondue avec la gestion courante du service des SI* (organisation interne de la DSI, outil de suivi des tickets) (F02 § 8 ; `JUR-G06`).
- *Conflits décrits sans cause*, réduits à des personnes (« le gérant ne sait pas dire non ») (`JUR-T03`).
- *Instances sans composition, sans fréquence ou sans rôle*, ou sans lien avec les conflits analysés (`JUR-T01`).
- *Interdire tout projet hors de la DSI sans l'intégrer au portefeuille*, ou au contraire accepter le programme de fidélité tel quel sans regarder les données des clients transmises.
- *Droit des sociétés* (pouvoirs du gérant, de l'associé commandité ou du conseil de surveillance), *calcul de rentabilité des projets ou gestion des compétences de la DSI* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance et management du SI | évaluer, orienter, surveiller ; management distinct | F02 § 2 | notion de cours |
| COBIT 2019 | référentiel de gouvernance et de management publié par l'ISACA, en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |
| Comitologie du SI | comité stratégique, comité d'arbitrage du portefeuille, comités de pilotage | F02 § 6 | notion de cours |
| Relations DSI / DG / métiers ; SI réalisés hors de la DSI | DSI contournée, projets des métiers sans avis | F01 § 4 ; F04 § 6 | notion de cours |
| RGPD | données des clients transmises à l'agence, en principe | `rgpd` | en vigueur [V] |

---

### 1.3 – La cartographie du parcours du client (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.b` « Cartographie applicative et fonctionnelle des SI » ; le périmètre y rattache la cartographie en couches, les flux et les zones de rupture. Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (parcours du client, installations techniques), 1.1 (système d'information) et 1.8 (cartographie du système d'information, ArchiMate 3.2).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Quatre couches présentées et distinguées : métier (processus, acteurs), fonctionnelle (fonctions, indépendamment des logiciels), applicative (applications, flux), technique (serveurs, réseaux, hébergement) | 0,5 |
| a-2 | Schéma à main levée : étapes du parcours (réservation, avant l'arrivée, arrivée, séjour, départ), applications de l'annexe 1.4 et flux principaux légendés par leur mode (automatique, fichier, ressaisie, papier) (1 pt si les étapes, les principales applications (site et application, logiciel de réservation, gestionnaire de canaux, tableurs des voyagistes et des arrivées, système des barrières, caisses, PGI, système des bornes) et les flux légendés y figurent, sans exhaustivité exigée ; 0,5 si les modes des flux ne sont pas distingués) | 1 |
| a-3 | Trois zones de rupture tirées du schéma, chacune avec sa conséquence pour le client et pour le groupe (1 pt pour trois ; 0,5 pour deux) | 1 |

**Réponse attendue**

*Les quatre couches* (0,5 pt)

Une cartographie du SI le représente en **quatre couches** reliées entre elles (annexe 1.8 ; F03 § 1 et § 2) :
- **métier** : les processus, leurs étapes et les acteurs (ici le parcours du client, de la réservation au départ) ;
- **fonctionnelle** : les fonctions du SI qui servent ces processus (réserver, attribuer un hébergement, encaisser, facturer), indépendamment des logiciels ;
- **applicative** : les applications qui portent ces fonctions et les **flux** qui les relient, caractérisés par leur nature, leur sens, leur fréquence et leur mode ;
- **technique** : les serveurs, les réseaux et l'hébergement sur lesquels tournent les applications.

Les correspondances entre couches font apparaître les ressaisies, les doublons et les ruptures. ArchiMate 3.2 est un langage de modélisation en couches qui peut servir à les représenter ; il n'est pas exigé ici.

*La cartographie du parcours du client* (1 pt)

Représentation attendue : en haut, les étapes du parcours ; au-dessous, les applications (boîtes) et les flux (flèches légendées) ; en bas, quelques mentions de la couche technique. Une présentation en tableau est acceptée.

| Étape (couche métier) | Applications | Flux | Mode |
|---|---|---|---|
| **Réservation** | site et application (ESN) ; centre d'appels ; gestionnaire de canaux et plateformes ; tableurs des voyagistes | F1 site et application → logiciel de réservation (réservations, plaques) | automatique, immédiat |
| | | F2 centre d'appels → logiciel de réservation | saisie directe |
| | | F3 plateformes ↔ gestionnaire de canaux ↔ logiciel de réservation (réservations ; hébergements libres) | automatique, **une fois par heure** dans le sens des disponibilités |
| | | F4 tableurs des voyagistes → logiciel de réservation (environ 30 000 séjours par an) | **ressaisie** au siège, chaque semaine |
| **Avant l'arrivée** | logiciel de réservation ; tableur des arrivées ; système des barrières (serveur local) | F5 logiciel de réservation → tableur des arrivées → système des barrières (plaques) | **export puis ressaisie**, chaque matin, dans chaque domaine |
| **Arrivée** | barrières ; logiciel de réservation (accueil) | F6 barrière : lecture de la plaque, ouverture si la plaque a été saisie | automatique, sinon ouverture manuelle |
| | | F7 accueil → logiciel de réservation (attribution de l'hébergement) ; état des lieux | saisie ; **papier** |
| **Séjour** | caisses (serveur de l'éditeur) ; PGI ; système des bornes (serveur local) ; Wi-Fi | F8 caisses → PGI (ventes du jour) | **fichier**, chaque soir |
| | | **aucun flux** caisses ↔ logiciel de réservation | rupture |
| | | F9 liste des arrivées → système des bornes (mise en service) | **ressaisie** à l'accueil |
| | | inscriptions aux animations ; code du Wi-Fi | **papier**, remise à l'accueil |
| **Départ** | logiciel de réservation | F10 logiciel de réservation → client (facture sans les achats des caisses ; questionnaire de satisfaction) | automatique ; état des lieux **papier** |

Couche technique, en quelques mots : logiciel de réservation hébergé par l'éditeur, site et application par l'ESN, caisses reliées au serveur de l'éditeur des caisses par internet ; un serveur local par domaine pour les barrières, les bornes et la gestion technique des piscines ; une seule liaison internet par domaine, par fibre dans 22 domaines et par liaison radio de faible débit dans 12 domaines de l'arrière-pays.

Commentaire attendu : le **logiciel de réservation** est le pivot du parcours, mais les applications des domaines (barrières, bornes, caisses) n'en reçoivent rien automatiquement ; chaque étape de l'arrivée et du séjour repose sur un export, une ressaisie ou du papier fait par l'accueil.

*Trois zones de rupture* (1 pt)

| Zone de rupture | Où elle apparaît | Conséquence pour le client | Conséquence pour le groupe |
|---|---|---|---|
| **1. Les réservations des voyagistes et les disponibilités des plateformes** | F3 et F4 : mise à jour des disponibilités une fois par heure ; tableurs ressaisis chaque semaine | hébergement vendu deux fois (600 réservations en double en 2028), client relogé ou renvoyé | deux assistantes occupées à ressaisir environ 30 000 séjours ; erreurs ; image dégradée auprès des clients et des plateformes |
| **2. Les plaques d'immatriculation et l'arrivée** | F5 et F6 : plaques exportées puis ressaisies chaque matin ; barrière fermée si la plaque manque | attente à la barrière le jour de l'arrivée, premier contact négatif | charge de l'accueil aux heures de pointe ; ouvertures manuelles ; données personnelles (plaques) copiées dans des tableurs dans chaque domaine |
| **3. Les caisses séparées du séjour** | aucun flux caisses ↔ logiciel de réservation ; F8 par fichier vers le PGI | pas de note unique : paiement à chaque achat, facture de départ sans les achats | aucune vue des dépenses de chaque client pendant son séjour, ce qui prive le programme de fidélité de ses données ; services (37 M€) suivis à part de l'hébergement |
| Autres zones admises : **mise en service des bornes ressaisie** à partir de la liste des arrivées (oubli, client sans électricité) ; **papier** pour les états des lieux et les animations (rien n'est exploitable) ; **avis** des plateformes hors du SI du groupe ; **liaisons radio** des 12 domaines de l'arrière-pays, point unique de défaillance pour les caisses en ligne | | | |

**Réponses tolérées**
- Couche fonctionnelle ajoutée au schéma (réserver, préparer l'arrivée, accueillir, encaisser, facturer, recueillir la satisfaction) : valorisée dans l'item a-2.
- Schéma en couloirs (un couloir par acteur : client, siège, accueil, caisses) ou tableau à la place du schéma.
- Mention, en conclusion, d'un échange par une couche d'intégration plutôt que par ressaisies, sans architecture cible détaillée.

**Erreurs fréquentes**
- *Couches confondues* : fonctions nommées par des logiciels, ou couche technique détaillée (débits, matériels) (F03 § 7 ; ET-20).
- *Schéma sans légende* ou flux manuels non distingués des flux automatiques (`JUR-T10`).
- *Ruptures sans conséquence*, ou conséquences pour le seul groupe, sans le client (`JUR-T03`).
- *Diagnostic de la qualité des données des clients, analyse de sécurité des barrières ou des bornes, détail technique des échanges ou solution du marché* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Couches et cartographies | métier, fonctionnelle, applicative, technique ; flux, ressaisies, ruptures | F03 § 1 et § 2 | notion de cours |
| Intégration point à point | fragilité des échanges par fichiers et ressaisies | F03 § 3 | notion de cours |
| ArchiMate 3.2 | langage de modélisation en couches, en principe | `archimate_3_2` ; F02 § 5 | en vigueur [S] |

---

### 1.4 – La relation avec l'ESN TORVANEL Numérique (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (note du DSI, extrait des conditions de la relation), 1.3 (refonte de l'application demandée pour 2029) et 1.8 (relation avec une ESN, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Régie et forfait distingués (mise à disposition de compétences sous la direction du client, au temps passé ; livrable défini à prix et délai fixés, le prestataire s'engageant sur le résultat) et appliqués au cas : une régie sans pilotage par le client, un forfait proposé sur un besoin de deux pages | 0,5 |
| a-2 | Trois risques de la relation, appuyés sur l'annexe 1.5 (dépendance à deux personnes, perte de maîtrise faute de code et de documentation, mises en production non validées, forfait sur un besoin flou, données des clients sans cadre) | 0,5 |
| a-3 | Trois mesures, dont au moins une opérationnelle (documentation, transfert de compétences, environnement de test et validation des mises en production) et une juridique de principe (droits sur le code, engagement du forfait sur un cahier des charges et une recette, confidentialité et données des clients) | 0,5 |

**Réponse attendue**

*Régie et forfait* (0,5 pt)

En **régie**, l'ESN met à disposition des compétences, facturées au temps passé, **sous la direction du client**, qui garde la maîtrise et le risque du résultat ; au **forfait**, elle s'engage à livrer un résultat défini, à prix et délai fixés, ce qui suppose un besoin stable et précisément spécifié (annexe 1.8 ; F04 § 1). La relation avec TORVANEL Numérique est une régie **sans pilotage** : 450 jours par an, réalisés « selon les demandes transmises » au fil de l'eau, sans recette ni validation par VARENGEOL. Le forfait proposé pour la refonte de l'application reposerait sur une expression des besoins de deux pages : le prix et le délai seraient fixés sur un besoin flou, ce qui annonce des avenants et des désaccords sur ce qui était compris.

*Trois risques de la relation* (0,5 pt)

| Risque | Faits de l'annexe 1.5 | Conséquence |
|---|---|---|
| **1. Dépendance à deux personnes** | deux développeurs connaissent seuls le code ; l'un quitte l'ESN à l'été 2029 ; aucune documentation | évolutions et corrections ralenties ou impossibles en pleine saison ; refonte de l'application compromise |
| **2. Perte de maîtrise de ses propres outils de vente** | code conservé chez l'ESN, sans copie ; rien de prévu sur le code ni sur la documentation | VARENGEOL ne peut ni changer de prestataire ni reprendre le site et l'application, qui portent l'objectif de 70 % de ventes directes |
| **3. Qualité des mises en production** | aucun environnement de test ; mises en production le vendredi soir, sans validation ; paiement bloqué 6 heures un samedi d'août 2028 | ventes perdues aux moments les plus chargés ; anomalies découvertes par les clients |
| Autres risques admis : **forfait sur un besoin de deux pages** (avenants, délai de mai 2030 non tenu) ; **données des clients sans cadre** (rien n'est prévu sur la confidentialité, alors que le site et l'application traitent identité, coordonnées et séjours) | | |

*Trois mesures qui sécurisent la relation* (0,5 pt)

- **Opérationnelle : documenter et partager la connaissance du code avant l'été 2029** : documentation du site et de l'application exigée et remise à chaque nouvelle version ; transfert de compétences vers un second développeur de l'ESN et vers un développeur ou un chef de projet de la DSI, qui suit le code ; copie du code tenue à jour dans un espace de VARENGEOL (F04 § 6).
- **Opérationnelle : aucune mise en production sans validation** : un environnement de test chez VARENGEOL (ou fourni par l'ESN et accessible au groupe), une recette par la direction commerciale et la DSI avant chaque mise en production, des mises en production planifiées hors des jours d'arrivée et un retour arrière prévu.
- **Juridique, en principe** : dans le bon de commande ou le contrat, des **droits sur le code** développé pour VARENGEOL (cession ou licence, avec remise du code source et de la documentation), une clause de **confidentialité** et l'encadrement des **données des clients** (l'ESN agit pour le compte du groupe : RGPD, en principe) ; pour la refonte, un **forfait engagé sur un cahier des charges** rédigé par la direction commerciale et la DSI, avec une **recette** avant réception et des pénalités de retard (F04 § 4). Aucune analyse juridique de ces clauses n'est attendue.

**Réponses tolérées**
- Garder la régie pour la refonte, pilotée par un chef de projet de VARENGEOL et des itérations courtes, plutôt qu'un forfait : accepté si la réponse explique que le besoin n'est pas encore stable.
- Dépôt du code chez un tiers, accessible si l'ESN cesse d'assurer le service, à la place de la remise directe du code.
- Mention d'une clause de réversibilité (assistance au transfert vers un autre prestataire) en appui, sans développement.
- Comité de suivi trimestriel de la relation et indicateurs (délai de correction, anomalies après mise en production) comme mesure opérationnelle.

**Erreurs fréquentes**
- *Régie et forfait inversés* (« en régie, l'ESN garantit le résultat ») (ET-31 ; F04 § 7).
- *Mesures uniquement juridiques*, sans transfert de compétences ni validation des mises en production, ou uniquement opérationnelles.
- *Accepter le forfait tel qu'il est proposé*, sans cahier des charges ni recette.
- *Analyse juridique des clauses, régime des droits d'auteur sur le logiciel, procédure de choix d'un autre prestataire* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des contrats | régie, forfait | F04 § 1 ; ET-31 | notion de cours |
| Clauses critiques (principes) | propriété et code source, confidentialité, données personnelles | F04 § 4 | notion de cours |
| Risques de la relation | dépendance, défaillance, départ de compétences clés | F04 § 6 | notion de cours |
| RGPD | données des clients traitées par l'ESN, en principe | `rgpd` | en vigueur [V] |

---

### 1.5 – Le projet de remplacement des caisses (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.a` « Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable » (le périmètre y rattache le diagnostic des erreurs de pilotage d'un projet, structuré par les grandes phases) ; `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (journal du projet, informations sur la seconde phase, échelle), 1.4 (liaisons des domaines, caisses séparées du logiciel de réservation) et 1.8 (pilotage et risques d'un projet, maintenance, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Erreurs de pilotage classées par phase (cadrage, conception, réalisation et recette, déploiement), chacune tirée du journal et assortie de sa conséquence (1 pt si les quatre phases sont traitées ; 0,5 pour deux ou trois) | 1 |
| a-2 | Trois risques de la seconde phase (maintenance, évolutivité, sécurité), formulés par leur cause et leur effet, évalués avec l'échelle fournie (probabilité, impact, criticité lue dans la matrice) | 0,5 |
| a-3 | Maintenances corrective, évolutive et adaptative distinguées ; une mesure par risque, avec le type de maintenance concerné lorsqu'il y en a un | 0,5 |

**Réponse attendue**

*Les erreurs de pilotage, phase par phase* (1 pt)

| Phase | Erreurs (annexe 1.6) | Conséquences |
|---|---|---|
| **Cadrage** | note d'une page sans objectif mesurable ; date imposée (« avant la saison 2028 ») sans analyse des risques ; cheffe de projet comptable, à mi-temps, sans expérience de projet ; comité de pilotage abandonné après janvier, sponsor absent | personne ne peut dire si le projet réussit ; aucun arbitrage quand le retard survient ; la date l'emporte sur la qualité |
| **Conception** | besoins recueillis dans deux grands domaines du littoral sur 34 ; ni l'arrière-pays ni les responsables de bar et d'épicerie consultés ; solution choisie qui ne fonctionne qu'en ligne ; aucune liaison prévue avec le logiciel de réservation | la contrainte des 12 domaines reliés par liaison radio est ignorée ; caisses bloquées à chaque coupure ; note unique du séjour impossible |
| **Réalisation et recette** | retard de paramétrage de six semaines absorbé en réduisant la recette de 10 à 2 jours ; recette au siège, sur la fibre, et non dans les conditions réelles d'un domaine | anomalies découvertes en saison (ventes enregistrées deux fois, écarts de caisse dans 15 domaines) ; 120 incidents en juillet et en août |
| **Déploiement** | 170 caisses mises en service dans les 34 domaines le même jour, sans domaine pilote ; anciennes caisses reprises le jour même, sans retour arrière possible ; formation des saisonniers la veille de l'ouverture | aucune possibilité de corriger avant la généralisation ; saisonniers non formés ; ventes notées sur papier puis ressaisies |

*Les trois risques de la seconde phase et leur évaluation* (0,5 pt)

| Risque (type) | Cause et effet (annexe 1.6) | Probabilité | Impact | Criticité |
|---|---|---|---|---|
| **R1 – Anomalies non corrigées et maintenance limitée** (maintenance) | 6 anomalies toujours ouvertes, dont les ventes enregistrées deux fois ; contrat de maintenance limité aux anomalies bloquantes et à la période d'avril à octobre, alors que la seconde phase démarre en avril 2029 et que des domaines ouvriront en mars et en novembre : nouvelles anomalies non corrigées à temps, écarts de caisse qui se reportent sur les notes des clients | 3 – probable | 3 – important | **élevée** |
| **R2 – Une liaison propre à VARENGEOL avec le logiciel de réservation** (évolutivité) | liaison développée spécifiquement par l'éditeur des caisses, alors que l'éditeur du logiciel de réservation annonce une nouvelle version pour 2030 et que le programme de fidélité aura besoin des achats : liaison à refaire, report des achats sur la note interrompu, évolutions coûteuses | 3 – probable | 3 – important | **élevée** |
| **R3 – Identifiants partagés et données des clients affichées à la caisse** (sécurité) | tous les saisonniers d'une caisse utilisent le même identifiant ; la caisse affichera le nom et le numéro d'hébergement du client et permettra de reporter un achat sur sa note : achats imputés à tort ou détournés sans que l'on sache qui les a saisis, données des clients exposées | 4 – quasi certaine (identifiants déjà partagés) | 3 – important | **critique** |

*Les types de maintenance et les mesures* (0,5 pt)

La **maintenance corrective** corrige les anomalies constatées ; la **maintenance évolutive** ajoute ou modifie des fonctions à la demande des utilisateurs ; la **maintenance adaptative** fait suivre au logiciel les évolutions de son environnement (nouvelle version d'un logiciel relié, système, réseau, réglementation) sans changer ses fonctions (annexe 1.8 ; F05 § 6).

| Risque | Mesure | Type de maintenance |
|---|---|---|
| R1 | **réduire** : correction des 6 anomalies et recette dans un domaine relié par liaison radio, **conditions** du lancement de la seconde phase ; contrat de maintenance étendu à toute la période d'ouverture (mars à novembre), avec des délais de correction selon la gravité ; seconde phase déployée d'abord dans deux domaines pilotes (un du littoral, un de l'arrière-pays) | corrective |
| R2 | **réduire** : liaison fondée sur les interfaces publiées des deux logiciels et documentée, plutôt que sur un développement propre à VARENGEOL ; éditeur du logiciel de réservation associé dès la conception ; essais de non-régression prévus à chaque nouvelle version ; liaison inscrite à la feuille de route du schéma directeur (question 1.1) avec le programme de fidélité | évolutive (la liaison elle-même) et adaptative (la nouvelle version de 2030) |
| R3 | **réduire** : un identifiant personnel pour chaque saisonnier, des droits limités à sa caisse et à ses fonctions ; affichage à la caisse limité au strict nécessaire pour reporter un achat (numéro d'hébergement et nom, sans coordonnées) ; contrôle de ces exigences lors de la recette ; données personnelles des clients protégées (RGPD, en principe) | aucune (exigence de sécurité du projet, contrôlée à la recette) |

Le risque R3 est critique et R1 et R2 sont élevés : le comité de pilotage, rétabli avec un sponsor présent, conditionne le lancement d'avril 2029 au traitement de R1 et de R3.

**Réponses tolérées**
- Erreurs classées dans des phases voisines (le choix d'une caisse uniquement en ligne en cadrage ou en réalisation), si chaque erreur est tirée du journal et a sa conséquence.
- Autre risque de maintenance : fonctionnement hors connexion promis « sans date » (maintenance adaptative attendue de l'éditeur pour les liaisons radio) ; autre risque d'évolutivité : ouverture de mars à novembre non prévue par le contrat.
- Cotations différentes, si elles sont justifiées par un fait de l'annexe et lues correctement dans la matrice (une probabilité 3 et un impact 4 donnent une criticité critique ; une probabilité 2 et un impact 3, une criticité moyenne).
- Mesures de traitement nommées (éviter, réduire, transférer, accepter) et responsables désignés (sponsor, cheffe de projet, DSI) : valorisés.

**Erreurs fréquentes**
- *Erreurs listées sans phase ni conséquence*, ou réduites à « le projet a pris du retard » (`JUR-P03` ; F05 § 8).
- *Risques génériques* (« risque technique ») sans cause tirée de l'annexe ; criticité qui ne correspond pas à la matrice fournie (seuils inventés, ou probabilité et impact inversés à la lecture).
- *Types de maintenance confondus* : la liaison avec le logiciel de réservation présentée comme de la maintenance corrective.
- *Sécurité réduite à une liste d'outils techniques* ou test technique de sécurité des caisses (ET-01) — non demandés.
- *Chiffrage du projet, écarts de caisse traités comme une question comptable, cahier des charges complet ou plan qualité* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Erreurs de gestion de projet par phase | cadrage, conception, réalisation et recette, déploiement | F05 § 8 ; `JUR-P03` | notion de cours |
| Acteurs du projet | sponsor, chef de projet, utilisateurs clés, comité de pilotage | F05 § 1 ; F02 § 6 | notion de cours |
| Risques projet | identifier, évaluer sur l'échelle donnée, traiter, suivre ; maintenance, évolutivité, sécurité | F05 § 5 | notion de cours |
| Recette, mise en production, maintenance | recette en conditions réelles, bascule progressive, maintenance corrective, évolutive, adaptative | F05 § 6 | notion de cours |
| RGPD | données des clients affichées à la caisse, en principe | `rgpd` | en vigueur [V] |

---

### 1.6 – La conduite du changement autour du guide d'ouverture et de fermeture des domaines (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles » ; le périmètre y rattache la conduite du changement (résistances, communication, formation, ADKAR, Kotter). Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (constats, témoignages), 1.2 (allongement de la saison) et 1.8 (conduite du changement, modèle de Kotter, ADKAR, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Résistances analysées à partir de l'annexe 1.7 (au moins trois, distinguant les directeurs de domaine et les saisonniers), en rappelant que l'appropriation ne se réduit pas à la mise en ligne d'un outil | 0,5 |
| a-2 | Démarche de conduite du changement : modèle présenté (huit étapes de Kotter, ou ADKAR avec un choix justifié) et chaque étape appliquée au cas, aux directeurs de domaine et aux saisonniers (1 pt si au moins six étapes de Kotter, ou les cinq étapes d'ADKAR, sont appliquées aux deux publics ; 0,5 si le modèle est appliqué à un seul public ou si plusieurs étapes sont récitées sans application) | 1 |
| a-3 | Un indicateur d'appropriation complet (formule, source, fréquence, cible, axe), relié aux constats (7 directeurs sur 34 ; opérations d'ouverture et de fermeture) (0 si un champ manque) | 0,5 |

**Réponse attendue**

*Les résistances au guide* (0,5 pt)

L'**appropriation** d'un dispositif de connaissances est le processus par lequel ceux à qui il est destiné le comprennent, l'adoptent et l'intègrent à leur travail ; elle dépend de la culture, des processus et du sens donné, pas seulement de l'outil (F06 § 2.3 ; ET-21). Le guide a été publié, il n'a pas été approprié : 7 directeurs de domaine sur 34 l'ont ouvert en 2028.

| Public | Résistance | Faits de l'annexe 1.7 |
|---|---|---|
| Directeurs de domaine anciens (18 sur 34 depuis plus de quinze ans) | **attachement à des savoirs propres et sentiment que le guide les ignore** : « chaque domaine est différent », « un guide écrit au siège ne connaît pas ma piscine » ; leurs carnets contiennent des savoirs que le guide n'a pas recueillis | carnet tenu depuis trente ans ; guide rédigé au siège |
| Tous les directeurs | **absence de sens et de légitimité** : personne n'a expliqué pourquoi le guide existait ; le gérant n'en a jamais parlé ; personne ne sait si l'on peut le compléter | témoignages de M. POURCHERAN et de la directrice arrivée en 2026 |
| Saisonniers de l'équipe technique | **inaccessibilité dans le travail** : guide sur l'intranet, depuis l'ordinateur de l'accueil, avec un identifiant ; introuvable sur le téléphone, au bord de la piscine ou devant une borne | « je ne l'ai jamais trouvé sur mon téléphone » ; « je fais comme le technicien me montre » |
| Techniciens qui partent | **savoirs tacites, transmis par le geste** : « je le montre, je ne l'écris pas » | deux départs en 2029, une vingtaine de domaines chacun |

L'enjeu grandit : les opérations d'ouverture et de fermeture vont passer de **68** à **136** par an avec la saison de mars à novembre, au moment où les deux techniciens expérimentés partent ; les incidents de l'ouverture d'avril 2028 (piscine ouverte en retard dans 5 domaines, bornes mal réglées dans 8) montrent ce que coûte une connaissance qui ne circule pas.

*Une démarche fondée sur les huit étapes de Kotter* (1 pt)

Le modèle de Kotter (1995-1996) décrit la conduite d'un changement collectif en **huit étapes** : rendre le changement urgent, réunir une coalition qui le porte, bâtir une vision, la faire connaître, lever les obstacles, obtenir des succès rapides et visibles, consolider ces succès et ancrer les nouvelles pratiques dans la culture (annexe 1.8 ; F05 § 7). Il convient ici parce que le changement est collectif et culturel (passer des carnets individuels à un savoir partagé entre 34 domaines) et qu'il doit être porté par la direction.

| Étape | Application aux directeurs de domaine | Application aux saisonniers |
|---|---|---|
| **1. Créer l'urgence** | le gérant présente lui-même, à la réunion des directeurs avant l'ouverture d'avril 2029, les incidents d'avril 2028, le départ des deux techniciens et le passage de 68 à 136 opérations par an | les chefs d'équipe technique expliquent, à l'arrivée de chaque saisonnier, ce qu'une erreur de mise en service coûte aux clients |
| **2. Former une coalition** | M. ORNASSIER, directeur de l'exploitation, M. POURCHERAN, responsable du service technique, les deux techniciens avant leur départ et quatre ou cinq directeurs respectés, dont des anciens et la directrice arrivée en 2026 | un saisonnier expérimenté par domaine, relais de ses collègues |
| **3. Bâtir une vision** | « ouvrir et fermer chaque domaine sans incident, en mars comme en avril, grâce à un savoir partagé » : le guide devient le guide de chaque domaine, enrichi par lui | « trouver en une minute, sur place, comment faire » |
| **4. Communiquer la vision** | réunion des directeurs, message du gérant, présence du sujet à l'ordre du jour de chaque réunion d'exploitation | courte présentation à l'arrivée de chaque saisonnier, affichage dans les locaux techniques |
| **5. Lever les obstacles** | chaque directeur complète la fiche de son domaine avec son carnet (le savoir de chacun est reconnu et conservé) ; règles simples de mise à jour et de validation par le service technique | guide consultable depuis le téléphone, sans identifiant supplémentaire, au plus près de l'équipement ; fiches courtes, en photographies et en vidéos tournées par les techniciens avant leur départ (passage du tacite à l'explicite) |
| **6. Obtenir des succès rapides** | quatre domaines pilotes ouvrent en avril 2029 avec leur fiche complétée ; leurs résultats (aucun retard, aucune borne mal réglée) sont présentés à tous | les saisonniers des domaines pilotes témoignent de ce que le guide leur a évité |
| **7. Consolider** | extension aux 34 domaines pour la fermeture d'octobre 2029, puis aux ouvertures partielles de mars ; retour d'expérience après chaque campagne | binômes entre saisonniers anciens et nouveaux, le guide servant de support |
| **8. Ancrer dans la culture** | la liste de contrôle du guide devient la procédure d'ouverture et de fermeture de chaque domaine ; les contributions des directeurs sont reconnues par le gérant | le guide fait partie de l'accueil de chaque saisonnier, chaque saison |

*Un indicateur d'appropriation* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des ouvertures et fermetures de domaine conduites avec la liste de contrôle du guide validée** | opérations d'ouverture et de fermeture dont la liste de contrôle du guide a été validée dans le guide numérique / opérations d'ouverture et de fermeture de la période × 100 | validations enregistrées dans le guide numérique, rapprochées du calendrier des ouvertures et fermetures tenu par le service technique | à chaque campagne d'ouverture et de fermeture | 100 % des domaines pilotes à l'ouverture d'avril 2029 ; 100 % des 34 domaines à partir de la fermeture d'octobre 2029 | apprentissage |

Les validations enregistrées concernent des salariés : elles sont suivies par domaine, pour piloter le dispositif (RGPD, en principe).

**Réponses tolérées**
- **ADKAR** (Prosci, Hiatt), si le choix est justifié par la nature individuelle de l'appropriation, en particulier pour les saisonniers renouvelés chaque année : conscience (pourquoi le guide), désir (ce qu'il apporte à chacun), connaissance (où le trouver, comment s'en servir), capacité (s'en servir devant l'équipement, avec un binôme), renforcement (validation de la liste de contrôle, reconnaissance) ; les cinq étapes appliquées aux deux publics donnent 1 point.
- Autres indicateurs complets : part des directeurs de domaine ayant complété la fiche de leur domaine (7 directeurs sur 34 avaient ouvert le guide en 2028) ; nombre d'incidents à l'ouverture par campagne, en indicateur de résultat, avec un axe processus ; part des saisonniers techniques ayant consulté le guide pendant leur saison.
- Présentation par étape regroupant les deux publics : acceptée si chacun est nommé.
- Mention du modèle SECI (socialisation par les binômes, externalisation par les vidéos des techniciens) en appui de l'étape 5.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil documentaire* (« refaire le guide sur une autre plateforme ») (ET-21 ; limite du programme ; F06 § 6).
- *Étapes de Kotter récitées sans application* aux directeurs et aux saisonniers (`JUR-T01` ; `JUR-P04`).
- *ADKAR attribué à l'auteur des huit étapes*, ou ADKAR choisi sans justification.
- *Indicateur incomplet ou sans cible* (ET-18).
- *Choix d'un outil, gestion des compétences des techniciens, règles d'hygiène ou de sécurité des piscines* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Huit étapes de la conduite du changement (Kotter) | urgence, coalition, vision, communication, obstacles levés, succès rapides, consolidation, ancrage | `kotter_8_etapes` ; F05 § 7 (renvoi à la fiche F07 de l'UE 3, § 2.2) | publié [V pour la référence, S pour la formulation des étapes] |
| ADKAR (Prosci, Hiatt) | conscience, désir, connaissance, capacité, renforcement, en réponse tolérée | `adkar` ; F05 § 7 | publié [V] |
| Appropriation d'un dispositif de connaissances ; savoirs tacites | culture, sens, intégration au travail ; tacite et explicite | F06 § 1 et § 2.3 ; ET-21 | notion de cours |
| RGPD | validations enregistrées par des salariés, en principe | `rgpd` | en vigueur [V] |
