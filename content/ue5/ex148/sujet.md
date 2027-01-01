# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 148

**DOSSIER 1 – ALIGNER, ORGANISER ET OUTILLER LE SYSTÈME D'INFORMATION DE L'ÉTABLISSEMENT (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 50, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2029. Le Muséum d'Ardemance est un muséum d'histoire naturelle doté d'un planétarium. Il est géré par un établissement public de coopération culturelle créé en 2019 par Ardemance Métropole, une métropole de l'ouest de la France, qui en est le membre majoritaire, par le département et par l'université d'Ardemance. Il exploite deux sites : le muséum du centre-ville, bâtiment de 1880 rénové en 2022, qui réunit les galeries d'exposition, un planétarium de 180 places ouvert en 2022 et une boutique ; le centre de conservation et de recherche, ouvert en 2016 en périphérie, qui abrite les réserves à climat régulé, un laboratoire de numérisation et une bibliothèque scientifique. Ses collections comptent environ 1 800 000 spécimens de zoologie, de botanique, de géologie et de paléontologie, dont 35 % sont inventoriés dans son logiciel de gestion des collections. En 2028, le muséum a accueilli 380 000 entrées, dont 90 000 élèves venus en groupes scolaires, et le planétarium 110 000 spectateurs ; 9 500 personnes sont titulaires du pass annuel. Son programme de sciences participatives réunit 7 000 observateurs volontaires majeurs, qui ont transmis 150 000 observations d'espèces en 2028. L'établissement compte 172 agents permanents : 46 dans la conservation et la recherche, 58 dans l'accueil, la médiation et le planétarium, 30 dans les bâtiments, la sécurité et la technique, et 38 dans l'administration, la communication et les fonctions support. Ses produits de 2028 se sont élevés à 22 M€ : 15 M€ de contributions de ses membres, 3,9 M€ de billetterie, 1,4 M€ de boutique et de locations d'espaces, 0,9 M€ de programmes de recherche et 0,8 M€ de mécénat. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le projet d'établissement « Nature en partage 2033 », adopté en 2028, fixe quatre objectifs : rendre les collections accessibles, en portant à 60 % la part des spécimens inventoriés et en publiant un portail des collections en ligne ; élargir les publics, avec 450 000 entrées en 2033, une offre pour les publics éloignés des musées et l'ouverture en 2031 d'une galerie « Vivant en mouvement » riche en dispositifs interactifs ; développer la recherche et les sciences participatives avec les universités et les réseaux de muséums ; devenir un établissement exemplaire dans la transition écologique, pour ses bâtiments, ses expositions et son numérique. Le service du numérique, de 7 personnes, gère le logiciel de gestion des collections utilisé depuis 2012, installé sur un serveur du centre de conservation ; le réseau et les postes des deux sites ; le logiciel de pilotage du planétarium, maintenu par son fournisseur ; la caisse de la boutique ; la messagerie et la bureautique, en mode SaaS. La billetterie et la réservation des groupes, en mode SaaS, ont été souscrites en 2023 par la direction des publics ; le site internet a été refondu en 2024 par une agence choisie par la direction de la communication ; l'application de sciences participatives a été développée en 2021 avec l'université, qui l'héberge ; la gestion technique des bâtiments, qui régule le climat des réserves, relève du service des bâtiments ; les progiciels de gestion financière et de paie sont mis à disposition par la métropole. Les dépenses du système d'information se sont élevées à environ 1,2 M€ en 2028.

Vous êtes l'administrateur (l'administratrice) général(e) du Muséum, en poste depuis 2028 et rattaché(e) à la directrice, Mme Sylvie ARMANTIER, conservatrice et naturaliste. Vous dirigez l'administration, les finances, les ressources humaines, les bâtiments et le service du numérique, dont le responsable, M. Nicolas DERSANVAL, vous est rattaché. Le conseil d'administration est présidé par Mme Odile PERDILLAC, vice-présidente de la métropole chargée de la culture. La directrice vous confie trois travaux : aligner, organiser et outiller le système d'information de l'établissement (dossier 1) ; fiabiliser, analyser et gouverner les données et piloter le service du numérique (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du Muséum d'Ardemance et chiffres clés

Le Muséum d'Ardemance est un muséum d'histoire naturelle doté d'un planétarium. Il est géré par un établissement public de coopération culturelle créé en 2019 par Ardemance Métropole, métropole de l'ouest de la France et membre majoritaire, par le département et par l'université d'Ardemance. Mme Odile PERDILLAC, vice-présidente de la métropole chargée de la culture, préside le conseil d'administration. Mme Sylvie ARMANTIER, conservatrice et naturaliste, dirige l'établissement. L'administrateur (l'administratrice) général(e), en poste depuis 2028, lui est rattaché(e) : il (elle) dirige l'administration, les finances, les ressources humaines, les bâtiments et le service du numérique, dont le responsable est M. Nicolas DERSANVAL. Les directions métiers sont la direction des collections et de la recherche, la direction des publics (accueil, médiation, planétarium, billetterie) et la direction de la communication et du mécénat. L'année civile sert de référence : 2028 est la dernière année close.

**Les deux sites**

- le muséum du centre-ville, bâtiment de 1880 rénové en 2022 : galeries d'exposition, planétarium de 180 places ouvert en 2022, boutique ;
- le centre de conservation et de recherche, ouvert en 2016 en périphérie : réserves à climat régulé, laboratoire de numérisation, bibliothèque scientifique.

**Le Muséum d'Ardemance en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Collections | environ 1 800 000 spécimens de zoologie, de botanique, de géologie et de paléontologie |
| Part des spécimens inventoriés dans le logiciel de gestion des collections | 35 % |
| Entrées au muséum | 380 000, dont 90 000 élèves venus en groupes scolaires (les élèves ne sont pas enregistrés nominativement) |
| Spectateurs du planétarium | 110 000 |
| Titulaires du pass annuel | 9 500 |
| Observateurs volontaires du programme de sciences participatives | 7 000, tous majeurs |
| Observations d'espèces transmises par les observateurs | 150 000 |
| Produits | 22 M€ : 15 M€ de contributions des membres, 3,9 M€ de billetterie, 1,4 M€ de boutique et de locations d'espaces, 0,9 M€ de programmes de recherche, 0,8 M€ de mécénat |
| Agents permanents | 172 : 46 dans la conservation et la recherche ; 58 dans l'accueil, la médiation et le planétarium ; 30 dans les bâtiments, la sécurité et la technique ; 38 dans l'administration, la communication et les fonctions support, dont les 7 personnes du service du numérique |
| Dépenses du système d'information | environ 1,2 M€ |

**Le système d'information en quelques lignes**

Outils gérés par le service du numérique :
- le logiciel de gestion des collections, utilisé depuis 2012 et installé sur un serveur du centre de conservation ;
- le réseau et les postes de travail des deux sites ;
- le logiciel de pilotage du planétarium, maintenu par son fournisseur ;
- la caisse de la boutique ;
- la messagerie et la bureautique, en mode SaaS.

Outils choisis ou gérés hors du service du numérique :
- la billetterie et la réservation des groupes, en mode SaaS, souscrites en 2023 par la direction des publics ;
- le site internet, refondu en 2024 par une agence choisie par la direction de la communication et du mécénat ;
- l'application de sciences participatives, développée en 2021 avec l'université d'Ardemance, qui l'héberge ;
- la gestion technique des bâtiments, qui régule le climat des réserves et relève du service des bâtiments ;
- les progiciels de gestion financière et de paie, mis à disposition par la métropole.

Les paiements par carte passent par un prestataire de paiement : l'établissement ne conserve pas les données des cartes.

**Le projet d'établissement « Nature en partage 2033 » (adopté en 2028)**

1. Rendre les collections accessibles : porter à 60 % la part des spécimens inventoriés et publier un portail des collections en ligne.
2. Élargir les publics : 450 000 entrées en 2033, une offre pour les publics éloignés des musées et l'ouverture en 2031 de la galerie « Vivant en mouvement », riche en dispositifs interactifs.
3. Développer la recherche et les sciences participatives avec les universités et les réseaux de muséums.
4. Devenir un établissement exemplaire dans la transition écologique, pour ses bâtiments, ses expositions et son numérique.

### ANNEXE 1.2 – « Nature en partage 2033 » et les outils de l'établissement (extrait du projet d'établissement, inventaire des outils par activité et témoignages, mai 2029)

**A. Extrait du projet d'établissement**

| Objectif | Cibles pour 2033 | Ce que le projet dit du numérique |
|---|---|---|
| 1. Rendre les collections accessibles | 60 % des spécimens inventoriés, contre 35 % en 2028 ; un portail des collections en ligne ouvert en 2031, qui présente chaque spécimen inventorié avec ses images | « le portail sera alimenté par les données des collections » |
| 2. Élargir les publics | 450 000 entrées, contre 380 000 en 2028 ; une offre pour les publics éloignés des musées ; la galerie « Vivant en mouvement », ouverte au printemps 2031 avec une trentaine de dispositifs interactifs | « la galerie fera une large place au numérique » |
| 3. Développer la recherche et les sciences participatives | 10 000 observateurs volontaires, contre 7 000 en 2028 ; des programmes de recherche communs avec les universités et les réseaux de muséums ; des prêts de spécimens plus nombreux | rien |
| 4. Devenir un établissement exemplaire dans la transition écologique | des bâtiments moins consommateurs ; des expositions conçues pour être réutilisées ; un numérique sobre | « le numérique de l'établissement sera sobre » |

Le projet d'établissement ne comporte aucun volet consacré au système d'information ; le service du numérique n'a pas été associé à sa rédaction.

**B. Inventaire des outils par activité (établi par l'administrateur (l'administratrice) général(e), mai 2029)**

| Activité | Direction ou service | Applications et outils | Observations |
|---|---|---|---|
| Faire entrer des spécimens (dons, achats, collectes de terrain) | collections et recherche | tableur des entrées, courriels, dossiers papier | — |
| Inventorier et documenter les spécimens | collections et recherche | logiciel de gestion des collections (depuis 2012) | 35 % des spécimens inventoriés |
| Conserver les spécimens dans les réserves | collections et recherche ; service des bâtiments | tableur de localisation du régisseur des collections ; gestion technique des bâtiments | — |
| Photographier et numériser les spécimens | collections et recherche (laboratoire de numérisation) | base d'images des conservateurs, hébergée par un laboratoire de l'université ; modèles 3D sur un disque du laboratoire de numérisation | aucun lien avec le logiciel de gestion des collections |
| Prêter des spécimens à d'autres musées | collections et recherche | tableur des prêts, courriels, conventions papier | suivi peu outillé |
| Conduire la recherche et les sciences participatives | collections et recherche | application de sciences participatives (2021, hébergée par l'université) | — |
| Concevoir les contenus de médiation | publics | fiches personnelles des médiateurs ; base partagée des contenus de médiation (2027) | base peu alimentée |
| Accueillir, vendre les entrées et les séances, réserver les groupes | publics | billetterie et réservation des groupes, en mode SaaS (2023) | — |
| Présenter les séances du planétarium | publics | logiciel de pilotage du planétarium | maintenu par son fournisseur |
| Animer les galeries | publics | bornes interactives des galeries actuelles (2022) | — |
| Vendre à la boutique | administration | caisse de la boutique | — |
| Informer et communiquer | communication et mécénat | site internet (refondu en 2024 par une agence) | — |
| Rechercher et suivre les mécènes | communication et mécénat | tableur de la chargée du mécénat, courriels | aucun historique partagé des contacts |
| Administrer (finances, achats, paie) | administration | progiciels de gestion financière et de paie de la métropole | — |
| Travailler au quotidien | toutes | messagerie et bureautique en mode SaaS ; réseau et postes | gérés par le service du numérique |
| Publier les collections en ligne | — | aucun outil | prévu par le portail des collections |
| Proposer une offre aux publics éloignés des musées | publics | aucun outil | — |

**C. Témoignages**

- **Mme Sylvie ARMANTIER, directrice** : « Le numérique suit chaque direction, il ne porte aucun projet de l'établissement. Chaque direction a ses outils, qui ne se parlent pas, et personne ne m'a dit ce qu'il faudrait pour mettre en ligne le portail en 2031. »
- **M. Nicolas DERSANVAL, responsable du service du numérique** : « Nous faisons tourner ce que les autres ont choisi. J'ai découvert le portail des collections en lisant le projet d'établissement : personne ne nous a demandé si le logiciel de gestion des collections, installé en 2012, pourrait l'alimenter, ni comment y relier les images qui sont à l'université. »

Aucun calcul de rentabilité, aucun chiffrage de projet et aucune analyse stratégique générale ne sont attendus.

### ANNEXE 1.3 – Le numérique vu par les directions (extraits d'entretiens conduits par l'administrateur (l'administratrice) général(e) et faits, mai 2029)

**A. Extraits d'entretiens**

- **M. Étienne TRESSALDE, directeur des collections et de la recherche** : « En 2020, le service du numérique nous annonçait six mois pour installer une base d'images. Un laboratoire de l'université l'a mise en place en trois semaines : nous l'avons fait héberger là-bas pour aller plus vite. Quand elle ne répond plus, j'appelle directement l'ingénieur du laboratoire. »
- **Mme Nadège BRISSAUDEL, directrice des publics** : « La billetterie, nous l'avons choisie en 2023 avec l'éditeur, en deux mois, sans le service du numérique : il aurait tout ralenti. Mais quand elle tombe en panne un samedi, c'est lui que mes équipes appellent, et il ne connaît ni le contrat ni le paramétrage. »
- **La directrice de la communication et du mécénat** : « L'agence a refait le site en 2024. Personne n'a pensé à l'hébergement : le contrat n'en dit rien, l'agence l'a installé chez un grand fournisseur d'informatique en nuage et nous facture chaque modification. Pour le service du numérique, le site n'existe pas. »
- **M. Nicolas DERSANVAL, responsable du service du numérique** : « Nous sommes mis devant le fait accompli : nous découvrons les outils le jour où ils tombent en panne. Les demandes arrivent par courriel, chez n'importe lequel des sept agents du service, et toutes sont urgentes. Pour les directions, nous sommes "le dépannage". »
- **Un conservateur** : « Je ne sais pas ce que le service du numérique peut faire pour nous, ni à qui m'adresser. J'écris à celui qui m'a répondu la dernière fois. »

**B. Faits**

- Aucune instance ne réunit la directrice, les directions et le service du numérique pour parler du système d'information : il n'existe aucun comité du numérique. Le responsable du service du numérique n'assiste pas au comité de direction hebdomadaire.
- Les demandes adressées au service du numérique arrivent par courriel ou par téléphone ; elles ne sont ni enregistrées ni classées par priorité.
- Aucun document ne décrit les services que rend le service du numérique, ni les conditions dans lesquelles une direction peut souscrire un service en ligne.
- Quatre outils ont été choisis ou mis en place sans le service du numérique : la base d'images, l'application de sciences participatives, la billetterie et le site internet.
- Aucun agent des directions n'est chargé de faire le lien avec le service du numérique.

Aucun droit du travail n'est en cause et la gestion des compétences n'est pas à traiter.

### ANNEXE 1.4 – Le parcours d'une pièce de collection (description de l'existant par M. Bastien FAVERGNOL, régisseur des collections, mai 2029)

1. **L'entrée.** Un spécimen entre par un don, un achat ou une collecte de terrain d'un chercheur. Le dossier d'entrée (lettre de don, facture ou carnet de terrain) est conservé sur papier ; un chargé de collections attribue un numéro provisoire et saisit le spécimen dans le tableur des entrées de la direction des collections et de la recherche. Environ 8 000 spécimens entrent chaque année.
2. **L'inventaire.** Quelques semaines ou quelques années plus tard, un chargé de collections ressaisit dans le logiciel de gestion des collections les informations du tableur des entrées et du carnet de terrain, et attribue le numéro d'inventaire définitif. Le numéro provisoire n'est pas repris dans le logiciel.
3. **La localisation.** Le régisseur tient dans son tableur la place de chaque spécimen dans les réserves (salle, meuble, tiroir). Le logiciel de gestion des collections comporte une rubrique de localisation, qui n'est pas tenue à jour. Les déplacements sont notés sur papier dans les réserves, puis reportés dans le tableur une fois par mois.
4. **Le constat d'état.** À l'entrée, avant tout prêt et au retour, un constat d'état est rempli sur un formulaire papier, puis numérisé et rangé, par date, dans un dossier partagé du centre de conservation ; il n'est pas rattaché à la fiche du spécimen dans le logiciel.
5. **La photographie et la numérisation.** Le laboratoire de numérisation photographie les spécimens et dépose les images dans la base d'images des conservateurs, hébergée par un laboratoire de l'université, en ressaisissant à la main le numéro d'inventaire dans le nom de chaque fichier. Les modèles 3D des spécimens les plus remarquables sont enregistrés sur un disque du laboratoire de numérisation. La fiche du spécimen dans le logiciel de gestion des collections ne signale ni ses images ni son modèle 3D.
6. **Le prêt à un autre musée.** La demande arrive par courriel. Le chargé des prêts exporte du logiciel la liste des spécimens demandés dans le tableur des prêts, échange par courriel avec le musée emprunteur, fait signer une convention sur papier et note la sortie dans le tableur des prêts et dans le tableur de localisation ; le logiciel de gestion des collections n'enregistre ni la sortie ni le retour.
7. **La publication en ligne.** Elle est prévue par le portail des collections de « Nature en partage 2033 ». Aujourd'hui, aucune fiche de spécimen n'est publiée ; le site internet, tenu par l'agence, présente une vingtaine de « pièces remarquables », dont les textes et les photographies sont envoyés à l'agence par courriel.

**Les installations en quelques lignes.** Le logiciel de gestion des collections fonctionne sur un serveur du centre de conservation ; les tableurs et le dossier partagé sont sur le réseau du centre ; la base d'images est sur les serveurs d'un laboratoire de l'université ; les modèles 3D sont sur un disque du laboratoire de numérisation ; le site est hébergé par l'agence chez un grand fournisseur d'informatique en nuage.

Aucune règle du code du patrimoine n'est à exposer, aucune solution du marché n'est à proposer et aucun détail technique des échanges n'est attendu.

### ANNEXE 1.5 – Le projet de contrat de l'intégrateur multimédia (extraits du projet reçu de VOLTAMIRE Interactif, avril 2029)

VOLTAMIRE Interactif est une entreprise de services du numérique (ESN) d'une soixantaine de salariés, spécialisée dans les dispositifs multimédias des musées et des lieux de visite. Le Muséum envisage de lui confier la galerie « Vivant en mouvement », qui doit ouvrir au printemps 2031 et durer quinze ans.

| Article | Contenu du projet |
|---|---|
| Objet | conception, fabrication, installation et maintenance d'une trentaine de dispositifs interactifs (tables tactiles, écrans, projections, bornes de jeu, manipulations commandées par ordinateur) |
| Prix | forfait global et ferme pour l'ensemble des prestations, payé en trois fois : à la commande, à la livraison des dispositifs, à l'ouverture de la galerie |
| Contenus | textes, images, sons et données scientifiques fournis par le Muséum, « sous une forme exploitable par l'intégrateur » |
| Réception | « à l'issue de l'installation, par la signature d'un procès-verbal de réception » ; aucun critère n'est précisé |
| Logiciels des dispositifs | « développés par VOLTAMIRE Interactif, qui en conserve la propriété » ; rien n'est prévu sur les codes sources, ni sur les droits d'utilisation et de modification du Muséum |
| Mises à jour | faites à distance par l'intégrateur, par le réseau du Muséum, « à sa convenance » |
| Maintenance | deux ans à compter de l'ouverture : correction des pannes « dans les meilleurs délais » |
| Pièces détachées | « fournies selon disponibilité » |
| Fin du contrat | rien n'est prévu (ni remise de documentation, ni assistance à la reprise par le Muséum ou par un autre prestataire) |
| Suivi | « points d'avancement à la demande de l'une ou l'autre partie » |

Aucune analyse juridique au-delà du principe n'est attendue, aucune procédure de choix d'un prestataire n'est à organiser et aucun chiffrage n'est attendu.

### ANNEXE 1.6 – Le projet de la galerie « Vivant en mouvement » (note de cadrage de Mme Nadège BRISSAUDEL, directrice des publics, avril 2029, et échelle d'évaluation des risques)

**A. Note de cadrage**

- **Objet** : une galerie d'environ 800 m² consacrée au mouvement du vivant (locomotion, migrations, évolution), au premier étage du muséum, avec une trentaine de dispositifs interactifs placés à côté des spécimens ; publics visés : familles, groupes scolaires et publics éloignés des musées.
- **Calendrier** : cahier des charges de septembre à décembre 2029 ; conception et fabrication en 2030 ; installation au début de 2031 ; ouverture au printemps 2031 ; durée de vie prévue de la galerie : quinze ans.
- **Acteurs** : la directrice des publics, qui porte le projet ; les conservateurs, qui fournissent les contenus scientifiques ; un scénographe indépendant ; l'intégrateur VOLTAMIRE Interactif ; le service du numérique ; le service des bâtiments (alimentation électrique, locaux). « Les rôles de chacun seront précisés en cours de route. »
- **Instances** : aucune n'est prévue ; la directrice des publics « fera le point avec la directrice quand ce sera nécessaire ».
- **Choix techniques** : les dispositifs seront reliés au réseau du muséum et mis à jour à distance par l'intégrateur ; le matériel (écrans, tablettes, mini-ordinateurs) sera du matériel grand public, « choisi pour son prix ».
- **Qualité** : aucune exigence de qualité n'est écrite (disponibilité des dispositifs, délai de remise en service, accessibilité, robustesse, mise à jour des contenus scientifiques).
- **Retour d'expérience des galeries actuelles** : sur les 12 bornes interactives installées en 2022, 4 sont hors service depuis plus de trois mois en mai 2029 ; leur modèle d'écran n'est plus fabriqué et les pièces sont introuvables ; le logiciel des bornes ne peut plus être modifié, car la société qui l'avait développé a cessé son activité ; les textes affichés n'ont pas changé depuis 2022.

**B. Échelle d'évaluation des risques de l'établissement**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | faible : peu vraisemblable pendant la durée de vie de la galerie | faible : gêne limitée, sans effet visible pour les publics |
| 2 | moyenne : favorisée par les choix actuels, mais jamais constatée au Muséum | moyen : contenus qui vieillissent ou quelques dispositifs indisponibles pendant quelques semaines |
| 3 | forte : déjà constatée au Muséum | fort : dispositifs durablement hors service, publics exposés à un dysfonctionnement visible, ou système d'information de l'établissement atteint |

Criticité d'un risque (lecture du tableau, sans calcul) :

| Impact \ Probabilité | 1 – faible | 2 – moyenne | 3 – forte |
|---|---|---|---|
| 3 – fort | moyenne | élevée | critique |
| 2 – moyen | faible | moyenne | élevée |
| 1 – faible | faible | faible | moyenne |

Aucun chiffrage du projet n'est attendu, aucun cahier des charges n'est à rédiger et aucun test technique de sécurité n'est à décrire.

### ANNEXE 1.7 – La médiation et les outils (constats de Mme Maëlle SORIGNAC, responsable de la médiation, et témoignages, mai 2029)

**A. Constats**

| Donnée | Valeur |
|---|---|
| Équipes concernées | 24 médiateurs scientifiques et 20 agents d'accueil (les 14 agents du planétarium ne sont pas concernés) |
| Préparation des visites et des ateliers | chaque médiateur travaille à partir de ses fiches personnelles, sur papier ou sur son poste |
| Base partagée des contenus de médiation | créée en 2027 dans l'espace collaboratif de la messagerie ; annoncée par un courriel, sans autre accompagnement ; 60 fiches, dont 45 rédigées par deux médiateurs volontaires |
| Agents ayant ouvert la base au moins une fois en 2028 | 9 médiateurs sur 24 ; 2 agents d'accueil sur 20 |
| Accès à la base | depuis les postes de bureau, avec un identifiant personnel ; impossible depuis le poste de l'accueil et depuis les tablettes de médiation |
| Horaires | muséum ouvert du mardi au dimanche, avec une nocturne le jeudi ; médiateurs et agents d'accueil en horaires décalés, un week-end sur deux |
| Formation | une demi-journée par trimestre, le mardi matin |
| Galerie « Vivant en mouvement » (2031) | les médiateurs animeront les dispositifs et les agents d'accueil orienteront les visiteurs ; ni les uns ni les autres n'ont été associés au projet |

**B. Témoignages**

- **Un médiateur scientifique, au muséum depuis 2008** : « Les enfants viennent voir des spécimens, pas des tablettes. Mes fiches, je les ai construites en vingt ans ; je ne vois pas pourquoi je les mettrais dans une base que personne ne lit. »
- **Une agente d'accueil** : « Je travaille un week-end sur deux et le jeudi soir ; les formations ont lieu le mardi matin. La base, je ne peux pas l'ouvrir depuis l'accueil. »
- **L'une des deux médiatrices volontaires** : « J'ai mis mes fiches dans la base et j'ai essayé des maquettes de dispositifs avec des classes : les enfants regardent mieux le squelette quand l'animation le fait bouger. J'aimerais le montrer aux collègues, mais on ne m'en a jamais donné l'occasion. »
- **Mme Maëlle SORIGNAC** : « Personne n'a expliqué à l'équipe ce que la galerie changera dans son métier. Pour la base, il y a eu un courriel en 2027, puis plus rien. »

Aucun choix de produit n'est attendu et la gestion des compétences n'est pas à traiter.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique du système d'information | modèle SAM, Henderson et Venkatraman (1993), modèle théorique | mise en cohérence permanente de la stratégie du SI avec celle de l'organisation ; deux axes : l'ajustement stratégique (choix tournés vers l'extérieur et organisation interne) et l'intégration fonctionnelle (domaine métier et domaine des technologies de l'information) ; quatre domaines : stratégie de l'organisation, stratégie des technologies de l'information, organisation et processus, infrastructure et processus du SI ; perspectives d'alignement usuelles : exécution de la stratégie, transformation technologique, potentiel concurrentiel, niveau de service |
| Chaîne de valeur | Porter (1985), modèle théorique | activités principales, qui produisent le service rendu aux bénéficiaires, et activités de soutien ; le SI automatise, informe ou transforme chaque maillon et relie les maillons entre eux ; dans un service public, la valeur s'apprécie au regard de la mission |
| Relations entre la DSI, la direction et les directions métiers | notions de cours ; COBIT 2019, référentiel de gouvernance et de management de l'informatique publié par l'ISACA, en vigueur ; ITIL, référentiel de gestion des services informatiques (version 4 de 2019, en vigueur) | la DSI peut se comporter en fournisseur, qui répond aux demandes, ou en partenaire, qui construit les solutions avec les métiers ; la direction évalue, oriente et surveille le SI ; un catalogue de services décrit ce que la DSI rend et comment le demander |
| Cartographies du système d'information | notions de cours | quatre niveaux : métier (processus, acteurs), fonctionnel (fonctions, indépendamment des logiciels), applicatif (applications et flux : nature, sens, fréquence, mode), technique (serveurs, réseaux, hébergement) ; elles font apparaître ressaisies, doublons et ruptures |
| Relation avec une ESN | notions de cours (principes) | régie : compétences facturées au temps passé, sous la direction du client ; forfait : résultat défini, à prix et délai fixés ; principes de sécurisation : engagements mesurables et critères de recette, propriété des livrables et accès aux codes sources, maintenance (corrective, évolutive, adaptative) sur une durée adaptée, réversibilité, instances de suivi |
| Pilotage d'un projet de système d'information | notions de cours | sponsor, maîtrise d'ouvrage (besoin, validation, recette) et maîtrise d'œuvre (conception, réalisation), comité de pilotage et comité de projet ; phases, jalons, plan d'assurance qualité ; risques identifiés, évalués (probabilité et impact sur l'échelle donnée), traités (éviter, réduire, transférer, accepter) et suivis |
| Appropriation d'un outil | notions de cours | l'appropriation ne se réduit pas à la formation : elle dépend du sens donné, de la participation des utilisateurs, de l'intégration de l'outil au travail quotidien, de relais et de l'exemple donné, de la reconnaissance et d'un accompagnement au bon moment |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des visiteurs (billetterie en ligne, pass annuel), des enseignants qui réservent pour leurs classes, des observateurs volontaires, des chercheurs associés et des agents sont protégées ; elles ne sont utilisées que pour des finalités déterminées |

### Travail à faire

« Nature en partage 2033 » fixe à l'établissement des objectifs ambitieux, mais son système d'information s'est construit direction par direction : des outils choisis sans le service du numérique, un service réduit au dépannage, une pièce de collection suivie dans une série d'outils qui ne se parlent pas, un projet de contrat de la future galerie qui laisse l'établissement dépendant de son intégrateur, un projet sans organisation ni exigence de qualité et des médiateurs qui doutent des écrans. Mme ARMANTIER vous demande d'aligner, d'organiser et d'outiller le système d'information de l'établissement. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – La chaîne de valeur du Muséum et l'alignement du système d'information (3,5 points)**

Présentez les principes de l'alignement stratégique du système d'information selon le modèle SAM (deux axes, quatre domaines, perspectives d'alignement) et l'apport de la chaîne de valeur à son analyse. À partir des annexes 1.1 et 1.2, construisez la chaîne de valeur du Muséum, adaptée à un service public culturel et scientifique (activités principales et activités de soutien), situez-y les applications et les outils actuels, relevez trois manques en les rattachant aux objectifs de « Nature en partage 2033 », puis identifiez, en la justifiant, la perspective d'alignement qui domine aujourd'hui et celle que requiert le projet d'établissement. Aucun calcul de rentabilité, aucun chiffrage de projet et aucune analyse stratégique générale ne sont attendus.

**1.2 – Le service du numérique, la direction et les directions métiers (3 points)**

Présentez les enjeux des relations entre la direction des systèmes d'information (ici, le service du numérique), la direction générale et les directions métiers. À partir de l'annexe 1.3, caractérisez la posture actuelle du service du numérique, analysez deux tensions en précisant pour chacune les acteurs, les faits, la cause et la conséquence, puis proposez quatre dispositifs relationnels, en précisant leur contenu et les acteurs concernés, ainsi que le rôle de la directrice. Aucun modèle d'organisation ni aucun rattachement du service ne sont à choisir, aucun droit du travail n'est en cause et la gestion des compétences n'est pas à traiter.

**1.3 – La cartographie du parcours d'une pièce de collection (2,5 points)**

Présentez les cartographies du système d'information (métier, fonctionnelle, applicative, technique) et leurs usages. À partir de l'annexe 1.4, établissez, sous la forme d'un schéma à main levée ou d'un tableau, la cartographie fonctionnelle et applicative du parcours d'une pièce de collection, de son entrée à sa publication en ligne, en faisant apparaître les fonctions, les applications et outils, et les flux avec leur mode (automatique, fichier, ressaisie, papier). Relevez trois redondances ou ruptures, avec leur conséquence, et proposez deux améliorations. Aucune solution du marché et aucun détail technique des échanges ne sont attendus.

**1.4 – Le projet de contrat de l'intégrateur multimédia (1,5 point)**

Présentez les principes d'une relation contractuelle sécurisée avec une entreprise de services du numérique (type de contrat, engagements et recette, propriété des livrables, maintenance, réversibilité, gouvernance). À partir des annexes 1.5 et 1.6, relevez trois faiblesses du projet de contrat de VOLTAMIRE Interactif et précisez, pour chacune, le risque pour le Muséum et la mesure opérationnelle ou la clause attendue. Aucune analyse juridique au-delà du principe n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le pilotage du projet de la galerie « Vivant en mouvement » (2 points)**

Présentez les étapes du pilotage d'un projet de système d'information, du cahier des charges au plan qualité et à l'analyse des risques. À partir de l'annexe 1.6, proposez l'organisation du projet de la galerie (instances, maîtrise d'ouvrage et maîtrise d'œuvre, quatre jalons) et trois éléments de son plan qualité, puis identifiez trois risques (un risque de maintenance, un risque d'évolutivité et un risque de sécurité), évaluez-les avec l'échelle fournie et proposez pour chacun un traitement, dans une logique de performance durable de la galerie. Aucun chiffrage du projet et aucun cahier des charges ne sont attendus.

**1.6 – L'appropriation des outils par les médiateurs et les agents d'accueil (1,5 point)**

Présentez les leviers d'appropriation d'un outil et de transformation des pratiques professionnelles. À partir de l'annexe 1.7, proposez trois leviers répondant chacun à un frein des médiateurs scientifiques et des agents d'accueil que vous identifierez, ainsi qu'un indicateur d'appropriation précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun choix de produit n'est attendu et la gestion des compétences n'est pas à traiter.
