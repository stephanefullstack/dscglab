# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 136 — Dossier 1 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, définition et SAM ; § 5, maturité numérique ; § 7, gabarit de réponse ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 3, COBIT 2019 ; § 5, ITIL et CMMI ; § 6, comitologie), F03 architecture (§ 1, urbanisation ; § 2, cartographies ; § 3, intégration), F04 ESN et contrats (§ 1, typologie ; § 3, niveaux de service et pénalités ; § 4, clauses critiques ; § 6, risques de la relation), F05 projets et changement (§ 1, acteurs ; § 2, cycle en V, agile, hybride ; § 9, pièges), F06 connaissances (§ 1, tacite et explicite ; § 2.1, architecture fonctionnelle ; § 2.2, gouvernance ; § 2.3, appropriation ; § 6, pièges), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 4, gouvernance ; § 5, AI Act), F15 RGPD opérationnel (principes), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 L'alignement du système d'information sur « Cap 2032 » | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) | 3,5 |
| 1.2 La maturité des pratiques de la production et de la gestion | `1.2.d` Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) | 2,5 |
| 1.3 La localisation des textes | `1.3.f` Analyse des processus métiers et rôle des architectures SI dans leur rationalisation | 1,5 |
| 1.4 L'IA générative dans la production | `1.3.d` Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … | 1 |
| 1.5 Le renouvellement du contrat avec QUALDRAN Tests | `1.4.d` Méthodologie de négociation contractuelle et analyse des risques | 1,5 |
| 1.6 Les méthodes des deux projets | `1.5.b` Méthodologies de gestion de projet (cycle en V, agile, hybride) | 1,5 |
| 1.7 Les outils de gestion des connaissances au service des bilans de projet et des deux studios | `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums | 1,5 |
| **Dossier 1 – Aligner, évaluer et faire évoluer le système d'information** |  | **13** |

Répartition indicative : connaissances (modèle SAM, intérêt de la maturité et deux référentiels, fonctionnement d'un grand modèle d'IA générative, trois méthodes de projet, part de définition des autres questions) environ 3,5 points (items 1.1 a-1, 1.2 a-1, 1.4 a-1, 1.6 a-1 et la part de définition de 1.3 a-1 et de 1.7 a-1) ; analyse des annexes et recommandations environ 9,5 points, soit 73 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 min.

Aucun droit des sociétés n'est attendu : la forme de société par actions simplifiée, les salariés associés et l'éditeur actionnaire sont des faits donnés par l'énoncé. Aucun calcul de rentabilité, aucune analyse stratégique générale du secteur, aucun chiffrage de projet, aucune gestion des compétences, aucun droit du travail ni règle de paie, aucun droit des contrats ou de la propriété intellectuelle au-delà du principe, aucune procédure de choix d'un prestataire et aucune démarche de certification ne sont demandés.

---

### 1.1 – L'alignement du système d'information sur « Cap 2032 » (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (extrait de « Cap 2032 », constats sur le SI), 1.1 (objectifs de « Cap 2032 », système d'information, canaux de vente) et 1.8 (alignement stratégique).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèle SAM présenté : alignement défini, deux axes (ajustement stratégique, intégration fonctionnelle), quatre domaines, perspectives d'alignement (1 pt si les trois éléments sont exacts ; 0,5 si les perspectives manquent ou si les axes sont confondus) | 1 |
| a-2 | Trois signes de désalignement tirés de l'annexe 1.2, chacun situé dans le modèle (domaine ou axe concerné) (1 pt pour trois signes situés ; 0,5 pour deux, ou pour trois sans lien avec le modèle) | 1 |
| a-3 | Perspective d'alignement identifiée et justifiée par la situation de BRUMELOR | 0,5 |
| a-4 | Trois actions d'alignement, chacune reliée à un signe et à un objectif de « Cap 2032 », qui ne se réduisent pas à l'achat d'outils (1 pt pour trois ; 0,5 pour deux) | 1 |

**Réponse attendue**

*Le modèle d'alignement stratégique* (1 pt)

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie de l'organisation et de son système d'information ; il est dynamique (il se refait à chaque changement de stratégie) et organisationnel autant que technique (annexe 1.8 ; F01 § 1). Le **modèle SAM** de Henderson et Venkatraman (1993) le décrit par :
- **deux axes** : l'**ajustement stratégique**, entre les choix tournés vers l'extérieur (marché, offre, positionnement) et l'organisation interne (structures, processus) ; l'**intégration fonctionnelle**, entre le domaine des métiers et celui des technologies de l'information ;
- **quatre domaines** : la stratégie de l'organisation ; la stratégie des technologies de l'information ; l'organisation et les processus métiers ; l'infrastructure et les processus du SI ;
- des **perspectives d'alignement**, chemins qui relient trois domaines selon le domaine qui impulse le changement : **exécution de la stratégie** (stratégie de l'organisation → organisation → infrastructure du SI), **transformation technologique** (stratégie de l'organisation → stratégie des TI → infrastructure du SI), **potentiel concurrentiel** (stratégie des TI → stratégie de l'organisation → organisation), **niveau de service** (stratégie des TI → infrastructure du SI → organisation).

*Trois signes de désalignement* (1 pt)

« Cap 2032 » change la stratégie de l'organisation : BRUMELOR ne vend plus seulement des jeux, il entretient une relation continue avec ses joueurs (mises à jour toutes les six semaines, abonnement pour tous les jeux, 400 000 abonnés visés en 2032 contre 120 000 fin 2028, assistance tous les jours, données suivies chaque jour). Le SI n'a pas suivi.

| Signe | Faits de l'annexe 1.2 | Place dans le modèle |
|---|---|---|
| **1. Une stratégie arrêtée sans stratégie du SI** | plan rédigé par la présidente, le directeur administratif et financier et la directrice du marketing, sans M. MERSANDIER ni Mme PALOVRAN ; le rythme de six semaines découvert à la lecture du plan ; aucune instance commune pour décider des projets du SI | rupture de l'**intégration fonctionnelle au niveau stratégique** : le domaine « stratégie des TI » n'existe pas ; la stratégie métier n'a pas été traduite en choix pour le SI |
| **2. Une infrastructure du SI conçue pour le jeu vendu une fois** | boutique en ligne choisie en 2021 pour la vente à l'unité, incapable de gérer un paiement mensuel : les abonnements à *Thalvorn* ne passent que par les boutiques numériques et les magasins de consoles, qui prélèvent une commission ; comptes des joueurs sans les achats faits sur ces boutiques ; outils d'analyse sans lien avec les comptes ni les achats | **intégration fonctionnelle au niveau opérationnel** : l'infrastructure et les processus du SI ne soutiennent pas les processus métiers qu'exige la stratégie (vendre et gérer un abonnement, connaître l'abonné) ; faute de stratégie des TI (signe 1), personne n'a traduit la nouvelle offre en exigences pour le SI |
| **3. Une organisation dimensionnée pour les sorties de jeux** | assistance de 14 conseillers du lundi au vendredi, renforcée aux sorties, contre une assistance tous les jours promise ; délai de première réponse de deux jours, six en semaine de sortie ; 35 % des demandes sur l'abonnement ou les achats, traitées sans lien avec les comptes ; quatre mises à jour par an, tous jeux confondus, contre une par jeu toutes les six semaines | **ajustement stratégique côté métiers** : l'organisation et les processus (assistance, production des contenus) ne sont pas ceux de la stratégie annoncée |

Autre signe admis : **l'alignement réduit à l'achat d'outils** par les métiers, hors de toute décision commune (outils d'analyse souscrits par le marketing seul en 2027, second outil demandé en 2029) : le SI se construit par des achats isolés qui ne servent pas la stratégie (F01 § 8 ; ET-06).

*La perspective d'alignement à suivre* (0,5 pt)

**Transformation technologique** : la stratégie de l'organisation est fixée (« Cap 2032 ») et c'est elle qui impulse ; mais elle exige des capacités du SI qui n'existent pas encore (vente et gestion d'abonnements, compte unique du joueur réunissant achats, abonnement, assistance et données de jeu, production de contenus au rythme de six semaines). BRUMELOR doit donc d'abord se doter d'une **stratégie des TI** déduite de « Cap 2032 », qui fixe ensuite l'infrastructure et les processus du SI. Ce n'est pas un potentiel concurrentiel (la technologie ne crée pas ici la stratégie), ni un simple niveau de service.

*Trois actions d'alignement* (1 pt)

| Action | Contenu | Signe traité ; objectif de « Cap 2032 » |
|---|---|---|
| **1. Une gouvernance commune du SI** | comité stratégique du SI présidé par Mme TARVENOT, avec M. MERSANDIER, Mme PALOVRAN, le directeur administratif et financier, le marketing, la production et l'assistance, réuni chaque trimestre ; il traduit « Cap 2032 » en une stratégie du SI (capacités à construire, ordre des projets) et arbitre toute demande, y compris l'achat d'un outil par un métier : le second outil d'analyse est suspendu jusqu'à ce que les outils soient reliés aux comptes | signe 1 et achats d'outils par les métiers ; tous les objectifs, d'abord le jeu entretenu |
| **2. Le compte du joueur au centre du SI** | compte unique qui réunit l'abonnement, les achats (y compris ceux des boutiques, à partir de leurs relevés), les demandes d'assistance et, rattachées au compte, les données de jeu ; boutique en ligne capable de vendre des abonnements par un prestataire de paiement ; portail des comptes (projet B de l'annexe 1.6) ; données des joueurs protégées et limitées au nécessaire (RGPD, en principe) | signe 2 ; jeu entretenu, abonnements, 400 000 abonnés |
| **3. Des processus au rythme du jeu entretenu** | assistance ouverte tous les jours, avec un outil de gestion des demandes relié aux comptes ; chaîne de production des contenus calée sur six semaines (localisation, question 1.3 ; tests, question 1.5) | signe 3 ; jeu entretenu, quatrième jeu en douze langues |

Ces actions portent sur la gouvernance, les processus et l'organisation autant que sur la technique : l'alignement n'est pas un achat de logiciels.

**Réponses tolérées**
- Perspective d'**exécution de la stratégie**, si la réponse montre que la stratégie de l'organisation impose d'abord de réorganiser l'assistance et la production, puis d'adapter le SI ; la réponse doit alors reconnaître que l'absence de stratégie des TI est le premier manque.
- Signe 2 situé entre la stratégie de l'organisation et l'infrastructure du SI (lien en diagonale, non couvert par une perspective), s'il est justifié.
- Signes formulés autrement (organisation du SI en deux équipes qui ne se parlent pas, comptes incomplets), s'ils sont tirés de l'annexe 1.2 et situés dans le modèle.
- Action sur la feuille de route du SI ou le schéma directeur, si elle reste au service de l'alignement et n'est pas développée comme une démarche de planification.

**Erreurs fréquentes**
- *Alignement réduit à l'achat ou au remplacement d'un logiciel* (une nouvelle boutique, un nouvel outil d'analyse) (ET-06 ; `JUR-G02`).
- *SAM mal attribué ou mal daté*, axes confondus avec les domaines, perspectives récitées sans choix (F01 § 8 ; `JUR-G03`).
- *Modèle récité sans application* aux constats de l'annexe 1.2 (`JUR-T01`) ; à l'inverse, constats sans référence au modèle (`JUR-T02`).
- *Calcul de rentabilité de l'abonnement ou analyse stratégique du marché du jeu vidéo* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle d'alignement stratégique (SAM), Henderson et Venkatraman (1993) | deux axes, quatre domaines, perspectives | `henderson_venkatraman_1993` ; F01 § 1 | publié [V pour la référence, S pour le contenu] |
| Comitologie du SI | comité stratégique du SI | F02 § 6 | notion de cours |
| RGPD | données des comptes des joueurs, en principe | `rgpd` ; F15 | en vigueur [V] |

---

### 1.2 – La maturité des pratiques de la production et de la gestion (2,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.d` « Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) ».

**Annexes mobilisées** : annexes 1.3 (constats, deux référentiels), 1.1 (deux ensembles du SI, deux équipes) et 1.8 (maturité).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Intérêt d'une évaluation de la maturité (niveaux décrits, preuves, cible, priorités, comparaison) et comparaison de CMMI et de COBIT 2019 (objet, échelle, usage) ; référentiels distingués d'une norme | 0,5 |
| a-2 | Six niveaux attribués (trois domaines × deux SI), chacun argumenté par une preuve de l'annexe 1.3 et par ce qui manque pour le niveau supérieur (1 pt pour six niveaux argumentés ; 0,5 pour quatre ou cinq, ou sans preuve) | 1 |
| a-3 | Cible à deux ans pour les six couples, justifiée par « Cap 2032 », réaliste (pas de saut de niveau sans étape) et assortie des pratiques à mettre en place (1 pt pour six cibles justifiées ; 0,5 pour des cibles sans justification ou irréalistes) | 1 |

**Réponse attendue**

*L'intérêt d'une évaluation de la maturité et les deux référentiels* (0,5 pt)

Évaluer la **maturité**, c'est situer chaque domaine, **preuves à l'appui**, sur une échelle de **niveaux décrits**, pour fixer une **cible** et les étapes pour l'atteindre (annexe 1.8 ; F01 § 5). Pour BRUMELOR, l'évaluation remplace une impression (« la production est bonne, la gestion moins ») par un diagnostic partagé entre les deux équipes, désigne les domaines à renforcer en priorité pour « Cap 2032 » et permettra de mesurer les progrès. La maturité n'est ni une note de satisfaction ni un inventaire des outils.

| | CMMI | COBIT 2019 |
|---|---|---|
| Objet | maturité des pratiques d'une organisation, à l'origine dans le développement de logiciels | capacité de chaque processus de gouvernance et de management de l'informatique (40 objectifs en cinq domaines) |
| Échelle | cinq niveaux, de 1 (initial) à 5 (en optimisation) | capacité de 0 (processus absent ou incomplet) à 5 |
| Usage pour BRUMELOR | adapté à l'outillage de production, proche du développement de logiciels, et à une lecture d'ensemble des deux SI | adapté au SI de gestion : changements, incidents et accès sont des processus du management de l'informatique (domaines « construire, acquérir, mettre en œuvre » et « délivrer, servir, soutenir ») ; le niveau 0 décrit un processus qui n'existe pas |

Ni l'un ni l'autre n'est une norme : ce sont des référentiels publiés par l'ISACA et sa filiale, que l'on adapte ; aucune certification n'est en jeu (F02 § 1 ; ET-01).

*Six niveaux argumentés* (1 pt) — échelle de CMMI résumée dans l'annexe 1.3

| Domaine | Outillage de production | SI de gestion |
|---|---|---|
| **Gestion des changements** | **3 – défini** : procédure écrite de mise à jour appliquée par les deux studios depuis 2026 (validation, retour arrière), intégration automatique chaque nuit, relecture de toute modification par un second développeur ; pas 4 : « aucun résultat de ces pratiques n'est mesuré » | **1 – initial** : mises à jour installées sans essai, paramétrage modifié sans trace par la personne qui reçoit la demande ; l'information des utilisateurs par courriel est un début de planification, insuffisant pour le niveau 2 |
| **Gestion des incidents** | **3 – défini** : tableau de suivi des défauts commun aux deux studios, échelle de gravité écrite, attribution et suivi jusqu'à la correction ; pas 4 : aucun délai de correction fixé ni mesuré | **1 – initial** : aucune panne ni demande enregistrée ; la paie de mars 2028 calculée deux fois sans recherche de la cause |
| **Gestion des accès** | **2 – géré** : droits accordés par une équipe identifiée, sur demande d'un chef de projet, selon trois profils ; pas 3 : règle non écrite, droits jamais revus | **1 – initial** : droits accordés au cas par cas sur simple courriel, sans profil ni liste des droits |

Les autres constats confirment le niveau 1 du SI de gestion : relevés des boutiques ressaisis dans des tableurs, sauvegarde du progiciel jamais restaurée en essai. BRUMELOR a donc un SI à deux vitesses : la production, proche du développement de logiciels, a des pratiques définies ; la gestion, qui porte l'abonnement, les comptes et l'assistance au cœur de « Cap 2032 », reste au niveau initial.

*Cible à deux ans (mars 2031)* (1 pt)

| Domaine | Production : cible | Gestion : cible |
|---|---|---|
| **Changements** | **4** : mesurer pour chaque mise à jour les retours à la version précédente et les défauts constatés après publication, avec des objectifs chiffrés ; le rythme de six semaines l'exige | **3**, en passant par **2** fin 2029 : procédure écrite (demande, essai sur un environnement d'essai, validation, trace), appliquée dès le projet de nouveau progiciel de 2030 |
| **Incidents** | **4** : délai de correction cible par niveau de gravité, mesuré et revu chaque mois | **3**, en passant par **2** : enregistrement de toute panne et demande dans un outil unique, classement, recherche des causes des incidents répétés |
| **Accès** | **3** : règle écrite, profils formalisés, revue périodique des droits, retrait au départ | **3**, en passant par **2** : profils par fonction, demande validée par le responsable, liste des droits, revue périodique, retrait au départ ; les données des salariés et des joueurs sont protégées (RGPD, en principe) |

Les cibles de la gestion sont prioritaires parce que « Cap 2032 » repose sur elle (abonnements, comptes, assistance) ; elles montent d'un niveau par an, sans sauter d'étape, avec un service de neuf personnes. La production vise la mesure (niveau 4) sur les changements et les incidents, que le rythme de six semaines rend critiques.

**Réponses tolérées**
- Échelle de capacité de COBIT 2019 utilisée pour le SI de gestion (niveau 0 pour les incidents ou les accès, faute de processus), si elle est appliquée de façon cohérente et justifiée.
- Gestion des changements du SI de gestion située au niveau 2, si la réponse s'appuie sur la date de mise à jour fixée et l'information des utilisateurs, et reconnaît l'absence d'essai et de trace.
- Gestion des incidents de la production située au niveau 2, si la réponse estime qu'un tableau sans délai cible ne suffit pas à une pratique définie.
- Gestion des accès de la production située au niveau 1, si la réponse s'appuie sur la règle non écrite et l'absence de revue des droits, et reconnaît l'existence de profils et d'un circuit de demande.
- Cible de niveau 2 seulement pour un domaine de la gestion, si elle est justifiée par la taille du service et la charge du projet de nouveau progiciel.

**Erreurs fréquentes**
- *Maturité confondue avec l'équipement ou la satisfaction* : « la production a de bons outils, elle est donc mature » (`JUR-T03`).
- *Niveau attribué sans preuve* ou cible fixée au niveau 5 partout, sans étapes (`JUR-T08` ; F01 § 5).
- *CMMI ou COBIT 2019 présentés comme des normes ou comme des certifications* (ET-01 ; `JUR-S06`).
- *Démarche de certification ou gestion des compétences des équipes* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CMMI | cinq niveaux de maturité, en principe | `cmmi_v3` ; F01 § 5 ; F02 § 5 | en vigueur [S pour la version] |
| COBIT 2019 | capacité des processus de 0 à 5, 40 objectifs, cinq domaines, en principe | `cobit_2019` ; F02 § 3 | en vigueur [V] |
| RGPD | droits d'accès aux données des salariés et des joueurs, en principe | `rgpd` ; F15 | en vigueur [V] |

---

### 1.3 – La localisation des textes (1,5 point)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.f` « Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (processus, mise à jour de novembre 2028), 1.1 (douze langues, indépendants), 1.7 (outil d'export connu d'un seul développeur) et 1.8 (processus et architecture du SI).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Processus décrit : événement déclencheur, enchaînement des étapes, acteurs, outils, résultat ; durée de huit semaines rapprochée du rythme de six semaines | 0,5 |
| a-2 | Trois dysfonctionnements, chacun avec sa cause et sa conséquence tirée de l'annexe 1.4 (0,5 pour trois ; 0 pour moins) | 0,5 |
| a-3 | Rationalisation par l'architecture : référentiel unique des textes, liaison automatique avec le moteur, portail des traducteurs, et effet attendu sur les dysfonctionnements | 0,5 |

**Réponse attendue**

*Le processus actuel* (0,5 pt)

Un **processus** est un enchaînement d'activités, déclenché par un événement, qui produit un résultat (annexe 1.8 ; F03 § 2). Ici, l'événement est la décision de traduire les textes d'un jeu ou d'une mise à jour ; le résultat attendu est un jeu jouable en douze langues, sans texte faux ni coupé.

1. Les scénaristes et concepteurs écrivent les textes en français dans le moteur de jeu (environ 180 000 lignes par jeu).
2. L'équipe de la localisation (quatre personnes) exporte un tableur par langue.
3. Elle envoie les tableurs par courriel aux 25 traducteurs indépendants.
4. Les traducteurs traduisent dans onze langues sans voir le jeu ; leurs questions passent par courriel.
5. Ils renvoient les tableurs par courriel.
6. Deux personnes réintègrent les traductions dans le moteur, ligne à ligne, par copier-coller.
7. Les testeurs vérifient les textes à l'écran.

Pour la mise à jour de *Thalvorn* de novembre 2028 (environ 6 000 lignes), la chaîne a pris **huit semaines**, plus que l'intervalle de **six semaines** entre deux mises à jour visé par « Cap 2032 ».

*Trois dysfonctionnements* (0,5 pt)

| Dysfonctionnement | Cause | Conséquences (annexe 1.4) |
|---|---|---|
| **1. Aucune version de référence des textes** | le tableur exporté est une copie figée ; le texte français continue de changer dans le moteur | 900 lignes traduites à partir d'une version ancienne ; 250 corrections du français non reportées dans au moins une langue |
| **2. Des transferts et des ressaisies manuels** | envois par courriel, réintégration par copier-coller, aucun suivi de l'avancement par traducteur ; un outil d'export connu d'un seul développeur, parti en 2028 (annexe 1.7) | trois tableurs rendus avec plus de deux semaines de retard sans alerte ; huit semaines de cycle ; deux personnes mobilisées sur une tâche sans valeur ajoutée |
| **3. Une traduction sans contexte, contrôlée trop tard** | le traducteur ne voit ni l'écran ni la place disponible ; le contrôle n'intervient qu'aux tests | 1 400 textes coupés à l'écran découverts par les testeurs, en fin de chaîne, quand la correction coûte le plus cher (jours de testeur facturés, annexe 1.5) |

*Le rôle de l'architecture du SI* (0,5 pt)

L'architecture du SI organise les applications et leurs échanges : une donnée de référence a **un seul propriétaire**, elle est **saisie une fois** et circule par des **échanges automatiques** (annexe 1.8 ; F03 § 1 et § 3). Pour la localisation :
- un **référentiel unique des textes**, dont l'équipe de la localisation est propriétaire : chaque ligne a un identifiant, son texte source, sa version, son contexte (personnage, capture de l'écran), sa longueur maximale et ses traductions, avec un état par langue (à traduire, traduite, relue, intégrée, vérifiée) ;
- une **liaison automatique avec le moteur de jeu** : toute ligne créée ou modifiée part en traduction et toutes ses traductions repassent à l'état « à revoir » (fin des dysfonctionnements 1) ; les traductions validées rejoignent le moteur sans copier-coller, par exemple lors de la reconstruction de chaque nuit (fin des ressaisies) ;
- un **portail des traducteurs** : chacun ne voit que ses lignes, avec le contexte, le glossaire des noms propres du jeu et la longueur maximale contrôlée à la saisie (fin des textes coupés) ; l'équipe de la localisation suit l'avancement et les retards par traducteur et par langue ; les droits d'accès des indépendants sont limités à ce dont ils ont besoin.

La traduction se fait alors au fil de la production, et non plus en un bloc après l'export : le cycle devient compatible avec le rythme de six semaines et avec *Ombrelune* en douze langues. La rationalisation porte sur le processus (propriétaire, états, contrôle au plus tôt) autant que sur les outils. Aucun détail technique des échanges n'est attendu.

**Réponses tolérées**
- Processus présenté sous la forme d'un schéma lisible (format libre) ou d'un tableau acteurs – activités – outils.
- Autre dysfonctionnement pertinent (dépendance à un outil maison connu d'une seule personne, questions des traducteurs perdues dans les courriels), s'il est appuyé sur les annexes.
- Référentiel des textes intégré au moteur de jeu plutôt qu'application distincte, si le principe d'une source unique avec états et liaison automatique est respecté.

**Erreurs fréquentes**
- *Dysfonctionnements décrits sans cause ni conséquence chiffrée* (`JUR-T03`).
- *Architecture réduite à l'achat d'un logiciel de traduction*, sans propriétaire des données, sans états ni échanges automatiques (ET-20 ; `JUR-G07`).
- *Formats ou détails techniques des échanges développés* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Processus métier, cartographie | événement, activités, résultat | F03 § 2 | notion de cours |
| Urbanisation et intégration | donnée de référence, saisie unique, échanges automatiques | F03 § 1 et § 3 ; ET-20 | notion de cours |

---

### 1.4 – L'IA générative dans la production (1 point)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.d` « Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … ». Limite : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (proposition de M. MERSANDIER, essais de janvier 2029, réserve de la présidente) et 1.8 (intelligence artificielle, AI Act).

**Barème indicatif (1 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Fonctionnement expliqué : modèle entraîné sur de très grands volumes de textes ou d'images, qui produit un contenu nouveau en enchaînant les éléments les plus probables ; contenu plausible, non garanti exact ; IA générative distinguée de l'apprentissage automatique qui prédit ou classe | 0,5 |
| a-2 | Appréciation des deux usages : apports tirés des essais, deux limites appuyées sur l'annexe 1.4 et une condition de mise en œuvre (0,5 si les trois éléments sont présents ; 0 si les limites ou la condition manquent, le barème n'admettant pas le quart de point) | 0,5 |

**Réponse attendue**

*Le fonctionnement d'un grand modèle d'IA générative* (0,5 pt)

Un **grand modèle d'IA générative** est entraîné sur de très grands volumes de textes (ou d'images associées à des descriptions) ; à partir d'une instruction et d'un contexte, il **produit un contenu nouveau** en enchaînant, élément après élément, ceux qui sont les plus probables compte tenu de ce qu'il a appris (annexe 1.8 ; F13 § 1). Il ne connaît pas le jeu : il ignore le glossaire de BRUMELOR si on ne le lui fournit pas. Son résultat est **plausible, non garanti exact** : il peut inventer (une réplique qui cite une quête inexistante). Il se distingue de l'**apprentissage automatique** au sens courant, qui **prédit ou classe** à partir de données (par exemple trier les défauts par gravité) : l'IA générative en est une famille qui crée du contenu, avec des risques propres (ET-09).

*Appréciation des deux usages* (0,5 pt)

| | Pré-traduction relue par les traducteurs | Images de travail pour les décors |
|---|---|---|
| **Apports** | temps de travail réduit d'environ un tiers sur les menus et les descriptions d'objets ; les traducteurs se concentrent sur les dialogues ; aide à tenir le rythme de six semaines | une quarantaine d'images d'ambiance en une journée au lieu de plusieurs jours de croquis ; exploration plus large avant que les artistes dessinent les décors |
| **Limites** | **erreurs plausibles** : noms propres inventés traduits comme des mots courants, réplique citant une quête inexistante ; aucun gain sur les dialogues (humour, ton), presque entièrement repris : relecture humaine de chaque ligne indispensable | **ressemblance** avec le style de jeux connus, contraire à la « signature » voulue par la présidente ; risque d'uniformisation des décors |
| **Limite commune** | **confidentialité** : textes et descriptions d'*Ombrelune*, jeu non annoncé, saisis dans le service en ligne d'un fournisseur, après une fuite d'images en novembre 2028 | |

**Condition de mise en œuvre** (une attendue) : une **règle d'usage** décidée par la direction : aucun contenu d'un jeu non annoncé dans un service en ligne sans contrat garantissant sa confidentialité et l'absence de réutilisation ; **validation humaine** de toute pré-traduction et images de travail réservées à l'exploration, jamais publiées ; fourniture du glossaire au modèle depuis le référentiel des textes (question 1.3) ; **formation** des traducteurs et des artistes, exigée par l'AI Act (maîtrise de l'IA depuis le 2 février 2025) ; vérifier que le fournisseur respecte les obligations de transparence (marquage des contenus générés, depuis le 2 août 2026) et informer les joueurs si des contenus générés étaient diffusés (annexe 1.8 ; F13 § 4 et § 5).

Les deux usages sont à retenir, sous conditions : la pré-traduction pour les textes courts et répétitifs, les images de travail pour l'exploration. L'IA aide les traducteurs et les artistes ; elle ne les remplace pas.

**Réponses tolérées**
- Autre limite appuyée sur les faits (dépendance à un fournisseur, coût d'usage, consommation d'énergie) ou condition équivalente (essai limité aux menus, mesure de la part des lignes corrigées).
- Mention en principe de la question des droits sur les contenus générés, **sans analyse juridique**.

**Erreurs fréquentes**
- *IA générative confondue avec l'apprentissage automatique* (ET-09).
- *IA présentée comme infaillible*, ou rejetée sans examen de ses apports (ET-19).
- *Fonctionnement interne du modèle développé* au lieu de ses effets métiers (`JUR-T07` ; limite du programme).
- *Analyse juridique des droits d'auteur sur les traductions ou les images* (`JUR-T07`) — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie de l'IA ; risques ; gouvernance | IA générative et apprentissage automatique, hallucination, confidentialité, validation humaine | F13 § 1, § 3 et § 4 ; ET-09 ; ET-19 | notion de cours |
| Règlement (UE) 2024/1689 (AI Act) | maîtrise de l'IA (2 février 2025), transparence (2 août 2026), en principe | `ai_act` ; F13 § 5 | en vigueur, application échelonnée [V] |
| Règlement (UE) 2026/1744 | modification de l'AI Act, citée dans les repères | `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur [V] |

---

### 1.5 – Le renouvellement du contrat avec QUALDRAN Tests (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.d` « Méthodologie de négociation contractuelle et analyse des risques ». Limites : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (conditions actuelles, note de la responsable de la production), 1.1 (*Ombrelune*, « Cap 2032 ») et 1.8 (relation avec une ESN et négociation).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Objectifs hiérarchisés et mesurables, appuyés sur les faits de 2028, et points non négociables identifiés et justifiés | 0,5 |
| a-2 | Marges (position idéale, acceptable, point de rupture) et concessions possibles avec leurs contreparties, dont l'engagement de volume rapproché des prévisions | 0,5 |
| a-3 | Trois risques de la négociation et solution de repli réaliste en cas d'échec (0,5 si les trois risques et le repli sont présents ; 0 sinon) | 0,5 |

**Réponse attendue**

Préparer une négociation, c'est fixer ses objectifs et ses limites avant de rencontrer le prestataire : ce que l'on veut obtenir, ce que l'on peut céder et contre quoi, ce qui peut mal tourner et ce que l'on fera si l'accord échoue (annexe 1.8 ; F04 § 3, § 4 et § 6). La discussion doit commencer en mars ou en avril 2029 : le renouvellement s'examine au plus tard le 30 avril, et la campagne de l'été commence le 1er juillet.

*Objectifs et points non négociables* (0,5 pt)

| Rang | Objectif | Fait de 2028 | Statut |
|---|---|---|---|
| 1 | **Confidentialité renforcée des versions non publiées** : engagement nominatif de chaque testeur, accès limité aux versions de la campagne, interdiction de copie et de capture, signalement immédiat d'un incident, pénalité et possibilité de rompre le contrat en cas de manquement | fuite d'images d'*Ombrelune* attribuée à un testeur de QUALDRAN Tests | **non négociable** |
| 2 | **Équipe stable** : noyau d'au moins 20 testeurs nommés qui connaissent les jeux, présents à chaque campagne | 18 testeurs nouveaux sur 30, en moyenne, à chaque campagne | **non négociable** (condition de la qualité des tests) |
| 3 | **Rapport remis dans les 48 heures** qui suivent la fin d'une campagne | délai moyen de six jours, aucun délai fixé | négociable sur la forme (rapport partiel puis complet) |
| 4 | **Pénalités** si les délais de rapport ne sont pas tenus et si des défauts majeurs échappent aux tests | 12 défauts majeurs signalés par les joueurs après publication ; aucun niveau de service ni pénalité | négociable sur le barème et le plafond |
| 5 | **Prix** contenu | 350 € par jour aujourd'hui, 400 € demandés, plafond de la direction administrative et financière à 370 € | négociable sous le plafond |

Indicateurs à inscrire au contrat pour mesurer les objectifs 3 et 4 :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de rapports remis dans les 48 heures | rapports de campagne remis dans les 48 heures qui suivent la fin de la campagne / rapports de campagne × 100 | dates de fin de campagne et de remise des rapports, enregistrées dans la gestion des tâches | à chaque campagne ; bilan trimestriel en comité de suivi | 100 %, contre un délai moyen de six jours en 2028 | processus |
| Défauts majeurs signalés par les joueurs après publication | nombre de défauts majeurs signalés par les joueurs après la publication d'une mise à jour testée par l'ESN | tableau de suivi des défauts et demandes d'assistance | à chaque mise à jour ; cumul trimestriel | 3 au plus par an, contre 12 en 2028 | client |

*Marges et concessions* (0,5 pt)

| Objet | Position idéale | Position acceptable | Point de rupture |
|---|---|---|---|
| Prix par jour de testeur | 350 € (inchangé) | 370 € | au-delà de 370 € |
| Délai du rapport | rapports quotidiens pendant la campagne et rapport final en 24 heures (la seconde ESN propose des rapports quotidiens) | 48 heures | aucun délai fixé |
| Noyau stable | 25 testeurs | 20 testeurs | moins de 20 |
| Pénalités | retenue sur la facture de la campagne pour chaque jour de retard et pour chaque défaut majeur non détecté | pénalités plafonnées par campagne | aucune pénalité |
| Engagement de volume | aucun | 2 000 jours par an, révisable chaque année | engagement ferme sur trois ans sans révision |

**Concessions possibles**, chacune contre une contrepartie :
- l'**engagement de volume** demandé par QUALDRAN Tests (2 000 jours par an) est la principale monnaie d'échange : il coûte peu à BRUMELOR, qui prévoit environ 2 000 jours en 2029 et 2 400 par an à partir de 2030, grâce à des campagnes plus courtes et à une part de tests automatisés ; il est accordé contre un prix d'au plus 370 €, le noyau stable, les délais et les pénalités, avec une révision annuelle si le calendrier d'*Ombrelune* change ;
- une **durée de trois ans**, qui donne de la visibilité à l'ESN, contre une sortie possible si les niveaux de service ne sont pas tenus deux trimestres de suite ;
- un **calendrier des campagnes** communiqué trois mois à l'avance, qui aide l'ESN à garder les mêmes testeurs ;
- un prix dégressif au-delà de 2 000 jours, plutôt qu'une hausse uniforme.

Le rapport de force est équilibré : BRUMELOR pèse environ 25 % du chiffre d'affaires de QUALDRAN Tests et dispose de deux offres concurrentes ; QUALDRAN Tests connaît les jeux depuis 2019 et une autre ESN aurait besoin de trois mois.

*Trois risques de la négociation et solution de repli* (0,5 pt)

| Risque | Manifestation | Parade |
|---|---|---|
| **1. Rupture de la continuité des tests** | échec de la négociation après le 30 avril : aucune ESN prête pour la campagne du 1er juillet, une nouvelle ayant besoin de trois mois | ouvrir la négociation dès mars, préparer en parallèle la solution de repli |
| **2. Hausse acceptée sans contrepartie mesurable** | prix relevé, mais niveaux de service sans mesure ni pénalité : les défauts de 2028 se répètent | n'accorder le prix qu'avec les indicateurs et les pénalités inscrits au contrat |
| **3. Engagement de volume trop rigide** | *Ombrelune* retardée ou rythme de six semaines ralenti : BRUMELOR paie des jours non utilisés pendant trois ans | engagement annuel révisable, report des jours non utilisés |
| Autre risque admis : **dépendance mal évaluée ou relation dégradée** | surestimer sa position (l'offre à 330 € vient d'une ESN sans expérience des consoles) ou braquer QUALDRAN Tests, dont les testeurs ont accès aux versions non publiées | argumenter sur les faits de 2028, ménager une relation qui durera |

**Solution de repli** (à préparer avant la négociation, pour négocier sans crainte) : confier les campagnes à une autre ESN. L'ESN à 330 € par jour respecte le plafond et propose une équipe dédiée, mais n'a jamais testé de jeu sur consoles ; l'autre dépasse le plafond (410 €) mais apporte une salle sécurisée et des rapports quotidiens. Le repli réaliste est de lancer dès début avril la prise en main par l'ESN à 330 € pour les campagnes sur ordinateurs (trois mois, donc prête pour la campagne du 1er juillet), et de **demander** à QUALDRAN Tests une prolongation de courte durée aux conditions actuelles pour les tests sur consoles, le temps que la nouvelle ESN se forme ; si cette prolongation est refusée, la campagne de juillet est confiée à l'ESN à 330 € et les tests sur consoles sont faits en interne ou par la seconde ESN, au-delà du plafond, sur arbitrage de la direction ; le niveau de confidentialité exigé reste le même pour tous. Aucune procédure de choix d'un prestataire n'est à organiser.

**Réponses tolérées**
- Prix ou délai classés parmi les points non négociables, si la hiérarchie des objectifs est justifiée.
- Solution de repli fondée sur la seconde ESN pour les seuls tests d'*Ombrelune*, si le dépassement du plafond est discuté (arbitrage de la direction) ; ou sur un partage durable des campagnes entre deux ESN pour réduire la dépendance.
- Indicateurs différents (part des testeurs du noyau présents à chaque campagne), s'ils sont complets.

**Erreurs fréquentes**
- *Objectifs sans marge ni point de rupture*, ou liste de souhaits sans hiérarchie (`JUR-T03`).
- *Aucune solution de repli*, ou repli qui ignore le délai de trois mois et la campagne du 1er juillet (`JUR-T08`).
- *Niveaux de service sans mesure ni pénalité* (F04 § 7).
- *Analyse juridique de la clause de confidentialité ou de la responsabilité de l'ESN dans la fuite* ; procédure de choix d'un prestataire (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Niveaux de service et pénalités | engagements mesurables, pénalités effectivement appliquées | F04 § 3 | notion de cours |
| Clauses critiques (principes) | confidentialité et sécurité, durée, évolution des prix | F04 § 4 | notion de cours |
| Risques de la relation | dépendance, dérive de qualité | F04 § 6 | notion de cours |

---

### 1.6 – Les méthodes des deux projets (1,5 point)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.b` « Méthodologies de gestion de projet (cycle en V, agile, hybride) ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (fiches des deux projets), 1.2 (abonnement, assistance) et 1.8 (méthodes de projet).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cycle en V, méthodes agiles et approche hybride présentés, avec leurs conditions d'emploi | 0,5 |
| a-2 | Projet A : méthode choisie et justifiée par l'annexe 1.6 (besoins stables, date fixée, criticité de la paie, intégrateur au forfait) ; deux jalons datés qui portent une décision | 0,5 |
| a-3 | Projet B : méthode choisie et justifiée par l'annexe 1.6 (besoins incertains, joueurs volontaires, équipe interne, rôle du Product Owner) ; deux rituels ou jalons | 0,5 |

**Réponse attendue**

*Les trois approches* (0,5 pt)

- Le **cycle en V** enchaîne des phases successives (expression du besoin, spécifications, conception, réalisation) puis des tests en miroir (tests unitaires, d'intégration, recette) ; chaque phase est validée avant la suivante. Il convient à un besoin stable, à une forte exigence de conformité et à un contrat au forfait ; il expose à l'effet tunnel et rend coûteux un changement tardif (annexe 1.8 ; F05 § 2.1).
- Les **méthodes agiles** livrent le produit par incréments courts et fréquents, en revoyant les priorités avec les utilisateurs ; dans **Scrum**, un Product Owner gère le carnet des fonctions à produire, un Scrum Master veille au cadre et les Developers réalisent, par sprints d'un mois au plus, ponctués d'une revue et d'une rétrospective. Elles conviennent à un besoin incertain, à condition que les utilisateurs soient disponibles (F05 § 2.2).
- L'**approche hybride** cadre en V le socle et ce qui est contraint (architecture, liaisons, reprise des données, conformité) et réalise en itérations les parties évolutives (F05 § 2.3).

*Projet A – Nouveau progiciel de gestion : cycle en V* (0,5 pt)

Les besoins sont **connus et stables** (processus décrits en 2028), la **date est fixée** (1er janvier 2030, fin de la maintenance de l'ancien progiciel), la **paie** des 310 salariés doit être juste dès janvier et l'**intégrateur travaille au forfait**, ce qui suppose des spécifications arrêtées. Le cycle en V garantit des spécifications validées, une recette complète en miroir et une bascule préparée ; une démarche agile n'apporterait rien à des besoins déjà connus et consommerait des utilisateurs clés disponibles deux jours par semaine.

| Jalon | Date | Décision |
|---|---|---|
| **J1 – Spécifications du paramétrage validées** | fin mai 2029 | les utilisateurs clés et le sponsor valident le paramétrage cible ; l'intégrateur peut réaliser |
| **J2 – Recette fonctionnelle prononcée** | octobre 2029 | les cas de recette de la comptabilité, des achats et de la paie sont passés ; réserves levées |
| **J3 – Paies de novembre et de décembre 2029 calculées dans les deux logiciels et concordantes** | novembre-décembre 2029 | la paie du nouveau progiciel est fiable |
| **J4 – Décision de bascule** | mi-décembre 2029 | reprise des données et des cumuls de 2029 contrôlée ; retour arrière prévu ; bascule décidée |
| **J5 – Bascule** | 1er janvier 2030 | mise en service |

*Projet B – Portail des comptes des joueurs : méthode agile (Scrum)* (0,5 pt)

Les besoins sont **incertains** et évolueront avec les retours des joueurs ; le marketing et l'assistance n'ont pas les mêmes priorités ; **500 joueurs volontaires** peuvent essayer chaque version ; l'équipe interne de **quatre développeurs** convient à Scrum ; aucune date n'est imposée, mais une première version est attendue avant *Ombrelune*. Une démarche agile livre d'abord ce qui a le plus de valeur (gestion de l'abonnement, historique des achats), puis enrichit le portail. La **responsable de l'assistance aux joueurs** est Product Owner : elle arbitre le carnet entre le marketing et l'assistance ; disponible deux jours par semaine, elle a besoin d'un suppléant.

| Rituel ou jalon | Contenu |
|---|---|
| **Sprint de deux semaines, ouvert par la planification** | le Product Owner choisit dans le carnet les fonctions du sprint, avec leurs critères d'acceptation |
| **Revue de sprint avec un groupe de joueurs volontaires** | démonstration de l'incrément, retours des joueurs, priorités revues |
| **Rétrospective** | l'équipe améliore sa façon de travailler |
| **Mêlée quotidienne de quinze minutes** | avancement et obstacles |
| **Jalon : première version publiée** | avant la sortie d'*Ombrelune* : abonnement, historique des achats, demandes d'assistance |

**Réponses tolérées**
- Projet B mené en **hybride** : socle cadré au préalable (liaison avec les comptes, la boutique et l'outil d'assistance, protection des données personnelles des joueurs) puis fonctions en sprints.
- Product Owner désigné par la présidente (sponsor), qui arbitre entre le marketing et l'assistance, la responsable de l'assistance restant utilisatrice clé.
- Projet A mené en hybride à dominante V (états et tableaux de bord réalisés en itérations), si la recette complète et la bascule du 1er janvier restent séquentielles.
- Autres jalons datés pertinents (formation des utilisateurs, reprise des données à blanc).

**Erreurs fréquentes**
- *Méthodes récitées sans lien avec les fiches des projets* (`JUR-T01` ; `JUR-P02`).
- *Agile présentée comme l'absence de méthode ou de spécification* (ET-32).
- *Rôles Scrum faux* (Scrum Master présenté comme chef hiérarchique) (F05 § 9).
- *Diagramme de Gantt ou chiffrage des projets* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle en V, agile, hybride ; critères de choix | stabilité du besoin, criticité, disponibilité des utilisateurs, contrat | F05 § 2 | notion de cours |
| The Scrum Guide | Product Owner, Scrum Master, Developers, sprints, revue, rétrospective | `scrum_guide_2020` ; F05 § 2.2 | en vigueur [V] |
| Acteurs du projet | sponsor, utilisateurs clés, intégrateur | F05 § 1 ; ET-32 | notion de cours |

---

### 1.7 – Les outils de gestion des connaissances au service des bilans de projet et des deux studios (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (constats, outils existants, témoignages), 1.1 (deux studios, outillage de production) et 1.8 (gestion des connaissances).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Rôle de chacun des quatre outils dans le dispositif (wiki, GED, forum, intranet), tiré de l'annexe 1.7 | 0,5 |
| a-2 | Liens avec la gestion des tâches et le dépôt du code, qui font du bilan une étape du travail et relient les deux studios | 0,5 |
| a-3 | Deux conditions d'appropriation, qui montrent que la gestion des connaissances ne se réduit pas à un outil documentaire (0,5 pour deux ; 0 pour une) | 0,5 |

**Réponse attendue**

La **gestion des connaissances** organise la création, la conservation et le partage des savoirs de l'organisation ; elle combine des **outils**, des **processus** (qui écrit, qui valide, quand on relit) et une **culture du partage**, et ne se réduit pas à un outil documentaire (annexe 1.8 ; F06 § 2 ; ET-21). Chez BRUMELOR, les savoirs existent (quatorze bilans, un wiki de 900 pages) mais ne sont ni retrouvés ni relus, et ne circulent pas entre les deux studios : la même erreur de localisation s'est répétée et un outil a été développé deux fois.

*Le rôle de chaque outil* (0,5 pt)

| Outil | Rôle dans le dispositif |
|---|---|
| **Wiki** | mémoire commune des deux studios, ouverte en écriture au second studio : pages par thème (localisation, tests, performances sur consoles) où les leçons des bilans deviennent des règles (« arrêter les textes trois mois avant la sortie ») ; inventaire des outils internes, avec leur studio d'origine et leur responsable (l'outil de mesure des performances du second studio, l'outil d'export des textes) |
| **GED** | conservation des documents de référence validés et versionnés : bilans de fin de projet rédigés selon un même gabarit, classés par jeu, année, studio et thème (métadonnées) ; aux contrats déjà tenus s'ajoute une note des enseignements de chaque négociation ; droits d'accès conservés (contrats réservés à la direction administrative et financière) |
| **Forum** | questions et réponses techniques entre les deux studios, à la place de la messagerie instantanée où les réponses se perdent ; les réponses utiles sont versées dans le wiki |
| **Intranet** | point d'entrée unique : au-delà des actualités, il donne accès au wiki, à la GED et au forum par une recherche commune, et annonce chaque nouveau bilan, chaque nouvel outil interne et ce que fait chaque studio |

*Les liens avec la gestion des tâches et le dépôt du code* (0,5 pt)

- **Gestion des tâches** : la clôture d'un projet comporte une tâche obligatoire « rédiger le bilan » (gabarit, dépôt dans la GED, mise à jour des pages du wiki concernées) ; le lancement d'un projet comporte une tâche « relire les bilans des projets comparables », et les règles tirées des bilans deviennent des jalons du modèle de planning (date d'arrêt des textes) ; les tâches et les défauts renvoient vers les pages du wiki qui les expliquent.
- **Dépôt du code** : chaque outil interne déposé a sa page dans le wiki (rôle, auteur, studio, mode d'emploi), à laquelle renvoie le dépôt ; un développeur qui cherche un outil le trouve avant d'en développer un nouveau, et la connaissance d'un outil ne part plus avec la personne qui l'a écrit (outil d'export des textes).
- **Les deux studios** utilisent les mêmes espaces, avec des référents dans chacun.

*Deux conditions d'appropriation* (0,5 pt)

- **Faire du partage une étape du travail, avec du temps dédié** : le bilan est un jalon de clôture validé par la production et le directeur technique, avec un rédacteur nommé et un temps prévu, et non une tâche faite « quand on a le temps » ; la relecture des bilans est un préalable au lancement d'un projet.
- **Organiser la gouvernance du dispositif** : un responsable et des référents par studio et par thème, chargés de valider et de tenir les pages à jour ; des règles simples (gabarit unique, durée de validité des pages) ; l'exemplarité de la présidente et du directeur technique, qui s'appuient sur les bilans dans leurs décisions.
- Autre condition admise : **simplicité et reconnaissance** : un seul point d'entrée, une recherche efficace, des contributions citées et valorisées.

**Réponses tolérées**
- Mention du passage du tacite à l'explicite (leçons des développeurs et de la négociation mises par écrit), en appui.
- Forum remplacé par une foire aux questions dans le wiki, si l'échange entre les deux studios reste organisé.
- Indicateur d'usage proposé en complément (part des projets lancés après relecture des bilans), s'il est complet.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil documentaire* ou à l'achat d'un nouvel outil (ET-21 ; limite du programme).
- *Outils décrits sans lien avec la gestion des tâches ni le dépôt du code* (`JUR-T08`).
- *Gestion des compétences, plan de formation ou remplacement des développeurs partis* (`JUR-T07`) — non demandés.
- *Produit du marché nommé* au lieu d'une catégorie d'outil (ET-01).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Outils de gestion des connaissances | wiki, GED, forum, intranet ; architecture fonctionnelle | F06 § 2.1 et § 3 ; ET-21 | notion de cours |
| Gouvernance et appropriation du dispositif | rôles, règles, intégration au travail | F06 § 2.2 et § 2.3 | notion de cours |
| Connaissances tacites et explicites | distinction, en appui | F06 § 1 | notion de cours |
