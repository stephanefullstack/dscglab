# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 75 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1, définition, démarche et livrables ; § 4, impact des risques SI sur les états financiers ; § 5, note de synthèse), F12 sécurité et résilience (§ 1, CID et PSSI ; § 2, référentiels ; § 3, architecture de confiance, Zero Trust, IAM et MFA ; § 4, analyse d'impact sur l'activité, PCA, ISO 22301 ; § 5, menaces), F14 numérique responsable (§ 2, loi REEN et RGESN ; § 3, Green IT, IT for green et sobriété ; § 4, indicateurs), F15 RGPD opérationnel (§ 6, violation de données), F02 gouvernance et référentiels (§ 3, COBIT 2019 ; norme, référentiel et solution), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la projection numérique | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ; `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 La panne du 23 octobre 2027 et les référentiels de maîtrise des risques | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3,5 |
| 3.3 La politique de cybersécurité et l'architecture de confiance des cinémas | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 4 |
| 3.4 Une gouvernance du système d'information orientée RSE et ses indicateurs | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre plus responsable le système d'information des cinémas** |  | **13** |

Répartition indicative : connaissances (audit du SI, analyse d'impact sur l'activité, nature des référentiels, politique de sécurité, Zero Trust : items 3.1 a-1, 3.2 a-1, 3.2 b-3, 3.3 a-3 et 3.3 b-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – L'audit de la projection numérique (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » ; `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ». Limites : aucune norme technique de la projection ; aucune écriture, aucune règle comptable, aucun audit légal ; ni audit des licences, ni audit des recettes, ni fiches de constat détaillées.

**Annexes mobilisées** : annexe 3.1 (demande du comité stratégique, mission, constats de la prise de connaissance) et annexe 1.1 (150 salles, treize cinémas historiques et cinq rachetés, environ 250 000 séances, organigramme, comité stratégique).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations) ; objectifs déclinés en performance, conformité et gouvernance, appliqués à la projection ; périmètre (dix-huit cinémas, 150 serveurs, chaîne des films et des clés, maintenance, accès) | 0,5 |
| a-2 | Démarche en étapes (cadrage et lettre de mission, prise de connaissance, analyse des risques, programme de travail, travaux dans les cinémas, restitution, suivi), livrables et échéancier tenus entre décembre 2027 et avril 2028 ; adaptation à une équipe sans spécialiste de la projection | 0,5 |
| b-1 | Diagnostic de trois constats prioritaires, chacun avec son risque, sa recommandation, sa priorité et son échéance, appuyés sur les chiffres de l'annexe | 0,5 |
| b-2 | Note de synthèse adressée au comité stratégique, bornée à 15 lignes, hiérarchisée : appréciation globale, constats prioritaires et recommandations, suite de la mission | 0,5 |

**Réponse attendue**

*3.1 a) – Objectifs, périmètre et démarche de la mission*

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel ou de critères définis à l'avance (règles internes, contrats, bonnes pratiques), la gouvernance, la performance, la sécurité et la conformité d'une partie du SI, et qui formule des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne**, demandé par le comité stratégique et conduit par un service rattaché à la présidente, ce qui en garantit l'indépendance vis-à-vis de l'exploitation et de la DSI.

**Objectifs** (a-1) :
- *Performance* : la projection rend-elle le service attendu ? Taux de séances annulées et leurs causes (300 séances en 2026, dont 120 faute de clé et 180 après une panne), délais d'intervention (30 heures en moyenne), coût de la maintenance (environ 180 k€ en 2026) au regard du service obtenu, âge et homogénéité du parc.
- *Conformité* : la projection respecte-t-elle les règles et les engagements qui s'imposent à elle ? Contrat de maintenance (contenu, exécution, contrôle des factures), demandes des distributeurs sur les disques et les clés de diffusion, règles de sécurité de base (mots de passe, mises à jour, accès du prestataire). Comme il n'existe presque aucune règle écrite, les critères sont à faire valider par le comité stratégique dans la lettre de mission.
- *Gouvernance* : qui décide, qui exécute, qui contrôle ? Aucun responsable au siège, des achats décidés par chaque directeur de cinéma, une frontière floue entre la DSI et l'exploitation.

**Périmètre** (a-1) : les dix-huit cinémas, historiques et rachetés ; les 150 serveurs de projection et leur environnement (projecteurs pour les pannes) ; le processus de bout en bout, de la réception des fichiers des films et des clés de diffusion à la fin de l'exploitation du film (renvoi ou effacement des disques) ; la maintenance (SCÉNOVALD Maintenance et les dépannages des cinémas rachetés) ; les accès aux serveurs. Hors périmètre : la programmation des films, les recettes et les déclarations aux distributeurs.

**Démarche** (a-2) :

| Étape | Contenu appliqué | Livrable | Échéance |
|---|---|---|---|
| Cadrage | demande du comité du 28 septembre 2027 traduite en lettre de mission : objectifs, périmètre, critères, équipe, calendrier ; à compléter à la séance du 13 décembre par la validation des critères et par l'appui d'une compétence de la projection (un projectionniste-technicien expérimenté d'un autre cinéma que celui audité, ou un expert extérieur) et de la RSSI pour les accès | lettre de mission | octobre 2027 (à formaliser si elle n'existe pas), complétée le 13 décembre 2027 |
| Prise de connaissance | entretiens au siège et dans six cinémas, contrat de maintenance, factures (fait) | note de synthèse des premiers constats | 13 décembre 2027 |
| Analyse des risques | risques par étape du processus (réception, chargement des clés, projection, maintenance, accès, fin d'exploitation), classés par probabilité et gravité | cartographie des risques | décembre 2027 |
| Programme de travail | points de contrôle : inventaire, suivi des clés, exécution du contrat, mots de passe et mises à jour, sort des disques ; nature des diligences : entretiens, revue documentaire, observation en cabine, sondage sur les séances annulées et sur les serveurs | programme de travail | janvier 2028 |
| Travaux dans les cinémas | visite d'un échantillon de cinémas, dont des cinémas rachetés, les jours d'affluence compris | dossier de travail, constats validés avec les cinémas | janvier à mars 2028 |
| Restitution et suivi | rapport et plan d'action (responsable, échéance), audit de suivi | rapport, plan d'action | avril 2028, puis fin 2028 |

L'équipe, venue de la comptabilité et du contrôle de gestion, sait sonder et rapprocher (factures, séances annulées, contrat), mais ne peut pas juger seule une situation technique : l'appui d'une compétence de la projection est une condition de réussite, à choisir pour ne pas auditer son propre cinéma.

*3.1 b) – Le diagnostic et la note de synthèse*

**Le diagnostic** (b-1) :

| Constat | Risque | Recommandation | Priorité | Échéance |
|---|---|---|---|---|
| **Personne ne pilote la projection** : aucun responsable au siège, aucun inventaire des 150 serveurs (trois fabricants, sept versions), achats décidés par chaque directeur de cinéma (deux serveurs achetés en 2026 sans le siège) | pannes répétées faute de renouvellement planifié, dépenses et choix incohérents, aucune décision possible sur des faits | désigner un responsable de la projection au siège, rattaché à l'exploitation et travaillant avec la DSI ; tenir un inventaire commun ; décider les achats de serveurs au siège | 1 | premier trimestre 2028 |
| **Un service dégradé et mal suivi** : 300 séances annulées en 2026 et environ 7 500 spectateurs remboursés ou replacés, dont 40 séances aux heures de pointe ; 80 des 120 clés manquantes étaient arrivées mais non chargées ; intervention en 30 heures, contrat sans délai, sans indicateur ni rapport, factures payées sur le seul visa du directeur | séances perdues aux moments qui comptent, image auprès des spectateurs et des distributeurs, coût de maintenance payé sans contrepartie mesurée | procédure commune de réception et de chargement des clés (adresse commune, liste des clés attendues, vérification deux jours avant la première séance) ; contrat de maintenance unique pour les dix-huit cinémas avec délais d'intervention, y compris le week-end, rapport mensuel et indicateurs ; contrôle des factures par le responsable de la projection | 1 | deuxième trimestre 2028 |
| **Une sécurité et des engagements non tenus** : 10 serveurs sur 30 examinés gardent le mot de passe d'origine ; 45 serveurs sans mise à jour depuis plus de trois ans ; disques de films sortis depuis plus de six mois en cabine dans quatre cinémas sur six | prise de contrôle d'un serveur et séances bloquées ; copie d'un film non sorti ou encore exploité ; perte de confiance des distributeurs | changer tout de suite les mots de passe d'origine ; plan de mises à jour suivi par le responsable de la projection ; renvoi ou effacement des disques à la fin de l'exploitation, tracé | 1 pour les mots de passe, 2 pour le reste | janvier 2028, puis deuxième trimestre 2028 |

**La note de synthèse** (b-2) :

<!-- note -->
À : comité stratégique, séance du 13 décembre 2027. Objet : audit de la projection numérique, premiers constats.
Appréciation : la projection fonctionne, mais elle n'est ni pilotée, ni suivie, ni protégée.
1. Gouvernance : aucun responsable au siège, aucun inventaire des 150 serveurs, achats décidés par chaque cinéma. Nommer un responsable de la projection et tenir un inventaire commun (1er trimestre 2028).
2. Performance : 300 séances annulées en 2026, 7 500 spectateurs touchés, dont 40 séances aux heures de pointe ; deux clés manquantes sur trois étaient arrivées mais non chargées ; dépannage en 30 heures, contrat sans engagement. Procédure commune des clés, contrat unique avec délais et rapports (2e trimestre 2028).
3. Sécurité et engagements : un tiers des serveurs examinés gardent le mot de passe d'origine, 45 serveurs sans mise à jour depuis trois ans, disques de films non rendus. Changer les mots de passe en janvier, planifier les mises à jour, renvoyer ou effacer les disques.
Suite : travaux dans les cinémas de janvier à mars 2028, avec l'appui d'un projectionniste d'un autre cinéma ; rapport en avril 2028.
<!-- /note -->

**Réponses tolérées**
- Objectifs ou critères formulés autrement (disponibilité, sécurité, efficience), si la performance, la conformité et la gouvernance sont toutes trois couvertes et appliquées à la projection.
- Démarche en cinq à sept étapes, ou appui d'un prestataire extérieur spécialisé, si le défaut de compétence de l'équipe est traité et l'échéance d'avril 2028 tenue.
- Autre choix de constats prioritaires : l'âge du parc (60 serveurs installés entre 2012 et 2016) ; les cinémas rachetés sans contrat de maintenance ; le partage flou des rôles entre la DSI et l'exploitation, présenté comme un constat distinct.
- Note légèrement plus longue, si elle reste hiérarchisée, adressée au comité et sans dépasser nettement 15 lignes.

**Erreurs fréquentes**
- *Méthodologie sans périmètre, sans livrables ou sans échéancier* (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers les recettes et les écritures (`ET-34`).
- *Constat sans risque ni recommandation*, ou recommandations non hiérarchisées et sans échéance (`JUR-T03`).
- *Note de synthèse qui recopie l'annexe*, sans appréciation globale ni destinataire (`JUR-S07`).
- *Taux d'annulation jugé négligeable (une pour mille) sans voir sa concentration aux heures de pointe ni que deux tiers des clés manquantes étaient arrivées* (`JUR-T08`).
- *Exposé technique des normes de la projection numérique* — non attendu (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche, livrables, échéancier | F10 § 1.1 et § 1.2 | notion de cours |
| Diagnostic et note de synthèse | constat, risque, recommandation, priorité, échéance ; note bornée et hiérarchisée | F10 § 1.2 et § 5 | notion de cours |

---

### 3.2 – La panne du 23 octobre 2027 et les référentiels de maîtrise des risques (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. ». Limites : aucune écriture, aucune règle comptable, aucun audit légal ; aucun plan de continuité détaillé ni aucune durée maximale d'interruption à chiffrer ; aucune démarche de certification ; aucune analyse des clauses du futur contrat de la billetterie unique.

**Annexes mobilisées** : annexe 3.2 (récit de la panne, note du directeur administratif et financier), annexe 3.5 (ISO/IEC 27001:2022, ISO 22301:2019, COBIT 2019, RGPD) et annexe 1.1 (billetterie de 54 M€, 35 % des billets vendus en ligne ou sur borne, quatre logiciels de billetterie, projet GUICHÈNE, dépenses du SI de 2,3 M€).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (processus critiques, impacts d'une interruption dans le temps, durée tolérable, priorités) ; processus touchés le 23 octobre (vente en ligne et en caisse, contrôle d'accès, gestion des places, relation avec les spectateurs, rapprochement et clôture) | 0,5 |
| a-2 | Continuité de service : un seul serveur, un prestataire absent le week-end, aucun mode dégradé ni procédure, des places bloquées et un contrôle d'accès impossible, une indisponibilité qui touche les dix-huit cinémas | 0,5 |
| a-3 | États financiers : recettes perdues et pertes directes (environ 160 k€ de sommes données), remboursements qui ne sont pas des pertes, invitations qui réduisent des recettes futures, écarts de rapprochement et clôture retardée qui atteignent l'exhaustivité et l'exactitude des ventes et de la trésorerie | 0,5 |
| a-4 | Ce que change GUICHÈNE (concentration de tous les canaux, de la caisse comprise, sur une seule application ; objectif de 60 % en ligne ou sur borne) ; conclusion : la vente est le processus critique, les jours de pointe la période critique, et une analyse d'impact est à mener avant le déploiement | 0,5 |
| b-1 | ISO 22301:2019 : norme d'exigences de la continuité d'activité ; apport appliqué (analyse d'impact, stratégie de continuité de la vente, exercices) | 0,5 |
| b-2 | ISO/IEC 27001:2022 : norme d'exigences de la sécurité de l'information ; apport appliqué (disponibilité et intégrité des ventes, appréciation des risques, mesures sur les fournisseurs) | 0,5 |
| b-3 | COBIT 2019 (référentiel de gouvernance) ou le RGPD (texte réglementaire) avec son apport appliqué ; nature des référentiels distinguée (norme, référentiel, texte, et non solution) | 0,5 |

**Réponse attendue**

*3.2 a) – L'impact de la panne*

L'**analyse d'impact sur l'activité** (en anglais *business impact analysis*) identifie les processus critiques d'une organisation et mesure, dans le temps, les conséquences de leur interruption (financières, commerciales, d'image, réglementaires) ; elle en déduit la durée d'interruption tolérable de chaque processus et les priorités de reprise, qui fondent ensuite le plan de continuité (F12 § 4). CINÉMAS ALVERDAN n'en a jamais réalisé (annexe 3.2 B).

**Impact sur les processus** (a-1) :
- *Vente* : la vente en ligne s'arrête de 14 h à 18 h, au moment où elle devait porter l'essentiel de la journée (25 000 billets déjà vendus à 14 h, 60 000 spectateurs attendus) ; la vente en caisse, débordée, laisse repartir des familles après plus d'une heure d'attente.
- *Gestion des places* : les places des paniers interrompus restent bloquées ; 35 séances sont affichées complètes alors qu'environ la moitié des fauteuils restent vides : la panne d'un canal fausse l'état des autres.
- *Contrôle d'accès* : les billets électroniques ne s'affichent plus ; les équipes laissent entrer sur capture d'écran ou courriel, sans contrôle ; 200 places sont vendues deux fois.
- *Relation avec les spectateurs* : 2 000 invitations, environ 500 remboursements à traiter, une note de l'application tombée de 4,3 à 2,6 sur 5, un écho dans la presse régionale, au moment où « Écrans 2030 » veut reconquérir des spectateurs.
- *Fonctions support* : deux personnes de la comptabilité mobilisées deux semaines ; clôture d'octobre retardée d'une semaine.

**Impact sur la continuité de service** (a-2) : la panne révèle une chaîne sans redondance ni secours. Un seul serveur, loué par l'agence, sans capacité supplémentaire pour un pic connu à l'avance ; un prestataire qui n'intervient qu'en semaine, aux heures de bureau, joint par hasard après deux heures et demie ; aucune procédure de mode dégradé dans les cinémas (vente en caisse prioritaire, libération des places bloquées, contrôle des billets sur une liste des ventes) ; personne au siège chargé de la crise ni de la communication aux spectateurs. Comme le site est relié aux quatre billetteries, une seule défaillance touche les dix-huit cinémas.

**Impact sur les états financiers** (a-3), en principe et sans écriture :
- *Recettes* : 100 k€ de recettes de billetterie perdues (520 k€ attendus, 420 k€ réalisés), dont environ la moitié serait revenue aux distributeurs, et 30 k€ de confiserie ; s'y ajoutent 10 k€ de renforts et 20 k€ d'invitations, qui réduiront des recettes futures. Les pertes directes s'élèvent à environ **160 k€** pour quatre heures, soit l'ordre de 7 % des dépenses annuelles du SI (2,3 M€) ; l'atteinte à l'image et aux abonnements futurs n'est pas chiffrée.
- *Remboursements* : les 15 k€ de paiements débités sans billet ne sont pas une perte supplémentaire : ce sont des sommes encaissées sans vente, à rendre ; tant qu'ils ne sont pas remboursés, ce sont des dettes envers les spectateurs et non des recettes.
- *Fiabilité des comptes* : les ventes du site, les paiements reçus et les ventes des billetteries ne concordent plus (paiements sans billet, places vendues deux fois, entrées sans contrôle) ; l'**exhaustivité** et l'**exactitude** des recettes et de la trésorerie d'octobre sont atteintes, le rapprochement manuel retarde la clôture d'une semaine et laisse environ 5 k€ d'écarts inexpliqués. Un risque du SI devient ainsi un risque sur la fiabilité des comptes, sur les recettes et sur les sommes reversées aux distributeurs (F10 § 4).

**Ce que change la billetterie unique** (a-4) : en 2028, GUICHÈNE portera toutes les ventes des dix-huit cinémas, en caisse comme sur borne, sur le site et sur l'application ; une panne du même ordre n'arrêterait plus seulement la vente en ligne, mais toute la vente du réseau, la caisse n'ayant qu'un mode de secours limité. Avec 60 % des billets vendus en ligne ou sur borne en 2030, l'impact d'une heure d'interruption grandit encore. Conclusion : la vente, tous canaux confondus, est le processus le plus critique, et les mercredis de sortie et les samedis en sont les périodes critiques ; une analyse d'impact doit être conduite avant le déploiement de GUICHÈNE pour fixer la durée d'interruption tolérable, les modes dégradés et les exigences à porter dans le projet.

*3.2 b) – Trois référentiels pour maîtriser ces risques*

Une **norme** fixe des exigences publiées par un organisme de normalisation, qui peuvent faire l'objet d'une reconnaissance formelle ; un **référentiel de bonnes pratiques** est un cadre que l'on adapte ; un **texte réglementaire** s'impose ; aucun n'est une **solution** technique (F02 § 1 ; F12 § 2).

| Référentiel | Nature | Ce qu'il apporterait à CINÉMAS ALVERDAN, en principe |
|---|---|---|
| **ISO 22301:2019** (b-1) | norme d'exigences d'un système de management de la continuité d'activité | une démarche structurée : analyse d'impact sur l'activité (la vente un samedi, la projection), stratégies de continuité (capacité doublée, mode dégradé des caisses, libération des places), plans écrits, exercices avant les grandes sorties, amélioration après chaque incident ; utile pour préparer GUICHÈNE, sans viser une reconnaissance formelle |
| **ISO/IEC 27001:2022** (b-2) | norme d'exigences d'un système de management de la sécurité de l'information | une appréciation des risques sur la disponibilité et l'intégrité des ventes et des paiements, et le choix de mesures dans l'annexe A, dont la sécurité dans les relations avec les fournisseurs (l'agence, le prestataire de paiement, l'éditeur de GUICHÈNE) et la gestion des incidents |
| **COBIT 2019** (b-3) | référentiel de gouvernance et de management du SI (ISACA) | qui décide et qui rend compte : niveaux de service attendus des prestataires, gestion des incidents et de la continuité (domaine délivrer, servir et soutenir), suivi par des indicateurs ; il comble l'absence de responsable au siège révélée par la panne |

Le **RGPD** est accepté comme troisième réponse (b-3) : texte réglementaire, il rappelle que les comptes des spectateurs et leurs paiements sont des données personnelles à protéger ; une indisponibilité ou une altération de ces données est une violation de données à consigner dans le registre, et à notifier à l'autorité de contrôle si elle présente un risque pour les personnes.

**Réponses tolérées**
- Analyse d'impact présentée sous le sigle BIA, ou analyse des processus présentée par canal de vente, si les trois impacts demandés sont traités.
- Pertes additionnées à 175 k€ en comptant les remboursements, si le candidat précise ensuite que ces 15 k€ sont restitués et non perdus ; pertes nettes de la part des distributeurs (environ 50 k€ de billetterie), si le raisonnement est expliqué.
- Autres référentiels justes : EBIOS Risk Manager, version 1.5 (2024), méthode d'analyse des risques, pour construire les scénarios de défaillance de la vente ; ISO/IEC 27002:2022, guide des mesures ; NIST CSF 2.0, cadre organisé en six fonctions, dont la reprise.
- Tout ensemble de trois référentiels justes (ISO 22301:2019, ISO/IEC 27001:2022, COBIT 2019, RGPD, ou l'un des référentiels tolérés ci-dessus) : chacun vaut 0,5 point s'il est correctement qualifié (norme, référentiel, texte) et appliqué au cas ; l'absence d'ISO 22301 n'est pas pénalisée si la continuité de la vente apparaît dans l'apport de l'un des trois.
- Mention de la durée d'interruption tolérable sans chiffre, ou ordre de grandeur justifié par les quatre heures du 23 octobre, si aucun plan détaillé n'est développé.

**Erreurs fréquentes**
- *Impact réduit au coût de la panne*, sans les processus, la continuité ni la fiabilité des comptes (`JUR-T01`).
- *Remboursements comptés comme une perte*, ou *écritures comptables proposées* — hors sujet.
- *Plan de continuité détaillé avec des durées chiffrées*, non demandé (`JUR-T07`).
- *Norme, référentiel et solution confondus* (« installer ISO 27001 ») ; *COBIT présenté comme un référentiel de sécurité* (`ET-01`, `ET-11`, `JUR-G04`, `JUR-S06`).
- *Démarche de certification décrite* — non attendue.
- *Analyse des clauses du contrat de GUICHÈNE* — hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité | processus critiques, impacts dans le temps, durée tolérable | F12 § 4 | notion de cours |
| Impact des risques SI sur les états financiers | recettes, exhaustivité, exactitude, clôture | F10 § 4 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| COBIT 2019 | gouvernance et management du SI, cinq domaines | `cobit_2019` ; F02 § 3 | en vigueur |
| RGPD | violation de données, registre, notification | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |
| EBIOS Risk Manager | méthode d'analyse des risques (réponse tolérée) | `ebios_rm_1_5` ; F12 § 2 | en vigueur |

---

### 3.3 – La politique de cybersécurité et l'architecture de confiance des cinémas (4 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » ; `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) ». Limites : aucun paramétrage d'équipement, aucune expertise des réseaux, aucun essai technique de sécurité, aucune démarche de certification ; aucune norme de sécurité des paiements à nommer ; ni gestion détaillée des identités, ni plan de continuité.

**Annexes mobilisées** : annexe 3.3 (constats de la RSSI, échelle d'évaluation), annexe 3.1 (mots de passe d'origine, prestataire de projection), annexe 3.5 (ISO/IEC 27001:2022, RGPD) et annexe 1.1 (équipements d'un cinéma, objectif de sécuriser les ventes et les paiements, GUICHÈNE).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux risques formulés comme des événements redoutés, évalués avec l'échelle (probabilité et gravité justifiées par un fait, criticité) | 0,5 |
| a-2 | Troisième risque évalué ; hiérarchie qui en découle (risques prioritaires, risque à traiter) | 0,5 |
| a-3 | Politique de sécurité définie (document approuvé par la direction : objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle) ; deux principes justifiés par les risques | 0,5 |
| a-4 | Deux autres principes justifiés par un risque ou un constat ; l'organisation de la sécurité (RSSI rattachée à la direction, correspondants dans les cinémas, prestataires) est valorisée, qu'elle soit présentée comme un principe ou intégrée à l'un d'eux | 0,5 |
| b-1 | Architecture de confiance et Zero Trust présentés comme un cadre, et non un produit ; zones du réseau d'un cinéma selon la sensibilité | 0,5 |
| b-2 | Échanges autorisés entre zones, limités au nécessaire : Wi-Fi des spectateurs isolé, paiement et projection protégés, accès du prestataire par un point unique | 0,5 |
| b-3 | Authentification adaptée à chaque population (caissiers, prestataires, administrateurs, spectateurs), avec plusieurs facteurs pour les accès sensibles | 0,5 |
| b-4 | Ce qui est chiffré (paiements, connexions à distance, échanges avec le siège et la billetterie, Wi-Fi des bureaux, images et sauvegardes) | 0,5 |

**Réponse attendue**

*3.3 a) – Trois risques évalués et quatre principes*

**Trois risques** (a-1 et a-2), évalués avec l'échelle de l'annexe 3.3 B :

| Événement redouté | Probabilité | Gravité | Criticité |
|---|---|---|---|
| **Une attaque partie du Wi-Fi des spectateurs atteint les caisses, les paiements et les serveurs de projection d'un ou de plusieurs cinémas** | 3 : toutes les causes sont présentes (réseau unique, mot de passe du Wi-Fi affiché et inchangé depuis 2022), et une tentative a eu lieu en juillet 2027 | 3 : ventes et séances interrompues, données de paiement exposées ; le même schéma existe dans les dix-huit cinémas | **9, prioritaire** |
| **Les serveurs de projection des cinémas historiques sont bloqués ou détournés par un tiers qui utilise l'accès à distance du prestataire** | 2 : survenu chez un autre exploitant en 2026 ; une partie des causes est présente (compte unique connu de huit techniciens, aucune trace, mots de passe d'origine) | 3 : séances interrompues dans treize cinémas à la fois | **6, prioritaire** |
| **Des fraudeurs paient avec des cartes volées et des robots accaparent les billets des avant-premières** | 3 : survenu en 2027 (400 paiements frauduleux aboutis, 40 avant-premières visées, 600 spectateurs refoulés) | 2 : pertes de quelques milliers d'euros (environ 5 k€), confiance du prestataire de paiement entamée (menace sur ses frais), spectateurs déçus | **6, prioritaire** |

Les trois risques sont prioritaires ; le premier passe avant les autres parce qu'il touche à la fois la vente, le paiement et la projection, dans tous les cinémas.

**La politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité (confidentialité, intégrité, disponibilité et traçabilité), son périmètre, ses principes, l'organisation et les rôles, les règles et le dispositif de contrôle ; elle se décline en charte d'usage et en procédures (F12 § 1). Pour un cinéma, la **disponibilité** de la vente et de la projection, l'**intégrité** des ventes et la **confidentialité** des données de paiement passent au premier plan ; la **traçabilité** manque aujourd'hui partout (comptes partagés, accès du prestataire sans trace).

**Quatre principes**, déduits de l'analyse (a-3 et a-4) :
1. **Une politique unique, approuvée par la présidente, fondée sur les risques et portée par une organisation claire** : elle s'applique aux dix-huit cinémas, rachetés compris, et à tous les prestataires ; elle remplace les règles d'accès de 2023 appliquées inégalement et l'absence de règles dans les cinémas rachetés ; la RSSI, rattachée à la direction du numérique et des données et déchargée du support, la pilote avec un correspondant dans chaque cinéma ; elle est revue chaque année à partir des incidents.
2. **Cloisonner par niveau de sensibilité** : le paiement, la projection, les bureaux, la vidéoprotection, l'affichage et le Wi-Fi des spectateurs ne partagent plus le même réseau (risques 1 et 2).
3. **Des accès nominatifs, au moindre privilège et tracés** pour tous, caissiers, prestataires et administrateurs : plus de compte partagé aux caisses (annulations de 40 k€ que personne ne peut attribuer), plus de compte unique du prestataire, plus de mot de passe d'origine (risque 2, annexe 3.1).
4. **Protéger la vente en ligne et les spectateurs** : vérification renforcée des paiements, détection et freinage des robots, billets électroniques impossibles à dupliquer ; images de vidéoprotection limitées aux personnes habilitées et conservées une durée définie, toute violation de données consignée dans le registre et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle (risque 3, annexe 3.5).

*Organisation (développement du principe 1)* : la RSSI est rattachée à la direction du numérique et des données, et non au responsable de la DSI, pour garder son indépendance vis-à-vis de l'exploitation informatique ; elle est déchargée du support ; un correspondant sécurité est désigné dans chaque cinéma (directeur ou projectionniste-technicien) ; les équipes de caisse, renouvelées chaque année, sont sensibilisées à leur arrivée.

*3.3 b) – L'architecture de confiance d'un cinéma*

Une **architecture de confiance** organise le système pour qu'aucun accès ne soit accordé par défaut. Le modèle **Zero Trust** en donne le cadre : « ne jamais faire confiance, toujours vérifier » ; être branché sur le réseau du cinéma ne donne aucun droit ; chaque accès est authentifié, autorisé selon le besoin et tracé, et le réseau est découpé pour empêcher une attaque de passer d'un équipement à l'autre. Ce n'est pas un produit que l'on achète, mais une démarche progressive (F12 § 3) (b-1).

**Les zones et les échanges autorisés** (b-1 et b-2) :

| Zone | Équipements | Échanges autorisés |
|---|---|---|
| Vente et paiement | caisses, terminaux de paiement, bornes, serveur de billetterie (puis accès à GUICHÈNE) | vers la billetterie et le prestataire de paiement seulement ; aucun échange avec les autres zones du cinéma, sauf la consultation des ventes en lecture depuis les bureaux |
| Projection | serveurs de projection et projecteurs | réception des fichiers des films et des clés de diffusion par un poste de dépôt dédié ; accès du prestataire par un point d'accès unique, ouvert à la demande par la DSI, pour une durée limitée et tracé ; aucun accès depuis les bureaux ni le Wi-Fi |
| Bureaux | postes du directeur et de l'administration | applications du siège, messagerie et bureautique en ligne, consultation des ventes en lecture, par l'application de billetterie |
| Sûreté | enregistreurs de vidéoprotection | consultation depuis un seul poste désigné, par des personnes habilitées |
| Affichage | écrans d'affichage dynamique | réception des contenus programmés par le siège, rien d'autre |
| Spectateurs | Wi-Fi des spectateurs | accès à internet seulement, totalement séparé des autres zones |
| Administration | comptes et postes de la DSI | seule zone qui peut intervenir sur les autres, depuis des postes dédiés |

**L'authentification** (b-3) :
- *Caissiers* : un identifiant personnel par caissier, avec un moyen rapide adapté aux files d'attente (badge ou code personnel) ; annulations et remboursements validés par un responsable ; comptes créés et fermés à chaque arrivée et départ.
- *Prestataires* : un compte nominatif par technicien de SCÉNOVALD Maintenance, une authentification à plusieurs facteurs, un accès ouvert seulement pendant l'intervention et tracé ; mot de passe d'origine changé sur tous les serveurs.
- *Administrateurs* : comptes d'administration distincts des comptes courants, authentification à plusieurs facteurs, revue régulière des droits.
- *Spectateurs* : vérification renforcée du titulaire de la carte au paiement, vérification qu'un humain est à l'origine d'un achat pour les avant-premières, nombre de billets limité par compte, mots de passe plus robustes et seconde vérification proposée.

**Le chiffrement** (b-4) : les données de paiement, du terminal jusqu'au prestataire de paiement ; les connexions à distance (prestataire, DSI) ; les échanges entre chaque cinéma, le siège et la billetterie (GUICHÈNE comprise) ; le Wi-Fi des bureaux ; les images de vidéoprotection stockées et les sauvegardes. Les billets électroniques portent un code infalsifiable, contrôlé une seule fois à l'entrée.

**Réponses tolérées**
- Autres risques évalués de façon cohérente : fraude en caisse sous un identifiant partagé (probabilité 3, gravité 2, criticité 6) ; images de vidéoprotection divulguées à un tiers (probabilité 2 ou 3, gravité 2, criticité 4 ou 6) ; probabilité 3 pour l'accès du prestataire, si le candidat retient que toutes les causes sont présentes (criticité 9) ; gravité 3 pour la fraude au paiement, si le candidat retient la menace du prestataire de paiement.
- Fraude au paiement et achats par des robots évalués séparément (probabilité 3, gravité 2, criticité 6 chacun) ; gravité 2 pour l'attaque par le Wi-Fi, si le candidat la limite à un cinéma (criticité 6).
- Zones regroupées autrement (vidéoprotection et affichage dans une même zone technique ; bornes dans une zone propre), si le Wi-Fi des spectateurs est isolé et si le paiement et la projection sont protégés.
- Micro-segmentation, accès conditionnel, gestion des identités et des accès cités comme composantes de l'architecture, sans paramétrage.

**Erreurs fréquentes**
- *Risque formulé comme un manque* (« pas de politique de sécurité ») et non comme un événement redouté ; *évaluation qui ne suit pas l'échelle fournie* (`JUR-T08`).
- *PSSI confondue avec la charte informatique* ; *RSSI présentée comme une technicienne subordonnée au DSI* (`ET-27`, `ET-15`).
- *Zero Trust présenté comme un produit à acheter* (`ET-04`, `JUR-S03`).
- *Identification, authentification et autorisation confondues* ; authentification à plusieurs facteurs réduite à un mot de passe complexe (`ET-28`).
- *Paramétrage d'équipements, adresses réseau ou essais techniques* — non attendus (`JUR-T12`).
- *Analyse juridique de la revente de billets ou de la vidéoprotection* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CID et traçabilité, PSSI, RSSI | objectifs, contenu de la politique, rôles | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Architecture de confiance, Zero Trust | cadre, segmentation, authentification à plusieurs facteurs, chiffrement | F12 § 3 | notion de cours |
| RGPD | sécurité des données, durée de conservation, violation de données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – Une gouvernance du système d'information orientée RSE et ses indicateurs (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » ; `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun cadre de durabilité appliqué à la société ; aucun droit de la consommation ni de la concurrence ; aucun référentiel d'accessibilité à citer ; intérêt économique de la tarification dynamique non traité.

**Annexes mobilisées** : annexe 3.4 (note du directeur du patrimoine et des travaux, courrier de l'association CLAIRSÉANCE, commentaire de la présidente), annexe 3.5 (RGESN, loi REEN) et annexe 1.1 (comité de direction, objectif de − 20 % d'énergie, 400 postes et terminaux, bornes dans dix cinémas).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Instance définie (comité du numérique responsable : composition, rattachement au comité de direction, missions, place des spectateurs), intégrée à la gouvernance du SI | 0,5 |
| a-2 | Inclusion et accessibilité : propositions appuyées sur le courrier (application et bornes accessibles, essais avec les personnes concernées, caisse ouverte, mêmes offres et mêmes prix dans tous les canaux) | 0,5 |
| a-3 | Éthique de la tarification dynamique : transparence, équité (plafond, tarifs réduits maintenus), prix qui ne dépend pas de la personne, décision humaine, suivi des effets | 0,5 |
| a-4 | Sobriété distinguée de l'économie d'énergie : besoin questionné (écrans de façade, écrans des couloirs), extinction plutôt que veille, durée de vie des terminaux, écoconception ; levier du numérique sur le chauffage et la climatisation | 0,5 |
| b-1 | Deux indicateurs complets (formule, source, fréquence, cible, axe), dont un sur l'énergie | 0,5 |
| b-2 | Deux autres indicateurs complets, dont un sur la durée de vie ou la fin de vie des équipements | 0,5 |
| b-3 | Valeurs de départ tirées de l'annexe (1 600 MWh, deux heures sur seize, trois ans, réemploi inconnu) et cibles cohérentes avec « Écrans 2030 » ; mesure à créer (sous-compteurs, inventaire), sources réalistes | 0,5 |

**Réponse attendue**

*3.4 a) – Une gouvernance du SI orientée RSE*

Une gouvernance du système d'information **orientée RSE** intègre aux décisions sur le SI leurs effets sociaux (inclusion, accessibilité), éthiques (usage loyal des données et des algorithmes) et environnementaux (sobriété), avec une instance, des règles, des indicateurs et une place pour les parties prenantes ; elle ne se réduit pas à des gestes ajoutés après coup (F14 § 0 et § 3).

**L'instance** (a-1) : un **comité du numérique responsable**, présidé par le directeur (la directrice) du numérique et des données, rattaché au comité de direction, auquel il rend compte chaque trimestre, et au comité stratégique une fois par an. Membres : le responsable de la DSI, la directrice du marketing et de la relation avec les spectateurs, le directeur du patrimoine et des travaux, un directeur de cinéma historique et un directeur de cinéma racheté, la direction des ressources humaines pour la sensibilisation des équipes ; l'association CLAIRSÉANCE et des spectateurs sont invités deux fois par an. Missions : adopter une charte du numérique responsable ; valider les règles d'accessibilité et d'éthique des projets (GUICHÈNE, application, bornes, tarification) ; arbitrer les projets au regard de la sobriété (écrans de façade) ; suivre les indicateurs de la question b dans le tableau de bord du SI ; répondre aux parties prenantes, ce qui n'a pas été fait depuis mars 2027.

**Inclusion et accessibilité** (a-2) :
- Rendre l'application et les bornes accessibles : textes agrandissables et contrastés, compatibilité avec la lecture vocale des téléphones, parcours d'achat raccourci (huit écrans aujourd'hui), bornes accessibles à une personne en fauteuil roulant ; en faire une exigence du paramétrage de GUICHÈNE et des futures bornes, vérifiée par des essais avec des personnes malvoyantes et âgées.
- Garder un accueil humain : au moins une caisse ou un agent d'accueil disponible pendant les heures d'ouverture, et une aide aux bornes.
- Ne pas désavantager les spectateurs sans téléphone : mêmes offres dans tous les canaux (une part des billets des avant-premières vendue en caisse), écart de prix entre la caisse et le site justifié ou supprimé.

**Éthique de la tarification dynamique** (a-3) : si la société la retient, l'instance en fixe les règles avant le lancement :
- *transparence* : règles publiées, prix affiché et expliqué avant l'achat, dans tous les canaux ;
- *équité* : prix plafond pour chaque séance, tarifs réduits et tarifs des abonnés maintenus, baisses de prix aux heures creuses mises en avant ;
- *pas de prix personnalisé* : le prix dépend de la séance et de son remplissage, jamais du profil, de l'historique ou des données d'un spectateur ;
- *décision humaine* : l'outil automatique propose, des personnes désignées valident les règles et peuvent les suspendre ;
- *suivi des effets* : prix moyens payés par les familles et par catégorie de spectateurs, réclamations, revue par l'instance avec l'association.

**Sobriété numérique** (a-4) : la sobriété questionne d'abord le besoin, avant l'efficacité ; elle ne se réduit pas à économiser l'énergie (F14 § 3).
- *Questionner le besoin* : n'installer les trente écrans géants de façade que si l'instance juge leur utilité supérieure à leur impact, et les éteindre à la fermeture ; ne pas diffuser de bandes-annonces dans les couloirs quand aucune séance ne commence.
- *Éteindre plutôt que laisser en veille* : écrans calés sur les horaires d'ouverture (de 10 h à minuit au lieu de 9 h à 1 h) ; serveurs de projection et projecteurs éteints la nuit et dans les salles sans séance (environ 250 MWh de veille par an).
- *Faire durer les équipements* : renouveler les 400 terminaux et postes selon leur état et non tous les trois ans par lots, réemployer ou faire reconditionner par une filière tracée (loi REEN : limitation du renouvellement des terminaux).
- *Écoconcevoir l'application* : RGESN, dont un service utilisable sur des téléphones anciens, ce qui sert aussi l'inclusion.
- *Le numérique au service de l'objectif de − 20 %* (IT for green) : le chauffage, la ventilation et la climatisation pèsent 50 % de l'électricité ; transmettre la programmation des séances à la gestion technique des bâtiments pour ne chauffer et climatiser que les salles où une séance est prévue. Les équipements numériques hors projection ne pèsent qu'environ 8 % : le SI contribue à l'objectif surtout par ce levier.

*3.4 b) – Quatre indicateurs de l'impact environnemental du SI*

Un indicateur d'impact environnemental du SI mesure une grandeur physique liée au numérique (énergie, durée de vie, fin de vie), à partir d'une source fiable, et se compare à une valeur de départ et à une cible ; ici, la mesure est d'abord à construire, puisqu'aucun sous-compteur n'existe (F14 § 4).

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Énergie consommée par les équipements numériques hors projection** (b-1) | somme des consommations mesurées par les sous-compteurs des équipements numériques hors projection des dix-huit cinémas, en MWh | sous-compteurs à installer en 2028, relevés par la gestion technique des bâtiments | mensuelle | − 20 % en 2030 par rapport à la première année mesurée (environ 1 600 MWh estimés en 2026) | environnement |
| **Part des heures d'allumage des écrans d'affichage dynamique hors présence du public** (b-1) | heures d'allumage en dehors des heures d'ouverture au public / heures d'allumage totales × 100 | outil de diffusion des contenus des écrans | mensuelle | 0 % fin 2028 (deux heures sur seize, environ 13 %, en 2026) | environnement |
| **Durée de vie moyenne des terminaux de caisse et des postes de travail** (b-2) | somme des âges des équipements retirés du parc dans l'année / nombre d'équipements retirés | inventaire du parc tenu par la DSI | annuelle | au moins 5 ans en 2029 (3 ans en 2026) | environnement |
| **Taux de réemploi ou de reconditionnement des équipements retirés du parc** (b-2) | (équipements réemployés dans le réseau + équipements reconditionnés par une filière tracée) / équipements retirés du parc × 100 | registre des sorties du parc et justificatifs de la filière | semestrielle | au moins 80 % en 2029 (inconnu en 2026 : les terminaux repris par le fournisseur ne sont pas suivis) | environnement |

Les valeurs de départ (b-3) sont celles de l'annexe 3.4 : environ 1 600 MWh pour les équipements numériques hors projection (une estimation du bureau d'études, à remplacer par une mesure), écrans allumés deux heures sur seize hors présence du public, renouvellement tous les trois ans, devenir des terminaux inconnu. Faire passer la durée de vie de trois à cinq ans réduit d'environ 40 % le nombre de terminaux achetés chaque année (environ 80 au lieu d'environ 130), et donc l'impact de leur fabrication, sans calcul d'empreinte. Les indicateurs entrent dans le tableau de bord du SI suivi par le comité du numérique responsable.

**Réponses tolérées**
- Instance différente (comité RSE du SI présidé par la présidente, ou comité élargi à tous les sujets de RSE), si sa composition, son rattachement et ses missions sont précisés et si les parties prenantes y ont une place.
- Refus de la tarification dynamique pour des raisons éthiques, s'il est argumenté ; règles d'éthique formulées autrement, si transparence, équité et décision humaine y figurent.
- Autres indicateurs complets : part des serveurs de projection éteints la nuit ; énergie de veille de la projection (250 MWh en 2026, cible proche de zéro) ; score d'écoconception des pages du site ou de l'application ; part des achats de terminaux assortis de critères de durée de vie et de réparabilité ; part des salles dont le chauffage suit la programmation des séances (indicateur d'IT for green).
- Axe ESG « environnement » remplacé par un axe processus d'un tableau de bord prospectif, si l'indicateur reste environnemental.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou *Green IT, IT for green et sobriété confondus* (`ET-12`).
- *Empreinte du SI réduite à l'électricité*, sans la fabrication et la durée de vie des équipements (`ET-38`).
- *Indicateurs sans source ni cible*, ou génériques, sans lien avec les annexes (`ET-18`).
- *Indicateur d'efficacité énergétique d'un centre de données* proposé pour des cinémas qui n'en ont pas.
- *Analyse juridique de la tarification dynamique ou de l'accessibilité* — hors sujet ; *intérêt économique de la tarification* — non demandé.
- *Durabilité traitée comme un ajout marginal*, hors de la gouvernance du SI (`JUR-T11`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance SI orientée RSE | comité du numérique responsable, accessibilité, éthique, charte | F14 § 0 et § 3 | notion de cours |
| Green IT, IT for green, sobriété | distinction et application | F14 § 3 | notion de cours |
| Indicateurs d'impact du SI | énergie, durée de vie, réemploi et reconditionnement | F14 § 4 | notion de cours |
| Loi REEN | limitation du renouvellement des terminaux, écoconception | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | écoconception des services numériques, usage sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
