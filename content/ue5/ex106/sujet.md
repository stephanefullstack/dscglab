# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 106

**DOSSIER 1 – SITUER LE SYSTÈME D'INFORMATION DANS LA STRATÉGIE ET CONDUIRE SON ÉVOLUTION (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 36, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. Autocars ESTRALVE est une société à responsabilité limitée familiale fondée en 1961 par M. Léon ESTRALVE à Tarvenne, dans le centre de la France, où se trouve toujours son siège. Elle exploite 220 autocars depuis cinq dépôts. Ses activités sont de trois ordres : quatorze lignes régulières interurbaines et 160 circuits de transport scolaire exploités pour le compte de la région, dans le cadre de conventions qui courent jusqu'en 2031 ; le transport occasionnel et le tourisme (sorties scolaires, excursions, voyages de groupes) ; depuis 2026, un service de transport à la demande dans deux communautés de communes. En 2027, l'entreprise a transporté environ 3,2 millions de voyageurs sur ses lignes régulières et 9 000 élèves chaque jour d'école, réalisé un chiffre d'affaires de 38 M€ et employé 310 salariés, dont 250 conducteurs. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ESTRALVE 2032 », adopté par la gérante et le comité de direction en décembre 2027, fixe quatre objectifs. Le premier est de développer le transport à la demande et la vente en ligne du tourisme, sans dégrader la qualité du service rendu pour le compte de la région. Le deuxième est de fiabiliser l'exploitation : ponctualité, information des voyageurs et sécurité des élèves. Le troisième est de moderniser et de sécuriser le système d'information et les données, dont une partie est partagée avec la région. Le quatrième est de réduire l'empreinte environnementale de l'entreprise, celle de sa flotte comme celle de son numérique. Le système d'information comprend un logiciel d'exploitation en mode SaaS (planification des services, affectation des conducteurs et des autocars), un système d'aide à l'exploitation et d'information des voyageurs (SAE) qui géolocalise les autocars grâce à un boîtier embarqué, les valideurs du système billettique de la région installés à bord, un logiciel de gestion de l'atelier, un logiciel de paie et de gestion des temps, un progiciel de gestion intégré pour la comptabilité et la facturation, un site de réservation pour le tourisme, une messagerie et une bureautique en nuage. La direction des systèmes d'information compte sept personnes, au siège ; le réseau et les postes de travail sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 1,5 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la gérante, Mme Clarisse ESTRALVE, petite-fille du fondateur ; le directeur de l'exploitation est M. Patrice ORBEZAC. La gérante vous confie trois travaux : situer le système d'information dans la stratégie et conduire son évolution (dossier 1) ; organiser et analyser les données et maîtriser les coûts du système d'information (dossier 2) ; contrôler, sécuriser et rendre plus sobre le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'Autocars ESTRALVE et chiffres clés

Autocars ESTRALVE est une société à responsabilité limitée familiale, fondée en 1961 par M. Léon ESTRALVE à Tarvenne, ville du centre de la France où se trouvent son siège et son premier dépôt. Son capital est détenu par la famille ESTRALVE. La société est dirigée par sa gérante, Mme Clarisse ESTRALVE, petite-fille du fondateur, qui réunit un comité de direction ; le directeur de l'exploitation est M. Patrice ORBEZAC. L'exercice coïncide avec l'année civile : l'exercice 2027, clos le 31 décembre 2027, est le dernier exercice clos.

**Les activités**

| Activité | Contenu |
|---|---|
| Lignes régulières et transport scolaire, pour le compte de la région | quatorze lignes régulières interurbaines et 160 circuits de transport scolaire, exploités dans le cadre de conventions avec la région qui courent jusqu'en 2031 |
| Transport occasionnel et tourisme | sorties scolaires, excursions, voyages de groupes |
| Transport à la demande | service exploité depuis 2026 dans deux communautés de communes |

**L'entreprise en chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Voyageurs transportés sur les lignes régulières | environ 3,2 millions |
| Élèves transportés chaque jour d'école | 9 000 |
| Chiffre d'affaires | 38 M€ |
| Salariés | 310, dont 250 conducteurs |
| Autocars | 220 |
| Dépôts | 5, dont celui de Tarvenne |
| Direction des systèmes d'information | 7 personnes, au siège |
| Dépenses du système d'information | environ 1,5 M€ |

**Le système d'information en quelques lignes**

- **Logiciel d'exploitation en mode SaaS** : planification des services, affectation des conducteurs et des autocars.
- **Système d'aide à l'exploitation et d'information des voyageurs (SAE)** : il géolocalise les autocars grâce à un boîtier embarqué.
- **Valideurs du système billettique de la région**, installés à bord : le système billettique appartient à la région ; Autocars ESTRALVE en reçoit les données de validation.
- **Logiciel de gestion de l'atelier**, **logiciel de paie et de gestion des temps**, **progiciel de gestion intégré (PGI)** pour la comptabilité et la facturation.
- **Site de réservation pour le tourisme**, **messagerie et bureautique en nuage**.
- Le réseau et les postes de travail sont confiés à une entreprise de services du numérique (ESN).

**Le plan « ESTRALVE 2032 » (décembre 2027)**

1. Développer le transport à la demande et la vente en ligne du tourisme, sans dégrader la qualité du service rendu pour le compte de la région.
2. Fiabiliser l'exploitation : ponctualité, information des voyageurs et sécurité des élèves.
3. Moderniser et sécuriser le système d'information et les données, dont une partie est partagée avec la région.
4. Réduire l'empreinte environnementale de l'entreprise, celle de sa flotte comme celle de son numérique.

### ANNEXE 1.2 – Les activités et deux technologies repérées (description des activités et note de M. Rodolphe VIRANDEAU, responsable commercial du tourisme et du transport à la demande, février 2028)

**A. Les activités d'Autocars ESTRALVE**

| Activité | Description | Part du chiffre d'affaires 2027 |
|---|---|---|
| Transport scolaire | 160 circuits pour le compte de la région, matin et soir, les jours d'école ; la région inscrit les élèves et rémunère l'entreprise selon les kilomètres parcourus | 45 % |
| Lignes régulières | quatorze lignes interurbaines pour le compte de la région ; les recettes des titres, y compris les tickets vendus à bord, reviennent à la région, qui rémunère l'entreprise selon les kilomètres parcourus | 30 % |
| Transport occasionnel et tourisme | sorties scolaires, excursions et voyages de groupes ; devis et réservations sur le site de réservation, par téléphone ou par courriel ; paiement par virement | 20 % |
| Transport à la demande | réservation par téléphone au standard du siège, la veille avant 17 h ; les deux communautés de communes paient l'entreprise à l'heure de service ; environ 25 000 voyages en 2027 ; une demande sur cinq refusée faute de place sur le créneau demandé | 5 % |

Les activités sont réalisées par les services suivants :
- **Préparation de l'offre et des services** (au siège) : construction des horaires, des circuits et des services de conducteurs dans le logiciel d'exploitation ; devis du tourisme.
- **Conduite et exploitation** (cinq dépôts et poste de commandement au siège) : prise de service, conduite, vente des tickets à bord, régulation du trafic depuis la console du SAE, traitement des incidents.
- **Information et vente** : standard téléphonique du siège, site de réservation du tourisme, écrans d'information des voyageurs aux principaux arrêts, alimentés par le SAE.
- **Maintenance des autocars** : ateliers des dépôts, logiciel de gestion de l'atelier.
- **Achats** de véhicules et d'énergie (gazole, biocarburant, électricité des premiers autocars électriques).
- **Ressources humaines et formation des conducteurs** : recrutement, formation, paie et gestion des temps.
- **Système d'information** : direction des systèmes d'information et ESN.
- **Finance** : comptabilité, facturation à la région et aux clients, PGI.

**B. Note de M. Rodolphe VIRANDEAU : deux technologies repérées**

1. **La réservation du transport à la demande par application.** Un éditeur propose une application de réservation pour téléphone : le voyageur réserve jusqu'à une heure avant son départ ; un algorithme regroupe les demandes et calcule les tournées des véhicules en temps réel. L'éditeur la loue en marque blanche, au nom d'ESTRALVE, et la facture à chaque voyage réservé. Une plateforme de mobilité active dans un département voisin propose aussi aux communautés de communes de gérer elle-même les réservations avec sa propre application, puis de confier les tournées au transporteur de leur choix.
2. **Le paiement par carte bancaire sans contact à bord.** Aujourd'hui, 15 % des voyages des lignes régulières sont payés au conducteur, en espèces, par un ticket unitaire ; les autres voyageurs valident un titre de la région. Un valideur acceptant la carte bancaire sans contact permettrait de payer en présentant sa carte ou son téléphone. Chaque conducteur des lignes régulières passe environ 30 minutes par jour à compter et déposer sa caisse. La région a annoncé qu'elle étudierait en 2029 le paiement sans contact sur l'ensemble de son réseau.

**C. Les questions de la gérante, Mme Clarisse ESTRALVE**

« Avant d'investir, je veux savoir ce que ces deux technologies changent pour nous. Qui portera le risque commercial ? Qui gardera la relation avec le voyageur ? Quels revenus nouveaux pouvons-nous en attendre ? Et quelle sera notre place face à la région ? »

### ANNEXE 1.3 – Où en est le numérique d'ESTRALVE ? (constats recueillis par la direction des systèmes d'information et grille de maturité, février 2028)

**A. Constats par domaine**

| Domaine | Constats |
|---|---|
| Exploitation | les services sont planifiés dans le logiciel d'exploitation, selon les mêmes règles dans les cinq dépôts ; les conducteurs remplissent à la main environ 5 500 feuilles de route par mois ; les heures sont ressaisies dans le logiciel de paie par deux agents ; la ponctualité n'est suivie régulièrement sur aucune ligne |
| Relation avec les voyageurs et les familles | le site de réservation du tourisme n'offre pas de paiement en ligne (devis par courriel, paiement par virement) ; le transport à la demande se réserve uniquement par téléphone ; les familles et les voyageurs s'informent des retards en appelant le standard ; aucune information en temps réel n'est disponible sur téléphone |
| Fonctions support | le PGI, la paie et le logiciel de l'atelier ont chacun leur propre liste des conducteurs ou des autocars ; la facturation mensuelle à la région est préparée dans un tableur, puis ressaisie dans le PGI ; seule la paie dispose de procédures écrites |
| Données | aucun indicateur n'est partagé entre les services ; chacun calcule ses chiffres dans ses tableurs, qui ne concordent pas ; les données de validation reçues de la région chaque mois sont peu exploitées |
| Sécurité | les sauvegardes des serveurs du siège sont faites chaque nuit mais n'ont jamais été testées ; aucune politique de sécurité n'est écrite ; personne n'est désigné pour la sécurité |

**B. Grille de maturité (inspirée des niveaux de maturité de CMMI)**

| Niveau | Intitulé | Description |
|---|---|---|
| 1 | Initial | pratiques improvisées, qui dépendent des personnes ; rien n'est écrit ; résultats imprévisibles |
| 2 | Reproductible | pratiques répétées de la même façon par une équipe ou un site, mais peu documentées ; outils non reliés entre eux |
| 3 | Défini | processus décrits et communs à toute l'entreprise ; rôles fixés ; outils reliés |
| 4 | Maîtrisé | processus mesurés par des indicateurs partagés et pilotés à partir de ces mesures |
| 5 | Optimisé | amélioration continue fondée sur la mesure et sur l'innovation |

**C. Propositions de l'ESN et position de la gérante**

L'ESN qui gère le réseau et les postes propose une évaluation de la maturité numérique en quatre semaines et évoque deux référentiels : CMMI, dont la grille ci-dessus reprend l'esprit, et COBIT 2019, qui évalue la capacité des processus du système d'information sur une échelle de 0 à 5. Mme Clarisse ESTRALVE : « Je ne veux ni certificat ni rapport de cent pages. Je veux savoir où nous en sommes et par quoi commencer pour réussir “ESTRALVE 2032”. »

### ANNEXE 1.4 – Le transport scolaire, de l'inscription à la montée dans l'autocar (description de Mme Ludivine ESCOUBRAC, responsable du transport scolaire, et projet d'assistant, janvier 2028)

**A. Les étapes du processus**

| N° | Étape | Acteur | Support ou outil |
|---|---|---|---|
| 1 | Inscription de l'élève (adresse, établissement, arrêt souhaité) | famille | portail d'inscription de la région, de mai à juillet |
| 2 | Transmission des inscriptions | région | fichier de tableur envoyé par courriel à la mi-juillet ; inscriptions tardives envoyées ensuite par courriels successifs |
| 3 | Affectation de chaque élève à un circuit et à un arrêt | service du transport scolaire (deux personnes) | un tableur de 160 onglets, un par circuit |
| 4 | Retour des affectations à la région et édition des cartes de transport | service du transport scolaire, puis région | tableur envoyé par courriel ; cartes éditées et envoyées aux familles par la région |
| 5 | Préparation des listes d'élèves par circuit | service du transport scolaire | listes imprimées et remises aux conducteurs fin août, corrigées ensuite à la main |
| 6 | Contrôle à la montée | conducteur | liste papier cochée ; les valideurs de la région lisent les cartes, mais leurs données ne parviennent à l'entreprise qu'en fin de mois |
| 7 | Information des familles (retards, perturbations, questions) | standard du siège | téléphone |

**B. La rentrée 2027**

- Le fichier de la région, reçu le 18 juillet 2027, comptait 9 600 lignes, dont environ 400 doublons (même élève inscrit deux fois) ; environ 700 inscriptions sont arrivées après le 15 août.
- La rentrée a eu lieu le 1er septembre 2027 ; les affectations n'ont été terminées que le 22 septembre.
- Environ 1 500 cartes de transport n'étaient pas parvenues aux familles le jour de la rentrée.
- Pendant la première semaine, environ 300 élèves par jour sont montés sans figurer sur la liste de leur circuit ; les conducteurs les ont acceptés à bord.
- En septembre 2027, le standard a reçu environ 4 000 appels de familles, dont 60 % pour demander « où est le car ? ». Le SAE connaît pourtant à tout moment la position de chaque autocar.
- Mme ESCOUBRAC : « En septembre, nous passons nos journées à recopier des lignes de tableur et à répondre au téléphone. Personne ne sait exactement qui est dans quel car. »

**C. Le projet d'assistant de DIALVÈNE**

L'éditeur DIALVÈNE propose un assistant conversationnel d'intelligence artificielle générative, accessible aux familles par messagerie (SMS et application de messagerie). L'assistant comprend les questions rédigées librement et y répond en langage naturel. Il repose sur un grand modèle de langage, entraîné par son fournisseur sur de très grands volumes de textes ; DIALVÈNE le relierait aux horaires et aux circuits du logiciel d'exploitation et à la position des autocars transmise par le SAE. Lors d'un essai chez un autre transporteur, 92 % des réponses ont été jugées exactes ; certaines réponses erronées annonçaient un horaire de passage qui n'existait pas. L'offre est facturée par abonnement mensuel.

À ne pas confondre : l'algorithme du transport à la demande de l'annexe 1.2 calcule des tournées ; il ne rédige aucun texte.

### ANNEXE 1.5 – Le projet de contrat du futur SAE (extraits du projet de contrat de MOBIRANDE Systèmes et note de Mme Sylvaine CORDELAIS, directrice administrative et financière, mars 2028)

**A. Extraits du projet de contrat**

| Clause | Contenu |
|---|---|
| Objet | fourniture en service du SAE : logiciel de régulation, boîtiers embarqués dans les 220 autocars, information des voyageurs, assistance |
| Durée | sept ans à compter de la mise en service, prévue le 1er janvier 2029, soit jusqu'au 31 décembre 2035 ; renouvellement par tacite reconduction par périodes de trois ans, sauf dénonciation au moins douze mois avant l'échéance |
| Prix | 100 € par autocar et par mois, soit 264 k€ par an pour 220 autocars ; prix révisable chaque année selon la grille tarifaire de l'éditeur alors en vigueur, sans plafond |
| Boîtiers embarqués | propriété de l'éditeur, qui les retire en fin de contrat |
| Données | données de géolocalisation et historiques des parcours hébergés par l'éditeur ; en fin de contrat, restitution « sur devis », format non précisé |
| Disponibilité et assistance | l'éditeur fait « au mieux » pour assurer la disponibilité du service ; assistance du lundi au vendredi, de 8 h à 18 h ; aucune pénalité |
| Responsabilité | responsabilité de l'éditeur plafonnée à un mois de redevance, soit environ 22 k€ |
| Évolutions | les évolutions demandées par le client ou par un tiers, y compris par la région, sont réalisées sur devis, sans engagement de délai |
| Offre | remise de 10 % sur la première année si le contrat est signé avant le 30 juin 2028 |

**B. Note de Mme Sylvaine CORDELAIS, directrice administrative et financière**

- **Le contexte** : le SAE actuel, installé en 2015, arrive en fin de vie ; son éditeur cessera de le maintenir le 31 décembre 2028. Il accepte de prolonger la maintenance jusqu'au 30 juin 2029, moyennant un supplément de 30 % sur sa redevance. Après démonstration, la gérante a retenu MOBIRANDE Systèmes : il n'y a pas de choix de prestataire à refaire.
- **L'exploitation** : les autocars circulent sept jours sur sept, de 5 h 30 à 21 h 30. M. Patrice ORBEZAC rappelle que, sans SAE, le poste de commandement ne voit plus les autocars et que les écrans d'information des voyageurs s'éteignent.
- **La région** : elle a annoncé pour 2029 un nouveau format d'échange des données d'information des voyageurs en temps réel, que les SAE de tous ses transporteurs devront respecter. Les conventions avec la région courent jusqu'en 2031 ; personne ne sait si l'entreprise exploitera encore ces lignes et ces circuits après cette date.
- **Les positions** : M. Rodolphe VIRANDEAU pense qu'« il faut signer avant le 30 juin pour la remise ». Mme CORDELAIS : « Le prix est correct, mais je ne signe pas un contrat de sept ans sans savoir ce qui se passe si cela tourne mal. » Aucune analyse juridique n'est demandée.

### ANNEXE 1.6 – Les consignes des régulateurs et des conducteurs (note de M. Yannick BRAMESTIN, chef du poste de commandement, et témoignages, février 2028)

**A. Note du chef du poste de commandement**

- **L'organisation** : quatre régulateurs se relaient au poste de commandement du siège, ouvert sept jours sur sept, de 5 h à 22 h. Ils suivent les autocars sur la console du SAE, ouverte en permanence, et envoient des messages courts au pupitre des conducteurs.
- **Les consignes** : environ 400 consignes sont en vigueur (déviations, travaux, arrêts provisoires, conduite à tenir en cas d'incident, procédures d'urgence). Elles sont rangées pour 60 % dans des classeurs du poste de commandement, pour 25 % dans des courriels et pour 15 % dans un dossier partagé ; certaines existent en plusieurs versions, sans date de fin de validité.
- **Les fiches de ligne** : 174 fiches papier (une par ligne et par circuit) décrivent l'itinéraire, les arrêts et les points difficiles. Elles sont refaites à chaque rentrée et corrigées à la main en cours d'année. En 2027, une quarantaine de déviations ont été mal suivies : arrêts provisoires manqués, itinéraires erronés.
- **Les personnes** : les deux régulateurs les plus anciens, M. Gérard TALUSSON et Mme Josiane PERCHERAY, connaissent les déviations habituelles, les conducteurs et les points sensibles de chaque circuit ; M. TALUSSON partira à la retraite en juin 2029. Chaque été, environ 40 conducteurs nouveaux ou intérimaires arrivent pour le tourisme et les remplacements.
- **Les outils** : l'intranet, ouvert avec la bureautique en nuage, est consulté chaque mois par moins d'un salarié sur cinq ; chaque conducteur dispose d'un téléphone professionnel ; des tablettes dans les autocars sont à l'étude, sans décision à ce jour. La gestion des compétences n'est pas à traiter.

**B. Témoignages**

- **M. Gérard TALUSSON, régulateur** : « Quand la route de la vallée est coupée, je sais quels arrêts on peut encore desservir et quels conducteurs connaissent le détour. Ce n'est écrit nulle part. »
- **Mme Josiane PERCHERAY, régulatrice** : « Pour une consigne, je cherche dans le classeur, dans mes courriels et dans le dossier partagé. À 6 h, avec trois autocars en retard, je n'ai pas le temps. »
- **Un conducteur intérimaire de l'été 2027** : « On m'a donné la fiche de ligne de l'an dernier : l'arrêt provisoire n'y figurait pas. »

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Chaîne de valeur | modèle de M. E. Porter (1985) | l'activité se décompose en activités principales, qui créent directement la valeur pour le client, et en activités de soutien ; pour chaque activité, le système d'information peut automatiser (gain de productivité), informer (pilotage) ou transformer (nouveau service, nouveau modèle) |
| Modèle économique | notion de cours | manière dont une organisation crée de la valeur pour ses clients et en retire des revenus : activités, offre, sources de revenus, relation avec le client, partenaires |
| Maturité numérique | notion de cours | évaluation, par domaine, du niveau atteint sur une échelle de niveaux différenciés, fondée sur des preuves, pour fixer une cible et des priorités ; CMMI (CMMI Institute, ISACA) décrit cinq niveaux de maturité ; COBIT 2019 (ISACA), référentiel de gouvernance et de management du système d'information, évalue la capacité des processus de 0 à 5 ; aucun de ces référentiels n'est une norme |
| Processus et urbanisation | notions de cours | un processus est un enchaînement d'activités, déclenché par un événement, qui produit un résultat pour un client ; l'urbanisation organise le système d'information en blocs reliés par des échanges maîtrisés : une donnée de référence a un seul propriétaire, elle est saisie une seule fois, les échanges passent par des interfaces plutôt que par des ressaisies |
| Intelligence artificielle générative | notion de cours | famille de l'apprentissage automatique qui produit des contenus nouveaux (textes, images) à partir d'un modèle entraîné sur de très grands volumes de données ; ses réponses sont plausibles mais non garanties exactes ; l'apprentissage automatique « classique » prédit ou classe à partir de données |
| Règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 | en vigueur, application échelonnée | depuis le 2 août 2026, les personnes qui échangent avec un système d'IA doivent en être informées ; les organisations qui utilisent l'IA doivent assurer à leur personnel un niveau suffisant de maîtrise de l'IA |
| Règlement (UE) 2016/679 (RGPD) | applicable depuis le 25/05/2018 | protège les données personnelles, dont celles des élèves mineurs et de leurs familles, des voyageurs et des conducteurs géolocalisés avec leur autocar ; seules les données nécessaires à la finalité poursuivie sont collectées |
| Contrats informatiques et négociation | notions de cours | clauses à négocier : durée et sortie, prix et son évolution, niveaux de service mesurables et pénalités, responsabilité, réversibilité (restitution des données dans un format exploitable, assistance au changement), évolutions ; préparer une négociation : objectifs, concessions possibles, points de rupture et solution de repli |
| Gestion des connaissances | notions de cours | connaissances tacites (savoir-faire des personnes) et explicites (formalisées) ; un dispositif de gestion des connaissances combine outils, processus et culture du partage ; outils : gestion électronique des documents (GED), base de connaissances, wiki, forums, intranet, intégrés au travail quotidien et aux autres applications |

### Travail à faire

La gérante veut savoir ce que deux technologies changent pour l'entreprise et par quoi commencer pour moderniser le numérique d'ESTRALVE. La rentrée scolaire de 2027 a révélé les faiblesses du processus du transport scolaire, au moment où un éditeur propose un assistant d'intelligence artificielle générative pour répondre aux familles. Le contrat du futur SAE doit être négocié en quelques mois, et les consignes du poste de commandement reposent sur des classeurs et sur la mémoire de deux régulateurs. Mme Clarisse ESTRALVE vous demande de situer le système d'information dans la stratégie et de conduire son évolution. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – La chaîne de valeur d'Autocars ESTRALVE et le rôle du système d'information (1,5 point)**

Après avoir présenté le modèle de la chaîne de valeur, appliquez-le, à partir de l'annexe 1.2, à Autocars ESTRALVE (activités principales et activités de soutien), puis situez, pour trois activités, le rôle que le système d'information y joue aujourd'hui. Aucune analyse stratégique générale du secteur ni de la concurrence n'est demandée.

**1.2 – L'impact de deux technologies sur le modèle économique (2 points)**

Analysez, à partir de l'annexe 1.2, l'impact des deux technologies repérées, la réservation du transport à la demande par application et le paiement par carte bancaire sans contact à bord, sur le modèle économique d'Autocars ESTRALVE : pour chacune, ses effets sur les activités, sur les revenus et sur la relation avec les voyageurs et avec la région, puis une opportunité et une limite. Aucun calcul et aucune analyse juridique ne sont demandés.

**1.3 – L'évaluation de la maturité numérique (2,5 points)**

Présentez la démarche d'évaluation de la maturité numérique que vous conduiriez à Autocars ESTRALVE : le référentiel que vous retenez entre les deux évoqués dans l'annexe 1.3, avec sa justification, les acteurs, les preuves recherchées et la restitution des résultats. Situez ensuite, à partir des constats et de la grille de l'annexe 1.3, deux domaines sur la grille et proposez deux priorités pour « ESTRALVE 2032 ». Aucune démarche de certification n'est attendue.

**1.4 – Le processus du transport scolaire et le rôle de l'architecture du système d'information (1,5 point)**

Analysez, à partir de l'annexe 1.4, trois dysfonctionnements du processus du transport scolaire, de l'inscription à la montée dans l'autocar, puis montrez le rôle que l'architecture du système d'information (référentiel commun des élèves et des circuits, échanges avec la région, outil de contrôle à bord) peut jouer dans sa rationalisation. Aucun schéma technique n'est demandé.

**1.5 – L'assistant d'intelligence artificielle générative pour les familles (1 point)**

Expliquez, à partir de l'annexe 1.4, le fonctionnement de l'assistant proposé par DIALVÈNE (données d'apprentissage du modèle et données du cas, production de la réponse, risque de réponse erronée), puis indiquez deux usages pertinents pour Autocars ESTRALVE et une condition de leur mise en œuvre.

**1.6 – Les risques et la négociation du contrat du futur SAE (2,5 points)**

Identifiez, à partir de l'annexe 1.5, quatre risques du projet de contrat de MOBIRANDE Systèmes ; évaluez la gravité de chacun et indiquez votre position de négociation (exigence et concession possible). Précisez ensuite la solution de repli en cas d'échec de la négociation. Aucune analyse juridique n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.7 – Les outils de gestion des connaissances du poste de commandement (2 points)**

Après avoir rappelé ce qui distingue la gestion des connaissances d'un simple outil documentaire, proposez, à partir de l'annexe 1.6, l'intégration de trois outils de gestion des connaissances dans l'environnement du système d'information d'Autocars ESTRALVE (SAE, intranet, téléphones professionnels et, le cas échéant, tablettes, messagerie), en précisant pour chacun ses utilisateurs, son point d'accès et son lien avec les autres applications. Aucun produit du marché n'est à nommer.
