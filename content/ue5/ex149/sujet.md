# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 149

**DOSSIER 2 – FIABILISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LE SERVICE DU NUMÉRIQUE (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 2.1 – Les observations des sciences participatives (note de Mme Anouk CARVANDIER, chargée des sciences participatives, extrait d'observations et contrôle, mai 2029)

**A. Note de Mme Anouk CARVANDIER**

- « Les observateurs transmettent leurs observations par l'application de sciences participatives, sur leur téléphone (105 000 observations en 2028, soit 70 %), ou par le formulaire en ligne de cette application, sur ordinateur (45 000, soit 30 %). Dans l'application, la date, l'heure et la position sont relevées automatiquement et l'espèce se choisit dans une liste. Dans le formulaire, la date et l'espèce se tapent en texte libre, et l'observateur peut placer un point sur une carte ou seulement indiquer sa commune : le point est alors placé au centre de la commune. La photo est facultative partout. »
- « Quand le réseau est faible, l'application renvoie parfois une observation déjà partie : elle arrive alors deux fois. »
- « Une vingtaine de validateurs, 12 naturalistes bénévoles et 8 agents de la direction des collections et de la recherche, examinent les observations à partir de la photo et de leur connaissance du terrain. Aucune règle écrite ne dit ce qu'est une observation valide : chacun applique ses propres critères. Une observation validée n'est jamais réexaminée. »
- « Au 31 décembre 2028, sur les 150 000 observations transmises en 2028, 90 000 étaient validées (60 %), 6 000 refusées (4 %) et 54 000 attendaient encore d'être examinées (36 %). »
- « Les observateurs s'inscrivent avec leur identité et leur adresse électronique ; ils apparaissent sous un pseudonyme. La carte publique de l'application affiche au mètre près, pour tous, les observations validées, y compris celles d'espèces rares et protégées (loutre d'Europe, chouette chevêche, orchidées rares). En mars 2029, un naturaliste a constaté du piétinement et des cueillettes autour d'une station d'orchidées signalée sur la carte. »
- « L'équipe d'écologie de l'université d'Ardemance voudrait utiliser les quelque 11 000 observations d'amphibiens transmises de 2021 à 2028 pour un article scientifique sur l'évolution de leur répartition. Elle demande des observations validées, datées au jour près, localisées à moins de 100 mètres, sans doublon, et une description de chaque rubrique. Je ne sais pas quoi lui répondre : personne n'a jamais décrit nos données. »

**B. Extrait de six observations transmises en 2028**

| Observation | Transmise par | Observateur (pseudonyme) | Espèce saisie | Date saisie | Localisation | Photo | Statut |
|---|---|---|---|---|---|---|---|
| OBS-28-041207 | application | merle_du_bocage | Rainette verte | 12/04/2028 21:40 | point relevé, précision 10 m | oui | validée |
| OBS-28-041208 | application | merle_du_bocage | Rainette verte | 12/04/2028 21:40 | point relevé, précision 10 m | oui | en attente |
| OBS-28-052316 | formulaire | Gilles_R | grenouille | « début mai » | centre de la commune (point placé par défaut) | non | en attente |
| OBS-28-060942 | formulaire | sittelle.torchepot | Salamandre tachetée | 09/06 | point placé sur la carte, précision 2 km | oui (un second validateur y voit un triton palmé) | validée |
| OBS-28-071105 | application | aube_sur_l_etang | Loutre d'Europe | 11/07/2028 06:15 | point relevé, précision 5 m, affiché sur la carte publique | oui | validée |
| OBS-28-090318 | formulaire | Gilles_R | crapaud | 03/09/28 | centre de la commune (point placé par défaut) | non | validée |

**C. Contrôle de 1 000 observations de 2028 tirées au hasard (Mme CARVANDIER et deux validateurs, avril 2029)**

| Constat | Part des observations contrôlées |
|---|---|
| Observation reçue deux fois | 6 % |
| Espèce mal identifiée, corrigée par le contrôle (40 des 90 observations concernées avaient été validées) | 9 % |
| Localisation imprécise : précision supérieure à 1 km, ou point placé au centre de la commune | 18 % |
| Date incomplète ou en texte libre (« début mai », « 09/06 », « hier »), toutes transmises par le formulaire | 7 % |
| Observation sans photo | 41 % |

Aucune requête, aucun modèle de données et aucune règle de protection des espèces ne sont attendus.

### ANNEXE 2.2 – Trois questions de la directrice et une offre (note de Mme Sylvie ARMANTIER, chiffres et données disponibles, résumé d'une offre reçue, mai 2029)

**A. Note de la directrice**

« Les contributions de nos membres financent l'essentiel de nos dépenses, mais la billetterie, la boutique et les locations d'espaces (5,3 M€ en 2028) représentent environ un quart de nos produits, et « Nature en partage 2033 » nous demande d'accueillir des publics plus nombreux et plus divers. Je veux des réponses à trois questions.
1. Comment notre fréquentation a-t-elle évolué depuis 2023, mois par mois et par public, et sommes-nous sur la trajectoire des 450 000 entrées de 2033 ?
2. Qui sont les 9 500 titulaires du pass annuel ? Nous ne connaissons que leur nom et leur adresse. Y a-t-il parmi eux des groupes aux habitudes très différentes (fréquence et moment des visites, venue seul ou accompagné), à qui proposer des activités différentes ?
3. Pourquoi certaines séances du planétarium sont-elles complètes et d'autres à moitié vides, et combien de séances et de créneaux pour les classes faudra-t-il prévoir, période par période, pour ne plus refuser de classes ? »

**B. Quelques chiffres**

Entrées au muséum et spectateurs du planétarium (en milliers)

| Année | 2023 | 2024 | 2025 | 2026 | 2027 | 2028 |
|---|---|---|---|---|---|---|
| Visiteurs individuels | 185 | 205 | 215 | 222 | 228 | 235 |
| Élèves venus en groupes scolaires | 80 | 84 | 86 | 88 | 89 | 90 |
| Entrées des titulaires du pass annuel | 35 | 41 | 44 | 45 | 53 | 55 |
| **Entrées au muséum** | **300** | **330** | **345** | **355** | **370** | **380** |
| Spectateurs du planétarium | 92 | 98 | 101 | 104 | 107 | 110 |

2023 : janvier et février reconstitués à partir des totaux mensuels de l'ancienne billetterie. Entrées des titulaires du pass de 2023 et 2024 : estimations de la direction des publics, les passages n'étant enregistrés que depuis janvier 2025.

Entrées au muséum en 2028, par mois (en milliers)

| Mois | janv. | févr. | mars | avril | mai | juin | juil. | août | sept. | oct. | nov. | déc. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Entrées | 22 | 34 | 30 | 40 | 38 | 36 | 38 | 36 | 22 | 34 | 24 | 26 |
| dont élèves en groupes scolaires | 6 | 8 | 11 | 12 | 14 | 13 | 0 | 0 | 5 | 9 | 7 | 5 |

Planétarium en 2028 : 1 100 séances de 180 places, remplies en moyenne à environ 55 % ; 260 séances complètes, surtout le mercredi, le week-end et pendant les vacances scolaires ; 420 séances remplies à moins de la moitié, surtout les matins de semaine hors vacances. De mars à juin 2028, 350 demandes de classes ont été refusées faute de créneau au muséum et au planétarium, alors que des séances du matin restaient à moitié vides en janvier et en novembre.

**C. Les données disponibles**

| Données | Où elles se trouvent | Depuis | Remarques |
|---|---|---|---|
| Billets vendus et entrées (date, heure, catégorie de billet, canal de vente, code postal pour les achats en ligne) | billetterie, en mode SaaS | mars 2023 | avant mars 2023, l'ancienne billetterie ne fournissait que des totaux mensuels, avec d'autres catégories de billets, recopiés dans un tableur ; le muséum a rouvert en 2022 après sa rénovation |
| Réservations des groupes (établissement, niveau des élèves, effectif, date demandée, date obtenue, refus) | module de réservation des groupes | mars 2023 | les demandes refusées au téléphone ne sont enregistrées que depuis septembre 2027 |
| Titulaires du pass annuel (identité, adresse, date d'adhésion) et passages au contrôle d'entrée | billetterie | mars 2023 ; passages enregistrés depuis janvier 2025 | ni l'âge ni la composition du foyer ne sont demandés ; les personnes qui accompagnent un titulaire ne sont pas enregistrées |
| Séances du planétarium (date, heure, programme, places vendues) | billetterie | mars 2023 | les séances scolaires sont réservées par le module des groupes |
| Météo quotidienne de la métropole (températures, pluie) | données publiques en accès libre | plusieurs décennies | jamais rapprochée de la fréquentation |
| Calendrier des vacances scolaires et des jours fériés | publication officielle | — | ressaisi chaque année dans un tableur de la direction des publics |

Une chargée d'études de la direction des publics produit chaque mois un tableau des entrées à partir d'exports de la billetterie. Les chercheurs de la direction des collections et de la recherche pratiquent l'analyse statistique sur leurs données scientifiques, jamais sur celles des publics. Le Muséum n'a ni entrepôt de données ni outil d'analyse.

**D. Résumé de l'offre d'un prestataire, « La prévision clé en main par l'IA » (avril 2029)**

- « Notre intelligence artificielle prévoit la fréquentation de chaque journée et le remplissage de chaque séance, un an à l'avance, avec une fiabilité de 98 %. »
- « Aucune préparation des données : nous nous connectons à votre billetterie et copions toutes ses données, titulaires du pass compris, sur nos serveurs. Nous pouvons les utiliser pour améliorer notre modèle, au service de tous nos clients. »
- « Notre modèle a été mis au point sur les données de parcs de loisirs et de sites touristiques. »
- « Les prévisions vous sont livrées chaque semaine dans un tableau ; notre méthode est confidentielle. »
- « Abonnement de trois ans. »

Aucun calcul statistique, aucune requête, aucun nom de produit et aucune question de prix ne sont attendus ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 2.3 – La numérisation des collections (note de M. Corentin QUINTERAC, responsable de la numérisation, et projet de politique de conservation, mai 2029)

**A. Les fichiers du laboratoire de numérisation**

Depuis 2016, le laboratoire de numérisation du centre de conservation a photographié environ 120 000 spécimens et réalisé 600 modèles 3D de spécimens remarquables. Les métadonnées de chaque prise de vue (numéro d'inventaire du spécimen, date, technicien, appareil, réglages) sont saisies à part, dans un tableur du laboratoire.

| Catégorie de fichiers | Créés par | Volume en mai 2029 | Où ils sont stockés | À quoi ils servent | Conservation constatée |
|---|---|---|---|---|---|
| Fichiers bruts des prises de vue (plusieurs par spécimen, tels que sortis de l'appareil) | techniciens du laboratoire | 96 To | disques du laboratoire | produire l'image de référence | tous conservés depuis 2016 |
| Versions de travail des images (recadrages, retouches successives) | techniciens du laboratoire | 40 To | disques du laboratoire | aucun usage une fois l'image de référence validée | toutes conservées, sans limite |
| Images de référence (une ou deux par spécimen, retouchées, dans un format ouvert) | techniciens du laboratoire ; validées par le conservateur du domaine | 12 To | base d'images des conservateurs, hébergée par un laboratoire de l'université | publications, prêts, médiation, futur portail des collections | toutes conservées |
| Modèles 3D (modèle final et versions intermédiaires, 8 en moyenne par modèle) | techniciens du laboratoire | 24 To | disque du laboratoire | expositions, recherche, futur portail des collections | toutes les versions conservées |
| Données déposées par les chercheurs associés (photographies de terrain, mesures, images de microscope) | chercheurs associés aux programmes de recherche du Muséum | 28 To | disques du laboratoire ; espace de stockage de l'université | articles scientifiques | toutes conservées ; personne ne sait lesquelles servent encore |

**B. Constats de M. Corentin QUINTERAC**

- « Les disques du laboratoire sont remplis à 90 % : chaque année, nous en achetons de nouveaux. »
- « Personne ne décide de la suppression. Les techniciens n'osent rien effacer ; les conservateurs nous disent "ne jetez rien, on ne sait jamais" ; le service du numérique répond que ce n'est pas à lui de décider ; l'université garde nos fichiers sans qu'aucune durée n'ait été convenue. »
- « Aucun rôle n'est désigné : personne n'est responsable des fichiers, personne n'est chargé de les décrire et de les trier. Quand un chercheur quitte un programme, ses dossiers restent sur nos disques et plus personne ne sait ce qu'ils contiennent. »

**C. Projet de politique de conservation des fichiers de numérisation (rédigé par M. QUINTERAC en 2028, jamais validé)**

Les durées sont fixées par l'établissement et sont à prendre telles quelles.

| Catégorie | Usage courant | Archivage | Sort final |
|---|---|---|---|
| Fichiers bruts des prises de vue | jusqu'à la validation de l'image de référence ou du modèle 3D, puis 1 an | aucun | suppression |
| Versions de travail des images et versions intermédiaires des modèles 3D | jusqu'à la validation de l'image de référence ou du modèle final, puis 3 mois | aucun | suppression |
| Images de référence et modèles 3D finals, avec leurs métadonnées | tant que le spécimen figure dans les collections | copie d'archivage sur un second support, au centre de conservation, relue chaque année | conservation définitive |
| Données déposées par les chercheurs associés | durée du programme de recherche, puis 2 ans | remise au chercheur et à son établissement, ou archivage au Muséum des données qui documentent des spécimens | suppression des copies du laboratoire |

Règle commune : un fichier n'est supprimé qu'avec l'accord de la personne désignée pour en décider, et les métadonnées d'un fichier conservé sont enregistrées avec lui. Personne n'a encore été désigné.

Aucune règle du code du patrimoine, aucune durée légale et aucune analyse juridique ne sont attendues.

### ANNEXE 2.4 – Le suivi du service du numérique (demande de la directrice, constats de M. Nicolas DERSANVAL et dépenses du système d'information, avril 2029)

**A. Demande de la directrice**

« J'apprends les pannes par les plaintes des visiteurs et je découvre les dépenses du système d'information une fois par an. Je veux, chaque trimestre, une page pour le comité de direction : ce qui fonctionne pour les publics et pour les équipes, ce qui nous menace, ce que coûte le numérique et ce qu'il prépare pour « Nature en partage 2033 ». Pas un inventaire. »

**B. Constats du premier trimestre 2029 (janvier à mars)**

| Domaine | Constat |
|---|---|
| Suivi des incidents | aucun tableau de bord ; M. DERSANVAL note dans un tableur les incidents dont il a connaissance : 180 au premier trimestre (postes et impressions 70, comptes et accès 30, bornes interactives 25, billetterie 20, réseau et wi-fi 20, planétarium 15) ; les incidents reçus directement par les autres agents du service n'y figurent pas |
| Délais de résolution | 3 jours ouvrés en moyenne pour les incidents notés ; 50 incidents n'ont pas de date de résolution ; aucun délai n'est fixé |
| Billetterie en ligne (mode SaaS, disponibilité publiée par l'éditeur) | 99,9 % en janvier, 99,1 % en février, 100 % en mars ; en février, une panne de 6 heures un samedi des vacances d'hiver : aucune vente en ligne, longue file d'attente aux caisses du muséum |
| Planétarium | 7 séances annulées sur 280 programmées, pour une panne du logiciel de pilotage ou du projecteur |
| Bornes interactives des galeries | au 31 mars, 4 bornes sur 12 hors service, toutes depuis plus de deux mois |
| Sauvegardes | le serveur du logiciel de gestion des collections est sauvegardé chaque nuit ; aucune restauration d'essai n'a jamais été faite |
| Comptes des vacataires | 45 comptes ouverts pour les vacataires de l'accueil et de la médiation, dont 30 appartiennent à des vacataires partis et sont toujours actifs |

**C. Dépenses du système d'information de 2028, par poste (en k€)**

| Poste | Dépenses |
|---|---|
| Personnel du service du numérique (7 personnes) | 420 |
| Abonnements en mode SaaS (billetterie et réservation des groupes, messagerie, bureautique) | 250 |
| Maintenance des logiciels (gestion des collections, pilotage du planétarium) | 180 |
| Matériel (postes, réseau, serveur, bornes) | 150 |
| Site internet (agence) | 90 |
| Dépannages urgents par des prestataires | 70 |
| Études et projets nouveaux | 40 |
| **Total** | **1 200** |

Ces dépenses représentent un peu plus de 5 % des produits de 2028 ; les études et projets nouveaux représentent environ 3 % des dépenses du système d'information.

Aucune analyse d'écarts, aucune refacturation aux directions, aucun calcul de coût complet et aucun calcul exigeant une calculatrice ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines autour de la gouvernance des données (dont la qualité des données, les métadonnées, le stockage, les documents et contenus) ; il décrit notamment les rôles de propriétaire et d'intendant des données |
| Gestion des documents d'activité | ISO 15489-1, Information et documentation : gestion des documents d'activité (concepts et principes), édition de 2016 | norme qui pose les concepts et les principes de la gestion des documents d'activité : les documents sont gérés selon des règles écrites, de leur création à leur sort final (destruction ou conservation) |
| Tableau de bord du système d'information | IT Balanced Scorecard (Van Grembergen, 2001), modèle théorique | le tableau de bord équilibré appliqué au système d'information le juge sous plusieurs angles à la fois (contribution à l'organisation, utilisateurs, excellence opérationnelle, orientation future) ; chaque indicateur a une formule, une source, une fréquence et une cible |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; application générale depuis le 2 août 2026 ; aucun classement d'un système n'est attendu |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des visiteurs (billetterie en ligne, pass annuel), des enseignants qui réservent pour leurs classes, des observateurs volontaires (identité, pseudonyme, observations localisées), des chercheurs associés et des agents sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées ; aucune analyse juridique n'est attendue |

### Travail à faire

« Nature en partage 2033 » veut ouvrir les collections, élargir les publics et développer les sciences participatives avec les universités. Or les observations des volontaires ne sont pas assez fiables pour la recherche, la directrice se pose sur ses publics des questions que personne ne sait traiter, les fichiers de numérisation s'accumulent sans que personne décide de leur sort, et le service du numérique n'est suivi par aucun tableau de bord. Mme ARMANTIER vous demande de fiabiliser, d'analyser et de gouverner les données et de piloter le service du numérique. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – La qualité des observations des sciences participatives (4 points)**

Présentez la gouvernance de la qualité des données : dimensions de la qualité, en vous appuyant sur ISO/IEC 25012, dictionnaire de données, cycle de vie et rôles. Diagnostiquez ensuite, à partir de l'annexe 2.1, la qualité des observations selon quatre dimensions, en donnant pour chacune un constat tiré de l'annexe 2.1, sa cause et sa conséquence pour l'établissement. Rédigez enfin l'entrée du dictionnaire de données pour trois attributs d'une observation (définition, format, règle de validité, source et propriétaire), proposez trois règles de contrôle, à la saisie ou à la validation, et un indicateur de qualité des observations, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune requête, aucun modèle de données et aucune règle de protection des espèces ne sont attendus.

**2.2 – Les méthodes d'analyse au service des publics (4 points)**

Présentez les analyses descriptive, exploratoire et prédictive, et leur adaptation au modèle d'un établissement public culturel dont une partie des ressources est propre. Associez ensuite chacune des trois questions de la directrice (annexe 2.2) à une méthode d'analyse, en précisant les données mobilisées, une limite tirée de l'annexe et une condition d'organisation. Appréciez enfin l'offre du prestataire, en relevant trois points de vigilance, et indiquez la suite que vous proposez à la directrice. Aucun calcul statistique, aucune requête, aucun nom de produit et aucune question de prix ne sont attendus.

**2.3 – Le cycle de vie des fichiers de numérisation (2 points)**

Présentez les étapes du cycle de vie des données et les rôles de la gouvernance de l'information selon le DAMA-DMBOK. Décrivez ensuite, à partir des annexes 2.3 et 2.5, le cycle de vie de deux catégories de fichiers de numérisation, de leur création à leur suppression ou à leur archivage, en appliquant le projet de politique de conservation. Attribuez enfin, pour les fichiers de numérisation, les rôles de propriétaire, d'intendant, de producteur et de dépositaire, en précisant ce que fait chacun. Aucune règle du code du patrimoine, aucune durée légale et aucune analyse juridique ne sont attendues.

**2.4 – Le tableau de bord trimestriel du service du numérique (2 points)**

Présentez la construction d'un tableau de bord du système d'information qui équilibre performance, risques et coûts. Construisez ensuite, à partir des annexes 2.4 et 2.5, le tableau de bord trimestriel du service du numérique destiné au comité de direction : quatre axes, un indicateur par axe justifié par un constat de l'annexe 2.4, dont deux précisés par leur formule, leur source, leur fréquence, leur cible et leur axe. Aucune analyse d'écarts et aucun calcul au-delà d'une lecture des tableaux ne sont attendus.
