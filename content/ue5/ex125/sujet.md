# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 125

**DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES ET RÉPARTIR LES COÛTS DU SI (13 points)**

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
