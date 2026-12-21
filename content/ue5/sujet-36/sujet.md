# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 36

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | SITUER LE SYSTÈME D'INFORMATION DANS LA STRATÉGIE ET CONDUIRE SON ÉVOLUTION | 13 points | 59 min |
| DOSSIER 2 | ORGANISER ET ANALYSER LES DONNÉES ET MAÎTRISER LES COÛTS DU SYSTÈME D'INFORMATION | 13 points | 58 min |
| DOSSIER 3 | CONTRÔLER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 17 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation d'Autocars ESTRALVE et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Les activités et deux technologies repérées (description des activités et note de M. Rodolphe VIRANDEAU, responsable commercial du tourisme et du transport à la demande, février 2028) |
|  | Annexe 1.3 | Où en est le numérique d'ESTRALVE ? (constats recueillis par la direction des systèmes d'information et grille de maturité, février 2028) |
|  | Annexe 1.4 | Le transport scolaire, de l'inscription à la montée dans l'autocar (description de Mme Ludivine ESCOUBRAC, responsable du transport scolaire, et projet d'assistant, janvier 2028) |
|  | Annexe 1.5 | Le projet de contrat du futur SAE (extraits du projet de contrat de MOBIRANDE Systèmes et note de Mme Sylvaine CORDELAIS, directrice administrative et financière, mars 2028) |
|  | Annexe 1.6 | Les consignes des régulateurs et des conducteurs (note de M. Yannick BRAMESTIN, chef du poste de commandement, et témoignages, février 2028) |
|  | Annexe 1.7 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les données de l'offre (note de Mme Armelle DOUVRESSAC, responsable des méthodes d'exploitation, janvier 2028) |
|  | Annexe 2.2 | Fréquentation et ponctualité (extraits des données de 2027 et note de Mme Sylvaine CORDELAIS, directrice administrative et financière, février 2028) |
|  | Annexe 2.3 | La géolocalisation et l'hébergement du futur SAE (note de MOBIRANDE Systèmes, éditeur du futur SAE, et exigences de la région, février 2028) |
|  | Annexe 2.4 | Équiper les conducteurs (tableau de la direction des systèmes d'information et de la direction administrative et financière, et argumentaire de QUENDRALE Mobilité, mars 2028) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'audit annoncé par la région (courrier de la direction des transports de la région, février 2028, et note de la gérante, mars 2028) |
|  | Annexe 3.2 | Les incidents de 2027 (registre des incidents tenu par la direction des systèmes d'information) |
|  | Annexe 3.3 | Les comptes et les accès (état des lieux de la direction des systèmes d'information, février 2028) |
|  | Annexe 3.4 | Mesurer l'empreinte du numérique (note de M. Grégoire VANDELLOT, responsable qualité-sécurité-environnement, mars 2028) |
|  | Annexe 3.5 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – SITUER LE SYSTÈME D'INFORMATION DANS LA STRATÉGIE ET CONDUIRE SON ÉVOLUTION (13 points)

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

---

## DOSSIER 2 – ORGANISER ET ANALYSER LES DONNÉES ET MAÎTRISER LES COÛTS DU SYSTÈME D'INFORMATION (13 points)

### ANNEXE 2.1 – Les données de l'offre (note de Mme Armelle DOUVRESSAC, responsable des méthodes d'exploitation, janvier 2028)

**A. Où sont décrites les données de l'offre**

| Donnée | Logiciel d'exploitation | SAE | Site de réservation du tourisme | Tableur des circuits scolaires | Région |
|---|---|---|---|---|---|
| Lignes et horaires | créés par le service des méthodes : 14 lignes, environ 1 200 modifications d'horaires par an | ressaisis à la main par le poste de commandement après chaque modification | — | — | fiches horaires publiées par la région, à partir de fichiers de tableur envoyés par courriel |
| Arrêts | 1 900 arrêts, avec un code interne | 2 100 arrêts, avec un code propre au SAE et leur position | points de prise en charge des groupes, en texte libre | arrêts décrits en texte libre (« devant la boulangerie ») | 1 850 arrêts, avec un code de la région, utilisé dans les données de validation et l'information des voyageurs |
| Circuits scolaires | 160 itinéraires | ressaisis à la main | — | élèves et horaires de passage par arrêt, tenus par le service du transport scolaire | inscriptions des élèves |
| Autocars | 220, par immatriculation | par numéro de boîtier | catégories d'autocars proposées aux groupes | — | — |

Le logiciel de gestion de l'atelier désigne en outre chaque autocar par un numéro de parc.

**B. Un même arrêt dans chaque outil**

| Outil | Désignation de l'arrêt « Collège » de la ligne 6 |
|---|---|
| Logiciel d'exploitation | « COLL-L6 » |
| SAE | arrêt n° 2215 |
| Tableur des circuits scolaires | « parking du collège » (circuits 41 et 42) |
| Région | code régional « R06-0412 » |

**C. Faits relevés en 2027**

- **L'arrêt déplacé** : en octobre 2027, l'arrêt « Collège » a été déplacé de 300 mètres pour six semaines de travaux. Le poste de commandement l'a modifié dans le SAE, mais ni dans le logiciel d'exploitation ni dans le tableur des circuits, et personne n'a prévenu la région : son information des voyageurs a annoncé l'ancien arrêt pendant toute la durée des travaux.
- **Les horaires de la rentrée** : les horaires de trois lignes ont été modifiés en septembre 2027 dans le logiciel d'exploitation, puis dans le SAE. Le fichier envoyé par courriel à la région n'a été pris en compte qu'en novembre : pendant deux mois, les fiches horaires publiées par la région ne correspondaient pas aux passages réels.
- **Les codes d'arrêts** : environ 250 arrêts du SAE n'ont pas d'équivalent connu parmi les codes de la région. Une table de correspondance est tenue à la main dans un tableur ; elle n'a pas été mise à jour depuis 2025.
- **Les autocars** : douze autocars du tourisme, utilisés en remplacement sur les lignes, ne sont pas connus du SAE.
- **Les responsabilités** : le service des méthodes crée les lignes et les horaires, le poste de commandement les arrêts provisoires, le service du transport scolaire les circuits, l'atelier les autocars, le service commercial les points de prise en charge du tourisme. Personne ne répond des arrêts dans leur ensemble.

**D. La demande de la région (courrier de décembre 2027)**

À partir de janvier 2029, la région demande à chacun de ses transporteurs **un fichier unique de son offre** (lignes, arrêts désignés par les codes de la région, horaires, circuits scolaires), chaque trimestre et à chaque modification, dans le format d'échange qu'elle publie. Elle rejettera tout fichier qui comporterait un arrêt inconnu de son référentiel. Aucun détail technique des échanges n'est à traiter.

### ANNEXE 2.2 – Fréquentation et ponctualité (extraits des données de 2027 et note de Mme Sylvaine CORDELAIS, directrice administrative et financière, février 2028)

**A. Note de la directrice administrative et financière**

- **Les sources** :
  - les **données de validation** sont envoyées chaque mois par la région, sous la forme d'un fichier comportant une ligne par validation (date, heure, valideur, ligne, code régional de l'arrêt, type de titre). Les voyageurs qui achètent un ticket au conducteur et ceux qui ne valident pas n'y figurent pas : environ 15 % des voyageurs paient un ticket au conducteur, et une partie des abonnés ne valide pas. Selon les comptages, environ trois voyages sur quatre donnent lieu à une validation (2,4 millions de validations pour environ 3,2 millions de voyageurs), mais cette part varie fortement d'une ligne à l'autre ;
  - les **comptages manuels** sont réalisés chaque année, un jour de semaine de novembre, par des agents qui comptent les montées sur chaque course ; l'estimation de 3,2 millions de voyageurs de l'annexe 1.1 en est tirée ;
  - les **données de ponctualité** sont calculées par le SAE à partir de la position des autocars. Dans les dépôts de Tarvenne et B, le retard est mesuré au départ du terminus ; dans les dépôts C, D et E, à chaque arrêt. Une course est comptée « à l'heure » si son retard est inférieur à 5 minutes dans le rapport annuel remis à la région, à 3 minutes dans l'étude de ponctualité que l'exploitation a fait réaliser en 2026. Les avances ne sont comptées nulle part.
- **Les défauts relevés** :
  - environ 6 % des validations n'ont pas d'arrêt identifié, et 15 % au dépôt D : le valideur ne reçoit pas la position de l'autocar quand le boîtier du SAE est inactif ;
  - une quinzaine d'autocars roulent certains jours sans boîtier actif (pannes, autocars du tourisme utilisés en remplacement) : leurs courses n'ont aucune mesure de ponctualité ;
  - en mars et en avril 2027, après un incident de transmission, la région a envoyé deux fois environ 30 000 validations ; ces doublons n'ont jamais été retirés ;
  - au dépôt D, de juillet à octobre 2027, des autocars du tourisme sans valideur ont remplacé plusieurs autocars de la ligne 13 : les voyageurs ont alors acheté leur ticket au conducteur.
- **La question de la gérante** : « Faut-il réduire l'offre des quatre lignes les moins fréquentées et renforcer le transport à la demande ? » L'offre des lignes est décidée par la région. Une analyse doit être présentée au comité de suivi de la convention, qui réunira la région et l'entreprise en juin 2028 ; aucune négociation avec la région n'est à analyser.
- **Le transport à la demande** : il existe dans les communautés de communes A et B. Les lignes 13 et 14 desservent la communauté de communes A ; les lignes 11 et 12, des communes où il n'existe pas. En 2027, il a assuré environ 25 000 voyages ; une demande sur cinq a été refusée faute de place. Ses véhicules comptent huit places ; un autocar de ligne, 55 places.
- **Le classeur de suivi des lignes** : chaque mois, le contrôleur de gestion fusionne à la main quatre extractions (validations de la région, tickets vendus à bord relevés par la comptabilité, kilomètres réalisés du logiciel d'exploitation, réservations du transport à la demande tenues dans un tableur du standard), ce qui lui prend trois jours. Les lignes et les arrêts sont rapprochés grâce à la table de correspondance de l'annexe 2.1. Les calculs reposent sur des macros écrites par un salarié parti en 2025, que personne ne sait modifier. Les graphiques sont recopiés dans la présentation mensuelle du comité de direction ; rien ne se met à jour automatiquement. En janvier 2028, quatre versions du classeur circulaient par courriel, avec des totaux différents. Les chefs de dépôt ne reçoivent aucun chiffre.

**B. Tableau 1 – Fréquentation et ponctualité des quatorze lignes en 2027**

| Ligne | Dépôt | Validations 2027 (milliers) | Part des validations | Évolution des validations 2025-2027 | Part des kilomètres de l'offre | Validations par course | Ponctualité (retard de moins de 5 min) | Courses sans mesure de ponctualité |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Tarvenne | 432 | 18 % | + 4 % | 14 % | 34 | 94 % | 2 % |
| 2 | Tarvenne | 360 | 15 % | + 6 % | 12 % | 33 | 93 % | 2 % |
| 3 | B | 288 | 12 % | + 2 % | 10 % | 32 | 92 % | 3 % |
| 4 | C | 240 | 10 % | + 3 % | 9 % | 30 | 81 % | 4 % |
| 5 | B | 216 | 9 % | 0 % | 8 % | 30 | 93 % | 3 % |
| 6 | C | 192 | 8 % | − 2 % | 7 % | 30 | 80 % | 5 % |
| 7 | D | 168 | 7 % | + 5 % | 7 % | 26 | 84 % | 10 % |
| 8 | E | 144 | 6 % | + 1 % | 6 % | 26 | 82 % | 4 % |
| 9 | Tarvenne | 120 | 5 % | − 3 % | 6 % | 22 | 95 % | 2 % |
| 10 | E | 96 | 4 % | − 1 % | 5 % | 21 | 83 % | 5 % |
| 11 | B | 48 | 2 % | + 20 % | 4 % | 12 | 92 % | 3 % |
| 12 | C | 48 | 2 % | − 10 % | 4 % | 11 | 78 % | 5 % |
| 13 | D | 24 | 1 % | − 20 % | 5 % | 5 | 86 % | 25 % |
| 14 | E | 24 | 1 % | 0 % | 3 % | 9 | 85 % | 4 % |
| **Ensemble** | | **2 400** | **100 %** | **+ 2 %** | **100 %** | **26** | **88 %** | **5 %** |

Les validations comprennent les doublons de mars et d'avril 2027 ; la ponctualité est calculée sur les seules courses mesurées.

**C. Tableau 2 – Les quatre lignes les moins fréquentées, par tranche horaire (2027)**

| Tranche horaire | Ligne 11 : part des validations | Ligne 11 : validations par course | Ligne 12 : part | Ligne 12 : par course | Ligne 13 : part | Ligne 13 : par course | Ligne 14 : part | Ligne 14 : par course |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pointe du matin (6 h - 9 h) | 40 % | 22 | 35 % | 20 | 35 % | 9 | 45 % | 18 |
| Journée (9 h - 16 h) | 20 % | 7 | 25 % | 8 | 25 % | 3 | 15 % | 4 |
| Pointe du soir (16 h - 19 h) | 30 % | 18 | 30 % | 16 | 30 % | 8 | 35 % | 14 |
| Soirée, samedi et dimanche | 10 % | 5 | 10 % | 4 | 10 % | 2 | 5 % | 2 |
| **Ensemble** | **100 %** | **12** | **100 %** | **11** | **100 %** | **5** | **100 %** | **9** |

**D. Tableau 3 – Comptages manuels d'un jour de semaine de novembre, pour les quatre lignes**

| Ligne | Voyageurs comptés en 2025 | Voyageurs comptés en 2027 | Part des voyageurs comptés en 2027 qui ont validé |
|---|---:|---:|---:|
| 11 | 160 | 190 | 85 % |
| 12 | 250 | 230 | 70 % |
| 13 | 140 | 130 | 60 % |
| 14 | 110 | 110 | 75 % |

### ANNEXE 2.3 – La géolocalisation et l'hébergement du futur SAE (note de MOBIRANDE Systèmes, éditeur du futur SAE, et exigences de la région, février 2028)

**A. Note de MOBIRANDE Systèmes**

- **Les données produites** : le boîtier de chaque autocar envoie sa position toutes les dix secondes, de la sortie à la rentrée au dépôt, soit jusqu'à 1,3 million de positions par jour si les 220 autocars roulaient tous de 5 h 30 à 21 h 30 ; comme beaucoup d'autocars rentrent au dépôt entre deux services, de l'ordre de 300 millions par an en pratique. S'y ajoutent les événements de conduite (freinages brusques, dépassements de vitesse) et d'ouverture des portes, environ 50 000 par jour, l'état des boîtiers, les horaires réellement réalisés et les messages échangés avec le poste de commandement. Les positions alimentent en temps réel la console des régulateurs, les écrans d'information aux arrêts et l'information des voyageurs de la région, mise à jour toutes les trente secondes.
- **L'historique** : « Nous proposons de conserver toutes vos données sans limite de durée, pour vos analyses futures. » L'éditeur estime le volume à environ un demi-téraoctet par an.
- **Le rattachement aux conducteurs** : chaque position et chaque événement sont rattachés au service de conduite, donc au conducteur. L'éditeur propose un module d'analyse de l'écoconduite par conducteur.
- **L'hébergement** : le futur SAE est fourni en service (SaaS). MOBIRANDE Systèmes l'héberge chez un fournisseur de nuage public dont le siège est établi hors de l'Union européenne. Les données de production sont stockées dans un centre de données situé dans l'Union européenne ; les copies de sauvegarde, dans un autre centre de données du même fournisseur, dont la localisation n'est pas précisée. Le support technique du fournisseur est assuré depuis plusieurs pays.
- **Un fait signalé par la région** : selon sa direction juridique, le droit du pays où se trouve le siège de ce fournisseur peut l'obliger à communiquer à ses autorités des données qu'il héberge, quel que soit le pays où elles sont stockées. Aucune analyse juridique n'est attendue.

**B. Les exigences de la région (courrier de janvier 2028)**

- Pouvoir récupérer à tout moment, sans frais et dans un format ouvert, les données de son réseau : horaires réalisés, positions, ponctualité, validations rattachées aux arrêts.
- Connaître le lieu de stockage de toutes ces données, y compris des copies de sauvegarde.
- Disposer sans interruption de l'information des voyageurs en temps réel, de 5 h 30 à 21 h 30, sept jours sur sept.

**C. Le point de vue du directeur de l'exploitation**

M. Patrice ORBEZAC : « Avec dix ans de positions et d'événements, nous saurons tout de nos lignes et de nos conducteurs. Pourquoi effacer quoi que ce soit ? »

### ANNEXE 2.4 – Équiper les conducteurs (tableau de la direction des systèmes d'information et de la direction administrative et financière, et argumentaire de QUENDRALE Mobilité, mars 2028)

**A. Le besoin et les deux options**

Les 250 conducteurs remplissent à la main environ 5 500 feuilles de route par mois (prise de service, heures, kilomètres, incidents) ; deux agents ressaisissent les heures dans le logiciel de paie. Le comité de direction veut une feuille de route numérique, reliée au logiciel d'exploitation et à la paie, à partir de janvier 2029. Deux options sont étudiées, sur cinq ans (2029 à 2033) :

- **Option A** : 220 tablettes durcies achetées, fixées au poste de conduite de chaque autocar ; logiciel de feuille de route acheté (licence et maintenance annuelle) ; support assuré par l'ESN qui gère déjà le réseau et les postes de travail. Les tablettes sont garanties cinq ans ; leur durée d'usage est estimée à sept ans.
- **Option B** : 250 smartphones du marché loués avec une offre de services (renouvellement au bout de trois ans, remplacement en cas de panne), confiés chacun à un conducteur, qui le garde avec lui ; application de feuille de route de QUENDRALE Mobilité, en abonnement. Les appareils sont rendus à la fin du loyer. Les téléphones professionnels actuels des conducteurs, des modèles simples, ne permettent pas d'installer l'application ; ils restent en service dans les deux options et leur coût n'est pas repris.

**B. Coûts sur cinq ans (en milliers d'euros)**

| Poste | Option A | Option B |
|---|---:|---:|
| *Coûts figurant dans les offres* | | |
| Achat des tablettes durcies (220 × 1 500 €), première année | 330 | — |
| Loyer des smartphones, offre de services comprise | — | 400 |
| Installation des supports dans les autocars / déploiement des appareils | 50 | 20 |
| Licence du logiciel de feuille de route, première année | 120 | — |
| Maintenance du logiciel (20 k€ par an) | 100 | — |
| Abonnement à l'application (250 conducteurs × 10 € par mois) | — | 150 |
| Support par l'ESN (30 k€ par an) | 150 | — |
| Formation des conducteurs | 30 | 30 |
| **Total des offres** | **780** | **600** |
| *Coûts que les offres ne mentionnent pas (estimations de la DSI et des chefs de dépôt)* | | |
| Forfaits de données mobiles des tablettes (compris dans le loyer de l'option B) | 120 | — |
| Remplacement des appareils après casse ou vol, non couvert par la garantie ou par l'offre de services | 60 | 150 |
| Assistance aux conducteurs par la DSI (questions, pannes, appareils oubliés), l'option B ne comprenant pas de support | — | 100 |
| Temps des chefs de dépôt : remise et reprise des appareils, conducteurs saisonniers de l'été, suivi des appareils manquants | 40 | 200 |
| **Total des coûts non mentionnés** | **220** | **450** |

**C. Argumentaire de QUENDRALE Mobilité (extrait)**

« Avec notre offre, à 120 k€ par an, votre retour sur investissement est atteint en un an grâce à la fin des feuilles de route papier. Gains annuels :
- temps des conducteurs, qui ne rempliront plus leur feuille de route (10 minutes par jour) : 300 k€ ;
- ressaisie des heures par deux agents, supprimée : 100 k€ ;
- papier, impression, transport et archivage des feuilles : 40 k€ ;
- erreurs de paie évitées : 60 k€.
Soit 500 k€ de gains par an. »

**D. Remarques de Mme Sylvaine CORDELAIS, directrice administrative et financière**

- Les conducteurs sont payés selon les services planifiés : les 10 minutes gagnées chaque jour ne réduiront la paie que si les services sont replanifiés, ce qui n'est pas prévu.
- Les deux agents de saisie ne seraient pas remplacés : ils rejoindraient le standard du transport à la demande, qui refuse aujourd'hui une demande sur cinq.
- Le montant des erreurs de paie évitées est une estimation du fournisseur.
- Le déploiement se ferait dépôt par dépôt pendant six mois, durant lesquels le papier et le numérique coexisteront.
- Mme Clarisse ESTRALVE : « Je veux choisir sur ce que chaque option nous coûtera vraiment, et pas sur le prix affiché. » Aucun calcul actualisé, aucune écriture et aucune règle comptable ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel, dont la position des conducteurs géolocalisés avec leur autocar et les données des voyageurs, sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; l'organisation qui les confie à un prestataire en reste responsable ; aucune analyse juridique n'est attendue |
| Partage des données | règlement (UE) 2023/2854 du 13 décembre 2023 concernant des règles harmonisées portant sur l'équité de l'accès aux données et de l'utilisation des données (Data Act), applicable depuis le 12 septembre 2025 | il organise l'accès des utilisateurs de produits connectés aux données que ces produits génèrent ; il facilite le changement de fournisseur de services d'informatique en nuage ; aucune analyse juridique n'est attendue |
| Qualité des données | ISO/IEC 25012, modèle de qualité des données (2008) | norme internationale qui décrit la qualité des données par des caractéristiques, telles que l'exactitude, la complétude, la cohérence, l'actualité ou l'accessibilité |
| Informatique en nuage de confiance | SecNumCloud, référentiel d'exigences applicables aux prestataires de services d'informatique en nuage, version 3.2 (8 mars 2022), ANSSI | référentiel qui permet à l'ANSSI de qualifier une offre d'informatique en nuage précise ; une offre qualifiée doit notamment être protégée contre l'application de lois extra-européennes, ce qui limite la part du capital et des droits de vote du prestataire détenue hors de l'Union européenne |
| Informatique en nuage de confiance | référentiel du cloud de confiance du Cigref, version 1 (27 mai 2021), version 2 disponible | grille d'exigences fondée sur trois piliers : la sécurité, l'immunité aux lois extra-européennes et la maîtrise de la dépendance envers le fournisseur ; ce n'est ni un label ni une certification |

### Travail à faire

Les données de l'offre d'Autocars ESTRALVE sont décrites séparément dans quatre outils, au moment où la région demande un fichier unique de l'offre. Les données de fréquentation et de ponctualité sont incomplètes et mesurées de façon différente selon les dépôts, alors que la gérante doit préparer pour le comité de suivi avec la région une décision sur les quatre lignes les moins fréquentées, et que le classeur de suivi des lignes ne suffit plus. Le futur SAE produira un grand volume de données, hébergées dans le nuage d'un fournisseur établi hors de l'Union européenne, et deux options d'équipement des conducteurs sont à comparer. Mme Clarisse ESTRALVE vous demande d'organiser et d'analyser les données et de maîtriser les coûts du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données de référence de l'offre (2 points)**

Après avoir défini les données de référence, proposez, à partir de l'annexe 2.1, une organisation des données de l'offre d'Autocars ESTRALVE (lignes, arrêts, horaires, circuits scolaires, autocars) qui en garantisse la cohérence, la qualité, la circulation entre les logiciels et l'interopérabilité avec la région, en précisant quatre éléments : le référentiel unique, les identifiants, les responsabilités de mise à jour et la diffusion aux logiciels et à la région. Aucun modèle de données et aucun détail technique des échanges ne sont attendus.

**2.2 – La qualité et le cycle de vie des données de fréquentation et de ponctualité (2,5 points)**

Relevez, à partir de l'annexe 2.2, trois défauts de qualité des données de fréquentation et de ponctualité, en rattachant chacun à une dimension de la qualité des données et en montrant sa conséquence pour l'analyse. Proposez ensuite trois règles de qualité, puis trois entrées d'un dictionnaire de données, dont la ponctualité d'une course, que vous préciserez comme un indicateur par sa formule, sa source, sa fréquence, sa cible et son axe. Présentez enfin les étapes du cycle de vie de ces données. Aucune durée légale de conservation n'est à rechercher.

**2.3 – La démarche d'analyse pour les quatre lignes les moins fréquentées (2,5 points)**

Proposez, à partir de l'annexe 2.2, la démarche d'analyse qui éclairera la décision de la gérante sur les quatre lignes les moins fréquentées : trois questions à traiter, les données à mobiliser, les analyses, deux visualisations construites sur les données de l'annexe et la restitution au comité de suivi. Appréciez ensuite ce que les données disponibles permettent de conclure et ce qu'elles ne permettent pas de conclure. Aucun calcul statistique n'est demandé.

**2.4 – Le classeur de suivi et l'outil de visualisation des données (1,5 point)**

Appréciez, à partir de l'annexe 2.2, trois limites du classeur de suivi des lignes, puis indiquez ce qu'un outil de visualisation des données apporterait à Autocars ESTRALVE et à quelles conditions : données sources, droits d'accès, compétences, gouvernance des rapports. Aucun produit du marché n'est à nommer.

**2.5 – L'hébergement des données du futur SAE (2 points)**

Analysez, à partir des annexes 2.3 et 2.5, les enjeux de l'hébergement des données du futur SAE au regard du Big Data, de l'informatique en nuage et des centres de données, et de la souveraineté numérique, puis indiquez trois conditions à poser à MOBIRANDE Systèmes. Aucune analyse juridique et aucune expertise technique des infrastructures ne sont attendues.

**2.6 – Le coût total de possession des deux options d'équipement des conducteurs (2,5 points)**

Après avoir défini le coût total de possession (TCO), comparez, à partir de l'annexe 2.4, celui des deux options d'équipement des conducteurs sur cinq ans, en distinguant les coûts directs, les coûts indirects et les coûts cachés. Appréciez ensuite le retour sur investissement « en un an » annoncé par QUENDRALE Mobilité, puis recommandez une option. Les totaux se calculent de tête ; aucun calcul actualisé n'est demandé.

---

## DOSSIER 3 – CONTRÔLER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – L'audit annoncé par la région (courrier de la direction des transports de la région, février 2028, et note de la gérante, mars 2028)

**A. Extrait du courrier de la direction des transports de la région (14 février 2028)**

« Comme le prévoit la convention de transport scolaire, la région fera réaliser par un cabinet qu'elle mandate, du lundi 2 au vendredi 13 octobre 2028, un audit du système d'information que vous utilisez pour le transport scolaire. L'audit portera sur quatre thèmes : la fiabilité des listes d'élèves par circuit et des horaires de passage ; la protection des données des élèves et de leurs familles ; la disponibilité de l'information en temps réel sur la position des autocars ; l'organisation et les responsabilités, y compris celles de vos prestataires. Le cabinet vous demandera notamment la description des applications et des échanges de données, la liste des personnes qui ont accès aux données des élèves, les procédures écrites, le registre des incidents et les mesures de disponibilité de vos logiciels. Son rapport sera remis à la région et à votre entreprise en novembre 2028. »

La convention prévoit en outre que l'entreprise informe la région de tout incident touchant les données des élèves. Ces clauses sont des faits donnés : aucune analyse juridique n'est attendue.

**B. Note de Mme Clarisse ESTRALVE, gérante, au directeur (à la directrice) des systèmes d'information**

« Les activités exercées pour le compte de la région représentent les trois quarts de notre chiffre d'affaires, et nos conventions arrivent à échéance en 2031. Je ne veux pas découvrir nos faiblesses dans le rapport du cabinet de la région. Je vous demande de conduire d'abord une mission de contrôle interne, de me dire où nous en sommes, ce qu'il faut corriger avant la rentrée de septembre 2028 et ce que nous pourrons présenter au cabinet. »

- **Le SI du transport scolaire aujourd'hui** :
  - la région envoie par courriel, en juillet puis au fil de l'eau, les fichiers des élèves inscrits ;
  - le service du transport scolaire (deux personnes, sous la responsabilité de Mme Ludivine ESCOUBRAC) tient les affectations des élèves aux 160 circuits dans un tableur placé sur le dossier partagé du siège, ouvert à une quarantaine de personnes ; aucune modification n'y est tracée ;
  - les horaires de passage des circuits sont saisis dans le logiciel d'exploitation, puis recopiés à la main dans le SAE ;
  - la position des autocars, connue du SAE, alimente la console des régulateurs et les écrans d'information aux arrêts ; les familles n'y ont pas accès ;
  - la région transmet chaque mois les données de validation des cartes de transport des élèves.
- **Les constats déjà connus** :
  - les fichiers d'élèves des rentrées 2019 à 2027 sont conservés dans le dossier partagé et dans les messageries, sans durée de conservation fixée ;
  - l'entreprise ne mesure pas la disponibilité du SAE ni celle du logiciel d'exploitation, et leurs éditeurs ne lui en transmettent aucun relevé ;
  - aucune procédure du transport scolaire n'est écrite ; personne n'a la liste des personnes qui accèdent aux données des élèves ; le rôle du service du transport scolaire, du poste de commandement, de la DSI et des éditeurs n'est écrit nulle part ;
  - la déléguée à la protection des données, Mme Bérengère TALMORIN, a commencé en 2025 le registre des traitements ; le transport scolaire n'y figure pas encore ;
  - la DSI tient depuis janvier 2027 un registre des incidents (annexe 3.2).
- **Les moyens** : deux personnes de la DSI, Mme ESCOUBRAC et Mme TALMORIN, chacune pour une dizaine de jours de travail, entre le mardi 18 avril et le vendredi 30 juin 2028. Le service du transport scolaire n'est pas disponible de la mi-juillet à la fin de septembre, quand il affecte les élèves de la rentrée. La gérante souhaite une restitution au comité de direction du jeudi 6 juillet 2028.

Aucune écriture, aucune règle comptable et aucun audit légal ne relèvent de cette mission ; aucune norme d'audit n'est à citer, aucun test technique de sécurité n'est à prévoir et aucune réglementation des transports n'est à traiter.

### ANNEXE 3.2 – Les incidents de 2027 (registre des incidents tenu par la direction des systèmes d'information)

| N° | Date | Incident | Conséquences | Classement de la DSI | Gravité selon la DSI | Suite donnée |
|---|---|---|---|---|---|---|
| 1 | jeudi 14 janvier 2027 | le chef du dépôt C reçoit un courriel imitant la page de connexion de la messagerie et y saisit son mot de passe | pendant six heures, son compte envoie environ 600 courriels piégés à des clients du tourisme et à des établissements scolaires | attaque | moyenne | mot de passe changé |
| 2 | lundi 8 et mardi 9 mars 2027 | l'éditeur du SAE diffuse à distance, sans prévenir, une mise à jour des boîtiers embarqués, qui échoue | pendant deux jours, les boîtiers des 45 autocars du dépôt D n'émettent plus : le poste de commandement ne voit plus ces autocars, les écrans aux arrêts des deux lignes du dépôt s'éteignent | panne d'un prestataire | élevée | réclamation à l'éditeur |
| 3 | samedi 22 mai 2027 | depuis le wifi gratuit d'un autocar du tourisme, un voyageur tente d'ouvrir la page d'administration du boîtier embarqué | la tentative échoue ; l'éditeur du SAE la repère trois semaines plus tard dans ses journaux | tentative sans conséquence | faible | aucune |
| 4 | avril 2027 | un conducteur parti en décembre 2026 signale qu'il reçoit toujours sur sa messagerie personnelle la feuille de service hebdomadaire envoyée par le logiciel d'exploitation | pendant trois mois, il a reçu les services, les circuits scolaires, les arrêts et les horaires de passage du dépôt B, ainsi que le code d'accès au parking du dépôt | oubli administratif | faible | compte désactivé |
| 5 | mercredi 1er septembre 2027, jour de la rentrée | le logiciel d'exploitation est indisponible de 5 h 30 à 8 h 30, à la suite d'une panne chez son éditeur, dont l'assistance n'ouvre qu'à 8 h | les dépôts reconstituent les affectations à partir des impressions de la veille ; 12 circuits scolaires partent avec plus de 20 minutes de retard, environ 700 élèves arrivent en retard | panne d'un prestataire | élevée | réclamation à l'éditeur |
| 6 | lundi 6 septembre 2027 | le service du transport scolaire envoie le fichier des 48 élèves d'un circuit (nom, adresse, établissement, arrêt, téléphone des parents) à une adresse de messagerie extérieure erronée, au lieu de celle de la mairie concernée | l'erreur est découverte le lendemain ; le destinataire n'a jamais répondu | erreur d'un utilisateur | faible | aucune |
| 7 | jeudi 28 octobre 2027 | après une mise à jour du logiciel d'exploitation, l'interface qui transmet chaque mois les services planifiés au logiciel de paie n'est pas adaptée | les services du dimanche de 70 conducteurs sont transmis comme des services de semaine ; leur paie d'octobre est minorée d'environ 15 k€ au total, puis corrigée en novembre ; les chefs de dépôt reçoivent une centaine d'appels de conducteurs | erreur de l'éditeur | moyenne | corrigé sur la paie de novembre |

Échelle de gravité de la DSI : **faible** = aucune interruption du service ; **moyenne** = interruption de moins d'une journée ou atteinte à une fonction support ; **élevée** = interruption de l'exploitation.

Remarques de la DSI : le registre ne mentionne pas les données personnelles touchées ; la région n'a été informée d'aucun de ces incidents ; aucun des incidents ne touche des données de santé. Aucun test technique de sécurité n'a été réalisé en 2027.

### ANNEXE 3.3 – Les comptes et les accès (état des lieux de la direction des systèmes d'information, février 2028)

- **Les personnes** : 310 salariés, dont 250 conducteurs ; chaque été, de juin à septembre, environ 40 conducteurs intérimaires ou saisonniers ; six autocaristes affréteurs, qui assurent une partie des voyages du tourisme et, en remplacement, quelques circuits scolaires ; l'ESN, dont six techniciens interviennent sur le réseau et les postes.
- **Les arrivées et les départs** : la DSI crée les comptes du logiciel d'exploitation et de la messagerie sur demande par courriel d'un chef de dépôt ou du siège. Les comptes des intérimaires n'ont pas de date de fin. Aucun départ n'est signalé à la DSI : en février 2028, 35 comptes du logiciel d'exploitation appartiennent encore à des personnes parties, dont 20 intérimaires de l'été 2027, et 15 boîtes de messagerie restent ouvertes. Un régulateur devenu chef de dépôt en 2026 a gardé ses droits de régulation dans le SAE.
- **Les comptes partagés** : dans les autocars, le conducteur ouvre le pupitre du SAE avec le code commun de son dépôt ; la console du SAE s'ouvre, au poste de commandement comme dans chaque dépôt, avec un compte commun au site, dont le mot de passe, inchangé depuis 2015, est connu des régulateurs, des chefs de dépôt et de leurs adjoints. Les équipements des conducteurs prévus pour 2029 (tablettes ou smartphones, choix en cours) n'ont encore aucune règle d'accès.
- **Les affréteurs** : ils consultent leurs services dans le logiciel d'exploitation avec les identifiants du chef de dépôt qui leur confie le travail, dont ceux du chef du dépôt C. Ils voient ainsi tous les services du dépôt, les noms et les téléphones des conducteurs et les circuits scolaires.
- **L'ESN** : elle dispose depuis 2019 d'un accès d'administration permanent et à distance à tous les postes, aux serveurs et au réseau, par un compte commun à ses techniciens ; aucune trace des connexions n'est conservée.
- **La DSI** : ses sept membres utilisent chacun un compte d'administrateur pour tout leur travail, messagerie comprise.
- **L'authentification et les droits** : toutes les applications s'ouvrent avec un identifiant et un mot de passe seuls. Aucune revue des habilitations n'a jamais été faite.
- **Les autocars connectés** : dans chaque autocar, le boîtier du SAE, le valideur de la région quand l'autocar en est équipé et, dans les 90 autocars qui en sont équipés, le wifi gratuit des voyageurs partagent la même connexion et le même réseau ; la page d'administration du boîtier est accessible depuis ce réseau. Selon l'éditeur du SAE actuel, les positions et les messages échangés entre les boîtiers et le SAE circulent en clair sur le réseau mobile. Le SAE doit être remplacé en 2029 ; le choix du nouveau SAE est fait.
- **Les dépôts** : dans chaque dépôt, les postes des bureaux, le poste de diagnostic de l'atelier, relié aux autocars pour leur entretien, les bornes de recharge des autocars électriques et les caméras du parking sont reliés à un même réseau, lui-même relié sans séparation au réseau du siège.

Aucun paramétrage d'équipement et aucun produit du marché ne sont attendus.

### ANNEXE 3.4 – Mesurer l'empreinte du numérique (note de M. Grégoire VANDELLOT, responsable qualité-sécurité-environnement, mars 2028)

- **La seule mesure existante** : en 2027, la salle informatique du siège, où fonctionnent les serveurs du PGI, des fichiers, des sauvegardes et du SAE actuel, a consommé 48 MWh d'électricité, selon le sous-compteur installé en 2026. Le calculateur en ligne de notre fournisseur d'électricité en déduit 2,4 tonnes équivalent CO2, sans indiquer le facteur d'émission utilisé. Ce chiffre a été présenté au comité de direction de janvier 2028 comme « l'empreinte du numérique d'ESTRALVE ».
- **Ce que la mesure ne prend pas en compte** :

| Équipement ou service | Quantité | Propriétaire | Renouvellement et fin de vie |
|---|---|---|---|
| Postes de travail fixes et portables | 95 | Autocars ESTRALVE | tous remplacés tous les quatre ans, quel que soit leur état, selon le contrat de l'ESN ; les anciens sont repris par l'ESN, sans information sur leur devenir |
| Téléphones professionnels | 310 (250 conducteurs, 60 autres salariés) | Autocars ESTRALVE | remplacés après une panne ou une casse |
| Boîtiers embarqués du SAE | 220 | Autocars ESTRALVE | installés en 2015 ; retirés en 2029 avec le changement de SAE ; leur devenir n'est pas prévu |
| Écrans d'information aux arrêts | une quarantaine | Autocars ESTRALVE | installés en 2015 |
| Valideurs du système billettique | environ 190 | la région | gérés par la région |
| Équipements des conducteurs prévus pour 2029 (tablettes ou smartphones) | 220 à 250 | selon le choix en cours | — |
| Services en nuage : logiciel d'exploitation, messagerie et bureautique, site de réservation du tourisme | — | éditeurs et hébergeurs | aucun ne communique de données environnementales |
| Réseaux : liaisons mobiles des boîtiers et des valideurs, wifi des 90 autocars équipés, réseaux des dépôts | — | opérateurs et Autocars ESTRALVE | — |

- **Les données** : depuis 2015, toutes les positions des autocars enregistrées par le SAE sont conservées sans limite de durée, soit environ 3 To, auxquels s'ajoutent deux copies de sauvegarde. Selon le poste de commandement, elles ne sont jamais consultées au-delà de trois mois, sauf réclamation ou accident.
- **Les questions ouvertes** : « Faut-il compter les valideurs, qui appartiennent à la région ? Et les bornes de recharge des autocars électriques, reliées au réseau des dépôts ? » La consommation de carburant et d'électricité de la flotte est suivie par ailleurs.
- **La demande de la gérante** : « Je veux présenter au comité de direction de décembre 2028 un chiffre et une trajectoire : ce que pèse notre numérique, et comment nous le réduirons d'ici 2031. »

Aucun chiffre d'étude nationale n'est à citer, aucun calcul d'empreinte n'est attendu et aucun cadre de reporting de durabilité n'est à appliquer à l'entreprise.

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données des élèves, qui sont mineurs, et de leurs familles, celles des voyageurs et celles des conducteurs géolocalisés avec leur autocar sont des données personnelles. Elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est documentée et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle dans les 72 heures. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques, l'engagement de la direction et l'amélioration continue ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. Son application est volontaire. | En vigueur |
| Gestion des risques | ISO/IEC 27005:2022, *Recommandations pour la gestion des risques liés à la sécurité de l'information* | Lignes directrices pour identifier, analyser, évaluer, traiter et accepter les risques liés à la sécurité de l'information. | En vigueur |
| Appréciation des risques | EBIOS Risk Manager, version 1.5 (2024), ANSSI | Méthode française d'appréciation et de traitement des risques numériques, en cinq ateliers, qui part des sources de risque et des scénarios d'attaque, y compris par l'écosystème (prestataires, fournisseurs, partenaires). | En vigueur |
| Architecture de confiance | *Le modèle Zero Trust*, avis scientifique et technique de l'ANSSI (2021) | Modèle d'architecture : aucune confiance n'est accordée par défaut en raison de la place dans le réseau ; chaque accès est authentifié, autorisé et évalué selon son contexte, avec le moindre privilège, une segmentation fine et une surveillance continue. Ce n'est ni un produit ni une solution logicielle ; sa mise en place est progressive. | En vigueur |
| Mesure des émissions | GHG Protocol, *Corporate Accounting and Reporting Standard* (WRI et WBCSD) ; méthode Bilan Carbone | Cadres de comptabilité des émissions de gaz à effet de serre, réparties en trois périmètres (scopes) : émissions directes (scope 1), émissions liées à l'énergie achetée (scope 2), autres émissions indirectes, dont la fabrication des équipements achetés et les services achetés (scope 3). Chaque donnée d'activité est multipliée par un facteur d'émission. | En vigueur |
| Performance environnementale d'une page web | EcoIndex (Collectif Conception Numérique Responsable) | Note de A à G d'une page web, calculée à partir de sa complexité, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui n'est pas une analyse du cycle de vie. | En vigueur |

### Travail à faire

La région annonce pour octobre 2028 un audit du système d'information du transport scolaire, au moment où le registre des incidents de 2027 révèle des pannes, des tentatives d'attaque et des erreurs touchant les données des élèves. Les comptes et les accès ne sont pas maîtrisés, les autocars et les dépôts sont connectés à des réseaux sans séparation, et la seule mesure de l'empreinte du numérique se limite à la salle informatique du siège. Mme Clarisse ESTRALVE vous demande de contrôler, de sécuriser et de rendre plus sobre le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – La mission de contrôle interne avant l'audit de la région (3 points)**

Après avoir défini une mission de contrôle interne du système d'information et l'avoir distinguée de l'audit annoncé par la région, proposez, à partir de l'annexe 3.1, le programme de la mission que vous conduirez : ses objectifs au regard de la performance, de la conformité et de la gouvernance, son périmètre, trois travaux de contrôle avec les preuves à réunir pour chacun, son calendrier et sa restitution. Indiquez enfin ce que la mission apporte pour préparer l'audit de la région. Aucun constat n'est à rédiger ; aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.2 – Les incidents de 2027 et la typologie des risques du système d'information (2 points)**

Après avoir présenté la typologie des risques du système d'information (cybermenaces, défaillances opérationnelles, risques réglementaires et risques métiers), classez, à partir des annexes 3.1 et 3.2, les sept incidents de 2027 dans cette typologie, en justifiant chaque rattachement. Indiquez ensuite la catégorie de risques que l'entreprise sous-estime, et pourquoi. Aucun traitement des risques n'est attendu.

**3.3 – Règlement, norme et méthode au service du traitement des risques (1,5 point)**

Présentez, à partir des annexes 3.2 et 3.5, ce que le RGPD, la norme ISO/IEC 27001:2022 et une méthode d'analyse des risques (ISO/IEC 27005 ou EBIOS Risk Manager) imposent ou apportent, en principe, à Autocars ESTRALVE pour traiter les risques révélés par les incidents de 2027, en distinguant le règlement, la norme et la méthode. Aucune démarche de certification, aucune sanction et aucune analyse juridique ne sont attendues.

**3.4 – La gestion des identités et des accès (2 points)**

Après avoir défini la gestion des identités et des accès, proposez, à partir de l'annexe 3.3, le dispositif d'Autocars ESTRALVE : le cycle des arrivées, des mobilités et des départs, y compris pour les intérimaires, la fin des comptes partagés, les accès des affréteurs et de l'ESN, les comptes à privilèges et la revue des habilitations. Aucun produit du marché n'est à nommer.

**3.5 – L'architecture de confiance des autocars connectés et des dépôts (1,5 point)**

Après avoir présenté la notion d'architecture de confiance et situé le modèle Zero Trust, proposez, à partir des annexes 3.2 et 3.3, trois mesures d'architecture de confiance pour les autocars connectés et les dépôts, l'une pour l'authentification, l'une pour le chiffrement et l'une pour la segmentation, en reliant chacune à un incident ou à un constat des annexes. Aucun paramétrage d'équipement n'est attendu.

**3.6 – La mesure de l'empreinte du numérique (2,5 points)**

Appréciez, à partir de l'annexe 3.4, la mesure actuelle de l'empreinte du numérique d'Autocars ESTRALVE en relevant trois limites. Proposez ensuite la démarche de mesure de l'impact environnemental de son système d'information (périmètre, cycle de vie, données à collecter et outils), puis deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'empreinte n'est attendu.

**3.7 – La trajectoire de réduction de l'empreinte du numérique (1,5 point)**

Après avoir distingué la sobriété numérique de la seule économie d'énergie, proposez, à partir de l'annexe 3.4, une trajectoire de réduction de l'empreinte du numérique d'Autocars ESTRALVE d'ici 2031, fondée sur trois actions, l'une sur les équipements, l'une sur les données et l'une sur l'hébergement ou les services en nuage, en précisant l'effet attendu de chacune. Aucun calcul n'est attendu.
