# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 63 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F09 performance du SI, F10 audit et fiabilisation, F12 sécurité et résilience, F14 numérique responsable, F15 RGPD opérationnel, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Le pilotage des dépenses du système d'information | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI ; `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2 |
| 3.2 La fiabilité de la chaîne de la dépense au rapport financier | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 3 |
| 3.3 La protection des données des bénéficiaires et la reprise d'une mission | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) ; `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3,5 |
| 3.4 L'audit du système d'information de la mission du pays K | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ; `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| 3.5 Un numérique sobre, inclusif et adapté au terrain | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Piloter, fiabiliser, sécuriser et rendre plus sobre le système d'information des missions** |  | **14** |

Répartition indicative : connaissances (contrôle de gestion du SI, analyse d'impact, fiabilisation, architecture de confiance, Green IT et sobriété, chacune en partie appliquée au cas) environ 3 points (items 3.1 a-1, 3.2 a-1, 3.2 b-1, 3.3 a-1, 3.5 a-1, et la distinction entre PCA et PRA notée dans 3.3 b-3) ; analyse des annexes et recommandations environ 11 points, soit environ 78 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Le pilotage des dépenses du système d'information (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI » ; `3.1.e` « Revue et amélioration continue des dispositifs de pilotage ». Limites : les méthodes classiques de calcul et de décomposition des écarts ne sont pas approfondies ; ni coût de possession, ni retour sur investissement, ni refacturation ne sont demandés ; le classement comptable des frais de l'association et les règles comptables qui lui sont propres ne sont pas à traiter (UE 4).

**Annexes mobilisées** : annexe 3.1 (dépenses du SI de 2024 à 2026 par nature, part dans les ressources et dans les frais de fonctionnement, partage du temps de la DSI, licences du siège, suivi annuel, objectifs de 2022, débat au conseil d'administration), annexe 3.2 (2,2 M€ de dépenses refusées en 2026), annexe 3.6 (roue de Deming) et annexe 1.1 (ressources de 148 M€, frais de fonctionnement du siège à 8 % des ressources, plan « KALIVÈNE 2030 », DSI de 19 personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Fondamentaux présentés (budget du SI, suivi des coûts par service rendu, lien avec la stratégie) et appliqués : suivi actuel par nature, missions connues à la clôture, objectifs de 2022 sans lien avec le plan | 0,5 |
| a-2 | Présentation par service rendu, reliée aux programmes et aux objectifs du plan, siège et missions ensemble ; réponse argumentée à M. VALCROZE | 0,5 |
| b-1 | Revue proposée : fréquence, participants, contenu revu (dépenses par service, objectifs, indicateurs, actions), objectifs de 2022 remplacés | 0,5 |
| b-2 | Boucle d'amélioration continue décrite et un indicateur complet (formule, source, fréquence, cible, axe), relié à un constat | 0,5 |

**Réponse attendue**

*3.1 a) – Les fondamentaux et une présentation des dépenses par service rendu*

**Fondamentaux** (a-1) : le contrôle de gestion appliqué au système d'information rend la dépense lisible et la relie à ce qu'elle produit (F09 § 2). Il repose sur trois éléments :
- un **budget du SI**, qui prévoit les dépenses par nature et par service et les arbitre selon les priorités de l'organisation ;
- un **suivi des coûts par service rendu** : on recense les services que le SI rend (collecte des données de terrain, comptabilité des missions, relation avec les donateurs…), on rattache à chacun ses coûts directs et une part des coûts communs, et l'on sait ainsi qui en bénéficie et ce qu'il coûte ;
- un **lien avec la stratégie** : les objectifs du SI découlent du plan de l'organisation, et des indicateurs mesurent leur atteinte.

La fonction SI peut être traitée en **centre de coûts**, jugé sur le seul respect d'une enveloppe, ou en **centre de services**, qui identifie et coûte les services rendus à chaque bénéficiaire (avec, le cas échéant, une refacturation interne, non demandée ici).

Application : KALIVÈNE traite son SI en pur centre de coûts, et encore incomplètement. Le suivi présente les dépenses par nature, une fois par an. Les 1,5 M€ des missions ne sont connus qu'à la clôture, en mars de l'année suivante. Le temps de la DSI n'est rattaché à aucun service. Les objectifs de 2022 (2,5 M€ au siège, logiciels de comptabilité, « zéro papier ») ne disent rien des bases, des bailleurs ni des données, et le plan « KALIVÈNE 2030 » ne s'y réfère pas. Au conseil, le SI n'apparaît donc que comme une charge de structure, soit environ un quart des frais de fonctionnement du siège.

**Présenter les dépenses par service rendu** (a-2) : le conseil doit voir, siège et missions ensemble (4,4 M€ en 2026), ce que chaque service apporte aux programmes et à quel objectif du plan il répond.

| Service rendu | Ce qu'il comprend (annexe 3.1) | Bénéficiaires | Objectif du plan servi |
|---|---|---|---|
| Collecte des données et suivi des projets sur le terrain | application de collecte mobile (150 k€), téléphones, postes et serveurs des missions (600 k€), liaisons des bases (550 k€), part de l'assistance de la DSI aux bases | équipes de terrain des 96 projets, partenaires locaux | piloter chaque projet ; numérique adapté au terrain |
| Gestion financière des projets et rapports aux bailleurs | logiciels de comptabilité des missions, progiciel de gestion comptable et financière (100 k€), outil de suivi des conventions, puis plateforme TRAMÈDE | missions, direction des finances, bailleurs | répondre plus vite et réduire les dépenses refusées |
| Protection des équipes, des bénéficiaires et des données | sauvegardes, comptes, sécurité des téléphones et des serveurs des bases | bénéficiaires, salariés | protéger les équipes, les bénéficiaires et leurs données |
| Collecte et relation avec les donateurs | outil de gestion de la relation avec les donateurs (200 k€), environ un quart du temps de la DSI | direction de la collecte, donateurs | porter les dons et legs de 32 à 40 M€ |
| Outils communs | messagerie et bureautique (200 k€), réseau et postes du siège | tous les salariés | fonctionnement général |

Lecture : la moitié du temps de la DSI du siège et la quasi-totalité des 1,5 M€ des missions servent directement les projets. Une large part des 4,4 M€ est donc un **moyen des programmes**, et non une charge de structure. Pour chaque service, on présente au conseil :
- son coût ;
- ce qu'il rend (bases équipées, transferts versés, rapports remis) ;
- un indicateur de résultat.

Il s'agit d'une présentation de gestion destinée au conseil ; le classement comptable des frais n'est pas à traiter.

**Réponse à M. VALCROZE** : l'opposition entre informatique et bénéficiaires est trompeuse.
- Les transferts monétaires à 160 000 ménages supposent des listes, des téléphones et des liaisons : sans SI, pas de programme.
- En 2026, les bailleurs ont refusé environ 2,2 M€ de dépenses, financées sur les dons, soit la moitié des dépenses du SI. La moitié de ces refus vient de pièces manquantes, c'est-à-dire d'une chaîne d'information défaillante (annexe 3.2). Un euro du SI qui évite un euro refusé est un euro rendu aux bénéficiaires.
- La protection des données des ménages est elle-même une protection des bénéficiaires (annexe 3.3).

L'administrateur a toutefois raison sur un point : ce n'est pas un blanc-seing. Chaque service doit être justifié par un objectif du plan et suivi par un indicateur, et le ratio de frais reste surveillé, sans être le seul critère.

*3.1 b) – La revue du dispositif de pilotage et l'amélioration continue*

**La revue** (b-1) :

| Élément | Proposition |
|---|---|
| Fréquence | revue **trimestrielle** au comité de direction ; revue **annuelle** au conseil d'administration (celle de décembre demandée par la présidente) ; revue annuelle des objectifs et des indicateurs eux-mêmes |
| Participants | comité de direction (directeur général, directrices des finances et des opérations, directeur de la collecte, vous) ; responsable des systèmes d'information ; une fois par an, les chefs de mission et les responsables informatiques de mission, qui portent les dépenses des bases |
| Ce qui est revu | dépenses du SI par service et par mission, siège et missions ensemble, comparées aux prévisions de l'année (sans analyse d'écarts) ; avancement des objectifs du SI tirés du plan ; indicateurs de service ; actions décidées à la revue précédente |
| Préalables | les objectifs de 2022 sont remplacés par des objectifs tirés de « KALIVÈNE 2030 » ; les missions enregistrent leurs dépenses du SI sous des libellés communs et les transmettent chaque trimestre, pour ne plus attendre la clôture ; le partage du temps de la DSI est écrit |

**La boucle d'amélioration continue** (b-2) suit la roue de Deming (annexe 3.6) :
- **planifier** : objectifs et prévisions par service, tirés du plan ;
- **faire** : dépenses et services rendus ;
- **vérifier** : revue trimestrielle des dépenses, des indicateurs et des actions ;
- **agir** : ajuster les actions et, chaque année, les objectifs, les indicateurs et la présentation au conseil.

Un indicateur qui ne sert plus est retiré, et un nouvel objectif du plan en appelle un nouveau. Ainsi, des objectifs restés figés depuis 2022 ne sont plus possibles.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des missions ayant transmis leurs dépenses du SI du trimestre** | missions ayant transmis au siège, dans les quinze jours suivant la fin du trimestre, leurs dépenses du SI du trimestre sous les libellés communs / 12 missions × 100 | envois trimestriels des missions, suivis par la direction des finances | trimestrielle | 100 % dès la fin de 2028, contre 0 % aujourd'hui (total connu à la clôture seulement) | processus |

**Réponses tolérées**
- Fondamentaux présentés avec la refacturation interne ou les inducteurs en principe, sans en faire l'objet de la réponse.
- Autres découpages des services (par programme : sécurité alimentaire, eau et assainissement, transferts monétaires ; ou par public : terrain, bailleurs, donateurs, siège), s'ils relient les dépenses aux programmes et au plan.
- Réponse à M. VALCROZE fondée sur le coût d'un SI défaillant (refus, rapports en retard, données perdues dans la mission du pays E), sans calcul de retour sur investissement.
- Revue semestrielle au comité de direction, si la fréquence est justifiée ; comité du SI distinct du comité de direction.
- Autres indicateurs complets, par exemple :
  - **taux de dépenses refusées par les bailleurs** = dépenses refusées / fonds des bailleurs × 100, source notifications des bailleurs consolidées par la direction des finances, trimestriel, cible 1 % en 2029 (2 % en 2026), axe financier ;
  - coût du SI par base équipée, axe financier ;
  - part des dépenses du SI rattachées à un service, cible 100 %.

**Erreurs fréquentes**
- *Fondamentaux récités sans être appliqués au suivi par nature de KALIVÈNE* (`JUR-T01`, `ET-39`).
- *Réponse réduite à baisser les dépenses du SI pour respecter le ratio* — juste : relier chaque dépense au service rendu et au plan (`JUR-T03`).
- *Analyse d'écarts, coût de possession ou retour sur investissement calculés* — non demandés ; l'analyse d'écarts relève de l'UE 3.
- *Classement comptable des frais ou règles comptables propres aux associations* — hors sujet (UE 4).
- *Indicateur sans cible ni source, ou générique* (`JUR-A02`, `ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion du SI | budget du SI, coûts par service, centre de coûts et centre de services | F09 § 0 et § 2 | notion de cours |
| Tableau de bord et revue | indicateur à cinq champs, critique d'un reporting, amélioration continue (roue de Deming) | F09 § 4.1 à 4.3 | notion de cours |

---

### 3.2 – La fiabilité de la chaîne de la dépense au rapport financier (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels ». Limites : l'analyse reste qualitative ; ni écriture, ni règle comptable, ni évaluation chiffrée des postes (UE 4) ; aucune règle d'un bailleur au-delà des faits de l'annexe ; la conformité financière et comptable n'est pas traitée.

**Annexes mobilisées** : annexe 3.2 (chaîne en sept étapes, dépenses refusées en 2026 par motif, rançongiciel de la mission du pays E et ses suites, rapports dus à trois bailleurs) et annexe 1.1 (logiciel de comptabilité sur un poste par mission, envoi mensuel par fichier, 110 M€ de fonds des bailleurs).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Principe de l'analyse d'impact présenté (processus critiques, conséquences dans le temps, durée d'interruption et perte de données subies) et appliqué à l'incident | 0,5 |
| a-2 | Impact sur les processus de la mission et du siège, et sur la continuité du suivi financier (quatre mois perdus, trois semaines sans comptabilité, reconstitution partielle) | 0,5 |
| a-3 | Impact sur les trois rapports aux bailleurs et postes des comptes exposés, exercices 2026 et 2027 touchés, sans quantification | 0,5 |
| b-1 | Fiabilisation définie (exhaustivité, exactitude, autorisation, traçabilité ; contrôles généraux et applicatifs, piste d'audit) et appliquée à la chaîne | 0,5 |
| b-2 | Deux contrôles reliés chacun à un motif de refus, avec nature et responsable | 0,5 |
| b-3 | Troisième contrôle relié au troisième motif, avec nature et responsable ; cohérence d'ensemble (piste d'audit de la pièce au rapport) | 0,5 |

**Réponse attendue**

*3.2 a) – L'impact de la perte de la comptabilité de la mission du pays E*

**Principe** (a-1) : une analyse d'impact (analyse d'impact sur l'activité, ou BIA) part des **processus** touchés par un incident. Elle mesure leurs conséquences **dans le temps** : sur l'activité, sur la continuité du service et, pour un SI comptable, sur les états financiers et les comptes rendus dus aux tiers. Elle compare enfin la **durée d'interruption** et la **perte de données** subies à ce qui serait acceptable (F12 § 4 ; F10 § 4).

Ici, la perte de données réelle est de **quatre mois** d'écritures et de pièces (novembre 2026 à février 2027). Elle tient à deux causes : la seule sauvegarde était branchée sur le poste, et la mission n'avait rien envoyé au siège depuis octobre. La durée d'interruption a été de trois semaines sans aucune comptabilité, puis de six mois de reconstitution, encore à moitié faite.

**Processus et continuité du suivi financier** (a-2) :

| Processus | Impact constaté ou prévisible |
|---|---|
| Paiement des fournisseurs et des partenaires locaux (mission) | paiements suspendus trois semaines, sauf urgence : activités des partenaires et approvisionnements des projets retardés ; risque de payer deux fois ou d'oublier une facture, faute de savoir ce qui a été payé |
| Suivi de la trésorerie (mission) | comptes bancaires et caisses des bases non suivis pendant trois semaines, alors que les espèces pèsent environ un quart des dépenses : un vol ou une erreur de caisse passerait inaperçu |
| Suivi de la consommation des budgets des projets (mission et siège) | impossible de dire ce qu'il reste à dépenser par convention et par ligne ; décisions des chefs de projet prises à l'aveugle |
| Consolidation au siège (direction des finances) | aucune donnée de la mission depuis octobre 2026 : les comptes de 2026, clôturés en mars 2027, n'ont pu intégrer novembre et décembre qu'à partir des données disponibles, puis de la reconstitution ; retard à prévoir aussi pour la clôture de 2027 |
| Continuité du suivi financier | la mission a travaillé en mode dégradé (papier), sans règle préparée ; la reconstitution dépend d'originaux papier dispersés dans les bases et de relevés bancaires ; elle reste partielle six mois après ; la mission n'avait ni plan de continuité ni plan de reprise |

**Rapports aux bailleurs et postes exposés** (a-3) :
- **Les trois rapports financiers finaux**, dus dans six semaines, couvrent une période à moitié reconstituée. Ils risquent d'être remis en retard, ou remis avec des dépenses sans pièce. Les paiements en espèces sont les plus fragiles : une partie des listes signées a été remise aux partenaires. Or la pièce manquante est déjà le premier motif de refus (la moitié des 2,2 M€ refusés en 2026). Les dépenses non justifiées risquent d'être refusées puis financées sur les dons, et la confiance de ces trois bailleurs, donc les financements futurs, est en jeu.
- **Postes des comptes exposés** (sans évaluation chiffrée) :
  - **trésorerie** de la mission (soldes des banques et des caisses des bases à justifier) ;
  - **dettes** envers les fournisseurs et les partenaires locaux (factures de la période, risque d'oubli ou de double paiement) ;
  - **charges des projets** de la période (exhaustivité et imputation des quelque 4 M€ de dépenses) ;
  - **fonds attendus des bailleurs** (part des dépenses qui ne pourra pas être justifiée).

  Deux des quatre mois relèvent de l'exercice 2026, dont la clôture était en cours en mars 2027, les deux autres de l'exercice 2027 : l'exhaustivité et le rattachement des charges à chaque exercice sont exposés, et la production des comptes de 2027 est menacée de retard. L'évaluation de ces postes et leur traitement relèvent de l'UE 4.

*3.2 b) – Trois contrôles qui fiabilisent la chaîne de la dépense au rapport*

**Définition** (b-1) : fiabiliser un système d'information comptable et décisionnel, c'est garantir que les données qu'il produit sont **exhaustives, exactes, autorisées, traçables** et rattachées à la bonne période (F10 § 2 et § 3). On s'appuie pour cela sur :
- des **contrôles généraux informatiques** : accès, changements, exploitation, dont les sauvegardes et une restauration éprouvée ;
- des **contrôles applicatifs** : à la saisie, au traitement, aux interfaces, en sortie ;
- la **séparation des tâches** ;
- une **piste d'audit** qui permet de remonter de chaque montant du rapport au bailleur jusqu'à la pièce, et inversement.

Chez KALIVÈNE, la chaîne compte sept étapes, des ressaisies, un tableur de correspondance et un poste unique non sauvegardé ailleurs : la piste d'audit se rompt à chaque passage.

| Contrôle | Motif de refus (annexe 3.2 B) | Nature | Responsable | Ce qu'il garantit |
|---|---|---|---|---|
| **« Pas de pièce, pas d'écriture »** (b-2) : le logiciel refuse toute dépense sans pièce numérisée jointe et numérotée de façon unique ; pour les espèces, la liste signée par les ménages est numérisée avant toute remise au partenaire, qui n'en reçoit qu'une copie ; chaque mois, avant l'envoi au siège, une autre personne que le comptable rapproche les pièces et les écritures et relance les manquantes ; les pièces sont conservées hors du poste comptable (annexe 3.3) | pièce manquante ou illisible (1 100 k€) | préventive et automatisée à la saisie ; détective et manuelle chaque mois | comptable de la mission pour la saisie ; responsable administratif (administrative) de la mission pour le rapprochement ; direction des finances pour la règle | exhaustivité et justification de chaque dépense ; piste d'audit de la pièce à l'écriture |
| **Lignes budgétaires de chaque convention chargées dans le logiciel** (b-2) : le budget signé, ligne par ligne, est chargé avec un code commun au siège et aux missions ; une dépense ne peut être imputée qu'à une ligne existante et ouverte sur la période de la convention ; toute imputation à une ligne sensible ou nouvelle est validée par le responsable du projet, autre que celui qui saisit | dépense imputée à une ligne qui ne la prévoit pas (600 k€) | préventive, automatisée (liste fermée par convention), puis manuelle (validation) | direction des finances pour le chargement des budgets ; responsable du projet pour la validation | exactitude de l'imputation ; suppression du tableur de correspondance du siège |
| **Une règle de change unique, appliquée automatiquement** (b-3) : la direction des finances fixe une règle commune à toutes les missions (par exemple le taux réel de chaque opération de change, documenté par le bordereau de la banque) ; table de taux unique tenue par la direction des finances ; aucun taux saisi à la main ; le taux et son justificatif restent attachés à l'écriture | taux de change non justifié (300 k€) | préventive et automatisée ; détective et manuelle au siège (revue mensuelle de la table des taux et des justificatifs) | direction des finances | exactitude et justification de la conversion, identique dans toutes les missions |

Ensemble, ces trois contrôles rétablissent une piste d'audit continue, de la pièce de la base au rapport du bailleur, sans ressaisie. À terme, la plateforme TRAMÈDE, qui portera les budgets des conventions, peut en automatiser une partie.

**Réponses tolérées**
- Analyse d'impact présentée par ses étapes (processus critiques, scénario, conséquences dans le temps, objectifs de reprise), ou par les seuls critères disponibilité, intégrité et traçabilité, si elle est appliquée aux processus de la mission.
- Postes nommés autrement, sans règle comptable : « fonds à recevoir des bailleurs », « dépenses des projets », « caisses et banques » ; mention de l'information à donner sur l'incident dans les comptes, en principe.
- Autres contrôles justes, s'ils sont reliés à un motif :
  - double validation des paiements en espèces au-delà d'un seuil ;
  - envoi des pièces numérisées au siège avec le fichier mensuel ;
  - contrôle par le siège, avant le rapport, d'un échantillon de dépenses ;
  - interface entre la comptabilité des missions et le progiciel, sans fichier.
- Règle de change tirée d'une convention, si le candidat la pose comme hypothèse explicite.
- Sauvegarde hors du poste, éprouvée par une restauration, proposée en plus des trois contrôles (contrôle général informatique), si les motifs de refus sont traités.

**Erreurs fréquentes**
- *Impact réduit au coût de l'attaque ou au seul chiffrement du poste* — juste : processus, continuité du suivi, rapports aux bailleurs, postes exposés (`JUR-T03`, `JUR-T08`).
- *Quantification de l'impact sur les comptes, écritures ou règles comptables propres aux associations* — non demandées (UE 4).
- *Règles d'un bailleur inventées* (« le bailleur impose le taux de la banque centrale ») — seuls les faits de l'annexe comptent.
- *Contrôles sans nature ni responsable, ou sans lien avec un motif de refus* (`JUR-T01`).
- *Fiabilisation confondue avec l'audit légal des comptes* (`ET-34`).
- *Réponse réduite au remplacement du logiciel par TRAMÈDE* — juste : contrôles, séparation des tâches et piste d'audit, puis outil (`JUR-T09`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact | processus critiques, conséquences dans le temps, durée d'interruption et perte de données | F12 § 4 ; F10 § 4 | notion de cours |
| Fiabilisation des SI comptables et décisionnels | contrôles généraux et applicatifs, séparation des tâches, piste d'audit | F10 § 2, § 3.1 et § 3.2 | notion de cours |

---

### 3.3 – La protection des données des bénéficiaires et la reprise d'une mission (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » ; `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : la mise en œuvre technique n'est pas exigée ; aucun paramétrage d'équipement, aucun essai technique ; le RGPD n'est mobilisé qu'en principe (droits des personnes, bases légales et pouvoirs de l'autorité de contrôle : UE 1) ; aucun droit du travail ni droit local.

**Annexes mobilisées** : annexe 3.3 (listes des ménages, circulation vers les partenaires, événements des pays C, G et B, comptes et accès), annexe 3.6 (RGPD, ISO/IEC 27001:2022, Zero Trust, PCA et PRA, RTO et RPO) et annexe 1.1 (160 000 ménages, 2 400 salariés nationaux, responsables informatiques de mission, liaisons satellite, serveurs de fichiers dans les grandes bases).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Architecture de confiance définie (identité vérifiée, moindre privilège, chiffrement, cloisonnement, traçabilité ; Zero Trust comme modèle et non comme produit) et appliquée à des menaces aussi physiques et humaines | 0,5 |
| a-2 | Minimisation et chiffrement, chacun relié à un fait de l'annexe | 0,5 |
| a-3 | Cloisonnement par mission et par partenaire, et authentification, chacun relié à un fait de l'annexe | 0,5 |
| b-1 | Gestion des identités et des accès : cycle de vie lié au contrat, rôles et moindre privilège, comptes nominatifs | 0,5 |
| b-2 | Départs et revues adaptés à la rotation (fin de contrat, revue trimestrielle, nettoyage des comptes existants), rôles des acteurs | 0,5 |
| b-3 | PCA et PRA distingués ; sauvegardes hors du pays et effacement à distance | 0,5 |
| b-4 | Reprise depuis une autre base ; RTO et RPO proposés et justifiés par processus | 0,5 |

**Réponse attendue**

*3.3 a) – L'architecture de confiance et quatre mesures*

**Définition** (a-1) : une architecture de confiance organise le système d'information pour que seules des personnes identifiées et authentifiées, autorisées au strict nécessaire, accèdent aux données dont elles ont besoin, depuis des équipements maîtrisés. Les données restent protégées même si un équipement, un réseau ou un tiers est compromis. Elle combine authentification, chiffrement, cloisonnement (segmentation), moindre privilège et traçabilité (F12 § 3). Le **modèle Zero Trust** en est le cadre de référence : aucune confiance n'est accordée d'office selon la place sur le réseau, et chaque accès est vérifié selon le contexte. C'est un **modèle d'architecture, et non un produit**, qui se met en place progressivement (annexe 3.6).

Chez KALIVÈNE, la confiance est aujourd'hui implicite : quiconque détient le fichier, le téléphone ou le mot de passe partagé voit tout. Les menaces sont autant **physiques et humaines** (groupe armé, perte, évacuation) que numériques.

Les données sont des données personnelles des bénéficiaires, dont la divulgation peut mettre des personnes en danger. Les principes du RGPD (minimisation, protection contre l'accès non autorisé) s'appliquent en principe, sans analyse juridique (annexe 3.6).

| Mesure | Fait de l'annexe 3.3 | Risque traité |
|---|---|---|
| **Minimisation** (a-2) : chaque partenaire reçoit les seuls ménages qu'il sert et les seuls champs utiles à la distribution (identifiant, nom, téléphone pour le transfert), sans composition du ménage ni coordonnées GPS ; les listes et les formulaires sont purgés à la fin du projet | listes complètes de la base envoyées chaque mois par messagerie à une trentaine de partenaires, même quand ils ne servent que quelques villages | divulgation massive par un seul partenaire contraint ou négligent, comme dans le pays C |
| **Chiffrement** (a-2) : chiffrement des téléphones de collecte (avec code de verrouillage), des postes portables, des serveurs de fichiers et des fichiers transmis | téléphone perdu dans le pays B avec 300 formulaires non chiffrés ; serveur abandonné allumé et non chiffré dans le pays G ; liste du district sur le portable du partenaire, sans mot de passe, dans le pays C | lecture des données par quiconque trouve ou saisit l'équipement |
| **Cloisonnement des accès par mission et par partenaire** (a-3) : les listes ne circulent plus par messagerie ; elles sont tenues dans un espace commun où chaque mission ne voit que ses ménages, chaque base que les siens et chaque partenaire que sa liste, avec des droits de lecture limités et tracés | listes envoyées en entier par messagerie ; copies multiples dans les boîtes des salariés (pays G) | propagation de la fuite d'une mission ou d'un partenaire à l'ensemble ; copies incontrôlées |
| **Authentification** (a-3) : comptes nominatifs pour tous, plus aucun mot de passe partagé ; authentification à plusieurs facteurs pour les expatriés, pour l'accès aux listes et pour l'administration des serveurs ; un second facteur compatible avec les liaisons des bases (code reçu par message, application sans connexion) | mot de passe unique inchangé depuis 2024, connu de deux anciens salariés (pays C) ; expatriés connectés avec un mot de passe seul depuis des lieux publics | usurpation d'un compte, accès d'anciens salariés, impossibilité de savoir qui a consulté une liste |

*3.3 b) – La gestion des identités et des accès, puis la reprise d'une mission évacuée*

**Gestion des identités et des accès** (b-1 et b-2) :
- **Un annuaire unique** pour la messagerie, l'application de collecte et les serveurs de fichiers (et demain TRAMÈDE). Il est tenu par la DSI du siège, et les responsables informatiques de mission y sont correspondants : la création des comptes ne dépend plus de chaque mission.
- **Un cycle de vie lié au contrat** :
  - à l'arrivée, le compte est créé sur la déclaration de recrutement de la mission, avec une **date de fin égale à la fin du contrat** ou du projet ;
  - en cas de mobilité, les droits changent avec le poste ;
  - au départ, le compte est désactivé à la date de fin, sans attendre que la mission prévienne. C'est décisif quand un quart des salariés nationaux part chaque année (600 sur 2 400 en 2026).
- **Des rôles types** et le **moindre privilège** : agent de collecte, comptable, chef de base, partenaire. Chacun n'accède qu'à sa base ou à sa liste, et les comptes partagés disparaissent.
- **Des revues** : revue trimestrielle des comptes de chaque mission par le chef de mission et le responsable informatique, rapprochée de la liste du personnel ; nettoyage immédiat des 350 comptes de messagerie de salariés partis et des comptes de l'application de collecte.
- **Des acteurs** : vous portez la règle ; la DSI tient l'annuaire ; les missions déclarent les arrivées et les départs ; la déléguée à la protection des données vérifie les accès aux listes.

**Plan de reprise d'une mission dont une base est évacuée** (b-3 et b-4). Il faut d'abord distinguer :
- le **PCA**, qui maintient pendant la crise les activités essentielles, au besoin en mode dégradé : verser les transferts depuis une autre base, payer les fournisseurs urgents ;
- le **PRA**, qui rétablit le système d'information et les données après le sinistre.

Les deux s'appuient sur les mêmes copies et sont intégrés au plan de sécurité de chaque base, établi avec M. RENVALLE.

| Élément | Proposition | Fait qui le justifie |
|---|---|---|
| Sauvegardes hors du pays (b-3) | copies chiffrées, automatiques et quotidiennes quand la liaison le permet, des listes, des formulaires, de la comptabilité et des pièces, vers un hébergement hors du pays, avec une copie hors ligne ; restauration éprouvée chaque année ; le moins de données possible sur place | aucune copie hors du pays du serveur du pays G ; sauvegarde du pays E chiffrée en même temps que le poste |
| Effacement à distance (b-3) | téléphones et postes inscrits dans un outil de gestion de flotte mobile, qui permet de les verrouiller et de les effacer à distance ; serveurs et postes chiffrés ; liste d'évacuation qui dit qui éteint quoi et ce qu'on emporte | serveur laissé allumé et en clair dans le pays G ; téléphone perdu dans le pays B |
| Reprise depuis une autre base (b-4) | une base de repli désignée à l'avance pour chaque base, avec des téléphones de réserve et des droits préparés ; reprise à partir des copies, et non des messageries ; mode dégradé écrit pour les transferts (listes de la dernière copie, contrôle renforcé des paiements) | reprise au bout de six semaines dans le pays G, à partir des fichiers retrouvés dans les messageries |
| Objectifs (b-4) | **listes des ménages et versement des transferts** : RTO de 72 heures, RPO de 24 heures, car les ménages dépendent des transferts et les listes changent à chaque distribution ; **comptabilité de la mission** : RTO d'une semaine, RPO de 24 heures (un jour de saisie au plus), car quatre mois perdus ont menacé trois rapports ; **messagerie** : déjà en ligne, reprise immédiate depuis tout poste | transferts suspendus trois semaines ; quatre mois d'écritures perdus |

Le plan est éprouvé chaque année par un exercice d'évacuation qui comprend une restauration des données dans la base de repli.

**Réponses tolérées**
- Architecture de confiance définie sans nommer le modèle Zero Trust, si le principe de vérification de chaque accès est présent.
- Pseudonymisation des listes (identifiant à la place du nom) au titre de la minimisation ; journalisation des consultations au titre du cloisonnement.
- Autres valeurs de RTO et de RPO, si elles sont justifiées par processus et réalistes au regard des liaisons des bases (par exemple RPO d'une semaine pour la comptabilité, avec envoi hebdomadaire).
- Base de repli remplacée par la reprise depuis la capitale ou depuis le siège, en ligne, si les liaisons et la sécurité sont discutées.
- « Gestion de flotte mobile » nommée MDM (*Mobile Device Management*), si le sigle est précisé.
- Mention, en principe et sans analyse juridique, de la notification des violations de données dans les 72 heures (annexe 3.6) dans la procédure d'incident ou dans le PRA.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit à acheter* (`ET-04`, `JUR-S03`).
- *Mesures sans lien avec un fait de l'annexe, ou liste générique* (`JUR-T01`, `JUR-S05`).
- *PCA et PRA confondus, RTO et RPO inversés ou donnés sans justification* (`ET-02`, `ET-03`, `JUR-S02`).
- *Mot de passe complexe présenté comme une authentification forte* (`ET-28`).
- *MDM laissé sans précision* (confusion avec la gestion des données de référence) (`ET-13`).
- *Analyse juridique du RGPD (bases légales, droits des personnes, sanctions)* — hors sujet en UE 5 (UE 1).
- *Paramétrage d'équipements ou essais techniques détaillés* — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Le modèle Zero Trust, avis de l'ANSSI (2021) | modèle d'architecture, non un produit | `zero_trust_anssi` ; F12 § 3 | en vigueur |
| ISO/IEC 27001:2022 | mesures de sécurité (accès, chiffrement, sauvegardes, appareils mobiles) dans un système de management fondé sur les risques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| RGPD (règlement (UE) 2016/679) | minimisation, protection contre l'accès non autorisé, en principe | `rgpd` ; F15 § 4 | en vigueur |
| Gestion des identités et des accès, PCA et PRA, RTO et RPO | cycle de vie des comptes, revues, continuité et reprise | F12 § 3 et § 4 | notion de cours |

---

### 3.4 – L'audit du système d'information de la mission du pays K (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » ; `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI ». Limites : l'exécution d'essais techniques détaillés n'est pas attendue ; ni la démarche détaillée de l'audit, ni son calendrier, ni ses critères ne sont demandés ; aucun audit légal des comptes.

**Annexes mobilisées** : annexe 3.4 (huit notes brutes et conditions de la mission), annexes 3.2 et 3.3 (rançongiciel du pays E, événements des pays C, G et B, qui éclairent la gravité des constats) et annexe 1.1 (responsable informatique rattaché au chef de mission, douze missions) ; l'annexe 3.4 indique que l'audit a été confié par le directeur général.

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois fiches complètes (constat, cause, risque, recommandation, responsable), chacune regroupant des notes de l'annexe | 0,5 |
| a-2 | Hiérarchisation justifiée (gravité pour les personnes, probabilité au vu des incidents des autres missions) | 0,5 |
| b-1 | Deux facteurs de succès propres à un audit à distance puis sur une base, avec la manière de les réunir | 0,5 |
| b-2 | Deux points de vigilance propres à ce contexte, avec la manière d'y répondre | 0,5 |

**Réponse attendue**

*3.4 a) – Trois fiches de constat hiérarchisées*

Une fiche de constat relie un **fait** observé et prouvé à sa **cause**, au **risque** qu'il fait courir, à une **recommandation** et à un **responsable** ; les fiches sont hiérarchisées pour que le destinataire sache par où commencer (F10 § 1.2 et § 5). Les huit notes se regroupent en trois problèmes ; la note 6 (langue des formulaires) relève de l'inclusion (question 3.5).

| | Fiche 1 – priorité 1 | Fiche 2 – priorité 2 | Fiche 3 – priorité 3 |
|---|---|---|---|
| Notes regroupées | 2, 3 | 1, 4 (et 7 pour la procédure de sauvegarde introuvable) | 5, 7, 8 |
| Constat | 12 comptes de l'application de collecte sur 40 appartiennent à des salariés partis ; un compte « terrain » est partagé ; les listes des ménages sont envoyées en entier, chaque mois, aux deux partenaires, par messagerie | le serveur de fichiers est sauvegardé dans la même pièce, sans restauration jamais essayée ; le poste comptable ne reçoit plus de mises à jour de sécurité depuis 2024 et le mot de passe du comptable est collé sous le clavier | aucun inventaire du matériel (25 téléphones sur 60 introuvables) ; aucune règle de rangement ni de nommage ; documents introuvables ; successeur arrivé sans consigne écrite |
| Cause | aucune procédure de départ ; aucune règle de partage des listes ; poste de responsable informatique vacant deux mois | aucune règle de sauvegarde ni de suivi par le siège ; équipement non renouvelé ; habitudes non encadrées | tout repose sur la mémoire d'une personne, qui est partie ; aucune règle commune au siège et aux missions |
| Risque | divulgation des listes de ménages dans une zone de conflit, avec mise en danger de personnes ; consultation par d'anciens salariés impossible à détecter | perte de la comptabilité et des fichiers, par un rançongiciel comme dans le pays E ou par une évacuation comme dans le pays G ; rapports aux bailleurs compromis | téléphones perdus avec des données de ménages ; achats en double ; perte du savoir-faire à chaque départ |
| Recommandation | fermer d'ici un mois les 12 comptes et le compte partagé ; comptes nominatifs ; listes réduites aux ménages et aux champs utiles, transmises par un espace cloisonné ; revue trimestrielle des comptes | copie automatique hors du pays et copie hors ligne ; restauration éprouvée chaque trimestre ; remplacement ou mise à jour du poste comptable ; mot de passe personnel et second facteur | inventaire physique de tout le matériel de la mission ; procédure écrite de passation des postes clés ; règles communes de rangement et de nommage |
| Responsable | chef de mission du pays K, avec le responsable informatique de la mission ; règles fixées avec la déléguée à la protection des données | responsable informatique de la mission ; DSI du siège pour la solution de sauvegarde | chef de mission et logistique de la mission, avec la responsable de la logistique du siège pour l'inventaire |

**Hiérarchisation** (a-2) :
- La fiche 1 vient en premier : son risque touche la **sécurité des personnes**, il est irréversible une fois les données divulguées, et la pression d'un groupe armé a déjà été constatée dans le pays C.
- La fiche 2 suit : la perte de données s'est déjà produite dans les pays E et G, et elle menace les rapports aux bailleurs et les comptes, mais elle reste réparable en partie.
- La fiche 3 porte sur l'organisation : elle aggrave les deux autres, mais ses effets sont moins immédiats.

*3.4 b) – Facteurs de succès et points de vigilance d'un audit d'abord à distance, puis sur une base*

| | Élément | Manière de le réunir ou d'y répondre |
|---|---|---|
| Facteur de succès 1 (b-1) | **Une phase à distance qui prépare et cible le terrain** | liste des documents envoyée dès le lancement, avec un correspondant désigné dans la mission ; entretiens courts, planifiés aux heures où la liaison tient ; la phase à distance sert à choisir ce que l'on vérifiera sur place (sauvegardes, comptes, matériel), pour utiliser au mieux une semaine sur une base |
| Facteur de succès 2 (b-1) | **L'appui de la direction et des compétences adaptées** | lettre de mission du directeur général, relayée par la directrice des opérations et le chef de mission (accès aux bases, disponibilité des équipes) ; auditrice accompagnée d'un binôme qui lit l'arabe et connaît le terrain, indépendant de la mission auditée (salarié d'une autre mission ou du siège) |
| Point de vigilance 1 (b-2) | **La sécurité limite l'accès et biaise l'échantillon** : deux bases sur quatre inaccessibles, déplacements fixés chaque matin | la sécurité de l'auditrice prime : suivre les consignes du responsable de la sécurité ; compléter par des entretiens à distance avec les bases inaccessibles et des photos ou inventaires qu'elles envoient ; dire dans le rapport que les constats portent sur deux bases sur quatre |
| Point de vigilance 2 (b-2) | **La fiabilité et l'indépendance des preuves** : traductions faites par un responsable de la mission auditée, documents introuvables, interlocuteurs qui changent | traduction par une personne indépendante ; déclarations recoupées par l'observation sur place (matériel présent, sauvegarde, comptes) ; constats relus et validés par écrit avec les interlocuteurs présents avant le départ, puis restitution au chef de mission à son retour, contradictoire |

**Réponses tolérées**
- Autre regroupement des notes, s'il est cohérent. Par exemple, une fiche « accès et mots de passe » (notes 2 et 4) et une fiche « données des bénéficiaires et sauvegardes » (notes 1 et 3), ou une fiche sur la langue des formulaires (note 6), si trois fiches complètes sont rédigées.
- Fiches 1 et 2 inversées, si l'ordre est justifié (incident déjà survenu dans le pays E, échéance des rapports aux bailleurs).
- Fiche présentée en texte plutôt qu'en tableau ; priorité assortie d'une échéance.
- Autres facteurs de succès ou points de vigilance justes :
  - coupures de la liaison (envoi des documents en formats légers, échanges différés) ;
  - confidentialité des données emportées par l'auditrice (copies chiffrées, aucune liste de ménages hors de la mission) ;
  - suites données aux recommandations (plan d'action suivi par la direction générale).

**Erreurs fréquentes**
- *Huit constats recopiés sans regroupement, ni cause ni risque* (`JUR-T03`, `JUR-T08`).
- *Hiérarchie non justifiée, ou fondée sur l'ordre des notes*.
- *Démarche complète de l'audit, calendrier ou critères d'audit exposés* — non demandés (`JUR-T07`).
- *Essais techniques proposés comme diligences* (restauration forcée sur un serveur en service, outils de recherche de failles) — hors programme.
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Fiche de constat et hiérarchisation | constat, cause, risque, recommandation, priorité, responsable | F10 § 1.2 et § 5 | notion de cours |
| Facteurs de succès et points de vigilance de l'audit SI | indépendance, compétences, accès aux données, adhésion des audités | F10 § 0 | notion de cours |

---

### 3.5 – Un numérique sobre, inclusif et adapté au terrain (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul d'empreinte ; aucun cadre de durabilité appliqué à l'association ni assujettissement à déterminer ; ni méthode ni recette du projet TRAMÈDE ; le RGESN et la loi REEN sont situés en principe ; aucune analyse juridique des transferts de données.

**Annexes mobilisées** : annexe 3.5 (énergie des bases, équipements et fin de projet, liaisons facturées au volume, langues, téléphones simples, enquête de vulnérabilité, page de 40 secondes, choix de la région d'hébergement), annexe 3.6 (RGESN, loi REEN, RGPD) et annexe 1.1 (40 bases, liaisons satellite, 3 300 postes et 1 900 téléphones, projet TRAMÈDE).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Green IT et sobriété numérique distingués (la sobriété interroge d'abord le besoin, elle ne se réduit pas à l'économie d'énergie) et appliqués aux bases | 0,5 |
| a-2 | Bonnes pratiques sur l'énergie et sur le cycle de vie des équipements, chacune tirée d'un constat | 0,5 |
| a-3 | Bonne pratique sur le volume des échanges, tirée d'un constat | 0,5 |
| b-1 | Outils inclusifs : langues des équipes et des ménages, téléphones simples des ménages et des partenaires | 0,5 |
| b-2 | Usage éthique des données (enquête allégée, position GPS, information des ménages) et gouvernance qui porte l'exigence | 0,5 |
| c-1 | Exigence sur l'hébergement de production (région, énergie, engagements de l'éditeur) | 0,5 |
| c-2 | Exigence d'allègement des pages, mesurée dans une base, RGESN situé en principe | 0,5 |

**Réponse attendue**

*3.5 a) – Trois bonnes pratiques propres aux bases de terrain*

**Notions** (a-1) :
- Le **Green IT** réduit l'empreinte environnementale du système d'information lui-même : équipements, énergie, logiciels, usages.
- La **sobriété numérique** va plus loin : elle interroge d'abord le **besoin** (renoncer, dimensionner au juste nécessaire) avant de chercher l'efficacité. Elle ne se réduit pas à économiser l'énergie (F14 § 3).
- Pour les équipements, la fabrication pèse lourd dans l'empreinte du numérique : **allonger la durée de vie** est souvent le premier levier.

Dans les bases, la sobriété a un intérêt immédiat : le carburant arrive par la route, les liaisons sont payées au volume, et le matériel coûte cher à acheminer.

| Bonne pratique | Constat de l'annexe 3.5 | Ce qu'elle change |
|---|---|---|
| **Énergie** (a-2) : extinction du serveur et de la climatisation hors des heures de travail, sauf les équipements de liaison indispensables ; moins de serveurs locaux, les données étant tenues dans un espace commun sauvegardé hors du pays (question 3.3) ; équipements peu consommateurs choisis pour fonctionner sur panneaux solaires et batteries | salle informatique : environ un tiers de l'électricité du groupe électrogène, serveur et climatisation allumés jour et nuit alors que les bureaux ferment à 18 heures ; 32 bases sur groupes électrogènes | moins de carburant acheminé et brûlé, plus d'autonomie des bases solaires ; sobriété : on se demande si chaque base a besoin d'un serveur |
| **Cycle de vie des équipements** (a-2) : catalogue commun d'équipements robustes et réparables ; durée d'usage portée de trois à cinq ans ; formation des responsables informatiques de mission à la réparation ; inventaire par base ; à la clôture d'un projet, matériel réaffecté à un autre projet ou à une autre mission, données effacées avant tout don ; retour groupé des équipements hors d'usage vers une filière de reprise | postes remplacés au bout de trois ans ; 300 postes et 200 téléphones sortis du suivi à la clôture de 20 projets ; aucun réparateur ni aucune filière ; 350 postes achetés directement par les missions | moins d'achats et moins de déchets, moins de données qui partent avec le matériel abandonné |
| **Volume des échanges** (a-3) : mises à jour téléchargées une seule fois par base puis distribuées localement, aux heures creuses ; liens vers un espace partagé à la place des pièces jointes ; photos et pièces numérisées à la résolution suffisante, en noir et blanc pour les pièces ; une seule copie de référence, avec une durée de conservation et une purge | liaisons facturées au volume (550 k€ en 2026) ; mises à jour et pièces jointes : deux tiers du volume ; pièces conservées en plusieurs copies sans durée de conservation | moins de volume payé et transmis, liaisons libérées pour les usages utiles, moins de stockage |

*3.5 b) – Des outils inclusifs et éthiques*

**Inclusion** (b-1) :
- **Langues** : les interfaces, les formulaires, les procédures et l'aide sont proposés dans la langue de travail de chaque mission (français, anglais, arabe). Les messages aux ménages sont rédigés dans les langues qu'ils parlent, ou envoyés en message vocal pour ceux qui ne lisent pas. Les salariés nationaux participent à la conception et aux essais des formulaires. Les erreurs de saisie de la mission du pays K (note 6 de l'annexe 3.4) en montrent l'enjeu.
- **Téléphones simples** : rien n'exige un téléphone récent ou une connexion à internet de la part des ménages et des partenaires (70 % des ménages de la mission du pays A n'ont qu'un téléphone simple). L'avis de transfert arrive par message texte ou par appel vocal. Une ligne gratuite permet de poser une question ou de signaler un problème. Les partenaires reçoivent leurs listes sous une forme lisible sur leurs équipements.

**Éthique et gouvernance** (b-2) :
- **Usage des données** :
  - on ne collecte que ce qui sert : les 30 questions qui ne servent à rien sont retirées de l'enquête de 120 questions ;
  - la position GPS n'est plus enregistrée par défaut, mais seulement quand l'activité l'exige (protection des données dès la conception et par défaut, en principe) ;
  - l'information des ménages leur est donnée oralement, dans leur langue, sur ce que l'on fait de leurs données et sur leur durée de conservation ;
  - aucune réutilisation n'est faite pour d'autres fins.

  Le principe est de ne pas nuire : une donnée inutile est un risque pour les personnes sans bénéfice pour elles.
- **Gouvernance** :
  - un comité du numérique responsable est rattaché au comité de direction et piloté par vous. Il réunit la DSI, la déléguée à la protection des données, le responsable de la sécurité des équipes, la direction des opérations, la logistique, et des représentants des salariés nationaux et des partenaires ;
  - il adopte une charte du numérique responsable et éthique, approuvée par le directeur général et présentée au conseil d'administration ;
  - il vérifie, à chaque nouvel outil ou formulaire, la langue, l'accès par téléphone simple et la minimisation des données ;
  - ces exigences entrent dans le tableau de bord du SI.

*3.5 c) – Deux exigences de transition numérique responsable pour la plateforme TRAMÈDE*

**Hébergement de production** (c-1) : le choix de la région reste ouvert jusqu'à la mise en service, puis il est figé. Deux demandes vont de pair :
- **retenir la région européenne**, plus proche du siège et des missions d'Afrique et du Proche-Orient ; elle garde dans l'Union les données de la plateforme (projets, conventions, salariés, et données de bénéficiaires si la plateforme en reçoit un jour), ce qui simplifie en principe le respect du RGPD (sans analyse juridique) ;
- **obtenir de l'éditeur, par un avenant au contrat, des engagements environnementaux** :
  - publication annuelle de l'origine de l'électricité et de l'efficacité énergétique du centre de données ;
  - part d'énergie bas carbone ;
  - durée de conservation et purge des données ;
  - information avant tout changement de centre de données.

Ces critères sont suivis par le comité du numérique responsable. Faute d'engagement, ils pèseront lors du renouvellement du contrat.

**Allègement des pages** (c-2) : une page de suivi doit s'afficher dans une base en **moins de 10 secondes**, contre 40 aujourd'hui. Les leviers sont les suivants :
- texte et chiffres affichés d'abord, cartes et graphiques chargés seulement à la demande ;
- plus d'animations, images compressées ;
- une version « bas débit » pour les bases ;
- un service utilisable sur des équipements anciens.

Le temps d'affichage est **mesuré dans une base**, et non au siège. Le **RGESN** (version 2024, annexe 3.6) sert de référence : c'est un référentiel de critères d'écoconception, ni norme ni logiciel, qui couvre notamment l'architecture, l'interface, les contenus et l'hébergement. On demande à l'éditeur sa déclaration d'écoconception et l'on retient les critères du RGESN dans les exigences du paramétrage. La loi REEN (annexe 3.6) encourage l'écoconception des services numériques, sans que l'association ait d'obligation à déterminer.

**Réponses tolérées**
- Autres bonnes pratiques justes, une par domaine : priorité du solaire pour la salle informatique ; achat d'équipements reconditionnés ; synchronisation de l'application de collecte aux heures creuses ; compression automatique des pièces jointes.
- Toute autre cible de temps d'affichage justifiée, mesurée dans une base.
- Mutualisation entre missions voisines (stock commun d'équipements, maintenance partagée), si elle répond à un constat.
- Accessibilité des outils aux personnes en situation de handicap, citée en principe, en plus des langues et des téléphones simples.
- Gouvernance confiée au comité du SI existant ou au comité de direction plutôt qu'à un comité dédié, si les acteurs (DPO, sécurité des équipes, terrain) sont associés.
- Région d'hébergement nord-américaine écartée aussi pour la latence ou pour la souveraineté des données, en principe et sans analyse juridique.
- Indicateurs associés aux pratiques (durée d'usage moyenne des postes, volume transmis par base, temps d'affichage dans une base), s'ils sont complets.

**Erreurs fréquentes**
- *Sobriété confondue avec la seule économie d'énergie* ; pratiques limitées aux gestes des utilisateurs (`ET-12`).
- *Pratiques génériques de siège* (visioconférence, impression) sans lien avec les bases (`JUR-T01`).
- *Empreinte réduite à l'électricité des bases, chiffres non sourcés ou calcul d'empreinte* — non demandés ; aucun chiffre de l'étude ADEME-Arcep n'est attendu (`ET-38`).
- *Hébergement « souverain » réduit à un hébergement en France* (`ET-37`).
- *Méthode ou recette du projet TRAMÈDE traitées* — hors de la question (dossier 1).
- *Analyse juridique des transferts de données, ou cadre de durabilité affirmé applicable sans repère daté* — hors sujet (`ET-41`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT et sobriété numérique | réduire l'empreinte du SI ; interroger le besoin | F14 § 3 | notion de cours |
| Cloud et centres de données | région d'hébergement, énergie, transparence de l'éditeur | F14 § 5 | notion de cours |
| Référentiel général d'écoconception de services numériques (RGESN), version 2024 | critères d'écoconception, équipements anciens, déclaration d'écoconception | `rgesn_2024` ; F14 § 2 | en vigueur |
| Loi n° 2021-1485 du 15/11/2021 (REEN) | écoconception, limitation du renouvellement des terminaux | `loi_reen` ; F14 § 2 | en vigueur |
| RGPD (règlement (UE) 2016/679) | minimisation, protection dès la conception, en principe | `rgpd` ; F15 § 4 | en vigueur |
| Gouvernance du SI orientée RSE | comité numérique responsable, inclusion, éthique | F14 § 0 | notion de cours |
