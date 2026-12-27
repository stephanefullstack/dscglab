# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 126

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
