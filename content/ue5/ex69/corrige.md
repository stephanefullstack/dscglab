# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 69 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F09 performance du SI, F10 audit et fiabilisation, F12 sécurité et résilience, F14 numérique responsable, F15 RGPD opérationnel, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les coûts et le retour sur investissement de la plateforme ÉTRAVE | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI ; `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 2 |
| 3.2 La synthèse de l'audit de la chaîne des recettes | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ; `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance | 2 |
| 3.3 La fiabilisation du système d'information des recettes | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 1,5 |
| 3.4 Les risques des navires connectés | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA | 2,5 |
| 3.5 L'architecture de confiance d'un transbordeur et les rôles dans la sécurité des navires | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3 |
| 3.6 Les terminaux et l'accès des habitants des îles au service | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété | 2 |
| **Dossier 3 – Piloter, auditer et sécuriser le système d'information, à terre comme à bord** |  | **13** |

Répartition indicative : connaissances (coûts directs, indirects et cachés, piste d'audit, options de traitement d'un risque, Zero Trust comme principe, gouvernance du SI orientée vers la RSE : items 3.1 a-1, 3.3-1, 3.4 b-1, 3.5 a-1 et 3.6 b-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – Les coûts et le retour sur investissement de la plateforme ÉTRAVE (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI » ; `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI ». Limites : calculs de tête en sommes rondes seulement ; aucun calcul actualisé, aucune analyse d'écarts ; ni coût total de possession à établir, ni refacturation interne, ni ratio du budget du SI à commenter.

**Annexes mobilisées** : annexe 3.1 (argumentaire de QUINTRELLE Intégration, note de M. VIGNARDON, suivi actuel des dépenses du SI), annexe 3.4 (renouvellement des terminaux tous les trois ans, fermeture envisagée de deux guichets) et annexe 1.1 (dépenses du SI de 2,3 M€, DSI de 12 personnes, organigramme).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Coûts directs, indirects et cachés définis ; coûts de l'annexe 3.1 classés, y compris ceux que l'argumentaire omet | 0,5 |
| a-2 | Deux gains surestimés, justifiés par l'annexe (agents de guichet, ventes hors saison) ; coûts oubliés relevés et leur effet en sommes rondes (coût de départ d'environ 1 000 k€ au lieu de 500 k€, récupération en quatre ans au mieux) ; conclusion sur la justification du projet | 0,5 |
| b-1 | Centre de responsabilité proposé et suivi par projet justifié par la situation actuelle (budget par nature, temps de la DSI non relevé, aucun responsable) | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe), destinés à la direction générale ; la totalité des points est accordée si la formule et la cible sont justes, même si la source ou la fréquence est moins précise | 0,5 |

**Réponse attendue**

*3.1 a) – Le classement des coûts et le retour sur investissement annoncé*

**Les trois catégories de coûts** (a-1) : un **coût direct** est engagé pour le seul projet et lui est imputé sans clé de répartition (abonnement, prestation d'intégration, matériel acheté pour lui) ; un **coût indirect** porte sur des ressources partagées entre plusieurs projets ou services, et n'est imputé au projet que par une mesure ou une clé (temps de la DSI, support, réseau) ; un **coût caché** n'apparaît ni dans le budget du projet ni dans la proposition du prestataire, parce qu'il est supporté par les métiers ou par l'organisation : temps des utilisateurs en formation, baisse de productivité pendant la bascule, double fonctionnement de l'ancien et du nouveau système, ressaisies (F09 § 2).

| Coût (annexe 3.1) | Montant (k€) | Classement | Dans l'argumentaire de l'ESN ? |
|---|---|---|---|
| Abonnement à ÉTRAVE | 300 par an | direct, récurrent | oui |
| Intégration au forfait | 400 | direct, ponctuel | oui |
| 40 terminaux et 10 bornes | 100 | direct, ponctuel, mais à renouveler tous les trois ans | oui, une seule fois |
| Abonnement de janvier à juin 2028, avant la mise en service | 150 | direct, mais engagé sans contrepartie : coût de la bascule | non |
| Reprise et nettoyage des données, hors forfait | 50 | direct | non |
| Temps de la DSI (500 jours de travail) | 200 | indirect : ressource partagée, qui n'est pas relevée | non |
| Maintenance du progiciel de 2009 jusqu'à la bascule | 50 | caché : double fonctionnement | non |
| Formation de 120 agents (deux jours, remplacements) | 60 | caché : temps des agents | non |
| Temps perdu par les agents et les passagers au démarrage | non chiffré | caché | non |

**Le retour sur investissement « en deux ans »** (a-2) : l'ESN rapporte un investissement de 500 k€ à un gain net de 250 k€ par an ; ce qu'elle appelle retour sur investissement est en fait un **délai de récupération** (coût / gain net annuel), sans actualisation. Les deux termes du calcul sont fragiles.

- **Deux gains surestimés** :
  - **les cinq agents de guichet (250 k€ par an)** : ils sont aussi agents d'embarquement l'été, aucun départ n'est prévu, et l'économie supposerait de fermer des guichets, ce que l'annexe 3.4 montre contesté (habitants des îles qui achètent au guichet, demande du Département). Ce gain est au mieux une capacité redéployée, pas une dépense en moins ;
  - **les ventes hors saison (200 k€ par an)** : ce sont des recettes, pas une marge ; les deux tiers des billets hors saison sont vendus au tarif des habitants des îles, fixé par le Département, sur lequel la compagnie ne peut pas jouer ; le chiffre n'est pas justifié et suppose une offre commerciale qui n'existe pas. L'effet de la plateforme sera difficile à isoler.
  - La fin de la maintenance du progiciel (100 k€ par an) est un gain certain, mais à partir de la bascule seulement : 50 k€ en 2028.
- **Les coûts oubliés** : l'abonnement payé au moins six mois avant la mise en service (150 k€), le temps de la DSI (200 k€), la formation (60 k€), la reprise des données (50 k€), le double fonctionnement (50 k€), le renouvellement des terminaux dans trois ans (100 k€), à part, puisqu'il ne pèse pas sur le coût de départ.
- **Ce qu'ils changent, en sommes rondes** : les coûts oubliés représentent 510 k€, et le coût de départ est d'environ **1 000 k€, le double des 500 k€ annoncés**. Même avec le gain net annoncé de 250 k€ par an, il faut **environ quatre ans** pour le récupérer. Sans le gain des guichets, les gains annuels (300 k€) ne couvrent plus que l'abonnement (300 k€) : le gain net tombe à zéro et le projet ne se rembourse pas par ses économies.
- **Conclusion** : le retour en deux ans n'est pas crédible. Le projet ne doit pas être présenté au conseil d'administration comme une source d'économies ; il se justifie par des gains non financiers qu'il faut expliciter et mesurer : fiabilité des réservations et des recettes (annexe 3.2), embarquement de l'été, qualité de service attendue pour le renouvellement de 2031, remplacement d'un progiciel de 2009.

*3.1 b) – Le suivi du projet par le contrôle de gestion du système d'information*

**Le centre de responsabilité** (b-1) : aujourd'hui, la DSI n'est responsable de rien de mesurable : le budget est tenu par nature par la direction administrative et financière, ses salaires sont noyés dans ceux du siège, elle découvre son budget en mars. Je propose d'en faire un **centre de coûts** : un budget annuel connu avant l'exercice, présenté par projet et par service, dont le responsable de la DSI répond sous l'autorité du directeur (de la directrice) de l'organisation et des systèmes d'information. Une refacturation aux directions n'est pas nécessaire pour suivre ce projet.

**Le suivi par projet plutôt que par nature** (b-1) : un suivi par nature dit combien la compagnie dépense en abonnements ou en prestations, pas ce que coûte ÉTRAVE. Un **code projet** reçoit tous les coûts du projet : directs (abonnement, intégration, équipements, reprise), indirects (temps de la DSI, relevé chaque semaine et valorisé à un coût journalier), et les coûts cachés qui peuvent être relevés (heures de formation, maintenance du progiciel pendant le double fonctionnement). Le **coût** a un responsable, le responsable de la DSI ; les **gains** en ont un autre, la directrice de l'exploitation, maître d'ouvrage, qui seule peut redéployer les agents. Chaque gain annoncé devient une hypothèse suivie, et le coût complet est présenté au conseil d'administration avec le budget de 2028.

**Deux indicateurs pour la direction générale** (b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Coût complet cumulé du projet ÉTRAVE** | somme des coûts directs + temps de la DSI valorisé + coûts cachés relevés (formation, double fonctionnement), imputés au code projet depuis janvier 2028 | comptabilité tenue par projet ; relevé des temps de la DSI ; plannings de formation | mensuelle | au plus environ 1 000 k€ à la mise en service (juin 2028), enveloppe réestimée présentée au conseil d'administration | financier |
| **Gain net annuel constaté d'ÉTRAVE** | (maintenance du progiciel arrêtée + temps des agents de guichet effectivement redéployé, valorisé + marge des ventes hors saison supplémentaires, c'est-à-dire les recettes moins les coûts qu'elles entraînent) − abonnement annuel | factures de maintenance ; plannings des agents ; ventes par ligne et par saison tirées de la plateforme | trimestrielle, en cumul sur douze mois | au moins zéro dès 2029 : les gains constatés couvrent l'abonnement (hypothèse réestimée de la question 3.1 a) | financier |

Les deux indicateurs ensemble donnent le délai de récupération réellement constaté, et répondent à la demande de Mme BALMONTE : un chiffre que le conseil d'administration peut croire, et un responsable pour chaque terme.

**Réponses tolérées**
- Temps de la DSI classé en coût direct, si le candidat prévoit qu'il soit relevé par projet (c'est alors une charge interne directement imputée) ; formation classée en coût direct pour sa part de prestation.
- Abonnement d'avant la mise en service classé en coût caché (il n'apparaît pas dans l'argumentaire) ; le classement importe moins que le repérage du coût et de son effet.
- Autres coûts oubliés justes : support des agents par la DSI après la bascule, sécurité de la plateforme, sortie et réversibilité en fin de contrat, si le candidat ne les chiffre pas au-delà de l'annexe.
- Délai de récupération chiffré à « plus de quatre ans » ou présenté comme « incalculable » sans le gain des guichets, si le raisonnement est donné.
- DSI présentée comme centre de services, si le candidat explique qu'elle répond de la qualité et du coût de ses services sans développer de refacturation.
- Autres indicateurs complets : part des ventes faites en ligne et aux bornes (axe processus) ; délai de récupération réestimé chaque trimestre ; jours de la DSI consommés par le projet.

**Erreurs fréquentes**
- *Coûts classés sans définition, ou définitions sans classement des coûts du cas* (`JUR-T01`, `ET-39`).
- *Chiffres de l'ESN repris sans critique, ou critique sans somme ronde* (`JUR-T08`) — juste : 1 000 k€ au lieu de 500 k€, quatre ans au lieu de deux.
- *Coût total de possession, calcul actualisé ou analyse d'écarts développés* — non demandés (`JUR-T07`) ; *TCO et ROI confondus* (`ET-33`).
- *Recettes supplémentaires présentées comme un gain net*, ou *gain de productivité présenté comme une économie* sans départ ni redéploiement.
- *Indicateurs sans cible ni source*, ou *tableau de bord générique* (`ET-18`, `JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Coûts directs, indirects et cachés | structure du budget du SI, coûts cachés d'un projet | F09 § 2 | notion de cours |
| ROI et délai de récupération | indicateurs simples, sans actualisation ; gains non financiers à expliciter | F09 § 3.3 | notion de cours |
| Contrôle de gestion du SI | centre de coûts, centre de services, coût par projet, indicateurs à cinq champs | F09 § 2 et § 4 | notion de cours |

---

### 3.2 – La synthèse de l'audit de la chaîne des recettes (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » ; `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ». Limites : la mission est terminée, sa démarche n'est pas demandée ; aucune règle comptable, aucun audit légal ; les obligations envers le Département ne sont que des faits de l'énoncé.

**Annexes mobilisées** : annexe 3.2 (mission de Mme PRADELIOT, sept notes, réactions de Mme BALMONTE et de Mme LANDREVIC) et annexe 1.1 (recettes par nature, organigramme, ventes à bord des vedettes, rapports au Département dans des tableurs).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Synthèse adressée au conseil d'administration, bornée à 20 lignes, tournée vers la décision ; appréciation d'ensemble nette | 0,5 |
| 2 | Trois constats regroupés à partir des sept notes, hiérarchisés de façon justifiée, chacun avec son risque | 0,5 |
| 3 | Trois recommandations concrètes, chacune avec un responsable de l'organigramme et une échéance réaliste | 0,5 |
| 4 | Réponse argumentée à l'objection de Mme BALMONTE ; regard sur la gouvernance de la chaîne et suivi des recommandations | 0,5 |

**Réponse attendue**

La synthèse d'audit s'adresse à un décideur, ici des administrateurs qui ne sont pas des spécialistes : elle donne une appréciation d'ensemble, ne retient que ce qui appelle une décision, **regroupe** les notes au lieu de les recopier, les **hiérarchise**, et assortit chaque constat de son risque, de la recommandation, de son responsable et de son échéance (F10 § 1.2 et § 5). Elle juge aussi la **gouvernance** : ici, la chaîne des recettes traverse l'exploitation, la direction administrative et financière et la DSI, et personne n'en répond de bout en bout.

Regroupement attendu des sept notes de l'annexe 3.2 B :
- **des annulations sans trace** (note 7) : 40 comptes peuvent annuler et rembourser, dont quatre identifiants partagés et 14 comptes de saisonniers partis ; aucun motif, aucune revue ; annulations remboursées doublées en deux ans (1 200 à 2 400) ;
- **des ventes et des encaissements non contrôlés** (notes 1 à 4) : ventes à bord ressaisies le lendemain, sans identifiant du vendeur ; 50 k€ d'écarts non expliqués en deux mois ; paiements par carte rapprochés une fois par mois ; tarif des habitants des îles accordé sans carte vérifiée (42 billets sur 200, environ un sur cinq) ;
- **un chiffre reconstruit à la main jusqu'au Département** (notes 5 et 6) : tableur de quatorze onglets corrigé à la main, transfert vers la comptabilité sans total de contrôle ni trace des corrections, 0,4 M€ de différence non expliquée pour 2026.

Hiérarchie : les deux premiers constats sont de **priorité 1**, parce que de l'argent peut sortir sans que personne puisse le voir ni le prouver, et que les signaux sont déjà là (écarts de 50 k€, annulations doublées, comptes de partants actifs). Le troisième est de **priorité 2** pour la perte d'argent, mais il touche la crédibilité de la compagnie devant le Département avant 2031 : son échéance est fixée avant la première déclaration produite par ÉTRAVE.

Note modèle (environ 20 lignes, à la borne) :

<!-- note -->
**Au conseil d'administration du 20/01/2028 – Audit de la chaîne des recettes (sept.-nov. 2027)**
**Appréciation** : chaîne non maîtrisée ; ni les recettes ni le chiffre déclaré au Département ne sont garantis.
**1. Annulations sans trace (priorité 1).** 40 comptes peuvent rembourser, dont 4 partagés et 14 de saisonniers partis ; aucun motif, aucune revue ; annulations doublées en deux ans. Risque : détournement invisible.
**2. Encaissements non rapprochés (priorité 1).** Ventes à bord ressaisies le lendemain : 50 k€ inexpliqués en deux mois ; cartes rapprochées une fois par mois ; tarif résident sans carte vérifiée. Risque : recettes perdues.
**3. Chiffre du Département refait à la main (priorité 2).** Tableur et fichier comptable corrigés sans trace ; 0,4 M€ inexpliqués en 2026. Risque : chiffre contestable en 2031.
**R1.** Comptes nominatifs, comptes des partants fermés, motif et visa du chef d'escale pour tout remboursement, revue hebdomadaire : M. TESSELIN, Mme FOURCAILLE, 31/01/2028.
**R2.** Rapprochement quotidien des ventes et des encaissements par caisse, carte de résident exigée, caisses à bord reliées à ÉTRAVE : Mmes FOURCAILLE et BALMONTE, 31/03/2028, puis été 2028.
**R3.** Chiffre déclaré tiré d'une source unique, rapproché chaque mois de la comptabilité ; transfert avec totaux de contrôle : Mme BALMONTE, 30/06/2028.
**Objection** : une erreur de saisie se prouve ; ici, rien ne permet de trancher, et le chiffre comptable vient lui aussi d'un fichier corrigé à la main.
**Gouvernance et suivi** : un propriétaire unique de la chaîne (la DAF) ; point au conseil en juin 2028, audit de suivi à l'automne.
<!-- /note -->

**Réponse à l'objection de Mme BALMONTE** (item 4) : l'audit ne conclut pas au vol, il constate que personne ne peut distinguer une erreur d'un détournement : les caisses n'identifient pas le vendeur, les annulations sont faites sous des identifiants partagés, sans motif, et les encaissements ne sont rapprochés qu'après coup. Une erreur de saisie se retrouve et se corrige ; 50 k€ restent inexpliqués. Quant à la justesse des comptes, elle n'est pas démontrée par le système d'information : les ventes y arrivent par un fichier corrigé à la main, sans total de contrôle, et la différence de 0,4 M€ avec le chiffre déclaré n'est expliquée ni d'un côté ni de l'autre. L'enjeu n'est pas de désigner un fautif entre l'exploitation et la direction administrative et financière, mais de donner un propriétaire à la chaîne entière.

**Réponses tolérées**
- Synthèse présentée en tableau (constat, risque, recommandation, responsable, priorité, échéance), si elle tient dans les 20 lignes et commence par une appréciation d'ensemble.
- Chiffre déclaré au Département placé en priorité 1, si la raison (renouvellement de 2031, question d'un administrateur) est donnée ; tarif des habitants des îles traité comme un constat distinct, si les trois constats retenus regroupent bien plusieurs notes.
- Autres responsables plausibles : la présidente-directrice générale pour la désignation d'un propriétaire de la chaîne ; le directeur (la directrice) de l'organisation et des systèmes d'information pour les droits et les interfaces ; QUINTRELLE Intégration pour les contrôles intégrés à ÉTRAVE ; échéances différentes si elles sont datées et cohérentes avec la priorité.
- Recommandation de fermer sans attendre les 14 comptes des saisonniers partis et de supprimer les identifiants partagés, présentée comme mesure immédiate distincte de la solution durable dans ÉTRAVE.

**Erreurs fréquentes**
- *Synthèse qui dépasse 20 lignes, recopie les sept notes dans leur ordre, ou omet le responsable et l'échéance* (`JUR-T07`, `JUR-T04`).
- *Constats sans risque, ou risques génériques* (`JUR-T03`) — juste : détournement invisible, recettes perdues, chiffre contestable devant le Département.
- *Conclusion au vol, ou au contraire reprise de l'explication par l'erreur de saisie* — l'audit ne peut trancher, et c'est précisément le constat.
- *Démarche de l'audit exposée* — non demandée, la mission est terminée ; *audit du SI confondu avec l'audit légal des comptes, ou opinion sur les comptes* (`ET-34`).
- *Règles comptables, écritures ou obligations légales envers le Département développées* — hors du sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Note de synthèse d'audit | appréciation d'ensemble, constats hiérarchisés, risque, recommandation, responsable, échéance, suivi | F10 § 1.2 et § 5 | notion de cours |
| Audit du SI et gouvernance | posture critique sur la gouvernance, propriétaire de processus | F10 § 1.1 | notion de cours |

---

### 3.3 – La fiabilisation du système d'information des recettes (1,5 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels ». Limites : contrôles du système d'information seulement ; aucune écriture, aucune norme comptable, aucun audit légal, aucune conformité comptable.

**Annexes mobilisées** : annexe 3.2 (notes 1 à 7) et annexe 1.1 (progiciel de 2009, caisses à bord, progiciel comptable, tableurs des rapports au Département, plateforme ÉTRAVE).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Piste d'audit définie et appliquée à la chaîne des recettes ; contrôle automatique à la saisie relié à un constat, avec sa nature et qui l'exerce | 0,5 |
| 2 | Rapprochement relié à un constat, avec sa nature et qui l'exerce, de la caisse jusqu'au chiffre déclaré au Département | 0,5 |
| 3 | Piste d'audit des annulations reliée au constat 7, avec séparation des tâches, sa nature et qui l'exerce | 0,5 |

**Réponse attendue**

**La piste d'audit** (item 1) est la capacité de reconstituer le chemin d'une donnée, de son origine à son résultat et inversement : ici, d'un billet vendu (sur le site, au guichet ou à bord) jusqu'à la recette enregistrée en comptabilité et déclarée au Département. Elle suppose que chaque opération soit horodatée, rattachée à son auteur, conservée, et que toute modification laisse une trace. Fiabiliser un système d'information comptable et décisionnel, c'est combiner cette traçabilité avec des contrôles applicatifs (à la saisie, au traitement, aux interfaces) et la séparation des tâches, pour que le chiffre produit soit exact, complet et vérifiable (F10 § 2 et § 3).

| Contrôle | Constat de l'annexe 3.2 | Préventif ou détectif | Qui l'exerce |
|---|---|---|---|
| **Contrôle automatique à la saisie** (item 1) : le tarif des habitants des îles n'est accordé que si un numéro de carte valide est saisi ou lu et reconnu par le fichier des cartes ; une carte expirée ou inconnue est refusée, et toute exception est visée par le chef d'escale. À bord, la caisse identifie le vendeur et enregistre directement la vente, sans ressaisie | note 4 (42 billets sur 200 sans carte valide, tarif sur déclaration à bord) et note 1 (ressaisie le lendemain, vendeur non identifié) | préventif, automatique | le système, paramétré dans ÉTRAVE à la demande de la direction de l'exploitation ; les exceptions par le chef d'escale |
| **Rapprochement** (item 2) : chaque jour, par caisse et par canal, ventes enregistrées et encaissements (espèces comptées, paiements par carte) ; toute différence au-delà d'un seuil est justifiée sous 48 heures. Chaque mois, le total des ventes de la plateforme est rapproché du total chargé en comptabilité (totaux de contrôle de l'interface, rejets tracés) et du chiffre déclaré au Département, produit par la même source et non plus par un tableur corrigé | notes 2 et 3 (50 k€ inexpliqués, rapprochement mensuel à la main, petites différences ignorées), notes 5 et 6 (tableur corrigé, transfert sans total, 0,4 M€) | détectif (le rapprochement) ; préventif pour l'interface, qui bloque un transfert incomplet | le chef d'escale pour la caisse du jour, qui n'est pas celui qui vend ; la direction administrative et financière pour la comptabilité et la déclaration |
| **Piste d'audit des annulations** (item 3) : chaque annulation est enregistrée sous un compte nominatif, avec la date, l'heure, le billet d'origine, un motif obligatoire et le mode de remboursement ; tout remboursement en espèces ou au-delà d'un seuil est validé par une deuxième personne ; le journal ne peut pas être modifié et il est revu chaque semaine (annulations par agent, remboursements en espèces) ; les identifiants partagés sont supprimés et les comptes des partants fermés à leur départ | note 7 (40 comptes, identifiants partagés, 14 saisonniers partis, aucun motif, annulations doublées) | préventif (droits limités, double validation) et détectif (revue du journal) | la DSI pour les comptes et le journal ; le chef d'escale pour la validation ; la direction administrative et financière pour la revue |

Chacun de ces contrôles doit être exigé dans ÉTRAVE avant la bascule : le nouveau système ne fiabilisera rien si les droits, les rapprochements et la traçabilité ne sont pas demandés dès le paramétrage.

**Réponses tolérées**
- Contrôle automatique à la saisie portant sur la caisse à bord (vendeur identifié, synchronisation à chaque escale) plutôt que sur le tarif des habitants des îles, s'il est relié au constat correspondant.
- Rapprochement limité à un seul niveau (caisse ou interface ou déclaration au Département), s'il est complet et relié à son constat ; totaux de contrôle de l'interface présentés comme un contrôle automatique.
- Revue périodique des habilitations présentée comme un quatrième élément, ou rattachée à la piste d'audit.
- Seuils et délais différents, s'ils sont justifiés.

**Erreurs fréquentes**
- *Contrôles génériques, sans lien avec un constat de l'annexe* (`JUR-T08`, `JUR-T01`).
- *Piste d'audit réduite à une sauvegarde ou à un historique technique* — elle permet de remonter d'un chiffre à ses opérations et de savoir qui a fait quoi.
- *Contrôle confié à la personne qui fait l'opération* — pas de séparation des tâches.
- *Écritures comptables, normes comptables ou diligences d'un audit légal développées* — hors sujet (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôles applicatifs et contrôles généraux | contrôles à la saisie, au traitement, aux interfaces ; préventifs et détectifs | F10 § 2 | notion de cours |
| Séparation des tâches, habilitations, piste d'audit | revue des droits, comptes nominatifs, traçabilité | F10 § 3.1 et § 3.2 | notion de cours |
| SI décisionnels | source unique, rapprochement avec la comptabilité | F10 § 3.5 | notion de cours |

---

### 3.4 – Les risques des navires connectés (2,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » ; `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ». Limites : aucun essai technique, aucun paramétrage d'équipement ; aucune analyse juridique ; aucun droit maritime ; ni méthode d'appréciation des risques complète, ni analyse d'impact chiffrée.

**Annexes mobilisées** : annexe 3.3 (inventaire, constats, incident de mars 2027, échelle), annexe 3.5 (RGPD et ISO/IEC 27001:2022 en principe) et annexe 1.1 (quatre transbordeurs, systèmes de bord des constructeurs dont la DSI n'a pas la charge, desserte des îles).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cybermenace et défaillance opérationnelle formulées comme des événements redoutés, appuyées sur un fait de l'annexe | 0,5 |
| a-2 | Risque réglementaire et risque métier formulés comme des événements redoutés, appuyés sur un fait de l'annexe | 0,5 |
| a-3 | Évaluation cohérente avec l'échelle de l'annexe 3.3 C (probabilité, gravité, criticité, niveau) et hiérarchie qui en découle | 0,5 |
| b-1 | Options de traitement présentées (réduire, transférer, éviter, accepter) | 0,5 |
| b-2 | Une option justifiée et une mesure pour chacun des quatre risques | 0,5 |

**Réponse attendue**

*3.4 a) – La cartographie des risques*

Un risque se formule comme un **événement redouté**, avec sa cause et sa conséquence, puis s'évalue par sa probabilité et sa gravité ; la cartographie les rassemble pour décider des priorités.

| Nature | Risque (événement redouté) | Fait de l'annexe 3.3 | Probabilité | Gravité | Criticité et niveau |
|---|---|---|---|---|---|
| **Cybermenace** (a-1) | un logiciel malveillant, introduit par une clé USB de mise à jour, se propage par le réseau unique du bord jusqu'aux systèmes de navigation ou de surveillance des moteurs | incident de mars 2027 ; clés préparées sur des ordinateurs personnels ; prises USB utilisées pour recharger les téléphones ; réseau unique, compte « passerelle » commun | 3 : déjà survenu dans l'année, pratiques inchangées | 3 : sécurité du navire en jeu, navire immobilisé | **9, prioritaire** |
| **Défaillance opérationnelle** (a-1) | la saturation ou la panne du réseau unique, ou de son seul boîtier de connexion, bloque à la fois les caisses, les terminaux et l'ordinateur du capitaine | août 2027 : wifi des passagers saturé, caisses du bar bloquées une heure ; listes des passagers reçues par courriel avant chaque départ | 3 : déjà survenu dans l'année | 2 : ventes perdues, départs retardés possibles | **6, prioritaire** |
| **Risque réglementaire** (a-2) | des données personnelles des passagers sont exposées (liste du jour sur un terminal perdu sans code, ordinateur du capitaine visible depuis le wifi des passagers, listes envoyées par courriel sans chiffrement), ce qui peut obliger à notifier la violation à l'autorité de contrôle si elle présente un risque pour les personnes, et entame la confiance des passagers | deux terminaux perdus en 2027 avec la liste du jour ; constat du technicien de l'ESN en 2026 | 3 : déjà survenu dans l'année | 2 : données personnelles exposées | **6, prioritaire** |
| **Risque métier** (a-2) | un incident ou une mise à jour défaillante d'un système de bord immobilise un transbordeur plusieurs jours, faute d'engagement d'intervention des constructeurs : desserte d'une île réduite, qualité de service mise en cause devant le Département avant 2031 | trois jours pour réinstaller l'ordinateur de passerelle ; contrats muets sur les mises à jour de sécurité ; équipements « pas conçus pour un réseau partagé » ; personne responsable | 2 : au moins une fois en cinq ans | 3 : navire immobilisé, desserte interrompue | **6, prioritaire** |

Hiérarchie : la cybermenace d'abord (9), parce qu'elle touche la sécurité du navire ; puis trois risques à 6, le risque réglementaire, le risque métier et la défaillance du réseau. Tous ont une cause commune, l'absence de responsable et de règles, et la défaillance du réseau en partage une autre avec la cybermenace : le réseau unique du bord.

*3.4 b) – Le traitement des risques*

**Les options de traitement** (b-1) : **réduire** le risque par des mesures qui en diminuent la probabilité ou la gravité ; le **transférer**, en tout ou en partie, à un tiers (contrat, assurance), ce qui ne transfère pas la responsabilité vis-à-vis des passagers et du Département ; l'**éviter**, en renonçant à l'activité ou à la pratique qui le crée ; l'**accepter** en connaissance de cause, quand la criticité est faible ou le coût du traitement disproportionné, par une décision de la direction et sous surveillance. Le choix découle de la cartographie : c'est la logique d'appréciation et de traitement des risques d'ISO/IEC 27001:2022 (annexe 3.5).

| Risque | Option retenue et justification | Mesure (b-2) |
|---|---|---|
| Cybermenace par clé USB (9) | **réduire**, et **éviter** la pratique la plus dangereuse : la sécurité du navire interdit d'accepter ce risque, et les mises à jour restent indispensables | station de décontamination des clés à Port-Salvert ; clés dédiées fournies par la compagnie ; fin des clés préparées sur des ordinateurs personnels ; prises USB des ordinateurs de bord condamnées hors procédure ; systèmes de conduite isolés du reste du bord (3.5) |
| Données des passagers exposées (6) | **réduire**, et **éviter** la conservation inutile : la donnée la plus sûre est celle qu'on ne garde pas | terminaux et tablettes protégés par un code, chiffrés et effaçables à distance ; listes consultées par la plateforme au lieu d'être envoyées par courriel et gardées sur l'ordinateur du capitaine, effacées après la traversée |
| Navire immobilisé, dépendance aux constructeurs (6) | **transférer** en partie, par contrat, et **réduire** : la compagnie ne répare pas elle-même les systèmes de bord, mais elle peut obtenir des engagements et se préparer | clauses dans les contrats des constructeurs : mises à jour de sécurité fournies et documentées, délai d'intervention, signalement de leurs vulnérabilités ; mode dégradé écrit pour le capitaine ; ordinateur de passerelle de rechange préparé à terre |
| Défaillance du réseau unique (6) | **réduire** : c'est le traitement le moins coûteux des quatre, et la mesure sert aussi la cybermenace | wifi des passagers sur sa propre connexion, séparé du réseau du bord ; caisses et terminaux capables de fonctionner hors connexion ; le reste (coupures au large) est accepté |

**Réponses tolérées**
- Gravité 1 pour la défaillance du réseau (criticité 3, risque à traiter), si le candidat limite l'événement à une gêne, sans vente perdue ni retard ; probabilité 2 pour le risque réglementaire, si le candidat ne compte que les violations qui touchent plusieurs listes ; toute évaluation cohérente avec l'échelle et justifiée par un fait.
- Autres risques justes, s'ils sont de la bonne nature : compte « passerelle » commun utilisé par un équipier parti (cybermenace) ; panne de l'ordinateur du capitaine (défaillance) ; produits des constructeurs achetés sans exigence de sécurité alors que le Cyber Resilience Act s'applique à partir du 11/12/2027 (réglementaire, en principe) ; atteinte à l'image de la compagnie auprès des habitants des îles (métier).
- Cyberassurance citée comme moyen de transfert d'une partie des conséquences financières, si elle n'est pas présentée comme un substitut aux mesures.
- Acceptation du risque de défaillance au large (connexion intermittente), si elle est décidée par la direction et assortie du fonctionnement hors connexion.

**Erreurs fréquentes**
- *Quatre risques de même nature, ou risques sans fait de l'annexe* (`JUR-T08`) ; *risque formulé comme une cause ou comme un manque* (« pas de RSSI ») et non comme un événement redouté.
- *Évaluation qui ne suit pas l'échelle fournie*, ou criticité sans conséquence sur la hiérarchie.
- *Option « transférer » présentée comme un transfert de la responsabilité*, ou *acceptation d'un risque qui touche la sécurité du navire*.
- *Mesures techniques détaillées (paramétrage, essais techniques)* — non attendues (`JUR-T12`) ; *analyse juridique du RGPD ou droit maritime* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI | cybermenaces, défaillances, risques réglementaires et métiers, formulation en événements | F12 § 0 et § 5 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| RGPD | sécurité des données personnelles, notification d'une violation à l'autorité de contrôle sous 72 heures, en principe | `rgpd` ; F12 § 5 ; F15 | applicable depuis le 25/05/2018 |
| Cyberassurance | transfert du risque résiduel, jamais substitut aux mesures | F12 § 7 | notion de cours |

---

### 3.5 – L'architecture de confiance d'un transbordeur et les rôles dans la sécurité des navires (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : aucune mise en œuvre technique, aucun paramétrage, aucune démarche de conformité à une norme ; aucun droit maritime ; NIS 2 n'est pas un thème du cas ; aucune procédure de choix d'un prestataire n'est à organiser.

**Annexes mobilisées** : annexe 3.3 (inventaire, réseau unique, compte commun, clés USB, incident, liaisons avec la terre, positions de M. TESSELIN et de M. LOUVERGNE, offre du partenaire), annexe 3.5 (doctrine Zero Trust de l'ANSSI, Cyber Resilience Act, ISO/IEC 27001:2022) et annexe 1.1 (organigramme, DSI de 12 personnes, systèmes de bord des constructeurs, connexion intermittente au large).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Zero Trust présenté comme un principe d'architecture et non comme un produit ; offre du partenaire appréciée en conséquence | 0,5 |
| a-2 | Cloisonnement des réseaux du transbordeur en zones, flux entre zones limités, wifi des passagers et systèmes de conduite isolés | 0,5 |
| a-3 | Authentification des équipages et des intervenants : comptes nominatifs, double facteur utilisable sans connexion, moindre privilège, comptes temporaires | 0,5 |
| a-4 | Chiffrement des terminaux et des liaisons avec la terre, adapté à une connexion intermittente ; traitement des clés USB | 0,5 |
| b-1 | Rôles de la direction générale, du RSSI, de la DSI, du capitaine et de l'officier référent, sans lacune ni recouvrement entre la DSI et l'armement | 0,5 |
| b-2 | Rôles de QUINTRELLE Intégration et des constructeurs (Cyber Resilience Act en principe) ; avis motivé sur le rattachement du RSSI | 0,5 |

**Réponse attendue**

*3.5 a) – L'architecture de confiance d'un transbordeur*

**Le Zero Trust, principe et non produit** (a-1) : le Zero Trust est un **modèle d'architecture** fondé sur un principe : aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un réseau, même s'il est « à l'intérieur » ; chaque accès est vérifié selon l'identité, le rôle, l'état de l'équipement et la sensibilité de la ressource, avec le moindre privilège, le cloisonnement et la surveillance. L'ANSSI le présente comme une démarche progressive, qui complète la défense en profondeur sans la remplacer (annexe 3.5 ; F12 § 3). Ce n'est pas un produit : il suppose des identités, des rôles, des règles et des responsables, que nul équipement n'apporte. À bord, c'est exactement ce qui manque : tout ce qui est relié au réseau du bord est traité en confiance, wifi des passagers compris, et un compte commun ouvre les deux ordinateurs de la passerelle.

**L'offre du partenaire** : un boîtier peut être un composant de l'architecture (par exemple pour filtrer les flux entre zones), mais il ne « rend pas le navire sûr » : il ne crée ni comptes nominatifs, ni règle pour les clés USB, ni responsable, et il donnerait une fausse impression de sécurité. Il ne peut être envisagé qu'une fois l'architecture et les règles définies, comme un moyen parmi d'autres.

**L'architecture proposée** :

| Élément | Proposition pour un transbordeur et ses liaisons avec la terre | Constat de l'annexe 3.3 |
|---|---|---|
| **Cloisonnement** (a-2) | quatre zones séparées : **conduite du navire** (navigation, surveillance des moteurs, ordinateur de passerelle), isolée, sans accès à internet ni aux autres zones ; **exploitation du bord** (ordinateur du capitaine, caisses, terminaux d'embarquement, réception des données des futurs capteurs, qui ne font qu'envoyer leurs mesures) ; **passagers** (wifi, sur sa propre connexion, sans aucun accès aux autres zones) ; **équipage** (téléphones personnels, accès à internet seulement). Entre les zones, seuls les flux décrits et nécessaires sont autorisés, et ils sont tracés | réseau unique ; ordinateur du capitaine visible depuis le wifi des passagers ; caisses bloquées par la saturation du wifi ; équipements des constructeurs « pas conçus pour un réseau partagé » |
| **Authentification des équipages** (a-3) | comptes nominatifs à la place du compte « passerelle » ; double facteur adapté à la mer (badge ou carte et code), vérifié **sur place** quand la connexion manque, les identités étant mises à jour à chaque escale ; droits selon le rôle (capitaine, officiers, agents de bord) ; comptes des saisonniers limités à la saison ; techniciens des constructeurs avec un compte temporaire ouvert pour l'intervention, accompagnés et tracés | compte commun connu des 18 équipages, inchangé depuis 2022, saisonniers compris |
| **Chiffrement des terminaux** (a-4) | terminaux et tablettes protégés par un code, chiffrés, inscrits dans un outil de gestion de la flotte qui permet de les verrouiller et de les effacer à distance ; données stockées à bord chiffrées et limitées au nécessaire | deux terminaux perdus avec la liste du jour, sans code |
| **Chiffrement des liaisons avec la terre** (a-4) | liaison chiffrée et authentifiée entre chaque navire et la terre sur le réseau mobile ; listes des passagers mises à disposition par la plateforme et non plus envoyées par courriel ; synchronisation des terminaux et des caisses à chaque escale par cette liaison ; journaux de sécurité du bord remontés à terre à l'escale, pour la surveillance | courriels sans chiffrement ; connexion intermittente au large ; synchronisation d'ÉTRAVE prévue à chaque escale |
| **Supports amovibles** (a-4) | mises à jour reçues des constructeurs par un circuit défini, vérifiées sur la station de décontamination de Port-Salvert, appliquées avec l'accord du capitaine ; prises USB des ordinateurs de bord condamnées hors de cette procédure | incident de mars 2027 ; clés préparées sur des ordinateurs personnels ; recharge des téléphones |

L'adaptation au navire est le point clé : la vérification de chaque accès ne peut pas dépendre d'un serveur à terre que l'on ne joint pas au large. Les règles et les identités sont donc tenues à bord et mises à jour à chaque escale.

*3.5 b) – Les rôles et les responsabilités dans la sécurité des navires*

| Acteur | Rôle et responsabilité (b-1, b-2) |
|---|---|
| **Direction générale** (présidente-directrice générale, comité de direction) | porte la sécurité des navires comme un risque de la compagnie : approuve une politique de sécurité qui couvre la terre et le bord, désigne les responsables et met fin au renvoi entre la DSI et l'armement, accorde les moyens, accepte formellement les risques résiduels et en rend compte au conseil d'administration |
| **RSSI** (à créer) | définit et pilote la politique de sécurité, à terre et à bord ; tient la cartographie des risques (3.4) ; fixe les règles (supports amovibles, comptes, chiffrement, cloisonnement) ; contrôle leur application, y compris à bord ; organise la gestion des incidents avec le capitaine et la DSI ; sensibilise les équipages ; suit les engagements de QUINTRELLE Intégration et des constructeurs ; rend compte à la direction générale |
| **DSI** | met en œuvre et exploite ce qui relève du système d'information de la compagnie : zones d'exploitation et des passagers, comptes et identités, chiffrement des terminaux, liaisons avec la terre, station de décontamination ; assiste les bords ; n'est plus seule à décider des règles qu'elle applique |
| **Capitaine** | autorité à bord : fait appliquer les règles par l'équipage, autorise toute intervention et toute mise à jour sur les systèmes de conduite, décide du mode dégradé en cas d'incident (isoler une zone, naviguer avec les moyens de secours), signale l'incident au RSSI |
| **Officier référent** (un par équipage, par exemple le second ou le chef mécanicien) | relais du RSSI à bord : applique la procédure des clés USB, ouvre et ferme les comptes temporaires (saisonniers, techniciens), vérifie les terminaux, premier signalement des anomalies, sensibilise les nouveaux équipiers |
| **QUINTRELLE Intégration** | sécurise l'intégration d'ÉTRAVE à bord (comptes nominatifs, synchronisation chiffrée des terminaux et des caisses), respecte les règles de la compagnie quand elle intervient, signale ses incidents et ses vulnérabilités ; engagements écrits dans ses contrats |
| **Constructeurs** | fournissent des mises à jour de sécurité vérifiables et documentées, interviennent selon la procédure de la compagnie, signalent les vulnérabilités de leurs équipements. Le Cyber Resilience Act met à la charge des fabricants la sécurité dès la conception, la gestion des vulnérabilités et les mises à jour de sécurité, avec une application générale à partir du 11/12/2027 (annexe 3.5) : la compagnie en fait un critère d'achat de ses futurs équipements (capteurs de consommation, renouvellements), sans analyse juridique des équipements déjà en service |

La direction de l'armement reste propriétaire des systèmes de conduite et des contrats avec les constructeurs : elle décide avec le RSSI de ce qui s'y applique.

**Le rattachement du RSSI** (b-2) : je ne suis pas favorable à la proposition de M. LOUVERGNE. Placé sous l'autorité du responsable de la DSI, le RSSI contrôlerait la mise en œuvre de celui qui le dirige et arbitrerait ses priorités contre la sienne : il perdrait son indépendance. Il serait en outre perçu à bord comme un informaticien de plus, ce que l'armement refuse déjà. Je propose de le rattacher à la présidente-directrice générale, avec un lien fonctionnel avec la DSI et la direction de l'armement, et un compte rendu régulier au comité de direction.

**Réponses tolérées**
- Trois zones au lieu de quatre (équipage et passagers ensemble, à condition d'être séparés de l'exploitation et de la conduite) ; sens unique des données des capteurs vers la zone d'exploitation présenté autrement, si l'isolement des systèmes de conduite est assuré.
- Autres moyens d'authentification hors connexion justes (code à usage unique généré sur place, carte à puce) ; outil de gestion de la flotte (MDM, au sens de la gestion des terminaux mobiles) nommé.
- Officier référent choisi autrement (officier de quart, lieutenant), s'il a autorité à bord et un temps prévu pour ce rôle ; un référent par navire plutôt que par équipage, si la relève est organisée.
- RSSI rattaché au directeur (à la directrice) de l'organisation et des systèmes d'information, si son indépendance vis-à-vis du responsable de la DSI et son accès direct à la présidente-directrice générale sont garantis.
- Comité de sécurité réunissant la direction générale, l'armement, la DSI et le RSSI, présenté comme instance de pilotage.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit à installer*, ou offre du partenaire acceptée sans critique (`JUR-S03`, `ET-04`).
- *Architecture générique, qui oublie la connexion intermittente ou les systèmes des constructeurs* (`JUR-T01`).
- *Paramétrage d'équipements, détails des réseaux* — non attendus (`JUR-T12`) ; *norme, référentiel et solution confondus* (`JUR-S06`, `ET-01`).
- *RSSI décrit comme un technicien, ou placé sous la DSI sans discussion* (`ET-15`) ; *rôles listés sans responsabilité précise*, ou *lacune entre la DSI et l'armement maintenue*.
- *Obligations de NIS 2 ou analyse juridique du Cyber Resilience Act développées* — hors du cas.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Le modèle Zero Trust (ANSSI) | aucune confiance par défaut, vérification de chaque accès, démarche progressive | `zero_trust_anssi` ; F12 § 3 | publié en 2021 |
| Cyber Resilience Act | obligations des fabricants de produits comportant des éléments numériques, en principe | `cra` ; F12 § 7 | application générale le 11/12/2027 ; art. 14 depuis le 11/09/2026 |
| ISO/IEC 27001:2022 | mesures organisationnelles, liées aux personnes, physiques et technologiques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Acteurs de la sécurité | direction, RSSI indépendant de la production informatique, DSI, utilisateurs, prestataires | F12 § 1 | notion de cours |

---

### 3.6 – Les terminaux et l'accès des habitants des îles au service (2 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep ; aucune analyse juridique de la délégation de service public ; la demande du Département est un fait de l'énoncé ; aucun cadre de durabilité ni assujettissement à déterminer.

**Annexes mobilisées** : annexe 3.4 (parc, renouvellement, batteries, pièces de rechange, appareils stockés, habitants des îles, fermeture envisagée des guichets, courriers de l'association et du Département), annexe 3.1 (gain des guichets, 40 terminaux remplacés), annexe 3.5 (RGESN, loi REEN, RGPD) et annexe 1.1 (habitants, plan « Cap 2031 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux bonnes pratiques du cycle de vie appuyées sur un constat (par exemple allonger la durée de vie et entretenir, standardiser et mutualiser) | 0,5 |
| a-2 | Troisième bonne pratique (par exemple fin de vie maîtrisée : inventaire, effacement des données, réemploi, filière de recyclage) ; ensemble cohérent de l'achat à la fin de vie | 0,5 |
| b-1 | Gouvernance du SI orientée vers la RSE définie ; inclusion intégrée à cette gouvernance (instance, règle de décision, parties prenantes), avec un indicateur complet | 0,5 |
| b-2 | Deux mesures qui garantissent l'accès des habitants des îles, reliées à l'annexe et à leur conséquence sur le gain des guichets | 0,5 |

**Réponse attendue**

*3.6 a) – Trois bonnes pratiques de gestion du cycle de vie*

Une part importante de l'empreinte environnementale du numérique tient à la **fabrication** des équipements : la bonne pratique la plus efficace est d'en acheter moins, en les faisant durer, plutôt que d'économiser de l'énergie à l'usage (F14 § 1 et § 3).

| Bonne pratique | Application à ALCYRANE Traversées | Constat de l'annexe 3.4 |
|---|---|---|
| **Allonger la durée de vie et entretenir** (a-1) | renouveler selon l'état et non à date fixe, avec un objectif de cinq ans au lieu de trois : environ 24 achats par an au lieu de 40 pour 120 appareils, soit 40 % d'achats en moins ; batteries changées à titre préventif ; réparation prévue au contrat d'achat ; exiger de la plateforme ÉTRAVE qu'elle reste utilisable sur les appareils en service, comme le prévoit le RGESN (annexe 3.5). La loi REEN fait de la limitation du renouvellement des terminaux un axe de la réduction de l'empreinte du numérique | renouvellement par lots tous les trois ans, quel que soit l'état ; batteries jamais changées ; aucune donnée sur la durée de vie réelle |
| **Standardiser et mutualiser** (a-1) | ramener cinq modèles à deux aux prochains achats ; stock unique d'appareils, de batteries et de chargeurs de rechange, partagé entre les quatre ports ; critères d'achat responsables : durée de vie, réparabilité, disponibilité des pièces, reprise par le fournisseur | cinq modèles de trois fournisseurs ; rechanges propres à chaque port, qui ne servent pas d'un modèle à l'autre ; aucun critère dans les achats |
| **Maîtriser la fin de vie** (a-2) | inventaire tenu de chaque appareil, de son achat à sa sortie ; effacement des données vérifié avant toute sortie ; réemploi en interne quand c'est possible, reconditionnement ou don, sinon filière de recyclage tracée ; plus de stockage sans fin au siège | 70 appareils stockés sans effacement des listes et des identifiants ; 8 introuvables ; 40 terminaux de plus en 2028 |

La fin de vie est aussi une question de sécurité : un appareil stocké ou perdu avec la liste des passagers expose des données personnelles (annexe 3.5).

*3.6 b) – L'accès des habitants des îles et la gouvernance du SI orientée vers la RSE*

**La gouvernance du SI orientée vers la RSE** (b-1) intègre les effets sociaux, environnementaux et éthiques du numérique dans les décisions mêmes du système d'information — schéma directeur, choix des projets, achats, fermeture ou ouverture d'un canal, tableau de bord — au lieu de les traiter à la marge, après coup. Elle s'appuie sur une instance qui en a le mandat, des règles écrites, l'écoute des parties prenantes et des indicateurs suivis par la direction (F14 § 0 et § 8). L'**inclusion** en est une dimension : un service essentiel ne doit exclure personne par sa numérisation. Ici, l'enjeu est direct : l'hiver, le bateau est la seule route des habitants de Quérel et de Sablonne, et la qualité de leur accueil est un critère du plan « Cap 2031 ».

**Deux mesures qui garantissent l'accès des habitants des îles** (b-2) :
1. **Garder un canal humain hors saison** : maintenir les guichets de Quérel et de Sablonne d'octobre à mars, au moins dans l'heure qui précède chaque départ, avec un agent qui vend, conseille et accepte les espèces ; à défaut, une vente par téléphone avec retrait du billet à l'embarquement. Les bornes complètent le guichet sans le remplacer : « une borne ne répond pas aux questions » (M. CALMARÈDE). Conséquence assumée : le gain des cinq agents annoncé par l'ESN (annexe 3.1) est réduit d'autant, ce qui confirme la réestimation de la question 3.1.
2. **Faire de la carte de résident un titre de voyage** : la carte, lue par les terminaux d'embarquement, permet de voyager sans téléphone ni carte bancaire, avec un paiement au guichet ou un compte réglé chaque mois ; le billet papier reste possible ; les parcours d'achat d'ÉTRAVE sont conçus pour des utilisateurs peu familiers du numérique et testés avec eux.

**L'intégration de l'inclusion à la gouvernance du SI** (b-1) : le comité qui pilote le système d'information (ou un comité du numérique responsable rattaché à la direction générale) se voit confier l'inclusion, la sobriété et l'éthique ; toute fermeture d'un canal ou tout nouveau service fait l'objet d'une analyse préalable de ses effets sur les habitants des îles ; l'association des habitants est consultée avant ces décisions ; les mesures sont présentées au Département, comme il le demande ; et un indicateur entre au tableau de bord du système d'information :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des départs hors saison de Quérel et de Sablonne précédés d'une vente assistée** | départs d'octobre à mars avec un guichet ouvert ou un agent présent dans l'heure qui précède / départs d'octobre à mars de ces deux ports × 100 | plannings des guichets et horaires des départs de la plateforme ÉTRAVE | mensuelle, d'octobre à mars | 100 % | social |

Les mêmes instances portent les bonnes pratiques du cycle de vie de la question 3.6 a : l'inclusion et la sobriété relèvent de la même gouvernance.

**Réponses tolérées**
- Autres bonnes pratiques justes : écoconception d'ÉTRAVE (parcours légers, service utilisable sur des équipements anciens, RGESN), mutualisation des tablettes entre les agents d'un même port, achat d'appareils reconditionnés, si elles s'appuient sur un constat ; la sobriété (renoncer aux bornes supplémentaires si les guichets restent ouverts) présentée comme une bonne pratique.
- Autres mesures d'accès justes : vente de billets dans un commerce ou à la mairie de chaque île, accompagnement des habitants à l'usage des bornes, ligne téléphonique dédiée aux habitants des îles ; deux mesures suffisent.
- Autres indicateurs complets : nombre de réclamations des habitants des îles liées à l'achat des billets (axe social) ; part des habitants des îles qui ont acheté un billet sans internet ; satisfaction des habitants des îles mesurée chaque année.
- Instance différente (comité de direction élargi, référent du numérique responsable), si elle a un mandat explicite et une place dans les décisions du SI.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou bonnes pratiques limitées aux gestes des utilisateurs (`ET-12`).
- *Inclusion traitée comme une action de communication, à côté de la gouvernance* — la durabilité doit être intégrée dans la gouvernance globale du SI, non ajoutée à la marge (`JUR-T11`).
- *Fermeture des guichets maintenue au nom du gain annoncé*, sans voir la contradiction avec la demande du Département et les constats de l'annexe 3.4 (`JUR-T08`).
- *Calcul d'empreinte ou chiffres de l'étude de l'ADEME et de l'Arcep cités* — non attendus ; *analyse juridique de la délégation de service public* — hors sujet.
- *Effacement des données oublié* dans la fin de vie des appareils.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Loi REEN | limitation du renouvellement des terminaux | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | service utilisable sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| Green IT et cycle de vie | durée de vie, mutualisation, réemploi, fin de vie, achats responsables | F14 § 3 et § 5 | notion de cours |
| Gouvernance du SI orientée vers la RSE | instance, inclusion, indicateurs intégrés au tableau de bord | F14 § 0 et § 8 ; F09 § 4 | notion de cours |
| RGPD | sécurité des données personnelles, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
