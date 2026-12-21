# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 33

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER ET GOUVERNER LE SYSTÈME D'INFORMATION DE LA BANQUE | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER ET ANALYSER LES DONNÉES DES CLIENTS ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION | 12 points | 54 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 19 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation d'ESCAVELLE et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Une stratégie de proximité, une technologie choisie à cinq (extraits du plan « Proches et engagés 2032 », note de M. Édouard VAULDRAC, directeur général, et témoignages, octobre 2028) |
|  | Annexe 1.3 | La gouvernance du système d'information au crible (note de Mme Laurence PELTAVIN, auditrice interne, et grille d'évaluation, septembre 2028) |
|  | Annexe 1.4 | Le poste de travail des conseillers (schéma simplifié des applications et note de Mme Nadège ORSEMBAUT, directrice des systèmes d'information, octobre 2028) |
|  | Annexe 1.5 | Les niveaux de service de NOVELLAN (tableau publié par NOVELLAN et compte rendu du comité de suivi du 12 septembre 2028) |
|  | Annexe 1.6 | « Devenir client en ligne » à mi-parcours (extraits du plan qualité, tableau de suivi et note de M. Yannick BRÉMOREL, chef de projet, novembre 2028) |
|  | Annexe 1.7 | Les connaissances des conseillers (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et témoignages, octobre 2028) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Le dossier de crédit immobilier (note de M. Loïc FARANDEL, directeur des crédits, et parcours d'un dossier, octobre 2028) |
|  | Annexe 2.2 | Les départs de clients (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et extrait du rapport mensuel, octobre 2028) |
|  | Annexe 2.3 | Que valent nos données ? (extraits du compte rendu du conseil d'administration du 25 septembre 2028 et proposition de NOVELLAN) |
|  | Annexe 2.4 | Le coût et la performance du canal numérique (tableaux et note de M. Bastien CORLÉVAN, directeur administratif et financier, octobre 2028) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'audit du centre de relation client (lettre de mission de Mme Odile QUIBERAND, présidente du conseil d'administration, et note de Mme Corinne LAVASTIER, responsable du centre de relation client, octobre 2028) |
|  | Annexe 3.2 | Des clients qui veulent des cryptoactifs (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et options étudiées, octobre 2028) |
|  | Annexe 3.3 | La panne du jeudi 14 septembre 2028 (chronologie et note de M. Thibault MERANDOT, responsable de la sécurité du système d'information, octobre 2028) |
|  | Annexe 3.4 | Continuité et surveillance (note de M. Thibault MERANDOT, responsable de la sécurité du système d'information, et extrait du plan de continuité de 2019, octobre 2028) |
|  | Annexe 3.5 | Un système d'information plus sobre (note de M. Romain ESTRELLAC, responsable de la responsabilité sociétale, et inventaire des équipements, octobre 2028) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER ET GOUVERNER LE SYSTÈME D'INFORMATION DE LA BANQUE (14 points)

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

---

## DOSSIER 2 – ORGANISER ET ANALYSER LES DONNÉES DES CLIENTS ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (12 points)

### ANNEXE 2.1 – Le dossier de crédit immobilier (note de M. Loïc FARANDEL, directeur des crédits, et parcours d'un dossier, octobre 2028)

**A. Note du directeur des crédits**

- **Les volumes** : ESCAVELLE instruit environ 9 000 dossiers de crédit immobilier par an. 40 % lui sont apportés par une quinzaine de cabinets de courtage, qui envoient chaque dossier par courriel sous la forme d'un fichier PDF d'une quarantaine de pages (demande, situation de l'emprunteur, plan de financement, pièces justificatives) ; l'agence le découpe, range les pièces dans la gestion électronique des documents et ressaisit les données.
- **Les saisies** : les données d'un même dossier (emprunteurs, projet, montant, durée, taux, garanties) sont saisies trois fois, et quatre quand le client choisit l'assurance emprunteur proposée par la banque : par le conseiller dans le poste de travail des conseillers, par le service des crédits dans l'outil d'instruction de 2012, par le service des crédits sur le site extranet de l'assureur partenaire, puis, après l'accord, par le back-office dans le socle bancaire de NOVELLAN pour la mise en place du prêt. L'outil d'instruction, maintenu par deux développeurs de la DSI, n'échange aucune donnée avec les autres applications.
- **Les identifiants** : aucun identifiant n'est commun au dossier. Le poste des conseillers attribue un numéro de demande, l'outil d'instruction un numéro d'instruction, le socle un numéro de prêt, l'assureur un numéro d'adhésion ; chaque courtier a sa propre référence. Pour retrouver un dossier, on cherche le nom de l'emprunteur dans chaque outil.
- **Les divergences** : en septembre 2028, le service des crédits a contrôlé 200 dossiers mis en place dans l'année. 50 présentent au moins une différence entre l'outil d'instruction et le socle : le montant du prêt (20 dossiers), la durée (15 dossiers), le type ou le montant de la garantie (25 dossiers) ; certains en cumulent plusieurs. La plupart viennent d'une modification du plan de financement reportée dans un outil et oubliée dans l'autre.
- **Les notaires** : avant la signature de l'acte de vente, le notaire doit savoir si les fonds seront disponibles, pour quel montant et à quelle date. Les études notariales le demandent par courriel aux agences et au service des crédits : environ 600 courriels par mois, auxquels on répond après avoir consulté deux ou trois outils.
- **Les clients et les courtiers** : ni les uns ni les autres ne savent où en est un dossier ; ils appellent l'agence, qui appelle le service des crédits. Le délai moyen entre la demande complète et l'accord de la banque est de six semaines ; selon plusieurs courtiers, d'autres banques donnent leur réponse en trois semaines.
- **L'avis de M. FARANDEL** : « Nous ne manquons pas de données, nous en avons trop, et en plusieurs exemplaires qui ne disent pas la même chose. Personne ne sait laquelle fait foi. »

La réglementation du crédit immobilier n'est pas à analyser : seules les données du dossier et leur circulation sont en cause.

**B. Le parcours d'un dossier de crédit immobilier aujourd'hui (schéma simplifié)**

| Étape | Acteur | Outil | Saisie des données du dossier | Identifiant utilisé |
|---|---|---|---|---|
| 1. Demande | client en agence, ou courtier (fichier PDF par courriel) | poste de travail des conseillers (NOVELLAN) ; pièces dans la gestion électronique des documents | 1re saisie, par le conseiller | numéro de demande ; référence du courtier |
| 2. Instruction et décision | service des crédits | outil d'instruction des crédits immobiliers (ESCAVELLE, 2012) | 2e saisie | numéro d'instruction |
| 3. Assurance emprunteur | service des crédits, pour l'assureur partenaire | site extranet de l'assureur | 3e saisie (si le client choisit cette assurance) | numéro d'adhésion |
| 4. Mise en place du prêt | back-office | socle bancaire (NOVELLAN) | dernière saisie (3e, ou 4e avec l'assurance) | numéro de prêt |
| 5. Signature et versement des fonds | étude notariale | courriels à l'agence et au service des crédits | aucune : questions et réponses en texte libre | nom de l'emprunteur |

### ANNEXE 2.2 – Les départs de clients (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et extrait du rapport mensuel, octobre 2028)

**A. Note de la directrice du marché des particuliers**

- **Le constat** : selon le rapport mensuel, les clôtures de comptes des clients particuliers sont passées de 4 % des clients actifs en 2026 à 6 % sur les douze derniers mois. « Je ne sais pas qui part, ni pourquoi, ni ce que nous aurions pu faire. »
- **Les sources disponibles** :

| Source | Outil | Contenu | Accès |
|---|---|---|---|
| Clôtures de comptes | socle bancaire (NOVELLAN) | date, numéro de client, compte clôturé, motif dans un champ libre facultatif | extraction mensuelle demandée à NOVELLAN |
| Contacts avec les conseillers | poste de travail des conseillers (NOVELLAN) | rendez-vous, appels, notes des conseillers | extraction à la demande |
| Usage de l'application | application mobile (NOVELLAN) | nombre de connexions par client et par mois | fichier mensuel |
| Demandes et réclamations | outil de suivi des demandes du centre de relation client (loué en ligne) | catégorie, date, statut ; client repéré par son nom et sa date de naissance | export manuel |
| Satisfaction | tableur de la direction du marché des particuliers | notes sur 10 et commentaires d'environ 8 000 répondants par an, repérés par leur adresse électronique | fichier partagé |

- **Trois défauts du rapport mensuel** :
  1. *Les comptes joints* : le rapport compte une ligne par titulaire de chaque compte clôturé, sans vérifier si ce titulaire reste client par un autre compte ; un compte joint clôturé compte donc deux départs, même quand ses titulaires gardent un compte à la banque. Environ un tiers des clôtures concernent un compte joint.
  2. *Le motif de départ* : le champ du motif est facultatif et libre ; il est vide dans 60 % des clôtures.
  3. *Le « client actif »* : trois définitions coexistent. Pour la direction du marché des particuliers, c'est un client dont le compte courant enregistre au moins un mouvement par mois ; pour le contrôle de gestion, un client qui détient au moins un produit ; pour NOVELLAN, un client qui s'est connecté à l'application au moins une fois dans les 90 derniers jours. Selon la définition retenue, ESCAVELLE compte entre 230 000 et 280 000 clients particuliers actifs.
- **La diffusion** : le rapport, un fichier PDF d'une quarantaine de pages, est envoyé le 20 de chaque mois aux 58 directeurs d'agence. Il donne un taux pour la banque et pour chaque agence, sans aucun nom de client : un directeur apprend un départ quand le client est déjà parti. Une enquête interne indique qu'une dizaine de directeurs le lisent.
- **Le souhait** : « Je veux que chaque directeur d'agence sache, chaque mois, combien de clients il a perdus et pourquoi, et quels clients montrent des signes de départ, pour que les conseillers les appellent à temps. »

Les sources ne contiennent aucune donnée de santé. Aucun calcul statistique n'est attendu.

**B. Extrait du rapport mensuel de septembre 2028 (clients particuliers)**

| Indicateur | 2026 | 2027 | 12 mois à fin septembre 2028 |
|---|---|---|---|
| Comptes clôturés rapportés aux clients actifs (définition de la direction du marché des particuliers) | 4 % | 5 % | 6 % |
| Part des clôtures sans motif renseigné | 55 % | 60 % | 60 % |

Motifs renseignés sur les douze derniers mois (40 % des clôtures) : déménagement hors du territoire 30 % ; frais jugés trop élevés 25 % ; offre d'une banque en ligne 20 % ; crédit immobilier accordé par une autre banque 15 % ; autres 10 %.

### ANNEXE 2.3 – Que valent nos données ? (extraits du compte rendu du conseil d'administration du 25 septembre 2028 et proposition de NOVELLAN)

**A. Ce que le conseil a entendu**

- **Cinquante ans de données** : ESCAVELLE conserve des données sur ses clients depuis l'informatisation de ses agences en 1978 : comptes, opérations, crédits, contacts, épargne, projets financés. Les historiques de 2000 à 2015 ont été repris par NOVELLAN lors de la migration vers le socle commun.
- **Des données détenues par le groupement** : depuis 2015, les données des comptes, des paiements et des crédits sont conservées dans les centres de données de NOVELLAN. ESCAVELLE n'y a pas d'accès direct ; elle demande des extractions : 40 demandes en 2027, livrées en quatre semaines en moyenne et facturées au total 200 k€.
- **Des archives illisibles** : les archives de l'ancien système (1978 à 1999 : historiques de comptes, contrats de crédit) sont conservées sur des cartouches magnétiques dans la petite salle informatique du siège. Aucun logiciel en service ne lit plus leur format ; le dernier lecteur de cartouches est tombé en panne en 2026.
- **Des copies partout** : la DSI n'a pas d'inventaire des données ; elle estime à plus de 2 000 le nombre de tableurs qui contiennent des données de clients, tirés d'extractions et conservés sur les postes et les espaces partagés.
- **Un avertissement** : en juin 2028, un écho dans la presse régionale (article fictif) a rapporté qu'une banque régionale voisine, sans lien avec NOVELLAN, avait vu les données de 60 000 clients publiées en ligne, à partir d'un fichier d'extraction oublié sur un espace partagé.

**B. La proposition de NOVELLAN (septembre 2028)**

NOVELLAN propose de réunir les données des cinq banques membres pour vendre aux collectivités de leurs territoires (communes, intercommunalités) un **observatoire de l'activité économique locale** : chaque mois, par commune et par secteur, les montants payés par carte dans les commerces, les ouvertures et les fermetures de comptes professionnels, l'évolution des dépôts des entreprises. Les données seraient rendues anonymes par NOVELLAN, agrégées par commune avec au moins dix commerces par case. NOVELLAN exploiterait l'observatoire et en conserverait les résultats ; elle estime les recettes à environ 1 M€ par an au total, partagés entre les cinq banques selon leur apport de données.

**C. Les positions des administrateurs**

- **Mme Odile QUIBERAND, présidente** : « Avant de vendre nos données, sachons ce que nous possédons, et protégeons-le. »
- **Un administrateur, agriculteur** : « Nos données, ce sont les affaires de nos sociétaires. Une banque coopérative ne les vend pas. »
- **Une administratrice, cheffe d'entreprise** : « Nos communes manquent de chiffres pour soutenir le commerce local. Un observatoire servirait le territoire : c'est notre vocation. »
- **M. Édouard VAULDRAC, directeur général** : « Aujourd'hui, nous payons pour accéder à nos propres données, et nous attendons un mois. »

Aucun traitement comptable des données, aucune valorisation financière et aucune analyse juridique ne sont attendus.

### ANNEXE 2.4 – Le coût et la performance du canal numérique (tableaux et note de M. Bastien CORLÉVAN, directeur administratif et financier, octobre 2028)

**A. Les dépenses du système d'information en 2027 (en millions d'euros, sommes rondes)**

| Nature | Montant |
|---|---|
| Socle bancaire et poste de travail des conseillers (NOVELLAN) | 16 |
| Banque en ligne et application mobile (NOVELLAN) | 5 |
| Projets du groupement, quote-part d'ESCAVELLE (NOVELLAN) | 3 |
| DSI interne (45 personnes) | 4 |
| Outils loués en ligne (téléphonie, suivi des demandes, autres logiciels) | 3 |
| Matériel et télécommunications (postes de travail, imprimantes, réseau des agences) | 4 |
| Prestations (maintenance de l'outil d'instruction des crédits, conseil) | 3 |
| **Total** | **38**, dont **24** facturés par NOVELLAN |

**B. Les indicateurs disponibles sur le canal numérique (clients particuliers)**

| Indicateur | 2026 | 2027 |
|---|---|---|
| Part des opérations courantes faites en ligne | 75 % | 80 % |
| Part des souscriptions de produits simples (livrets, cartes, contrats d'assurance) faites entièrement en ligne | 10 % | 12 % |
| Part des parcours de souscription en ligne commencés puis abandonnés avant la fin | 60 % | 65 % |
| Disponibilité de la banque en ligne et de l'application (heures disponibles / heures de l'année) | 99,7 % | 99,5 % |
| Appels reçus par le centre de relation client à propos de l'application, par mois | 6 000 | 8 000 |
| Note moyenne de l'application dans les magasins d'applications (sur 5) | 3,9 | 3,5 |

**C. Note du directeur administratif et financier**

- **Le ratio** : les dépenses du système d'information représentent 20 % du produit net bancaire. Repère sectoriel (valeur pédagogique fictive) : 15 % pour des banques régionales de taille comparable.
- **La structure** : près des deux tiers des dépenses sont facturés par NOVELLAN, selon une clé fixée par le groupement ; la facture de la banque en ligne ne dépend pas de son usage. Les projets (la quote-part des projets du groupement et 1 M€ de projets internes) représentent environ un dixième des dépenses ; le reste fait fonctionner l'existant.
- **Le tableau de bord actuel** : la direction financière suit chaque mois les factures de NOVELLAN, ligne par ligne, comparées à celles de l'année précédente. Aucun indicateur d'usage, de qualité de service ni de résultat n'y figure ; les indicateurs du tableau B sont dispersés entre NOVELLAN, le centre de relation client et la direction du marché des particuliers.
- **Les abandons** : selon NOVELLAN, la moitié des parcours abandonnés le sont à l'étape de l'envoi des pièces justificatives.
- **Les gains non mesurés** : le temps de conseiller libéré par les opérations faites en ligne et la baisse de la fréquentation des agences ne sont mesurés nulle part.

**D. Les positions**

- **M. Bastien CORLÉVAN** : « Vingt pour cent du produit net bancaire, cinq points au-dessus du repère : il faut réduire les dépenses du système d'information. »
- **Mme Nadège ORSEMBAUT, directrice des systèmes d'information** : « Je ne sais dire ni ce que coûte un parcours en ligne, ni ce qu'il rapporte. »
- **Mme Hélène VARSOLIER, directrice du marché des particuliers** : « Chaque parcours abandonné, c'est un client qui appelle ou qui part chez une banque en ligne. »

Aucune analyse d'écarts, aucun coût complet, aucune règle comptable et aucun calcul actualisé ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel des clients, des sociétaires et des salariés sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Anonymisation | autorité de contrôle française, « L'anonymisation de données personnelles », 19 mai 2020 | des données anonymisées ne permettent plus, de façon irréversible, de reconnaître une personne ; des données pseudonymisées (un nom ou un numéro remplacés par un code) restent des données personnelles |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité des données, les métadonnées, les données de référence, l'intégration et l'interopérabilité des données) autour de la gouvernance des données ; il décrit notamment les rôles de propriétaire et d'intendant des données |

### Travail à faire

« Proches et engagés 2032 » veut des parcours numériques complets, des conseillers disponibles et un système d'information mieux maîtrisé face au groupement. Or les données d'un dossier de crédit immobilier sont saisies jusqu'à quatre fois sans identifiant commun, la banque ne sait ni qui part ni pourquoi, ses données sont détenues par NOVELLAN et en partie illisibles alors que le groupement propose de les mettre en commun, et la performance du canal numérique n'est pilotée que par les factures. M. VAULDRAC vous demande d'organiser et d'analyser les données des clients et de piloter la performance du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données du dossier de crédit immobilier (4 points)**

Relevez, à partir de l'annexe 2.1, trois défauts de l'organisation des données du dossier de crédit immobilier, puis proposez une organisation de ces données qui en garantisse la cohérence, la qualité et la circulation, ainsi que l'interopérabilité avec les courtiers, l'assureur et les notaires. Vous traiterez l'identifiant et les données de référence du dossier, les règles de cohérence, le rôle des interfaces de programmation (API) et des formats ouverts, et la dimension organisationnelle des échanges. Aucun modèle de données, aucune requête, aucun détail technique des échanges et aucune analyse de la réglementation du crédit ne sont attendus.

**2.2 – Les départs de clients (3 points)**

Décrivez, à partir de l'annexe 2.2, la chaîne de traitement des données à mettre en place pour analyser les départs de clients, de la collecte à la restitution aux directeurs d'agence, en traitant les trois défauts du rapport mensuel. Aucun calcul statistique, aucun développement d'apprentissage automatique et aucun choix d'outil ne sont attendus.

**2.3 – Le patrimoine de données d'ESCAVELLE (2,5 points)**

Appréciez, à partir des annexes 2.3 et 2.5, la valeur d'usage et la valeur d'échange du patrimoine de données d'ESCAVELLE et les quatre risques qui pèsent sur lui (perte, fuite, obsolescence, dépendance), puis proposez trois mesures pour le protéger. Aucun traitement comptable, aucune valorisation financière et aucune analyse juridique ne sont attendus.

**2.4 – Le pilotage de la performance du canal numérique (2,5 points)**

Proposez, à partir de l'annexe 2.4, un dispositif de pilotage de la performance du canal numérique : tirez trois constats sur les coûts et les indicateurs, proposez trois leviers d'optimisation, puis construisez un tableau de bord de trois indicateurs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe, qui équilibre les coûts, la performance et la qualité de service. Aucune analyse d'écarts, aucun coût complet et aucun calcul actualisé ne sont attendus.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – L'audit du centre de relation client (lettre de mission de Mme Odile QUIBERAND, présidente du conseil d'administration, et note de Mme Corinne LAVASTIER, responsable du centre de relation client, octobre 2028)

**A. Extrait de la lettre de mission de la présidente du conseil d'administration au directeur général (lundi 2 octobre 2028)**

« Lors de sa séance du jeudi 28 septembre 2028, le conseil d'administration a décidé de faire auditer le centre de relation client à distance, qui accueillera une part croissante des clients qui ne viennent plus en agence. Mme Laurence PELTAVIN, auditrice interne, conduira cet audit ; le directeur (la directrice) du numérique et des opérations bancaires en proposera les critères. L'audit dira si le centre rend aux clients le service promis, si les chiffres qu'il présente au comité de direction sont fiables, s'il protège les clients contre la fraude et s'il respecte la protection des données personnelles. Son rapport sera présenté au conseil du jeudi 22 février 2029. »

**B. Note de la responsable du centre de relation client**

- **L'activité** : les 60 conseillers du centre répondent du lundi au samedi, de 8 h à 20 h. En 2027, ils ont traité environ un million de contacts : environ 800 000 appels et environ 200 000 messages reçus par la messagerie sécurisée de la banque en ligne. Environ 150 000 contacts par an donnent lieu à une demande à traiter (réclamation, opération à faire, question transmise à une agence ou à un service du siège).
- **L'accueil téléphonique** : selon la téléphonie louée en ligne, 82 % des appels ont été décrochés de janvier à septembre 2028, pour un objectif interne de 90 % ; l'attente moyenne est de trois minutes, mais elle dépasse dix minutes le lundi matin.
- **Le suivi des demandes** : environ deux tiers des demandes sont suivies dans l'outil de suivi des demandes loué en ligne ; le dernier tiers (réclamations complexes, demandes transmises aux agences et au siège) l'est dans des tableurs tenus par chaque équipe, avec leur propre numérotation, sur un disque partagé accessible à tous les salariés du siège. Le rapport mensuel remis au comité de direction annonce que « 95 % des demandes sont traitées en 48 heures » : ce taux est calculé sur les seules demandes de l'outil.
- **Les rappels** : le site de la banque promet « un rappel sous 24 heures » quand un client laisse un message. Le délai de rappel n'est pas mesuré : les conseillers notent les rappels à faire sur papier ou dans un tableur.
- **Les enregistrements** : depuis 2023, tous les appels sont enregistrés, pour former les conseillers et servir de preuve en cas de désaccord avec un client. Ils sont conservés sans limite de durée : environ quatre millions d'enregistrements. Les huit superviseurs les écoutent ; un conseiller peut en obtenir un sur simple demande orale.
- **L'identification des appelants** : un client qui appelle est identifié par son nom et sa date de naissance, sans autre vérification.
- **La fraude** : de janvier à septembre 2028, dans 14 cas, un fraudeur s'est présenté au centre comme un client, avec son nom et sa date de naissance trouvés sur les réseaux sociaux, a fait modifier le numéro de téléphone du client, puis a validé des virements depuis la banque en ligne : environ 0,3 M€ de pertes. Dans la même période, une soixantaine de clients ont été appelés par de faux conseillers qui affichaient le numéro du centre et connaissaient le nom de leur conseiller et leurs dernières demandes ; plusieurs ont communiqué leurs codes. On ignore d'où venaient ces informations.
- **L'outil loué** : la téléphonie et l'outil de suivi des demandes sont loués depuis 2021 auprès d'un même éditeur, choisi par mon prédécesseur. L'éditeur écrit que les données et les enregistrements sont « hébergés en Europe » et que son équipe d'assistance est installée hors de l'Union européenne. Le contrat ne précise ni le pays d'hébergement ni les accès de l'équipe d'assistance aux données.
- **L'avis de la déléguée à la protection des données, Mme Agnès FOURVELIN** : « Le registre des traitements mentionne la gestion de la relation client à distance, mais ni l'enregistrement des appels ni les tableurs des équipes. Aucune durée de conservation n'est fixée. Je n'ai jamais vu le contrat de l'éditeur. »

### ANNEXE 3.2 – Des clients qui veulent des cryptoactifs (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et options étudiées, octobre 2028)

**A. Note de la directrice du marché des particuliers**

- **Les virements vers les plateformes** : en 2027, environ 7 000 clients particuliers ont viré au total environ 35 M€ vers des plateformes de cryptoactifs, deux fois plus qu'en 2025 ; 70 % de ces clients ont moins de 40 ans.
- **Les fraudes** : la banque a reçu en 2027 une quarantaine de réclamations de clients qui avaient viré des fonds à de fausses plateformes promettant des rendements élevés ; environ 1 M€ ont été perdus.
- **Les conseillers** : ils sont de plus en plus souvent interrogés sur les cryptoactifs et ne savent pas répondre.

**B. Les trois options étudiées**

| Option | Contenu |
|---|---|
| 1. Refuser et prévenir | aucune offre de cryptoactifs ; information des clients sur les risques (volatilité, fausses plateformes) et sur la manière de vérifier qu'un prestataire est agréé, dans l'application, en agence et lors des assemblées de sociétaires ; formation des conseillers |
| 2. Proposer l'offre de KRYVALE en marque blanche | KRYVALE, prestataire de services sur cryptoactifs agréé dans un autre État membre de l'Union européenne, propose l'achat, la vente et la conservation d'une vingtaine de cryptoactifs depuis l'application d'ESCAVELLE, aux couleurs de la banque ; KRYVALE conserve les cryptoactifs et les clés des clients ; ESCAVELLE perçoit une partie des frais et peut plafonner le montant investi par client ; plusieurs des cryptoactifs proposés reposent sur une validation par preuve de travail ; mise en service six mois après l'adaptation de l'application par NOVELLAN, que deux autres banques du groupement souhaitent aussi |
| 3. Proposer une offre propre avec NOVELLAN | ESCAVELLE fournirait elle-même l'achat, la vente et la conservation des cryptoactifs ; NOVELLAN développerait la plateforme et la conservation des clés dans ses centres de données ; ESCAVELLE choisirait les cryptoactifs proposés, par exemple les seuls cryptoactifs validés par preuve d'enjeu ; environ deux ans de projet ; aucune compétence dans ce domaine aujourd'hui, ni à la DSI ni chez NOVELLAN |

**C. Les positions**

- **Mme Odile QUIBERAND, présidente du conseil d'administration** : « Une banque coopérative doit-elle proposer des placements aussi spéculatifs ? Et que consomment ces cryptoactifs ? »
- **Un administrateur, agriculteur** : « Si nous ne le faisons pas, nos jeunes clients le feront ailleurs, et parfois chez n'importe qui. »
- **Mme Nadège ORSEMBAUT, directrice des systèmes d'information** : « Une offre propre, c'est deux ans de travail sur un métier que personne ne connaît, ni chez nous ni chez NOVELLAN. »
- **M. Thibault MERANDOT, responsable de la sécurité du système d'information** : « Celui qui garde les clés garde le risque. »

### ANNEXE 3.3 – La panne du jeudi 14 septembre 2028 (chronologie et note de M. Thibault MERANDOT, responsable de la sécurité du système d'information, octobre 2028)

**A. Chronologie**

| Heure | Événement |
|---|---|
| 6 h | NOVELLAN met en service une mise à jour de la banque en ligne et du module des virements, installée en même temps dans ses deux centres de données, pour les cinq banques membres |
| 7 h | La banque en ligne, l'application et les virements deviennent indisponibles pour les clients des cinq banques |
| 7 h 30 | Premiers messages de clients mécontents sur les réseaux sociaux |
| 8 h | Le centre de relation client ouvre et sature aussitôt : ses conseillers apprennent la panne par les clients |
| 8 h 45 | La chargée de communication d'ESCAVELLE, alertée par les réseaux sociaux, prévient la DSI ; NOVELLAN n'a encore informé aucune banque |
| 10 h 30 | Premier message de NOVELLAN aux banques membres : « incident en cours d'analyse » |
| 11 h à 12 h | NOVELLAN rouvre partiellement le service : pendant une heure, environ 1 500 clients d'ESCAVELLE qui se connectent voient les soldes et les dernières opérations d'autres clients de la banque ; NOVELLAN coupe de nouveau le service à 12 h |
| 16 h | NOVELLAN réinstalle la version précédente : retour à la normale, après neuf heures d'indisponibilité |

**B. Les conséquences**

- Environ 20 000 virements de clients d'ESCAVELLE ont été exécutés le lendemain.
- Le centre de relation client a reçu environ 12 000 appels, contre environ 3 000 un jeudi habituel ; les agences ont été très fréquentées ; environ 1 500 réclamations ont été enregistrées dans les dix jours.
- La panne a eu un écho dans la presse régionale.
- Le directeur général a appris l'exposition des données le vendredi 15 septembre au soir, par le message d'un client ; la déléguée à la protection des données en a été informée le lundi 18 septembre.

**C. Note du responsable de la sécurité du système d'information**

- **Les incidents** : ESCAVELLE n'a aucune procédure interne de gestion ni de déclaration des incidents. Le 14 septembre, personne n'était chargé d'apprécier la gravité de la panne, d'alerter la direction générale, de prévenir la déléguée à la protection des données ou d'informer l'autorité de surveillance de la banque : chacun a attendu NOVELLAN.
- **Les prestataires** : la DSI tient une liste de ses contrats informatiques, sans indiquer les fonctions de la banque qui dépendent de chacun. L'éditeur de la téléphonie et de l'outil de suivi des demandes, le prestataire de maintenance de la gestion électronique des documents et celui des automates de retrait n'y figurent pas.
- **NOVELLAN** : la convention de services signée en 2015 avec le groupement ne prévoit ni délai d'information des banques membres en cas d'incident, ni participation des banques aux essais des mises à jour.
- **La sécurité de l'information** : en 2026, la DSI a lancé un projet de système de management de la sécurité de l'information inspiré d'ISO/IEC 27001:2022. Une politique et un périmètre ont été rédigés ; aucune appréciation des risques ni aucun plan de traitement n'ont été faits, aucun responsable n'a été désigné, et le projet n'a jamais été présenté au comité de direction.
- **M. Édouard VAULDRAC, directeur général** : « Je ne veux plus apprendre une panne par les réseaux sociaux, ni une fuite de données le lendemain. »

### ANNEXE 3.4 – Continuité et surveillance (note de M. Thibault MERANDOT, responsable de la sécurité du système d'information, et extrait du plan de continuité de 2019, octobre 2028)

**A. Note du responsable de la sécurité du système d'information**

- **Le centre de supervision de NOVELLAN** : NOVELLAN exploite un centre de supervision de la sécurité, ouvert jour et nuit, qui surveille le socle bancaire, la banque en ligne et l'application, et le poste de travail des conseillers des cinq banques. Il ne surveille aucun des outils exploités par ESCAVELLE. Il adresse chaque mois à la DSI un rapport d'une quarantaine de pages ; aucune alerte n'est transmise en temps réel à la banque, et personne ne sait qui, chez nous, la recevrait.
- **Les outils propres** : l'outil d'instruction des crédits immobiliers et la gestion électronique des documents, installés dans la salle informatique du siège, produisent des journaux de connexion conservés trente jours, que personne n'examine ; la gestion électronique des documents n'enregistre pas les consultations des documents. Les journaux de la téléphonie et de l'outil de suivi des demandes ne sont disponibles que sur demande à l'éditeur. En juin 2028, un technicien a découvert par hasard que le compte du prestataire de maintenance de la gestion électronique des documents se connectait la nuit depuis trois mois, sans aucune intervention prévue.
- **Les moyens** : personne, à la DSI, n'est chargé de la surveillance de la sécurité ; ESCAVELLE n'a pas les moyens d'ouvrir seule un centre de supervision jour et nuit.
- **La reprise chez NOVELLAN** : une fois par an, NOVELLAN essaie de basculer ses services d'un centre de données vers l'autre, à son seul niveau : aucune banque membre n'y participe ni ne vérifie ensuite ses propres parcours, et le compte rendu tient en deux lignes. Le 14 septembre, la bascule n'aurait servi à rien : la mise à jour défaillante était installée dans les deux centres.
- **Les crises** : aucun exercice de crise n'a été organisé depuis 2021.

**B. Extrait du plan de continuité de 2019**

| Situation | Mesure prévue en 2019 | Constat en octobre 2028 |
|---|---|---|
| Arrêt du socle bancaire ou du réseau | les agences poursuivent leur activité sur leurs postes, sans réseau, avec la liste des soldes imprimée chaque soir | depuis 2023, le poste de travail des conseillers est fourni par NOVELLAN depuis ses centres de données : sans réseau, il ne fonctionne pas ; la liste des soldes n'est plus imprimée |
| Arrêt de l'outil d'instruction des crédits immobiliers | redémarrage sur le serveur de secours de la salle informatique | aucune durée maximale d'interruption ni perte de données admissible fixée ; sauvegarde chaque nuit, jamais restaurée pour essai ; environ 9 000 dossiers de crédit immobilier instruits par an, soit environ 35 par jour ouvré ; clients et courtiers attendent une réponse rapide |
| Arrêt de la téléphonie du centre de relation client | non prévu (téléphonie louée en ligne depuis 2021) | aucune durée ni perte admissible fixée ; environ 3 000 appels par jour d'ouverture, dont des clients qui signalent une fraude ou la perte de leur carte |
| Arrêt de la gestion électronique des documents | non prévu | aucune durée ni perte admissible fixée ; sauvegarde chaque semaine ; environ 5 000 documents numérisés chaque jour en agence (pièces justificatives des dossiers de crédit, contrats signés), dont les pièces remises par les clients, qui leur sont rendues après numérisation |
| Crise | cellule de crise de neuf personnes | six des neuf personnes ont quitté la banque ; aucun exercice depuis 2021 |

### ANNEXE 3.5 – Un système d'information plus sobre (note de M. Romain ESTRELLAC, responsable de la responsabilité sociétale, et inventaire des équipements, octobre 2028)

**A. Note du responsable de la responsabilité sociétale**

- **La demande du conseil d'administration** : le quatrième objectif de « Proches et engagés 2032 » demande un système d'information sobre et responsable ; les administrateurs veulent une sobriété « fidèle aux valeurs coopératives », qui ne se limite pas à un affichage.
- **Les mesures** : la banque ne mesure aujourd'hui aucune empreinte de son système d'information ; aucun chiffre n'est demandé à ce stade.
- **NOVELLAN** : l'application mobile et le poste de travail des conseillers sont fournis par NOVELLAN aux cinq banques ; toute évolution de l'application se décide entre elles.
- **Mme Odile QUIBERAND, présidente du conseil d'administration** : « Nous conseillons à nos sociétaires de faire durer leurs équipements ; nous changeons les nôtres tous les quatre ans. »
- **Un administrateur** : « Éteindre les écrans la nuit, c'est bien ; mais est-ce cela, la sobriété ? »
- **Une directrice d'agence** : « Des clients âgés me disent que l'application ne marche plus sur leur téléphone. Ils reviennent au guichet pour un simple virement. »

**B. Inventaire des équipements et des usages (octobre 2028)**

| Élément | Quantité | Pratique actuelle |
|---|---|---|
| Postes fixes des agences et du siège | environ 800, avec deux écrans chacun | renouvelés tous les quatre ans, par lots complets ; les anciens postes sont remis à un collecteur de déchets électroniques, sans réemploi |
| Ordinateurs portables | environ 300 | renouvelés tous les quatre ans |
| Automates de retrait et de dépôt | une centaine, dans les agences et dans une vingtaine de communes sans agence | allumés jour et nuit, avec un écran d'accueil animé en permanence ; remplacement de tout le parc prévu en 2029 |
| Impressions | environ 6 millions de pages par an | contrats imprimés pour signature en agence ; relevés de compte envoyés sur papier à environ 40 % des clients particuliers, sans qu'ils l'aient choisi ; environ 400 imprimantes individuelles dans les bureaux des agences |
| Application mobile fournie par NOVELLAN | utilisée chaque mois par 65 % des clients particuliers actifs | environ 300 Mo à télécharger ; mise à jour chaque semaine ; vidéo en page d'accueil ; ne fonctionne plus sur les téléphones de plus de cinq ans |
| Salle informatique du siège | aménagée en 2006 | une trentaine de serveurs physiques, dont environ un tiers peu ou pas utilisés ; climatisation d'origine ; elle héberge l'outil d'instruction des crédits immobiliers, la gestion électronique des documents et l'intranet |

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Résilience opérationnelle numérique du secteur financier | Règlement (UE) 2022/2554 du 14 décembre 2022 (DORA), applicable depuis le 17 janvier 2025, sans transposition | ESCAVELLE, établissement de crédit, relève de ce règlement ; son assujettissement n'est pas à discuter. Le règlement impose cinq ensembles d'exigences : la gestion du risque lié aux technologies de l'information et de la communication ; la gestion, la classification et la notification à l'autorité compétente des incidents majeurs liés à ces technologies ; des tests de résilience opérationnelle numérique ; la gestion des risques liés aux prestataires tiers de services informatiques, dont la tenue d'un registre de ces prestataires et des exigences dans les contrats ; le partage d'informations entre entités financières. Aucune analyse juridique n'est attendue |
| Cryptoactifs | Règlement (UE) 2023/1114 du 31 mai 2023 (MiCA), applicable depuis le 30 décembre 2024 | le règlement encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les prestataires de services sur cryptoactifs (conservation, échange, plateforme de négociation…), qui doivent être agréés et respecter des règles de conduite, de gouvernance et de protection des avoirs de leurs clients ; un établissement de crédit peut fournir ces services après une simple notification à son autorité de surveillance ; l'ancien statut français des prestataires n'existe plus depuis le 1er juillet 2026 : seuls les prestataires agréés selon ce règlement peuvent exercer. Aucun cryptoactif n'est à classer dans une catégorie juridique |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques), dont des mesures relatives aux fournisseurs, à la gestion des incidents et à la journalisation |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des clients, des sociétaires et des salariés sont des données personnelles ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pour une durée définie et protégées par des mesures de sécurité appropriées ; le responsable du traitement tient un registre des traitements ; il encadre par contrat les prestataires qui traitent des données pour son compte ; une violation de données présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures, et les personnes concernées sont informées si le risque est élevé ; toute violation est consignée dans un registre ; aucune analyse juridique n'est attendue |
| Continuité d'activité | ISO 22301:2019, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la continuité d'activité : analyse des effets d'une interruption sur l'activité, stratégies et plans de continuité, exercices réguliers |
| Écoconception des services numériques | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié le 17 mai 2024 par l'Arcep et l'Arcom, en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…) : vérifier l'utilité d'un service, le dimensionner au juste besoin, le rendre utilisable sur des équipements anciens |
| Empreinte environnementale du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | sensibiliser au numérique responsable, limiter le renouvellement des terminaux, promouvoir l'écoconception des services numériques, rendre les centres de données et les réseaux moins énergivores |

### Travail à faire

Le conseil d'administration veut faire auditer le centre de relation client, sur lequel reposent les clients qui ne viennent plus en agence. Des milliers de clients achètent des cryptoactifs hors de la banque, parfois auprès de fausses plateformes. Le 14 septembre 2028, une mise à jour de NOVELLAN a privé les clients de la banque en ligne pendant neuf heures et exposé des données de clients, sans que la banque sache qui devait agir. Les outils exploités par ESCAVELLE ne sont pas surveillés et le plan de continuité date de 2019. Enfin, les administrateurs demandent un système d'information sobre, fidèle aux valeurs coopératives. M. VAULDRAC vous demande d'auditer, de sécuriser et de rendre durable le système d'information de la banque. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les critères de l'audit du centre de relation client (2,5 points)**

Après avoir défini un critère d'audit, retenez, à partir de l'annexe 3.1, quatre critères de performance et de conformité pour l'audit du centre de relation client à distance (efficacité, fiabilité, sécurité et conformité au RGPD) et présentez, pour chacun, un point de contrôle tiré de l'annexe et la preuve que l'audit devra rechercher.

Aucune démarche de la mission, aucun constat rédigé, aucun audit légal et aucun test technique de sécurité ne sont attendus.

**3.2 – Des cryptoactifs dans l'offre de la banque ? (1,5 point)**

Évaluez, à partir des annexes 3.2 et 3.6, les opportunités et les risques des trois options pour les clients et pour la banque, y compris leur empreinte énergétique ; indiquez ce que le règlement MiCA encadre et ce qu'apporte la norme ISO 22739, en principe ; puis recommandez une option.

Aucun cryptoactif n'est à classer dans une catégorie juridique. Aucune analyse juridique, aucune règle fiscale et aucune règle des comptes ne sont attendues.

**3.3 – Après la panne du 14 septembre 2028 : ce que les textes et la norme apportent (3 points)**

Présentez, à partir des annexes 3.3 et 3.6, ce que le règlement DORA, la norme ISO/IEC 27001:2022 et le RGPD apportent ou imposent, en principe, à ESCAVELLE pour maîtriser les risques révélés par la panne du 14 septembre 2028 (gestion et déclaration des incidents, risque lié au prestataire, système de management de la sécurité, données exposées), en distinguant règlement et norme, et proposez une action pour chacun.

Aucun assujettissement n'est à déterminer ; aucune démarche de reconnaissance formelle d'une norme, aucune analyse juridique et aucune sanction ne sont attendues.

**3.4 – Surveiller les outils de la banque et préparer la reprise (3,5 points)**

a) Proposez, à partir de l'annexe 3.4, les dispositifs de surveillance d'ESCAVELLE : la journalisation et l'examen des journaux de ses outils propres, le recours à un centre de supervision de la sécurité et le partage de la surveillance avec NOVELLAN. Aucun paramétrage d'équipement et aucun test technique de sécurité ne sont attendus.

b) Après avoir distingué en une phrase le plan de continuité d'activité (PCA) et le plan de reprise d'activité (PRA), fixez, en les justifiant à partir des annexes 3.3 et 3.4, la durée maximale d'interruption admissible et la perte de données maximale admissible de la téléphonie du centre de relation client, de l'outil d'instruction des crédits immobiliers et de la gestion électronique des documents, puis proposez deux exercices ou tests à mener avec NOVELLAN. Aucun plan complet n'est à rédiger.

**3.5 – Un système d'information sobre, fidèle aux valeurs coopératives (3,5 points)**

Après avoir distingué la sobriété numérique et le Green IT, proposez, à partir des annexes 3.5 et 3.6, cinq bonnes pratiques Green IT couvrant au moins trois domaines (équipements des agences et leur cycle de vie, écoconception de l'application, mutualisation et hébergement, impressions), chacune avec son effet attendu et une limite, puis indiquez celle par laquelle vous commenceriez. Aucun calcul d'empreinte n'est attendu.
