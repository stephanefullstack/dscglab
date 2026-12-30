# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 142 — Dossier 1 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 3.1, schéma directeur, démarche et erreur type ; § 3.2, portefeuille de projets ; § 6, structure du tableau de bord ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel, solution ; § 2, gouvernance et management ; § 3, COBIT 2019 ; § 5, ITIL ; § 6, comitologie), F03 architecture et urbanisation (§ 1, zones, quartiers, îlots et règles d'urbanisme ; § 2, cartographies ; § 3, intégration ; § 6, architecture cible ; § 7, pièges), F04 ESN et contrats (§ 3, niveaux de service et pénalités ; § 4, clauses d'audit et de réversibilité ; § 5, gouvernance de la relation ; § 6, risques de dépendance ; § 7, pièges), F05 projets (§ 1, acteurs ; § 6, plan d'assurance qualité, recette, mise en production), F06 connaissances (§ 1, savoirs tacites et explicites ; § 2, dispositif, gouvernance, appropriation ; § 6, pièges), F09 performance du SI (§ 4, tableau de bord et indicateurs à cinq champs), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 4, gouvernance ; § 5, AI Act), F14 numérique responsable (§ 3 et § 4, en appui de l'indicateur de réemploi et de l'accessibilité), F15 RGPD opérationnel (en principe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (entrées vérifiées les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Le schéma directeur du système d'information 2029-2032 | `1.1.c` Méthodologies de planification stratégique du SI | 3 |
| 1.2 Le tableau de bord du système d'information pour le bureau et le comité de direction | `1.2.e` Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) | 2,5 |
| 1.3 L'architecture héritée et l'architecture cible | `1.3.a` Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes | 2 |
| 1.4 La gouvernance du contrat d'infogérance | `1.4.e` Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) | 2 |
| 1.5 La recette du logiciel unique de gestion de la formation | `1.5.f` Mise en œuvre et contrôle du plan qualité | 1,5 |
| 1.6 Les connaissances des conseillers d'entreprise | `1.6.a` Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle | 2 |
| **Dossier 1 – Orienter, piloter et organiser le système d'information de la chambre** |  | **13** |

Répartition indicative : connaissances (schéma directeur et plan de projet, tableau de bord du SI intégrant l'ESG, évaluation d'une architecture et urbanisation, leviers de gouvernance d'une relation avec un prestataire, plan qualité et plan de tests, composantes d'une stratégie de gestion des connaissances) environ 3 points (items 1.1-1, 1.2-1, 1.3-1, 1.4-1, 1.5-1 et 1.6-1) ; analyse des annexes et recommandations environ 10 points, soit plus des trois quarts. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit environ 58 minutes.

Aucun droit public n'est attendu : le statut d'établissement public de la chambre, son assemblée générale élue, son bureau, la fusion de 2022 et sa ressource fiscale affectée sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Aucune règle de l'organisation des chambres, aucune règle de l'achat public (aucune procédure de choix d'un prestataire n'est à organiser), aucune analyse juridique du contrat d'infogérance, aucune règle de l'apprentissage ou de son financement, aucun chiffrage du projet, aucun calcul de rentabilité, aucune analyse des coûts par activité, aucun calcul d'émissions et aucune gestion des compétences ne sont demandés.

---

### 1.1 – Le schéma directeur du système d'information 2029-2032 (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI ». Notion incluse : schéma directeur (diagnostic, vision cible, axes, feuille de route, indicateurs) distingué du plan de projet opérationnel. Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (constats de la DSI, neuf projets, tailles, prérequis, échéances, capacité, propos des directeurs), 1.1 (objectifs d'« Entreprendre 2031 », système d'information) et 1.8 (schéma directeur, gouvernance).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1.1-1 | Schéma directeur présenté (document de planification à trois à cinq ans, établi à partir de la stratégie ; démarche : cadrage, diagnostic, orientations, cible, portefeuille ordonnancé, pilotage et révision) et distingué du plan d'un projet ; appliqué à une chambre sans schéma directeur depuis 2020 | 0,5 |
| 1.1-2 | Quatre constats du diagnostic, chacun appuyé sur un fait chiffré de l'annexe 1.2 (doublons et fichiers des entreprises, portail et ressaisies, DSI absorbée et capacité limitée, absence d'arbitrage et échéance de l'infogérance) | 0,5 |
| 1.1-3 | Vision cible formulée en services rendus, et trois axes rattachés chacun à un objectif d'« Entreprendre 2031 », avec les projets qu'ils regroupent (0,5 pour la vision et la cohérence d'ensemble, 0,5 pour les trois axes) | 1 |
| 1.1-4 | Feuille de route en trois étapes qui place les neuf projets en respectant les prérequis (P2 et P8 avant P3, P3 avant P4, P2 avant P6, P8 avant P7), la capacité (deux grands projets et un projet moyen au plus) et les échéances (P9 fin 2030, P5 fin 2032), avec les arbitrages expliqués aux directions (1 pt si les trois contraintes sont respectées et les arbitrages justifiés ; 0,5 si une contrainte est violée ou si les arbitrages ne sont pas expliqués) | 1 |

**Réponse attendue**

*Le schéma directeur et le plan d'un projet* (0,5 pt)

Le **schéma directeur du système d'information** est le document qui planifie, sur **trois à cinq ans** et **à partir de la stratégie de l'organisation**, l'évolution de son système d'information. Sa démarche enchaîne : un **cadrage** (commanditaire, instance de validation) ; un **diagnostic** de l'existant (applications, données, organisation de la DSI, satisfaction des utilisateurs, prestataires) ; les **orientations** tirées de la stratégie et des besoins des métiers ; une **cible** (vision, architecture, organisation) ; un **portefeuille de projets** priorisé et ordonnancé, avec des moyens en ordre de grandeur et des risques ; un **pilotage** par indicateurs et une **révision annuelle** (annexe 1.8 ; F01 § 3.1). Il se distingue du **plan d'un projet**, qui organise les tâches, les délais, les ressources et les livrables d'**un seul** projet déjà décidé : le schéma directeur dit quels projets mener, pourquoi et dans quel ordre ; le plan de projet dit comment mener chacun d'eux (ET-07). À la CCI Arvelonne-Tréfanges, le dernier schéma directeur, celui de l'ancienne chambre d'Arvelonne, s'est arrêté en 2020 ; la chambre fusionnée n'en a jamais eu, alors qu'une fusion est le cas type où il faut planifier les infrastructures, les données, les applications et l'organisation (`JUR-G08`).

*Quatre constats du diagnostic* (0,5 pt)

1. **Un système d'information doublé par la fusion** : deux logiciels de relation avec les entreprises (A et B), deux logiciels de gestion de la formation (C et D), deux hébergements ; deux fichiers des entreprises (28 000 et 20 000 fiches), dont environ 6 000 entreprises en double, sans responsable. La chambre paie et maintient deux fois les mêmes fonctions, contre l'objectif 4 d'« Entreprendre 2031 ».
2. **Un guichet unique de façade** : le portail, unique depuis 2024, renvoie par courriel vers l'un ou l'autre site, où la demande est ressaisie ; une entreprise n'a pas la même histoire à Arvelonne et à Tréfanges (« l'antenne de Tréfanges ignore ce qu'elles ont fait avec Arvelonne »). L'objectif 1 n'est pas servi par le SI.
3. **Une DSI absorbée par l'exploitation et à la capacité limitée** : environ 70 % du temps de ses 22 personnes va à l'exploitation et aux applications en double, 20 % seulement aux projets ; elle ne peut mener que deux grands projets et un projet moyen à la fois, alors que neuf projets sont demandés, dont cinq grands.
4. **Aucune gouvernance des choix** : aucun schéma directeur depuis 2020, des projets lancés par chaque direction au fil des budgets, jamais arbitrés par le comité de direction, des demandes concurrentes pour 2029 (P3, P4, P7) ; dans le même temps, deux échéances s'imposent : le contrat d'infogérance prend fin le 31 décembre 2030 (P9), et la billetterie ne sera plus maintenue après 2032 (P5).

*La vision cible et trois axes* (1 pt)

**Vision cible pour 2032** : « Un système d'information unifié autour d'un référentiel unique des entreprises, qui offre aux entreprises, aux apprenants et aux visiteurs un seul point d'entrée et une même réponse sur tout le territoire ; une DSI qui consacre l'essentiel de son temps aux projets plutôt qu'aux doublons ; des prestataires pilotés ; un SI exemplaire dans l'accompagnement des transitions des PME. » La vision dit ce que le SI apporte à la chambre, et non quels logiciels acheter.

| Axe | Objectif d'« Entreprendre 2031 » | Projets regroupés | Résultat attendu |
|---|---|---|---|
| **Axe 1 — Un guichet unique pour les entreprises** | 1 : offrir aux entreprises un guichet unique sur tout le territoire | P2 référentiel unique des entreprises, P3 logiciel unique de relation, P4 assistant d'orientation | une entreprise connue une seule fois, suivie par tous les conseillers des deux sites, orientée dès le portail |
| **Axe 2 — Un socle unifié, maîtrisé et sécurisé** | 4 : maîtriser les coûts et sécuriser les services après la fusion | P1 logiciel unique de gestion de la formation (qui sert aussi l'objectif 2), P8 plateforme d'échanges, P9 échéance de l'infogérance et hébergement unique, P5 nouvelle billetterie, P7 capteurs (jauges de sécurité) | plus aucune fonction en double fin 2031, un hébergement unique, des échanges sans ressaisie, un prestataire piloté |
| **Axe 3 — Des services numériques pour les transitions des PME** | 3 : accompagner la transition écologique et numérique des PME | P6 plateforme de données de durabilité ; exemplarité de la chambre (réemploi des équipements, accessibilité des services en ligne, annexe 1.3) | un service nouveau pour les PME, appuyé sur le référentiel des entreprises, et une chambre qui applique à son SI ce qu'elle conseille |

*La feuille de route en trois étapes* (1 pt)

Contraintes lues dans l'annexe 1.2 : au plus **deux grands projets** et **un projet moyen** en même temps (grand ≈ 12 mois, moyen ≈ 6 mois) ; prérequis : **P2 et P8 avant P3**, **P3 avant P4**, **P2 avant P6**, **P8 avant P7** ; échéances : **P1** stabilisé fin 2029, **P9** terminé au 31 décembre 2030, **P5** terminé avant la fin de 2032.

| Étape | Période | Grands projets (deux au plus) | Projet moyen (un au plus) | Jalons et justification |
|---|---|---|---|---|
| **1 — Sécuriser et préparer les fondations** | 2e semestre 2029 | P1 (bascule et stabilisation), P9 (préparation de l'échéance de l'infogérance) | P8 plateforme d'échanges | P1 et P9 ne peuvent attendre (rentrée, échéance à dix-huit mois) et occupent les deux places de grands projets : **le référentiel (P2) ne peut pas démarrer avant 2030**. P8 est le prérequis de P3 et de P7. Jalon : décision sur l'infogérance avant la fin de 2029 |
| **2 — Unifier les données et le socle** | 2030 | P2 référentiel unique des entreprises, P9 (transition vers le prestataire retenu, hébergement unique au 31/12/2030) | P8 (démarrée à l'automne 2029, après la bascule ; fin au 1er semestre 2030), puis P7 capteurs au 2e semestre | P2 démarre dès que P1 libère sa place ; P7 attend P8 et la place du projet moyen. Jalons : un seul fichier des entreprises fin 2030 ; un seul hébergement au 1er janvier 2031 |
| **3 — Ouvrir le guichet unique et les nouveaux services** | 2031-2032 | P3 logiciel unique de relation (2031), P5 nouvelle billetterie (2e semestre 2031 – 1er semestre 2032) | P6 plateforme de durabilité (1er semestre 2031), puis P4 assistant d'orientation (2032) | P3 attend P2 et P8 ; P6 attend P2 ; P4 attend P3 ; P5 se termine avant la fin de la maintenance de 2032. Jalon : guichet unique opérationnel fin 2031, horizon d'« Entreprendre 2031 » |

Arbitrages à expliquer aux directions : le logiciel unique de relation et l'assistant d'orientation, demandés pour 2029, ne peuvent pas venir avant leurs fondations (un logiciel unique alimenté par deux fichiers contradictoires reproduirait les doublons ; un assistant qui envoie des courriels à deux sites ne serait pas un guichet unique) ; les capteurs, « petit projet », attendent la plateforme d'échanges pour ne pas créer un silo de plus. Le levier de capacité est la fin des doublons elle-même : chaque fonction unifiée rend à la DSI une partie des 70 % de temps d'exploitation.

**Pilotage du schéma directeur** : il est adopté par le bureau à l'automne 2029, comme le demande la directrice générale ; un comité stratégique du numérique (directrice générale, directeurs, vous-même, le DSI) suit chaque trimestre les jalons et arbitre toute nouvelle demande au regard des axes ; le schéma est révisé chaque année ; ses indicateurs alimentent le tableau de bord de la question 1.2 (jalons tenus, fonctions en double).

**Réponses tolérées**
- Autres constats tirés de l'annexe 1.2 (deux hébergements exploités séparément, fiches d'entreprises sans responsable, projets des directions concurrents), si quatre constats distincts sont appuyés sur des faits.
- Autres axes (un axe propre à la formation rattaché à l'objectif 2, avec P1 ; un axe « données et pilotage »), si chacun est rattaché à un objectif d'« Entreprendre 2031 » et si tous les projets y trouvent leur place.
- Autre ordonnancement qui respecte les prérequis, la capacité et les échéances (P7 au 1er semestre 2030 si P8 est terminé, P6 au 2e semestre 2031, P5 commencé en 2032), ou hypothèse explicite d'un renfort temporaire de la DSI.
- Mention du portefeuille de projets évalué par la valeur, le risque et l'effort (F01 § 3.2), ou de COBIT 2019 pour le domaine « aligner, planifier, organiser », en principe.

**Erreurs fréquentes**
- *Schéma directeur confondu avec un plan de projet* ou réduit à une liste de projets sans diagnostic, vision ni axes (ET-07 ; `JUR-G08`).
- *Feuille de route qui ignore les prérequis* (logiciel unique de relation avant le référentiel des entreprises, assistant avant le logiciel de relation) *ou la capacité* (cinq grands projets lancés en 2029) (`JUR-T08`).
- *Stratégie réduite à l'achat de logiciels* ou à la standardisation d'un progiciel (ET-06 ; `JUR-G02`).
- *Chiffrage du projet, calcul de rentabilité ou analyse stratégique générale du territoire* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Schéma directeur du SI | démarche, contenu, horizon de trois à cinq ans, distinction avec le plan de projet | F01 § 3.1 ; ET-07 | notion de cours |
| Portefeuille de projets | arbitrage par la valeur, le risque et l'effort ; ordonnancement | F01 § 3.2 | notion de cours |
| COBIT 2019 (ISACA) | gouvernance distincte du management ; domaine « aligner, planifier, organiser », en principe | `cobit_2019` ; F02 § 2 et § 3 | en vigueur [V] |
| Comitologie | comité stratégique du numérique | F02 § 6 | notion de cours |

---

### 1.2 – Le tableau de bord du système d'information pour le bureau et le comité de direction (2,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.e` « Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) ». Notion incluse : tableau de bord équilibré à quatre axes dont un axe de durabilité, indicateurs justifiés avec formule, source, fréquence et cible. Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (reporting mensuel, attentes des élus et de la directrice générale, mesures disponibles, valeurs de 2028 et cibles), 1.1 (objectifs d'« Entreprendre 2031 ») et 1.8 (tableau de bord du SI, gouvernance).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1.2-1 | Principes du tableau de bord : quatre axes adaptés de l'IT Balanced Scorecard et reliés à la stratégie, indicateurs environnementaux, sociaux et de gouvernance intégrés, peu d'indicateurs, une cible et un commentaire par indicateur, destinataires et rythme | 0,5 |
| 1.2-2 | Trois défauts du reporting actuel, appuyés sur l'annexe 1.3 | 0,5 |
| 1.2-3 | Quatre axes, dont un axe de durabilité, et un indicateur par axe relié à une attente de l'annexe 1.3, avec sa valeur de 2028 et sa cible ; destinataires et rythme (bureau, comité de direction) | 0,5 |
| 1.2-4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), dont celui de l'axe de durabilité (0,5 par indicateur) | 1 |

**Réponse attendue**

*Les principes* (0,5 pt)

Un **tableau de bord du système d'information** donne à ceux qui décident une vue courte et régulière de ce que le SI apporte à la stratégie, de la qualité du service, de l'avancement des projets et des risques. L'**IT Balanced Scorecard** (Van Grembergen, 2001) l'organise en perspectives équilibrées (contribution à l'organisation, utilisateurs, excellence opérationnelle, orientation future) ; le sujet zéro en retient une variante à **quatre axes** (performance financière, qualité de service, projets et innovation, durabilité et ESG) ; le programme demande d'y **intégrer** les dimensions environnementale, sociale et de gouvernance, reliées aux autres axes, et non de les isoler (annexe 1.8 ; F01 § 6 ; F09 § 4). Règles : peu d'indicateurs (quatre à huit), chacun relié à un objectif, avec une formule, une source fiable, une fréquence, une **cible** et un commentaire ; un niveau de détail adapté au destinataire.

*Trois défauts du reporting actuel* (0,5 pt)

1. **Des indicateurs de moyens techniques, sans lien avec la stratégie ni avec les attentes** : disponibilité des serveurs, tickets, espace disque, courriels bloqués ; rien sur les doublons et les coûts (trésorier), les services aux apprenants et aux entreprises (vice-présidente), l'empreinte et l'accessibilité (élu référent), les projets et la sécurité des personnes (directrice générale), ni sur « Entreprendre 2031 » (ET-18).
2. **Un document qui ne permet pas de décider** : 25 indicateurs sur 30 pages, sans cible ni commentaire ; une disponibilité de 99,9 % des serveurs n'empêche pas que « le portail est tombé deux fois pendant les inscriptions de mai » (annexe 1.5) : le reporting mesure ce qui est facile, pas ce qui compte.
3. **Un mauvais circuit et une source non vérifiée** : présenté au seul comité de direction, jamais au bureau, qui gouverne la chambre ; établi pour l'essentiel à partir des rapports de l'ESN, que la chambre ne contre-vérifie pas (annexe 1.5).

*Le tableau de bord proposé* (0,5 pt)

- **Destinataires et rythme** : le **bureau** reçoit chaque trimestre une page (quatre indicateurs, cible, tendance, commentaire de deux lignes, décision attendue) ; le **comité de direction** reçoit chaque mois la même page, détaillée par direction et complétée des indicateurs de suivi des projets et du prestataire ; les 25 indicateurs techniques restent un outil de la DSI. Vous en êtes responsable ; chaque indicateur a un propriétaire de sa donnée.

| Axe | Attente servie | Indicateur | Valeur 2028 | Cible |
|---|---|---|---|---|
| **Maîtrise des coûts** (financier) | trésorier : doublons de la fusion | nombre de fonctions assurées par deux applications ou deux hébergements | 3 | aucune fin 2031 (2 fin 2029 après P1, 1 fin 2030 après P9) |
| **Service aux apprenants et aux entreprises** (client) | vice-présidente : services aux apprenants et aux entreprises | délai moyen de traitement d'une inscription déposée sur le portail | 8 jours ouvrés | 2 jours ouvrés en 2031 |
| **Projets et sécurité** (processus) | directrice générale : projets | part des jalons des projets du SI tenus à la date prévue | 40 % (4 sur 10) | 80 % en 2030 |
| **Durabilité** (environnement, social, gouvernance) | élu référent : empreinte du SI | part des équipements numériques réformés remis en réemploi | 10 % (40 sur 400) | 50 % en 2031 |

L'intégration de l'ESG : l'indicateur de réemploi sert aussi la maîtrise des coûts (des équipements reconditionnés ou revendus) et devra figurer dans les exigences du futur contrat d'infogérance, qui couvre la gestion des postes (P9) ; l'accessibilité des services en ligne (S) sert l'axe client ; la sensibilisation à la sécurité (G) sert l'axe des projets et de la sécurité. Le tableau de bord suit aussi les jalons du schéma directeur (question 1.1).

*Deux indicateurs complets* (1 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des équipements numériques réformés remis en réemploi** | équipements numériques réformés dans l'année remis en réemploi (reconditionnement, don, revente) / équipements numériques réformés dans l'année × 100 | inventaire des équipements tenu par la DSI, rapproché des bordereaux de reprise des équipements | semestrielle, au bureau et au comité de direction | 50 % en 2031 (10 % en 2028 : 40 sur 400) | environnement |
| **Délai moyen de traitement d'une inscription déposée sur le portail** | somme des délais, en jours ouvrés, entre le dépôt de l'inscription sur le portail et sa confirmation à l'apprenant / nombre d'inscriptions confirmées dans le mois | horodatage du portail et du logiciel unique de gestion de la formation, au lieu du relevé manuel des campus | mensuelle au comité de direction, trimestrielle au bureau | 2 jours ouvrés en 2031 (8 jours ouvrés en 2028) | client |
| **Nombre de fonctions assurées par deux applications ou deux hébergements** | nombre de fonctions (relation avec les entreprises, gestion de la formation, hébergement…) assurées en double à la fin du trimestre | inventaire des applications et cartographie tenus par la DSI | trimestrielle, au bureau | aucune fin 2031 (3 en 2028) | financier |
| **Part des jalons des projets du SI tenus à la date prévue** | jalons du schéma directeur atteints à la date prévue dans le trimestre / jalons prévus dans le trimestre × 100 | comptes rendus des comités de projet, consolidés par la DSI dans le planning du schéma directeur | trimestrielle, au bureau et au comité de direction | 80 % en 2030 (40 % en 2028 : 4 sur 10) | processus |

Deux indicateurs complets sont attendus, dont celui de l'axe de durabilité ; les quatre sont donnés ici. Le premier répond à l'élu référent sans exiger de mesure d'empreinte ni de calcul d'émissions : faire durer et réemployer les équipements est le principal levier du numérique responsable, qui ne se réduit pas à l'électricité (ET-12 ; ET-38 ; F14 § 3). Le deuxième rend visible ce que vit l'apprenant, et non l'état des serveurs.

**Réponses tolérées**
- Autres indicateurs complets pris dans l'annexe 1.3 : dépenses du SI rapportées aux ressources (environ 5,6 % en 2028, cible 5 % au plus en 2032, axe financier) ; apprenants satisfaits des services en ligne (60 %, cible 80 % en 2031, axe client) ; services en ligne conformes aux règles d'accessibilité retenues par la chambre (3 sur 12, cible 12 sur 12 en 2031, axe social, possible pour l'axe de durabilité) ; collaborateurs et vacataires sensibilisés à la sécurité dans l'année (30 %, cible 90 % en 2030, axe gouvernance ou processus).
- Axes de l'IT Balanced Scorecard (contribution à l'organisation, utilisateurs, excellence opérationnelle, orientation future) à la place de la structure du sujet zéro, si un axe porte la durabilité et si les indicateurs ESG restent reliés aux autres.
- Autres défauts : aucun indicateur sur les prestataires ; aucune tendance ; aucun propriétaire des données, s'ils sont appuyés sur l'annexe.

**Erreurs fréquentes**
- *Indicateurs ESG isolés dans une liste séparée*, génériques, ou tableau de bord limité aux indicateurs techniques de la DSI (limite du programme ; ET-18).
- *Indicateur incomplet* (sans source, sans fréquence ou sans cible) ou non relié à une attente de l'annexe (`JUR-A02`).
- *Calcul d'émissions, chiffres d'empreinte inventés, analyse des coûts par activité, règles de gouvernance des établissements publics* (`JUR-T07`) — non demandés.
- *Numérique responsable réduit à l'électricité* (ET-12 ; ET-38).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| IT Balanced Scorecard (Van Grembergen, 2001) | perspectives du tableau de bord appliqué au SI | `van_grembergen_it_bsc` ; F01 § 6 ; F09 § 4 | modèle théorique, publié [V] (référence) |
| Indicateurs à cinq champs | formule, source, fréquence, cible, axe ; ESG intégré | F09 § 4 ; F14 § 4 ; ET-18 | notion de cours |
| Numérique responsable | allongement de la durée de vie, réemploi ; accessibilité | F14 § 3 et § 4 ; ET-12 | notion de cours |
| COBIT 2019 (ISACA) | la direction évalue, oriente et surveille | `cobit_2019` ; F02 § 2 | en vigueur [V] |

---

### 1.3 – L'architecture héritée et l'architecture cible (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.a` « Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes (blockchain, IA, registres distribués,…) ». Limites : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. » « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (applications et échanges, constats, deux projets), 1.2 (projets P2, P8, P4, P7), 1.7 (fiches pratiques des conseillers, en appui de la condition de l'assistant) et 1.8 (urbanisation, IA générative et AI Act, données personnelles).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1.3-1 | Principes d'évaluation d'une architecture (cohérence avec les processus et la stratégie, redondance, intégration des échanges, évolutivité et dépendances, sécurité) et urbanisation définie (zones, quartiers, îlots, zone d'échange, une fonction une fois, une donnée de référence un propriétaire ; démarche stratégique) | 0,5 |
| 1.3-2 | Trois faiblesses de l'architecture héritée, chacune appuyée sur l'annexe 1.4 et sur sa conséquence pour les entreprises ou les apprenants | 0,5 |
| 1.3-3 | Architecture cible urbanisée : zones et quartiers, référentiel unique des entreprises avec un propriétaire, plateforme d'échanges par laquelle passent tous les échanges, justification | 0,5 |
| 1.3-4 | Assistant d'orientation et capteurs placés dans la cible, avec une condition d'intégration précise pour chacun (0,5 si les deux projets sont placés et assortis chacun d'une condition appliquée au cas ; 0 sinon) | 0,5 |

**Réponse attendue**

*Évaluer une architecture et l'urbaniser* (0,5 pt)

On **évalue une architecture** au regard de la stratégie qu'elle doit servir, selon quelques critères : sa **cohérence** avec les processus de l'organisation (suit-elle une entreprise ou un apprenant de bout en bout ?) ; sa **redondance** (fonctions et données en double) ; la qualité de ses **échanges** (automatiques et supervisés, ou ressaisies, courriels et tableurs) ; son **évolutivité** et ses **dépendances** (peut-on remplacer une application sans tout reprendre ?) ; sa **sécurité** (F03 § 2 et § 3). **Urbaniser** le SI, c'est l'organiser, comme une ville, en **zones**, **quartiers** et **îlots** peu dépendants les uns des autres, reliés par une **zone d'échange** commune ; une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire, et chaque îlot est remplaçable sans toucher aux autres (annexe 1.8 ; F03 § 1). C'est une démarche au service de la stratégie (ici, le guichet unique d'« Entreprendre 2031 »), et non un inventaire technique (ET-20).

*Trois faiblesses de l'architecture héritée* (0,5 pt)

1. **Des fonctions et des données en double** : deux logiciels de relation, deux logiciels de formation, et une même entreprise présente dans quatre fichiers ou plus, sous des noms et des coordonnées différents ; environ 6 000 entreprises en double entre A et B. Aucune vue unique de l'entreprise : le guichet unique est impossible.
2. **Des échanges improvisés et des ressaisies** : le portail n'a aucun lien automatique (courriels, puis ressaisie), les factures passent par des fichiers mensuels, les comptes de la plateforme de formation à distance sont créés à la main, le rapport d'activité aux élus est rapproché à la main à partir de quatre extractions ; environ quatre personnes à temps plein ressaisissent. Conséquences : erreurs, délais (huit jours ouvrés pour traiter une inscription, annexe 1.3), chiffres contestables.
3. **Aucune règle d'architecture ni cartographie** : aucune cartographie depuis la fusion ; chaque liaison est construite au cas par cas entre deux applications ; le logiciel unique de gestion de la formation bascule avec ses liaisons « après la bascule » ; et les deux projets des directions sont proposés comme des services isolés, hébergés chez leurs fournisseurs, sans lien avec le reste : l'architecture se dégrade à chaque nouveau projet.

*L'architecture cible* (0,5 pt)

| Zone | Quartiers et îlots | Justification |
|---|---|---|
| **Relation et canaux** | portail, point d'entrée unique ; quartier « orientation » où se place l'**assistant d'orientation** | un seul accès pour les entreprises, les porteurs de projet et les apprenants |
| **Métiers** | quartier « appui aux entreprises » (logiciel unique de relation, service des documents pour l'export) ; quartier « formation » (logiciel unique de gestion de la formation, plateforme de formation à distance) ; quartier « parc des expositions » (billetterie, **capteurs de fréquentation**) | une fonction, une application, pour les deux sites |
| **Référentiels** | **référentiel unique des entreprises** et de leurs dirigeants, dont le propriétaire est la direction de l'appui aux entreprises et que la DSI administre ; référentiels des apprenants et des collaborateurs | une donnée de référence, un propriétaire : toutes les applications (relation, export, billetterie, formation, progiciel commun) lisent la même entreprise |
| **Échanges** | **plateforme d'échanges**, par laquelle passent tous les échanges entre applications et avec les fournisseurs extérieurs, supervisée par la DSI | fin des courriels, des fichiers et des tableurs ; une nouvelle application se raccorde une fois |
| **Pilotage** | tableau de bord du SI (question 1.2), rapport d'activité aux élus alimenté par les référentiels | des chiffres produits une fois, sans rapprochement manuel |
| **Support** | progiciel de gestion commun | alimenté par la plateforme d'échanges |

La cible se construit dans l'ordre du schéma directeur (question 1.1) : plateforme d'échanges et référentiel d'abord, logiciel unique de relation ensuite. Un comité d'architecture vérifie que chaque nouveau projet s'y conforme (F02 § 6).

*Deux projets et leurs conditions d'intégration* (0,5 pt)

- **L'assistant d'orientation** se place dans le quartier « orientation » de la zone relation. **Condition** : il ne répond qu'à partir d'un catalogue des dispositifs et de fiches pratiques **validés et tenus à jour** (question 1.6), et il crée la demande du porteur de projet dans le logiciel unique de relation, par la plateforme d'échanges, au lieu d'un courriel ; c'est pourquoi il vient après P3. Une IA générative produit des réponses **plausibles mais non garanties exactes** : l'essai l'a montré (35 questions sur 50 bien orientées, des dispositifs supprimés, deux réponses différentes à une même question) ; il n'est pas infaillible et ne remplace pas le conseiller, qui confirme l'orientation (F13 § 1 et § 3 ; ET-19). Les visiteurs sont informés qu'ils échangent avec une IA, dans l'esprit des obligations de transparence de l'AI Act applicables depuis le 2 août 2026 ; les conseillers sont formés à son usage (maîtrise de l'IA depuis le 2 février 2025) ; les données personnelles recueillies (nom, téléphone, projet) sont limitées au nécessaire et protégées par le RGPD, en principe.
- **Les capteurs de fréquentation** se placent dans le quartier « parc des expositions ». **Condition** : leurs données appartiennent à la chambre et remontent par la plateforme d'échanges vers la billetterie et le pilotage (rapprocher billets vendus et fréquentation réelle, chiffres remis aux organisateurs), au lieu de rester sur la plateforme du fournisseur ; la chambre garde la possibilité de les récupérer en fin d'abonnement (réversibilité), et les capteurs, objets connectés, sont séparés des autres équipements du réseau du parc, en principe. Ils ne filment pas et n'identifient personne : ils ne traitent pas de données personnelles.

**Réponses tolérées**
- Schéma d'architecture cible en blocs, lisible, légendé et commenté, à la place du tableau.
- Autres faiblesses : service des documents pour l'export isolé du fichier des entreprises ; dépendance envers les fournisseurs des deux projets (plateformes hébergées chez eux, abonnement) ; liaisons du logiciel unique de formation reportées.
- Autres conditions : journalisation des réponses de l'assistant et revue régulière de leur qualité ; clause de réversibilité avec les deux fournisseurs ; mesure de l'effet des capteurs sur la sécurité des manifestations.
- Mention de The TOGAF Standard (10e édition, The Open Group) comme référentiel d'architecture d'entreprise, en principe.

**Erreurs fréquentes**
- *Urbanisation réduite à une liste d'applications ou à des choix techniques*, sans règles ni cible (ET-20 ; `JUR-G07`).
- *Projets ajoutés à côté de l'existant*, sans référentiel ni plateforme d'échanges, ou IA présentée comme un outil technique sans effet sur l'orientation des porteurs de projet et le travail des conseillers (limite du programme ; `JUR-T09`).
- *IA générative présentée comme infaillible* ou confondue avec l'apprentissage automatique (ET-09 ; ET-19).
- *Schéma technique, modèle de données, choix de formats d'échange ou analyse juridique de l'AI Act* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Urbanisation et architecture cible | zones, quartiers, îlots ; règles d'urbanisme ; méthode de la cible | F03 § 1, § 3 et § 6 ; ET-20 | notion de cours |
| IA générative et AI Act | contenus plausibles non garantis ; transparence depuis le 02/08/2026, maîtrise de l'IA depuis le 02/02/2025 | `ai_act` ; F13 § 1, § 3 et § 5 | en vigueur ; application échelonnée [V] |
| RGPD | données des porteurs de projet, en principe | `rgpd` ; F15 | en vigueur [V] |
| The TOGAF Standard (10e édition) | référentiel d'architecture d'entreprise, en principe (réponse tolérée) | `togaf_10` ; F02 § 5 | en vigueur [V] |

---

### 1.4 – La gouvernance du contrat d'infogérance (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.e` « Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) ». Notion incluse : comité de suivi, indicateurs de qualité de service (taux de respect des engagements, délai de résolution), clause d'audit, plan de sortie. Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du contrat, engagements de niveau de service, reporting de 2028, constats), 1.2 (projet P9) et 1.8 (gestion des services et relation avec un prestataire).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1.4-1 | Leviers de gouvernance de la relation : instances à plusieurs niveaux, engagements mesurés par le client, reporting contre-vérifié, pénalités appliquées, clause d'audit, plan d'amélioration, réversibilité préparée ; le client reste responsable | 0,5 |
| 1.4-2 | Analyse du reporting : un incident sur cinq exclu par l'ESN seule ; taux recalculé d'environ 78 % (3 880 sur 5 000), sous le seuil de 95 % ; priorité 1 : 54 % (40 % des incidents critiques exclus) ; reporting non vérifiable ; conclusion nuancée | 0,5 |
| 1.4-3 | Instances de suivi (au moins deux niveaux, composition, fréquence) et trois indicateurs de suivi, dont un complet | 0,5 |
| 1.4-4 | Usage de la clause d'audit (moment, objet, suites) et contenu du plan de sortie à dix-huit mois de l'échéance (au moins quatre éléments appliqués au cas) | 0,5 |

**Réponse attendue**

*Les leviers de gouvernance* (0,5 pt)

La **gouvernance de la relation** avec un prestataire réunit les instances, les rôles, les indicateurs et les règles par lesquels le client oriente, pilote et contrôle la prestation pendant toute la durée du contrat, puis en prépare la fin. Ses leviers : des **instances** à trois niveaux (stratégique, pilotage, opérationnel) ; des **engagements de niveau de service** mesurables, dont la méthode de mesure est connue et **contrôlée par le client** ; des **pénalités** effectivement appliquées ; un **plan d'amélioration** ; la **clause d'audit** ; la **réversibilité**, préparée bien avant l'échéance ; un responsable du contrat qui garde la compétence de contrôler. Externaliser ne transfère pas la responsabilité : la chambre reste responsable de son SI et des données qu'elle confie (annexe 1.8 ; F04 § 3 à § 5 ; ITIL 4, référentiel de bonnes pratiques, F02 § 5).

*L'analyse du reporting de l'ESN* (0,5 pt)

- **Un taux flatteur** : l'ESN affiche 97 % (3 880 incidents résolus dans le délai sur 4 000 retenus), mais elle a exclu 1 000 incidents sur 5 000, soit **un sur cinq**, classés « en attente du client » par ses propres techniciens, sans durée maximale ni validation de la chambre.
- **Le taux recalculé** : en réintégrant les incidents exclus, 3 880 incidents sur 5 000 sont résolus dans le délai, soit **environ 78 %**, très en dessous du seuil de 95 % sous lequel le contrat prévoit des pénalités, qui n'ont jamais été dues. Ce chiffre est un minimum : une partie des incidents exclus a pu être résolue dans le délai, ou retardée à juste titre par l'utilisateur. Le vrai taux se situe entre environ 78 % (aucune exclusion justifiée) et environ 98 % ((3 880 + 1 000) / 5 000, si tous les incidents exclus avaient été résolus dans le délai), et la chambre ne peut pas le connaître.
- **Les incidents critiques** : en priorité 1 (portail, gestion de la formation, billetterie, messagerie), 40 des 100 incidents ont été exclus ; 54 seulement sur 100 sont résolus dans le délai de 4 heures ouvrées, soit 54 % : les pannes les plus graves sont les plus exclues, comme le portail tombé deux fois pendant les inscriptions.
- **Une relation sans pilotage** : rapport établi par l'ESN seule, sans accès de la chambre à l'outil ; un seul comité, en mars 2026 ; clause d'audit jamais utilisée ; pas d'inventaire ni de comptes d'administration détenus par la chambre : la chambre dépend d'un prestataire qu'elle ne contrôle pas, à dix-huit mois de l'échéance.

*Les instances et trois indicateurs* (0,5 pt)

| Instance | Composition (chambre / ESN) | Fréquence | Rôle |
|---|---|---|---|
| **Comité stratégique** | la directrice générale, vous-même, le DSI / un dirigeant de l'ESN et le directeur du compte | une fois par an, et en septembre 2029 pour préparer la décision de renouvellement | orientations, bilan, résultats de l'audit, échéance et plan de sortie |
| **Comité de pilotage** | vous-même ou le DSI, le responsable du contrat à la DSI / le directeur du compte, le responsable du centre de services | mensuel jusqu'à l'échéance (trimestriel prévu au contrat, rétabli et renforcé) | engagements mesurés par la chambre, pénalités, plan d'amélioration, risques, préparation de la sortie |
| **Comité opérationnel** | le responsable du contrat et un correspondant par direction / le responsable du centre de services | hebdomadaire pendant les périodes sensibles (inscriptions, rentrée, grandes manifestations), mensuel sinon | incidents en cours, validation des incidents « en attente du client », changements programmés |

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Taux de respect des délais de résolution, tous incidents compris** | incidents du mois résolus dans le délai de leur priorité, attente non validée par la chambre comprise / incidents du mois × 100 | extraction mensuelle de l'outil de suivi des incidents de l'ESN par la DSI, grâce à un accès en lecture obtenu de l'ESN | mensuelle, au comité de pilotage | 95 % au moins, seuil du contrat (environ 78 % en 2028 en réintégrant les exclusions) | processus |
| **Taux de résolution des incidents de priorité 1 en 4 heures ouvrées** | incidents de priorité 1 du mois résolus en 4 heures ouvrées / incidents de priorité 1 du mois × 100 | même extraction, rapprochée des signalements des directions | mensuelle, au comité de pilotage | 100 %, chaque dépassement analysé (54 % en 2028 en réintégrant les exclusions) | client |
| **Part des incidents « en attente du client » validés par la chambre** | incidents classés « en attente du client » dans le mois et validés par le correspondant de la chambre / incidents classés « en attente du client » dans le mois × 100 | outil de suivi des incidents, champ de validation ajouté ; relevé du comité opérationnel | mensuelle, au comité opérationnel | 100 % dès le 2e semestre 2029 (aucune validation en 2028, 1 000 incidents exclus) | gouvernance |

Un indicateur complet est attendu ; les trois sont donnés ici. Le troisième rend fiables les deux autres : une exclusion n'est plus décidée par l'ESN seule.

*La clause d'audit et le plan de sortie* (0,5 pt)

- **Clause d'audit** : la chambre l'utilise **maintenant**, au 2e semestre 2029, avec le préavis d'un mois prévu, **avant** de décider du renouvellement. Auditeur choisi par la chambre ; objet : la fiabilité du reporting (règles de classement « en attente du client », exactitude des délais), le respect des engagements de disponibilité, l'exploitation des deux salles (sauvegardes et restaurations, comptes d'administration, documentation) ; suites : rapport présenté au comité de pilotage puis au comité stratégique, plan d'actions de l'ESN avec échéances, éléments versés au dossier de décision (F04 § 4).
- **Plan de sortie**, à préparer dès juin 2029 (dix-huit mois avant le 31 décembre 2030), que le contrat soit renouvelé ou non : (1) **inventaire complet** de ce que l'ESN héberge et exploite (applications, données, sauvegardes, comptes d'administration, documentation d'exploitation, postes) ; (2) **restitution des données** dans des formats exploitables et documentés, avec un **test de restitution** en 2030 ; (3) **transfert des comptes d'administration** et des connaissances d'exploitation au nouveau prestataire ou à la DSI ; (4) **calendrier** : décision avant la fin de 2029, transition en 2030, regroupement des deux hébergements, **maintien du service** par l'ESN sortante pendant la transition, sans interruption aux périodes sensibles (rentrée, inscriptions, grandes manifestations) ; (5) **assistance de l'ESN sortante** précisée par écrit, la clause actuelle renvoyant à des conditions « à définir d'un commun accord » ; (6) une **équipe de la chambre** chargée de la transition (projet P9). Sans plan de sortie, la chambre ne peut ni changer de prestataire ni négocier un renouvellement : elle est dépendante (F04 § 4 et § 6 ; F03 § 5.3).

**Réponses tolérées**
- Autres indicateurs complets : disponibilité mensuelle du portail et du logiciel de gestion de la formation mesurée par la chambre (cible 99,5 %) ; part des pénalités dues effectivement appliquées ; satisfaction des utilisateurs après la clôture d'un incident.
- Deux niveaux d'instances seulement (pilotage et opérationnel) si le comité stratégique est remplacé par le comité stratégique du numérique de la chambre, qui traite l'échéance.
- Mention de la norme ISO/IEC 20000-1 (management des services, édition 2018) comme exigence possible du futur contrat, en principe, sans démarche de certification à conduire.
- Lecture de la réversibilité par la souveraineté et la portabilité des données (F03 § 5.3), en principe.

**Erreurs fréquentes**
- *Taux de 97 % accepté sans lire les exclusions*, ou recalcul sans conclusion ni nuance (`JUR-T08`).
- *Gouvernance de la relation confondue avec le suivi technique des tickets*, ou externalisation présentée comme un transfert de responsabilité (F04 § 7 ; `JUR-A05`).
- *Engagements de niveau de service sans mesure par le client*, indicateurs repris des seuls rapports du prestataire, ou SLA et OLA confondus (ET-22).
- *Analyse juridique du contrat, procédure de choix d'un nouveau prestataire, choix d'un type de contrat ou analyse des coûts de l'infogérance* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance de la relation | trois niveaux de comités ; rôle du client | F04 § 5 ; F02 § 6 | notion de cours |
| Engagements de niveau de service et pénalités | engagements mesurables, mesure par le client | F04 § 3 ; ET-22 | notion de cours |
| Clauses d'audit et de réversibilité | objet, accès, suites ; plan de réversibilité testé | F04 § 4 ; F03 § 5.3 | notion de cours |
| ITIL 4 (PeopleCert) | gestion des services et des incidents, en principe | `itil_4` ; F02 § 5 | en vigueur [V] |
| ISO/IEC 20000-1:2018 | management des services, en principe (réponse tolérée) | `iso_20000_1_2018` ; F02 § 5 | en vigueur [S] |

---

### 1.5 – La recette du logiciel unique de gestion de la formation (1,5 point)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.f` « Mise en œuvre et contrôle du plan qualité ». Notion incluse : plan qualité et plan de tests (recette fonctionnelle et technique, critères d'acceptation), revue de projet. Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (projet, plan de tests de l'éditeur, anomalies ouvertes, scénarios non testés, participants et positions), 1.2 (projet P1) et 1.8 (plan qualité et plan de tests).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1.5-1 | Rôle du plan qualité (référence validée par le client : organisation, tests, recette, anomalies, critères d'acceptation) et du plan de tests (unitaires, intégration, recette fonctionnelle par les utilisateurs, recette technique), critères d'acceptation et revue de projet, appliqués au constat que le plan ne fixe aucun critère chiffré | 0,5 |
| 1.5-2 | Trois critères d'acceptation mesurables et trois tests manquants, appuyés sur l'annexe 1.6 | 0,5 |
| 1.5-3 | Position argumentée sur la bascule de juillet 2029 (risques pour la rentrée et la facturation, alternative possible grâce à la prolongation de la maintenance de C et D, décision formelle sur les critères), et conséquence sur la feuille de route | 0,5 |

**Réponse attendue**

*Plan qualité, plan de tests, critères d'acceptation et revue de projet* (0,5 pt)

Le **plan qualité** du projet, validé par le client et par le prestataire, fixe l'organisation et les responsabilités, la gestion des documents et des versions, les tests et la recette, le traitement des anomalies et les **critères d'acceptation** ; il sert à piloter le prestataire et à décider. Le **plan de tests** enchaîne les **tests unitaires** (chaque fonction isolée), les **tests d'intégration** (les fonctions et les liaisons entre applications), la **recette fonctionnelle**, conduite par les utilisateurs clés sur des scénarios métiers de bout en bout, et la **recette technique** (volumes, performances, reprise des données, exploitation) ; les anomalies sont classées par gravité, et la recette se conclut par un procès-verbal, avec ou sans réserves. Les **critères d'acceptation** sont les conditions mesurables, fixées à l'avance, qui permettent de prononcer la recette et de décider la mise en production. La **revue de projet** est le point de contrôle formel où l'on compare l'état du projet à ces critères et où l'on décide de la suite : poursuivre, corriger ou reporter (annexe 1.8 ; F05 § 6). Ici, le plan qualité ne fixe **aucun critère chiffré** et le plan de tests de l'éditeur s'arrête aux tests unitaires : rien ne permet de décider la bascule autrement qu'à la date.

*Trois critères d'acceptation et trois tests manquants* (0,5 pt)

Critères d'acceptation de la mise en production :
1. **Aucune anomalie bloquante** ouverte, **aucune anomalie majeure sur les contrats d'apprentissage ni sur la facturation**, et au plus cinq anomalies majeures dans les autres domaines, chacune avec un contournement écrit, un responsable et une date de correction (aujourd'hui : 6 bloquantes, dont 3 sur la facturation, 2 sur les contrats et 1 sur la reprise, et 30 majeures, dont 14 sur les contrats et la facturation).
2. **Les scénarios de bout en bout réussis** : de l'inscription au contrat d'apprentissage, au planning et à la facture transmise au progiciel commun, pour les apprentis, les étudiants et les stagiaires, dont la facturation aux financeurs et aux entreprises, sur les deux campus.
3. **La reprise des données contrôlée et la recette signée** : dossiers en cours des deux campus repris, rapprochements sans écart (nombre d'apprenants, de contrats et de factures en cours entre C, D et le nouveau logiciel), et procès-verbal de recette signé par les utilisateurs clés des deux campus.

Tests manquants :
1. **Un test de volume** : l'enregistrement de contrats en nombre comparable aux 1 400 de la rentrée (50 seulement en recette) et l'afflux des connexions de septembre.
2. **Un cycle complet de facturation**, aux financeurs et aux entreprises, jusqu'à la transmission au progiciel commun, avec ses tests d'intégration.
3. **Une reprise à blanc des historiques des deux campus**, y compris les données du logiciel D de Tréfanges, jamais extraites, suivie d'une recette par des utilisateurs clés de Tréfanges, absents jusqu'ici.

*Position sur la bascule de juillet 2029* (0,5 pt)

**En l'état, la bascule de juillet ne doit pas être décidée.** Six anomalies bloquantes portent précisément sur ce qui fait la rentrée et les ressources de la formation (contrats, facturation, reprise) ; les 30 majeures sont renvoyées « après la bascule » ; les scénarios critiques n'ont jamais été testés ; deux utilisateurs clés sur huit, soit un quart, tous d'Arvelonne, ont participé. Basculer « coûte que coûte » ferait courir le risque d'une rentrée sans contrats enregistrés et d'une facturation arrêtée, que redoute le DSI, sur une activité de 34 M€ de ressources. Les contrats de maintenance de C et D pouvant être prolongés jusqu'au 31 décembre 2029, une solution existe : **faire la rentrée sur les anciens logiciels**, mener en septembre et octobre la recette complète (volumes, facturation, reprise des deux campus) avec les utilisateurs clés libérés des examens, et **basculer en novembre au plus tard**, pour garder jusqu'au 31 décembre la possibilité d'un retour arrière sur C et D, à une date décidée lors d'une revue de projet formelle sur les trois critères. Si, lors d'une revue tenue début juillet, les critères étaient atteints, la bascule de juillet resterait possible, avec un plan de retour arrière. Le report décale la stabilisation du logiciel au début de 2030 ; le schéma directeur (question 1.1) en tient compte en différant d'autant le démarrage du référentiel des entreprises, ce que sa révision permet.

**Réponses tolérées**
- Bascule progressive (formation continue et école d'abord, CFA ensuite), si elle est argumentée par les risques et accompagnée de critères.
- Maintien de juillet **sous conditions** strictes, vérifiées lors d'une revue formelle (critères atteints, plan de retour arrière, assistance renforcée de l'éditeur pendant la rentrée), si la position est argumentée.
- Autres critères : délai de traitement d'un contrat ou d'une facture dans le nouveau logiciel ; formation des utilisateurs des deux campus terminée.
- Mention d'ISO 9001:2026, norme de management de la qualité, en principe, sans démarche à conduire.

**Erreurs fréquentes**
- *Critères d'acceptation vagues* (« logiciel satisfaisant », « peu d'anomalies ») au lieu de seuils mesurables (`JUR-T03`).
- *Bascule maintenue sans conditions* ou report décidé sans alternative pour la rentrée (`JUR-T08`).
- *Tests unitaires de l'éditeur pris pour une recette*, ou recette confiée au seul éditeur ; maîtrise d'ouvrage et maîtrise d'œuvre inversées (ET-32).
- *Chiffrage du projet, analyse d'écarts ou choix d'une méthode de projet* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Plan qualité, plan de tests, recette | contenu, critères d'acceptation, classement des anomalies, procès-verbal, mise en production, retour arrière | F05 § 6 | notion de cours |
| Acteurs du projet | maîtrise d'ouvrage, maîtrise d'œuvre, utilisateurs clés, revue de projet | F05 § 1 ; F02 § 6 ; ET-32 | notion de cours |
| ISO 9001:2026 | management de la qualité, en principe (réponse tolérée) | `iso_9001_2026` ; F05 § 6 | en vigueur [S] |

---

### 1.6 – Les connaissances des conseillers d'entreprise (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.a` « Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (constats, témoignages), 1.1 (objectifs d'« Entreprendre 2031 ») et 1.8 (gestion des connaissances).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1.6-1 | Composantes d'une stratégie de gestion des connaissances (diagnostic des savoirs critiques, objectifs, dispositif : processus et outils, gouvernance, pilotage, appropriation ; savoirs tacites et explicites ; outils, processus et culture ; distincte de la gestion des compétences) | 0,5 |
| 1.6-2 | Deux objectifs reliés à « Entreprendre 2031 » et aux constats, et gouvernance : rôles (commanditaire, animateur, référents valideurs, contributeurs, DSI) et règles de validation et de mise à jour | 0,5 |
| 1.6-3 | Un indicateur de pilotage complet (formule, source, fréquence, cible, axe), relié aux objectifs | 0,5 |
| 1.6-4 | Trois leviers d'appropriation appliqués aux conseillers | 0,5 |

**Réponse attendue**

*Les composantes d'une stratégie de gestion des connaissances* (0,5 pt)

La **gestion des connaissances** organise l'identification, la formalisation, le partage, la validation, la mise à jour et la réutilisation des connaissances d'une organisation, qu'elles soient **tacites** (savoir-faire dans la tête des personnes, comme celui des deux conseillers de l'export) ou **explicites** (fiches, procédures, modèles). Une stratégie comprend : un **diagnostic** des savoirs critiques, de leurs détenteurs et des risques de perte ; des **objectifs** reliés à la stratégie ; un **dispositif** qui combine **processus** (capitaliser, valider, réviser), **outils** (base de connaissances, espace d'échange, lien avec les applications métiers) et **culture** ; une **gouvernance** (rôles, règles) ; un **pilotage** par indicateurs ; des **leviers d'appropriation** (annexe 1.8 ; F06 § 1 et § 2). Elle ne se réduit pas à un outil documentaire : les 600 fiches dispersées dans deux dossiers partagés le montrent (ET-21) ; et elle est distincte de la gestion des compétences, qui n'est pas traitée ici.

*Les objectifs et la gouvernance* (0,5 pt)

- **Objectif 1 — Une même réponse, juste, sur tout le territoire** (objectif 1 d'« Entreprendre 2031 », guichet unique) : d'ici fin 2030, toute question fréquente des entreprises a une fiche commune aux deux sites, validée et datée, au lieu de quatre réponses différentes pour six conseillers et de deux fiches par sujet.
- **Objectif 2 — Préserver les savoirs critiques avant les départs** (objectifs 1 et 4, continuité et sécurité des services après la fusion) : formaliser avant 2030 les savoirs de l'export et des documents pour l'export, aujourd'hui dans deux têtes, dont l'une part en 2030, puis ceux des huit conseillers qui partent d'ici 2031, soit environ un sur cinq.

| Rôle | Titulaire | Responsabilités |
|---|---|---|
| Commanditaire | Mme Laurence BRAQUENEL, directrice de l'appui aux entreprises | fixe les objectifs, donne le temps, arbitre, suit l'indicateur au comité de direction |
| Animateur (gestionnaire des connaissances) | un conseiller expérimenté désigné, avec du temps réservé | tient la liste des thèmes critiques, anime la communauté des deux sites, relance les contributions et les révisions |
| Référents valideurs par domaine | un conseiller par domaine (création et transmission, international et export, transitions), dont les deux conseillers de l'export | valident chaque fiche, fusionnent les doublons des deux sites, la revoient chaque année ou à chaque changement de dispositif |
| Contributeurs | les 38 conseillers | rédigent une fiche après une question nouvelle, signalent une fiche périmée |
| DSI | M. Kévin ORDALIER | base de connaissances unique, accès depuis le logiciel de relation, archivage des anciens dossiers partagés ; plus tard, alimentation de l'assistant d'orientation par les seules fiches validées |

Règles : chaque fiche a un auteur, un référent valideur, une date de validation et une date de revue ; une seule fiche par sujet pour les deux sites ; une fiche non revue depuis un an est signalée, une fiche périmée est retirée ; les anciens dossiers partagés sont figés puis archivés.

*Un indicateur de pilotage* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des thèmes critiques couverts par une fiche commune validée et à jour** | thèmes critiques dotés d'une fiche commune aux deux sites, validée par un référent et revue depuis moins de douze mois / thèmes critiques recensés par la direction × 100 | liste des thèmes critiques tenue par l'animateur, rapprochée de la base de connaissances (dates de validation et de revue) | trimestrielle, au comité de direction de l'appui aux entreprises | 100 % des thèmes de l'export avant le départ en retraite de 2030 ; 100 % de tous les thèmes critiques fin 2031 | apprentissage |

*Trois leviers d'appropriation* (0,5 pt)

1. **Faire compter la capitalisation** : du temps réservé chaque mois aux référents et à l'animateur, et la contribution aux fiches intégrée aux objectifs des conseillers, aujourd'hui fondés sur le seul nombre d'entreprises accompagnées (« ne compte pas ») ; l'exemplarité de la directrice, qui fait de la fiche validée la référence de toute réponse.
2. **Intégrer la base au travail quotidien** : un seul point d'entrée, ouvert depuis le logiciel de relation ; une question entre collègues passe par un espace d'échange commun aux deux sites, et sa réponse devient une fiche : le conseiller de l'export répond une fois au lieu de « plusieurs fois par semaine ».
3. **Transmettre le tacite avant les départs** : des binômes entre les conseillers qui partent ou les experts de l'export et des conseillers des deux sites, avec des entretiens d'explicitation conclus par des fiches ; une rencontre mensuelle des conseillers des deux sites sur les cas nouveaux ; les nouveaux arrivants commencent par la base et par un binôme, et non plus seulement « sur le tas ».

**Réponses tolérées**
- Autres objectifs reliés au plan (accueillir plus vite les nouveaux conseillers, préparer une base fiable pour l'assistant d'orientation), s'ils sont fondés sur les constats.
- Autre indicateur complet : part des questions entre conseillers résolues par une fiche existante ; délai moyen de réponse à une question d'un conseiller de Tréfanges ; part des fiches revues depuis moins de douze mois.
- Lecture par le modèle SECI (Nonaka et Takeuchi, 1995) : socialisation par les binômes, externalisation par les entretiens d'explicitation, combinaison dans la base, internalisation par l'usage, sans développement du modèle.
- Autres leviers : reconnaissance des auteurs (fiches signées, valorisation en réunion), contenus utiles d'abord (les questions les plus fréquentes), si la gestion des compétences n'est pas traitée.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil documentaire* (« installer une base de fiches ») ou à la numérisation des 600 fiches (ET-21 ; limite du programme).
- *Gestion des compétences traitée* (recrutement, plan de formation, entretiens, remplacement des départs) : non demandée ; limite du programme (`JUR-T07`).
- *Assistant d'IA présenté comme la solution* qui remplace les conseillers ou se nourrit de fiches non validées (ET-19).
- *Stratégie sans lien avec les constats et les témoignages* (`JUR-T01` ; `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des connaissances | savoirs tacites et explicites ; dispositif, gouvernance, appropriation | F06 § 1 et § 2 ; ET-21 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi, 1995) | réponse tolérée, en principe | `nonaka_takeuchi_seci` ; F06 § 1 | modèle théorique, publié [S] |
