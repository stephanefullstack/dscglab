# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 124

**DOSSIER 1 – ORIENTER, GOUVERNER ET FAIRE CONVERGER LE SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 42, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2029. SOLMÉRAN est une société anonyme familiale non cotée, à directoire et conseil de surveillance, fondée en 1974, dont le siège est à Ardoncelle, une ville moyenne de l'ouest de la France. Elle fabrique sur mesure des fenêtres, des portes d'entrée et des baies coulissantes en PVC, en aluminium et en bois dans trois usines, et les vend à 92 % par un réseau de 1 600 artisans poseurs indépendants, dont 240 adhèrent au réseau « Partenaires SOLMÉRAN », et à 8 % par des négoces de matériaux ; elle ne vend pas directement aux particuliers, mais son site leur propose un configurateur qui transmet leurs projets aux artisans. En janvier 2027, elle a racheté PELTRIER Fermetures, fabricant de volets roulants motorisés et de portes de garage, devenu sa filiale à 100 % ; depuis 2025, une partie des volets de PELTRIER peut être pilotée par une application. En 2028, le groupe a fabriqué 380 000 menuiseries et 90 000 volets et portes de garage, et réalisé un chiffre d'affaires de 260 M€, dont 55 M€ pour PELTRIER. Il emploie 1 350 salariés, dont 1 000 dans ses quatre usines. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « SOLMÉRAN 2031 », adopté par le conseil de surveillance en 2028, fixe quatre objectifs : réussir l'intégration de PELTRIER ; renforcer le réseau d'artisans face aux plateformes de mise en relation avec les particuliers ; réduire les délais et les erreurs de commande ; réduire l'empreinte environnementale du groupe, y compris celle de son numérique. Le système d'information de SOLMÉRAN comprend un progiciel de gestion intégré pour la production, les achats, la comptabilité et la paie, un configurateur-chiffreur en ligne utilisé par les artisans pour établir leurs devis et passer leurs commandes, un outil de gestion de la relation client, le site et son configurateur pour les particuliers, un logiciel de pilotage des ateliers et de nombreux tableurs ; PELTRIER conserve son propre progiciel, son extranet de commande, son outil de service après-vente et l'application des volets connectés, hébergée chez un fournisseur d'informatique en nuage. Une entreprise de services du numérique assure l'infogérance des serveurs et du réseau du groupe. La direction des systèmes d'information du groupe compte 28 personnes ; les dépenses du système d'information se sont élevées à environ 5,2 M€ en 2028.

Vous êtes le (la) responsable de la transformation numérique du groupe, recruté(e) en septembre 2028 et rattaché(e) à la présidente du directoire, Mme Hélène DUVERGNAC ; vous travaillez avec le directeur des systèmes d'information du groupe, M. Loïc VANDRESSE. La présidente du directoire vous confie trois travaux : orienter, gouverner et faire converger le système d'information du groupe (dossier 1) ; organiser, analyser et valoriser les données et répartir les coûts du SI (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe SOLMÉRAN et chiffres clés

SOLMÉRAN est une société anonyme familiale non cotée, à directoire et conseil de surveillance, fondée en 1974. Son siège et son usine principale sont à Ardoncelle, ville moyenne de l'ouest de la France. Son capital est détenu à 85 % par la famille fondatrice et à 15 % par des cadres dirigeants. La présidente du directoire est Mme Hélène DUVERGNAC, petite-fille du fondateur ; le directeur des systèmes d'information du groupe est M. Loïc VANDRESSE. Depuis janvier 2027, SOLMÉRAN détient 100 % de PELTRIER Fermetures, société par actions simplifiée. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos. L'activité connaît deux pics, au printemps et à l'automne.

**Les produits, les usines et les volumes de 2028**

| Société | Produits | Usines | Volumes 2028 |
|---|---|---|---|
| SOLMÉRAN | fenêtres, portes d'entrée et baies coulissantes sur mesure, en PVC, en aluminium et en bois | trois usines, dont l'usine principale d'Ardoncelle | 380 000 menuiseries |
| PELTRIER Fermetures | volets roulants motorisés et portes de garage ; depuis 2025, une partie des volets peut être pilotée par une application | une usine | 90 000 volets et portes de garage |
| Groupe | | quatre usines | |

**Les canaux de vente**

- SOLMÉRAN vend 92 % de ses produits par un réseau de 1 600 artisans poseurs indépendants, dont 240 adhèrent au réseau « Partenaires SOLMÉRAN », et 8 % par des négoces de matériaux.
- Le groupe ne vend pas directement aux particuliers ; le site de SOLMÉRAN leur propose un configurateur qui transmet leurs projets aux artisans.

**Les chiffres clés de 2028**

| Donnée | SOLMÉRAN | PELTRIER Fermetures | Groupe |
|---|---|---|---|
| Chiffre d'affaires | 205 M€ | 55 M€ | 260 M€ |
| Salariés | | | 1 350, dont 1 000 dans les quatre usines |
| Direction des systèmes d'information | | | 28 personnes |
| Dépenses du système d'information | | | environ 5,2 M€ |

**Le système d'information en quelques lignes**

- SOLMÉRAN : un progiciel de gestion intégré pour la production, les achats, la comptabilité et la paie ; un configurateur-chiffreur en ligne, avec lequel les artisans établissent leurs devis et passent leurs commandes ; un outil de gestion de la relation client ; le site et son configurateur pour les particuliers ; un logiciel de pilotage des ateliers ; de nombreux tableurs.
- PELTRIER Fermetures : son propre progiciel ; son extranet de commande ; son outil de service après-vente ; l'application des volets connectés, hébergée chez un fournisseur d'informatique en nuage.
- Une entreprise de services du numérique (ESN) assure l'infogérance des serveurs et du réseau du groupe.

**Le plan « SOLMÉRAN 2031 » (adopté par le conseil de surveillance en 2028)**

1. Réussir l'intégration de PELTRIER.
2. Renforcer le réseau d'artisans face aux plateformes de mise en relation avec les particuliers.
3. Réduire les délais et les erreurs de commande.
4. Réduire l'empreinte environnementale du groupe, y compris celle de son numérique.

### ANNEXE 1.2 – « Les artisans passeront-ils encore par nous ? » (note de Mme Nadège FLAVIGNOT, directrice commerciale du groupe, et extraits d'un écho de la presse professionnelle, février 2029)

**A. Extraits d'un écho paru dans une revue professionnelle de la menuiserie (fictif), janvier 2029**

« Les plateformes de mise en relation entre particuliers et artisans gagnent la rénovation des fenêtres. D'après une enquête de la profession, 8 % des projets de particuliers passaient par l'une d'elles en 2026, et 15 % en 2028. Les deux plus actives, DEVISTRAL et CHANTIVO, proposent un devis instantané : le particulier photographie ses fenêtres avec son téléphone, une intelligence artificielle générative estime les dimensions, propose des modèles et rédige un devis en quelques minutes ; la plateforme attribue ensuite le chantier à un poseur de sa liste, qui lui verse une commission. Deux fabricants de menuiseries vendent déjà en direct sur ces plateformes, sous leur marque, avec des poseurs attribués par elles. D'autres misent sur l'image : deux fabricants proposent un configurateur en réalité augmentée qui montre au particulier, sur l'écran de son téléphone, la future fenêtre posée sur sa façade, avec ses couleurs. Enfin, les produits connectés intéressent de nouveaux acteurs : des fournisseurs d'énergie se disent prêts à utiliser les heures d'ouverture et de fermeture des volets pour proposer des économies de chauffage. »

**B. Note de Mme Nadège FLAVIGNOT, directrice commerciale du groupe**

- **Nos artisans** : un devis d'artisan demande aujourd'hui deux à trois semaines, entre la visite, la prise de mesures et le chiffrage avec notre configurateur-chiffreur. Le particulier qui obtient un prix en quelques minutes sur une plateforme arrive chez l'artisan avec ce prix en tête.
- **Les devis instantanés** : plusieurs adhérents du réseau ont repris des chantiers venus des plateformes ; selon eux, environ un devis instantané sur trois a dû être refait après la prise de mesures sur place (dimensions mal estimées, fenêtre non adaptée au mur, volet oublié).
- **Notre configurateur des particuliers** : il montre les modèles et les couleurs sur des images de catalogue ; il transmet le projet par courriel à un artisan du secteur, sans que personne ne sache ensuite si le particulier a été rappelé ni si le projet a abouti.
- **Les volets connectés** : l'application de PELTRIER permet au particulier d'ouvrir et de fermer ses volets à distance et de programmer des horaires ; quand un moteur tombe en panne, ni l'artisan qui l'a posé ni le service après-vente n'en sont informés par l'application.
- **Ce que nous vendons** : nos revenus proviennent de la vente de nos produits aux artisans et aux négoces ; nous ne facturons aucun service.
- **Témoignage de M. Thierry GALBRUNET, menuisier poseur, adhérent du réseau « Partenaires SOLMÉRAN » depuis 2012** : « Si les particuliers passent par une plateforme, je ne serai plus qu'un poseur payé à la tâche, qui pose la fenêtre que la plateforme a choisie. Ce que j'attends de SOLMÉRAN, ce sont des outils qui me fassent gagner la course au devis, pas un concurrent de plus. »

### ANNEXE 1.3 – « Qui décide du SI du groupe ? » (compte rendu de la réunion du directoire du 5 mars 2029 et constats du directeur des systèmes d'information)

**A. Extrait du compte rendu de la réunion du directoire du 5 mars 2029**

- **Mme Hélène DUVERGNAC, présidente du directoire** : « Le conseil de surveillance m'a fait savoir qu'il voulait savoir ce que le SI rapporte et ce qu'il coûte à la planète. Je suis incapable de lui répondre. »
- **M. Fabrice DAUMERIN, directeur général de PELTRIER Fermetures** : « Nos clients et nos produits ne sont pas ceux de SOLMÉRAN. Depuis le rachat, nous décidons nous-mêmes de nos outils, et cela fonctionne. »
- **Mme Nadège FLAVIGNOT, directrice commerciale du groupe** : « Les artisans découvrent les changements du configurateur-chiffreur le jour de leur mise en service. Ce sont pourtant eux qui s'en servent tous les jours. »
- **M. Loïc VANDRESSE, directeur des systèmes d'information du groupe** : « Je décide seul des priorités parce que personne d'autre ne veut s'en charger. »

**B. Constats de M. Loïc VANDRESSE**

- **Les décisions** : à Ardoncelle, le directeur des systèmes d'information fixe seul les priorités des projets et choisit les outils, à partir des demandes reçues par courriel. À PELTRIER, la direction de la filiale décide de ses outils sans en informer la DSI du groupe : en 2028, elle a renouvelé pour trois ans le contrat d'hébergement de l'application des volets connectés et acheté un module de son outil de service après-vente.
- **Le comité informatique** : créé en 2019, il réunissait le directoire et la DSI ; il ne s'est plus réuni depuis 2020.
- **Les artisans** : ils n'ont jamais été consultés sur le configurateur-chiffreur, ni avant ses évolutions ni après ; aucune enquête ne mesure leur satisfaction à l'égard des outils de commande.
- **L'ESN infogérante** : le contrat prévoit des niveaux de service, en particulier la disponibilité du configurateur-chiffreur et de l'extranet ; l'ESN envoie un rapport mensuel que personne n'examine ; aucun indicateur n'est suivi, alors que le configurateur-chiffreur a été indisponible deux journées entières en avril 2028, en plein pic de printemps.
- **La durabilité** : aucune décision informatique ne tient compte d'un critère environnemental ; par exemple, les postes de travail sont remplacés tous les quatre ans, qu'ils fonctionnent ou non, et l'hébergement de l'application des volets a été renouvelé sans que la durée de conservation des données ni la consommation d'énergie aient été examinées.
- **Le compte rendu au conseil de surveillance** : aucun indicateur sur le système d'information ne lui est présenté.

### ANNEXE 1.4 – Deux SI sous un même toit (inventaire des applications de commande, de relation avec les artisans et de service après-vente, établi par M. Loïc VANDRESSE, mars 2029)

**A. Inventaire (hors bureautique et outils de pilotage)**

| Application | Société | Fonctions | Utilisateurs | Observations |
|---|---|---|---|---|
| Progiciel de gestion intégré de SOLMÉRAN | SOLMÉRAN | commandes, production, achats, stocks, facturation, comptabilité, paie | services de SOLMÉRAN | fichier de 1 600 artisans clients et fichier des articles propres à SOLMÉRAN |
| Progiciel de PELTRIER | PELTRIER | commandes, planification de l'usine, achats, stocks, facturation, comptabilité, paie | services de PELTRIER | fichier de 1 100 artisans clients, dont 900 sont aussi clients de SOLMÉRAN, codés différemment ; fichier des articles propre |
| Configurateur-chiffreur en ligne | SOLMÉRAN | configuration des menuiseries, devis, commandes des artisans | artisans | développé et maintenu par la DSI ; propose depuis 2027 les volets de PELTRIER avec les fenêtres |
| Extranet de commande | PELTRIER | commandes de volets et de portes de garage | artisans | identifiants distincts de ceux du configurateur-chiffreur |
| Outil de gestion de la relation client | SOLMÉRAN | contacts, visites des commerciaux, animation du réseau « Partenaires SOLMÉRAN » | commerciaux de SOLMÉRAN | ne connaît ni les artisans de PELTRIER ni les projets transmis par le configurateur des particuliers ; les artisans n'y ont pas accès |
| Site et configurateur des particuliers | SOLMÉRAN | présentation des produits, projets des particuliers | particuliers | projets transmis par courriel aux artisans, sans suivi |
| Outil de service après-vente | PELTRIER | demandes des artisans, diagnostics, pièces, garanties | service après-vente de PELTRIER | demandes reçues par téléphone et par courriel ; les demandes sur les produits de SOLMÉRAN n'y figurent pas : elles sont traitées par courriel à Ardoncelle |
| Application des volets connectés | PELTRIER | pilotage des volets par les particuliers, programmation des horaires | particuliers | hébergée en nuage ; aucun lien avec l'outil de service après-vente |
| Logiciel de pilotage des ateliers | SOLMÉRAN | ordonnancement et suivi de la fabrication | trois usines de SOLMÉRAN | non déployé à l'usine de PELTRIER |

**B. Constats**

- **Les commandes mixtes** : environ une commande d'artisan sur quatre associe des fenêtres et des volets. Quand l'artisan commande les volets avec les fenêtres dans le configurateur-chiffreur, deux personnes du service clients de SOLMÉRAN impriment la commande et ressaisissent les volets dans le progiciel de PELTRIER ; des volets arrivent sur les chantiers avec des dimensions ou un coloris qui ne correspondent pas aux fenêtres.
- **Les artisans** : un artisan client des deux sociétés a deux identifiants, deux portails, deux factures et deux interlocuteurs ; il ne voit en ligne ni l'avancement de ses commandes, ni l'état de ses demandes de service après-vente, et appelle pour les connaître.
- **Les cartographies** : il n'existe aucune cartographie du système d'information du groupe ; chaque application a été choisie pour elle-même.
- **La bascule de PELTRIER** : le directoire a décidé en février 2029 que PELTRIER utiliserait le progiciel du groupe (annexe 1.6) ; un configurateur unique des fenêtres et des volets est prévu (annexe 1.5).

### ANNEXE 1.5 – Qui fera vivre le configurateur unique ? (note de M. Loïc VANDRESSE au directoire, mars 2029)

**A. Le besoin**

- Un configurateur unique des fenêtres et des volets doit remplacer, en 2029 et 2030, le configurateur-chiffreur de SOLMÉRAN et l'extranet de PELTRIER : une seule saisie pour un projet complet, avec les règles de compatibilité entre les menuiseries et les volets.
- **Des règles qui bougent** : les règles de configuration et de prix changent à chaque saison (nouveaux modèles, coloris, compatibilités, tarifs) ; personne ne sait encore quelles règles de PELTRIER seront conservées après la bascule sur le progiciel du groupe.
- **Un outil au cœur de la relation avec les artisans** : c'est avec lui que les artisans font leurs devis ; il doit rester disponible pendant les pics de printemps et d'automne, où il reçoit l'essentiel des commandes.
- **L'équipe** : la DSI compte six développeurs, qui connaissent les règles de configuration de SOLMÉRAN ; quatre d'entre eux sont occupés par la maintenance du configurateur-chiffreur actuel jusqu'à son remplacement.

**B. Les trois formules proposées**

| Formule | Description |
|---|---|
| 1 | Des développeurs de l'ESN infogérante sont mis à disposition de la DSI et payés au temps passé ; la DSI dirige les travaux avec ses six développeurs. |
| 2 | Une ESN construit le configurateur à partir d'un cahier des charges, pour un prix ferme et une date de livraison fixés à la commande ; la maintenance est ensuite confiée à un prestataire, qui corrige les anomalies et réalise les évolutions demandées. |
| 3 | La DSI s'abonne au logiciel de configuration en ligne de l'éditeur CONFILANE, hébergé et mis à jour par l'éditeur, et le paramètre avec les règles du groupe ; les règles que le logiciel ne sait pas traiter sont développées par l'éditeur, à sa demande. |

Aucune analyse juridique n'est attendue, aucune procédure de choix d'un prestataire n'est à organiser et aucun chiffrage du projet n'est demandé.

### ANNEXE 1.6 – Basculer PELTRIER sur le progiciel du groupe (liste des tâches établie par M. Julien TAVERNOLLE, chef de projet de la DSI, mars 2029)

| Tâche | Contenu | Durée | Tâches antérieures | Ressource |
|---|---|---|---|---|
| A | Analyse des différences de fonctionnement entre les deux progiciels | 4 semaines | — | équipe progiciel, avec les utilisateurs clés de PELTRIER |
| B | Paramétrage du progiciel du groupe pour PELTRIER | 8 semaines | A | équipe progiciel |
| C | Reprise des données des articles et des artisans (rapprochement des 900 artisans communs) | 6 semaines | A | utilisateurs clés de PELTRIER, avec un analyste de données de la DSI |
| D | Interfaces entre le progiciel du groupe et le logiciel de pilotage des ateliers, pour l'usine de PELTRIER | 4 semaines | A | équipe progiciel |
| E | Tests | 4 semaines | B, C, D | équipe progiciel, avec les utilisateurs clés de PELTRIER |
| F | Formation des utilisateurs de PELTRIER | 2 semaines | E | utilisateurs clés de PELTRIER |
| G | Bascule | 1 semaine | F | équipe progiciel, utilisateurs clés de PELTRIER et ESN infogérante |
| H | Accompagnement après la bascule | 3 semaines | G | équipe progiciel |

Conventions :
- le projet commence le 1er juillet 2029, soit le lundi 2 juillet 2029 ; les durées sont en semaines entières, du lundi au vendredi ; une tâche commence le lundi qui suit la fin de la dernière de ses tâches antérieures, ou plus tard ;
- l'équipe progiciel compte quatre personnes ; elle est partagée avec un autre projet du groupe et ne peut donc conduire qu'une seule tâche du projet à la fois ;
- aucune bascule n'est possible pendant les pics d'activité (de mars à juin au printemps, en septembre et en octobre à l'automne), ni pendant la clôture annuelle des comptes (en décembre et en janvier) ;
- la formation doit précéder immédiatement la bascule, pour que les utilisateurs n'oublient pas ce qu'ils ont appris ;
- aucun calcul de marge et aucun chiffrage ne sont demandés.

### ANNEXE 1.7 – Quand les anciens partiront (témoignages recueillis à l'usine de PELTRIER, mars 2029)

**M. Yannick TRÉBOUVAL, directeur industriel de PELTRIER Fermetures** : « Sur la ligne de motorisation, M. Gérard BRISSONEL et M. Patrick LEMOUVIER règlent les moteurs des volets depuis plus de trente ans. Ils savent à l'oreille si un moteur est mal réglé, avant même de lancer le contrôle. M. BRISSONEL part à la retraite en septembre 2029 et M. LEMOUVIER en juin 2030. Leurs réglages des fins de course, ils les ont notés dans des carnets personnels, avec les astuces pour les anciens modèles ; il n'existe aucune procédure écrite. Les trois jeunes techniciens arrivés en 2028 apprennent en les regardant, quand la ligne leur en laisse le temps. »

**Mme Sandrine QUÉRANDEL, responsable du service après-vente de PELTRIER Fermetures** : « M. Alain CHAPTENOIS, notre technicien expert, part à la retraite en mars 2030. Quand un artisan nous appelle depuis un chantier, il pose trois ou quatre questions, fait faire un essai au téléphone et trouve la panne dans la plupart des cas sans déplacement. Personne d'autre ne sait le faire aussi bien. Les fiches techniques des produits existent, mais elles sont dispersées : certaines sur le réseau de l'usine, d'autres sur papier, d'autres encore dans la messagerie de M. CHAPTENOIS ; celles des modèles vendus avant 2015 sont incomplètes. Les jeunes techniciens passent beaucoup de temps à chercher, et rappellent souvent l'artisan. »

La gestion des compétences n'est pas à traiter.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Veille et analyse prospective | notions de cours | la veille technologique est une surveillance active des technologies et de leurs effets ; l'analyse prospective imagine les situations possibles à quelques années pour évaluer leurs effets sur le modèle économique et préparer les décisions |
| Intelligence artificielle générative | notion de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 | l'IA générative produit des contenus (textes, images, estimations) plausibles mais non garantis exacts ; l'AI Act suit une approche par les risques : depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA doivent assurer un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec une IA, marquage des contenus générés) |
| Gouvernance du système d'information | notion de cours ; COBIT 2019 (ISACA), référentiel de gouvernance et de management ; ISO/IEC 38500:2024, norme de lignes directrices pour la gouvernance des technologies de l'information | la direction évalue, oriente et surveille ; le management exécute ; les instances, les rôles, les règles de décision et les indicateurs rendent la gouvernance visible |
| Urbanisation | notion de cours | l'urbanisation organise le système d'information, comme une ville, en zones, quartiers et îlots faiblement couplés, reliés par des échanges maîtrisés ; une donnée de référence a un seul propriétaire |
| Contrats de prestation informatique | notions de cours | régie, forfait, infogérance, tierce maintenance applicative, logiciel en ligne loué (SaaS) |
| Diagramme de Gantt | notion de cours | représentation des tâches d'un projet par des barres sur un axe du temps, avec leurs antériorités, leurs ressources et des jalons |
| Gestion des connaissances | notion de cours ; modèle SECI (Nonaka et Takeuchi, 1995) | les connaissances sont tacites ou explicites ; selon le modèle SECI, elles se créent et se transmettent par quatre modes de conversion entre savoirs tacites et explicites |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des particuliers (dont les photos de leurs fenêtres), des utilisateurs des volets connectés, des artisans et des salariés sont protégées |

### Travail à faire

Les plateformes de mise en relation et les nouvelles technologies bousculent un modèle fondé sur les artisans ; personne ne décide ensemble du système d'information du groupe ; les deux sociétés ont chacune leurs applications, leurs portails et leur fichier d'artisans ; il faut choisir comment construire et faire vivre un configurateur unique, planifier la bascule de PELTRIER sur le progiciel du groupe et préserver le savoir de ceux qui partent. Mme DUVERGNAC vous demande d'orienter, de gouverner et de faire converger le système d'information du groupe. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – L'impact des technologies sur le modèle économique du groupe (3,5 points)**

Présentez ce qu'apporte une analyse prospective de l'impact des technologies sur un modèle économique, puis analysez, à partir de l'annexe 1.2, l'impact de trois évolutions technologiques (les devis instantanés produits par une IA générative sur les plateformes, les produits connectés, les configurateurs en réalité augmentée) sur quatre composantes du modèle économique du groupe (la proposition de valeur, les canaux, la relation avec les artisans, les sources de revenus). Proposez enfin deux orientations pour le système d'information. Aucune analyse stratégique générale du secteur et aucun calcul ne sont attendus.

**1.2 – La gouvernance du système d'information du groupe (2,5 points)**

Après avoir défini la gouvernance du système d'information, proposez, à partir de l'annexe 1.3, un dispositif de gouvernance du système d'information du groupe qui intègre ses parties prenantes clés : ses instances (composition, rôle, fréquence), deux indicateurs de performance, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et deux critères de durabilité à appliquer aux décisions. Aucun droit des sociétés n'est attendu.

**1.3 – L'urbanisation et la convergence des deux systèmes d'information (2,5 points)**

Après avoir défini l'urbanisation du système d'information, proposez, à partir de l'annexe 1.4, une cartographie urbanisée du système d'information du groupe en zones et en quartiers, en détaillant les îlots de deux quartiers. Proposez ensuite une trajectoire de convergence en deux étapes, puis présentez le rôle d'une gestion de la relation client partagée avec le réseau d'artisans. Aucun modèle de données et aucun détail technique des échanges ne sont attendus.

**1.4 – Le contrat du configurateur unique (1,5 point)**

Présentez, à partir de l'annexe 1.5, les types de contrats de prestation informatique auxquels correspondent les trois formules (régie, forfait, tierce maintenance applicative, logiciel en ligne), puis recommandez une formule, ou une combinaison de types de contrats, pour la construction du configurateur unique, puis pour sa vie après sa mise en service, en justifiant chacune par deux critères tirés du cas. Aucune analyse juridique n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le planning de la bascule de PELTRIER (1,5 point)**

Construisez, à partir de l'annexe 1.6, le diagramme de Gantt du projet de bascule de PELTRIER sur le progiciel du groupe (tâches, antériorités, ressources), placez-y deux jalons et indiquez la date de bascule compatible avec les contraintes de période, en la justifiant. Aucun calcul de marge n'est demandé.

**1.6 – Les savoirs des régleurs et du technicien expert (1,5 point)**

Distinguez, à partir de l'annexe 1.7, les savoirs tacites et les savoirs explicites en jeu, identifiez trois savoirs critiques, puis proposez, pour leur transmission, une action pour chacun des quatre modes du modèle SECI. La gestion des compétences n'est pas à traiter.
