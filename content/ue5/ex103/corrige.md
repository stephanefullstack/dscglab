# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 103 — Dossier 1 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 3.1, schéma directeur ; § 3.2, portefeuilles applicatif et de projets ; § 4, rôle du DSI et relations avec la direction générale et les métiers ; § 8, pièges), F02 gouvernance et référentiels (§ 6, comitologie), F03 architecture et urbanisation (§ 1, couches ; § 2, cartographies ; § 7, pièges), F04 ESN et contrats (§ 1, typologie ; § 4, clauses critiques ; § 6, risques de la relation ; § 7, pièges), F05 projets (§ 1, acteurs ; § 5, risques ; § 6, qualité, recette, mise en production, maintenance ; § 7, conduite du changement), F06 connaissances (§ 1, modèle SECI ; § 2.3, appropriation ; § 6, pièges), F15 RGPD opérationnel (§ 5, contrat avec un prestataire), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La planification du système d'information et la priorisation des projets | `1.1.c` Méthodologies de planification stratégique du SI | 3,5 |
| 1.2 La place de la DSI auprès de la direction et des laboratoires | `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 1 |
| 1.3 La cartographie du système d'information après les rachats | `1.3.b` Cartographie applicative et fonctionnelle des SI | 2 |
| 1.4 La relation contractuelle avec l'intégrateur | `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques | 1 |
| 1.5 Le pilotage et les risques du projet de logiciel unique | `1.5.a` Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité ; `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) | 3,5 |
| 1.6 L'appropriation de la base partagée des modes opératoires | `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 1 |
| **Dossier 1 – Planifier, cartographier et conduire l'évolution du système d'information** |  | **12** |

Répartition indicative : connaissances (démarche de planification stratégique, DSI fournisseur ou partenaire, cartographies fonctionnelle et applicative, principes d'un contrat d'intégration, acteurs et instances d'un projet, cotation des risques, appropriation) environ 3 points (items 1.1 a-1, 1.3 a-1, ainsi que la part de définition des autres items) ; analyse des annexes et recommandations environ 9 points, soit les trois quarts. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

Aucun droit des sociétés n'est attendu : le statut, les actionnaires et le comité stratégique sont des faits donnés par l'énoncé. Aucun droit des contrats au-delà du principe, aucun droit du travail, aucune exigence d'accréditation, aucune analyse stratégique générale du groupe ni de ses rachats, aucune valeur, aucun chiffrage et aucune procédure de choix d'un prestataire ne sont demandés.

---

### 1.1 – La planification du système d'information et la priorisation des projets (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (note de la présidente, positions du fonds et du directeur des opérations, démarches en discussion, portefeuille et grille), 1.1 (plan « VELMORANE 2031 », système d'information) et 1.7 (planification stratégique du SI).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Démarche de planification stratégique du SI précisée (planifier l'évolution du SI à partir de la stratégie : diagnostic, orientations, cible, portefeuille priorisé, moyens, pilotage ; distincte d'un plan de projet) ; schéma directeur et feuille de route glissante caractérisés ; constat : plus de plan depuis 2022, demandes au fil de l'eau | 0,5 |
| a-2 | Comparaison des deux démarches au regard des trois critères de la question (attentes du fonds, craintes de la direction des opérations, croissance par rachats), appuyée sur l'annexe 1.2 (1 pt si les deux démarches sont comparées sur les trois critères ; 0,5 si la comparaison est partielle) | 1 |
| a-3 | Recommandation motivée, qui répond à la fois au besoin de lisibilité du comité stratégique et au risque d'un plan dépassé au prochain rachat | 0,5 |
| b-1 | Classement des six projets cohérent avec la grille et argumenté (1 pt si les six rangs sont justifiés par les critères ; 0,5 si les rangs 4 à 6 sont donnés sans justification) | 1 |
| b-2 | Justification des trois premiers (P1, P5, P6) par les critères de la grille et les faits des annexes (échéance de 2030, préalable au paramétrage, postes sans mises à jour de sécurité) | 0,5 |

**Réponse attendue**

*a) La démarche de planification stratégique* (0,5 pt)

**Planifier stratégiquement le système d'information**, c'est décider, à partir de la stratégie de l'organisation, de ce que le SI doit devenir et dans quel ordre : diagnostic de l'existant, orientations, cible, **portefeuille de projets priorisé**, moyens en ordre de grandeur, puis pilotage et révision (annexe 1.7 ; F01 § 3.1). Ce n'est pas un plan de projet, qui organise la réalisation d'un seul projet (ET-07). Le **schéma directeur** fixe ce cadre pour trois à cinq ans ; la **feuille de route glissante** ne planifie précisément qu'un horizon court et se révise à intervalles fixes.

En l'espèce, VELMORANE Analyses n'a plus de plan depuis la fin du schéma directeur 2019-2022 : environ 600 demandes d'évolution ont été traitées en 2027 au fil de l'eau, alors que quatre laboratoires sont arrivés avec leurs logiciels. La présidente veut « savoir dans quel ordre faire les choses ».

*Comparaison des deux démarches* (1 pt)

| Critère | Schéma directeur sur quatre ans (2028-2031) | Feuille de route glissante révisée chaque semestre |
|---|---|---|
| **Attentes du fonds** (plan à quatre ans, lisible, aligné sur « VELMORANE 2031 ») | y répond directement : cible, portefeuille et moyens sur l'horizon même du plan stratégique ; document unique présentable en juin | moins lisible si elle se limite à dix-huit mois : le comité stratégique ne voit pas où va le système d'information en 2031 |
| **Craintes de la direction des opérations** (plan figé dépassé au prochain rachat) | risque réel : une révision à mi-parcours seulement ; en 2026, personne n'avait prévu trois logiciels de gestion de laboratoire | y répond : les priorités sont revues chaque semestre par le comité de direction |
| **Croissance par rachats** (un autre rachat à l'étude pour 2028 ou 2029) | le rachat d'un laboratoire d'analyses de l'air bouleverserait la cible et le portefeuille avant la mi-parcours | intègre un rachat à la révision suivante ; mais, sans cible, elle risque de redevenir un traitement au fil de l'eau des demandes |
| **Bilan** | lisible et aligné, mais rigide | souple, mais sans cap si elle est utilisée seule |

*Recommandation* (0,5 pt)

Pour un groupe qui grandit par rachats, la démarche recommandée est la **feuille de route glissante révisée chaque semestre**, à condition de l'ancrer dans un **cadre à l'horizon 2031** : quelques orientations et une cible du système d'information tirées des quatre objectifs de « VELMORANE 2031 », arrêtées en juin 2028 par le comité stratégique, puis une feuille de route de dix-huit mois revue chaque semestre par le comité de direction et présentée au comité stratégique. Chaque rachat déclenche une révision anticipée (inventaire du SI du laboratoire racheté, effets sur le portefeuille). Le fonds obtient la lisibilité à quatre ans, la direction des opérations la souplesse, et les demandes cessent d'être traitées dans l'ordre d'arrivée.

*b) Classement des six projets* (1 pt)

| Rang | Projet | Lecture de la grille | Commentaire |
|---|---|---|---|
| 1 | **P1 – Logiciel unique de gestion de laboratoire** | fort, fort, fort, faible | le plus structurant ; la capacité faible de la DSI ne justifie pas de le reporter mais d'organiser le pilotage et l'intégrateur (questions 1.4 et 1.5) |
| 2 | **P5 – Base partagée des modes opératoires** | fort, moyen, fort, fort | contribue à l'objectif 1, sert de préalable à P1 et reste à la portée de la DSI |
| 3 | **P6 – Renouvellement des postes des laboratoires rachetés** | moyen, fort, moyen, fort | projet court, à la portée de la DSI, dont le report est risqué |
| 4 | **P2 – Portail clients avec échanges de données** | fort, moyen, faible, moyen | contribue à l'objectif 2, mais dépend de P1 : les données ne seront homogènes qu'avec un seul logiciel de gestion de laboratoire |
| 5 | **P3 – Convergence des deux progiciels** | moyen partout | utile mais sans urgence ni effet d'entraînement |
| 6 | **P4 – Refonte de l'entrepôt de données** | moyen, faible, faible, moyen | dépend de P1 et peut être reporté sans grand risque |

Lue seule, la grille place P5 légèrement devant P1 (trois « fort » et aucun « faible », contre trois « fort » et un « faible ») ; P1 est placé au premier rang parce que l'échéance du 31 décembre 2030 et sa durée d'environ trois ans imposent de le lancer dès 2028. L'ordre P5, P1 est aussi juste.

*Justification des trois premiers* (0,5 pt)

- **P1** : contribution forte (objectifs 1 et 3 : un seul outil pour harmoniser les pratiques et maîtriser les résultats) ; risque en cas de report fort, car la version de 2008 ne sera plus maintenue après le 31 décembre 2030 et le projet dure environ trois ans : il doit démarrer en 2028 ; P2 et P4 en dépendent.
- **P5** : contribution forte (harmoniser les méthodes, objectif 1) ; dépendances fortes, car le logiciel unique se paramètre une seule fois sur des modes opératoires harmonisés ; capacité forte, la base existant depuis 2027. Il peut être placé au premier rang s'il est présenté comme le préalable de P1.
- **P6** : risque en cas de report fort, environ 70 postes sur 200 ne recevant plus de mises à jour de sécurité (objectif 3) ; capacité forte ; il prépare aussi le déploiement de P1 dans les laboratoires rachetés.

Le classement est soumis au comité de direction puis présenté au comité stratégique : il devient la première feuille de route.

**Réponses tolérées**
- Recommandation du schéma directeur sur quatre ans, si la réponse prévoit sa révision à chaque rachat et au moins chaque année, ce qui revient à la démarche recommandée.
- P5 au premier rang et P1 au deuxième (lecture directe de la grille), sans autre condition ; P6 placé avant P1 ou P5, si l'ordre est justifié par les critères (P1 et P6 ont la même somme) ; P2 et P3 inversés aux rangs 4 et 5, si le choix est justifié par la grille.
- Lecture de la grille par simple décompte des « fort », si les égalités sont départagées par un argument tiré du cas.
- Référence à COBIT 2019 (gestion du portefeuille) ou à l'alignement stratégique en appui, si la réponse reste centrée sur la démarche et le classement.

**Erreurs fréquentes**
- *Schéma directeur confondu avec un plan de projet*, ou démarche réduite à une liste d'outils (ET-07 ; ET-06 ; F01 § 8).
- *Démarche choisie sans lien avec les rachats* ni avec la demande du fonds, alors que le jury attend les jalons d'un schéma directeur dans une logique de regroupement (`JUR-G08` ; `JUR-T01`).
- *Classement sans les critères de la grille* ou projet P1 écarté au motif de la seule capacité faible de la DSI (`JUR-T03`).
- *Analyse stratégique des rachats, calcul de rentabilité des projets, pondération chiffrée ou chiffrage* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Schéma directeur et feuille de route | démarche, horizon, révision | F01 § 3.1 ; ET-07 | notion de cours |
| Portefeuille de projets | arbitrage par la valeur, le risque, les dépendances et les moyens | F01 § 3.2 | notion de cours |
| COBIT 2019 | gestion du portefeuille, en appui | `cobit_2019` ; F02 § 3 | en vigueur [V] |

---

### 1.2 – La place de la DSI auprès de la direction et des laboratoires (1 point)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers ».

**Annexes mobilisées** : annexes 1.3 (compte rendu du comité de direction, témoignages), 1.1 (DSI, dépenses du SI) et 1.7 (relations entre la DSI, la direction générale et les métiers).

**Barème indicatif (1 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | DSI « fournisseur » et DSI « partenaire » distinguées ; deux causes de la perception, chacune appuyée sur des faits de l'annexe 1.3 | 0,5 |
| a-2 | Deux leviers concrets, appliqués au cas, pour faire de la DSI un partenaire des métiers | 0,5 |

**Réponse attendue**

Une **DSI « fournisseur »** répond aux demandes et rend compte de ses coûts ; une **DSI « partenaire »** construit les solutions avec les métiers, participe aux décisions stratégiques et rend compte de la valeur produite (annexe 1.7 ; F01 § 4). La présidente décrit une DSI fournisseur, et même un « centre de coûts qui dit non ».

*Deux causes* (0,5 pt)
- **Un positionnement de fonction support, jugée sur ses coûts** : jusqu'en 2027, l'informatique était rattachée au directeur administratif et financier ; son budget est présenté par nature de dépense (personnel, licences, matériel, prestations), jamais par service rendu ni par projet. La direction voit donc 5,5 M€ de charges, sans savoir « ce qu'ils rapportent ».
- **L'absence de dispositif de relation avec les métiers** : pas d'interlocuteur attitré (« ce n'est jamais la même personne »), aucune instance qui examine les demandes ni fixe les priorités (environ 300 demandes ouvertes, dont une centaine depuis plus de six mois ; « passe d'abord celui qui insiste le plus »), aucune association aux rachats. Les laboratoires contournent alors la DSI (au moins 15 logiciels achetés seuls depuis 2025, tableurs de planification), ce qui alourdit son travail et renforce les refus.

*Deux leviers* (0,5 pt)
- **Une instance de priorisation partagée** : un comité mensuel des demandes et du portefeuille, présidé par M. CAMPERNOT et vous, avec des directeurs de laboratoire des trois groupes, qui arbitre selon les critères de la feuille de route (question 1.1) et publie ses décisions ; un « non » devient un « pas maintenant, pour telle raison », décidé avec les métiers (F02 § 6).
- **Des interlocuteurs attitrés et une DSI associée aux décisions** : un correspondant de la DSI pour chaque groupe de laboratoires, qui recueille les besoins et suit les demandes, y compris pour les achats d'instruments ; la DSI associée dès l'étude au prochain rachat (laboratoire d'analyses de l'air) pour examiner son système d'information ; un budget présenté aussi par service et par projet, relié aux objectifs de « VELMORANE 2031 ».

**Réponses tolérées**
- Autres causes fondées sur l'annexe : DSI absente des rachats, contournement par les laboratoires ; autres leviers : catalogue de services, revue annuelle avec chaque directeur de laboratoire, participation de la DSI au comité stratégique.
- Rattachement actuel à la présidente présenté comme une occasion de changer de posture.

**Erreurs fréquentes**
- *Causes sans faits de l'annexe* ou leviers génériques (« mieux communiquer ») (`JUR-T01` ; `JUR-T08`).
- *Réorganisation de la DSI ou recrutements proposés comme réponse* (`JUR-T07`) — l'organisation n'est pas à refondre et la gestion des ressources humaines n'est pas à traiter.
- *Contournement réduit à une faute des laboratoires*, sans voir qu'il naît de l'absence de réponse de la DSI.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Rôle du DSI, DSI fournisseur ou partenaire | positionnement, relations avec la direction générale et les métiers | F01 § 4 | notion de cours |
| Comitologie | instance de priorisation des demandes et du portefeuille | F02 § 6 | notion de cours |

---

### 1.3 – La cartographie du système d'information après les rachats (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.b` « Cartographie applicative et fonctionnelle des SI ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (groupes de laboratoires, applications par processus, constats de la DSI), 1.1 (système d'information) et 1.7 (cartographie du système d'information).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cartographies fonctionnelle et applicative distinguées ; cartographie fonctionnelle construite à partir des sept processus (fonctions regroupées en domaines, indépendamment des logiciels) | 0,5 |
| a-2 | Cartographie applicative lisible et légendée : applications par processus et par groupe de laboratoires, flux automatiques et ressaisies, doublons repérés | 0,5 |
| a-3 | Trois décisions de rationalisation (conserver, faire évoluer, remplacer, retirer), chacune justifiée par un doublon ou une ressaisie et cohérente avec le portefeuille (1 pt pour trois décisions justifiées ; 0,5 pour deux) | 1 |

**Réponse attendue**

*Cartographies fonctionnelle et applicative ; vue fonctionnelle* (0,5 pt)

La **cartographie fonctionnelle** représente ce que le système d'information doit faire (fonctions et informations), indépendamment des logiciels ; la **cartographie applicative** représente les applications qui portent ces fonctions et les flux entre elles (annexe 1.7 ; F03 § 1 et § 2). Leur rapprochement montre où une même fonction est portée plusieurs fois et où les flux sont manuels.

| Domaine fonctionnel | Fonctions (processus de l'annexe 1.4) | Informations principales |
|---|---|---|
| **Relation client** | devis, contrats, réclamations | clients, contrats |
| **Gestion des échantillons** | réception et enregistrement ; planification des analyses | échantillons, demandes d'analyse, plan de charge |
| **Production analytique** | acquisition des résultats des instruments ; validation technique | résultats bruts, résultats validés, méthodes |
| **Restitution** | édition et diffusion des rapports d'essais | rapports d'essais |
| **Gestion** | facturation, comptabilité, suivi commercial du groupe | factures, ventes |
| **Référentiels communs** | clients ; méthodes et modes opératoires | référentiel des clients, référentiel des méthodes |

*Vue applicative, doublons et ressaisies* (0,5 pt)

| Domaine | Laboratoires historiques (5) | Laboratoires ex-SOLVÉRIC (3) | Laboratoire racheté en 2027 (1) | Doublon |
|---|---|---|---|---|
| Relation client | module du progiciel n° 1 | module du progiciel n° 2 | tableurs et messagerie | 3 solutions |
| Gestion des échantillons | logiciel n° 1 ⇢ tableurs | logiciel n° 2 ⇢ tableurs | logiciel n° 3 ⇢ tableur | 3 logiciels, 9 tableurs |
| Production analytique | instruments → logiciel n° 1 | instruments → logiciel n° 2 | instruments → logiciel n° 3 | 3 interfaces par modèle d'instrument présent dans les trois groupes |
| Restitution | logiciel n° 1 → portail VELMORANE | logiciel n° 2 → portail de l'ancien groupe SOLVÉRIC | logiciel n° 3 → courriel | 2 portails et le courriel |
| Gestion | logiciel n° 1 → progiciel n° 1 (chaque nuit) | logiciel n° 2 → progiciel n° 2 (chaque nuit) ⇢ progiciel n° 1 (chaque mois, tableur) | outil de facturation ⇢ progiciel n° 1 (environ 700 factures par mois) | 2 progiciels et un outil de facturation |
| Référentiel des clients | logiciel n° 1 ⇢ progiciel n° 1 | logiciel n° 2 ⇢ progiciel n° 2 | logiciel n° 3 ⇢ outil de facturation | environ 400 clients sous deux ou trois codes |

Légende : → flux automatique ; ⇢ ressaisie ou recopie manuelle.

Le diagnostic est net : une même fonction est portée trois fois dans presque tous les domaines ; il n'existe **aucun référentiel commun** des clients ni des méthodes ; les **ressaisies** (planification chaque jour dans les neuf laboratoires, 700 factures par mois, ventes du progiciel n° 2 chaque mois, clients créés deux fois) coûtent du temps et créent des erreurs ; environ 400 clients reçoivent deux ou trois factures distinctes. Le SI est la juxtaposition de trois SI, ce qui contredit l'objectif 1 de « VELMORANE 2031 ».

*Trois décisions de rationalisation* (1 pt)

| Décision | Application concernée | Justification |
|---|---|---|
| **Retirer le portail de l'ancien groupe SOLVÉRIC** d'ici le 30 juin 2028 et faire passer les clients des laboratoires ex-SOLVÉRIC et du laboratoire racheté en 2027 sur le portail de VELMORANE | portail de l'ancien groupe SOLVÉRIC ; envois par courriel | l'accord de transition prend fin le 30 juin 2028 : sans décision, les clients de trois laboratoires perdent l'accès à leurs rapports ; un seul portail prépare P2 |
| **Retirer l'outil de facturation du laboratoire racheté en 2027** et facturer dans le progiciel n° 1, qui tient déjà sa comptabilité | outil de facturation propre | supprime la ressaisie d'environ 700 factures par mois ; gain rapide, sans attendre P3 |
| **Créer un référentiel unique des clients**, alimentant les logiciels de gestion de laboratoire et les progiciels | fonction aujourd'hui portée par six applications | un code unique pour les quelque 400 clients communs, une facture par client ; préalable à P1, P2 et P3 |
| **Remplacer les trois logiciels de gestion de laboratoire** par le logiciel unique (P1), qui portera aussi la planification, puis retirer les tableurs | logiciels n° 1, 2 et 3 ; tableurs de planification | supprime le doublon principal, les interfaces triplées et la ressaisie quotidienne de la planification |
| **Faire converger le progiciel n° 2 vers le progiciel n° 1** (P3) | progiciel n° 2 | supprime la recopie mensuelle des ventes ; à programmer après les décisions précédentes |

Trois décisions sont attendues ; les deux premières se prennent tout de suite et préparent les projets du portefeuille (question 1.1).

**Réponses tolérées**
- Cartographie présentée sous forme de schéma à blocs et flèches, ou de tableau, si elle est légendée et lisible ; processus regroupés autrement, si chaque processus de l'annexe y figure ; une seule table qui croise les domaines fonctionnels, nommés indépendamment des logiciels, et les applications de chaque groupe, avec flux et ressaisies légendés, vaut les deux vues.
- Autres décisions justifiées par l'annexe : conserver le progiciel n° 1 comme cible ; faire évoluer le logiciel n° 1 dans l'attente de P1 ; mutualiser les interfaces d'un même modèle d'instrument.
- Mention d'ArchiMate ou de TOGAF en appui, si la cartographie reste lisible et commentée.

**Erreurs fréquentes**
- *Cartographie réduite à une liste de logiciels*, sans fonctions ni flux, ou cartographie technique (serveurs, réseaux) (ET-20 ; `JUR-G07`).
- *Schéma sans légende ni commentaire*, ressaisies non distinguées des flux automatiques (F03 § 7 ; `JUR-T10`).
- *Décisions sans lien avec les constats* (« tout remplacer ») ou ignorant l'échéance du 30 juin 2028 (`JUR-T03`).
- *Urbanisation par zones et quartiers, scénario détaillé de convergence de deux SI ou détail technique des interfaces* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cartographies fonctionnelle et applicative | couches, flux, ressaisies | F03 § 1 et § 2 ; ET-20 | notion de cours |
| Portefeuille applicatif | conserver, faire évoluer, remplacer, retirer | F01 § 3.2 | notion de cours |
| TOGAF, ArchiMate | méthode et langage d'architecture, en appui | `togaf_10` ; `archimate_3_2` ; F02 § 5 | en vigueur [V] |

---

### 1.4 – La relation contractuelle avec l'intégrateur (1 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (note de lancement, proposition de QUARVELIS Intégration, note de la directrice qualité), 1.1 (logiciels de gestion de laboratoire) et 1.7 (contrat avec un intégrateur, RGPD).

**Barème indicatif (1 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux dispositions pertinentes, chacune répondant à une lacune de la proposition de QUARVELIS Intégration et justifiée par un enjeu opérationnel et un enjeu juridique, en principe | 0,5 |
| a-2 | Troisième disposition, répondant à une autre lacune et justifiée par ses deux enjeux | 0,5 |

**Réponse attendue**

Le contrat d'intégration au forfait engage le prestataire sur un résultat défini par un cahier des charges ; le client ne délègue pas pour autant la maîtrise de ses données ni de son système : ses garanties ne tiennent qu'aux clauses du contrat, qu'il faut prévoir avant la signature (F04 § 1, § 4 et § 7). La proposition de QUARVELIS Intégration laisse à VELMORANE Analyses tous les risques. Trois dispositions sont attendues parmi les suivantes.

| Disposition | Lacune de la proposition | Enjeu opérationnel | Enjeu juridique (principe) |
|---|---|---|---|
| **Données : reprise et réversibilité** | aucune clause sur la reprise des données des trois anciens logiciels | conserver l'historique des échantillons et des résultats des neuf laboratoires, dont dépendent l'accréditation et la confiance des clients (objectif 3 de « VELMORANE 2031 ») ; pouvoir changer de prestataire | les données restent la propriété de VELMORANE Analyses ; la reprise est incluse dans le forfait avec des critères de contrôle ; restitution dans un format ouvert et documenté en fin de contrat |
| **Propriété des paramétrages et des développements spécifiques, documentation** | rien sur la propriété ; documentation livrée en fin de projet ; maintenance par QUARVELIS Intégration seule | pouvoir maintenir et faire évoluer le logiciel, l'étendre à un laboratoire racheté, sans dépendre d'un seul prestataire | cession ou licence des droits sur les paramétrages et les spécifiques à VELMORANE Analyses ; documentation remise à chaque étape et transfert de compétences à la DSI ; dépôt du code des spécifiques chez un tiers |
| **Engagement de résultat, recette et paiement** | cahier des charges rédigé par l'intégrateur « à partir de ses modèles » ; recette faite par ses consultants ; moitié du prix payée à la signature | un logiciel conforme aux besoins des laboratoires, livré avant le 31 décembre 2030 | forfait adossé à un cahier des charges validé par VELMORANE Analyses et annexé au contrat ; recette prononcée par VELMORANE Analyses ; paiement par jalons après chaque recette ; pénalités de retard |
| **Sécurité des accès et données personnelles** | accès permanent à distance par un compte commun ; copie complète des bases de production chez l'intégrateur | protéger les résultats et les données des clients ; savoir qui a fait quoi | accès nominatifs, ouverts à la demande et tracés ; tests sur des données fictives ou rendues anonymes ; confidentialité ; contrat encadrant le traitement des données personnelles des contacts des clients et des préleveurs (RGPD, en principe ; annexe 1.7) |

**Réponses tolérées**
- Niveaux de service de la maintenance (délais de correction selon la gravité) en troisième disposition, si elle est justifiée par la maintenance confiée à QUARVELIS Intégration seule.
- Mention d'ITIL pour la gestion des niveaux de service, en appui.
- Disposition sur la bascule progressive inscrite au contrat, si elle est reliée à la note de la directrice qualité.

**Erreurs fréquentes**
- *Externalisation présentée comme un transfert de responsabilité* (« la qualité est l'affaire de l'intégrateur ») (`JUR-A05` ; F04 § 7).
- *Données ou développements présentés comme appartenant au prestataire* ; réversibilité oubliée (F04 § 7 ; ET-31).
- *Dispositions sans enjeu opérationnel*, récitées sans les faits de l'annexe 1.5 (`JUR-T01`).
- *Analyse juridique approfondie, choix d'un autre type de contrat, négociation ou consultation d'autres intégrateurs* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrat d'intégration, forfait | engagement de résultat, recette, paiement par étapes | F04 § 1 ; ET-31 | notion de cours |
| Clauses critiques | données, propriété intellectuelle, réversibilité, confidentialité, sous-traitance | F04 § 4 et § 6 | notion de cours |
| ITIL | gestion des niveaux de service, en appui | `itil` ; F02 § 5 | en vigueur [V] |
| RGPD | contrat avec un prestataire qui traite des données personnelles, en principe | `rgpd` ; F15 § 5 | en vigueur [V] |

---

### 1.5 – Le pilotage et les risques du projet de logiciel unique (3,5 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.a` « Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable » ; `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (note de lancement, proposition de l'intégrateur, note de la directrice qualité, échelles), 1.4 (trois groupes de laboratoires, instruments), 1.6 (modes opératoires) et 1.7 (pilotage d'un projet, risques d'un projet).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Étapes et jalons du cahier des charges à la clôture (cadrage, cahier des charges validé par les laboratoires, paramétrage et interfaces, recette, pilote, déploiement, arrêt des anciens logiciels), datés par rapport à l'échéance du 31 décembre 2030 | 0,5 |
| a-2 | Instances et rôles : sponsor, comité de pilotage, comité de projet, maîtrise d'ouvrage, maîtrise d'œuvre et intégrateur, chacun avec sa composition et son rôle | 0,5 |
| a-3 | Rôle des laboratoires (maîtrise d'ouvrage, utilisateurs clés des trois groupes, recette) et de la direction qualité (plan qualité, validation des paramétrages des calculs, vérification des méthodes, accord avant chaque bascule) | 0,5 |
| a-4 | Bascule progressive, laboratoire par laboratoire, après un pilote, avec vérification des méthodes et plan de retour arrière, au lieu de la bascule en une fois | 0,5 |
| b-1 | Quatre risques identifiés à partir de l'annexe 1.5, dont au moins un de maintenance, un d'évolutivité et un de sécurité | 0,5 |
| b-2 | Évaluation de chaque risque avec les échelles fournies (probabilité, gravité, criticité lue dans la matrice), justifiée par le cas | 0,5 |
| b-3 | Une mesure adaptée pour chaque risque (éviter, réduire, transférer, accepter), cohérente avec le dispositif de pilotage | 0,5 |

**Réponse attendue**

*a) Le dispositif de pilotage*

Piloter un projet, c'est fixer qui décide, qui exprime le besoin, qui réalise et qui contrôle, et organiser des étapes closes par des jalons de décision, du cahier des charges jusqu'au plan qualité et à la mise en service (annexe 1.7 ; F05 § 1 et § 6). Le projet en est dépourvu : aucun cahier des charges validé, aucun comité, aucun plan qualité, une recette faite par l'intégrateur et une bascule en une fois.

*Étapes et jalons* (0,5 pt)

| Étape | Contenu | Jalon de décision |
|---|---|---|
| 1. Cadrage | objectifs, périmètre (neuf laboratoires, environ 400 instruments), acteurs, risques | note de cadrage validée par la présidente (mars 2028) |
| 2. Harmonisation et cahier des charges | méthodes harmonisées avec P5 (question 1.1) ; besoins exprimés par les laboratoires des trois groupes | cahier des charges validé par M. CAMPERNOT et Mme VERDALIAC et annexé au contrat : la signature prévue en avril 2028 est reportée à cette validation (été 2028) |
| 3. Paramétrage et interfaces | paramétrage sur les méthodes harmonisées ; interfaces par famille d'instruments | dossier de paramétrage validé ; interfaces recettées famille par famille (2029) |
| 4. Recette | technique par QUARVELIS Intégration, puis fonctionnelle par les utilisateurs clés, sur des cas de test reliés aux exigences | procès-verbal de recette prononcé par VELMORANE Analyses (fin 2029) |
| 5. Pilote | un laboratoire historique autre que Montrévoz | décision de généraliser après vérification des méthodes du laboratoire pilote (début 2030) |
| 6. Déploiement | les autres laboratoires historiques d'abord (échéance de leur logiciel), puis les laboratoires ex-SOLVÉRIC et le laboratoire racheté en 2027 | accord de la direction qualité avant chaque bascule |
| 7. Clôture | arrêt des trois anciens logiciels, bilan, passage en maintenance | anciens logiciels arrêtés avant le 31 décembre 2030 |

*Instances et rôles* (0,5 pt)

| Instance ou rôle | Composition | Rôle |
|---|---|---|
| **Sponsor** | Mme Hélène VARGNOLLE, présidente | porte le projet, arbitre, valide les jalons majeurs |
| **Comité de pilotage** (mensuel) | présidente, M. CAMPERNOT, vous, Mme VERDALIAC, un directeur de laboratoire par groupe (par exemple M. TARNOUVEL, Mme ESCOURVAL, M. PERDRIGEAN), directeur de projet de QUARVELIS Intégration | décide aux jalons, arbitre les développements spécifiques, suit les risques |
| **Comité de projet** (hebdomadaire) | chef de projet des laboratoires, chef de projet de la DSI, chef de projet de QUARVELIS Intégration | coordonne les travaux, traite les anomalies |
| **Maîtrise d'ouvrage** | direction des opérations (M. CAMPERNOT) et laboratoires | exprime le besoin, valide le cahier des charges, prononce la recette |
| **Maîtrise d'œuvre** | QUARVELIS Intégration, pilotée par la DSI | paramètre, développe, intègre ; la DSI coordonne, contrôle et prépare la reprise de la maintenance |

*Rôle des laboratoires et de la direction qualité* (0,5 pt)

- **Les laboratoires** : un **utilisateur clé** dans chacun des neuf laboratoires, y compris les quatre rachetés, participe au cahier des charges, aux tests et à la formation de ses collègues ; les directeurs de laboratoire siègent au comité de pilotage. Associer les laboratoires rachetés dès le cahier des charges évite qu'on leur dise encore ce qui sera possible « après le logiciel unique ».
- **La direction qualité** : Mme VERDALIAC établit avec la DSI le **plan qualité** du projet (organisation, revues aux jalons, plan de tests, critères d'acceptation, gestion des versions du paramétrage) ; elle désigne qui valide les paramétrages des calculs de résultats ; elle planifie la vérification des quelque 300 méthodes, laboratoire par laboratoire ; elle donne son accord avant chaque bascule. La qualité est ainsi intégrée au projet et non contrôlée après coup.

*Mode de bascule* (0,5 pt)

La bascule « en une fois » des neuf laboratoires est à écarter : vérifier environ 300 méthodes en un week-end est impossible, et un incident arrêterait tous les laboratoires en même temps, avec des échantillons en cours d'analyse. La bascule est **progressive** : un laboratoire pilote, puis des vagues par groupe ; pour chaque laboratoire, reprise des données testée à blanc, vérification des méthodes avant d'émettre des résultats sous accréditation, quelques jours de fonctionnement en parallèle pour les analyses les plus sensibles, **plan de retour arrière** vers l'ancien logiciel et assistance renforcée sur place. Le calendrier tient avant la fin 2030 si le pilote a lieu début 2030.

*b) Quatre risques du projet*

| Risque (type) | Cause dans l'annexe 1.5 | Probabilité | Gravité | Criticité | Mesure |
|---|---|---|---|---|---|
| **R1 – Dépendance de la maintenance** (maintenance) | maintenance corrective et évolutive par QUARVELIS Intégration seule ; documentation en fin de projet ; aucune propriété des paramétrages | 3 – probable | 3 – grave : corrections lentes ou coûteuses, impossibilité de changer de prestataire | élevée | **réduire** : documentation à chaque étape, deux ou trois personnes de la DSI formées au paramétrage pendant le projet, propriété des paramétrages et des spécifiques (question 1.4) |
| **R2 – Logiciel figé par les développements spécifiques** (évolutivité) | paramétrage et spécifiques demandés par neuf laboratoires aux pratiques différentes ; un dixième laboratoire possible en 2028 ou 2029 | 3 – probable | 3 – grave : nouvelles versions du progiciel inapplicables, intégration d'un laboratoire ou d'un instrument longue et coûteuse | élevée | **éviter** autant que possible : méthodes harmonisées avant le paramétrage (P5), règle « le standard d'abord », chaque spécifique arbitré par le comité de pilotage ; interfaces conçues pour être réutilisées par un nouveau laboratoire |
| **R3 – Accès et données de production mal protégés** (sécurité) | accès permanent à distance par un compte commun ; copie complète des bases de production dans l'environnement de l'intégrateur | 3 – probable | 4 – critique : modification non tracée de résultats, fuite des données des clients | critique | **réduire** : comptes nominatifs, accès ouverts à la demande et tracés, tests sur des données fictives ou rendues anonymes, clauses de sécurité et de confidentialité ; données personnelles protégées (RGPD, en principe) |
| **R4 – Bascule en une fois des neuf laboratoires** (mise en service et qualité) | bascule un même week-end ; environ 300 méthodes à vérifier ; anciens logiciels arrêtés le lundi | 4 – quasi certaine | 4 – critique : résultats non émis ou faux, accréditation et confiance des clients mises en jeu | critique | **éviter** : bascule progressive après un pilote, vérification des méthodes avant chaque bascule, plan de retour arrière |

Les deux risques critiques (R3 et R4) sont traités avant la signature du contrat ; les deux risques élevés sont suivis à chaque comité de pilotage dans un registre des risques.

**Réponses tolérées**
- Autres risques tirés de l'annexe : reprise incomplète des données des trois anciens logiciels ; interfaces avec 400 instruments d'une trentaine de fabricants qui prennent du retard ; rejet du logiciel par les laboratoires rachetés ; cahier des charges rédigé par l'intégrateur qui ne couvre pas les besoins ; dépassement de l'échéance du 31 décembre 2030.
- Évaluations différentes d'un niveau, si elles sont justifiées par le cas et lues correctement dans la matrice.
- Recette fonctionnelle, procès-verbal et anomalies classées par gravité développés dans le plan qualité ; mention de la maintenance adaptative.
- Mention d'un RACI ou d'une analyse des modes de défaillance (AMDEC) en appui.

**Erreurs fréquentes**
- *Dispositif sans jalons de décision* ou sans place pour les laboratoires rachetés et la qualité (`JUR-P03` ; F05 § 8).
- *Risques génériques* (« risque technique ») sans cause tirée de l'annexe, ou évalués sans l'échelle fournie (`JUR-P02` ; `JUR-T08`).
- *Bascule en une fois acceptée* sans examen de la vérification des méthodes.
- *Choix d'une méthode de projet, diagramme de Gantt, chiffrage du projet ou analyse des exigences d'accréditation* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Acteurs et instances d'un projet | sponsor, maîtrise d'ouvrage, maîtrise d'œuvre, comités | F05 § 1 ; F02 § 6 | notion de cours |
| Plan qualité, recette, mise en production | plan qualité, recette par le client, bascule progressive, retour arrière ; maintenance corrective et évolutive | F05 § 6 | notion de cours |
| Risques d'un projet | identification, cotation, traitement, suivi | F05 § 5 | notion de cours |
| RGPD | données des contacts des clients et des préleveurs, en principe | `rgpd` | en vigueur [V] |

---

### 1.6 – L'appropriation de la base partagée des modes opératoires (1 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.6 (note de la directrice qualité, témoignage), 1.1 (plan « VELMORANE 2031 ») et 1.7 (appropriation d'un dispositif de connaissances).

**Barème indicatif (1 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Appropriation précisée (usage intégré aux pratiques, au-delà de la mise en ligne d'un outil) et premier levier, appliqué aux faits de l'annexe 1.6 | 0,5 |
| a-2 | Second levier, distinct du premier, appliqué aux faits de l'annexe 1.6 | 0,5 |

**Réponse attendue**

**S'approprier** un dispositif de gestion des connaissances, c'est en faire un élément ordinaire de son travail : en comprendre l'intérêt, y contribuer, s'y fier et le consulter au moment où l'on en a besoin. Mettre une base en ligne ne suffit pas : la gestion des connaissances ne se réduit pas à un outil documentaire et repose sur les outils, les processus et la culture (annexe 1.7 ; F06 § 2.3 ; ET-21). La base de VELMORANE Analyses n'est pas appropriée : 70 % des consultations viennent du siège et 5 % des laboratoires rachetés, qui emploient pourtant 150 des quelque 500 techniciens ; les techniciens impriment des modes opératoires sans savoir s'ils sont à jour et consultent oralement leurs experts.

Deux leviers sont attendus parmi les suivants (0,5 pt chacun).

- **Associer les laboratoires rachetés et leurs experts à l'harmonisation** : les deux ou trois techniciens reconnus de chaque laboratoire deviennent des **référents** qui comparent leurs méthodes à celles de Montrévoz, contribuent aux modes opératoires harmonisés et les présentent à leurs collègues. On répond ainsi au témoignage (« personne ne nous a demandé notre avis ») et à l'attachement à des méthodes « accréditées depuis quinze ans » : le désir d'adopter vient de la participation (ADKAR, en appui). Les experts, aujourd'hui consultés oralement, deviennent les relais de la base.
- **Intégrer la base au geste de travail en zone d'analyse** : le mode opératoire en vigueur doit être accessible là où il sert, près de l'instrument, sans retirer les gants (accès direct depuis le poste de l'instrument ou affichage au poste de travail, sans choix d'outil ici) ; toute copie imprimée porte sa version et sa date et est retirée à chaque révision. La base devient le seul mode opératoire de référence, ce qui sert aussi l'harmonisation des méthodes (objectif 1).
- **Donner le sens et accompagner sur place** : expliquer aux techniciens des laboratoires rachetés pourquoi harmoniser (même résultat quel que soit le laboratoire, préparation du logiciel unique), puis montrer la base dans chaque laboratoire, en courtes séances au rythme des séries d'analyses (« on ne nous a jamais montré la base ») ; reconnaître les contributions des référents.

**Réponses tolérées**
- Autres leviers fondés sur l'annexe : mise à jour signalée aux techniciens concernés à chaque révision ; temps dédié des référents ; communauté de pratique entre laboratoires par famille d'analyses.
- Référence au modèle SECI (socialisation et externalisation des savoirs des experts) ou aux huit étapes de Kotter en appui, si chaque levier reste appliqué au cas.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à l'outil* (« changer de logiciel », « ajouter un moteur de recherche ») (ET-21 ; F06 § 6).
- *Leviers génériques* (« former », « communiquer ») sans les faits de l'annexe : gants, poste partagé, experts, techniciens des laboratoires rachetés (`JUR-P04` ; `JUR-T01`).
- *Obligation imposée sans accompagnement*, qui renforce les résistances des laboratoires rachetés (`JUR-G09`).
- *Gestion des compétences, plan de formation individuel ou choix d'un outil* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Appropriation d'un dispositif de connaissances | culture, participation, intégration au travail, reconnaissance | F06 § 2.3 ; ET-21 | notion de cours |
| ADKAR (Prosci) | conscience, désir, connaissance, capacité, renforcement, en appui | `adkar` ; F05 § 7 | publié [V] |
| Huit étapes de Kotter | conduite du changement, en appui | `kotter_8_etapes` ; F05 § 7 | publié [V] |
| Modèle SECI (Nonaka et Takeuchi, 1995) | savoirs tacites des experts, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V] |
