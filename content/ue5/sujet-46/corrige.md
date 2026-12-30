# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 46

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner, évaluer et faire évoluer le système d'information | 13 | 1.1 à 1.7 | `exercices/ex136_alignement_sam_maturite_localisation_ia_generative_negociation_tests_methodes_connaissances` |
| 2 – Ouvrir, analyser et héberger les données des jeux | 12 | 2.1 à 2.4 | `exercices/ex137_interface_createurs_chaine_valeur_telemetrie_megadonnees_souverainete_cout_serveurs` |
| 3 – Auditer, fiabiliser et sécuriser le système d'information et en mesurer l'empreinte | 15 | 3.1 à 3.5 | `exercices/ex138_audit_mises_a_jour_horodatage_jetons_revenus_boutiques_identites_continuite_empreinte` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER, ÉVALUER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (13 points)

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

---

## DOSSIER 2 – OUVRIR, ANALYSER ET HÉBERGER LES DONNÉES DES JEUX (12 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Une interface publique pour les créateurs | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4 |
| 2.2 Les données au service de la décision sur le mode multijoueur | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation | 4 |
| 2.3 Les mégadonnées des jeux, l'informatique en nuage et la souveraineté | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique | 2 |
| 2.4 Le coût des serveurs du jeu multijoueur | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI | 2 |
| **Dossier 2 – Ouvrir, analyser et héberger les données des jeux** |  | **12** |

---

### 2.1 – Une interface publique pour les créateurs (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », appliquée à l'ouverture des données d'un jeu à une communauté de créateurs. Limites : aucun détail technique des échanges ; l'interopérabilité est abordée sur le plan technique et sur le plan organisationnel ; aucune requête, aucun schéma XML ou JSON à écrire.

**Annexes mobilisées** : annexe 2.1 (3 000 créateurs et une quinzaine de sites qui lisent les fichiers du jeu ou relèvent les pages du classement ; formats internes non documentés ; 60 % des modifications hors d'usage après la mise à jour de novembre 2028 ; 50 000 consultations par heure les soirs de tournoi ; liste des 1 000 meilleurs joueurs publiée avec pays et historique ; cinq demandes de la communauté ; extrait XML et JSON d'une unité ; note du directeur technique : interface publique et gratuite, deux personnes pendant six mois, trois risques) ; annexe 2.5 (RGPD) ; annexe 1.1 (objectif 3 de « Cap 2032 », jeux exploités, équipe de quatorze personnes).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Interopérabilité (et ses niveaux technique, syntaxique, sémantique, organisationnel), interface de programmation et format ouvert définis et rapportés à la situation actuelle (lecture des fichiers du jeu) | 1 |
| 2 | XML et JSON comparés sur l'extrait : points communs (formats ouverts, texte structuré, hiérarchique) et différences (balises et attributs contre paires clé-valeur, poids, validation, usages) | 0,5 |
| 3 | Données exposées et données non exposées, chacune justifiée au regard des cinq demandes de l'annexe 2.1 | 1 |
| 4 | Format retenu et justifié ; gestion des versions ; documentation | 0,5 |
| 5 | Trois règles d'usage | 0,5 |
| 6 | Deux risques de l'ouverture, chacun avec sa parade | 0,5 |

**Réponse attendue**

**Les notions** (item 1) :
- l'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle. Elle a plusieurs niveaux : **technique** (moyens d'accès), **syntaxique** (format des données), **sémantique** (même sens donné à chaque donnée : ce que signifient « portée » ou « coût en or ») et **organisationnel** (qui publie, qui utilise, selon quelles règles et avec quelles responsabilités) (F07 § 7). Aujourd'hui, il n'y a pas d'interopérabilité organisée entre BRUMELOR et les créateurs : ceux-ci lisent des fichiers qui n'ont pas été faits pour eux, et chaque mise à jour casse leurs outils (60 % des modifications hors d'usage en novembre 2028) ;
- une **interface de programmation** (API) est un point d'accès publié par une application pour mettre certaines de ses données ou de ses services à la disposition d'autres applications, de façon normalisée, documentée et contrôlée : le studio choisit ce qu'il expose, à qui, dans quelle version et dans quelles limites (accès, quotas) (F03 § 3). C'est le contraire de la lecture des fichiers ou du relevé automatique des pages, que le studio subit ;
- un **format ouvert** est un format dont la spécification est publique et utilisable par tous, sans dépendance à un éditeur. XML et JSON sont des formats ouverts ; les formats internes du moteur de jeu, non documentés et changeants, ne le sont pas.

**XML et JSON** (item 2), sur l'extrait de l'annexe 2.1 :
- **points communs** : deux formats ouverts, en texte lisible par une personne et par un programme, qui décrivent une même unité de façon structurée et hiérarchique (le coût contient l'or et le bois ; le nom contient une langue) ;
- **XML** décrit les données par des **balises** ouvrantes et fermantes, complétées d'**attributs** (`id`, `version_jeu`, `langue`, `or`, `bois`) ; il est plus **verbeux**, dispose d'un mécanisme de **validation** par schéma ancien et très répandu, et sert aux échanges normalisés de documents ; l'outil d'export des cartes du studio le produit déjà ;
- **JSON** décrit les données par des **paires clé-valeur** et des objets imbriqués, distingue les nombres des textes (120, 180, 6 sans guillemets) ; il est plus **léger** et se lit directement par les outils du web, ce qui explique la demande des créateurs ;
- l'extrait montre la même information sous les deux formes : le choix ne porte pas sur le contenu, mais sur les usages, le poids et les outils des utilisateurs.

**Les données exposées et non exposées** (item 3) :

| Données | Exposées ? | Justification |
|---|---|---|
| Caractéristiques des unités, des bâtiments, des objets et des factions de *Castelmire* et de *Thalvorn*, pour chaque version du jeu | oui, en lecture | demande de tous les créateurs ; données de jeu, sans donnée personnelle ; met fin aux informations fausses des sites |
| Cartes, règles et scénarios dans un format documenté, pour créer des modifications | oui | objectif 3 de « Cap 2032 » ; remplace la lecture des formats internes |
| Statistiques agrégées des parties classées de *Thalvorn* : taux de victoire par faction et par unité, durée des parties, par semaine et par version, calculées le lendemain | oui, agrégées et différées | demande des sites de guides ; aucun joueur n'est identifiable ; aucune information utile pendant une partie |
| Classement public : rang et pseudonyme, tels qu'ils figurent déjà dans le jeu | oui, à titre limité | remplace le relevé des pages ; sans pays ni historique |
| Fiche par joueur (historique des parties, pays, temps de jeu), adresse électronique, achats | non | données personnelles (annexe 2.5) : aucune nécessité pour les créateurs ; la liste des 1 000 meilleurs joueurs publiée en janvier 2029 montre le risque |
| Parties classées en cours, avec la position des unités | non | information utilisable pour tricher par un joueur ou par un complice qui regarde la partie |
| Formats internes du moteur, contenus non publiés (*Ombrelune*), ventes, abonnements, coûts | non | données internes et stratégiques du studio, sans lien avec les créations des joueurs |

**Le format, les versions et la documentation** (item 4) :
- **format** : JSON, demandé par les créateurs, léger, lu directement par leurs outils du web ; le XML de l'outil d'export des cartes peut rester un format interne, converti à la publication ; avec deux personnes pendant six mois, un seul format publié limite la charge ;
- **versions** : une version de l'interface, distincte de la version du jeu, et chaque donnée marquée de la version du jeu à laquelle elle se rapporte (comme `version_jeu` dans l'extrait) ; données d'une mise à jour publiées le jour de sa sortie ; toute modification de l'interface annoncée à l'avance, l'ancienne version restant disponible pendant une période fixée (par exemple six mois), avec un journal des modifications : les modifications des créateurs ne cessent plus de fonctionner du jour au lendemain ;
- **documentation** : un portail des créateurs qui décrit chaque donnée (nom, définition, unité, valeurs possibles : interopérabilité sémantique), donne des exemples comme l'extrait de l'annexe, publie les conditions d'usage et le journal des versions, et ouvre un espace de questions ; un responsable de l'interface au sein de l'équipe du directeur technique, interlocuteur de la communauté (niveau organisationnel).

**Trois règles d'usage** (item 5), parmi :
- **inscription et clé d'accès personnelle** pour chaque créateur ou site : le studio sait qui utilise l'interface et peut retirer l'accès en cas d'abus ;
- **quotas** d'appels par heure et par clé, et fin des relevés automatiques des pages du site : les statistiques, calculées une fois par jour, n'ont pas à être demandées en continu ;
- **interdiction de republier ou de reconstituer des données individuelles** de joueurs (fiches, historiques) ;
- **modifications des règles limitées aux parties non classées** : une modification ne peut pas changer une partie classée ;
- **mention de la source et de la version du jeu** dans les contenus publiés par les sites.

**Deux risques et leur parade** (item 6), parmi :
- **charge sur les serveurs** (50 000 consultations par heure aujourd'hui) : interface séparée des serveurs du jeu, données préparées une fois par jour et servies telles quelles, quotas par clé ;
- **triche dans les parties classées** : aucune donnée en temps réel, statistiques différées et agrégées, modifications des règles réservées aux parties non classées ;
- **données personnelles des joueurs** : aucune donnée individuelle exposée hors du rang et du pseudonyme du classement, agrégats calculés sur un nombre suffisant de parties, règle d'usage interdisant la reconstitution de fiches (annexe 2.5) ;
- **modifications cassées à chaque mise à jour** : gestion des versions décrite à l'item 4 ;
- **charge de l'équipe** (deux personnes pendant six mois, *Ombrelune* en production) : ouverture par étapes, d'abord les caractéristiques des unités et les cartes, puis les statistiques.

**Réponses tolérées**
- Format XML retenu, ou XML et JSON publiés tous deux, si le choix est justifié (outil d'export existant, validation par un schéma) et si la charge de l'équipe est discutée.
- Classement public non exposé, ou limité aux joueurs qui choisissent d'y figurer dans les paramètres de leur compte.
- Diffusion de parties terminées, avec un délai, pour les sites de parties commentées, si le candidat écarte toute donnée en temps réel.
- Autres règles d'usage pertinentes (conditions d'usage commercial des données, rappel en principe des droits du studio sur ses créations, sans analyse juridique).

**Erreurs fréquentes**
- *Interopérabilité réduite à sa dimension technique ou au choix d'un format* : responsables, règles d'usage et documentation oubliés (ET-36 ; `JUR-T01`).
- *Exposer toutes les données demandées par la communauté*, y compris les fiches de joueurs et les parties en cours, sans examen des risques (`JUR-T03`).
- *Interface de programmation présentée comme un produit à acheter*, ou XML et JSON définis sans les rapporter à l'extrait (ET-01 ; `JUR-T01`).
- *Écrire un schéma, une requête ou décrire le détail technique des échanges* — non demandé et hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité, niveaux, formats ouverts, XML, JSON | définitions et usages, sans détail technique | F07 § 7 | notion de cours |
| Interface de programmation | accès normalisé, documenté et contrôlé (versions, accès, quotas) | F03 § 3 | notion de cours |
| Données personnelles | minimisation, données des joueurs, en principe | `rgpd` ; F15 | règlement (UE) 2016/679, applicable depuis le 25/05/2018 |

---

### 2.2 – Les données au service de la décision sur le mode multijoueur (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ». Limites : « le développement d'algorithmes de machine learning n'est pas attendu » ; l'usage des outils ne dispense pas d'une lecture critique des corrélations et des biais ; l'interprétation est reliée à la stratégie. Aucun calcul statistique, aucune requête.

**Annexes mobilisées** : annexe 2.2 (question de la présidente pour juin 2029 ; tableau 2026-2028 : joueurs actifs de *Thalvorn*, part jouant en multijoueur 45 %, 38 %, 30 %, parties 9, 7 et 5 millions par mois, attente 1, 2 et 4 minutes, abandons 10 %, 14 % et 20 %, abonnés 90 000, 110 000 et 120 000, facture 750, 900 et 1 050 k€ ; explication du directeur technique ; affirmation de la directrice du marketing ; six sources et leurs défauts ; tableau de bord de quarante indicateurs ; un analyste, aucun spécialiste de la visualisation) ; annexe 1.1 (*Thalvorn*, abonnement, objectif 1 de « Cap 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Étapes de la chaîne de valeur des données, de la question à la décision, avec le rôle de chaque étape | 0,5 |
| 2 | Question de la présidente reformulée en questions précises ; données retenues et données écartées, justifiées | 1 |
| 3 | Trois traitements de nettoyage appliqués aux défauts de l'annexe (doublons, fuseaux horaires, comptes de test, ou autre défaut pertinent) | 0,5 |
| 4 | Analyses à mener (descriptives et exploratoires), appliquées au tableau ; corrélation distinguée de la causalité dans l'affirmation du marketing ; conclusion prudente | 0,5 |
| 5 | Deux visualisations : type de graphique, données représentées, message | 0,5 |
| 6 | Trois défauts du tableau de bord du marketing ; indicateur complet (formule, source, fréquence, cible, axe) | 1 |

**Réponse attendue**

**La chaîne de valeur des données** (item 1) conduit de la question à la décision : formuler la question de décision ; identifier et collecter les données utiles ; les nettoyer et les préparer (qualité, rapprochement des sources) ; les stocker et les structurer dans le temps ; les analyser ; les restituer (visualisations, note, message) ; décider, puis suivre la décision par un petit nombre d'indicateurs (F08 § 1). Chaque étape ajoute de la valeur ou en perd : un outil d'analyse ne corrige pas une question mal posée ni des données fausses (ET-05).

**La question et les données** (item 2) :
- **question reformulée** : « Le mode multijoueur de *Thalvorn* rapporte-t-il assez, en joueurs, en abonnés et en achats, pour justifier son coût, et quelle option (garder, réduire, fermer) sert le mieux le jeu entretenu dans la durée ? », déclinée en questions précises :
  - la baisse touche-t-elle tous les joueurs, ou certains pays, régions de serveurs ou profils (abonnés, joueurs anciens) ?
  - pourquoi les joueurs quittent-ils le multijoueur : attente, abandons, déconnexions ?
  - combien coûte une partie, ou un joueur, du multijoueur, et où ce coût se forme-t-il (régions peu occupées, hausse des prix) ?
  - que perdrait BRUMELOR en le fermant : abonnés et achats des joueurs qui jouent en multijoueur ?
- **données retenues** : événements de jeu (mode, durée, abandons, compte) ; journaux des serveurs (attente, occupation par région), à extraire dès maintenant puisqu'ils ne sont conservés que trente jours ; comptes (ancienneté, pays) ; abonnements et achats, pour les 60 % de joueurs dont les comptes sont reliés ; facture du fournisseur détaillée par région ; tickets sur l'attente et les déconnexions, après reclassement de la catégorie « autre » ;
- **données écartées ou secondaires** : avis des boutiques, qui ne distinguent pas le solo du multijoueur (lecture qualitative seulement) ; indicateurs de notoriété du marketing (bande-annonce, réseaux sociaux), sans lien avec la question ; l'adresse électronique, inutile à l'analyse (minimisation : un identifiant de compte suffit).

**Trois traitements de nettoyage** (item 3), parmi :
- **supprimer les doublons d'événements** envoyés deux fois après une coupure (même compte, même partie, même événement) : sinon les parties et les abandons sont surestimés ;
- **ramener les heures à un fuseau unique**, à partir du pays du compte ou de la région du serveur : sinon les pics horaires et les comparaisons entre régions sont faux ;
- **exclure les 40 000 comptes de test**, en les marquant à la source pour l'avenir : sinon l'activité de test, concentrée autour des mises à jour, se mêle à celle des joueurs ;
- **reclasser les tickets « autre »** par la lecture de leur texte, pour compter ceux qui portent sur l'attente ou les déconnexions ;
- **signaler le biais du rapprochement** des abonnements : 60 % seulement des joueurs ont relié leurs comptes, et rien ne dit qu'ils ressemblent aux autres.

**Les analyses** (item 4) sont descriptives et exploratoires, sans calcul statistique (F08 § 2) :
- **évolution du coût et de l'usage** : la facture augmente de 40 % entre 2026 et 2028 (750 à 1 050 k€) alors que les parties sont presque divisées par deux (9 à 5 millions par mois) : le coût d'une partie a plus que doublé ; à détailler par région, pour vérifier l'explication du directeur technique (prix relevés, deux régions qui fonctionnent avec peu de joueurs) ;
- **un cercle à vérifier** : moins de joueurs, donc une attente plus longue (1 à 4 minutes), donc plus d'abandons (10 % à 20 %), donc moins de joueurs ; l'analyse par région et par heure dira si l'on peut le rompre en regroupant les joueurs sur moins de serveurs ;
- **abonnés et multijoueur** : les abonnés augmentent (90 000 à 120 000) pendant que le multijoueur recule ; il faut savoir quelle part des abonnés y joue avant de le fermer ;
- **corrélation et causalité** : l'affirmation du marketing (« les joueurs du multijoueur dépensent deux fois plus ») est une corrélation. Les joueurs les plus engagés jouent à la fois davantage en multijoueur et achètent davantage (facteur commun : l'engagement) ; fermer le mode ne ferait pas forcément baisser leurs achats de moitié. Pour s'en approcher, il faudrait comparer des joueurs d'engagement comparable, ou suivre les achats des joueurs qui ont cessé de jouer en multijoueur (ET-26) ;
- **conclusion prudente** : les données montrent un mode de moins en moins utilisé et de plus en plus coûteux par partie ; elles ne permettent pas encore de dire ce que sa fermeture coûterait en abonnés et en achats ; la réduction (moins de régions, files d'attente regroupées) est une option à chiffrer avant la fermeture.

**Deux visualisations** (item 5), parmi :
- deux **courbes** mensuelles de 2026 à 2028, l'une au-dessus de l'autre, sur des axes partant de zéro : le nombre de parties multijoueurs et le coût des serveurs par partie ; message : « une partie coûte de plus en plus cher pendant que l'usage baisse » ; deux graphiques alignés plutôt qu'un double axe, qui fabriquerait une impression de lien ;
- des **barres** par région du monde : taux d'occupation des serveurs et temps d'attente moyen ; message : « certaines régions fonctionnent presque à vide et allongent l'attente » ;
- des **barres empilées à 100 %** : part des abonnés qui jouent en multijoueur, en solo seulement, ou les deux ; message : « ce que la fermeture du mode mettrait en jeu pour l'abonnement » ;
- une **courbe** du temps d'attente et une **courbe** de la part des parties abandonnées, alignées : message : « l'attente et les abandons augmentent ensemble », à présenter comme une piste et non comme une preuve.

**Le tableau de bord du marketing** (item 6) : trois défauts, parmi :
- **trop d'indicateurs** : quarante sur six pages, dont seule la première est lue ; un tableau de bord est un ensemble restreint d'indicateurs choisis pour une décision (F08 § 3) ;
- **aucun lien avec la décision** : rien sur le coût des serveurs, l'attente ou les abandons ;
- **indicateurs cumulés ou de notoriété**, qui ne peuvent que monter ou ne mesurent pas l'usage : comptes créés depuis 2025, téléchargements de la bande-annonce, abonnés aux réseaux sociaux ;
- **agrégats qui masquent l'information** : note moyenne de tous les jeux et de toutes les langues, parties solo et multijoueur ensemble ;
- **ni cible ni définition écrite**, et une **alimentation manuelle** (cinq exports retraités dans un tableur chaque semaine), source d'erreurs et de charge pour le seul analyste.

L'indicateur qui ouvrirait le tableau de bord de la décision :

| Champ | Contenu |
|---|---|
| Nom | part des joueurs actifs de *Thalvorn* qui jouent en multijoueur |
| Formule | joueurs actifs du mois ayant joué au moins une partie multijoueur / joueurs actifs du mois × 100, hors comptes de test et après suppression des doublons |
| Source | événements de jeu nettoyés, rapprochés des comptes des joueurs |
| Fréquence | mensuelle pour le comité de direction ; hebdomadaire pendant le mois qui suit une mise à jour |
| Cible | à fixer par le comité de direction en juin 2029 : par exemple remonter à 35 % fin 2029 (30 % en 2028), avec un seuil d'alerte à 25 % qui déclenche la réduction du mode |
| Axe | client (BSC) |

**Réponses tolérées**
- Indicateur principal financier, par exemple le coût des serveurs par joueur multijoueur actif ou par heure de jeu multijoueur (facture mensuelle / joueurs ou heures du mois, hors comptes de test), s'il porte ses cinq champs.
- Autres visualisations justifiées par le message (carte des régions, barres des tickets par motif).
- Autres questions précises, si elles servent la décision de juin 2029.
- Analyse des avis par lecture d'un échantillon de commentaires, présentée comme un indice qualitatif.

**Erreurs fréquentes**
- *Conclure que fermer le multijoueur ferait perdre la moitié des achats de ses joueurs* : corrélation prise pour une causalité (ET-26).
- *Chaîne réduite à un nouvel outil de visualisation, sans question, sans nettoyage ni restitution* (ET-05 ; `JUR-D01`).
- *Extrapoler la tendance 2026-2028 sans précaution* (prix relevés, régions ouvertes en 2027) (`JUR-D06`).
- *Indicateur sans formule, source, fréquence, cible ou axe, ou liste d'indicateurs génériques* (ET-18) ; calcul statistique ou requête — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle | question, collecte, nettoyage, stockage, analyse, restitution, décision | F08 § 1 | notion de cours |
| Méthodes d'analyse | descriptive, exploratoire | F08 § 2 | notion de cours |
| Qualité des données | doublons, formats, données de test | F08 § 4 ; F07 § 8.3 | notion de cours |
| Visualisation, biais, corrélation et causalité | choix du graphique, double axe, facteur commun | F08 § 5 | notion de cours |
| Tableau de bord, indicateur à cinq champs | ensemble restreint, formule, source, fréquence, cible, axe | F08 § 3 | notion de cours |

---

### 2.3 – Les mégadonnées des jeux, l'informatique en nuage et la souveraineté (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ». Limites : « L'expertise technique des infrastructures (serveurs, réseaux) n'est pas attendue. » Aucune analyse juridique, aucune base de traitement à rechercher : le RGPD, le Data Act, le référentiel du Cigref et SecNumCloud sont mobilisés en principe, d'après l'annexe 2.5.

**Annexes mobilisées** : annexe 2.3 (1,5 To par jour en moyenne, 4 To au pic, 2 000 To conservés sans règle de suppression ; journaux, tickets et avis dans une dizaine de langues ; traitements de nuit ; comptes et télémétrie chez un fournisseur dont la maison mère est soumise à un droit à portée extraterritoriale, centres de données dans l'Union ; transferts sortants coûteux, services propres ; deux options ; demande de l'éditeur actionnaire) ; annexe 2.5 (RGPD, Data Act, référentiel du cloud de confiance du Cigref, SecNumCloud) ; annexe 2.2 (abonnés et multijoueur, données de jeu rattachées au compte) ; annexe 1.1 (six millions de comptes, capital).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Caractéristiques des mégadonnées illustrées par les données des jeux (volume, vélocité, variété, véracité, valeur) | 0,5 |
| 2 | Enjeux de l'informatique en nuage (élasticité, paiement à l'usage, dépendance, coûts de sortie, responsabilité) et de la souveraineté (droit applicable distingué de la localisation, maîtrise de la dépendance) | 0,5 |
| 3 | Deux options comparées selon trois critères ; option recommandée et argumentée | 0,5 |
| 4 | Réponse à la demande de l'éditeur actionnaire, argumentée et assortie d'une proposition | 0,5 |

**Réponse attendue**

**Les mégadonnées** (item 1) désignent des données dont le volume, la vitesse de production et la diversité dépassent les outils et les méthodes habituels (F07 § 0) ; chez BRUMELOR :
- **volume** : 1,5 To par jour en moyenne, environ 2 000 To conservés ;
- **vélocité** : un flux continu, avec des pointes à 4 To par jour après une mise à jour ; un traitement de nuit ne répond pas au besoin de la production de détecter un déséquilibre dans l'heure ;
- **variété** : événements structurés, journaux des serveurs, textes libres des tickets et des avis dans une dizaine de langues ;
- **véracité** : doublons, heures sans fuseau, comptes de test (annexe 2.2) ;
- **valeur** : les données n'en ont que si elles servent une décision (équilibre des unités, avenir du multijoueur) ; 2 000 To conservés sans règle de suppression coûtent sans rapporter, et les données rattachées à un compte ne peuvent être gardées sans limite (annexe 2.5).

**L'informatique en nuage et la souveraineté** (item 2) :
- le nuage apporte l'**élasticité** (absorber les pointes de 4 To), le **paiement à l'usage** et des **services d'analyse** prêts à l'emploi ; il crée une **dépendance** au fournisseur (services propres, coût des transferts sortants pour reprendre les données), des **coûts variables** difficiles à prévoir, et ne transfère pas la responsabilité : BRUMELOR reste responsable des données qu'il confie à son prestataire (F03 § 5.2 ; annexe 2.5) ;
- la **souveraineté numérique** est la maîtrise du lieu où sont les données, du **droit qui s'applique au prestataire** et des dépendances. Des centres de données situés dans l'Union ne suffisent pas : la maison mère du fournisseur est soumise à un droit qui permet à ses autorités d'exiger l'accès aux données, même hébergées à l'étranger (ET-37). Le référentiel du Cigref retient trois piliers (sécurité, immunité aux lois extra-européennes, maîtrise de la dépendance) ; SecNumCloud permet de qualifier une offre protégée contre ces lois ; le Data Act facilite le changement de fournisseur et la récupération des données (annexe 2.5).

**La comparaison des deux options** (item 3), selon trois critères, parmi :

| Critère | Option 1 : tout laisser chez le fournisseur actuel | Option 2 : comptes chez un hébergeur européen, télémétrie anonymisée chez le fournisseur actuel |
|---|---|---|
| Protection et souveraineté des données des joueurs | faible : six millions de comptes, et la télémétrie qui leur est rattachée, exposés à un droit étranger | forte pour les comptes (offre qualifiée SecNumCloud) ; la télémétrie n'est plus une donnée personnelle si elle est réellement anonymisée, ce qui est à vérifier : des parcours de jeu très détaillés permettent parfois de retrouver un joueur, et une télémétrie seulement pseudonymisée resterait une donnée personnelle (annexe 2.5) |
| Capacité d'analyse | forte : données reliées, outils d'analyse du fournisseur | réduite : sans l'identifiant du compte, plus d'analyse par abonné ou par ancienneté, que la question du multijoueur exige (annexe 2.2) ; outils moins nombreux chez l'hébergeur européen |
| Coût, effort et dépendance | aucun effort immédiat, mais une dépendance qui grandit avec le volume et les services propres | environ 150 k€, deux personnes pendant six mois et 40 k€ de plus par an ; deux prestataires à piloter ; dépendance réduite pour les données les plus sensibles |

Conclusion : **l'option 2, aménagée**, parce que les comptes des joueurs sont les données les plus sensibles et le cœur de l'abonnement : avant l'anonymisation, ajouter aux événements des attributs non identifiants (abonné ou non, tranche d'ancienneté, région) pour garder les analyses utiles ; réaliser les analyses par compte chez l'hébergeur européen ; fixer une durée de conservation de la télémétrie ; préparer la récupération des données chez le fournisseur actuel en s'appuyant sur le Data Act ; programmer la migration après la décision de juin 2029 sur le multijoueur.

**La réponse à l'éditeur actionnaire** (item 4) : **ne pas transmettre une copie quotidienne de toutes les données brutes**, et proposer un partage limité :
- les comptes et les données de jeu rattachées sont des données personnelles : une finalité imprécise (« mieux conseiller »), l'absence de minimisation et un envoi hors de l'Union européenne ne sont pas acceptables en l'état : les joueurs ont confié ces données à BRUMELOR pour jouer, et le studio, qui répond de leur protection, en perdrait la maîtrise une fois copiées chez un tiers (annexe 2.5) ;
- les données de jeu sont un actif stratégique du studio, et l'éditeur publie lui-même des jeux de stratégie : les lui livrer brutes revient à lui transmettre un savoir-faire concurrent ;
- proposer à la place : préciser avec l'éditeur les questions sur lesquelles il veut conseiller BRUMELOR ; lui transmettre, à intervalle régulier, des indicateurs agrégés et anonymisés (fréquentation, fidélité des joueurs, usage du multijoueur) ; encadrer ce partage dans une convention (finalité, données, durée, sécurité, interdiction de tenter une réidentification), décidée par la présidente après avis de la personne chargée de la protection des données, sans analyse juridique au-delà du principe.

**Réponses tolérées**
- Option 1 retenue, si elle s'accompagne de mesures argumentées (exigences contractuelles inspirées du référentiel du Cigref, plan de réversibilité, réduction des données conservées) et si le risque lié au droit étranger est explicitement assumé.
- Mégadonnées présentées par trois ou quatre caractéristiques (les « 3 V » ou « 4 V ») si elles sont illustrées par l'annexe.
- Autres critères pertinents (réversibilité, compétences de l'équipe, délai de mise en œuvre).
- Partage avec l'éditeur par un tableau de bord commun ou par l'interface de programmation de l'annexe 2.1, s'il reste limité à des données agrégées.

**Erreurs fréquentes**
- *Hébergement « souverain » réduit à des centres de données situés en Europe* (ET-37).
- *Modèles de service et de déploiement confondus, ou nuage présenté comme une externalisation sans responsabilité du client* (ET-30 ; `JUR-G11`).
- *Accepter la demande de l'éditeur parce qu'il est actionnaire, ou la refuser sans proposer de partage utile* (`JUR-N01`).
- *Analyse juridique des transferts ou recherche d'une base de traitement* — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Mégadonnées | volume, vélocité, variété, véracité, valeur | F07 § 0 | notion de cours |
| Informatique en nuage | modèles, responsabilité partagée, réversibilité, souveraineté | F03 § 5 ; F07 § 8.5 | notion de cours |
| Anonymisation et pseudonymisation | données personnelles ou non | F07 § 8.6 | notion de cours |
| Données personnelles et transferts | finalité, minimisation, responsabilité, transferts hors de l'Union en principe | `rgpd` ; F15 § 7 | règlement (UE) 2016/679, applicable depuis le 25/05/2018 |
| Changement de fournisseur en nuage | récupération des données, en principe | `data_act` | règlement (UE) 2023/2854, applicable depuis le 12/09/2025 |
| Cloud de confiance | trois piliers | `cigref_cloud_confiance` | Cigref, V1 du 27/05/2021, V2 disponible |
| SecNumCloud | qualification d'une offre, protection contre les lois extra-européennes | `secnumcloud_3_2` | ANSSI, version 3.2 du 08/03/2022, en vigueur |

---

### 2.4 – Le coût des serveurs du jeu multijoueur (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », appliquée à la comparaison de deux modes d'hébergement des serveurs du jeu sur trois ans, par additions de tête. Limites : aucun calcul actualisé, aucune analyse d'écarts, aucune règle comptable ; ce n'est pas le coût complet d'un produit au sens du contrôle de gestion.

**Annexes mobilisées** : annexe 2.4 (option A, nuage à la demande : consommation 2 700 ; option B, serveurs dédiés : location 1 350, mise en place 300, engagement ferme de trois ans ; conclusion de l'équipe : 1 050 k€ d'économies, « retour sur investissement en huit mois » ; coûts non retenus : transferts sortants, capacité d'appoint, supervision, astreintes, temps de l'équipe ; sensibilité de 70 k€ par an pour 10 % de parties ; décision de juin 2029) ; annexe 2.2 (parties de 9 à 5 millions par mois, facture de 1 050 k€ en 2028) ; annexe 1.1 (dépenses du SI d'environ 6 M€, équipe de quatorze personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | TCO défini (tous les coûts sur la durée, y compris ceux que personne ne facture, sans actualisation) ; coûts directs, indirects et cachés distingués | 0,5 |
| 2 | Comparaison complétée et coûts classés : A 3 300 k€ (2 700, 150, 450) ; B 3 000 k€ (1 650, 750, 600) | 0,5 |
| 3 | ROI et délai de récupération distingués ; « huit mois » apprécié : coûts récurrents omis, économie réelle de 200 k€ par an et non de 450, récupération en 18 mois environ, absence d'hypothèses | 0,5 |
| 4 | Option recommandée et justifiée, avec ses conditions (décision sur le multijoueur, sensibilité à la fréquentation, engagement ferme) | 0,5 |

**Réponse attendue**

**Le coût total de possession (TCO)** (item 1) est la somme de tous les coûts d'une solution sur sa durée d'utilisation : acquisition ou location, mise en place, exploitation, supervision, support, temps des équipes internes, évolutions et sortie, y compris les coûts que personne ne facture (F09 § 3.1). Il ne s'actualise pas ; il se compare entre options sur un même horizon, ici trois ans. On distingue :
- les **coûts directs**, facturés pour la seule solution comparée : la consommation des machines ou la location des serveurs, leur mise en place ;
- les **coûts indirects**, ressources partagées dont une part revient à la solution : temps de l'équipe des outils et de l'infrastructure, astreintes, outil de supervision commun avec la ferme de calcul ;
- les **coûts cachés**, absents du prix affiché et révélés par l'usage : transferts sortants, capacité d'appoint pour les pics de lancement (F09 § 2).

**La comparaison complétée** (item 2), en milliers d'euros sur trois ans :

| Catégorie | Option A : nuage à la demande | Option B : serveurs dédiés loués |
|---|---|---|
| **Coûts directs** | consommation : **2 700** | location 1 350 + mise en place 300 : **1 650** |
| **Coûts indirects** | temps de l'équipe 120 + astreintes 30 : **150** | temps de l'équipe 480 + astreintes 180 + supervision 90 : **750** |
| **Coûts cachés** | transferts sortants : **450** | transferts sortants 150 + capacité d'appoint 450 : **600** |
| **Coût total sur trois ans** | **3 300**, soit 1 100 par an | **3 000**, soit 900 par an hors mise en place |

Lecture : la comparaison initiale annonçait 1 050 k€ d'économies ; l'option B reste moins chère, mais de **300 k€** seulement sur trois ans (environ 9 %). Elle déplace des coûts vers l'équipe du directeur technique (l'équivalent de deux personnes au lieu d'une demi-personne, alors qu'*Ombrelune* la mobilise) et vers les pics de lancement. L'option A représente environ 1,1 M€ par an, près d'un cinquième des dépenses du SI (6 M€) : la décision relève de la présidente.

**Le retour annoncé** (item 3) : le **ROI** rapporte le gain net au coût engagé ; le **délai de récupération** est le temps nécessaire pour que les économies cumulées couvrent le coût de départ (F09 § 3.3). Les « huit mois » de l'équipe sont un délai de récupération, présenté à tort comme un retour sur investissement, et il est surestimé :
- il compare la seule consommation de A (900 par an) à la seule location de B (450 par an) : en comptant tous les coûts récurrents, A coûte 1 100 par an et B 900 ; l'**économie réelle est de 200 k€ par an**, et non de 450 ;
- la mise en place de 300 k€ est donc couverte en **18 mois** environ, et non en huit ;
- le calcul ne dit pas ses **hypothèses** : fréquentation et prix de 2028 supposés stables, *Ombrelune* exclu, engagement ferme de trois ans ignoré.

**La recommandation** (item 4) : **ne pas signer l'option B avant la décision de juin 2029 sur le multijoueur**, et garder l'option A en attendant, en réduisant son coût (regrouper les joueurs sur moins de régions, comme l'annexe 2.2 le suggère).
- Si le mode est **gardé** et sa fréquentation stabilisée, l'option B devient intéressante : environ 300 k€ d'économies sur trois ans, à condition de prévoir la charge de l'équipe et la capacité des pics de lancement.
- Si le mode est **réduit** ou si la baisse continue, l'option A est préférable : une baisse de 30 % des parties, comparable à celle de 2028 (7 à 5 millions par mois), réduit la consommation de A d'environ 210 k€ par an et efface l'avantage de B, dont la location reste due pendant trois ans.
- Si le mode est **fermé**, l'engagement ferme de B deviendrait un coût sans usage.

**Réponses tolérées**
- Autre classement justifié : transferts sortants et capacité d'appoint parmi les coûts directs (facturés par le fournisseur ou l'hébergeur), coûts cachés limités à ceux que la comparaison initiale a omis ; temps de l'équipe et astreintes parmi les coûts cachés (coûts internes non facturés) ; l'essentiel est le total de chaque option et la distinction argumentée.
- Recommandation de l'option B, si elle repose sur une hypothèse explicite de maintien du multijoueur et de stabilité de sa fréquentation, et sur des conditions (charge de l'équipe, durée d'engagement négociée).
- Délai de récupération exprimé de façon approchée (« plus d'un an », « environ un an et demi »).
- Mention qu'un ratio simple ne tient pas compte du moment où les coûts et les économies surviennent.

**Erreurs fréquentes**
- *TCO réduit au prix de la consommation ou de la location ; temps de l'équipe ou coûts cachés oubliés* (ET-33).
- *ROI et délai de récupération confondus ; retour annoncé accepté sans critique* (ET-33 ; `JUR-T03`).
- *Choix fondé sur le seul total, sans sensibilité à la fréquentation ni lien avec la décision sur le multijoueur* (`JUR-T03` ; `JUR-D06`).
- *Calcul actualisé, analyse d'écarts ou traitement comptable des serveurs* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TCO, coûts directs, indirects et cachés | définition, postes, horizon | F09 § 2 et § 3.1 | notion de cours |
| ROI et délai de récupération | définitions, calcul de tête, limites | F09 § 3.3 | notion de cours |
| Informatique en nuage | paiement à l'usage, élasticité, coûts variables | F03 § 5.1 | notion de cours |

---

## DOSSIER 3 – AUDITER, FIABILISER ET SÉCURISER LE SYSTÈME D'INFORMATION ET EN MESURER L'EMPREINTE (15 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la chaîne de publication des mises à jour | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2 |
| 3.2 L'horodatage des créations et le paiement en jetons | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations | 1,5 |
| 3.3 La fiabilité des revenus et des indicateurs | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 4 |
| 3.4 Les accès et la continuité de la production et des jeux | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 4 |
| 3.5 La mesure de l'empreinte environnementale du système d'information | `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, fiabiliser et sécuriser le système d'information et en mesurer l'empreinte** |  | **15** |

Répartition indicative : connaissances (méthodologie d'audit du SI, registres distribués et cadre de MiCA, d'eIDAS 2 et d'ISO 22739, enjeux de la fiabilité d'un SI comptable et décisionnel, gestion des identités et des accès, plans de continuité et de reprise, outils et indicateurs de mesure : items 3.1 a-1, 3.2 a-3 en partie, 3.3 a-1, 3.4 a-1 et a-5, 3.5 a-1, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 11,5 points, soit environ 77 %. Durée conseillée : 15 points × 4,5 minutes, soit environ 68 minutes (1 h 08).

---

### 3.1 – L'audit de la chaîne de publication des mises à jour (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ». Limites : aucun constat à rédiger, aucune lettre de mission ; aucune norme d'audit, aucun audit légal, aucune écriture ; aucun test technique ; le contrat de l'ESN de tests n'est pas traité.

**Annexes mobilisées** : annexe 3.1 (procédure de 2026, entretien de M. FERNAGUET, trois incidents, demande de la présidente, échelle du cabinet), annexe 3.6 (COBIT 2019, COSO 2013) et annexe 1.1 (*Castelmire*, son extension et *Thalvorn* ; quatre boutiques numériques et magasins de consoles ; serveurs du jeu multijoueur chez un fournisseur d'informatique en nuage ; objectif 1 de « Cap 2032 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Méthodologie d'audit du SI présentée par étapes (cadrage, prise de connaissance et cartographie des processus, évaluation des risques, identification puis évaluation des contrôles attendus et existants, restitution, suivi), avec un référentiel utilisé comme grille (COBIT 2019, COSO) et appliquée à la demande de la présidente | 0,5 |
| a-2 | Cartographie sommaire du processus : sept étapes, acteurs prévus et réels, outils, contrôles prévus par la procédure et contournements relevés | 0,5 |
| a-3 | Trois risques formulés comme des événements, rattachés aux incidents de 2028 et évalués selon l'échelle du cabinet (probabilité, impact, risque majeur ou modéré), avec justification | 0,5 |
| a-4 | Trois contrôles internes rattachés aux risques, dont la séparation des tâches entre compilation, approbation et publication, avec un circuit d'urgence encadré | 0,5 |

**Réponse attendue**

**Méthodologie** (a-1). L'audit du SI est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel, la maîtrise d'un processus ou d'une partie du SI, à partir de preuves, et débouche sur des recommandations hiérarchisées (F10 § 1.1). Sa démarche suit plusieurs étapes (F10 § 1.2) :

| Étape | Contenu | Application à la chaîne de publication |
|---|---|---|
| Cadrage | mandant, objectifs, périmètre, référentiel, équipe, calendrier | mandat de la présidente ; périmètre : les sept étapes de la procédure de 2026, pour les quatre boutiques et magasins de consoles et les serveurs de *Thalvorn*, mises à jour de contenu et correctifs de 2028 ; grilles : objectifs de COBIT 2019 relatifs aux changements et aux accès, composantes du COSO (évaluation des risques, activités de contrôle, pilotage) ; équipe : le directeur (la directrice) des opérations et le cabinet ; restitution au comité de direction du lundi 4 juin 2029 |
| Prise de connaissance et cartographie des processus | entretiens, documents, description du processus réel et de ses écarts à la procédure | lecture de la procédure de 2026, entretiens (M. FERNAGUET, M. MERSANDIER, testeurs, ESN de tests), fiches de publication de 2028, droits sur les portails |
| Évaluation des risques | identification des événements redoutés, probabilité et impact, hiérarchisation | échelle du cabinet (annexe 3.1) ; risques majeurs audités en priorité |
| Contrôles internes | contrôles attendus face à chaque risque, puis contrôles existants : conception, puis application effective, vérifiée sur un échantillon | les 26 publications de 2028 : fiche signée ou non, tests faits ou non, personne qui a publié |
| Restitution et suivi | constats validés avec les audités, recommandations hiérarchisées, plan d'action et suivi | présentation au comité de direction ; suivi avant la première mise à jour toutes les six semaines, en 2030 |

**Cartographie sommaire** (a-2) :

| Étape | Acteur prévu | Acteur réel en 2028 | Outil | Contrôle prévu | Constat |
|---|---|---|---|---|---|
| 1. Validation du code | développeurs | développeurs | dépôt du code | relecture par un second développeur | contrôle appliqué ; aucune liste des modifications des correctifs |
| 2. Compilation | responsable des publications | M. FERNAGUET | ferme de calcul | — | seule la dernière version est conservée ; aucun marquage connu ne distingue une version de test d'une version candidate |
| 3. Tests internes | testeurs salariés | testeurs salariés | tableau de suivi des défauts | défauts bloquants enregistrés | réduits à une demi-journée pour les correctifs urgents |
| 4. Tests externalisés | ESN de tests | ESN de tests, sauf correctifs urgents | espace d'échange | rapport des défauts | contournés pour 15 correctifs sur 22 |
| 5. Approbation | directeur technique | M. FERNAGUET pour les correctifs urgents | fiche de publication (tableur) | signature si aucun défaut bloquant | 15 correctifs sans signature ; 9 publications sur 26 sans fiche ; « urgent » non défini |
| 6. Envoi aux boutiques et magasins de consoles | responsable des publications | M. FERNAGUET ou deux développeurs | portails | contrôle de conformité par les fabricants de consoles | trois personnes administrateurs ; aucune vérification que la version envoyée est celle qui a été approuvée |
| 7. Mise en ligne sur les serveurs | responsable des publications | M. FERNAGUET | console d'administration du fournisseur | date d'activation | retour à la version précédente prévu, mais ni décrit ni préparé |

Le processus cumule entre les mains d'une même personne la compilation, l'approbation et la publication pour la majorité des correctifs : le contrôle central prévu par la procédure (l'approbation par le directeur technique) est contourné, sans trace.

**Trois risques évalués** (a-3) :

| Risque (événement redouté) | Incident de 2028 | Probabilité | Impact | Évaluation |
|---|---|---|---|---|
| R1. Publication d'une version non testée ou non approuvée, qui dégrade le jeu | vendredi 22 septembre 2028 : classement de 40 000 joueurs remis à zéro, deux jours, environ 3 000 demandes | forte : 15 correctifs sur 22 sans signature ni tests externalisés | important : joueurs et abonnés touchés, assistance saturée | majeur |
| R2. Publication d'une version erronée (version de test, mauvais jeu, mauvaise plateforme) | mardi 17 octobre 2028 : version de test de *Castelmire* en ligne six heures, environ 12 000 téléchargements, commandes de triche diffusées | moyenne : un cas en 2028, mais aucun contrôle de l'identité de la version et trois personnes habilitées à envoyer | grave : image du studio, triche, et pour *Ombrelune*, divulgation possible d'un jeu non publié | majeur |
| R3. Impossibilité de revenir à la version précédente après un échec | jeudi 7 décembre 2028 : quatre jours de jeu bloqué au lancement pour certains joueurs, environ 1 500 avis négatifs | moyenne : seule la dernière version est conservée et le retour arrière n'est ni décrit ni préparé | grave : jeu inutilisable plusieurs jours, avis durables sur les boutiques | majeur |

Les trois risques sont majeurs ; avec une mise à jour de contenu par jeu toutes les six semaines à partir de 2030, leur probabilité augmentera si rien ne change. Le manque de traçabilité (9 publications sans fiche, contenu des correctifs inconnu) aggrave les trois.

**Trois contrôles internes attendus** (a-4) :
1. **Séparation des tâches** (R1) : la personne qui compile ne peut pas approuver ; l'approbation est donnée par le directeur technique ou par un suppléant nommé, jamais par le responsable des publications ; les droits de publication sur les portails et sur la console des serveurs sont réservés à deux personnes nommées, distinctes de celles qui compilent, sur des comptes nominatifs. Un **circuit d'urgence** écrit définit le correctif urgent (critères), impose des tests minimaux et une approbation à deux personnes, par exemple le directeur technique ou son suppléant joint à distance, et prévoit une revue a posteriori de chaque correctif urgent. C'est un contrôle préventif.
2. **Contrôle de l'identité de la version** (R2) : chaque version compilée reçoit un numéro unique, une empreinte et un marquage « test » ou « candidate » ; la fiche de publication, tenue dans un outil et non dans un tableur, enregistre le numéro approuvé ; avant l'envoi, une seconde personne vérifie que la version déposée sur le portail est celle de la fiche ; les versions de test ne peuvent pas être déposées sur les portails. Contrôle préventif, complété par une revue mensuelle des publications (contrôle détectif).
3. **Conservation des versions et retour arrière préparé** (R3) : chaque version publiée et ses données sont archivées ; la fiche de publication indique la version de retour, la procédure de retour arrière et le critère de déclenchement ; le retour arrière est essayé avant chaque mise à jour de contenu ; une publication sans fiche complète est refusée.

Ces contrôles relèvent des activités de contrôle et des contrôles généraux sur la technologie du COSO, et de la gestion des changements dans COBIT 2019 ; leur application effective sera vérifiée sur les publications de 2029.

**Réponses tolérées**
- Autres risques appuyés sur l'annexe : publication sans traçabilité (fiche absente, contenu des correctifs inconnu), droits d'administration excessifs sur les portails, dépendance à une seule personne pendant ses congés.
- Autre évaluation d'un risque (par exemple R2 jugé modéré parce qu'un seul cas est connu), si elle applique l'échelle du cabinet et la justifie.
- Méthodologie présentée sous une autre forme (schéma, Gantt), si la cartographie, l'évaluation des risques et les contrôles y figurent.
- Autre contrôle de séparation des tâches, si la compilation, l'approbation et la publication ne sont plus cumulées.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, étapes ou livrables oubliés (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Risques génériques* (« risque informatique ») non rattachés aux incidents ou non évalués (`JUR-T01`).
- *Séparation des tâches réduite à « faire valider par quelqu'un »* sans dire qui fait quoi, ni traiter le cas des correctifs urgents (`JUR-T03`).
- *Constats rédigés* ou négociation avec l'ESN de tests développée à la place de la méthodologie (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, démarche, livrables | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles généraux et applicatifs, préventifs et détectifs, séparation des tâches | F10 § 2 et § 3.1 | notion de cours |
| COBIT 2019 | grille de gouvernance et de management | `cobit_2019` ; F10 § 2 | en vigueur |
| COSO 2013 | cinq composantes, dix-sept principes, activités de contrôle | `coso_2013` ; F10 § 2 | en vigueur |

---

### 3.2 – L'horodatage des créations et le paiement en jetons (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ». Limites : aucun développement ; aucune fiscalité ; aucune écriture ; MiCA, eIDAS 2 et ISO 22739 en principe, sans analyse juridique, notamment de la valeur probante d'un horodatage ou des droits sur les créations.

**Annexes mobilisées** : annexe 3.2 (faits, note d'ORMÉLIDE, questions du comité de direction), annexe 3.6 (MiCA, eIDAS 2, ISO 22739:2024, RGPD) et annexe 1.1 (une soixantaine d'indépendants ; objectif 4 de « Cap 2032 » : sécuriser les créations du studio ; *Ombrelune*, en production).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Horodatage : une opportunité (preuve d'existence et d'intégrité à une date, indépendante d'un administrateur interne) et deux risques appuyés sur l'annexe (divulgation par le registre public du nom des fichiers et des projets ; preuve limitée, qui ne dit rien de l'auteur ni des droits, et dépend de la conservation du fichier d'origine et d'une jeune entreprise) | 0,5 |
| a-2 | Paiement en jetons : une opportunité (rapidité, frais de BRUMELOR réduits d'environ 36 k€ à 3,6 k€) et deux risques appuyés sur l'annexe (prestataire non encore agréé ; frais, clés et risques reportés sur les indépendants) | 0,5 |
| a-3 | Cadre : jetons de monnaie électronique régis par MiCA (émetteur agréé, prestataire agréé), horodatage parmi les services de confiance d'eIDAS 2, ISO 22739 simple vocabulaire ; blockchain distinguée d'une base de données partagée ; recommandation argumentée pour chaque proposition | 0,5 |

**Réponse attendue**

Un **registre distribué** est répliqué entre de nombreux nœuds et mis à jour par consensus ; dans une blockchain, chaque bloc contient l'empreinte du précédent, si bien qu'une inscription passée ne peut pratiquement plus être modifiée. À la question de M. CHAVERLOT, on répond qu'il ne s'agit pas d'une base de données partagée, qu'un administrateur peut modifier : l'intérêt d'une blockchain publique est justement de fournir un témoin que ni BRUMELOR ni ORMÉLIDE ne contrôlent (F11 § 1). L'horodatage d'empreintes est un usage reconnu de « certification » (F11 § 2.1) : un seul acteur écrit, mais il cherche une preuve opposable à des tiers sans avoir à leur demander de lui faire confiance, ce que la date d'un fichier modifiable par un administrateur ne procure pas.

**Proposition 1 – Horodater les créations** (a-1) :
- *Opportunité* : une preuve que tel fichier existait, à l'identique, à telle date, indépendante des administrateurs du dépôt, sans divulguer le fichier lui-même (seule son empreinte est inscrite) ; elle répond à la difficulté rencontrée en 2028 avec le thème musical de *Castelmire* et à l'objectif « sécuriser les créations du studio », pour environ 40 000 créations par an et 20 k€ par an.
- *Risque 1 – la divulgation* : ORMÉLIDE inscrit aussi le nom du fichier et le nom du projet sur un registre public, lisible par tous et pratiquement impossible à effacer (remarque de M. MERSANDIER) : les noms des décors d'*Ombrelune*, jeu non annoncé, seraient exposés. Seule l'empreinte doit être inscrite ; si un nom de fichier contenait des données personnelles (nom d'un musicien), le RGPD imposerait de ne pas l'inscrire sur un registre inaltérable.
- *Risque 2 – une preuve plus étroite que promis* : la « preuve infalsifiable » établit l'existence d'un fichier à une date, non son auteur, ni la titularité des droits (le thème de *Castelmire* avait été composé par un indépendant), ni la ressemblance avec une œuvre copiée ; elle ne vaut que si le fichier d'origine est conservé intact, car toute modification change l'empreinte ; elle dépend enfin d'une jeune entreprise (pérennité, export des preuves si elle disparaît). Sa valeur devant un juge n'est pas à analyser ici.

**Proposition 2 – Payer les indépendants en jetons** (a-2) :
- *Opportunité* : des paiements reçus en quelques minutes au lieu de trois à cinq jours ouvrés ; des frais supportés par BRUMELOR ramenés d'environ 36 k€ à environ 3,6 k€ par an (0,4 % de 900 k€) ; une valeur stable par rapport à l'euro, s'agissant de jetons de monnaie électronique adossés à l'euro.
- *Risque 1 – un prestataire non agréé* : ORMÉLIDE convertit, transfère et, au moins un temps, détient des jetons pour le compte de BRUMELOR : ce sont des services sur crypto-actifs, qui supposent un agrément ; sa demande n'est qu'« en cours d'examen ». BRUMELOR dépendrait aussi de l'établissement émetteur partenaire.
- *Risque 2 – des frais et des risques reportés sur les indépendants* : chacun doit ouvrir un portefeuille, garder sa clé privée (la perdre, c'est perdre les fonds), puis échanger les jetons contre sa monnaie locale sur une plate-forme qui prélève ses propres frais : les « frais divisés par dix » le sont pour BRUMELOR, pas nécessairement pour les indépendants, qui se plaignent déjà des frais (question de M. CHAVERLOT). Un transfert vers une mauvaise adresse est pratiquement irréversible ; les adresses de portefeuille des indépendants deviennent des données personnelles à protéger ; le rapprochement de ces paiements avec le progiciel de comptabilité et d'achats est à organiser. L'économie en jeu, de l'ordre de 32 k€ par an, est modeste au regard de ces risques.

**Cadre** (a-3) :
- **MiCA** (règlement (UE) 2023/1114, applicable depuis le 30/12/2024, et depuis le 30/06/2024 pour les jetons de monnaie électronique) : les jetons de monnaie électronique sont des crypto-actifs qu'il régit ; ils ne peuvent être émis que par un établissement de crédit ou un établissement de monnaie électronique, et les services de conservation et d'échange qu'ORMÉLIDE propose supposent l'agrément de prestataire de services sur crypto-actifs (annexe 3.6, F11 § 3.1). BRUMELOR, qui n'émettrait aucun jeton, n'a pas à être agréée ; elle doit en revanche n'utiliser que des prestataires agréés : tant que l'agrément d'ORMÉLIDE n'est pas obtenu, la proposition 2 ne peut pas être retenue.
- **eIDAS 2** (règlement (UE) 2024/1183, modifiant le règlement (UE) n° 910/2014) : l'horodatage électronique fait partie des services de confiance encadrés au niveau européen, qui peuvent être fournis par des prestataires qualifiés ; c'est une solution à comparer à celle d'ORMÉLIDE, sans en analyser ici la valeur juridique.
- **ISO 22739:2024** n'est qu'une norme de **vocabulaire** : employer ses termes ne garantit ni la sécurité, ni la qualité, ni le sérieux d'un service ; elle ne fixe aucune exigence et ne donne lieu à aucune certification. L'argument d'ORMÉLIDE est sans portée.

**Recommandation** (a-3) :
- *Horodatage* : intérêt réel, à condition de le cadrer. Lancer un essai limité, par exemple aux créations d'*Ombrelune*, avec l'inscription de la seule empreinte (aucun nom de fichier ni de projet), l'archivage des fichiers d'origine, l'export régulier des preuves et une clause de réversibilité ; comparer avec un horodatage fourni par un prestataire qualifié au sens d'eIDAS 2, avant de généraliser.
- *Paiement en jetons* : ne pas retenir la proposition en l'état ; attendre au minimum l'agrément d'ORMÉLIDE, interroger les indépendants sur leurs propres frais et leurs attentes, et comparer avec des solutions de paiement international classiques moins coûteuses.

**Réponses tolérées**
- Autre opportunité de l'horodatage : preuve de la date de livraison des créations des indépendants, ou preuve d'intégrité des versions du jeu.
- Autre risque de l'horodatage : coût de 20 k€ par an rapporté à l'usage réel des preuves ; consommation d'énergie du registre, plus faible avec une preuve d'enjeu mais non mesurée par ORMÉLIDE.
- Rejet des deux propositions, s'il est argumenté et assorti d'une solution de remplacement (horodatage par un prestataire qualifié ; paiement international classique moins coûteux).
- Essai du paiement en jetons avec quelques indépendants volontaires, une fois l'agrément obtenu, si les risques sont traités.

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données partagée* (`ET-08`).
- *Opportunités sans risques*, ou l'inverse (`ET-19`).
- *MiCA présenté comme régissant la façon dont les jetons figurent dans les comptes ou leur fiscalité* (`ET-35`) ; jetons de monnaie électronique présentés comme hors du champ de MiCA.
- *ISO 22739 présentée comme une garantie ou une norme certifiable* (F11 § 6) ; *norme, règlement et solution confondus* (`JUR-S06`).
- *Analyse juridique de la valeur probante ou des droits d'auteur* développée : hors du dossier (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués, horodatage | principes, usages, grille d'opportunité, limites | F11 § 1 et § 2 | notion de cours |
| MiCA | jetons de monnaie électronique, émetteurs, prestataires de services sur crypto-actifs agréés | `mica` ; F11 § 3.1 | applicable depuis le 30/12/2024 |
| eIDAS 2 | services de confiance, dont l'horodatage électronique | `eidas2` ; F11 § 3.4 | en vigueur |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | aucune donnée personnelle inscrite sur un registre inaltérable ; adresses de portefeuille | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – La fiabilité des revenus et des indicateurs (4 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels » (intégrité des interfaces, rapprochements, piste d'audit, qualité et définition des données décisionnelles). Limites : aucune règle comptable, aucune écriture, aucun audit légal, aucune analyse d'écarts ; aucun calcul au-delà de la lecture des montants.

**Annexes mobilisées** : annexe 3.3 (canaux de vente, constats, joueurs actifs) et annexe 1.1 (52 M€ de chiffre d'affaires, 88 % par quatre boutiques numériques et magasins de consoles, 12 % par la boutique en ligne ; 1,8 million de joueurs actifs ; progiciel de comptabilité et d'achats, outils d'analyse des données de jeu ; objectif 1 de « Cap 2032 »).

**Barème indicatif (4 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Enjeux de la fiabilité d'un SI comptable et décisionnel présentés (exhaustivité, exactitude, bonne période, traçabilité, rapprochements, définitions communes) et appliqués à BRUMELOR (88 % des ventes connues par des relevés externes, décisions de « Cap 2032 », associés et éditeur actionnaire) | 0,5 |
| a-2 | Quatre failles relevées et appuyées sur l'annexe 3.3 : ressaisie manuelle de relevés hétérogènes ; absence de rapprochement en cours d'année ; absence de piste d'audit et tableau de bord tiré du tableur ; définitions divergentes des joueurs actifs | 1 |
| a-3 | Mesure 1 : intégration automatique des relevés (format commun, correspondances, ventes, commissions et remboursements séparés, taux de change de référence unique, totaux de contrôle et rejets tracés), rattachée à la ressaisie | 0,5 |
| a-4 | Mesure 2 : rapprochements mensuels (relevés, versements, progiciel ; commandes de la boutique en ligne et encaissements du prestataire), différences classées par nature et suivies, rattachée à l'absence de rapprochement | 0,5 |
| a-5 | Mesure 3 : piste d'audit du relevé jusqu'au tableau de bord (lots référencés, modifications tracées, droits limités, tableau de bord alimenté après rapprochement), rattachée à l'absence de trace | 0,5 |
| a-6 | Mesure 4 : définition unique et écrite des joueurs actifs (dictionnaire des indicateurs, propriétaire, comptes de test exclus, calcul automatisé unique), rattachée aux définitions divergentes | 0,5 |
| a-7 | Un indicateur complet de fiabilité (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

**Les enjeux de la fiabilité** (a-1). Un SI comptable et décisionnel est fiable quand l'information qu'il produit est **exhaustive** (toutes les ventes, tous les remboursements, toutes les commissions), **exacte** (montants, devises, taux), rattachée à la **bonne période**, **traçable** de l'opération d'origine jusqu'à l'état produit, et inversement (piste d'audit), **rapprochée** avec des sources indépendantes (relevés, versements, banque), et quand ses indicateurs reposent sur des **définitions communes**, écrites, avec un propriétaire et un calcul unique (F10 § 3.2 et § 3.5). Chez BRUMELOR, l'enjeu est fort : 88 % des ventes ne sont connues que par les relevés de quatre tiers, dans des formats, des devises et des conventions différents ; le passage au jeu entretenu dans la durée (abonnements, contenus réguliers) multiplie les petites opérations ; les associés et l'éditeur actionnaire reçoivent des chiffres qui changent d'un document à l'autre.

**Quatre failles** (a-2) :

| Faille | Éléments de l'annexe 3.3 | Conséquence |
|---|---|---|
| F1. Ressaisie manuelle de relevés hétérogènes | plus de 3 000 lignes ressaisies chaque mois ; montants nets (A, D) ou bruts (B, C) ; remboursements mêlés aux ventes (D) ou portés au mois suivant (B) ; devises converties au taux du jour de la ressaisie ; trois jours par mois | erreurs d'exactitude et d'exhaustivité : relevé de D saisi deux fois, remboursements de C pris pour des ventes, taux différents d'un mois à l'autre |
| F2. Aucun rapprochement en cours d'année | 420 k€ de différence découverts à la clôture entre ventes enregistrées et versements, dont 160 k€ inexpliqués après trois semaines ; 6,24 M€ de ventes de la boutique en ligne contre 6,10 M€ versés par le prestataire, sans rapprochement | erreurs détectées trop tard, ou jamais ; revenus incertains |
| F3. Aucune piste d'audit, deux vérités | tableur modifié par quatre personnes sans trace ; seuls les totaux sont saisis dans le progiciel ; tableau de bord du comité de direction tiré du tableur avant corrections | impossible de remonter d'un total à son relevé ; décisions prises sur des chiffres qui ne sont pas ceux de la comptabilité |
| F4. Des définitions divergentes des joueurs actifs | 2,4 millions (marketing, comptes de test compris, simple connexion), 1,3 million (production, une heure de jeu), 1,8 million (associés, calcul dans un tableur) ; aucune définition écrite | indicateur clé de « Cap 2032 » non comparable dans le temps ni entre documents ; perte de crédibilité auprès des associés |

**Quatre mesures de fiabilisation** :
1. **Intégrer automatiquement les relevés** (a-3 ; F1) : chaque relevé est chargé, sans ressaisie, dans un format commun (jeu, pays, type de vente : jeu, contenu additionnel, abonnement ; montant brut, commission, remboursement, devise) grâce à une table de correspondance tenue pour chaque boutique ; les montants nets sont décomposés quand la boutique fournit le détail ; un taux de change de référence unique, fixé par la direction administrative et financière, s'applique à tous ; à chaque chargement, des **totaux de contrôle** comparent le total chargé à celui du relevé et bloquent un relevé déjà chargé (doublon) ; les lignes rejetées sont tracées et corrigées à la source. Les trois jours de ressaisie deviennent un contrôle.
2. **Rapprocher chaque mois** (a-4 ; F2) : pour chaque boutique, relevé, versement reçu en banque 30 à 45 jours plus tard et montant enregistré dans le progiciel ; pour la boutique en ligne, commandes, encaissements, remboursements, refus et frais du prestataire de paiement, puis versements hebdomadaires ; chaque différence est classée par nature (décalage de période, commission, remboursement, change, refus de paiement, doublon), corrigée et suivie, avec un responsable et un délai ; la différence restant inexpliquée est présentée au directeur administratif et financier. Les 140 k€ de la boutique en ligne et les 160 k€ inexpliqués de 2028 sont la première cible.
3. **Construire une piste d'audit** (a-5 ; F3) : chaque chargement porte une référence de lot qui relie chaque montant du progiciel au relevé d'origine, et inversement ; le tableur disparaît, ou ses modifications sont tracées et réservées à des personnes nommées ; le tableau des revenus du comité de direction est alimenté à partir des données rapprochées, et non plus du tableur : un seul chiffre circule, avec sa date d'arrêté.
4. **Définir une fois pour toutes les joueurs actifs** (a-6 ; F4) : un dictionnaire des indicateurs, validé par le comité de direction, fixe la définition (par exemple : nombre de comptes distincts ayant lancé au moins un jeu dans le mois civil, chaque compte étant compté une seule fois tous jeux confondus, hors comptes de test et de développeurs, qui doivent être marqués), le propriétaire de l'indicateur (le responsable des données ou l'analyste des données), la source (événements envoyés par les jeux) et un calcul automatisé unique ; les autres mesures gardent un nom distinct (« joueurs engagés » d'au moins une heure pour la production) ; tout document qui cite le chiffre renvoie à la définition. Les comptes des joueurs sont des données personnelles : seuls des agrégats sortent du calcul (RGPD, en principe).

**Indicateur de fiabilité** (a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de revenus rapprochés | montant des revenus du mois dont le relevé, le versement et l'enregistrement dans le progiciel concordent ou dont la différence est expliquée / montant total des revenus du mois × 100 | relevés intégrés des quatre boutiques et magasins de consoles, encaissements du prestataire de paiement, relevés bancaires, progiciel de comptabilité et d'achats | mensuelle | au moins 99,9 % des revenus du mois rapprochés au plus tard dix jours après la réception des versements, dès l'automne 2029 | processus |

**Réponses tolérées**
- Autres failles appuyées sur l'annexe : abonnements mêlés aux autres ventes dans les relevés, qui empêchent de suivre l'objectif d'abonnements de « Cap 2032 » ; conversion des devises au taux du jour de la ressaisie, présentée comme une faille distincte.
- Mesures regroupées autrement (intégration et piste d'audit ensemble), si les quatre failles sont traitées.
- Autre définition des joueurs actifs, si elle est unique, écrite, exclut les comptes de test et désigne un propriétaire.
- Autre indicateur complet : délai de production des revenus du mois ; nombre de lignes rejetées au chargement ; part des documents qui citent la définition officielle des joueurs actifs.

**Erreurs fréquentes**
- *Réponse sur les règles comptables ou les écritures* au lieu de la fiabilité du SI : hors programme (F10 § 7, `JUR-T07`).
- *Mesures génériques*, non rattachées à une faille de l'annexe (`JUR-T01`).
- *Rapprochement confondu avec une comparaison à une prévision* (`JUR-T07`).
- *Outil de tableau de bord proposé comme solution*, sans définition des indicateurs ni rapprochement (`ET-05`, `JUR-D02`).
- *Indicateur incomplet* : sans source, fréquence ou cible (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Fiabilisation des SI comptables et décisionnels | contrôles applicatifs aux interfaces, totaux de contrôle, piste d'audit, dictionnaire des indicateurs | F10 § 2, § 3.2 et § 3.5 | notion de cours |
| RGPD | comptes des joueurs, agrégats seulement | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.4 – Les accès et la continuité de la production et des jeux (4 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucune qualification pénale de la fuite ; aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; aucun produit du marché ; le choix de l'hébergeur n'est pas traité.

**Annexes mobilisées** : annexe 3.4 (chronologie de la fuite, état des accès, continuité), annexe 3.6 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (310 salariés dans deux studios, une soixantaine d'indépendants ; dépôt du code et des ressources graphiques ; serveurs du jeu chez un fournisseur d'informatique en nuage ; *Thalvorn* et son abonnement ; *Ombrelune* pour 2030 ; objectif 4 de « Cap 2032 »).

**Barème indicatif (4 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des identités et des accès définie (cycle de vie des identités et des droits, moindre privilège, identification, authentification et autorisation distinguées, imputabilité, revues) et appliquée aux populations de BRUMELOR | 0,5 |
| a-2 | Cycle de vie des comptes : création à partir du contrat ou de la mission, date de fin, départs signalés automatiquement ; désactivation des 30 comptes sans mission, des comptes des salariés partis et des 3 comptes d'administration orphelins | 0,5 |
| a-3 | Moindre privilège et revues : profils écrits par rôle, accès des externes limités à leur projet et à leur besoin (52 comptes en écriture sur tout le dépôt, *Ombrelune* compris), administration restreinte, revue périodique des droits | 0,5 |
| a-4 | Authentification forte pour tous les accès, à distance d'abord ; fin des trois comptes partagés des consoles de développement ; traces de connexion conservées et surveillées au-delà de trente jours | 0,5 |
| a-5 | Plan de continuité et plan de reprise distingués ; durée maximale d'interruption admissible et perte de données maximale admissible définies ; sauvegarde distinguée du plan de continuité | 0,5 |
| a-6 | Dépôt du code : objectifs justifiés (180 personnes), sauvegarde séparée du site principal, copie hors ligne, restauration essayée, mode dégradé | 0,5 |
| a-7 | Serveurs du jeu : objectifs justifiés par l'incident du 21 novembre 2028 et les abonnés ; mises à jour préparées au retour arrière ; mode dégradé et communication ; exercices, responsabilités, ISO 22301 comme cadre | 0,5 |
| a-8 | Un indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

**La gestion des identités et des accès** (a-1) organise le cycle de vie des identités numériques et de leurs droits (arrivée, mobilité, départ) pour que chaque personne n'accède qu'à ce dont sa fonction a besoin (**moindre privilège**), pendant la seule durée de cette fonction, et que chaque action lui soit **imputable**. Elle distingue l'**identification** (déclarer qui l'on est), l'**authentification** (le prouver, au moyen d'un ou de plusieurs facteurs) et l'**autorisation** (les droits accordés), et s'appuie sur une source fiable des personnes, des rôles écrits et des revues périodiques (F12 § 3). Chez BRUMELOR, elle doit couvrir 310 salariés dans deux studios, une soixantaine d'indépendants et des salariés de prestataires, qui travaillent à distance sur le bien le plus précieux du studio : le dépôt du code et des ressources graphiques. La fuite de la version de travail d'*Ombrelune* résulte de l'accumulation de ses défaillances : compte d'un indépendant resté actif trois mois après la fin de sa mission, droit d'écriture sur tout le dépôt, simple mot de passe réutilisé, connexion de nuit non remarquée, traces trop courtes.

**Le dispositif de gestion des accès** :
- **Cycle de vie des comptes** (a-2) : aucun compte n'est créé sans un contrat de travail ou une mission enregistrée (date de début et de fin, projet, chef de projet responsable) ; chaque compte externe expire automatiquement à la fin de la mission et ne peut être prolongé que par le chef de projet ; les départs de salariés sont transmis automatiquement à partir du logiciel de paie, et non plus « quand on y pense » ; tout de suite : désactivation des 30 comptes externes sans mission, des comptes des 9 salariés partis encore actifs et des 3 comptes d'administration de salariés partis.
- **Moindre privilège et revues** (a-3) : les trois profils sont écrits et déclinés par rôle et par projet ; un traducteur, un musicien ou un testeur n'accède qu'aux ressources de son projet, en lecture ou en dépôt de ses livrables, et jamais à tout le dépôt : les 52 comptes externes en écriture sont revus un à un ; l'accès à *Ombrelune*, jeu non annoncé, est réservé à son équipe ; les 12 comptes d'administration sont ramenés au strict nécessaire, nominatifs et utilisés pour la seule administration ; chaque chef de projet revoit les droits de son équipe chaque trimestre, et une revue complète est présentée chaque année à la présidente.
- **Authentification forte, fin des comptes partagés, traces** (a-4) : authentification à au moins deux facteurs de nature différente pour tous les comptes, en commençant par les accès à distance et les comptes externes ; les trois comptes partagés des portails des fabricants de consoles sont remplacés par des comptes nominatifs, ou, si le fabricant ne le permet pas, par un coffre de mots de passe qui trace chaque usage, et les mots de passe notés dans le wiki sont changés ; les journaux de connexion sont conservés plus longtemps que trente jours et surveillés (connexion de nuit, téléchargement massif, compte d'une personne sans mission). Les identités et les accès des salariés et des indépendants sont des données personnelles, conservées pour une durée limitée (RGPD, en principe). ISO/IEC 27001:2022 (annexe 3.6) fournit les mesures de référence (contrôle des accès, gestion des identités), sans démarche de certification ; la nomination d'un responsable de la sécurité et une politique de sécurité écrite donneraient un pilote à ce dispositif.

**Continuité et reprise** (a-5). Le **plan de continuité d'activité** organise le maintien des activités critiques pendant la crise, au besoin en **mode dégradé** ; le **plan de reprise d'activité** organise le rétablissement du SI et le **retour à la normale** après l'incident (F12 § 4). Leurs objectifs reposent sur la **durée maximale d'interruption admissible** (en anglais RTO) et la **perte de données maximale admissible** (RPO), mesurée par l'âge des dernières données récupérables. Une sauvegarde n'est pas un plan de continuité : celle du dépôt existe, mais elle est placée dans le même centre de données que les serveurs, n'a jamais été restaurée, et aucun objectif ni aucune organisation de crise n'ont été fixés. ISO 22301:2019 (annexe 3.6) en donne le cadre : analyse des impacts, stratégies, plans, exercices et amélioration.

| | Dépôt du code et des ressources graphiques (a-6) | Serveurs du jeu multijoueur (a-7) |
|---|---|---|
| Enjeu | 180 personnes à l'arrêt ; *Ombrelune* attendu en 2030 ; restauration estimée à « plusieurs jours » | abonnés qui paient chaque mois l'accès au jeu en ligne ; 14 heures d'indisponibilité et environ 2 500 demandes d'assistance le 21 novembre 2028 |
| Durée maximale d'interruption admissible | de l'ordre d'une journée ouvrée pour reprendre le travail sur *Ombrelune*, au lieu de plusieurs jours | de l'ordre de deux heures, y compris pendant une mise à jour, au lieu de 14 heures |
| Perte de données maximale admissible | de l'ordre d'une heure de modifications, au lieu d'une nuit | quelques minutes de résultats des parties classées, au lieu de neuf heures |
| Sauvegardes et prévention | sauvegarde séparée du centre de données principal (autre site ou autre fournisseur), complétée par une copie hors ligne, que l'on ne peut pas modifier depuis le dépôt ; sauvegardes plus fréquentes que la seule nuit | copie de la base des parties classées juste avant chaque mise à jour, enregistrement continu des résultats ; retour arrière préparé et essayé avant la mise à jour ; mises à jour aux heures creuses, annoncées aux joueurs |
| Mode dégradé et reprise | travail sur les copies locales des développeurs, priorité aux équipes d'*Ombrelune* ; restauration selon une procédure écrite | parties non classées maintenues si possible, message aux joueurs et consignes à l'assistance ; retour à la version précédente ou restauration selon une procédure écrite |
| Exercices et responsables | restauration complète essayée chaque trimestre, durée mesurée ; responsable : M. MERSANDIER | retour arrière essayé avant chaque mise à jour de contenu ; retour d'expérience après chaque incident ; responsable : l'équipe des outils et de l'infrastructure de production, avec l'assistance aux joueurs |

Un plan jamais exercé ne protège pas : les deux plans sont écrits, approuvés par la présidente, exercés et revus après chaque incident (a-7).

**Indicateur** (a-8) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des comptes du dépôt du code sans contrat ni mission en cours | nombre de comptes actifs du dépôt dont le titulaire n'a ni contrat ni mission en cours / nombre de comptes actifs du dépôt × 100 | liste des comptes du dépôt, registre des missions des indépendants et des prestataires, sorties du logiciel de paie | mensuelle | 0 % à la fin du premier semestre 2029, contre au moins 33 comptes concernés en janvier 2029 (30 comptes externes sans mission et 3 comptes d'administration de salariés partis) | processus |

**Réponses tolérées**
- Autres valeurs de durée maximale d'interruption et de perte de données admissibles, si elles sont justifiées par les enjeux de l'annexe 3.4.
- Revue des droits semestrielle ou à chaque fin de projet, si elle couvre les comptes externes.
- Autre indicateur complet : part des comptes protégés par une authentification forte (cible 100 %) ; délai moyen de désactivation d'un compte après la fin d'une mission ou un départ ; durée de la dernière restauration complète du dépôt comparée à l'objectif.
- Mention d'une détection des comportements inhabituels (téléchargements massifs, connexions de nuit), si elle reste au niveau des principes.

**Erreurs fréquentes**
- *Plan de continuité et plan de reprise confondus* ; durée maximale d'interruption et perte de données admissibles inversées ou omises (`ET-02`, `ET-03`, `JUR-S02`).
- *Plan de continuité réduit à la sauvegarde*, ou sauvegarde laissée chez le même fournisseur, sans restauration essayée (F12 § 4).
- *Identification, authentification et autorisation confondues* ; comptes partagés conservés avec un mot de passe changé (`ET-28`, `JUR-S05`).
- *Réponse technique* (paramétrage d'équipements, essais d'attaque) ou *qualification pénale* de la fuite : hors programme (`JUR-T12`, `JUR-T07`).
- *Indépendants et prestataires oubliés*, alors que la fuite vient d'un compte externe (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des identités et des accès | cycle de vie, rôles, moindre privilège, revues, authentification à plusieurs facteurs | F12 § 3 ; F10 § 3.1 | notion de cours |
| Plans de continuité et de reprise | mode dégradé, retour à la normale, durée maximale d'interruption et perte de données admissibles, exercices | F12 § 4 | notion de cours |
| ISO/IEC 27001:2022 | mesures de contrôle des accès et de gestion des identités | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | identités et accès des salariés et des indépendants | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.5 – La mesure de l'empreinte environnementale du système d'information (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'émissions ; aucun facteur d'émission ; aucun chiffre d'étude nationale ; aucun assujettissement à un cadre de durabilité ; analyse du cycle de vie en principe ; coût et hébergement des serveurs non traités.

**Annexes mobilisées** : annexe 3.5 (premier bilan, données disponibles, outils envisagés, demande de la présidente), annexe 3.6 (GHG Protocol, méthode Bilan Carbone, RGESN) et annexe 1.1 (310 salariés, dont 240 à Velmondière et 70 au second studio ; 1,8 million de joueurs actifs ; ferme de calcul ; serveurs du jeu chez un fournisseur d'informatique en nuage ; objectif 4 de « Cap 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Outils et indicateurs présentés : périmètres (scopes 1, 2 et 3), analyse du cycle de vie en principe (fabrication, usage, fin de vie ; plusieurs critères), calculateurs, référentiels (GHG Protocol, méthode Bilan Carbone, RGESN) ; indicateurs physiques et d'empreinte | 0,5 |
| a-2 | Trois limites du premier bilan appuyées sur l'annexe : périmètre limité aux bureaux de Velmondière ; usage seul, bâtiment et SI mêlés, sans fabrication ni fin de vie ; ratio par salarié erroné (240 et non 310) et conclusion non fondée | 0,5 |
| a-3 | Démarche pour les postes de création et la ferme de calcul : données à collecter, cycle de vie, scope | 0,5 |
| a-4 | Démarche pour les serveurs du jeu, les téléchargements et l'usage chez les joueurs : données, scope 3, usage des joueurs estimé à part | 0,5 |
| a-5 | Apport et limite de chacun des outils envisagés (calculateur du fournisseur, analyse du cycle de vie d'un poste, RGESN, méthode Bilan Carbone ou GHG Protocol) | 0,5 |
| a-6 | Premier indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |
| a-7 | Second indicateur complet, sur un autre levier | 0,5 |

**Réponse attendue**

**Outils et indicateurs** (a-1). Mesurer l'impact environnemental d'un SI suppose de fixer un **périmètre** : selon le GHG Protocol ou la méthode Bilan Carbone (annexe 3.6), les émissions directes (scope 1), celles de l'énergie achetée (scope 2) et les autres émissions indirectes (scope 3 : fabrication des équipements achetés, services achetés, dont l'informatique en nuage, utilisation des produits vendus) ; pour le numérique, le scope 3 est souvent majoritaire (F14 § 4). L'**analyse du cycle de vie**, en principe, mesure les impacts d'un équipement ou d'un service à chaque étape (fabrication, transport, usage, fin de vie) et selon plusieurs critères (climat, ressources, eau, déchets) ; pour les terminaux, la fabrication pèse souvent davantage que l'usage (F14 § 1). Les **calculateurs** (d'un fournisseur d'énergie, d'un fournisseur d'informatique en nuage) appliquent des facteurs d'émission à des données d'activité, avec leur propre méthode et leur propre périmètre. Les **référentiels** d'écoconception, comme le RGESN, ne mesurent pas : ils donnent des critères pour réduire l'empreinte des services. Les indicateurs combinent des grandeurs physiques (kWh, téraoctets, nombre et durée d'usage des équipements) et des empreintes (tonnes équivalent CO2), suivies dans le temps par rapport à une mesure de référence.

**Trois limites du premier bilan** (a-2) :
1. **Un périmètre réduit aux bureaux de Velmondière** : le second studio (70 salariés) est absent ; surtout, l'essentiel du SI se trouve hors des factures des bureaux : serveurs du jeu et stockage chez le fournisseur d'informatique en nuage, dans trois régions du monde ; téléchargements (environ 15 000 To) ; usage des jeux chez 1,8 million de joueurs actifs par mois.
2. **L'usage seul, et un usage mêlé** : seules l'électricité et le chauffage sont comptés, sans la fabrication ni la fin de vie des 300 ordinateurs puissants et de leurs 600 écrans, renouvelés tous les trois ans, des 40 consoles de développement et des 120 serveurs de la ferme de calcul ; les 100 ordinateurs retirés en 2028 n'ont aucun devenir connu ; la ferme de calcul, sur le compteur des bureaux, n'est pas isolée, et le chauffage du bâtiment est mêlé au SI.
3. **Un ratio erroné et une conclusion non fondée** : les 100 tonnes concernent les seuls bureaux de Velmondière (240 salariés), mais sont divisées par les 310 salariés ; un calculateur gratuit d'un fournisseur d'énergie, sans méthode connue, un seul critère (le climat) et aucune référence ni trajectoire : rien ne permet de dire que le studio est « sobre ».

**Démarche de mesure** (a-3 et a-4) : objectif et pilotage d'abord (mesure de référence de 2028, refaite chaque année selon la même méthode, pilotée par la direction des opérations avec M. MERSANDIER et Mme ROUSSEMIN, présentée au comité de direction), puis, pour chaque poste :

| Poste | Données à collecter | Outil et périmètre |
|---|---|---|
| Postes de création (a-3) | inventaire des deux studios : nombre d'ordinateurs, d'écrans et de consoles de développement, date d'achat, durée d'usage, devenir des équipements retirés (réemploi, revente, recyclage) ; consommation estimée à partir des heures d'usage | fabrication et fin de vie : scope 3 (biens achetés), évaluées à partir d'une analyse du cycle de vie d'un poste type ; électricité : scope 2 |
| Ferme de calcul (a-3) | nombre de serveurs, date d'achat et durée d'usage ; consommation électrique isolée par un sous-comptage de la salle ; taux d'utilisation, notamment la nuit | électricité : scope 2 ; fabrication des serveurs : scope 3 |
| Serveurs du jeu et stockage (a-4) | données de consommation et d'émissions demandées au fournisseur pour chacune des trois régions, avec sa méthode ; volumes stockés | services achetés : scope 3 ; calculateur du fournisseur, à condition d'en connaître la méthode |
| Téléchargements et usage chez les joueurs (a-4) | volumes téléchargés (environ 15 000 To), taille de chaque mise à jour ; temps de jeu (environ 20 heures par mois et par joueur actif), répartition entre ordinateurs et consoles | utilisation des produits vendus : scope 3, **estimée à part** à partir d'hypothèses écrites, sans être ajoutée à l'empreinte directe du studio : BRUMELOR ne maîtrise pas les équipements des joueurs, mais ses choix (taille des mises à jour, puissance exigée par les jeux) en modifient l'empreinte |

Les hypothèses, les sources et les incertitudes sont écrites, pour que la mesure soit refaite à l'identique chaque année.

**Les outils envisagés** (a-5) :

| Outil | Apport | Limite |
|---|---|---|
| Calculateur du fournisseur d'informatique en nuage | données réelles des services consommés par BRUMELOR, région par région, sans effort de collecte | limité aux services de ce fournisseur ; méthode propre, à demander, souvent centrée sur l'électricité ; peu comparable avec d'autres sources |
| Analyse du cycle de vie d'un poste de création | multicritère, sur tout le cycle de vie : mesure le poids de la fabrication d'un ordinateur puissant et de ses écrans, et l'effet d'un allongement de la durée d'usage | coûteuse ; un seul modèle de poste, dont les résultats sont étendus au parc par hypothèse |
| RGESN | critères pour concevoir des mises à jour plus légères (téléchargement des seules parties modifiées) et des jeux compatibles avec des équipements plus anciens | ne mesure rien : il oriente les actions dont les indicateurs suivront l'effet |
| Méthode Bilan Carbone ou GHG Protocol | cadre d'ensemble par scopes, qui rassemble les quatre postes et permet une mesure de référence suivie dans le temps | dépend de facteurs d'émission moyens et des données des fournisseurs ; incertitudes à écrire ; climat seul, sans les ressources ni les déchets |

**Deux indicateurs** (a-6 et a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Empreinte carbone annuelle du système d'information, par poste (a-6) | somme, en tonnes équivalent CO2, des émissions de fabrication des équipements achetés dans l'année (postes de création, écrans, consoles, serveurs de la ferme), de l'électricité consommée par les postes et la ferme de calcul et des services en nuage achetés, chaque donnée d'activité étant multipliée par son facteur d'émission ; usage chez les joueurs présenté à part | inventaire du parc des deux studios et factures d'achat, sous-comptage de la ferme de calcul, données du fournisseur d'informatique en nuage, facteurs d'émission de la méthode retenue | annuelle | mesure de référence 2028 présentée au comité de direction à la fin de 2029, puis trajectoire fixée par le comité, par exemple au moins 20 % de moins en 2032 pour l'objectif 4 de « Cap 2032 » | environnement |
| Volume moyen téléchargé par joueur pour une mise à jour de contenu (a-7) | somme des volumes téléchargés pour une mise à jour de contenu / nombre de joueurs qui l'ont téléchargée | statistiques de téléchargement des boutiques, des magasins de consoles et des serveurs de BRUMELOR | à chaque mise à jour de contenu, consolidée chaque année | réduit de moitié d'ici 2030 grâce au téléchargement des seules parties modifiées, avant le rythme d'une mise à jour toutes les six semaines | environnement |

**Réponses tolérées**
- Autres indicateurs complets et appliqués au cas : durée d'usage moyenne des postes de création retirés (cible : cinq ans au lieu de trois) ; part des équipements retirés réemployés ou reconditionnés ; consommation électrique annuelle de la ferme de calcul ; empreinte par heure de jeu, si la méthode est expliquée.
- Usage chez les joueurs exclu du périmètre, si l'exclusion est justifiée et signalée au comité de direction.
- Analyse du cycle de vie présentée comme un outil à réserver aux équipements les plus lourds, si son coût et sa portée sont expliqués.
- Cible de baisse différente, si elle est datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Empreinte du SI limitée à l'électricité*, oubli de la fabrication, de la fin de vie et des services en nuage (`ET-38`).
- *Indicateurs génériques ou incomplets*, sans source, fréquence ou cible (`ET-18`, `JUR-A02`).
- *Calcul d'émissions tenté* ou facteur d'émission inventé ; *chiffre d'étude nationale cité de mémoire* (F14 § 8).
- *Calculateur du fournisseur présenté comme une mesure complète* de l'empreinte (F14 § 5).
- *Assujettissement à un cadre de reporting de durabilité recherché*, ou coût et hébergement des serveurs traités : hors du dossier (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| GHG Protocol | scopes 1, 2 et 3, dont services achetés et utilisation des produits vendus | `ghg_protocol` ; F14 § 4 | en vigueur |
| Méthode Bilan Carbone | comptabilité des émissions, facteurs d'émission | `methode_bilan_carbone` ; F14 § 4 | en vigueur |
| RGESN, version 2024 | critères d'écoconception des services numériques | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
| Empreinte du numérique et cycle de vie | fabrication, usage, fin de vie ; durée d'usage des équipements ; informatique en nuage | F14 § 1, § 4 et § 5 | notion de cours |
