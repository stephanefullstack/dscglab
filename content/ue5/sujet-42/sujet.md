# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 42

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ORIENTER, GOUVERNER ET FAIRE CONVERGER LE SYSTÈME D'INFORMATION | 13 points | 58 min |
| DOSSIER 2 | ORGANISER, ANALYSER ET VALORISER LES DONNÉES ET RÉPARTIR LES COÛTS DU SI | 13 points | 58 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 19 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation du groupe SOLMÉRAN et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | « Les artisans passeront-ils encore par nous ? » (note de Mme Nadège FLAVIGNOT, directrice commerciale du groupe, et extraits d'un écho de la presse professionnelle, février 2029) |
|  | Annexe 1.3 | « Qui décide du SI du groupe ? » (compte rendu de la réunion du directoire du 5 mars 2029 et constats du directeur des systèmes d'information) |
|  | Annexe 1.4 | Deux SI sous un même toit (inventaire des applications de commande, de relation avec les artisans et de service après-vente, établi par M. Loïc VANDRESSE, mars 2029) |
|  | Annexe 1.5 | Qui fera vivre le configurateur unique ? (note de M. Loïc VANDRESSE au directoire, mars 2029) |
|  | Annexe 1.6 | Basculer PELTRIER sur le progiciel du groupe (liste des tâches établie par M. Julien TAVERNOLLE, chef de projet de la DSI, mars 2029) |
|  | Annexe 1.7 | Quand les anciens partiront (témoignages recueillis à l'usine de PELTRIER, mars 2029) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Une fenêtre, trois descriptions (note de Mme Solène MARQUEVAL, responsable de l'administration des ventes de SOLMÉRAN, et exemple d'une commande, mars 2029) |
|  | Annexe 2.2 | Le tableau de bord que personne n'ouvre (note de M. Bastien CORDELAIN, contrôleur de gestion du groupe, liste des tableaux et demande de la directrice commerciale, mars 2029) |
|  | Annexe 2.3 | Vendre nos données ? (courrier de CALORDIS, constats du directeur des systèmes d'information, demandes reçues et positions, février et mars 2029) |
|  | Annexe 2.4 | Qui paie le SI ? (note de M. Bastien CORDELAIN, contrôleur de gestion du groupe, mars 2029) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Un audit attendu au tournant (extrait du procès-verbal du conseil de surveillance du jeudi 15 février 2029 et note de Mme Isabelle MORVENTIN, responsable de l'audit interne, février 2029) |
|  | Annexe 3.2 | Des bois et des attestations sur un registre partagé (proposition de SYLVANTRACE et constats du directeur des achats du groupe, février 2029) |
|  | Annexe 3.3 | Quand le configurateur s'arrête (récit de l'incident d'octobre 2028 et note de M. Loïc VANDRESSE, directeur des systèmes d'information du groupe, février 2029) |
|  | Annexe 3.4 | Le rançongiciel de novembre (rapport d'incident et organisation actuelle, établis par M. Loïc VANDRESSE, décembre 2028) |
|  | Annexe 3.5 | Un SI responsable pour « SOLMÉRAN 2031 » (note de Mme Hélène DUVERGNAC, présidente du directoire, et constats de M. Loïc VANDRESSE, mars 2029) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ORIENTER, GOUVERNER ET FAIRE CONVERGER LE SYSTÈME D'INFORMATION (13 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES ET RÉPARTIR LES COÛTS DU SI (13 points)

### ANNEXE 2.1 – Une fenêtre, trois descriptions (note de Mme Solène MARQUEVAL, responsable de l'administration des ventes de SOLMÉRAN, et exemple d'une commande, mars 2029)

**A. Une même commande décrite quatre fois (commande d'un artisan de février 2029)**

| Application | La fenêtre | Le volet commandé avec elle |
|---|---|---|
| Configurateur-chiffreur (saisie de l'artisan) | « Fenêtre PVC 2 vantaux oscillo-battant 1200 x 1350, vitrage renforcé » ; dans les zones de texte libre : « extérieur gris foncé mat », « poignée à clé » | choisi dans la liste des volets de PELTRIER proposée depuis 2027 : « volet roulant motorisé radio » ; coloris dans une zone de texte libre : « même coloris que la fenêtre » |
| Progiciel de gestion intégré de SOLMÉRAN | code article de douze caractères « FPV2OB120135 » ; options codées sur trois caractères (« G07 » pour le coloris, « PCL » pour la poignée), choisies par le service clients d'après le texte libre de l'artisan | absent |
| Logiciel de pilotage des ateliers | ordre de fabrication « FEN-PVC-2V », largeur 120 cm, hauteur 135 cm ; options recopiées du progiciel | absent |
| Progiciel de PELTRIER | absent | code « VRM-RAD-1250 », largeur du coffre 1 250 mm, coloris « anthracite 2 » |

**B. La note de Mme MARQUEVAL**

- **Les options** : les coloris, les poignées et les vitrages spéciaux sont saisis par les artisans en texte libre, soit environ quatre options sur dix. Le service clients les traduit en codes du progiciel ; « gris foncé mat » peut correspondre à deux coloris différents du catalogue.
- **Les règles de configuration** : les dimensions maximales de chaque modèle et les compatibilités entre ouvrants, vitrages et coloris sont codées dans le configurateur-chiffreur par la DSI. Les ateliers les recopient à la main dans leurs fiches de contrôle ; à chaque nouvelle saison, il faut deux à trois semaines pour que les fiches soient à jour. En septembre 2028, une dimension maximale réduite dans le configurateur-chiffreur n'avait pas été reportée dans l'une des usines.
- **Les codes des deux sociétés** : SOLMÉRAN code ses 38 coloris sur trois caractères ; PELTRIER désigne ses 24 coloris par un nom suivi d'un chiffre ; aucune table ne fait correspondre les deux. La fenêtre est décrite par sa largeur hors tout, le volet par la largeur de son coffre. Chaque service crée lui-même les articles dont il a besoin : un même produit porte parfois deux ou trois codes, et personne n'est chargé de les créer ni de les supprimer.
- **Les artisans et les négoces** : environ 500 artisans et la plupart des négoces établissent leurs devis avec leur propre logiciel de devis. Ils reçoivent deux fois par an, en janvier et en juillet, le catalogue sous la forme d'un fichier de tableur (références, libellés, prix), sans les règles de configuration ; leurs commandes arrivent par courriel ou en fichier joint et sont ressaisies par le service clients. Entre deux envois, des références sont supprimées ou modifiées sans qu'ils le sachent.
- **Les erreurs de commande** : en 2028, le groupe a reçu 100 000 commandes (80 000 pour SOLMÉRAN, 20 000 pour PELTRIER) ; 3 % d'entre elles, soit 3 000, comportaient une erreur constatée à la livraison ou à la pose. Le groupe refabrique alors à ses frais ; le coût des refabrications et des déplacements est estimé à 1,2 M€ pour 2028, et le chantier du particulier est retardé de trois semaines environ.

| Cause des erreurs de commande de 2028 | Part |
|---|---|
| Option saisie en texte libre mal interprétée | 35 % |
| Règle de configuration périmée dans les fiches de contrôle d'un atelier | 25 % |
| Volet ne correspondant pas à la fenêtre (dimensions, coloris) | 25 % |
| Référence d'un catalogue périmé (logiciels de devis des artisans et des négoces) | 15 % |
| **Ensemble** | **100 %** |

- **Mme MARQUEVAL** : « Chacun corrige dans son outil ; personne ne corrige à la source. »

### ANNEXE 2.2 – Le tableau de bord que personne n'ouvre (note de M. Bastien CORDELAIN, contrôleur de gestion du groupe, liste des tableaux et demande de la directrice commerciale, mars 2029)

**A. La note de M. CORDELAIN**

- **L'achat** : en mars 2027, la DSI a souscrit un abonnement de 60 licences à l'outil décisionnel PANORELLE, choisi après une démonstration de l'éditeur, sans que les directions commerciale, industrielle ou financière aient été consultées.
- **Les tableaux** : un stagiaire de la DSI a construit pendant l'été 2027 quarante tableaux, à partir des seules données du progiciel de SOLMÉRAN, rechargées chaque dimanche ; ni le configurateur-chiffreur, ni l'outil de gestion de la relation client, ni les applications de PELTRIER ne sont reliés à l'outil. Le stagiaire est parti en septembre 2027 sans laisser de description de ses calculs ; personne n'est chargé de faire évoluer les tableaux, et les demandes de modification restent sans réponse.
- **Les chiffres** : aucun indicateur n'a de définition écrite. Dans PANORELLE, le chiffre d'affaires est celui des factures de SOLMÉRAN ; dans les tableurs des commerciaux, c'est celui des commandes des deux sociétés, saisies par chaque commercial. Pour 2028, le chiffre d'affaires réalisé avec les adhérents du réseau « Partenaires SOLMÉRAN » est de 112 M€ selon PANORELLE et de 124 M€ selon le tableur de la direction commerciale. Au comité de direction de janvier 2029, les deux chiffres ont été présentés : la discussion a porté sur le bon chiffre, et aucune décision n'a été prise.
- **Les utilisateurs** : trois personnes ouvrent régulièrement PANORELLE (moi-même, le directeur industriel et une assistante des achats). Les douze commerciaux n'ont jamais été formés ; ils tiennent chacun leur tableur, qu'ils envoient chaque lundi par courriel à la direction commerciale.

**B. Les quarante tableaux de PANORELLE**

| Domaine | Nombre de tableaux | Ouvertures au 4e trimestre 2028 | Source |
|---|---|---|---|
| Ventes de SOLMÉRAN | 14 | 25 | progiciel de SOLMÉRAN (factures) |
| Production et ateliers | 9 | 140 | progiciel de SOLMÉRAN |
| Achats et stocks | 7 | 10 | progiciel de SOLMÉRAN |
| Finances | 6 | 75 | progiciel de SOLMÉRAN |
| Ressources humaines | 4 | 0 | progiciel de SOLMÉRAN (paie) |
| PELTRIER | 0 | — | — |
| **Ensemble** | **40** | **250** | |

**C. La demande de Mme Nadège FLAVIGNOT, directrice commerciale du groupe**

« Je veux suivre notre réseau d'artisans. Pour chaque artisan et pour l'ensemble du réseau "Partenaires SOLMÉRAN", je veux voir son activité (devis établis dans le configurateur-chiffreur, commandes, chiffre d'affaires avec les deux sociétés), ses erreurs de commande, nos délais de livraison, ses demandes de service après-vente et leur délai de traitement, et sa situation au regard du réseau (adhérent ou non, ancienneté, formations suivies). En 2028, 35 % des devis établis dans le configurateur-chiffreur sont devenus des commandes ; au printemps, nos délais de livraison ont été de sept semaines en moyenne, pour cinq semaines promises ; vingt adhérents ont quitté le réseau et vingt-cinq l'ont rejoint. Mes douze commerciaux préparent leurs visites avec leurs tableurs : je veux qu'ils arrivent chez l'artisan avec les mêmes chiffres que moi. »

**D. Où sont les données utiles**

| Donnée | Application qui la produit |
|---|---|
| Devis et commandes de menuiseries | configurateur-chiffreur |
| Commandes de volets et de portes de garage | extranet de commande de PELTRIER |
| Factures et dates de livraison | progiciel de SOLMÉRAN ; progiciel de PELTRIER |
| Visites des commerciaux, adhésion au réseau, formations suivies | outil de gestion de la relation client |
| Demandes de service après-vente | outil de service après-vente de PELTRIER ; messagerie du service clients d'Ardoncelle pour les produits de SOLMÉRAN |
| Erreurs de commande et refabrications | tableur de l'administration des ventes |

### ANNEXE 2.3 – Vendre nos données ? (courrier de CALORDIS, constats du directeur des systèmes d'information, demandes reçues et positions, février et mars 2029)

**A. Le courrier de CALORDIS, plateforme de rénovation énergétique (extraits, février 2029)**

« CALORDIS met en relation les particuliers qui veulent rénover leur logement avec les artisans de sa liste et les aide à monter leurs dossiers de travaux. Nous vous proposons d'acheter, pour 150 k€ par an pendant trois ans :
- les projets enregistrés par les particuliers dans votre configurateur depuis 2015, puis ceux des années à venir : nom, adresse, type et année de construction du logement, nombre et dimensions des fenêtres à remplacer, photos des fenêtres ;
- les données d'usage des volets connectés : heures d'ouverture et de fermeture de chaque volet, programmations, périodes d'activation du mode "absence", avec l'adresse du logement.
Nous les utiliserons pour proposer aux particuliers des travaux d'isolation et de remplacement de leurs menuiseries, réalisés par les artisans de notre liste, ainsi que des conseils d'économies de chauffage. »

**B. Les constats de M. Loïc VANDRESSE**

- **Les projets des particuliers** : le configurateur du site conserve 210 000 projets depuis son ouverture en 2015, dont 35 000 enregistrés en 2028. Le particulier y lit que son projet sera « transmis à un artisan de son secteur pour l'établissement d'un devis ». Personne ne sait quels projets ont abouti.
- **Les volets connectés** : environ 40 000 volets connectés sont en service dans 15 000 logements. Chaque ouverture et chaque fermeture est enregistrée avec son heure ; le fournisseur d'informatique en nuage conserve toutes ces données depuis 2025, sans durée fixée.
- **Les commandes et les garanties** : SOLMÉRAN garantit ses menuiseries dix ans ; PELTRIER garantit ses volets et ses portes de garage cinq ans. Un dossier de garantie réunit la commande, l'ordre de fabrication, les options, les photos du chantier et les échanges avec l'artisan ; pour les produits de SOLMÉRAN, il est dispersé entre le progiciel et la messagerie du service clients, et l'on ne retrouve pas toujours le dossier d'une fenêtre posée en 2020.
- **Le tri** : depuis 2015, aucune donnée n'a été triée ni supprimée, ni dans le configurateur du site, ni dans les progiciels, ni dans l'application des volets.

**C. Les demandes reçues**

- En janvier 2029, deux utilisateurs de volets connectés ont écrit au service après-vente de PELTRIER pour obtenir les données de leurs volets (horaires, programmations) et les confier à un autre service de gestion de leur logement. L'application ne permet pas d'exporter ces données ; aucune réponse ne leur a été donnée.

**D. Les positions**

- **M. Fabrice DAUMERIN, directeur général de PELTRIER Fermetures** : « 150 k€ par an pour des données que nous avons déjà : prenons-les. »
- **Mme Nadège FLAVIGNOT, directrice commerciale du groupe** : « CALORDIS confie les chantiers aux poseurs de sa liste. Lui vendre nos projets, c'est lui donner les clients de nos artisans. »

### ANNEXE 2.4 – Qui paie le SI ? (note de M. Bastien CORDELAIN, contrôleur de gestion du groupe, mars 2029)

**A. Les dépenses du système d'information de 2028 (en milliers d'euros)**

| Nature | Montant | Payé par |
|---|---|---|
| Personnel de la DSI (28 personnes) | 2 000 | SOLMÉRAN |
| Infogérance des serveurs et du réseau (ESN) | 900 | SOLMÉRAN |
| Licences, maintenance et abonnements | 1 000 | SOLMÉRAN |
| Postes de travail et matériel | 500 | SOLMÉRAN |
| Prestations de développement | 400 | SOLMÉRAN |
| Télécommunications | 300 | SOLMÉRAN |
| Hébergement en nuage de l'application des volets connectés et module de l'outil de service après-vente (achats décidés par PELTRIER) | 100 | PELTRIER |
| **Total** | **5 200** | SOLMÉRAN : 5 100 ; PELTRIER : 100 |

**B. La situation**

- Depuis le rachat, la DSI du groupe assure aussi les postes de travail, l'assistance aux utilisateurs, le réseau et la maintenance des applications de PELTRIER (progiciel, extranet, outil de service après-vente). Ces dépenses sont payées par SOLMÉRAN, qui ne les facture pas à sa filiale : PELTRIER ne paie que ce qu'elle achète elle-même, l'hébergement en nuage de l'application des volets et, en 2028, un module de son outil de service après-vente.
- Personne ne sait ce que chaque société consomme ; le budget de la DSI augmente chaque année, et chaque direction demande de nouveaux services sans en connaître le coût.

**C. Le projet : trois centres de coûts du SI et leurs inducteurs**

Les 5 100 k€ payés par SOLMÉRAN seraient regroupés dans trois centres de coûts, puis répartis entre SOLMÉRAN et PELTRIER selon un inducteur par centre. Les achats payés directement par PELTRIER restent en dehors de la répartition.

| Centre de coûts | Dépenses 2028 (k€) | Inducteur proposé | Volume 2028 SOLMÉRAN | Volume 2028 PELTRIER |
|---|---|---|---|---|
| Infrastructure et postes de travail (réseau, serveurs, postes, assistance) | 2 000 | nombre de postes de travail | 800 | 200 |
| Applications de gestion (progiciels, gestion de la relation client, pilotage des ateliers, service après-vente, outil décisionnel) | 1 800 | nombre d'utilisateurs | 450 | 150 |
| Portails et configurateurs (configurateur-chiffreur, extranet de commande, site et configurateur des particuliers) | 1 300 | nombre de commandes reçues | 80 000 | 20 000 |
| **Total** | **5 100** | | | |

Conventions : la répartition se fait au prorata des volumes de l'inducteur ; les montants sont des sommes rondes et ne demandent que des multiplications simples. La refacturation se ferait chaque trimestre, à partir des montants prévus en début d'année. Aucune règle comptable, aucune fiscalité et aucune analyse d'écarts ne sont à traiter.

**D. Les ratios des dépenses du SI au chiffre d'affaires (déjà calculés)**

| Périmètre | Dépenses du SI / chiffre d'affaires |
|---|---|
| Groupe, 2028 (5,2 M€ pour 260 M€) | 2 % |
| PELTRIER avant le rachat, 2026 (0,5 M€ pour 50 M€) | 1 % |
| Repère de la profession : industriels de taille comparable (valeur fictive, à usage pédagogique) | de 1,5 % à 2,5 % |

**E. Les positions**

- **M. Fabrice DAUMERIN, directeur général de PELTRIER Fermetures** : « Nous n'avons rien demandé. Avant le rachat, notre informatique nous coûtait 1 % de notre chiffre d'affaires. »
- **M. Loïc VANDRESSE, directeur des systèmes d'information du groupe** : « Mon budget est vu comme une charge de SOLMÉRAN ; personne ne sait à quoi il sert ni à qui. »

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données de référence | notion de cours | données partagées et stables (produits, options, tiers) gérées dans un référentiel unique, avec un propriétaire, et diffusées aux applications qui les utilisent |
| Qualité des données | notion de cours ; ISO/IEC 25012, norme qui décrit un modèle de qualité des données | dimensions usuelles : exactitude, complétude, unicité, cohérence, actualité, accessibilité |
| Gestion des données | DAMA-DMBOK (DAMA International), 2e édition (2017), révisée en 2024 : référentiel de bonnes pratiques | il organise la gestion des données en onze domaines de connaissance autour de la gouvernance des données, dont la qualité, les données de référence, l'intégration et l'interopérabilité, l'entrepôt et l'informatique décisionnelle |
| Interopérabilité | notion de cours | capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle est technique (formats, interfaces) et organisationnelle (responsabilités, règles communes, mises à jour) |
| Informatique décisionnelle | notion de cours | démarche qui collecte, nettoie, intègre, stocke et restitue les données pour aider à la décision ; un tableau de bord réunit un petit nombre d'indicateurs choisis pour piloter un objectif |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des particuliers, des utilisateurs des volets connectés, des artisans et des salariés sont protégées ; elles sont collectées pour des finalités déterminées et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire et conservées le temps nécessaire à la finalité ; le responsable du traitement tient un registre de ses traitements |
| Données des produits connectés | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12 septembre 2025 | l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la transmission à un tiers de son choix ; les produits connectés mis sur le marché après le 12 septembre 2026 doivent être conçus pour que ces données soient, par défaut, accessibles à l'utilisateur |
| Monétisation des données | autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? », 17 novembre 2025 | céder un droit de propriété sur ses données personnelles n'est pas possible dans le cadre légal actuel, et l'on ne renonce pas à ses droits sur ses données ; selon un sondage qu'elle présente, environ un tiers des personnes refusent de vendre leurs données, quel qu'en soit le prix |
| Cycle de vie et conservation | notion de cours | une donnée passe par la création, le stockage, l'usage, l'archivage et la suppression ; elle est conservée tant que sa finalité le justifie, puis archivée ou supprimée |
| Contrôle de gestion du SI | notion de cours | les dépenses du SI sont regroupées en centres de coûts ; la refacturation interne les impute aux entités qui consomment les services, selon des inducteurs (postes, utilisateurs, commandes) |

### Travail à faire

Les données des produits sont décrites différemment dans chaque application et les erreurs de commande coûtent cher ; l'outil décisionnel acheté en 2027 n'est presque pas utilisé, alors que la direction commerciale veut suivre son réseau d'artisans ; une plateforme propose d'acheter les données des particuliers et des volets connectés ; SOLMÉRAN paie seule le système d'information du groupe. Mme DUVERGNAC vous demande d'organiser, d'analyser et de valoriser les données et de répartir les coûts du SI. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données de configuration des produits (4 points)**

Relevez, à partir de l'annexe 2.1, trois défauts de structuration des données de configuration des produits et rattachez chacun à une dimension de la qualité des données. Après avoir défini les données de référence, proposez une organisation de ces données : un référentiel des produits, des options et des règles de configuration, un identifiant commun aux deux sociétés, l'application maîtresse et les responsables des données, et la circulation de ces données vers les progiciels et le logiciel de pilotage des ateliers. Présentez enfin deux conditions d'interopérabilité avec les logiciels de devis des artisans et des négoces, l'une technique, l'autre organisationnelle. Aucun modèle de données, aucune requête, aucun détail technique des échanges et aucun produit du marché ne sont attendus.

**2.2 – L'outil décisionnel et le tableau de bord du réseau d'artisans (4 points)**

a) Expliquez, à partir de l'annexe 2.2, pourquoi PANORELLE n'est presque pas utilisé, en montrant que l'informatique décisionnelle est une démarche organisationnelle et non un simple outil : identifiez trois conditions qui ont manqué. Précisez ensuite deux limites des outils décisionnels.

b) Concevez sur papier le tableau de bord du réseau d'artisans demandé par Mme FLAVIGNOT : ses deux pages (contenu et destinataires), ses filtres, et trois indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun calcul statistique, aucune requête et aucun produit du marché ne sont attendus.

**2.3 – L'offre de CALORDIS (2,5 points)**

Présentez, à partir des annexes 2.3 et 2.5, les exigences qui encadrent la conservation et la valorisation des projets des particuliers, des données des volets connectés, des commandes et des dossiers de garantie. Appréciez ensuite l'offre de CALORDIS selon trois critères (les risques, les conditions à poser, la valeur pour le groupe et pour le réseau d'artisans), puis formulez votre recommandation, en y incluant la réponse aux deux utilisateurs des volets. Aucune analyse juridique, aucune base légale à qualifier et aucune qualification des parties ne sont attendues ; la sécurité des données des volets n'est pas à traiter.

**2.4 – La répartition des coûts du SI (2,5 points)**

Après avoir présenté les centres de coûts du système d'information et le principe de la refacturation interne, répartissez, à partir de l'annexe 2.4, les dépenses des trois centres de coûts entre SOLMÉRAN et PELTRIER selon les inducteurs proposés. Interprétez ensuite les ratios des dépenses du SI au chiffre d'affaires, puis présentez deux effets attendus de la refacturation. Aucune règle comptable, aucune fiscalité et aucune analyse d'écarts ne sont attendues.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – Un audit attendu au tournant (extrait du procès-verbal du conseil de surveillance du jeudi 15 février 2029 et note de Mme Isabelle MORVENTIN, responsable de l'audit interne, février 2029)

**A. Extrait du procès-verbal du conseil de surveillance**

« Le conseil a pris connaissance d'une lettre commune de douze adhérents du réseau "Partenaires SOLMÉRAN" et du relevé des réclamations écrites des artisans. En 2028, le groupe a reçu 180 réclamations écrites d'artisans, contre 60 en 2027 : 90 portent sur les délais de livraison, 50 sur des commandes modifiées sans que l'artisan en soit prévenu, 40 sur un prix facturé différent de celui du devis établi dans le configurateur-chiffreur. Le troisième objectif de "SOLMÉRAN 2031" est en jeu. Le conseil demande au directoire de faire auditer la chaîne qui va du configurateur-chiffreur à la facture : devis, commande, modifications, ordre de fabrication, livraison, facturation. Le rapport lui sera présenté lors de sa séance du jeudi 21 juin 2029. »

**B. Note de Mme Isabelle MORVENTIN, responsable de l'audit interne, à la présidente du directoire**

- **Notre équipe** : le service d'audit interne compte deux personnes, une ancienne comptable et moi-même ; il est rattaché au directeur administratif et financier, dont dépend le service de facturation. Aucune de nous deux n'est spécialiste des systèmes d'information. Notre plan d'audit de 2029 comprend déjà deux missions, sur les stocks et sur les achats.
- **L'appui proposé** : le cabinet VALTRENNE Conseil propose de nous adjoindre un auditeur des systèmes d'information pour quinze jours de travail, pour 25 k€.
- **La chaîne à auditer** : le configurateur-chiffreur, développé et maintenu par la DSI, fonctionne sur les serveurs infogérés par l'ESN ; les commandes passent ensuite dans le progiciel de gestion intégré, où le service clients peut les modifier, puis dans le logiciel de pilotage des ateliers ; les factures sont émises par le progiciel à la livraison.
- **Les données** : les journaux du configurateur-chiffreur (connexions, devis, commandes, modifications) ne sont conservés que trente jours ; les réclamations portent pourtant sur des commandes de l'automne 2028. La DSI remplace les grilles de prix à chaque saison, sans conserver les précédentes : on ne sait plus quel prix s'appliquait à la date d'un devis. Dans le progiciel, une modification de commande garde son auteur et sa date, mais pas son motif.
- **Les positions** :
  - Mme Nadège FLAVIGNOT, directrice commerciale du groupe : « Cet audit est inutile : nous savons tous que le configurateur-chiffreur ne suit pas. Et je ne mobiliserai pas le service clients en plein printemps. »
  - M. Loïc VANDRESSE, directeur des systèmes d'information du groupe : « Je veux bien ouvrir le configurateur-chiffreur aux auditeurs, mais je crains qu'ils ne cherchent un coupable. »
- **Un précédent** : en 2025, notre service a audité la fixation des prix et formulé trois recommandations : conserver l'historique des grilles de prix, faire valider chaque changement de prix par la direction commerciale, contrôler chaque mois un échantillon de factures au regard des devis. Aucune n'a été appliquée ; aucun responsable ni aucune échéance n'avaient été désignés, et personne n'a demandé où elles en étaient.

Aucune démarche complète de la mission n'est à présenter ; aucune norme d'audit, aucun audit légal, aucune écriture et aucune règle comptable ne sont attendus.

### ANNEXE 3.2 – Des bois et des attestations sur un registre partagé (proposition de SYLVANTRACE et constats du directeur des achats du groupe, février 2029)

**A. Ce qui se passe aujourd'hui**

- **Les bois certifiés** : en 2028, 38 000 menuiseries en bois, soit 10 % des menuiseries, ont été fabriquées dans l'une des trois usines de SOLMÉRAN, à partir de bois achetés à cinq scieries et acheminés par trois transporteurs. Des négoces et des bailleurs sociaux, clients des artisans, demandent la preuve que le bois provient de forêts gérées durablement. Aujourd'hui, chaque scierie envoie par courriel un certificat au format PDF pour chaque lot, et l'usine ressaisit le numéro du lot dans le progiciel ; les lots ne portent qu'une étiquette papier. Lors de sa visite annuelle de 2028, l'organisme qui contrôle la certification des bois a relevé quinze lots dont le certificat ne pouvait pas être rattaché à une livraison. Deux des cinq scieries, petites entreprises familiales, n'ont qu'un ordinateur au bureau.
- **Les attestations de performance thermique** : avec chaque chantier, l'artisan remet au particulier une attestation de performance thermique des menuiseries posées, établie par SOLMÉRAN au format PDF ; 120 000 attestations ont été établies en 2028. Les particuliers la présentent notamment aux organismes qui financent leurs travaux de rénovation. En 2028, 25 attestations falsifiées (performances modifiées) ont été signalées à SOLMÉRAN par ces organismes, qui ne disposent d'aucun moyen de vérifier une attestation.

**B. Extrait de la proposition de SYLVANTRACE, jeune entreprise de registres distribués**

« Nous proposons deux usages d'un même registre distribué :
1. la traçabilité des bois certifiés : chaque scierie inscrit chaque lot (certificat, essence, volume) depuis notre application, chaque transporteur inscrit sa prise en charge et sa livraison, et l'usine inscrit la réception ; l'origine de chaque menuiserie en bois peut ainsi être prouvée jusqu'à la forêt ;
2. la certification des attestations de performance thermique : l'empreinte numérique de chaque attestation est inscrite dans le registre au moment où SOLMÉRAN l'établit ; un code imprimé sur l'attestation permet à quiconque de vérifier qu'elle n'a pas été modifiée. Aucune donnée personnelle du particulier n'est inscrite dans le registre.

Le registre serait une blockchain de consortium, dont nous ferions fonctionner les nœuds au début, puis ouverte aux nœuds des scieries et de SOLMÉRAN ; son mécanisme de consensus consomme peu d'énergie. Nos frais : 40 k€ par an pour les deux usages. »

**C. Le constat du directeur des achats du groupe**

« Avant d'aller plus loin, exigeons de SYLVANTRACE un certificat de conformité à la norme ISO 22739. Et pourquoi ne pas simplement ouvrir aux scieries et aux transporteurs une base de données sur nos serveurs ? »

Aucun développement, aucun contrat intelligent, aucun cryptoactif et aucune fiscalité ne sont à traiter ; aucune règle sur les produits de construction, sur la certification des bois ou sur les aides à la rénovation n'est attendue.

### ANNEXE 3.3 – Quand le configurateur s'arrête (récit de l'incident d'octobre 2028 et note de M. Loïc VANDRESSE, directeur des systèmes d'information du groupe, février 2029)

**A. Le récit de l'incident**

- **Lundi 9 octobre 2028, 9 h** : une mise à jour des grilles de prix de l'automne, installée en pleine journée, rend la base du configurateur-chiffreur inutilisable. La base est restaurée à partir de la sauvegarde de la nuit précédente : le configurateur-chiffreur est rétabli le mercredi 11 octobre à 9 h, après deux jours d'indisponibilité ; une soixantaine de commandes reçues le lundi entre 8 h et 9 h sont perdues et doivent être demandées de nouveau aux artisans.
- **Les commandes** : pendant deux jours, les artisans passent leurs commandes par téléphone et par courriel ; le service clients en ressaisit 900 dans le progiciel ; environ 70 comportent une erreur (environ 8 %, contre 3 % d'habitude). Trois adhérents du réseau « Partenaires SOLMÉRAN » disent avoir commandé ces jours-là chez un autre fabricant.
- **Les usines** : les usines de SOLMÉRAN disposent d'une journée d'ordres de fabrication d'avance. Le mercredi 11 octobre au matin, troisième jour, deux des trois usines n'ont plus d'ordre de fabrication : 300 opérateurs restent sans travail pendant une demi-journée.
- **La facturation** : occupé par les ressaisies jusqu'au vendredi 20 octobre, le service clients n'a pas contrôlé à temps les livraisons à facturer ; la facturation d'une semaine de livraisons a été décalée d'une semaine.
- **Le service après-vente** : pour les produits de SOLMÉRAN, les demandes de service après-vente arrivent par courriel au service clients ; 400 demandes se sont accumulées et ont été traitées avec une semaine de retard, dont une quarantaine d'urgences (fenêtre ou porte d'entrée qui ne ferme plus, logement qui ne peut plus être fermé à clé).

**B. La note de M. Loïc VANDRESSE**

| Processus | Applications | Repères de 2028 |
|---|---|---|
| Prise de commande | configurateur-chiffreur ; progiciel de gestion intégré | environ 450 commandes par jour ouvré pendant les pics, 250 en dehors ; une commande de SOLMÉRAN vaut en moyenne 2 500 € : environ 1,1 M€ de commandes par jour ouvré pendant les pics, 0,6 M€ en dehors |
| Ordonnancement des usines | progiciel de gestion intégré ; logiciel de pilotage des ateliers | une journée d'ordres de fabrication d'avance ; production des trois usines de SOLMÉRAN : environ 0,9 M€ par jour ouvré |
| Facturation | progiciel de gestion intégré | environ 0,9 M€ facturés par jour ouvré ; l'inventaire des en-cours des usines est établi au 31 décembre à partir du logiciel de pilotage des ateliers |
| Service après-vente | messagerie du service clients (SOLMÉRAN) ; outil de service après-vente (PELTRIER) | environ 200 demandes par jour ouvré pour le groupe, dont 10 % d'urgences |

- **Les périodes de l'année** : pics d'activité de mars à juin au printemps, en septembre et en octobre à l'automne ; clôture annuelle des comptes de la fin de décembre à la fin de janvier. L'incident d'octobre est survenu à moins de trois mois de la clôture : s'il s'était produit dans la dernière semaine de décembre, les livraisons de cette semaine n'auraient pas été facturées avant le 31 décembre et l'inventaire des en-cours n'aurait pas pu être établi à partir du logiciel de pilotage des ateliers.
- **Ce qui manque** : le groupe n'a jamais conduit d'analyse d'impact sur l'activité ; aucune durée maximale d'interruption admissible n'est fixée pour aucun processus. Le contrat de l'ESN prévoit une disponibilité des serveurs de 99 % par mois, sans délai de rétablissement. Aucune procédure de fonctionnement en mode dégradé n'est écrite. Les mises à jour du configurateur-chiffreur sont installées à toute période de l'année, y compris pendant les pics.
- **Ma proposition** : conduire l'analyse d'impact sur l'activité des quatre processus, puis apprécier les risques qui pèsent sur eux avec une démarche reconnue, EBIOS Risk Manager ou ISO/IEC 27005 (annexe 3.6).

**C. Échelle d'impact retenue par le directoire (par jour d'interruption)**

| Niveau | Financier (commandes, production ou facturation perdues ou décalées) | Clients et artisans | Production | États financiers |
|---|---|---|---|---|
| 1 – faible | moins de 0,1 M€ | aucun effet visible | aucun effet | aucun effet |
| 2 – moyen | de 0,1 à 0,5 M€ | retards ponctuels, quelques réclamations | réorganisation des ateliers | décalage de facturation ou d'encaissement sans effet sur les comptes annuels |
| 3 – fort | de 0,5 à 1 M€ | réclamations nombreuses, urgences non traitées | arrêt partiel d'une ou plusieurs usines | chiffre d'affaires, créances ou en-cours d'un mois incomplets ou inexacts |
| 4 – critique | plus de 1 M€ | artisans qui commandent chez un autre fabricant, image du réseau atteinte | arrêt de plusieurs usines pendant plus d'une demi-journée | comptes annuels touchés (chiffre d'affaires, créances ou en-cours de l'exercice), clôture retardée |

Aucune écriture, aucune règle comptable et aucun atelier détaillé d'EBIOS Risk Manager ne sont attendus.

### ANNEXE 3.4 – Le rançongiciel de novembre (rapport d'incident et organisation actuelle, établis par M. Loïc VANDRESSE, décembre 2028)

**A. Le rapport d'incident**

- **Lundi 13 novembre 2028, 3 h** : un rançongiciel chiffre les serveurs de PELTRIER Fermetures. Selon l'enquête de l'ESN, les attaquants sont entrés par l'identifiant de l'extranet d'une entreprise artisanale, partagé par ses six salariés et dérobé par un courriel piégé, puis sont passés de l'extranet aux serveurs de l'usine.
- **6 h** : M. Damien SAULVERON, technicien informatique de PELTRIER, découvre l'attaque et appelle M. Grégory PLASSEVENT, ingénieur réseau de la DSI du groupe. À 7 h, M. PLASSEVENT coupe seul l'extranet et les liaisons entre PELTRIER et le reste du groupe. Le directoire n'est informé qu'à 11 h ; M. Fabrice DAUMERIN, directeur général de PELTRIER Fermetures, l'apprend par son directeur industriel.
- **L'usine** : l'usine de PELTRIER est arrêtée du lundi 13 au jeudi 16 novembre inclus, soit quatre jours, environ 1 M€ de production décalée.
- **Les sauvegardes** : les copies du progiciel de PELTRIER, conservées sur un disque relié au réseau de l'usine, ont été chiffrées elles aussi. La copie externe tenue par l'ESN datait du vendredi 3 novembre : depuis 2027, elle n'était plus faite que chaque semaine, alors que le contrat prévoit une sauvegarde quotidienne. Les commandes et les ordres de fabrication des dix jours écoulés depuis le 3 novembre ont été reconstitués à partir des courriels et des documents papier.
- **L'extranet** : coupé du lundi 13 au lundi 20 novembre ; les 1 100 artisans clients de PELTRIER ont commandé par téléphone. Ils ont été prévenus au fil de leurs appels, par les commerciaux, sans message commun.
- **Les données personnelles** : l'extranet contient les coordonnées des artisans et les adresses de chantier des particuliers ; personne n'a su dire qui devait apprécier si ces données avaient été atteintes et quelles suites leur donner.

**B. L'organisation actuelle de la sécurité**

| Acteur | Situation en décembre 2028 |
|---|---|
| Directoire | n'a jamais inscrit la sécurité à son ordre du jour ; pour lui, la sécurité est « une affaire de la DSI » ; aucun budget de sécurité n'est identifié |
| Responsable de la sécurité des SI | aucun ; M. Grégory PLASSEVENT, ingénieur réseau de la DSI, « s'en occupe » en plus de son poste, environ une demi-journée par semaine |
| DSI du groupe | M. Loïc VANDRESSE propose qu'un responsable de la sécurité des SI soit recruté dans son équipe : « Il sera sous mon autorité, comme M. PLASSEVENT aujourd'hui. » |
| PELTRIER Fermetures | M. Damien SAULVERON, technicien informatique, seul sur le site, rattaché au directeur général de PELTRIER ; il appelle la DSI du groupe quand il en a besoin |
| Protection des données personnelles | aucune personne n'en est chargée dans le groupe |
| ESN infogérante | le contrat prévoit une sauvegarde quotidienne et des mises à jour de sécurité mensuelles ; personne ne vérifie qu'elles sont faites |
| Salariés | 1 350 salariés, dont 1 000 en usine ; aucune sensibilisation à la sécurité n'a jamais été organisée |
| Artisans | sur l'extranet de PELTRIER comme sur le configurateur-chiffreur, la plupart des entreprises artisanales utilisent un seul identifiant, partagé par tous leurs salariés ; aucune règle d'usage ne leur a été communiquée |

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus ; aucun type de contrat n'est à discuter, aucune analyse juridique n'est attendue et le droit du travail n'est pas à traiter.

### ANNEXE 3.5 – Un SI responsable pour « SOLMÉRAN 2031 » (note de Mme Hélène DUVERGNAC, présidente du directoire, et constats de M. Loïc VANDRESSE, mars 2029)

**A. La note de Mme Hélène DUVERGNAC**

« Des négoces et des bailleurs sociaux, clients de nos artisans, leur adressent des questionnaires sur leur responsabilité sociale et environnementale, que nos artisans nous transmettent : en 2028, nous en avons reçu une quarantaine. Ils nous demandent comment nous réduisons l'empreinte de notre numérique, combien de temps nous utilisons nos équipements, si nos services en ligne sont écoconçus. Le service commercial répond au cas par cas, sans données. Le quatrième objectif de "SOLMÉRAN 2031" vise aussi notre numérique : je veux une stratégie, pas une liste de gestes. »

**B. Les constats de M. Loïc VANDRESSE**

| Domaine | Constat |
|---|---|
| Configurateur-chiffreur | depuis sa refonte de 2026, il affiche une vue en trois dimensions de chaque menuiserie, recalculée à chaque option choisie ; l'ouverture d'un projet télécharge environ 15 Mo ; des artisans équipés de tablettes de plus de cinq ans disent ne plus pouvoir s'en servir sur les chantiers, où le réseau mobile est souvent faible |
| Équipements | 1 000 postes de travail, dont 600 terminaux d'atelier, renouvelés tous les quatre ans, qu'ils fonctionnent ou non ; 250 équipements remplacés en 2028, remis à un récupérateur sans aucun suivi de leur devenir |
| Double fonctionnement | les deux sociétés gardent chacune leur progiciel, leur portail de commande et leurs serveurs ; un ancien outil de devis, abandonné en 2024, fonctionne encore sur quatre serveurs, « par précaution » |
| Copies de données | la base du progiciel de SOLMÉRAN existe en six exemplaires (production, test, formation et trois copies de travail des développeurs), jamais supprimés ; les sauvegardes sont conservées sans limite de durée |
| Application des volets connectés | l'hébergement en nuage est dimensionné pour le pic des connexions du soir en hiver ; la capacité réservée toute l'année est utilisée en moyenne à 20 % |
| Achats informatiques | les équipements, l'infogérance et l'hébergement sont choisis sur le prix ; aucun critère environnemental n'est demandé, aucun fournisseur ne communique de données environnementales |

Aucun calcul d'émissions et aucun chiffre d'étude nationale ne sont attendus ; aucun assujettissement à un cadre de durabilité n'est à déterminer.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles des particuliers (dont leurs adresses de chantier), des utilisateurs des volets connectés, des artisans et des salariés sont protégées : elles sont traitées pour des finalités déterminées, limitées à ce qui est nécessaire et protégées par des mesures de sécurité appropriées. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Vocabulaire des registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition) | Norme de terminologie (bloc, nœud, consensus, contrat intelligent, jeton…) ; ce n'est pas une norme d'exigences et elle ne donne lieu à aucune certification. | En vigueur |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques ; elle demande que les rôles et les responsabilités en matière de sécurité soient définis et attribués, et que la direction s'implique. Son application est volontaire. | En vigueur |
| Gestion des risques | ISO/IEC 27005:2022, *Recommandations pour la gestion des risques liés à la sécurité de l'information* ; EBIOS Risk Manager, version 1.5 (2024), méthode d'appréciation et de traitement des risques numériques publiée par l'agence nationale de la sécurité des systèmes d'information | ISO/IEC 27005 donne des lignes directrices pour identifier, analyser, évaluer et traiter les risques ; EBIOS Risk Manager est une méthode française compatible avec elle, conduite en cinq ateliers. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité : analyse des impacts sur l'activité, stratégies de continuité, plans, exercices et amélioration. Son application est volontaire. | En vigueur |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), Arcep, Arcom et ADEME | Critères d'écoconception des services numériques, regroupés par thèmes (stratégie, contenus, interface, hébergement…), dont la compatibilité des services avec des équipements anciens et des connexions de faible débit. | En vigueur depuis le 17/05/2024 |

La directive (UE) 2022/2555 dite « NIS 2 » n'est pas mobilisée dans ce dossier.

### Travail à faire

Le conseil de surveillance demande un audit de la chaîne de commande après les plaintes des artisans ; une jeune entreprise propose d'inscrire l'origine des bois et les attestations remises aux particuliers sur un registre distribué ; l'arrêt du configurateur-chiffreur en octobre et le rançongiciel de novembre ont montré que personne ne savait ce qui était critique ni qui devait décider ; enfin, les clients des artisans interrogent le groupe sur son numérique. Mme DUVERGNAC vous demande d'auditer, de sécuriser et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les conditions de réussite de l'audit de la chaîne de commande (2,5 points)**

Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, quatre facteurs de succès de l'audit demandé par le conseil de surveillance (l'indépendance, l'accès aux données, les compétences pluridisciplinaires, l'adhésion des audités), en appliquant chacun au cas et en proposant une mesure. Relevez ensuite deux points de vigilance propres à cet audit, dont les suites données à ses recommandations. Aucune démarche complète de la mission, aucun constat d'audit, aucune norme d'audit, aucun audit légal, aucune écriture et aucune règle comptable ne sont attendus.

**3.2 – Les deux usages proposés par SYLVANTRACE (1 point)**

Situez, à partir des annexes 3.2 et 3.6, chacun des deux usages proposés par SYLVANTRACE dans la typologie des applications de la blockchain, précisez ce qu'un registre distribué apporterait, pour chacun, par rapport à une base de données partagée avec les partenaires, en répondant au directeur des achats, puis donnez votre recommandation. Aucun développement, aucun cryptoactif et aucune fiscalité ne sont attendus.

**3.3 – L'analyse d'impact sur l'activité (3,5 points)**

Après avoir défini l'analyse d'impact sur l'activité et sa place dans une démarche de gestion des risques, conduisez-la, à partir de l'annexe 3.3, pour les quatre processus (prise de commande, ordonnancement des usines, facturation, service après-vente) : cotez chacun selon les quatre critères de l'échelle du directoire, en justifiant vos cotations, indiquez ses périodes critiques et fixez sa durée maximale d'interruption admissible. Proposez enfin trois mesures tirées de votre analyse. Aucune écriture, aucune règle comptable et aucun atelier détaillé d'EBIOS Risk Manager ne sont attendus.

**3.4 – Les rôles et les responsabilités de sécurité du groupe (3,5 points)**

Proposez, à partir des annexes 3.4 et 3.6, la répartition des rôles et des responsabilités de sécurité du groupe entre le directoire, la direction de PELTRIER, un responsable de la sécurité des SI (dont vous discuterez le rattachement proposé par M. VANDRESSE et l'articulation avec PELTRIER), une personne chargée de la protection des données, la DSI, les salariés, l'ESN et les artisans. Présentez-la ensuite dans une matrice de responsabilités pour trois activités : la gestion des accès des artisans aux portails de commande, la conduite de la réponse à un incident majeur et le suivi des engagements de sécurité de l'ESN. Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucun assujettissement à un texte sur la cybersécurité ne sont attendus.

**3.5 – Une stratégie SI responsable pour le groupe (3,5 points)**

Après avoir distingué la sobriété numérique de la seule économie d'énergie, proposez, à partir de l'annexe 3.5, une stratégie SI responsable pour le groupe, organisée en trois axes (la sobriété, la durabilité des équipements, l'écoconception des services numériques), chacun appliqué au cas. Présentez ensuite son intégration dans le pilotage du groupe et dans les achats informatiques, et la réponse qu'elle permettra d'apporter aux questionnaires des clients des artisans. Proposez enfin trois indicateurs, un par axe, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'émissions n'est attendu et aucune instance de gouvernance générale du SI n'est à créer.
