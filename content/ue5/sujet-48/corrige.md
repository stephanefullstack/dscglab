# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 48

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Orienter, piloter et organiser le système d'information de la chambre | 13 | 1.1 à 1.6 | `exercices/ex142_schema_directeur_fusion_tableau_bord_elus_architecture_cible_infogerance_recette_connaissances_conseillers` |
| 2 – Modéliser, traiter et valoriser les données et analyser les coûts du SI | 13 | 2.1 à 2.4 | `exercices/ex143_mcd_accompagnement_entreprises_chaine_resultats_apprentis_patrimoine_donnees_couts_activites` |
| 3 – Évaluer, sécuriser et rendre durable le système d'information | 14 | 3.1 à 3.5 | `exercices/ex144_documents_export_cryptoactifs_detection_ia_politique_securite_donnees_durabilite_pme` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ORIENTER, PILOTER ET ORGANISER LE SYSTÈME D'INFORMATION DE LA CHAMBRE (13 points)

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

---

## DOSSIER 2 – MODÉLISER, TRAITER ET VALORISER LES DONNÉES ET ANALYSER LES COÛTS DU SI (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des données de l'accompagnement des entreprises | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 4 |
| 2.2 Les indicateurs de résultats du CFA et de l'école | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | 4,5 |
| 2.3 Les fichiers de la chambre, un patrimoine à protéger | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques | 2,5 |
| 2.4 Les coûts du système d'information par activité | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2 |
| **Dossier 2 – Modéliser, traiter et valoriser les données et analyser les coûts du SI** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et modèle logique, règles de passage, chaîne de traitement des données, dimensions de la qualité des données, valeur d'usage, valeur d'échange et risques des actifs numériques, leviers d'une analyse fine des coûts du SI, indicateur à cinq champs) environ 3 points (les items 2.1-1, 2.2-1, 2.3-1 et 2.4-1, la moitié de l'item 2.1-4, et le quart des items 2.2-6 et 2.4-4) ; analyse des annexes et recommandations environ 10 points, soit environ 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, arrondies à 59 minutes.

---

### 2.1 – Le modèle des données de l'accompagnement des entreprises (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle relationnel faits à la main à partir de sept règles de gestion écrites (quatre entités, trois associations hiérarchiques dont une à cardinalité minimale nulle, deux associations plusieurs à plusieurs porteuses de données). Limites : aucune requête ; modèle physique seulement nommé ; aucune normalisation au-delà de la troisième forme normale ; aucune association ternaire ; ni secteur, ni domaine, ni site en entités ; le choix du futur logiciel unique de relation et son architecture ne sont pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (logiciels A et B qui enregistrent l'accompagnement différemment ; règles de gestion RG1 à RG7 ; consignes : secteurs, domaines et sites en attributs, participants non identifiés, nombres et durées non conservés) ; annexe 1.1 (38 conseillers répartis entre Arvelonne et Tréfanges, 9 500 entreprises accompagnées, logiciels A et B, objectif 1 d'« Entreprendre 2031 » : un guichet unique sur tout le territoire).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Modèle conceptuel et modèle logique distingués : le premier représente les objets de gestion, leurs propriétés et leurs liens avec des cardinalités, indépendamment de toute technique ; le second les traduit en tables reliées par des clés ; intérêt du modèle conceptuel pour faire valider les règles par les conseillers des deux sites avant le choix du logiciel | 0,5 |
| 2 | Quatre entités avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; secteur, domaine et site en attributs ; aucun attribut calculé ; participants non modélisés en entité | 1 |
| 3 | Cinq associations et leurs cardinalités lues dans les deux sens : être responsable (Dispositif 1,1 – Conseiller 0,n), être référent (Entreprise 0,1 – Conseiller 0,n), relever (Atelier 1,1 – Dispositif 0,n) ; suivre (Entreprise 0,n – Dispositif 0,n) porteuse de la date d'entrée, de l'étape et du résultat ; s'inscrire (Entreprise 0,n – Atelier 0,n) porteuse du nombre de participants (0,5 pour les trois associations hiérarchiques, 0,5 pour les deux associations porteuses) | 1 |
| 4 | Règles de passage explicitées et appliquées ; modèle relationnel de six tables : clés primaires, clés étrangères (#), dont la clé facultative du référent dans Entreprise et la clé obligatoire du responsable dans Dispositif ; tables Accompagnement et Inscription à clé composée portant les attributs de leur association | 1,5 |

**Réponse attendue**

**Modèle conceptuel et modèle logique** (0,5 pt) (F07 § 1). Le **modèle conceptuel des données** (MCD) représente les objets de gestion (entités), leurs propriétés (attributs, dont un identifiant) et leurs liens (associations), avec des **cardinalités** qui traduisent les règles de gestion, sans rien dire de la technique ni du logiciel. Le **modèle logique** (relationnel) traduit ce modèle en **tables** reliées par des **clés primaires** et des **clés étrangères**, selon des règles de passage, sans dépendre d'un système de gestion de bases de données ; le modèle physique (types, index) viendrait ensuite. Le modèle conceptuel est le bon niveau pour l'objectif de Mme BRAQUENEL : faire valider par les conseillers d'Arvelonne et de Tréfanges une seule façon d'enregistrer l'accompagnement, avant tout choix du logiciel unique, alors que le logiciel A raisonne par dossier et le logiciel B par contact.

**Les entités** (1 pt) (F07 § 2). Les identifiants sont soulignés :
- **Entreprise** (<u>siren</u>, raison_sociale, secteur, effectif) (RG1) ;
- **Conseiller** (<u>matricule</u>, nom_conseiller, site) (RG2) ;
- **Dispositif** (<u>code_dispositif</u>, intitule, domaine) (RG3) ;
- **Atelier** (<u>num_atelier</u>, date_atelier, theme, lieu) (RG6).

Le secteur, le domaine et le site sont des attributs, puisqu'ils ne portent pas de propriétés propres (consigne de l'annexe 2.1). Les participants ne sont pas une entité : ils ne sont pas identifiés, seul leur nombre est enregistré. Le nombre d'entreprises suivies par un conseiller, le nombre total de participants d'un atelier et la durée d'un accompagnement ne sont pas stockés : ils se déduisent des données enregistrées.

**Les associations et leurs cardinalités** (1 pt) (F07 § 2 et 3) :

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| être responsable | Dispositif **1,1** — Conseiller **0,n** | un dispositif a un seul conseiller responsable ; un conseiller est responsable de plusieurs dispositifs ou d'aucun (RG3) |
| être référent | Entreprise **0,1** — Conseiller **0,n** | une entreprise accompagnée a un seul référent, une entreprise jamais accompagnée n'en a pas ; un conseiller est le référent de plusieurs entreprises ou d'aucune (RG5) |
| relever | Atelier **1,1** — Dispositif **0,n** | un atelier relève d'un seul dispositif ; un dispositif peut ne proposer aucun atelier (RG6) |
| suivre (date_entree, etape, resultat) | Entreprise **0,n** — Dispositif **0,n** | une entreprise suit zéro, un ou plusieurs dispositifs ; un dispositif est suivi par plusieurs entreprises, ou par aucune s'il vient d'être ouvert (RG1, RG4) |
| s'inscrire (nb_participants) | Entreprise **0,n** — Atelier **0,n** | une entreprise s'inscrit à zéro, un ou plusieurs ateliers ; un atelier peut n'avoir reçu aucune inscription (RG7) |

Trois choix font la qualité du modèle :
- **la date d'entrée, l'étape et le résultat sont portés par l'association suivre** : ils n'existent que pour un couple (entreprise, dispositif). Placés dans l'entreprise, ils seraient écrasés au deuxième dispositif ; placés dans le dispositif, ils seraient les mêmes pour toutes les entreprises ;
- **le nombre de participants est porté par l'association s'inscrire** : il dépend à la fois de l'entreprise et de l'atelier ;
- **le conseiller référent et le conseiller responsable sont deux associations distinctes** vers la même entité Conseiller : le premier est l'interlocuteur de l'entreprise quel que soit le dispositif (RG5), le second répond du dispositif (RG3). Rattacher l'accompagnement à l'entreprise et à son référent, et non au contact du dirigeant comme dans le logiciel B, évite qu'un changement de dirigeant fasse perdre l'historique.

**Le modèle relationnel** (1,5 pt) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table ; son identifiant devient la clé primaire et ses attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (contrainte d'intégrité fonctionnelle), l'identifiant de l'entité de l'autre côté migre comme **clé étrangère** dans la table de l'entité du côté 1 : #matricule dans Dispositif (obligatoire, cardinalité 1,1), #code_dispositif dans Atelier (obligatoire), #matricule dans Entreprise (**facultative**, cardinalité 0,1 : elle reste vide pour une entreprise jamais accompagnée) ;
3. pour une association dont les deux pattes ont une cardinalité maximale n, une **table** est créée ; sa clé primaire est composée des identifiants des deux entités, qui sont aussi des clés étrangères, et elle porte les attributs de l'association : tables Accompagnement et Inscription.

- Conseiller (<u>matricule</u>, nom_conseiller, site)
- Entreprise (<u>siren</u>, raison_sociale, secteur, effectif, #matricule)
- Dispositif (<u>code_dispositif</u>, intitule, domaine, #matricule)
- Atelier (<u>num_atelier</u>, date_atelier, theme, lieu, #code_dispositif)
- Accompagnement (<u>#siren, #code_dispositif</u>, date_entree, etape, resultat)
- Inscription (<u>#siren, #num_atelier</u>, nb_participants)

Dans Entreprise, #matricule désigne le conseiller référent ; dans Dispositif, le conseiller responsable : la même clé étrangère vers Conseiller porte deux sens différents, que le dictionnaire de données doit préciser. La clé composée de la table Accompagnement interdit d'enregistrer deux fois le même dispositif pour une entreprise (RG4), celle de la table Inscription deux inscriptions d'une entreprise au même atelier (RG7) ; le résultat reste vide tant que l'accompagnement n'est pas clos. Le modèle physique (types des colonnes, index sur les clés étrangères) se déduirait du modèle relationnel ; il n'est pas demandé.

Le modèle ne garantit pas à lui seul certaines règles, qui se contrôlent à l'enregistrement (valorisé dans l'item 4 s'il est signalé, sans être exigé) : l'étape prend l'une des quatre valeurs prévues ; un résultat n'est saisi qu'à l'étape « clôture » ; seule une entreprise accompagnée a un référent ; l'historique des référents n'est pas conservé (RG5), ce qui empêche de savoir qui suivait une entreprise à une date passée.

**Réponses tolérées**
- Entité « Accompagnement » identifiée par un numéro propre, reliée à l'entreprise (1,1 – 0,n) et au dispositif (1,1 – 0,n), si ses attributs sont la date d'entrée, l'étape et le résultat et si le candidat signale la contrainte d'unicité du couple (entreprise, dispositif) de RG4 ; le modèle compte alors cinq entités (pénalité légère si la contrainte est omise).
- Être référent noté 1,1 du côté de l'entreprise, si le candidat pose l'hypothèse que le fichier ne contient que des entreprises accompagnées ; contraire à RG1 et RG5 (pénalité légère).
- Associations nommées autrement (« avoir pour référent », « animer », « participer »), si les cardinalités et les attributs sont justes.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle relationnel confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle relationnel non dérivé du modèle conceptuel.
- *Date d'entrée, étape ou résultat placés dans l'entreprise ou dans le dispositif* — ils dépendent du couple (RG4).
- *Nombre de participants placé dans l'atelier* — c'est alors un total à calculer, contraire à la consigne ; il dépend du couple entreprise – atelier (RG7).
- *Responsable et référent confondus en une seule association* — RG3 et RG5 décrivent deux rôles différents.
- *Secteur, domaine ou site modélisés en entités ; participants identifiés* — contraire à la consigne de l'annexe 2.1.
- *Association ternaire entre l'entreprise, le dispositif et le conseiller* — RG4 et RG5 décrivent deux associations binaires ; le référent ne dépend pas du dispositif.
- *Tables Accompagnement ou Inscription oubliées* — une association plusieurs à plusieurs ne se traduit pas par une clé étrangère.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle relationnel | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Association porteuse de données ; attributs calculés non stockés | méthode | F07 § 2 et 4 | notion de cours |

---

### 2.2 – Les indicateurs de résultats du CFA et de l'école (4,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », chaîne appliquée à deux indicateurs de résultats d'un CFA et d'une école, nettoyage décrit et non exécuté (doublons, valeurs manquantes, valeurs aberrantes, définitions divergentes), définitions communes écrites, restitution à trois publics, indicateur de qualité des données. Limites : aucun calcul statistique, aucune requête, aucun produit du marché ; aucune règle de l'apprentissage ni obligation de publication à analyser ; ni reprise des historiques dans le logiciel unique de gestion de la formation, ni recette (dossier 1).

**Annexes mobilisées** : annexe 2.2 (demande du bureau : deux indicateurs annuels pour le bureau, le portail et les entreprises d'accueil ; portail qui affiche les chiffres du seul campus d'Arvelonne ; sources : logiciels C et D, enquête en ligne à six mois, fichiers des campus et de l'école ; 400 et 300 apprentis en dernière année, 40 et 20 résultats non saisis, 324 et 240 admis, deux règles de calcul, 90 % et 80 % ; 160 et 180 réponses, soit 40 % et 60 %, deux définitions de l'insertion, 90 % et 70 % ; 30 apprentis dans les deux logiciels, 700 pour 670 personnes ; 25 dates de sortie aberrantes ; école : 95 % calculés sur 150 diplômés sur 350) ; annexe 2.5 (ISO/IEC 25012, DAMA-DMBOK, RGPD) ; annexe 1.1 (CFA de 1 400 apprentis, école de 1 100 étudiants, deux campus, logiciels C et D, objectif 2 d'« Entreprendre 2031 » : former aux métiers que recherchent les entreprises locales).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de traitement présentée comme une démarche : cinq étapes (collecte, nettoyage, structuration, analyse, restitution), règles écrites et responsables à chaque étape | 0,5 |
| 2 | Collecte appliquée au cas : logiciels C et D, relevés des résultats, enquête à six mois, fichier des diplômés de l'école ; même date d'extraction, mêmes règles, données nécessaires seulement | 0,5 |
| 3 | Nettoyage : quatre défauts de l'annexe 2.2, chacun avec son effet sur les taux et son traitement (0,5 par défaut) | 2 |
| 4 | Définitions communes écrites (population, réussite, insertion, date de la situation) et structuration (identifiant unique de l'apprenant, référentiel commun des formations, questionnaire commun, base commune historisée, propriétaire de l'indicateur) | 0,5 |
| 5 | Analyse (par campus, par formation, dans le temps, avec le taux de réponse) et restitution adaptée au bureau, au portail et aux entreprises d'accueil | 0,5 |
| 6 | Un indicateur de qualité des données, avec sa formule, sa source, sa fréquence, sa cible et son axe, relié à un défaut de l'annexe | 0,5 |

**Réponse attendue**

**La chaîne de traitement** (0,5 pt) (F08 § 1). La **chaîne de traitement des données** est la démarche qui transforme des données dispersées en une information fiable pour décider : **collecte** des données sources, **nettoyage** (doublons, valeurs manquantes, valeurs aberrantes, formats et définitions incohérents), **structuration** (rapprochement sous des identifiants communs et chargement dans une base organisée pour l'analyse), **analyse**, **restitution** aux décideurs. Ce n'est pas un outil : chaque étape a des règles écrites et un responsable. Ici, M. PELTRIAUX est le **propriétaire** des deux indicateurs (il en fixe la définition), les services de la formation des deux campus et le service des relations avec les entreprises de l'école en sont les **intendants** (saisie, contrôles, corrections), la DSI organise les extractions et la base commune (DAMA-DMBOK, annexe 2.5).

**La collecte** (0,5 pt). Extraire, à la même date et selon les mêmes règles, dans les **logiciels C et D** les apprentis inscrits en dernière année (identité, formation, campus, dates d'entrée et de sortie, résultat) ; reprendre les **relevés de résultats** reçus pour compléter les résultats manquants ; recueillir les réponses à une **enquête à six mois commune** aux deux campus et à l'école ; reprendre le **fichier des diplômés de l'école** pour l'ensemble des 350 diplômés, et non pour les seuls 150 qui ont mis leur profil à jour. Seules les données utiles aux deux indicateurs sont reprises, conformément au principe de minimisation du RGPD (annexe 2.5, en principe) ; les apprentis et les anciens élèves sont informés de l'usage de l'enquête.

**Le nettoyage : quatre défauts** (2 pts) (F08 § 1 ; F07 § 8.3 ; ISO/IEC 25012, annexe 2.5) :

| Défaut (annexe 2.2) | Dimension de qualité | Effet sur les taux | Traitement |
|---|---|---|---|
| **Apprentis comptés deux fois** : 30 apprentis dans les logiciels C et D, 700 inscrits additionnés pour 670 personnes | unicité | le total de la chambre est gonflé ; un même apprenti peut être « admis » sur un campus et sans résultat sur l'autre, et recevoir deux questionnaires | rapprocher les fiches (nom, prénom, date de naissance, formation), les **fusionner** sous un identifiant unique de l'apprenant et rattacher chacun au campus de sa dernière année ; corriger à la source, avec le logiciel unique de gestion de la formation en cours de mise en place |
| **Résultats non saisis** : 40 à Arvelonne, 20 à Tréfanges | complétude | deux biais opposés : Arvelonne retire les résultats manquants du calcul, ce qui **gonfle** son taux (90 % des résultats saisis, mais 81 % des inscrits, et 91 % au plus si tous les manquants étaient admis) ; Tréfanges les compte comme des échecs, ce qui **minore** le sien (80 %) | compléter les résultats à partir des relevés avant tout calcul, avec une date limite de saisie et un contrôle de complétude ; sortir de la population, en les signalant, les apprentis réorientés en cours d'année ; ne publier un taux qu'avec tous les résultats connus |
| **Dates de sortie aberrantes** : 25 dates dans le logiciel D antérieures à l'entrée ou au 1er janvier 1900, d'autres vides | exactitude, complétude | l'enquête part trop tôt, trop tard ou jamais : la situation n'est plus mesurée « à six mois », et des sortants échappent à l'enquête | contrôles de vraisemblance (sortie après l'entrée, pendant l'année de la session), correction à partir des dossiers de l'apprenti, date de sortie obligatoire ; mise à l'écart tracée des fiches non corrigées dans un journal des rejets |
| **Deux définitions de l'« insertion »** : emploi de toute durée ou poursuite d'études à Arvelonne, emploi d'au moins six mois à Tréfanges ; deux questionnaires | cohérence | 90 % et 70 % ne mesurent pas la même chose : l'écart ne dit rien de la qualité des deux campus ; une mission de quelques jours compte comme une insertion à Arvelonne | une **définition commune écrite** et un **questionnaire commun** ; publier séparément la part en emploi et la part en poursuite d'études |
| *Faible taux de réponse et population partielle* (40 % des anciens apprentis d'Arvelonne ; 150 diplômés sur 350 pour l'école) | représentativité | les répondants, et plus encore les diplômés qui mettent leur profil à jour, sont souvent ceux qui ont trouvé un emploi : le taux est **flatteur** (95 % pour l'école) | relances, enquête commune à toute la promotion, publication du taux de réponse avec chaque taux d'insertion |

**Définitions communes et structuration** (0,5 pt) :
- **définitions écrites** dans une fiche de chaque indicateur, validée par M. PELTRIAUX et connue des deux campus et de l'école : population (apprentis et étudiants inscrits en dernière année d'une formation menant à un examen, chaque personne comptée une seule fois, réorientés suivis à part) ; **taux de réussite** = admis / inscrits en dernière année, une fois tous les résultats saisis ; **taux d'insertion à six mois** = sortants en emploi ou en poursuite d'études à la date de l'enquête, six mois après une date de sortie fiable / sortants ayant répondu, avec le taux de réponse et la répartition entre emploi et poursuite d'études ;
- **structuration** : identifiant unique de l'apprenant (table de correspondance entre les logiciels C et D tant qu'ils coexistent), **référentiel commun des formations** pour que le même diplôme porte le même code dans les deux campus, **base commune des résultats** alimentée par les extractions et l'enquête, historisée chaque année pour suivre les évolutions, documentée dans un dictionnaire de données.

**Analyse et restitution aux trois publics** (0,5 pt) (F08 § 2 et 3). L'**analyse descriptive** présente les deux taux par campus, par formation et sur plusieurs années ; l'analyse exploratoire repère les formations dont l'insertion est faible ou qui débouchent rarement sur les entreprises du territoire. Les effectifs par formation sont petits : un écart de quelques points d'une année à l'autre ne suffit pas à conclure ; comparer deux campus suppose des formations comparables.

| Public | Ce qui lui est restitué | Forme |
|---|---|---|
| **Bureau de la chambre** | les deux taux de la chambre et de chaque campus et de l'école, leur évolution sur trois ans, le taux de réponse, les formations en difficulté et l'action décidée, rapportés à l'objectif 2 d'« Entreprendre 2031 » | tableau annuel d'une page, commenté, présenté par le directeur de la formation |
| **Portail (futurs apprentis et étudiants)** | pour chaque formation, les deux taux de la dernière promotion, la définition en clair, l'année, le nombre de répondants ; les mêmes chiffres pour les deux campus, et non les meilleurs | page publique simple et accessible, mise à jour une fois par an |
| **Entreprises qui accueillent des apprentis** | par métier et par formation, la réussite et l'insertion, la part des anciens apprentis restés dans leur entreprise d'accueil ou dans une entreprise du territoire (question à ajouter au questionnaire commun) | note annuelle remise par les conseillers et les chargés de relations avec les entreprises |

**Un indicateur de qualité des données** (0,5 pt) parmi (F07 § 8.3 ; F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de complétude des résultats aux examens | apprentis et étudiants inscrits en dernière année dont le résultat est saisi / apprentis et étudiants inscrits en dernière année, chaque personne comptée une seule fois | logiciels de gestion de la formation des deux campus (puis logiciel unique), rapprochés des relevés de résultats | mensuelle de juillet à octobre, puis annuelle à la clôture de la campagne le 31 octobre | 100 % au 31 octobre 2029 (90 % à Arvelonne, soit 360 sur 400, et environ 93 % à Tréfanges, soit 280 sur 300, pour 2028) | processus |
| Taux de réponse à l'enquête d'insertion à six mois | anciens apprentis et diplômés ayant répondu au questionnaire commun / sortants à interroger, par campus et par formation | outil d'enquête commun et liste des sortants issue des logiciels de gestion de la formation | annuelle, avec un point à la clôture de chaque vague | au moins 60 % partout pour les sortants de 2029 (40 % à Arvelonne et 60 % à Tréfanges en 2028 ; moins de la moitié des diplômés de l'école suivis) | processus |

**Réponses tolérées**
- Étapes nommées autrement (extraction, transformation et chargement ; entrepôt ou magasin de données de la formation), si les cinq fonctions de la chaîne y figurent.
- Taux de réussite rapporté aux candidats présentés à l'examen plutôt qu'aux inscrits, ou taux d'insertion limité à l'emploi, si la définition est écrite, commune et appliquée à tous.
- Faible taux de réponse ou population partielle de l'école retenu comme l'un des quatre défauts, s'il est relié à son effet et traité.
- Autre indicateur de qualité complet et relié au cas (taux d'apprentis en double, part des dates de sortie invalides : cible 0 %).

**Erreurs fréquentes**
- *Chaîne de traitement réduite à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'un outil de tableaux de bord ».
- *Comparer les campus sur les taux affichés* — 90 % contre 80 % et 90 % contre 70 % viennent surtout des règles de calcul ; lire l'écart comme une différence de qualité de la formation confond la mesure et la réalité (`ET-26`).
- *Défauts cités sans effet sur les taux ni traitement* (`JUR-T01`, `JUR-T03`).
- *Doublons supprimés au lieu d'être fusionnés* — on perd une partie du parcours de l'apprenti.
- *Calculer le taux sur les seuls résultats saisis ou les seuls répondants sans le dire* — c'est l'erreur qui produit les chiffres flatteurs du portail.
- *Une seule restitution pour les trois publics* — le bureau pilote, le portail informe, les entreprises recrutent.
- *Calcul statistique, requête ou analyse des règles de l'apprentissage* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | étapes, règles, responsables | F08 § 1 | notion de cours |
| ISO/IEC 25012 (2008), modèle de qualité des données | exactitude, complétude, cohérence ; indicateurs de qualité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | qualité des données, propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | minimisation des données des apprentis et des anciens élèves, en principe | `rgpd` ; annexe 2.5 | en vigueur |
| Analyse descriptive et exploratoire ; indicateur à cinq champs | restitution aux trois publics | F08 § 2 et 3 ; F09 § 4 | notion de cours |

---

### 2.3 – Les fichiers de la chambre, un patrimoine à protéger (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », données comme actif immatériel, valeur d'usage et valeur d'échange, risques de perte, de fuite et d'obsolescence, réponse à une offre d'achat d'un fichier, mesures de protection générales. Limites : aucune analyse juridique, aucune base légale à qualifier, aucune qualification des parties, aucune évaluation financière des fichiers, aucune règle comptable ; ni stratégie de gestion des connaissances des conseillers (dossier 1), ni politique de sécurité ni dispositif de détection des fuites (dossier 3).

**Annexes mobilisées** : annexe 2.3 (base des entreprises : 28 000 et 20 000 fiches, 6 000 en double, 60 000 contacts, historique depuis 2012, 30 % de contacts périmés en mars 2029 ; fichier du parc : 5 000 exposants, 200 000 visiteurs identifiés dont 80 000 ont accepté les informations du parc ; réseau de 9 000 anciens élèves depuis 1995, une seule sauvegarde au même endroit, jamais relue, export ouvert à cinq personnes ; conseiller parti avec 500 contacts jamais saisis ; offre d'un organisateur de salons concurrents ; avis de M. MARSANGIER et de Mme VALMESSAC) ; annexe 2.5 (RGPD, monétisation, DAMA-DMBOK) ; annexe 1.1 (« Entreprendre 2031 », parc des expositions de 120 manifestations et 12 M€ de ressources).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Notions présentées : donnée comme actif immatériel ; valeur d'usage (ce que la donnée permet à la chambre de faire) ; valeur d'échange (ce qu'un tiers en donnerait), limitée pour les données personnelles ; risques des actifs numériques (perte, fuite, obsolescence) ; valeur qui dépend de la qualité et qui se périme | 0,5 |
| 2 | Valeur et risques appréciés pour les trois fichiers à partir des faits de l'annexe 2.3 (1 pour les trois, 0,5 pour deux) | 1 |
| 3 | Réponse à l'organisateur de salons : refus de céder le fichier, justifié par la nature des données (repères de l'annexe 2.5, en principe) et par l'intérêt du parc (concurrence avec deux manifestations accueillies) ; valorisation indirecte possible sans transmettre le fichier | 0,5 |
| 4 | Trois mesures de protection appliquées au cas (inventaire et responsables, qualité et mise à jour ; maîtrise des accès, des exports et des contacts des conseillers ; sauvegardes hors du site et restaurations testées) | 0,5 |

**Réponse attendue**

**Valeur et risque des actifs numériques** (0,5 pt) (F07 § 8.6). Les données sont un **actif immatériel** : sans forme physique, accumulées dans le temps, elles procurent un avantage durable et forment un **patrimoine** qui s'inventorie, se confie à des responsables, s'entretient et se protège. Leur **valeur d'usage** est ce qu'elles permettent à la chambre de faire (accompagner, vendre ses services, piloter) ; leur **valeur d'échange** est ce qu'un tiers serait prêt à donner pour les obtenir. Pour des données personnelles, la valeur d'échange est limitée : elles ne sont pas une marchandise et ne s'emploient que pour des finalités déterminées (annexe 2.5). Cette valeur est **contextuelle et périssable** : elle dépend de la qualité et de l'actualité des données. Les **risques** propres à ces actifs sont la **perte** (destruction, absence de sauvegarde, départ d'une personne), la **fuite** (copie, export, cession non maîtrisée) et l'**obsolescence** (données périmées qui ne servent plus et trompent). L'approche reste de gestion : aucune évaluation financière ni règle comptable.

**Valeur et risques des trois fichiers** (1 pt) :

| Fichier | Valeur d'usage | Valeur d'échange, rareté | Risques (annexe 2.3) |
|---|---|---|---|
| **Base des entreprises** (42 000 entreprises, 60 000 contacts, historique depuis 2012) | la plus forte : c'est la matière du guichet unique d'« Entreprendre 2031 » (connaître l'entreprise et ce qu'elle a déjà fait, quel que soit le site), des invitations aux ateliers et des études présentées aux élus | rare : nul autre n'a l'historique des accompagnements ; elle intéresse des cabinets de conseil, comme le montre le départ du conseiller ; mais elle porte des données personnelles de dirigeants et sert une mission de la chambre : elle ne se vend pas | **obsolescence** : environ 30 % des contacts, soit près de 18 000, sont périmés ; **perte** : 500 contacts jamais saisis et des notes arrêtées en 2026 ; **fuite** : ces contacts sont partis avec le conseiller vers un cabinet concurrent ; 6 000 entreprises en double, avec des informations divergentes |
| **Fichier des exposants et des visiteurs** (5 000 exposants, 200 000 visiteurs) | commercialiser le parc auprès des organisateurs (fréquentation, profils des visiteurs), relancer les exposants, annoncer les manifestations aux 80 000 visiteurs qui l'ont accepté | apparente : un organisateur propose de l'acheter ; mais les données ont été collectées pour la billetterie, et 120 000 visiteurs n'ont même pas accepté les informations du parc ; cédé, il servirait un concurrent des manifestations accueillies | **fuite** par cession ou export ; perte de confiance des visiteurs et des organisateurs clients du parc ; **obsolescence** des courriels ; perte de l'avantage que le fichier donne au parc |
| **Réseau des anciens élèves** (9 000 diplômés depuis 1995) | trouver intervenants, parrains et entreprises d'accueil, suivre l'insertion des diplômés (question 2.2), faire vivre la réputation de l'école | faible en échange, mais **irremplaçable** : trente ans de liens qu'aucun tiers ne peut reconstituer ni fournir | **perte** : une seule sauvegarde, rangée à côté du serveur et jamais relue : un sinistre ou une panne détruirait l'original et la copie ; **fuite** : cinq personnes peuvent tout exporter ; **obsolescence** : profils rarement mis à jour (150 diplômés de 2028 sur 350) |

**La réponse à l'organisateur de salons** (0,5 pt). La chambre **refuse de céder le fichier des visiteurs** :
- **les données personnelles ne sont pas une marchandise** : les visiteurs les ont confiées pour acheter un billet et, pour 80 000 d'entre eux seulement, pour recevoir les informations du parc. Les remettre à un organisateur pour qu'il annonce ses propres salons servirait une autre finalité, que les visiteurs n'ont pas choisie (RGPD, en principe, annexe 2.5). L'autorité de contrôle rappelle en outre qu'on ne renonce pas à ses droits sur ses données : la chambre ne peut pas en disposer comme d'un bien qui lui appartiendrait (sans analyse juridique) ;
- **la vente desservirait le parc** : l'acheteur organise des salons concurrents de deux manifestations accueillies à Arvelonne ; les organisateurs clients du parc, qui font ses ressources, verraient leur public démarché par un concurrent, et les visiteurs perdraient confiance ;
- **une valorisation indirecte reste possible** sans transmettre le fichier : chiffres de fréquentation agrégés dans l'offre du parc aux organisateurs, annonce par la chambre elle-même des manifestations accueillies aux visiteurs qui l'ont accepté. La décision revient à la direction générale, avec l'avis de la personne chargée de la protection des données, et non au directeur du parc seul.

**Trois mesures de protection du patrimoine** (0,5 pt) (F07 § 8.1 et 8.6 ; DAMA-DMBOK, annexe 2.5) :
1. **Inventorier, classer et confier chaque fichier à un propriétaire** (la directrice de l'appui aux entreprises pour la base des entreprises, le directeur du parc pour le fichier des visiteurs, l'école pour le réseau des anciens élèves) et à un intendant chargé de sa **qualité** : traitement des retours de la lettre d'information, mise à jour ou suppression des contacts périmés, fusion des 6 000 entreprises en double, durées de conservation (contre l'obsolescence).
2. **Garder les contacts et les échanges dans les outils de la chambre et maîtriser les accès** : tout contact professionnel est saisi dans le logiciel de relation, sur un téléphone professionnel ; droits limités à la fonction ; exports massifs soumis à autorisation et tracés ; accès retirés et contacts restitués au départ d'une personne (contre la perte et la fuite).
3. **Sauvegarder hors du site et tester la restauration** : plusieurs copies régulières, dont une hors du bureau et du campus, et une restauration relue au moins une fois par an, en commençant par le réseau des anciens élèves (contre la perte).

**Réponses tolérées**
- « Capital informationnel » ou « actif informationnel » à la place de patrimoine immatériel, s'il est défini.
- Valeur appréciée selon d'autres critères (valeur stratégique, coût de reconstitution, rareté), s'ils sont appliqués aux trois fichiers.
- Réponse à l'organisateur qui propose seulement des statistiques anonymes et agrégées de fréquentation, si le refus de céder le fichier est clair et justifié.
- Comité ou responsable des données de la chambre proposé comme mesure, s'il est relié à l'inventaire et aux propriétaires.

**Erreurs fréquentes**
- *Évaluation financière des fichiers ou inscription au bilan* — hors programme de l'UE 5.
- *Fichier des visiteurs présenté comme une propriété de la chambre, libre de vente* (F07 § 10) — ce sont des données personnelles, protégées par le RGPD.
- *Affirmer qu'aucun fichier de données personnelles ne peut jamais être transmis* — ce n'est pas la question posée ; le refus repose ici sur la finalité, la confiance des visiteurs et l'intérêt du parc.
- *Accepter la vente parce que « le fichier dort »* — c'est ignorer la valeur d'usage pour le parc et la concurrence de l'acheteur.
- *Analyse juridique de la cession ou du départ du conseiller* — non demandée.
- *Mesures réduites à des outils techniques de sécurité* (F07 § 8.6) — la protection d'un patrimoine commence par l'inventaire, les responsables, la qualité et les règles d'accès.
- *Valeur affirmée sans application aux trois fichiers* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Donnée comme actif, valeur d'usage et valeur d'échange, risques | patrimoine immatériel, inventaire, propriétaire | F07 § 8.6 | notion de cours |
| Autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? » (17/11/2025) | on ne renonce pas à ses droits sur ses données personnelles ; une personne ne peut pas en céder la propriété | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.5 | publié |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités déterminées, exactitude, conservation limitée et sécurité, en principe | `rgpd` ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | gouvernance des données, propriétaire et intendant, qualité | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |

---

### 2.4 – Les coûts du système d'information par activité (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord », lecture d'une répartition des dépenses du SI par nature et par activité, dépenses rapportées à une unité d'œuvre et comparées à un panel, poids des doublons, leviers chiffrés par additions, indicateur de suivi. Limites : additions simples sur des sommes rondes ; aucune règle comptable, aucune analyse d'écarts, aucune refacturation, aucun coût complet de prestations, aucun coût total de possession ; ni tableau de bord du SI à quatre axes, ni pilotage du contrat d'infogérance (dossier 1).

**Annexes mobilisées** : annexe 2.4 (dépenses de 2028 : 3 600 k€, personnel 1 400, infogérance 900, licences et abonnements 800, matériels 300, télécommunications 200 ; formation 1 500, appui 950, parc 360, support 790 ; 600 € par étudiant ou apprenti contre 400 à 500 €, 100 € par entreprise accompagnée contre 60 à 80 €, 3 000 € par manifestation contre 2 500 à 3 500 €, support environ 22 % contre 15 à 20 %, environ 5,6 % des ressources contre 4 à 5 % ; doublons 120 + 80, 180 + 120, 180 + 120 ; abonnements 90 k€ contre 40 k€ ; postes 240 k€ contre 150 k€) ; annexe 1.1 (ressources de 64 M€, 2 500 étudiants et apprentis, 9 500 entreprises accompagnées, 120 manifestations, objectif 4 d'« Entreprendre 2031 » : maîtriser les coûts après la fusion).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Leviers d'une analyse fine des coûts du SI présentés : structure par nature, répartition par activité selon ce qu'elle consomme, rapport à une unité d'œuvre, comparaison à des repères, repérage des doublons et des coûts cachés, part des dépenses engagées ou pilotables | 0,5 |
| 2 | Analyse appliquée : formation et appui au-dessus du panel, parc dans la fourchette, support et ratio global au-dessus ; doublons 200 + 300 + 300 = 800 k€, environ 22 % des dépenses, un cinquième des dépenses de la formation et de l'appui ; prudences de lecture (clé de répartition, unité d'œuvre, comparabilité) | 0,5 |
| 3 | Trois leviers chiffrés par additions : convergence 80 + 120 + 120 = 320 k€ ; abonnements 90 − 40 = 50 k€ ; postes 240 − 150 = 90 k€ ; total 460 k€ (0,5 pour au moins deux leviers justes et chiffrés, dont celui des doublons) | 0,5 |
| 4 | Un indicateur de suivi des coûts du SI, avec sa formule, sa source, sa fréquence, sa cible et son axe, relié à un constat de l'annexe | 0,5 |

**Réponse attendue**

**Les leviers d'une analyse fine des coûts du SI** (0,5 pt) (F09 § 2). Une analyse fine rend lisible une dépense souvent jugée élevée et opaque, et la relie à l'activité : elle présente la **structure par nature** (personnel, prestations externes, licences, matériels, télécommunications) et distingue les dépenses **engagées** à court terme de celles qui se pilotent ; elle **répartit** les dépenses entre les activités selon ce qu'elles consomment (applications utilisées, postes) ; elle les **rapporte à une unité d'œuvre** propre à chaque activité (apprenant, entreprise accompagnée, manifestation) pour les rendre comparables dans le temps et avec des **repères** extérieurs ; elle repère les **doublons** et les **coûts cachés** (ressaisies, outils souscrits hors de la DSI). Elle éclaire une décision ; elle ne juge pas à elle seule la performance d'une direction.

**L'analyse de l'annexe 2.4** (0,5 pt) :
- **un niveau global au-dessus des repères** : environ 5,6 % des ressources contre 4 à 5 % pour le panel ; un ratio mesure un effort, pas une performance, mais l'écart rejoint l'objectif 4 d'« Entreprendre 2031 » ;
- **une structure rigide à court terme** : le personnel de la DSI (1 400 k€) et l'infogérance (900 k€) font 2 300 k€, près des deux tiers des dépenses ; les marges de court terme sont dans les licences et abonnements, les matériels et les télécommunications ;
- **par activité** : la **formation** (600 € par étudiant ou apprenti contre 400 à 500 €) et l'**appui aux entreprises** (100 € par entreprise accompagnée contre 60 à 80 €) sont au-dessus du panel ; le **parc** (3 000 € par manifestation, pour 2 500 à 3 500 €) est dans la fourchette et n'est pas prioritaire ; les **fonctions support** pèsent environ 22 % contre 15 à 20 % ;
- **les doublons de la fusion expliquent une large part de l'écart** : 200 + 300 + 300 = **800 k€**, environ 22 % des dépenses du SI ; les licences en double pèsent 300 k€ sur les 1 500 k€ de la formation, soit un cinquième, et 200 k€ sur les 950 k€ de l'appui, soit environ un cinquième aussi : ce sont précisément les deux activités au-dessus du panel. Seule une partie disparaîtra avec un seul outil par fonction (levier 1) ;
- **des prudences de lecture** : la répartition par activité repose sur une clé choisie par la DSI ; l'unité d'œuvre de la formation ignore les 6 000 stagiaires de formation continue, ce qui gonfle le coût par apprenant ; le panel ne tient compte ni des services en ligne propres à chaque chambre ni des deux campus.

**Trois leviers d'optimisation chiffrés** (0,5 pt) :

| Levier | Calcul (annexe 2.4) | Économie annuelle |
|---|---|---|
| Ne garder qu'un logiciel par fonction et un seul hébergement (le moins coûteux de chaque paire disparaît) | 80 + 120 + 120 | **320 k€**, à terme, une fois les migrations faites |
| Un seul outil par usage pour les enquêtes, les lettres d'information et la visioconférence, souscrit par la DSI pour toute la chambre | 90 − 40 | **50 k€** |
| Renouveler les postes de travail tous les cinq ans au lieu de trois | 240 − 150 | **90 k€** |
| **Total** | 320 + 50 + 90 | **460 k€**, soit des dépenses ramenées à environ 3 140 k€ (environ 4,9 % des ressources, dans la fourchette du panel) |

Les deux derniers leviers jouent dès 2030 ; le premier suppose que les logiciels uniques soient en place, ce qui en fait un gain de moyen terme. Allonger la durée d'usage des postes réduit aussi l'empreinte du SI.

**Un indicateur de suivi des coûts du SI** (0,5 pt) parmi (F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Dépenses du SI par étudiant ou apprenti | dépenses du SI réparties sur la formation / nombre d'étudiants et d'apprentis, comparé au repère du panel | suivi des dépenses du SI par nature et par activité tenu par la DSI et le service financier ; effectifs des logiciels de gestion de la formation | semestrielle, en cumul sur douze mois | 500 € au plus en 2031, haut de la fourchette du panel (600 € en 2028) | financier |
| Dépenses annuelles consacrées aux doublons hérités de la fusion | somme des licences, de la maintenance et de l'hébergement des applications et des salles en double | inventaire des applications de la DSI ; factures des éditeurs et de l'ESN infogérante | semestrielle | 0 k€ à la fin de 2031 (800 k€ en 2028) | financier |

**Réponses tolérées**
- Autre levier chiffré à partir de l'annexe (seul le logiciel de relation ou seul l'hébergement regroupé, par exemple), s'il est justifié.
- Économie des doublons estimée autrement (la totalité d'un des deux outils), si l'hypothèse est écrite ; la lecture de l'annexe donne 320 k€.
- Autre indicateur complet et relié au cas (dépenses du SI par entreprise accompagnée, part des dépenses du SI dans les ressources).
- Analyse de la structure en dépenses de fonctionnement courant et de projets, si elle est reliée au cas.

**Erreurs fréquentes**
- *Coût par unité d'œuvre lu comme une performance des directions* — il dépend de la clé de répartition, de l'unité choisie et des doublons hérités.
- *Ratio élevé présenté comme la preuve d'un SI inefficace* — il mesure un effort ; il faut en chercher les causes.
- *Additionner l'économie de la totalité des 800 k€ de doublons* — un logiciel et un hébergement par fonction restent nécessaires.
- *Analyse d'écarts budgétaires, refacturation aux directions ou coût complet des prestations* — hors du champ de la question (UE 3).
- *Indicateur sans source ni cible* (`ET-18`) ; *indicateurs de coûts dans une logique fermée* (`JUR-A03`).
- *Hors sujet vers le pilotage du contrat d'infogérance ou le tableau de bord du SI* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : structure des dépenses, répartition par activité, coûts cachés, ratio de cadrage | lecture et analyse | F09 § 2 | notion de cours |
| Indicateur à cinq champs (formule, source, fréquence, cible, axe) | indicateur de suivi des coûts | F09 § 4 | notion de cours |

---

## DOSSIER 3 – ÉVALUER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La délivrance des documents pour l'export | `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 2 |
| 3.2 Les cryptoactifs expliqués aux commerçants et aux PME | `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 1,5 |
| 3.3 L'intelligence artificielle au service de la détection | `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.4 La politique de sécurité commune de la chambre | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques | 3,5 |
| 3.5 La plateforme de données de durabilité des PME | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) | 3,5 |
| **Dossier 3 – Évaluer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (critères de performance et de conformité, cadre de MiCA et d'ISO 22739, apports et limites de l'IA de détection, démarche d'élaboration d'une politique de sécurité, exigences sur les données de durabilité et rôle de la DSI) environ 2,5 points (le premier item de chaque question) ; analyse des annexes et recommandations environ 11,5 points, soit environ 82 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – La délivrance des documents pour l'export (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. » (critères définis, constat tiré de l'annexe, recommandation ; conformité au RGPD : registre, durée de conservation, prestataires ; piste d'audit fiable des traitements, en principe). Limites : ni démarche complète d'une mission, ni facteurs de succès d'un audit ; aucune norme d'audit ; aucun audit légal ; aucun droit douanier ni aucune règle sur l'origine des marchandises.

**Annexes mobilisées** : annexe 3.1 (processus, volumes et délais de 2028, constats de la revue de Mme CARVENNEC), annexe 3.6 (RGPD) et annexe 1.1 (portail et service en ligne des documents pour l'export, deux sites, premier et quatrième objectifs d'« Entreprendre 2031 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Critères présentés : l'évaluation rapproche des constats d'un critère fixé à l'avance ; critères de performance (efficacité : atteinte de l'objectif dans les délais ; efficience ; fiabilité : données et traitements exacts, complets, vérifiables) et de conformité (sécurité : confidentialité, intégrité, disponibilité, traçabilité ; conformité au RGPD : registre, durée de conservation, prestataires encadrés) ; la recommandation traite la cause de l'écart | 0,5 |
| 2 | Fiabilité et efficacité appliquées : contrôles approfondis sans trace et pratiques divergentes entre sites, trois documents délivrés sur des factures falsifiées → sélection et résultat du contrôle enregistrés dans le service, règle commune ; délai de trois jours à Tréfanges contre un à Arvelonne pour une même charge de 4 000 demandes par agent, engagement d'un jour non tenu, attente liée au poste et à la carte de signature uniques → signature personnelle par agent, file de traitement commune aux deux sites | 0,5 |
| 3 | Sécurité et conformité au RGPD appliquées : comptes partagés dans 480 entreprises sur 1 200, demande déposée par un ancien salarié, carte de signature partagée → comptes nominatifs gérés par un référent de chaque entreprise, double authentification, carte personnelle ; 900 000 fichiers depuis 2015 sans durée, contrat d'archivage de 2019 muet, registre non mis à jour → durée fixée et purge, contrat écrit avec la société d'archivage, registre unique complété | 0,5 |
| 4 | Piste d'audit fiable : reconstituer pour chaque document le chemin de la demande à la délivrance (déposant nominatif, horodatage de chaque étape, pièces non modifiables après dépôt, agent qui contrôle et résultat du contrôle, agent qui signe, numéro du document relié à la demande, journaux protégés et conservés pendant une durée définie), qui permettrait de dire si les trois demandes falsifiées avaient été contrôlées | 0,5 |

Les items 2 et 3 rémunèrent chacun deux critères appliqués : constat de l'annexe et recommandation. Un seul critère traité, ou des critères sans constat ou sans recommandation, valent au plus la moitié de l'item.

**Réponse attendue**

*Les critères de performance et de conformité* (item 1)

L'audit du système d'information est un examen indépendant et méthodique qui apprécie un processus ou un système au regard d'un **référentiel** ; évaluer, c'est rapprocher des **constats**, fondés sur des faits vérifiables, d'un **critère** fixé à l'avance ; l'écart fonde l'appréciation, et la **recommandation** traite la cause de l'écart (F10 § 1.1) :
- critères de **performance** : l'**efficacité** (le processus atteint son objectif, ici délivrer un document juste dans le délai annoncé d'un jour ouvré), l'**efficience** (au prix de moyens raisonnables) et la **fiabilité** (données et traitements exacts, complets et vérifiables : un document délivré à la bonne entreprise, sur des pièces authentiques et contrôlées) ;
- critères de **conformité** : la **sécurité** (confidentialité, intégrité, disponibilité et traçabilité des données et des opérations), la **conformité au RGPD** (traitement inscrit au registre, données limitées au nécessaire, durée de conservation définie, prestataires encadrés par un contrat écrit : annexe 3.6), ainsi que la conformité aux procédures internes.

| Critère | Constat tiré de l'annexe 3.1 | Recommandation |
|---|---|---|
| **Fiabilité** (item 2) | **insuffisante** : la procédure prévoit un contrôle approfondi d'une demande sur dix, soit environ 2 400 par an, mais **aucune trace** ne dit lesquelles ni avec quel résultat ; Arvelonne choisit « au hasard », Tréfanges contrôle « toutes celles des nouveaux clients » : deux pratiques pour une même procédure ; **trois documents** ont été délivrés sur la base de **factures falsifiées**, sans que l'on puisse dire s'ils avaient été contrôlés | **contrôle approfondi tracé dans le service en ligne** : demandes à contrôler désignées par le système (tirage aléatoire complété de critères de risque : nouvelle entreprise, montant inhabituel), résultat enregistré (agent, date, pièces demandées, décision) ; règle unique pour les deux sites ; revue mensuelle des contrôles par un responsable |
| **Efficacité** (item 2) | **insuffisante à Tréfanges** : délai moyen de **3 jours ouvrés**, contre **1 jour** à Arvelonne et un engagement affiché d'**un jour**, alors que la charge est la même (**4 000 demandes par agent** sur chaque site : 16 000 pour 4, 8 000 pour 2) ; la cause est organisationnelle : un seul poste et la carte de signature de la responsable, absente ou occupée, font attendre les documents | **carte de signature personnelle** pour chaque agent ; **file de traitement commune** aux deux sites, qui permet à tout agent de traiter toute demande, en cohérence avec le guichet unique d'« Entreprendre 2031 » ; suivi mensuel du délai par site au regard de l'engagement d'un jour |
| **Sécurité** (item 3) | **insuffisante** : dans **480 des 1 200 entreprises** (40 %), jusqu'à huit salariés partagent un identifiant : on ignore qui dépose, et un **ancien salarié** a déposé une demande trois mois après son départ ; à Tréfanges, deux agents signent avec la **carte d'une autre personne** : la signature n'identifie plus le signataire (traçabilité, intégrité, authenticité des documents délivrés) | **comptes nominatifs** pour chaque salarié habilité, rattachés au compte de l'entreprise et gérés par un **référent désigné par l'entreprise**, qui ajoute et retire ses utilisateurs ; **double authentification** au dépôt ; **une carte de signature par agent**, jamais prêtée |
| **Conformité au RGPD** (item 3) | **non conforme** : environ **900 000 fichiers** conservés depuis **2015** sans durée fixée, avec les noms et coordonnées de dirigeants, de salariés et de clients étrangers ; les archives de Tréfanges sont confiées à une société d'archivage par un **contrat de 2019** qui ne dit rien de la sécurité, de la confidentialité, du lieu de stockage, de la restitution ni de la suppression ; **registres** des anciennes chambres non fusionnés ni mis à jour, **service en ligne absent** | **durée de conservation** fixée avec la direction de l'appui aux entreprises selon le besoin réel, puis **purge** de l'existant ; **contrat écrit** avec la société d'archivage (sécurité, confidentialité, lieu de stockage, restitution ou suppression en fin de contrat) ; **registre unique** de la chambre, complété du service en ligne (finalité, données, personnes concernées, destinataires, durée, mesures de sécurité) (F15 § 2 et § 5) |

*La piste d'audit fiable* (item 4)

Une **piste d'audit fiable** permet de reconstituer, pour chaque document délivré, le chemin complet de la demande au document, et inversement (F10 § 3.2). Elle exigerait ici :
- l'**identité nominative** du salarié qui dépose la demande ;
- l'**horodatage** de chaque étape (dépôt, contrôle, signature, téléchargement) ;
- des **pièces non modifiables** après le dépôt, toute pièce ajoutée étant versionnée ;
- l'**agent qui contrôle**, la nature du contrôle (simple ou approfondi) et son **résultat** ;
- l'**agent qui signe**, avec sa propre carte ;
- un **numéro unique** du document relié à la demande ;
- des **journaux** protégés contre la modification et conservés pendant une durée définie.

Avec elle, la chambre pourrait répondre à la question qu'elle ne peut trancher aujourd'hui : les trois demandes appuyées sur des factures falsifiées avaient-elles été contrôlées, et par qui ?

Les critères se renforcent : les comptes partagés sont à la fois une faiblesse de sécurité et la raison pour laquelle aucune piste d'audit n'est possible ; la carte de signature unique nuit à la fois à la sécurité et à l'efficacité. Je commencerais par les comptes nominatifs et la traçabilité du contrôle, qui fondent la confiance dans les documents de la chambre, puis par le registre et la durée de conservation.

**Réponses tolérées**
- Critères présentés autrement (efficacité, efficience, fiabilité, sécurité, conformité), si chacun est défini et appliqué ; efficience mentionnée sans être exigée.
- Constats rattachés à un autre critère s'ils sont justifiés : la carte de signature unique classée en efficacité, les factures falsifiées en sécurité.
- Recommandations présentées en plan d'action avec un responsable et une échéance, ou rattachées à ISO/IEC 27001:2022 (mesures relatives aux accès et aux fournisseurs), si chacune répond à un constat.
- Durée de conservation proposée par le candidat (par exemple quelques années après la délivrance), si elle est justifiée par le besoin et présentée comme une hypothèse.
- Délai de Tréfanges expliqué aussi par le contrôle approfondi de toutes les demandes des nouveaux clients, si la recommandation en tient compte (règle de sélection commune aux deux sites).

**Erreurs fréquentes**
- *Critères récités sans application* aux documents pour l'export, ou recommandation sans constat de l'annexe (`JUR-T01`, `ET-39`).
- *Démarche complète d'une mission d'audit* ou facteurs de succès à la place de l'évaluation demandée (`JUR-T07`).
- *Évaluation confondue avec l'audit légal des comptes* (`ET-34`).
- *Dérive vers le droit douanier* (règles d'origine, contrôle des marchandises) ou vers le droit des données personnelles (bases légales, droits des personnes, pouvoirs de l'autorité de contrôle), qui ne sont pas demandés.
- *Piste d'audit réduite à « garder des journaux »*, sans identité nominative ni lien entre la demande et le document.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, critères de performance et de conformité | critère, constat, appréciation, recommandation ; efficacité, efficience, fiabilité, sécurité, conformité | F10 § 1.1 | notion de cours |
| Habilitations et piste d'audit fiable | comptes nominatifs, traçabilité des contrôles, chemin de la pièce au résultat | F10 § 3.1 et § 3.2 ; F12 § 3 | notion de cours |
| RGPD | registre des traitements, durée de conservation, minimisation, prestataire encadré par un contrat écrit | `rgpd` ; F15 § 2 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.2 – Les cryptoactifs expliqués aux commerçants et aux PME (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO » (catégories de jetons et émetteurs, offre au public et livre blanc, prestataires agréés, passeport, fin des enregistrements nationaux ; ISO 22739, norme de vocabulaire). Limites : aucune analyse juridique ; aucune fiscalité ; aucune écriture ; aucun développement de chaîne de blocs.

**Annexes mobilisées** : annexe 3.2 (trois questions, deux prestataires, projet de fiche de M. DORLANGE), annexe 3.6 (MiCA, ISO 22739:2024) et annexe 1.1 (appui aux entreprises, transition numérique des PME, troisième objectif d'« Entreprendre 2031 »).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Cadre présenté en principe : MiCA, règlement européen applicable depuis le 30 décembre 2024 (jetons stables depuis le 30 juin 2024), qui encadre l'offre au public, l'émission des jetons stables (jetons de monnaie électronique émis par des établissements de crédit ou de monnaie électronique) et les prestataires agréés ; cadre récent et évolutif, qui appelle une veille ; il ne traite pas de la fiscalité ; ISO 22739:2024, norme de vocabulaire, ni d'exigences ni certifiable | 0,5 |
| 2 | Réponses aux trois questions : boutique (le prestataire qui échange les cryptoactifs contre des euros doit être agréé ou régulé ; risques : prestataire non autorisé, délai d'un jour, volatilité si le commerçant gardait des cryptoactifs) ; PME (jetons de monnaie électronique dont l'émetteur doit être un établissement de crédit ou de monnaie électronique, émetteur inconnu, intermédiaire à vérifier, virement bancaire à défaut) ; jeune entreprise (offre au public de 2 M€, au-delà des exemptions : livre blanc rédigé, notifié et publié par la société ; des jetons donnant des droits financiers relèveraient d'un autre régime) ; deux réponses justes et justifiées valent 0,25 | 0,5 |
| 3 | Prestataires et fiche : prestataire 1, enregistrement national sans agrément, ne peut plus exercer en France depuis le 2 juillet 2026 ; prestataire 2, agréé dans un autre État membre, peut exercer en France grâce à la validité de l'agrément dans toute l'Union, à vérifier sur la liste officielle ; fiche corrigée : ISO 22739 n'est ni certifiable ni une garantie, le bon critère est l'agrément MiCA vérifié | 0,5 |

**Réponse attendue**

*Le cadre réglementaire émergent, en principe* (item 1)

- Le **règlement MiCA** (règlement (UE) 2023/1114, applicable depuis le 30 décembre 2024, et depuis le 30 juin 2024 pour les jetons stables) est le premier cadre européen d'ensemble des cryptoactifs. Il encadre trois choses (annexe 3.6 ; F11 § 3.1) :
  - l'**offre au public** de cryptoactifs, qui suppose en principe un document d'information, le **livre blanc** ;
  - l'**émission des jetons stables** : les **jetons de monnaie électronique**, qui se réfèrent à une seule monnaie officielle, ne peuvent être émis que par un **établissement de crédit** ou un **établissement de monnaie électronique** ;
  - les **prestataires de services sur cryptoactifs** (conservation, échange contre des euros, transfert…), qui doivent être **agréés**, l'agrément obtenu dans un État membre valant dans toute l'Union ; depuis le **2 juillet 2026**, seuls les prestataires agréés peuvent exercer en France.
- Le règlement **ne traite pas** de la fiscalité (F11 § 3.2), et il exclut les cryptoactifs qui sont des instruments financiers. Il protège contre les acteurs non autorisés, sans supprimer le risque de l'émetteur ni celui du prestataire.
- La norme **ISO 22739:2024** fixe le **vocabulaire** des chaînes de blocs et des registres distribués (bloc, nœud, consensus, portefeuille, jeton) : elle aide à rédiger une fiche claire, mais ce n'est **ni une norme d'exigences ni une norme certifiable** (F11 § 3.4).
- Ce cadre est **émergent** : récent et appelé à évoluer, il impose à la chambre une **veille** datée de ce qu'elle dit aux entreprises.

*Les trois questions* (item 2)

| Question | Réponse en principe |
|---|---|
| **Boutique de cycles** | Le prestataire reçoit les cryptoactifs, les **échange contre des euros** et les **transfère** : ce sont des services sur cryptoactifs, réservés aux prestataires **agréés** selon MiCA ou aux établissements déjà régulés qui l'ont notifié. Le commerçant, qui ne reçoit que des euros, n'a pas en principe d'agrément à demander, sans analyse juridique plus poussée. Ses risques : un **prestataire non autorisé** ; un **délai d'un jour** pendant lequel il dépend de la solidité du prestataire ; la **commission de 1,5 %** ; et la **volatilité** s'il gardait des cryptoactifs, ce qu'il doit éviter. Conseil : vérifier l'agrément sur la liste officielle et lire les conditions du contrat avant de s'engager |
| **PME importatrice** | Des jetons adossés à l'euro sont en principe des **jetons de monnaie électronique** : seuls un établissement de crédit ou un établissement de monnaie électronique peuvent les émettre. « Aussi sûrs que des euros » ne vaut que si l'**émetteur** est autorisé et solide : or l'intermédiaire **ne dit pas qui les émet**, ce qui doit alerter. L'intermédiaire qui détient ou transfère les jetons pour la PME doit lui-même être **agréé**. Conseil : ne rien accepter tant que l'émetteur et l'intermédiaire ne sont pas identifiés et autorisés ; à défaut, s'en tenir au **virement bancaire** |
| **Jeune entreprise** | Des jetons qui donnent accès à la future plateforme à prix réduit sont d'**autres cryptoactifs** au sens de MiCA (ni jetons de monnaie électronique, ni jetons se référant à des actifs). Une **offre au public de 2 M€** partout en France dépasse le seuil d'exemption d'un million d'euros sur douze mois et ne vise ni moins de 150 personnes par État membre ni les seuls investisseurs qualifiés. La société, personne morale, doit donc **rédiger, notifier et publier un livre blanc**. Si les jetons donnaient droit à une part des bénéfices ou du capital, ce seraient des **instruments financiers**, exclus de MiCA et soumis à d'autres règles. Conseil : se faire accompagner et s'informer auprès de l'autorité compétente avant toute offre ; la chambre informe et oriente, sans analyse juridique |

*Les deux prestataires et la fiche de l'atelier* (item 3)

- **Prestataire 1** : un **enregistrement national de 2021**, sans agrément depuis, ne suffit plus. Depuis le **2 juillet 2026**, seuls les prestataires agréés selon MiCA peuvent exercer en France : il **n'est pas autorisé**, et les commerçants doivent le refuser.
- **Prestataire 2** : un **agrément obtenu en 2025** auprès de l'autorité d'un autre État membre **vaut dans toute l'Union** : il peut proposer ses services en France, à condition que l'agrément soit **vérifié sur la liste officielle** des prestataires agréés et couvre les services proposés.
- **Fiche de M. DORLANGE** : la phrase est fausse. ISO 22739 est un **vocabulaire** ; on ne peut s'y « conformer » au sens d'exigences, aucun organisme ne la contrôle, et elle ne garantit rien de la sécurité d'une plateforme. Version corrigée : « Vérifiez que votre prestataire est agréé selon le règlement MiCA, ou qu'il est un établissement déjà régulé qui a notifié ce service, sur la liste officielle des prestataires agréés. Sans cela, ne signez pas. »

**Réponses tolérées**
- Conseil de refus pur et simple à la boutique ou à la PME, s'il est justifié par l'incertitude sur le prestataire, l'émetteur et l'absence de besoin.
- Mention de la vigilance sur l'origine des fonds d'un paiement inhabituel, sans analyse juridique.
- Mention de la conservation des clés : perdre la clé privée, c'est perdre les jetons (F11 § 1), pour déconseiller à la boutique ou à la PME de détenir elles-mêmes des jetons.
- Pour la jeune entreprise, copie qui pose l'hypothèse explicite d'une offre faite à plus de 150 personnes : réponse complète ; copie qui discute cette exemption : non pénalisée.
- Pour la jeune entreprise, rappel qu'un projet non encore ouvert fait porter un risque aux acheteurs de jetons, sans analyse juridique.

**Erreurs fréquentes**
- *Attribuer au règlement sur les cryptoactifs des questions qu'il ne traite pas*, comme la fiscalité, ou le présenter comme une garantie de valeur (`ET-35`).
- *ISO 22739 présentée comme une norme certifiable* ou comme une garantie de sécurité : c'est un vocabulaire.
- *Enregistrement national présenté comme suffisant* après le 2 juillet 2026, ou agrément d'un autre État membre jugé sans valeur en France.
- *Jetons adossés à l'euro présentés comme sans risque* parce qu'« un jeton vaut un euro », sans examen de l'émetteur (`ET-19`).
- *Analyse juridique développée* des jetons ou détail technique de la chaîne de blocs — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| MiCA | offre au public et livre blanc, exemptions, jetons de monnaie électronique et émetteurs autorisés, prestataires agréés, notification des établissements régulés, validité de l'agrément dans l'Union, fin des enregistrements nationaux au 2 juillet 2026, exclusion des instruments financiers | `mica` ; F11 § 3.1 et § 3.2 ; fiche commune § 3.2 à § 3.4 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, ni norme d'exigences ni norme certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| Clés et conservation | perte de la clé privée = perte des jetons | F11 § 1 | notion de cours |

---

### 3.3 – L'intelligence artificielle au service de la détection (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (filtrage, analyse comportementale, corrélation des journaux ; limites : fausses alertes, menaces manquées, données, opacité, dépendance ; conditions de mise en œuvre). Limites : aucun développement d'algorithme ; aucun test technique de sécurité ; aucune qualification pénale ; aucun classement juridique d'un outil au regard de l'AI Act ; aucune analyse des coûts.

**Annexes mobilisées** : annexe 3.3 (incidents de janvier et de février 2029, proposition de l'ESN infogérante, résultats du pilote, positions), annexe 3.6 (AI Act, RGPD) et annexe 1.1 (ESN infogérante, 480 collaborateurs et 260 vacataires, plateforme de formation à distance, quatrième objectif d'« Entreprendre 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Apports et limites de l'IA présentés : apprentissage automatique qui classe les courriels à partir d'exemples, apprend le comportement habituel des comptes pour en signaler les écarts et relie des événements de plusieurs journaux ; il produit un score ou une alerte, une probabilité et non une certitude ; détection plus rapide et plus large, prévention quand l'alerte précède le dommage ; limites : fausses alertes et menaces manquées, dépendance aux données, opacité, dépendance au fournisseur, attaquants qui utilisent aussi l'IA générative | 0,5 |
| 2 | Deux apports tirés du pilote, chiffrés : trois comptes compromis détectés et suspendus en moins d'une heure, contre 36 heures et 4 000 courriels piégés en février ; 36 000 courriels malveillants bloqués, dont 2 000 qui imitaient la chambre ; incident reconstitué en deux heures au lieu de trois jours | 0,5 |
| 3 | Trois limites chiffrées ou argumentées : 90 % de fausses alertes (1 350 sur 1 500, environ 500 alertes par mois, deux jours par semaine d'un ingénieur) et 300 courriels légitimes bloqués, dont 40 demandes de documents, que le blocage automatique aurait supprimés ; menace manquée sur un compte de vacataire hors du pilote (400 apprenants) ; faux courriels envoyés aux entreprises invisibles pour le service (vague d'avril, 60 appels) ; données copiées chez un sous-traitant sans localisation ni durée, modèle entraîné pour tous les clients, rien de restitué ; deux limites justifiées valent 0,5 | 1 |
| 4 | Supervision humaine et données : aucune suppression ni blocage sans examen, sauf suspension conservatoire d'un compte au score le plus élevé revue aussitôt par une personne ; destinataires des alertes, procédure et astreinte définis ; seuils ajustés pour réduire les fausses alertes ; périmètre étendu aux vacataires et aux comptes de la plateforme de formation à distance ; données limitées, localisation et durée fixées, aucune réutilisation sans accord | 0,5 |
| 5 | Réversibilité et cadres en principe : restitution des journaux, de l'historique des alertes et des règles propres à la chambre en fin de contrat ; RGPD (données des collaborateurs, des vacataires et des correspondants : registre, finalité limitée à la sécurité, information des personnes, contrat écrit avec l'ESN et accord sur son sous-traitant, analyse d'impact avant déploiement) ; AI Act (maîtrise de l'IA du personnel qui examine les alertes, documentation demandée à l'ESN, usage limité à la sécurité sans évaluation des personnes, classement non établi) | 0,5 |
| 6 | Recommandation motivée, en réponse à l'ESN et au DSI : adopter le service comme aide à la détection, sans blocage automatique, aux conditions posées ; compléter par des mesures sans IA (double authentification pour tous, sensibilisation, information des entreprises sur les faux courriels) | 0,5 |

**Réponse attendue**

*Les apports et les limites de l'IA dans la détection* (item 1)

Les services de détection reposent sur l'**apprentissage automatique** : un modèle apprend à partir de données, sans que toutes les règles soient écrites à la main (F13 § 1 et § 2). Il intervient de trois façons :
- le **filtrage des courriels** : le modèle a appris à **classer** les messages à partir d'exemples de courriels malveillants et légitimes ;
- l'**analyse comportementale** : il apprend le **comportement habituel** de chaque compte (horaires, lieux, volumes) et signale les **écarts** ;
- la **corrélation des journaux** : il relie des événements isolés de plusieurs sources (messagerie, portail, postes), ce qui accélère la détection et la reconstitution d'un incident.

Il produit un **score** ou une **alerte**, c'est-à-dire une probabilité, et non une certitude. Il sert à la **détection** et à la **prévention** quand l'alerte précède le dommage, par exemple en suspendant un compte avant qu'il n'envoie des milliers de courriels.

Ses **limites** tiennent à sa nature statistique :
- des **fausses alertes** et des **menaces manquées** ;
- une dépendance à la **qualité et à la complétude des données** qu'on lui fournit ;
- une **explicabilité** limitée et une **dépendance** au fournisseur du modèle ;
- une **course aux armements** : les attaquants utilisent aussi l'**IA générative** pour rédiger des courriels frauduleux crédibles (F13 § 2 et § 3).

L'IA n'est pas infaillible : elle oriente l'examen humain, elle ne le remplace pas.

*Deux apports au vu du pilote* (item 2)

| Apport | Ce que montre le pilote |
|---|---|
| **Une détection rapide des comptes compromis** | trois comptes compromis ont été **détectés et suspendus en moins d'une heure** chacun ; en février, le compte du conseiller de Tréfanges avait envoyé environ **4 000 courriels piégés** et l'incident n'avait été découvert qu'**environ 36 heures** plus tard, par les appels des entreprises |
| **Un filtrage efficace sur les imitations de la chambre et une enquête plus rapide** | **2 000** courriels qui imitaient la chambre bloqués avant d'atteindre les collaborateurs, parmi **36 000 courriels malveillants** sur 1 200 000 reçus ; un incident est **reconstitué en deux heures** grâce aux journaux corrélés, contre **trois jours** en février, avec des journaux que personne ne consultait en dehors des incidents |

*Trois limites* (item 3)

1. **Des fausses alertes en masse et des courriels légitimes bloqués** : **1 350 alertes sur 1 500** sont fausses, soit **90 %** et neuf fausses alertes pour une vraie menace. Elles représentent environ **500 alertes par mois** et **deux jours par semaine** d'un ingénieur, alors que personne n'est chargé de la sécurité à plein temps. **300 courriels légitimes** ont été bloqués, dont **40 demandes de documents pour l'export**. Avec le **blocage automatique et la suppression** que propose l'ESN, ces demandes auraient été perdues et des conseillers en déplacement privés de leur compte.
2. **Un périmètre et des données incomplets** : le service ne voit que ce qu'on lui donne. Les comptes des **260 vacataires** et ceux de la plateforme de formation à distance étaient hors du pilote ; la **seule menace manquée** est justement le compte d'un vacataire dont la mission était terminée, qui a servi à télécharger les coordonnées de **400 apprenants**, découvert par hasard **trois semaines** plus tard. L'IA ne corrige pas une mauvaise gestion des comptes.
3. **L'usurpation de l'identité de la chambre auprès des entreprises lui échappe** : le service n'analyse que les courriels **reçus par la chambre**. Or les faux courriels de janvier (290 € réclamés, 180 appels, au moins 30 entreprises qui ont payé) et la vague d'**avril** (**60 appels**) sont envoyés **aux entreprises**. Le premier risque pour la confiance des entreprises n'est donc pas traité.

D'autres limites sont acceptées :
- les **données** copiées chez un sous-traitant de l'ESN, **sans localisation ni durée de conservation** ;
- un modèle **entraîné sur les données de tous les clients** de l'ESN ;
- **rien n'est restitué** en fin de contrat, ce qui crée une dépendance forte ;
- un **score** de 0 à 100 qui ne suffit pas, seul, à justifier une décision ;
- la promesse de l'ESN (« l'intelligence artificielle s'en charge ») qui présente l'IA comme infaillible.

*Quatre conditions de mise en œuvre* (items 4 et 5)

| Condition | Contenu appliqué au cas |
|---|---|
| **Supervision humaine** (item 4) | aucune **suppression** de courriel ni aucun **blocage** sans examen : les courriels douteux sont mis en **quarantaine**, récupérables ; une **suspension conservatoire** d'un compte n'est admise que pour les scores les plus élevés, revue aussitôt par une personne désignée, avec une procédure de rétablissement rapide ; un **circuit des alertes** écrit (premier tri par le centre de surveillance de l'ESN, examen des alertes graves par un référent de la chambre, astreinte la nuit et le week-end, pendant lesquels ont eu lieu les incidents) ; **seuils ajustés** au vu du pilote pour réduire la part des fausses alertes |
| **Données** (item 4) | **périmètre étendu** aux vacataires, aux comptes de la plateforme de formation à distance et au portail ; **données limitées** au nécessaire (les éléments de connexion et l'en-tête des courriels plutôt que leur contenu quand ils suffisent) ; **localisation** connue et **durée de conservation** fixée par écrit ; **aucune réutilisation** des données de la chambre pour entraîner le modèle des autres clients sans son accord |
| **Réversibilité** (item 5) | **restitution**, en fin de contrat, des journaux, de l'historique des alertes et des règles propres à la chambre, dans un format exploitable, puis suppression des copies ; durée d'engagement et conditions de sortie connues avant la signature, sans analyse juridique |
| **RGPD et AI Act, en principe** (item 5) | **RGPD** : les journaux et les courriels contiennent des données personnelles des collaborateurs, des vacataires et des correspondants des entreprises ; le traitement est inscrit au **registre**, limité à la **finalité** de sécurité, les personnes en sont **informées** ; un **contrat écrit** encadre l'ESN, et la chambre donne son accord écrit sur le sous-traitant de l'ESN ; une **analyse d'impact** est conduite avant le déploiement, car il s'agit d'une surveillance systématique, innovante et à grande échelle (annexe 3.6 ; F15 § 3 et § 5). **AI Act** : approche par les risques ; la chambre, qui **utilise** le système, assure depuis le 2 février 2025 la **maîtrise de l'IA** des personnes qui examinent les alertes ; elle demande à l'ESN la **documentation** du service, sans établir elle-même son classement ; elle **limite l'usage à la sécurité** et s'interdit d'en tirer une évaluation des collaborateurs ou des vacataires, l'emploi et la gestion des personnes au travail figurant parmi les domaines à haut risque, dont les obligations ont été reportées au 2 décembre 2027 (F13 § 5) |

*Recommandation* (item 6)

Je recommande d'adopter le service comme une **aide à la détection, non comme un décideur**, et de répondre à l'ESN que l'intelligence artificielle ne « s'en charge » pas : avec 90 % de fausses alertes, un blocage automatique aurait supprimé 40 demandes d'entreprises et suspendu des comptes légitimes.
- **Avant la signature** : refus du blocage automatique et de la suppression ; conditions écrites sur les données, la localisation, la durée, la non-réutilisation et la restitution ; périmètre étendu aux vacataires et à la plateforme de formation à distance ; analyse d'impact.
- **Organisation** : premier tri des alertes par l'ESN et référent désigné à la chambre, pour que la DSI ne consacre plus deux jours par semaine aux alertes, comme le redoute M. ORDALIER ; seuils revus après trois mois.
- **Mesures sans IA, immédiates** : **double authentification** pour tous les comptes (20 % aujourd'hui), qui aurait neutralisé le mot de passe volé en février ; **sensibilisation** des collaborateurs et des vacataires ; fermeture des comptes des vacataires à la fin de leur mission ; contre l'usurpation, **information des entreprises** (alerte sur le portail, rappel que la chambre ne réclame jamais de paiement par un lien) et protection, en principe, de l'adresse d'expédition de la chambre contre l'imitation, avec un canal de signalement des faux courriels.

**Réponses tolérées**
- Corrélation des journaux rapprochée d'un service de supervision de la sécurité, ou analyse comportementale désignée par son sigle anglais, en principe, sans détail technique.
- Autres apports chiffrés : courriels imitant la chambre bloqués avant d'atteindre les collaborateurs, journaux enfin exploités.
- Recommandation de ne pas souscrire tant que les conditions sur les données et la réversibilité ne sont pas acceptées, si les mesures sans IA sont posées.
- Mention de la gouvernance de l'IA (inventaire des usages, référent, charte), sans développement.

**Erreurs fréquentes**
- *IA présentée comme infaillible*, ou blocage automatique accepté sans contrôle humain (`ET-19`).
- *IA de détection confondue avec l'IA générative* (`ET-09`), alors que l'IA générative sert ici aux fraudeurs.
- *Apports et limites récités sans les chiffres du pilote* (90 % de fausses alertes, 40 demandes bloquées, menace manquée, 36 heures contre moins d'une heure) (`JUR-T01`, `JUR-T03`).
- *Limite de périmètre oubliée* : croire que l'outil protège les entreprises contre les faux courriels envoyés en dehors de la chambre.
- *Classement détaillé du service au regard de l'AI Act* ou calendrier daté faux ; dérive vers la qualification pénale de l'usurpation ou vers le droit du travail — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| IA de détection | apprentissage automatique, classement, analyse comportementale, corrélation, score, fausses alertes, biais, dépendance, distinction avec l'IA générative, validation humaine | F13 § 1 à § 4 ; F12 § 5 | notion de cours |
| AI Act | approche par les risques, maîtrise de l'IA, documentation, domaines à haut risque dont l'emploi, contrôle humain | `ai_act` ; `omnibus_numerique_ia` ; F13 § 5 | en vigueur, application échelonnée ; haut risque de l'annexe III au 02/12/2027 |
| RGPD | registre, finalité, minimisation, information, contrat avec les prestataires et accord sur leurs sous-traitants, analyse d'impact | `rgpd` ; F15 § 2, § 3 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.4 – La politique de sécurité commune de la chambre (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » (démarche ; CID et traçabilité ; objectifs, périmètre, principes, organisation, mesures ; charte et sensibilisation ; mesures suivies par des indicateurs d'efficacité). Limites : aucune mise en œuvre technique ; aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; aucun atelier détaillé d'EBIOS Risk Manager ; aucun assujettissement à un cadre.

**Annexes mobilisées** : annexe 3.4 (documents hérités, publics non couverts, organisation, analyse des risques de novembre 2028, positions), annexe 3.6 (ISO/IEC 27001:2022, ISO/IEC 27002:2022, EBIOS Risk Manager, RGPD) et annexe 1.1 (deux sites, trois métiers, applications, ESN infogérante, publics, quatrième objectif d'« Entreprendre 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Démarche présentée : politique de sécurité du SI = document approuvé par la direction qui fixe objectifs (confidentialité, intégrité, disponibilité, traçabilité), périmètre, principes, organisation, règles et contrôle, décliné en charte et en procédures ; fondée sur l'analyse des risques : cadrage, appréciation des risques (scénarios, vraisemblance, gravité), choix et hiérarchisation des mesures, acceptation des risques résiduels par la direction, validation, diffusion, suivi et revue ; ni charte seule, ni liste d'outils | 0,5 |
| 2 | Objectifs et périmètre appliqués : disponibilité (formation, billetterie les jours de manifestation, portail), intégrité et authenticité des documents pour l'export, confidentialité des données des entreprises, des apprenants et des exposants, traçabilité ; une politique unique pour les deux sites et les trois métiers, toutes les applications, réseaux et données, et tous les publics : collaborateurs, vacataires, étudiants, apprentis, stagiaires, exposants et congressistes, entreprises utilisatrices des services en ligne, prestataires | 0,5 |
| 3 | Principes et organisation : approche par les risques, comptes nominatifs et moindre privilège, cycle de vie des comptes, cloisonnement des publics, sauvegardes protégées, exigences écrites pour les prestataires, gestion des incidents, sensibilisation, sécurité dès la conception ; directrice générale qui signe et accepte les risques résiduels, bureau informé, responsable de la sécurité à désigner et indépendant de l'exploitation, DSI, personne chargée de la protection des données distincte, directions métiers, ESN engagée par écrit, utilisateurs | 0,5 |
| 4 | Quatre mesures rattachées aux risques et assorties chacune d'un indicateur d'efficacité (par exemple : double authentification et sensibilisation pour R1 ; sauvegardes isolées et restauration essayée pour R2 ; comptes nominatifs des entreprises et carte de signature personnelle pour R3 ; fermeture des comptes en fin de mission ou séparation des réseaux des publics pour R5 ou R4) ; trois mesures justifiées valent 0,5 | 1 |
| 5 | Un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe | 0,5 |
| 6 | Charte et sensibilisation adaptées aux publics externes : charte unique déclinée en versions courtes (vacataires à chaque mission, apprenants à la première connexion, conditions d'usage du réseau sans fil pour les exposants et congressistes), sensibilisation adaptée à chaque public, information des entreprises sur les faux courriels ; cible de sensibilisation au lieu de 30 % | 0,5 |

**Réponse attendue**

*La démarche* (item 1)

La **politique de sécurité du système d'information** est le document de référence, **approuvé par la direction**, qui fixe :
- les **objectifs** de sécurité : confidentialité, intégrité, disponibilité et traçabilité de l'information ;
- le **périmètre**, les **principes** et l'**organisation** ;
- les **règles** et le **dispositif de contrôle**.

Elle se décline en **charte** pour les utilisateurs et en **procédures** (F12 § 1). Elle est **fondée sur l'analyse des risques** quand elle suit une démarche en cinq temps :
1. **cadrer** : missions, données et services essentiels de la chambre, publics, prestataires ;
2. **apprécier les risques** : scénarios notés en vraisemblance et en gravité, comme l'analyse de novembre 2028 inspirée de la méthode EBIOS Risk Manager ;
3. **traiter** les risques : choisir des mesures proportionnées et hiérarchisées, en s'aidant du catalogue de 93 mesures d'ISO/IEC 27002:2022 ;
4. **faire accepter** les risques résiduels par la direction, puis valider et diffuser la politique ;
5. la **suivre** par des indicateurs et la **réviser**, dans la logique d'amélioration continue d'ISO/IEC 27001:2022 (annexe 3.6), sans démarche de certification.

Ce n'est ni une **charte** seule, comme celle de Tréfanges, ni une **liste d'outils** à acheter, comme le craint M. ORDALIER, ni un document technique figé, comme celui d'Arvelonne de 2017.

*Objectifs et périmètre* (item 2)

- **Objectifs**, au service du quatrième objectif d'« Entreprendre 2031 » (sécuriser les services après la fusion) :
  - **disponibilité** de la gestion de la formation, de la billetterie les jours de manifestation et du portail ;
  - **intégrité** et authenticité des documents pour l'export signés par la chambre et des factures ;
  - **confidentialité** des données des entreprises, des apprenants, des exposants et des visiteurs ;
  - **traçabilité** de qui dépose, qui signe, qui accède.
- **Périmètre** : **une seule politique**, qui remplace les deux documents hérités. Elle couvre :
  - les deux sites et les trois métiers ;
  - toutes les applications (relation avec les entreprises, gestion de la formation, portail et service des documents pour l'export, plateforme de formation à distance, billetterie, progiciel commun), les réseaux, sans fil compris, les postes et les données ;
  - **tous les publics** : 480 collaborateurs permanents, **260 vacataires**, **1 100 étudiants, 1 400 apprentis et 6 000 stagiaires** par an, **exposants et congressistes** des 120 manifestations, entreprises utilisatrices des services en ligne ;
  - les **prestataires** : l'ESN infogérante, les éditeurs, la société d'archivage.

*Principes et organisation* (item 3)

**Principes** :
- approche par les risques ;
- **comptes nominatifs** et **moindre privilège**, sans compte ni carte partagés ;
- **cycle de vie des comptes** : ouverture et fermeture liées à l'arrivée et au départ, y compris pour les vacataires et les stagiaires ;
- **cloisonnement** des publics : les visiteurs ne partagent pas le réseau des équipes, en principe ;
- **sauvegardes protégées** et restauration éprouvée ;
- **exigences de sécurité écrites** pour chaque prestataire ;
- **signalement et gestion des incidents** selon une procédure commune ;
- **sensibilisation** de tous les publics ;
- sécurité et protection des données dès la conception des projets (F15 § 4).

**Organisation** :

| Acteur | Rôle |
|---|---|
| Directrice générale, Mme VALMESSAC | signe la politique, la présente au bureau, arbitre les moyens et accepte les risques résiduels |
| Bureau | est informé chaque année de l'état de la sécurité |
| Directeur (directrice) de la performance et du numérique | porte la politique et en suit les indicateurs |
| Responsable de la sécurité du SI, **à désigner** | pilote l'analyse des risques, les incidents et la sensibilisation ; rattaché(e) au directeur (à la directrice) de la performance et du numérique, et indépendant(e) de l'exploitation confiée à l'ESN ; poste à temps plein ou partagé, mais réel, au lieu de 20 % d'un ingénieur |
| DSI, M. ORDALIER | applique la politique dans les projets, les accès et les relations avec l'ESN |
| Personne chargée de la protection des données, Mme TESSERVAL | veille aux données personnelles (registre, analyses d'impact) ; rôle distinct de celui du responsable de la sécurité |
| Directions métiers (appui aux entreprises, formation, parc) | propriétaires de leurs applications et responsables des comptes de leurs publics |
| ESN infogérante | applique les exigences de sécurité de la chambre, écrites, et rend compte |
| Utilisateurs | respectent la charte et signalent tout incident |

*Quatre mesures et leurs indicateurs d'efficacité* (items 4 et 5)

| Risque (niveau) | Mesure | Indicateur d'efficacité |
|---|---|---|
| R1 – Prise de contrôle de comptes par hameçonnage (élevé) | **double authentification** pour tous les comptes de messagerie et du portail, collaborateurs et vacataires compris ; sensibilisation annuelle à l'hameçonnage | part des comptes protégés par double authentification (20 % en 2028) |
| R2 – Rançongiciel sur les applications hébergées (élevé) | **sauvegardes isolées** du réseau des salles d'hébergement, dont une copie hors ligne ; **exercice de restauration** des applications critiques chaque semestre, avec l'ESN | part des exercices de restauration réussis dans le délai fixé (aucun exercice depuis 2021) |
| R3 – Accès frauduleux au service des documents pour l'export (élevé) | **comptes nominatifs** des salariés des entreprises, gérés par un référent de chaque entreprise, avec double authentification ; **carte de signature personnelle** pour chaque agent | part des demandes déposées par un compte nominatif (480 entreprises sur 1 200 partagent un identifiant) |
| R5 – Comptes non fermés sur la plateforme de formation à distance (moyen) | **fermeture automatique** des comptes à la fin de chaque mission ou formation, à partir des listes des directions ; revue trimestrielle des comptes ouverts | nombre de comptes d'anciens vacataires et stagiaires encore actifs (900 en 2028) |

Une copie qui choisit **R4** à la place de R5 est acceptée : réseau sans fil des visiteurs **séparé** de celui des équipes du parc, codes d'accès propres à chaque manifestation, en principe ; indicateur : part des manifestations dont les exposants et congressistes disposent d'un accès séparé.

L'indicateur détaillé attendu (item 5) peut être l'un des quatre suivants :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des comptes protégés par double authentification | nombre de comptes de messagerie et du portail, collaborateurs et vacataires compris, protégés par double authentification / nombre total de ces comptes × 100 | inventaire des comptes tenu par la DSI avec l'ESN infogérante | mensuelle | 100 % à la fin de 2029, contre 20 % en 2028 | processus |
| Part des exercices de restauration réussis | nombre d'exercices de restauration d'une application critique réussis dans le délai fixé / nombre d'exercices prévus × 100 | comptes rendus des exercices conduits par la DSI et l'ESN infogérante | semestrielle | 100 % dès 2030 | processus |
| Part des demandes de documents pour l'export déposées par un compte nominatif | nombre de demandes déposées par un compte nominatif protégé par double authentification / nombre total de demandes déposées × 100 | journal du service en ligne des documents pour l'export | trimestrielle | 100 % à la fin de 2030 | client |
| Nombre de comptes d'anciens vacataires et stagiaires encore actifs | nombre de comptes de la plateforme de formation à distance encore ouverts plus de 30 jours après la fin de la mission ou de la formation | revue trimestrielle des comptes par la DSI et la direction de la formation | trimestrielle | 0 à la fin de 2029, contre 900 en 2028 | processus |

*Charte et sensibilisation adaptées aux publics externes* (item 6)

- **Une charte unique**, déclinée en versions courtes selon les publics :
  - pour les **collaborateurs**, la charte complète, signée à l'arrivée ;
  - pour les **vacataires**, une version courte acceptée avant l'ouverture du compte, à chaque mission (usage de la messagerie et de la plateforme, données des apprenants, fin de l'accès en fin de mission) ;
  - pour les **étudiants, apprentis et stagiaires**, des règles d'usage acceptées à la première connexion à la plateforme et rappelées dans le livret d'accueil ;
  - pour les **exposants et congressistes**, des **conditions d'usage du réseau sans fil** acceptées à la connexion, avec un accès propre à chaque manifestation, au lieu d'un mot de passe unique affiché dans les halls.
- **Une sensibilisation adaptée** :
  - pour les collaborateurs et les vacataires, un module court et annuel (hameçonnage, mots de passe, signalement), obligatoire avant toute ouverture de compte de vacataire, avec une cible de **90 %** au lieu de **30 %** ;
  - pour les apprenants, une séance d'accueil ;
  - pour les exposants, des messages dans les halls ;
  - pour les **entreprises**, une information régulière : la chambre ne réclame jamais de paiement par un lien, et voici comment reconnaître et signaler un faux courriel.

**Réponses tolérées**
- Politique présentée selon une autre trame, si les objectifs, le périmètre avec les publics, les principes, l'organisation, les quatre mesures et la charte y figurent.
- Autres mesures justifiées et rattachées à un risque : procédure commune de gestion des incidents, exigences de sécurité écrites pour l'ESN, seconde liaison pour Tréfanges (R6), si le choix d'un risque faible est justifié.
- Responsable de la sécurité rattaché à la directrice générale, ou mutualisé avec d'autres organisations, s'il reste indépendant de l'exploitation.
- Indicateurs différents, s'ils mesurent l'efficacité de la mesure et non sa seule réalisation : nombre de comptes compromis par hameçonnage dans l'année, délai moyen de fermeture d'un compte après la fin d'une mission.

**Erreurs fréquentes**
- *Politique de sécurité réduite à une charte ou à une liste d'outils techniques* (`ET-27`, `ET-01`).
- *Périmètre limité aux collaborateurs permanents*, publics externes oubliés alors qu'ils sont au cœur du risque (`JUR-T08`).
- *Confusion entre norme, guide, méthode et solution* : ISO/IEC 27001 est une norme d'exigences, ISO/IEC 27002 un guide de mesures, EBIOS Risk Manager une méthode (`JUR-S06`).
- *Objectifs CID oubliés* ou réduits à la confidentialité (`JUR-S01`).
- *Responsable de la sécurité confié à l'ESN* ou confondu avec la personne chargée de la protection des données (`ET-15`, `ET-29`).
- *Mesures techniques détaillées* (paramétrage, architecture, test technique de sécurité) ou *démarche de certification* — hors programme (`JUR-T12`).
- *Indicateur de réalisation* (« politique rédigée ») à la place d'un indicateur d'efficacité, ou indicateur incomplet (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI | CID et traçabilité, objectifs, périmètre, principes, organisation, charte ; acteurs et responsable de la sécurité | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, engagement de la direction, amélioration continue, en principe, sans certification | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27002:2022 | guide de mise en œuvre des 93 mesures, en quatre thèmes | `iso_27002_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | méthode d'appréciation des risques numériques, écosystème, citée sans ateliers détaillés | `ebios_rm_1_5` ; F12 § 2 | en vigueur (version 1.5, 2024) |
| Identités, sauvegardes, indicateurs d'efficacité | double authentification, cycle de vie des comptes, restauration éprouvée, indicateurs associés aux mesures | F12 § 3 et § 4 | notion de cours |
| RGPD | protection des données dès la conception, rôle de la personne chargée de la protection des données | `rgpd` ; F15 § 1 et § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – La plateforme de données de durabilité des PME (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données de durabilité ; rôle du SI et de la DSI ; statut des groupes clients fourni par l'énoncé ; norme volontaire et plafond d'information dans la chaîne de valeur). Limites : aucun calcul d'émissions ; aucun code d'exigence ni aucun point de données des ESRS ; aucun assujettissement à déterminer ; aucune vérification de l'état de durabilité ; aucun chiffrage du projet.

**Annexes mobilisées** : annexe 3.5 (demande des groupes P, Q et R, enquête auprès de 200 PME, témoignages, projet de la direction de l'appui aux entreprises), annexe 3.6 (CSRD, ESRS, VSME, RGPD) et annexe 1.1 (46 000 entreprises du territoire, appui aux entreprises, troisième objectif d'« Entreprendre 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Exigences présentées : l'état de durabilité des groupes, fondé sur la double matérialité et couvrant la chaîne de valeur, s'appuie sur des données de leurs fournisseurs qui doivent être complètes, exactes, comparables (définitions, période, périmètre), traçables jusqu'à leur source et vérifiables ; le SI les collecte à la source, sur des définitions communes, les contrôle, les horodate et les conserve ; la DSI est architecte de la collecte et garante de la qualité et de la traçabilité, la responsabilité des données restant au métier | 0,5 |
| 2 | Données et preuves : grille commune unique, définitions, unités, période, périmètre, méthode (mesure ou estimation), saisie unique réutilisée pour les trois groupes ; justificatif rattaché à chaque donnée chiffrée, estimation signalée avec sa méthode, durée de conservation fixée | 0,5 |
| 3 | Contrôles et traçabilité : contrôles automatiques à la saisie (complétude, unités, vraisemblance, écart avec l'année précédente à justifier, justificatif manquant) ; la chambre contrôle la présence et la cohérence, elle ne « garantit » pas les chiffres et ne vérifie pas d'état de durabilité, la PME restant responsable ; auteur, date et version de chaque donnée, correction par nouvelle version motivée, groupes qui l'ont consultée avertis, journal des consultations | 0,5 |
| 4 | Accès des groupes clients : accès décidé par la PME, groupe par groupe et donnée par donnée, révocable ; un groupe ne voit que ses fournisseurs qui l'ont autorisé, aucun concurrent n'accède aux données d'une PME ; comptes nominatifs et double authentification ; RGPD pour les comptes des utilisateurs ; aucun autre usage des données par la chambre sans accord | 0,5 |
| 5 | Place de la norme volontaire VSME : base de la grille commune, langage reconnu par les groupes, application volontaire par des PME hors du champ de la directive ; plafond d'information : les groupes ne peuvent exiger de PME de 1 000 salariés au plus d'autres informations que celles de la norme, d'où la réponse au chaudronnier (les questions au-delà sont facultatives) ; ni ESRS, ni état de durabilité de la chambre ou des PME | 0,5 |
| 6 | Deux indicateurs complets (formule, source, fréquence, cible, axe) qui portent sur la plateforme ; 0,5 par indicateur complet | 1 |

Une exigence générique, sans lien avec un constat de l'annexe 3.5, vaut au plus la moitié de l'item de son domaine ; un indicateur auquel manque l'un des cinq éléments ne compte pas.

**Réponse attendue**

*Exigences de collecte, de traçabilité et de fiabilité, et rôle du SI et de la DSI* (item 1)

Les groupes P, Q et R publient un **état de durabilité** conforme aux ESRS, fondé sur la **double matérialité** et couvrant leur **chaîne de valeur** (annexe 3.6 ; fiche commune § 1). Ils ont donc besoin de données de leurs fournisseurs qui soient :
- **complètes** et **exactes** ;
- **comparables** : même définition, même période, même périmètre ;
- **traçables** jusqu'à leur source (qui, quand, à partir de quel justificatif, mesurée ou estimée) ;
- **vérifiables**, puisque leur état de durabilité fait l'objet d'une vérification.

Le **système d'information** collecte les données **à la source** plutôt que par ressaisie, sur un **référentiel de définitions** commun ; il les **contrôle**, les **horodate**, garde leurs **versions** et leurs justificatifs, et en **protège l'accès**. La **DSI** est l'**architecte de la collecte** et la **garante de la qualité et de la traçabilité** des données (F14 § 2) : ici, la DSI de la chambre conçoit ou fait concevoir la plateforme. La **responsabilité des données** reste au métier : la direction de l'appui aux entreprises porte le projet, et chaque PME répond de ses propres chiffres. La situation actuelle est l'inverse de ces exigences : **80 %** des PME répondent sur **tableur**, **60 %** des données sont des **estimations sans justificatif**, **35 %** des PME ont donné des chiffres différents à deux groupes.

*Les exigences de la plateforme* (items 2 à 4)

| Domaine | Exigence | Constat de l'annexe 3.5 auquel elle répond |
|---|---|---|
| **Données** (item 2) | **une grille commune unique**, fondée sur la norme volontaire VSME, avec pour chaque donnée sa **définition**, son **unité**, sa **période** (l'exercice), son **périmètre** et sa **méthode** (mesurée ou estimée) ; **saisie une seule fois par an**, puis réutilisée pour les trois groupes grâce à une table de correspondance avec leurs questionnaires | trois questionnaires (120, 80 et 150 questions) aux définitions et aux dates différentes ; consommation d'énergie de 2028 différente dans les trois questionnaires ; 6 jours par an et par PME |
| **Preuves** (item 2) | **justificatif rattaché** à chaque donnée chiffrée (factures d'énergie, registres, attestations) ; à défaut, **estimation signalée** comme telle avec sa méthode ; justificatifs conservés pendant une durée fixée | 60 % des données estimées sans justificatif ; 15 PME refusées par le groupe Q ; « une estimation sans justificatif ne nous sert à rien » |
| **Contrôles** (item 3) | **contrôles automatiques à la saisie** : complétude, unités, plages de vraisemblance, cohérence entre données, écart important avec l'année précédente à commenter, alerte si le justificatif manque ; la chambre contrôle la **présence** et la **cohérence**, mais ne « garantit » pas les chiffres : la PME en reste responsable, et la vérification de l'état de durabilité reste l'affaire des groupes et de leur vérificateur, qui peuvent consulter les justificatifs autorisés | chiffres différents d'un client à l'autre (35 % des PME) ; souhait des groupes que la chambre « garantisse » les chiffres |
| **Traçabilité** (item 3) | pour chaque donnée, **auteur, date et version** ; toute correction crée une **nouvelle version motivée**, sans effacer l'ancienne ; les groupes qui avaient consulté la donnée sont **avertis** ; **journal des consultations** | question ouverte : « que faire quand une PME corrige une donnée déjà consultée » ; besoin du groupe P de « montrer d'où viennent les chiffres » |
| **Accès des groupes clients** (item 4) | **la PME décide** quels groupes accèdent, à quelles données, pour quelle durée, et peut **retirer** son accord ; un groupe ne voit que les fournisseurs qui l'y ont autorisé ; **aucun concurrent** n'accède aux données d'une PME ; comptes nominatifs avec double authentification ; données des utilisateurs protégées par le RGPD (finalité, durée, sécurité) ; **aucun autre usage** des données par la chambre (par exemple des études du tissu économique) sans l'accord des PME | crainte du chaudronnier que ses concurrents voient ses chiffres ; données qui appartiennent à la PME |

*La place de la norme volontaire VSME* (item 5)

- La **norme volontaire VSME** est la **base de la grille commune** : c'est un langage reconnu, que des PME qui ne sont pas tenues de publier un état de durabilité peuvent appliquer volontairement pour répondre à leurs clients (annexe 3.6). La plateforme aide les PME à la renseigner ; elle n'en fait pas un état de durabilité au sens de la directive.
- Le **plafond d'information dans la chaîne de valeur** donne aux PME un argument : les groupes, qui publient un état de durabilité, ne peuvent exiger d'une entreprise de leur chaîne de valeur de **1 000 salariés au plus** d'autres informations que celles prévues par la norme volontaire, et l'entreprise ainsi protégée peut refuser de communiquer davantage. Réponse au chaudronnier de **120 salariés** : il **n'est pas tenu** de répondre aux questions du groupe R qui vont au-delà de la norme volontaire au titre de son état de durabilité ; la plateforme lui fournit l'ensemble prévu par la norme, et il reste libre de transmettre davantage.
- La norme volontaire n'est **pas les ESRS**, que seuls les groupes appliquent ; la chambre **ne publie aucun état de durabilité**, et aucun assujettissement n'est à déterminer.

*Deux indicateurs de suivi de la plateforme* (item 6)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des données de la grille appuyées par un justificatif | nombre de données chiffrées saisies avec un justificatif déposé / nombre total de données chiffrées saisies × 100 | journal des saisies de la plateforme | annuelle, à la clôture de chaque campagne de saisie | 80 % en 2031, contre au plus 40 % selon l'enquête de 2029 | gouvernance |
| Part des questionnaires des groupes remplis à partir de la plateforme | nombre de questionnaires des groupes P, Q et R reçus par les PME inscrites et remplis à partir des données de la plateforme / nombre total de questionnaires de ces groupes reçus par les PME inscrites × 100 | journal des accès des groupes à la plateforme et déclaration annuelle des PME inscrites | annuelle | 90 % en 2031 | client |

**Réponses tolérées**
- Autres exigences justifiées par l'annexe : assistance aux PME pour la première saisie, modèles de justificatifs, export dans le format de chaque groupe.
- Autres indicateurs complets : temps moyen consacré par une PME inscrite aux questionnaires de ses clients (6 jours en 2029, cible de 2 jours en 2031, axe client) ; part des PME inscrites dont les données transmises à deux groupes sont identiques (cible 100 %, axe gouvernance) ; nombre de PME inscrites (300 en 2030, 800 en 2031).
- Axe environnement ou social retenu pour un indicateur, s'il est justifié par l'objet des données.
- Plafond présenté sans le chiffre de 1 000 salariés, si son principe est juste.

**Erreurs fréquentes**
- *Assujettissement de la chambre ou des PME calculé*, ou chambre présentée comme publiant un état de durabilité, contre la position « ne pas faire calculer l'assujettissement » (fiche commune CSRD § 5).
- *Codes d'exigences ou points de données des ESRS* cités, ou calcul d'émissions proposé — non attendus.
- *Rôle de la chambre confondu avec celui du vérificateur* de l'état de durabilité : elle contrôle la cohérence, elle ne « garantit » ni ne vérifie (`ET-17`).
- *Norme volontaire VSME confondue avec les ESRS*, ou présentée comme obligatoire pour les PME.
- *Exigences génériques* sans lien avec les constats de l'annexe, ou accès des groupes ouvert sans l'accord de la PME (`JUR-T01`).
- *Indicateur incomplet* (sans formule, source, fréquence, cible ou axe) ou portant sur le SI de la chambre plutôt que sur la plateforme (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | état de durabilité des groupes clients, double matérialité, chaîne de valeur ; champ fourni par l'énoncé, assujettissement non déterminé | `csrd` ; `csrd_omnibus` ; fiche commune § 1, § 3 et § 5 | en vigueur ; directive (UE) 2026/470 non transposée en France au 31/12/2026 |
| ESRS révisées | normes transversales et thématiques, sans codes d'exigences | `esrs_2026` ; fiche commune § 2 et § 5 | exercices ouverts à compter du 01/01/2027, option pour 2026 |
| Norme volontaire VSME | norme volontaire pour les entreprises non tenues de publier, plafond d'information dans la chaîne de valeur | `vsme` ; fiche commune § 2 | en vigueur |
| Données de durabilité et SI | DSI architecte de la collecte et garante de la qualité et de la traçabilité | F14 § 2 | notion de cours |
| RGPD | comptes des utilisateurs de la plateforme : finalité, durée, sécurité | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |
