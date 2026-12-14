# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 97

**DOSSIER 1 – ALIGNER ET GOUVERNER LE SYSTÈME D'INFORMATION DE LA BANQUE (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 33, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2028. ESCAVELLE est une banque coopérative régionale, société anonyme coopérative à capital variable agréée comme établissement de crédit, fondée en 1924 à Brécival, une ville moyenne de l'ouest de la France. Ses 140 000 sociétaires, des clients qui détiennent une part de son capital, élisent son conseil d'administration. Elle sert 320 000 clients, particuliers, professionnels, agriculteurs et associations, dans 58 agences réparties sur quatre départements, par un centre de relation client à distance et par sa banque en ligne. En 2027, elle a réalisé un produit net bancaire de 190 M€ et employé 820 salariés. Depuis 2015, son système d'information bancaire est fourni par NOVELLAN, groupement d'intérêt économique qu'elle a créé avec quatre autres banques coopératives régionales. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Proches et engagés 2032 », adopté par le conseil d'administration en mars 2028, fixe quatre objectifs. Le premier est de rester la banque de proximité de son territoire, avec des conseillers disponibles et des parcours numériques complets. Le deuxième est d'accompagner les clients dans leurs nouveaux usages (paiements, épargne, cryptoactifs) en les protégeant. Le troisième est de reprendre la maîtrise de son système d'information face au groupement et de renforcer sa résilience opérationnelle. Le quatrième est de disposer d'un système d'information sobre et responsable, fidèle aux valeurs coopératives. NOVELLAN fournit, depuis ses deux centres de données, le socle bancaire (comptes, paiements, crédits), la banque en ligne et l'application mobile, et le poste de travail des conseillers. ESCAVELLE exploite elle-même un outil d'instruction des crédits immobiliers développé en interne en 2012, une gestion électronique des documents, la téléphonie et l'outil de suivi des demandes du centre de relation client, loués en ligne, un intranet et de nombreux tableurs.

Vous êtes directeur (directrice) du numérique et des opérations bancaires depuis mars 2028, membre du comité de direction et rattaché(e) au directeur général, M. Édouard VAULDRAC ; la présidente du conseil d'administration est Mme Odile QUIBERAND et la directrice des systèmes d'information est Mme Nadège ORSEMBAUT. Le directeur général vous confie trois travaux : aligner et gouverner le système d'information de la banque (dossier 1) ; organiser et analyser les données des clients et piloter la performance du système d'information (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ESCAVELLE et chiffres clés

ESCAVELLE est une banque coopérative régionale indépendante, société anonyme coopérative à capital variable agréée comme établissement de crédit, fondée en 1924 à Brécival, ville moyenne de l'ouest de la France, où se trouve son siège. Ses 140 000 sociétaires, des clients qui détiennent une part de son capital, élisent son conseil d'administration, présidé par Mme Odile QUIBERAND. La banque est dirigée par M. Édouard VAULDRAC, directeur général ; le directeur (la directrice) du numérique et des opérations bancaires, en fonction depuis mars 2028, est membre du comité de direction et rattaché(e) au directeur général. En 2015, ESCAVELLE a créé avec quatre autres banques coopératives régionales NOVELLAN, groupement d'intérêt économique informatique qui fournit leur système d'information bancaire aux cinq banques membres et le leur facture. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**ESCAVELLE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Clients | 320 000, dont environ 290 000 particuliers et 30 000 professionnels, agriculteurs et associations |
| Sociétaires | 140 000 |
| Réseau d'agences | 58 agences réparties sur quatre départements ; fréquentation en baisse d'environ 30 % depuis 2022 |
| Centre de relation client à distance | 60 conseillers |
| Banque en ligne | 65 % des clients particuliers actifs utilisent l'application mobile au moins une fois par mois ; 80 % des opérations courantes (consultations, virements) sont faites en ligne |
| Produit net bancaire | 190 M€ |
| Salariés au 31 décembre 2027 | 820, dont environ 520 en agences, 60 au centre de relation client et 240 au siège |
| Direction des systèmes d'information (DSI) | 45 personnes, au siège, dirigées par Mme Nadège ORSEMBAUT |
| Dépenses du système d'information | environ 38 M€, dont 24 M€ facturés par NOVELLAN |

**Le système d'information en quelques lignes**

- **Fourni par NOVELLAN**, depuis ses deux centres de données, aux cinq banques membres : le socle bancaire (tenue des comptes, paiements, crédits), la banque en ligne et l'application mobile, le poste de travail des conseillers.
- **Exploité par ESCAVELLE** : un outil d'instruction des crédits immobiliers développé en interne en 2012 ; une gestion électronique des documents ; la téléphonie et l'outil de suivi des demandes du centre de relation client, loués en ligne (SaaS) ; un intranet ; de nombreux tableurs ; une petite salle informatique au siège.

**Le plan « Proches et engagés 2032 » (mars 2028)**

1. Rester la banque de proximité de son territoire, avec des conseillers disponibles et des parcours numériques complets.
2. Accompagner les clients dans leurs nouveaux usages (paiements, épargne, cryptoactifs) en les protégeant.
3. Reprendre la maîtrise de son système d'information face au groupement et renforcer sa résilience opérationnelle.
4. Disposer d'un système d'information sobre et responsable, fidèle aux valeurs coopératives.

### ANNEXE 1.2 – Une stratégie de proximité, une technologie choisie à cinq (extraits du plan « Proches et engagés 2032 », note de M. Édouard VAULDRAC, directeur général, et témoignages, octobre 2028)

**A. Extraits du plan « Proches et engagés 2032 » (mars 2028)**

« Nos sociétaires nous choisissent pour la relation avec un conseiller qui les connaît. D'ici 2032, chaque client pourra prendre rendez-vous avec **son** conseiller, en agence, par téléphone ou en vidéo, depuis l'application ; en agence, le conseiller verra d'un seul coup d'œil toute la relation du client avec la banque ; les parcours numériques seront complets, du premier contact à la souscription. Notre système d'information doit servir cette proximité : nous voulons en reprendre la maîtrise, sans renoncer à ce que la mutualisation nous apporte. »

**B. Note du directeur général**

- **Qui décide de la technologie** : la feuille de route de NOVELLAN est arrêtée chaque année par son conseil, où chacune des cinq banques membres dispose d'une voix ; les décisions sont prises à la majorité. ESCAVELLE y a donc **une voix sur cinq**. Elle n'a pas de stratégie du système d'information écrite qui lui soit propre : ses demandes sont portées une à une par la DSI, au fil des réunions.
- **Un système d'information identique pour les cinq banques** : l'application mobile et le poste de travail des conseillers sont les mêmes pour les cinq banques ; seuls le logo et les couleurs changent.
- **Les fonctions de la proximité repoussées** : sur les **12 évolutions** demandées par ESCAVELLE pour 2027 et 2028, **3 ont été** inscrites à la feuille de route de NOVELLAN. La prise de rendez-vous en ligne avec son conseiller, demandée en 2025, a été repoussée en 2026, en 2027 et en 2028, faute de majorité ; la vision complète du client en agence a été jugée « non prioritaire » par les autres banques, qui réduisent leur réseau d'agences.
- **Une option adoptée sans lien avec notre stratégie** : en 2024, NOVELLAN a mis en service une option « agence en ligne », choisie par trois autres banques : un client qui écrit ou appelle depuis l'application est orienté vers le premier conseiller disponible, en agence ou au centre de relation client, et non vers son conseiller. ESCAVELLE l'a activée « puisqu'elle était développée », sans en débattre au comité de direction.
- **Une DSI absorbée par l'exploitation** : environ 80 % du temps des 45 personnes de la DSI va à l'exploitation et à la maintenance des outils propres de la banque (outil d'instruction des crédits, gestion électronique des documents, tableurs, intranet) et au contrôle des factures de NOVELLAN. Personne n'est chargé de traduire la stratégie de la banque en demandes au groupement.
- **Ma demande** : « Je veux que le système d'information serve notre stratégie, et non l'inverse. »

**C. Témoignages**

- **Mme Odile QUIBERAND, présidente du conseil d'administration** : « Si notre application est celle des quatre autres banques, qu'est-ce qui nous distingue aux yeux d'un sociétaire ? »
- **M. Patrice GORNEVAL, directeur d'agence** : « Nous nous adaptons aux écrans. Quand NOVELLAN change le poste, nous changeons notre façon de recevoir les clients. »
- **Mme Nadège ORSEMBAUT, directrice des systèmes d'information** : « Au conseil de NOVELLAN, je défends des demandes une par une, sans pouvoir dire ce que la banque veut dans cinq ans. »
- **Le directeur de NOVELLAN** : « Nous construisons ce que la majorité décide. Une banque qui veut se distinguer doit le faire au-dessus du socle commun, pas en le transformant pour elle seule. »

### ANNEXE 1.3 – La gouvernance du système d'information au crible (note de Mme Laurence PELTAVIN, auditrice interne, et grille d'évaluation, septembre 2028)

**A. La grille d'évaluation retenue**

La grille s'inspire des niveaux de maturité du CMMI et des niveaux de capacité de COBIT 2019 (annexe 1.8). Chaque domaine est situé au niveau dont il remplit toutes les conditions.

| Niveau | Description |
|---|---|
| 1 – Initial | l'activité est menée au cas par cas ; son résultat dépend des personnes |
| 2 – Géré | l'activité est planifiée et suivie, dossier par dossier, sans règle commune à toute la banque ou sans que la règle soit toujours appliquée |
| 3 – Défini | un processus écrit, commun à toute la banque, est appliqué de façon systématique, avec des rôles attribués |
| 4 – Quantitativement géré | le processus est mesuré par des indicateurs assortis d'objectifs chiffrés et piloté selon ses résultats |
| 5 – Optimisé | le processus est amélioré en continu à partir des mesures et des retours d'expérience |

**B. Constats sur quatre domaines**

- **Arbitrage et priorisation des demandes** : la DSI reçoit environ **300 demandes** par an des directions et des agences, par courriel ou par téléphone. Elle les classe au fil de l'eau, selon l'urgence qu'elle perçoit ; aucun critère n'est écrit ; le comité de direction n'en examine aucune.
- **Pilotage de NOVELLAN** : chaque mois, la DSI et la direction financière contrôlent ligne à ligne les factures de NOVELLAN. ESCAVELLE ne fixe aucun objectif de service qui lui soit propre ; elle reçoit les niveaux de service communs aux cinq banques, que personne n'analyse (annexe 1.5).
- **Gestion des risques numériques** : un registre de **40 risques** a été établi en 2023, lors d'une mission de conseil ; il n'a jamais été revu et aucun risque n'a de propriétaire désigné.
- **Conduite des projets** : une méthode écrite de conduite des projets a été adoptée en 2025 (phases, jalons, comité de pilotage, plan qualité) ; elle a été appliquée sur **deux projets sur cinq** en 2027 et 2028.

**C. Le souhait du conseil d'administration**

Le conseil d'administration souhaite que les quatre domaines atteignent le niveau 3 « défini » en 2030. Aucune démarche de certification n'est envisagée.

### ANNEXE 1.4 – Le poste de travail des conseillers (schéma simplifié des applications et note de Mme Nadège ORSEMBAUT, directrice des systèmes d'information, octobre 2028)

**A. Les onze applications ouvertes par un conseiller d'agence pour un rendez-vous**

| Application | Fournie ou exploitée par | Usage pendant le rendez-vous | Lien avec les autres applications |
|---|---|---|---|
| Poste de travail NOVELLAN | NOVELLAN | consulter les comptes, souscrire un produit | carnet de contacts propre |
| Outil de signature électronique | NOVELLAN | faire signer un contrat | lancé depuis le poste |
| Outil d'instruction des crédits immobiliers (2012) | ESCAVELLE | monter une demande de crédit | identité et revenus ressaisis depuis le poste NOVELLAN |
| Gestion électronique des documents | ESCAVELLE | retrouver une pièce du client | recherche par le nom, à la main |
| Intranet (fiches de procédures et de produits) | ESCAVELLE | vérifier une procédure | aucun |
| Messagerie et agenda | ESCAVELLE | rendez-vous, échanges avec le client | contacts propres à chaque conseiller |
| Tableur d'agence des rendez-vous | chaque agence | planning des conseillers de l'agence | ressaisie des rendez-vous de l'agenda |
| Tableur d'agence des relances commerciales | chaque agence | clients à rappeler | fichier de contacts propre à l'agence |
| Simulateur d'épargne (tableur du siège) | ESCAVELLE | simuler un placement | saisie à la main de la situation du client |
| Site du partenaire d'assurance habitation | partenaire | établir un devis | ressaisie de l'identité du client |
| Site du partenaire d'assurance prévoyance | partenaire | établir un devis | ressaisie de l'identité du client |

**B. Note de la directrice des systèmes d'information**

- **Les constats** : environ 400 conseillers travaillent en agence. Un rendez-vous de conseil dure en moyenne 60 minutes, dont environ **20 minutes** de recherches, de manipulations et de ressaisies. Un même client peut être saisi jusqu'à **quatre fois** au cours d'un rendez-vous. Il existe **trois fichiers de contacts** (carnet du poste NOVELLAN, contacts de la messagerie, tableurs des agences), qui ne concordent pas. Aucune application ne donne au conseiller une vue d'ensemble du client.
- **La proposition de NOVELLAN** : un poste unifié, commun aux cinq banques, disponible en 2030, qui regroupe les applications de NOVELLAN et intègre un **assistant d'IA générative** : il prépare chaque rendez-vous (synthèse de la relation, opérations récentes, produits à proposer) et résume les échanges en un compte rendu que le conseiller relit. Le modèle d'IA, fourni par un éditeur spécialisé, serait exploité dans les centres de données de NOVELLAN. Les outils propres d'ESCAVELLE resteraient en dehors du poste unifié.
- **La proposition de la DSI** : une **couche d'interfaces de programmation (API)** entre les outils propres de la banque et le socle de NOVELLAN, pour que l'outil d'instruction des crédits, la gestion électronique des documents et la future prise de rendez-vous lisent les données du client dans le socle au lieu de les ressaisir. NOVELLAN publie déjà des API pour l'application mobile, mais ne les ouvre pas aux outils des banques.
- **Les réserves des conseillers** (réunion du 9 octobre 2028) : « La machine connaîtra mieux mes clients que moi ? » ; « Si le résumé se trompe, qui en répond devant le client ? » ; Mme Inès DALMORET, conseillère : « Je veux du temps pour mes clients, pas un écran de plus. »

Aucun schéma réseau ni aucun détail technique des échanges ne sont fournis ni attendus.

### ANNEXE 1.5 – Les niveaux de service de NOVELLAN (tableau publié par NOVELLAN et compte rendu du comité de suivi du 12 septembre 2028)

**A. Les niveaux de service communs aux cinq banques**

Les valeurs sont mesurées par NOVELLAN pour l'ensemble des cinq banques ; 2028 correspond aux mois de janvier à septembre.

| Indicateur | Cible | 2026 | 2027 | 2028 |
|---|---|---|---|---|
| Disponibilité de la banque en ligne | 99,8 % | 99,7 % | 99,5 % | 99,6 % |
| Délai moyen de résolution des incidents bloquants | 4 h | 6 h | 8 h | 10 h |
| Part des évolutions livrées à la date promise | 80 % | 70 % | 60 % | 50 % |
| Part des conseillers satisfaits du poste de travail (enquête annuelle) | 75 % | 60 % | 55 % | 50 % |

**B. Extraits du compte rendu du comité de suivi du 12 septembre 2028**

- **Le comité** : il réunit les directeurs des systèmes d'information des cinq banques et la direction de NOVELLAN. Mensuel jusqu'en 2025, il se réunit depuis 2026 « quand il y a un problème » : quatre fois en 2026, trois fois en 2027, une fois en 2028. Aucune direction métier des banques n'y participe.
- **Les indicateurs** : aucun indicateur n'est mesuré pour ESCAVELLE seule (temps de réponse du poste dans ses agences, délai de traitement de ses demandes, satisfaction de ses propres conseillers). La DSI d'ESCAVELLE reçoit le tableau, sans l'analyser.
- **L'audit** : la convention de services entre NOVELLAN et ses membres prévoit un droit d'audit de chaque banque sur les services qu'elle reçoit ; il n'a jamais été exercé.
- **La sortie** : aucune banque n'a étudié les conditions d'une sortie du groupement ni la reprise de ses données.
- **Une remarque de la directrice des systèmes d'information d'ESCAVELLE** : « Nous sommes à la fois clients et propriétaires de NOVELLAN : il est difficile de reprocher au groupement ce que nous avons voté à son conseil. »

Aucune analyse juridique de la convention ni du groupement n'est attendue, et aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.6 – « Devenir client en ligne » à mi-parcours (extraits du plan qualité, tableau de suivi et note de M. Yannick BRÉMOREL, chef de projet, novembre 2028)

**A. Le projet**

Le parcours « Devenir client en ligne » permettra à un particulier de devenir client d'ESCAVELLE sans se déplacer : il repose sur le module d'entrée en relation de NOVELLAN, paramétré pour la banque, sur une signature électronique, sur un premier versement depuis un compte que le client détient déjà dans une autre banque et sur le contrôle des pièces justificatives par le back-office d'ESCAVELLE ; le nouveau client est rattaché à un conseiller de l'agence la plus proche de chez lui. Aucune vérification d'identité par l'image du visage n'est prévue. Le projet a été lancé en avril 2028 ; la mise en service est prévue en mars 2029.

**B. Extraits du plan qualité du projet (avril 2028)**

- **Les exigences** : 120 exigences, dont 20 exigences d'accessibilité et de facilité d'usage (parcours utilisable par les personnes malvoyantes, ouverture complète en moins de 15 minutes), chacune associée à un critère de vérification.
- **Les revues** : une revue de qualité à chaque jalon (cadrage en mai 2028, spécifications en juillet, conception en septembre, première livraison en octobre, puis recette et décision de mise en service début 2029).
- **Les indicateurs de qualité** : nombre d'anomalies ouvertes par gravité (bloquante, majeure, mineure) ; part des exigences vérifiées ; part des conseillers testeurs satisfaits du parcours.
- **L'organisation** : un comité qualité mensuel (chef de projet, représentant de NOVELLAN, back-office, conseillers testeurs, responsable qualité de la banque) ; responsable qualité côté banque : « à désigner ».

**C. Tableau de suivi au 15 novembre 2028**

| Élément du plan qualité | Prévu | Constaté |
|---|---|---|
| Revues de qualité aux quatre jalons passés | 4 | 2 (cadrage et spécifications ; aucune revue de la conception ni de la première livraison) |
| Comités qualité mensuels de mai à octobre 2028 | 6 | 1 |
| Anomalies bloquantes ouvertes | aucune à la mise en service | 5 fin août, 10 fin septembre, 15 fin octobre |
| Part des exigences vérifiées | 100 % avant la mise en service | 30 %, dont aucune des 20 exigences d'accessibilité et de facilité d'usage |
| Part des 12 conseillers testeurs satisfaits du parcours | au moins 80 % | non mesurée |
| Suivi des indicateurs de qualité | par le comité qualité | par NOVELLAN seul, dans son outil |

**D. Note du chef de projet**

- « NOVELLAN suit ses propres indicateurs et nous les transmet quand nous les demandons. »
- « Les exigences d'accessibilité ne figurent pas dans les livrables de NOVELLAN : le module est commun aux cinq banques et les autres ne les ont pas demandées. »
- « Personne n'a été désigné responsable de la qualité côté banque ; je fais ce que je peux entre deux comités de pilotage. »
- « Souvenons-nous de la mise en service de la nouvelle application mobile en 2026 : la recette avait été faite par NOVELLAN seul ; des virements sont restés bloqués pendant deux jours et des écrans étaient illisibles pour des clients malvoyants. »

### ANNEXE 1.7 – Les connaissances des conseillers (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et témoignages, octobre 2028)

**A. Note de la directrice du marché des particuliers**

- **Les fiches de l'intranet** : environ **3 000 fiches** de procédures et de produits, rédigées par les services du siège, chacun à sa façon. Sur un échantillon de 300 fiches contrôlées en septembre 2028, 90 étaient périmées (produit retiré, procédure modifiée), soit environ 30 %. Aucune personne n'est chargée de les tenir à jour ; le moteur de recherche ne lit que les titres.
- **Le renouvellement** : environ 15 % des 400 conseillers d'agence sont renouvelés chaque année (départs, mobilités, recrutements), soit une soixantaine de nouveaux conseillers par an.
- **Les experts** : six experts du siège (successions, clientèle agricole, associations) sont appelés au téléphone par les conseillers, plusieurs fois par jour ; quatre d'entre eux partiront à la retraite d'ici la fin de 2030. Leurs réponses ne sont consignées nulle part.
- **Des réponses qui varient** : lors d'une visite mystère, la même question sur l'épargne d'un enfant mineur a été posée dans dix agences ; elle a reçu quatre réponses différentes.

**B. Témoignages**

- **Mme Inès DALMORET, conseillère recrutée en 2027** : « Quand je ne trouve pas, je demande au voisin. Mais le voisin n'est pas toujours là, et il n'a pas toujours raison. »
- **Un expert de la clientèle agricole** : « On m'appelle pour les mêmes questions toutes les semaines. Je n'ai jamais eu le temps de les écrire. »
- **M. Patrice GORNEVAL, directeur d'agence** : « Un conseiller qui cherche une réponse pendant dix minutes, c'est dix minutes de moins pour le client. »

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique | notion de cours ; modèle SAM (Henderson et Venkatraman, 1993), modèle théorique | mise en cohérence permanente de la stratégie de l'organisation et de son système d'information ; le modèle croise un axe d'ajustement stratégique (choix externes et organisation interne) et un axe d'intégration fonctionnelle (domaine métier et domaine des technologies de l'information), d'où quatre domaines ; les manuels présentent quatre perspectives d'alignement, chacune enchaînant trois domaines : exécution de la stratégie, transformation technologique, potentiel concurrentiel, niveau de service |
| Maturité et capacité | CMMI V3.0 (CMMI Institute, ISACA), référentiel ; COBIT 2019 (ISACA), référentiel de gouvernance et de management du système d'information | le CMMI décrit cinq niveaux de maturité (initial, géré, défini, quantitativement géré, optimisé) ; COBIT 2019 évalue la capacité des processus de 0 à 5 et distingue la gouvernance (évaluer, orienter, surveiller) du management (planifier, construire, exécuter, surveiller) |
| Urbanisation du système d'information | notion de cours | organisation du système d'information en zones, quartiers et îlots faiblement dépendants, reliés par des échanges maîtrisés : une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire |
| Interface de programmation (API) | notion de cours | interface publiée par une application pour mettre ses données et ses services à la disposition d'autres applications, de façon documentée et contrôlée |
| IA générative | notion de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), en vigueur, application échelonnée | modèle qui produit des contenus nouveaux (textes, synthèses) plausibles mais non garantis exacts ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) |
| Gouvernance de la relation avec un prestataire | notion de cours | instances de suivi à plusieurs niveaux, niveaux de service mesurés, clause d'audit, plan de sortie (réversibilité) ; le client reste responsable de ce qu'il confie à un tiers |
| Plan qualité d'un projet | notion de cours | document qui fixe les exigences de qualité, les revues, les indicateurs, les critères d'acceptation et les responsabilités ; son application se contrôle tout au long du projet |
| Gestion des connaissances | notions de cours ; modèle SECI (Nonaka et Takeuchi, 1995) | les connaissances tacites tiennent aux personnes, les connaissances explicites sont formalisées ; selon le modèle SECI, la connaissance se crée par des conversions successives entre ces deux formes |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des clients, des sociétaires et des salariés sont protégées |

### Travail à faire

ESCAVELLE a confié son système d'information à un groupement où elle ne pèse qu'une voix sur cinq, sa gouvernance du système d'information dépend des personnes, ses conseillers jonglent entre onze applications, la relation avec NOVELLAN n'est plus pilotée, le plan qualité du parcours d'ouverture de compte à distance n'est pas appliqué et les connaissances des conseillers s'éparpillent. M. VAULDRAC vous demande d'aligner et de gouverner le système d'information de la banque. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – L'alignement stratégique du système d'information (3,5 points)**

Après avoir présenté le modèle d'alignement stratégique (SAM) et ses perspectives d'alignement, caractérisez, à partir de l'annexe 1.2, la perspective que suit de fait ESCAVELLE depuis que sa technologie est choisie au sein de NOVELLAN, puis celle qu'appelle le plan « Proches et engagés 2032 ». Tirez-en trois conséquences sur les choix du système d'information et proposez trois leviers pour rétablir l'alignement. Aucune analyse stratégique générale de la banque ni aucune analyse juridique du groupement ne sont attendues.

**1.2 – La maturité de la gouvernance du système d'information (3 points)**

Après avoir présenté la démarche d'évaluation de la maturité (niveaux de maturité du CMMI, niveaux de capacité de COBIT 2019), situez, à partir de l'annexe 1.3 et de la grille qu'elle fournit, chacun des quatre domaines de la gouvernance du système d'information d'ESCAVELLE. Proposez ensuite deux priorités pour atteindre le niveau visé par le conseil d'administration, et un indicateur de suivi de la progression précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune démarche de certification n'est attendue.

**1.3 – Le poste de travail des conseillers (2,5 points)**

Évaluez, à partir de l'annexe 1.4, l'architecture actuelle des applications du poste des conseillers dans une logique d'urbanisation, puis proposez une architecture cible qui intègre l'assistant d'IA générative et la couche d'API, en appréciant leurs effets sur le métier de conseiller. Aucun schéma réseau, aucun détail technique des échanges ni aucune analyse juridique ne sont demandés.

**1.4 – La gouvernance de la relation avec NOVELLAN (1,5 point)**

Tirez de l'annexe 1.5 deux constats sur la relation avec NOVELLAN, puis proposez trois évolutions de sa gouvernance (instances de suivi, indicateurs propres à ESCAVELLE, clause d'audit ou plan de sortie), en tenant compte du fait que la banque est à la fois cliente et membre du groupement. Aucune analyse juridique n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le contrôle du plan qualité du projet « Devenir client en ligne » (1,5 point)**

Relevez, à partir de l'annexe 1.6, trois écarts entre le plan qualité du projet et son application, puis proposez trois mesures pour contrôler sa mise en œuvre d'ici la mise en service. Aucun chiffrage du projet, aucun test technique de sécurité ni aucun droit bancaire ne sont demandés.

**1.6 – La gestion des connaissances des conseillers (2 points)**

Proposez, à partir de l'annexe 1.7, une stratégie de gestion des connaissances des conseillers des agences soutenue par le système d'information : ses objectifs, reliés au plan « Proches et engagés 2032 », son dispositif, ses rôles et son pilotage, puis deux leviers d'appropriation. La gestion des compétences n'est pas à traiter.
