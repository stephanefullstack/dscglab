# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 143

**DOSSIER 2 – MODÉLISER, TRAITER ET VALORISER LES DONNÉES ET ANALYSER LES COÛTS DU SI (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 48, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2029. La CCI Arvelonne-Tréfanges est une chambre de commerce et d'industrie territoriale, établissement public dont l'assemblée générale réunit 40 chefs d'entreprise élus. Elle est née le 1er janvier 2022 de la fusion de deux chambres voisines, celle d'Arvelonne, une ville moyenne du nord-ouest de la France où se trouve son siège, et celle de Tréfanges, où elle conserve un campus et une antenne. Son territoire compte 46 000 entreprises du commerce, de l'industrie et des services. La chambre exerce trois métiers : l'appui aux entreprises (création et transmission, développement international et délivrance des documents pour l'export, transitions écologique et numérique), avec 9 500 entreprises accompagnées en 2028 ; la formation, avec une école de commerce et de gestion de 1 100 étudiants, un centre de formation d'apprentis (CFA) de 1 400 apprentis et 6 000 stagiaires de formation continue par an ; la gestion du parc des expositions et du centre des congrès d'Arvelonne, qui accueillent 120 manifestations et 350 000 visiteurs par an. En 2028, ses ressources ont atteint 64 M€, dont 34 M€ pour la formation, 12 M€ pour le parc des expositions et le centre des congrès, 7 M€ de prestations aux entreprises, 9 M€ de ressource fiscale affectée et 2 M€ d'autres produits. La chambre emploie 480 collaborateurs permanents (160 dans la formation, 120 dans l'appui aux entreprises, dont 38 conseillers d'entreprise, 70 au parc des expositions et au centre des congrès, 130 dans les fonctions support) et fait appel à 260 intervenants vacataires. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le projet de mandature « Entreprendre 2031 », adopté par l'assemblée générale en 2027, fixe quatre objectifs : offrir aux entreprises un guichet unique sur tout le territoire ; former aux métiers que recherchent les entreprises locales ; accompagner la transition écologique et numérique des PME ; maîtriser les coûts et sécuriser les services après la fusion. La direction des systèmes d'information, de 22 personnes, gère un système d'information encore marqué par la fusion : deux logiciels de gestion de la relation avec les entreprises, un par ancienne chambre ; deux logiciels de gestion de la formation (inscriptions, plannings, contrats d'apprentissage, facturation), dont le remplacement par un logiciel unique est en cours ; un portail Internet unique depuis 2024, avec des services en ligne (inscriptions, demandes de documents pour l'export) ; une plateforme de formation à distance ; un logiciel de gestion des manifestations et de la billetterie du parc des expositions ; un progiciel de gestion commun depuis 2023 pour la comptabilité, les achats et la paie. L'hébergement, le centre de services et la gestion des postes de travail sont confiés à une entreprise de services du numérique (ESN) par un contrat d'infogérance. Les dépenses du système d'information se sont élevées à environ 3,6 M€ en 2028.

Vous êtes le directeur (la directrice) de la performance et du numérique de la chambre, recruté(e) en septembre 2028 après dix ans dans un cabinet d'audit et de conseil, et rattaché(e) à la directrice générale, Mme Corinne VALMESSAC. Le président, M. Gérald TRAMBERT, dirigeant d'une PME de mécanique de précision, est élu par l'assemblée générale ; le directeur des systèmes d'information, M. Kévin ORDALIER, vous est rattaché. La directrice générale vous confie trois travaux : orienter, piloter et organiser le système d'information de la chambre (dossier 1) ; modéliser, traiter et valoriser les données et analyser les coûts du SI (dossier 2) ; évaluer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de la CCI Arvelonne-Tréfanges et chiffres clés

La CCI Arvelonne-Tréfanges est une chambre de commerce et d'industrie territoriale, établissement public né le 1er janvier 2022 de la fusion de la chambre d'Arvelonne et de celle de Tréfanges, deux chambres voisines. Son siège est à Arvelonne, ville moyenne du nord-ouest de la France ; elle conserve un campus et une antenne à Tréfanges, ville du même territoire. Son assemblée générale réunit 40 chefs d'entreprise élus ; elle a élu président M. Gérald TRAMBERT, dirigeant d'une PME de mécanique de précision. La directrice générale, Mme Corinne VALMESSAC, dirige les services de la chambre. Le directeur (la directrice) de la performance et du numérique, recruté(e) en septembre 2028, lui est rattaché(e) ; M. Kévin ORDALIER, directeur des systèmes d'information, est rattaché au directeur (à la directrice) de la performance et du numérique. Mme Laurence BRAQUENEL dirige l'appui aux entreprises, M. Olivier PELTRIAUX la formation, et M. Julien MARSANGIER le parc des expositions et le centre des congrès. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**La chambre en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Territoire | 46 000 entreprises du commerce, de l'industrie et des services |
| Appui aux entreprises | création et transmission, développement international et délivrance des documents pour l'export, transitions écologique et numérique ; 9 500 entreprises accompagnées ; 38 conseillers d'entreprise, répartis entre Arvelonne et Tréfanges |
| Formation | école de commerce et de gestion : 1 100 étudiants ; centre de formation d'apprentis (CFA) : 1 400 apprentis ; formation continue : 6 000 stagiaires par an ; deux campus, à Arvelonne et à Tréfanges |
| Parc des expositions et centre des congrès d'Arvelonne | 120 manifestations et 350 000 visiteurs par an |
| Ressources | 64 M€ : formation 34 M€ ; parc des expositions et centre des congrès 12 M€ ; prestations aux entreprises 7 M€ ; ressource fiscale affectée 9 M€ ; autres produits 2 M€ |
| Collaborateurs permanents | 480 : formation 160 ; appui aux entreprises 120, dont 38 conseillers d'entreprise ; parc des expositions et centre des congrès 70 ; fonctions support 130, dont les 22 personnes de la direction des systèmes d'information (DSI) |
| Intervenants vacataires | 260 |
| Dépenses du système d'information | environ 3,6 M€ |

**Le système d'information en quelques lignes**

- **Relation avec les entreprises** : le logiciel A, hérité de l'ancienne chambre d'Arvelonne, et le logiciel B, hérité de l'ancienne chambre de Tréfanges, chacun avec son propre fichier des entreprises.
- **Gestion de la formation** (inscriptions, plannings, contrats d'apprentissage, facturation) : le logiciel C au campus d'Arvelonne et le logiciel D au campus de Tréfanges ; leur remplacement par un logiciel unique de gestion de la formation est en cours.
- **Autres applications** : un portail Internet unique depuis 2024, avec des services en ligne (inscriptions, demandes de documents pour l'export) ; une plateforme de formation à distance ; un logiciel de gestion des manifestations et de la billetterie du parc des expositions ; un progiciel de gestion commun depuis 2023 pour la comptabilité, les achats et la paie.
- **Exploitation** : l'hébergement, le centre de services et la gestion des postes de travail sont confiés à une entreprise de services du numérique, l'ESN infogérante, par un contrat d'infogérance.

**Le projet de mandature « Entreprendre 2031 » (adopté par l'assemblée générale en 2027)**

1. Offrir aux entreprises un guichet unique sur tout le territoire.
2. Former aux métiers que recherchent les entreprises locales.
3. Accompagner la transition écologique et numérique des PME.
4. Maîtriser les coûts et sécuriser les services après la fusion.

### ANNEXE 2.1 – Les règles de gestion de l'accompagnement des entreprises (note de Mme Laurence BRAQUENEL, directrice de l'appui aux entreprises, pour le futur logiciel unique de relation avec les entreprises, mai 2029)

**A. Pourquoi un modèle commun**

Les logiciels A et B n'enregistrent pas l'accompagnement de la même façon : le logiciel A, à Arvelonne, ouvre un dossier par demande, sans lien avec les ateliers ; le logiciel B, à Tréfanges, rattache tout au contact du dirigeant, si bien qu'une entreprise dont le dirigeant change perd son historique. Avant tout choix d'un logiciel unique de relation avec les entreprises, je souhaite faire valider par les conseillers des deux sites un modèle des données de l'accompagnement, construit à partir des règles ci-dessous.

**B. Les règles de gestion**

- **RG1** – Une entreprise est identifiée par son numéro SIREN (neuf chiffres) ; on connaît sa raison sociale, son secteur (commerce, industrie ou services) et son effectif. Une entreprise peut figurer dans le fichier sans avoir jamais été accompagnée.
- **RG2** – Un conseiller d'entreprise est identifié par son matricule ; on connaît son nom et son site de rattachement (Arvelonne ou Tréfanges).
- **RG3** – Un dispositif d'accompagnement est identifié par un code ; on connaît son intitulé (par exemple « Créer en confiance » ou « Premiers pas à l'export ») et son domaine (création, transmission, international ou transitions). Chaque dispositif a un seul conseiller responsable ; un conseiller peut être responsable de plusieurs dispositifs, ou d'aucun.
- **RG4** – Une entreprise suit zéro, un ou plusieurs dispositifs ; un dispositif peut être suivi par plusieurs entreprises, ou par aucune s'il vient d'être ouvert. Pour chaque dispositif suivi par une entreprise, on enregistre la date d'entrée, l'étape atteinte (diagnostic, plan d'action, mise en œuvre ou clôture) et le résultat (par exemple « entreprise créée », « reprise conclue » ou « abandon »), qui reste vide tant que l'accompagnement n'est pas clos. Une entreprise ne suit qu'une fois un même dispositif.
- **RG5** – Chaque entreprise accompagnée a un conseiller référent, son interlocuteur unique quel que soit le dispositif ; seul le référent actuel est conservé. Une entreprise qui n'a jamais été accompagnée n'a pas de référent ; un conseiller est le référent de plusieurs entreprises, ou d'aucune s'il vient d'arriver.
- **RG6** – Un atelier collectif est identifié par un numéro ; on connaît sa date, son thème et son lieu. Un atelier relève d'un seul dispositif ; un dispositif peut ne proposer aucun atelier.
- **RG7** – Une entreprise s'inscrit à zéro, un ou plusieurs ateliers ; pour chaque inscription, on enregistre le nombre de participants que l'entreprise inscrit (le dirigeant et, le cas échéant, des salariés) ; une entreprise ne s'inscrit qu'une fois à un même atelier. Un atelier peut n'avoir encore reçu aucune inscription.

Les secteurs, les domaines et les sites ne sont pas à modéliser en entités, et les participants aux ateliers ne sont pas identifiés un par un. Le nombre d'entreprises suivies par un conseiller, le nombre total de participants d'un atelier et la durée d'un accompagnement se déduisent des données enregistrées : ils ne sont pas à conserver. Aucune requête, aucun modèle physique et aucune normalisation au-delà de la troisième forme normale ne sont attendus ; aucun logiciel n'est à choisir.

### ANNEXE 2.2 – Les résultats du CFA et de l'école (note de M. Olivier PELTRIAUX, directeur de la formation, et extraits des sources, mai 2029)

**A. La demande**

« À partir de la rentrée 2029, le bureau de la chambre (le président et sept élus) veut disposer chaque année de deux indicateurs de résultats du CFA et de l'école : le taux de réussite aux examens et le taux d'insertion à six mois. Ils seront présentés au bureau, publiés sur le portail pour les futurs apprentis et étudiants, et remis aux entreprises qui accueillent nos apprentis. Aujourd'hui, chaque campus les calcule à sa façon, et le portail affiche "90 % de réussite et 90 % d'insertion", qui sont les chiffres du seul campus d'Arvelonne. »

**B. Les sources**

| Source | Contenu | Tenue par |
|---|---|---|
| Logiciel C (campus d'Arvelonne) | inscriptions, parcours, dates d'entrée et de sortie, résultats aux examens saisis à la main à partir des relevés reçus | service de la formation du campus d'Arvelonne |
| Logiciel D (campus de Tréfanges) | mêmes données | service de la formation du campus de Tréfanges |
| Enquête en ligne auprès des anciens apprentis, six mois après leur sortie | situation déclarée : en emploi, en poursuite d'études, en recherche d'emploi, autre | chaque campus, avec son propre questionnaire |
| Fichiers tenus par les campus et par l'école | relevés des résultats aux examens recopiés dans des tableurs ; pour l'école, fichier des diplômés tenu par son service des relations avec les entreprises à partir du réseau des anciens élèves | services de la formation des deux campus ; service des relations avec les entreprises de l'école |

**C. Ce que chaque campus a calculé pour les apprentis sortis en 2028**

| | Campus d'Arvelonne | Campus de Tréfanges |
|---|---|---|
| Apprentis inscrits en dernière année en 2027-2028 | 400 | 300 |
| Résultats aux examens non saisis dans le logiciel | 40 | 20 |
| Admis | 324 | 240 |
| Règle de calcul du taux de réussite | admis / apprentis dont le résultat est saisi | admis / apprentis inscrits en dernière année |
| **Taux de réussite affiché** | **90 %** | **80 %** |
| Anciens apprentis à interroger six mois après leur sortie | 400 | 300 |
| Réponses à l'enquête | 160, soit 40 % | 180, soit 60 % |
| Ce qui est compté comme une « insertion » | un emploi de toute durée, même une mission de quelques jours, ou une poursuite d'études | un emploi d'au moins six mois ; la poursuite d'études n'est pas comptée |
| Répondants comptés comme insérés | 144 | 126 |
| **Taux d'insertion affiché (insérés / répondants)** | **90 %** | **70 %** |

**D. Les constats du service de la formation**

- **Des apprentis comptés deux fois** : 30 apprentis figurent à la fois dans le logiciel C et dans le logiciel D (parcours commencé sur un campus et achevé sur l'autre, ou enseignements suivis sur les deux) ; additionnés, les deux campus comptent 700 apprentis en dernière année pour 670 personnes.
- **Des résultats non saisis** : 40 résultats à Arvelonne et 20 à Tréfanges manquent dans les logiciels, parce que les relevés sont arrivés après la saisie ou que l'apprenti a été réorienté en cours d'année.
- **Des dates de sortie aberrantes** : dans le logiciel D, 25 dates de sortie sont antérieures à la date d'entrée ou fixées au 1er janvier 1900, et d'autres sont vides ; or la date d'envoi de l'enquête à six mois est calculée à partir de la date de sortie.
- **Deux définitions de l'« insertion »** : chaque campus a la sienne (tableau C), et chacun a son propre questionnaire.

L'école, de son côté, affiche un taux d'insertion à six mois de 95 % pour ses 350 diplômés de 2028, calculé sur les 150 diplômés qui ont mis à jour leur profil dans le réseau des anciens élèves.

Aucun calcul statistique et aucune requête ne sont attendus ; aucune règle de l'apprentissage et aucune obligation de publication ne sont à analyser.

### ANNEXE 2.3 – Les fichiers de la chambre (inventaire de la DSI et faits récents, mai 2029)

**A. L'inventaire de trois fichiers**

| Fichier | Contenu | Tenue | Usages actuels |
|---|---|---|---|
| Base des entreprises | 28 000 fiches dans le logiciel A et 20 000 dans le logiciel B, dont environ 6 000 entreprises présentes dans les deux ; 60 000 contacts de dirigeants et de salariés (nom, fonction, téléphone, courriel) ; historique des accompagnements depuis 2012 (dispositifs, étapes, résultats, notes des conseillers) | logiciels A et B, enrichis au fil des rendez-vous par les 38 conseillers | accompagnement des entreprises, invitations aux ateliers, lettre d'information, études du tissu économique présentées aux élus |
| Fichier des exposants et des visiteurs du parc des expositions | 5 000 exposants des trois dernières années (entreprise, contact, surface louée, manifestations) ; 200 000 visiteurs identifiés lors de l'achat d'un billet en ligne (nom, courriel, code postal, manifestations visitées), dont 80 000 ont accepté de recevoir les informations du parc | logiciel de gestion des manifestations et de la billetterie | relance des exposants, annonce des manifestations aux visiteurs qui l'ont accepté, chiffres de fréquentation remis aux organisateurs de manifestations |
| Réseau des anciens élèves de l'école | 9 000 diplômés depuis 1995 : parcours, employeur, fonction, coordonnées | base tenue par le service des relations avec les entreprises de l'école, sur un serveur du campus d'Arvelonne | recherche d'intervenants, de parrains et d'entreprises d'accueil pour les étudiants ; suivi de l'insertion des diplômés |

**B. Les faits récents**

- **Une lettre d'information qui revient** : en mars 2029, la lettre d'information envoyée aux 60 000 contacts de dirigeants et de salariés est revenue en erreur ou est parvenue à une personne partie de l'entreprise, ou à une entreprise fermée ou cédée, pour environ 30 % des contacts.
- **Un carnet d'adresses parti avec son conseiller** : un conseiller de Tréfanges a rejoint en 2028 un cabinet de conseil du territoire. Il gardait dans son téléphone personnel environ 500 contacts de dirigeants qu'il n'avait jamais saisis dans le logiciel B, et les notes de ses rendez-vous s'arrêtent en 2026. Plusieurs entreprises qu'il suivait l'appellent désormais à son cabinet.
- **Une seule sauvegarde** : la base du réseau des anciens élèves n'a qu'une copie de sauvegarde, sur un disque externe rangé dans le bureau du service, à côté du serveur ; elle n'a jamais été relue. Les cinq membres du service peuvent exporter toute la base.
- **Une offre d'achat** : un organisateur de salons professionnels, qui organise dans d'autres villes des salons concurrents de deux manifestations accueillies par le parc, propose d'acheter le fichier des 200 000 visiteurs, « à un prix à convenir », pour leur annoncer ses propres salons.
- **Deux avis** : M. Julien MARSANGIER, directeur du parc des expositions et du centre des congrès : « Ce fichier dort dans la billetterie ; le vendre nous rapporterait quelque chose. » Mme Corinne VALMESSAC : « Je veux savoir ce que valent nos fichiers, ce qui les menace et comment les protéger. »

Aucune analyse juridique, aucune base légale à qualifier, aucune évaluation financière des fichiers, aucune écriture et aucune règle comptable ne sont attendues.

### ANNEXE 2.4 – Les coûts du système d'information (note de Mme Florence SOLMERAND, responsable administrative et financière, mai 2029)

**A. Les dépenses du système d'information de 2028 par nature et par activité (en milliers d'euros)**

La DSI a réparti chaque dépense entre les activités selon les applications qu'elles utilisent et leurs postes de travail. Les fonctions support comprennent notamment le progiciel de gestion commun, la messagerie et les postes des services support.

| Nature | Formation | Appui aux entreprises | Parc des expositions et centre des congrès | Fonctions support | Total |
|---|---|---|---|---|---|
| Personnel de la DSI (22 personnes) | 500 | 350 | 130 | 420 | 1 400 |
| Infogérance (hébergement, centre de services, postes de travail) | 400 | 250 | 100 | 150 | 900 |
| Licences et abonnements | 400 | 250 | 80 | 70 | 800 |
| Matériels | 150 | 50 | 30 | 70 | 300 |
| Télécommunications | 50 | 50 | 20 | 80 | 200 |
| **Total** | **1 500** | **950** | **360** | **790** | **3 600** |

**B. Les dépenses rapportées à l'activité (2028, déjà calculées) et les repères d'un panel**

| Activité | Dépenses du SI (k€) | Unité d'œuvre | Volume 2028 | Dépense du SI par unité | Repère du panel |
|---|---|---|---|---|---|
| Formation | 1 500 | étudiant ou apprenti | 2 500 | 600 € | 400 à 500 € |
| Appui aux entreprises | 950 | entreprise accompagnée | 9 500 | 100 € | 60 à 80 € |
| Parc des expositions et centre des congrès | 360 | manifestation | 120 | 3 000 € | 2 500 à 3 500 € |
| Fonctions support | 790 | — | — | environ 22 % des dépenses du SI | 15 à 20 % |
| **Ensemble** | **3 600** | ressources de la chambre | 64 M€ | environ 5,6 % des ressources | 4 à 5 % |

Les 6 000 stagiaires de formation continue, qui suivent des formations courtes, ne sont pas comptés dans l'unité d'œuvre de la formation. Le panel réunit dix chambres de taille comparable ; ses repères sont des valeurs fictives, à usage pédagogique, données telles quelles. Il ne tient compte ni des services en ligne propres à chaque chambre ni du nombre de campus.

**C. Les doublons hérités de la fusion (compris dans le tableau A, en milliers d'euros)**

| Doublon | Ancienne chambre d'Arvelonne | Ancienne chambre de Tréfanges | Total |
|---|---|---|---|
| Licences et maintenance des logiciels de relation avec les entreprises A et B | 120 | 80 | 200 |
| Licences et maintenance des logiciels de gestion de la formation C et D | 180 | 120 | 300 |
| Hébergement dans deux salles, facturé séparément par l'ESN infogérante | 180 | 120 | 300 |

Selon la DSI, un seul logiciel ou un seul hébergement par fonction coûterait chaque année à peu près autant que le plus coûteux des deux actuels.

**D. Autres constats**

- **Des abonnements en ordre dispersé** : les directions ont souscrit, sans passer par la DSI, trois outils d'enquête en ligne, deux outils d'envoi de lettres d'information et deux outils de visioconférence, pour 90 k€ par an au total (compris dans les licences et abonnements) ; un seul outil par usage, souscrit pour toute la chambre, coûterait environ 40 k€ par an selon la DSI.
- **Des postes renouvelés tous les trois ans** : les achats de postes de travail atteignent 240 k€ par an (compris dans les matériels) ; un renouvellement tous les cinq ans les ramènerait à environ 150 k€ par an, selon la DSI.

Les montants sont des sommes rondes ; seules des additions simples sont attendues. Aucune règle comptable, aucune analyse d'écarts, aucune refacturation aux directions et aucun calcul de coûts complets des prestations ne sont attendus ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (DAMA International), 2e édition (2017), révisée en 2024 : référentiel de bonnes pratiques | il organise la gestion des données en onze domaines de connaissance autour de la gouvernance des données, dont la qualité, les données de référence, la sécurité, les métadonnées, l'entrepôt et l'informatique décisionnelle ; il distingue le propriétaire d'un ensemble de données, responsable métier, et son intendant, qui en suit la qualité au quotidien |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des dirigeants et des salariés des entreprises, des apprentis, des étudiants et des anciens élèves, des exposants et des visiteurs, des collaborateurs et des vacataires sont protégées ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes et tenues à jour, conservées le temps nécessaire à la finalité et protégées par des mesures de sécurité adaptées |
| Monétisation des données | autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? », 17 novembre 2025 | céder un droit de propriété sur ses données personnelles n'est pas possible dans le cadre légal actuel, et l'on ne renonce pas à ses droits sur ses données ; selon un sondage qu'elle présente, 35 % des personnes refusent de vendre leurs données, quel qu'en soit le prix |

### Travail à faire

Le futur logiciel unique de relation avec les entreprises doit reposer sur un modèle des données de l'accompagnement que les conseillers des deux sites valideront ; le bureau veut des résultats du CFA et de l'école fiables, alors que chaque campus calcule les siens à sa façon ; les fichiers de la chambre sont convoités et mal protégés ; les dépenses du SI dépassent les repères d'un panel de chambres, et les doublons de la fusion y pèsent encore. Mme Corinne VALMESSAC vous demande de modéliser, de traiter et de valoriser les données et d'analyser les coûts du SI. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Le modèle des données de l'accompagnement des entreprises (4 points)**

Après avoir distingué le modèle conceptuel et le modèle logique des données, établissez, à partir des règles de gestion de l'annexe 2.1, le modèle conceptuel des données de l'accompagnement des entreprises, puis traduisez-le en modèle logique (relationnel) en explicitant les règles de passage appliquées. Aucune requête et aucun modèle physique ne sont attendus.

**2.2 – Les indicateurs de résultats du CFA et de l'école (4,5 points)**

Après avoir présenté les étapes d'une chaîne de traitement des données, décrivez, à partir de l'annexe 2.2, celle qui produira chaque année le taux de réussite aux examens et le taux d'insertion à six mois : les sources à collecter, quatre défauts des données avec leur effet sur les taux et leur traitement, les définitions communes et la structuration des données, l'analyse et la restitution adaptées à chacun des trois publics. Proposez enfin un indicateur de la qualité de ces données, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul statistique et aucune requête ne sont attendus.

**2.3 – Les fichiers de la chambre, un patrimoine à protéger (2,5 points)**

Après avoir présenté les notions de valeur d'usage, de valeur d'échange et de risque attachées aux actifs numériques, appréciez, à partir de l'annexe 2.3, la valeur et les risques (perte, fuite, obsolescence) des trois fichiers de la chambre. Indiquez la réponse à faire à l'organisateur de salons, puis proposez trois mesures de protection de ce patrimoine. Aucune analyse juridique, aucune évaluation financière des fichiers et aucune règle comptable ne sont attendues.

**2.4 – Les coûts du système d'information par activité (2 points)**

Après avoir présenté les leviers d'une analyse fine des coûts du SI, analysez, à partir de l'annexe 2.4, les dépenses du SI par activité rapportées à leur unité d'œuvre et le poids des doublons hérités de la fusion. Proposez ensuite trois leviers d'optimisation, chiffrés par des additions simples, et un indicateur de suivi des coûts du SI, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune règle comptable, aucune analyse d'écarts, aucune refacturation et aucun calcul de coûts complets ne sont attendus.
