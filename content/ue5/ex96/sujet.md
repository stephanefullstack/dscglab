# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 96

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION DU GROUPE (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 32, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en octobre 2028. OLMIRÈNE est une société par actions simplifiée créée en 1986 à Ambrevent, une petite ville du sud-est de la France, et contrôlée par la famille de son fondateur ; elle a pris en 2022 la qualité de société à mission. Elle formule, fabrique et vend des cosmétiques d'origine naturelle (soins du visage et du corps, produits pour les cheveux) dans les pharmacies et les parapharmacies, dans les parfumeries et les grands magasins, sur son site marchand et, à l'export, par trois filiales de distribution et des distributeurs. En 2027, elle a réalisé un chiffre d'affaires de 340 M€ et employé 1 150 salariés. En avril 2028, elle a racheté la totalité du capital de PÉTALUNE, jeune marque de cosmétiques solides vendus surtout en ligne, dont les deux fondateurs sont restés à la tête. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « OLMIRÈNE 2032 », arrêté par la présidente en juin 2028 après avis du comité de mission, fixe quatre objectifs. Le premier est d'intégrer PÉTALUNE en préservant son agilité, pour faire du groupe une référence de la cosmétique naturelle. Le deuxième est de doubler les ventes en ligne directes et de développer l'export. Le troisième est de garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons. Le quatrième est de disposer d'un système d'information sûr, sobre et cohérent avec la mission de l'entreprise. Le système d'information d'OLMIRÈNE comprend un progiciel de gestion intégré installé en 2014 dans la salle informatique du siège, un logiciel de gestion des formules développé en interne en 2006, un logiciel de gestion de l'entrepôt, un site marchand et une application développés et maintenus par une agence web, un outil de gestion de la relation client qui porte le programme de fidélité, et de nombreux tableurs ; celui de PÉTALUNE repose entièrement sur des logiciels en ligne loués.

Vous êtes responsable de la gouvernance du système d'information du groupe depuis juin 2028, rattaché(e) au directeur général, M. Anselme FERRANDAC ; la présidente est Mme Bérangère DARVILLE et la directrice des systèmes d'information est Mme Gwenaëlle CARBOUNEL. Le directeur général vous confie trois travaux : orienter et gouverner le système d'information du groupe élargi (dossier 1) ; organiser, analyser et valoriser les données des produits et des clients (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information du groupe (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'OLMIRÈNE et chiffres clés

OLMIRÈNE est une société par actions simplifiée créée en 1986 à Ambrevent, petite ville du sud-est de la France, où se trouvent son siège, son usine, son laboratoire de formulation et son entrepôt. Elle est contrôlée par la famille DARVILLE, celle de son fondateur. Depuis 2022, elle est une société à mission : un comité de mission suit les engagements qu'elle s'est fixés et donne son avis sur ses grandes orientations. Elle vend à l'export par trois filiales de distribution, en Espagne, en Italie et au Canada, et par des distributeurs dans une trentaine de pays. En avril 2028, elle a racheté la totalité du capital de PÉTALUNE SAS, dont les deux fondateurs sont restés à la tête. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**OLMIRÈNE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires | 340 M€ |
| Références vendues | environ 900 références (soins du visage et du corps, produits pour les cheveux) |
| Programme de fidélité « Cercle OLMIRÈNE » | 1,2 million de membres |
| Saisonnalité des ventes en ligne | les mois de novembre et de décembre font environ 35 % des ventes en ligne de l'année |
| Salariés au 31 décembre 2027 | 1 150, dont environ 520 dans l'usine et l'entrepôt et 90 à la recherche et à la formulation (dont 25 formulateurs) |
| Direction des systèmes d'information (DSI) | 36 personnes, au siège |
| Dépenses du système d'information | environ 8,5 M€, soit 2,5 % du chiffre d'affaires |

**Les canaux de vente et leur part du chiffre d'affaires de 2027**

| Canal | Part du chiffre d'affaires |
|---|---|
| Pharmacies et parapharmacies, en France | 40 % |
| Parfumeries et grands magasins, en France | 15 % |
| Vente en ligne directe (site marchand et application) | 17 % |
| Export (trois filiales de distribution et distributeurs) | 28 % |

**PÉTALUNE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Création et activité | SAS créée en 2019 ; cosmétiques solides (shampoings, savons, soins), fabriqués dans son atelier |
| Dirigeants | ses deux fondateurs : Mme Albane TRÉVISOL, présidente, et M. Nathan COURBEYRE, directeur général |
| Salariés | 70 |
| Chiffre d'affaires | 24 M€, dont 75 % en ligne (site propre et places de marché) |
| Références vendues | environ 120 références |

**L'organisation du groupe (octobre 2028)**

| Fonction | Titulaire et périmètre |
|---|---|
| Présidence | Mme Bérangère DARVILLE, présidente d'OLMIRÈNE |
| Direction générale | M. Anselme FERRANDAC, directeur général ; il réunit chaque mois le comité de direction, composé de lui-même, des six directeurs ci-dessous et de la directrice des systèmes d'information |
| Direction du marketing | M. Rodolphe QUERBANE : marque OLMIRÈNE, programme de fidélité |
| Direction du commerce en ligne | Mme Solveig MARQUENTIN : site marchand et application d'OLMIRÈNE |
| Direction de l'export | M. Damien ORSELLAC : trois filiales de distribution et distributeurs |
| Direction industrielle | M. Jérôme PALUSSIÈRE : achats, usine et entrepôt |
| Direction de la recherche et de la formulation | Mme Clotilde ARMANGEAT : laboratoire de formulation |
| Direction administrative et financière | M. Bertrand SAURVELLE : finance et comptabilité |
| Direction des systèmes d'information | Mme Gwenaëlle CARBOUNEL, rattachée au directeur général |
| Gouvernance du système d'information du groupe | vous, depuis juin 2028, rattaché(e) au directeur général |
| PÉTALUNE | Mme Albane TRÉVISOL et M. Nathan COURBEYRE, qui la dirigent |
| Comité de mission | présidé par Mme Danièle GIRVELLE, personnalité extérieure |

**Les deux systèmes d'information en quelques lignes**

- **OLMIRÈNE** : un progiciel de gestion intégré (PGI) d'un éditeur spécialisé, installé en 2014 dans la salle informatique du siège (achats, production, ventes, comptabilité) ; un logiciel de gestion des formules développé en interne en 2006 ; un logiciel de gestion de l'entrepôt ; un site marchand et une application développés et maintenus par l'agence web CORALVIS ; un outil de gestion de la relation client qui porte le programme de fidélité « Cercle OLMIRÈNE » ; de nombreux tableurs, dont les fiches des produits. Le schéma directeur du système d'information 2024-2028 arrive à échéance.
- **PÉTALUNE** : uniquement des logiciels en ligne loués : une plateforme de commerce en ligne, un logiciel de gestion commerciale et des stocks, un logiciel de comptabilité et une messagerie.

**Le plan « OLMIRÈNE 2032 » (juin 2028)**

1. Intégrer PÉTALUNE en préservant son agilité, pour faire du groupe une référence de la cosmétique naturelle.
2. Doubler les ventes en ligne directes et développer l'export.
3. Garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons.
4. Disposer d'un système d'information sûr, sobre et cohérent avec la mission de l'entreprise.

### ANNEXE 3.1 – L'audit du système d'information de PÉTALUNE (lettre de mission de M. Anselme FERRANDAC, directeur général, et note de M. Adrien TESSALIER, responsable de l'audit interne, octobre 2028)

**A. Extrait de la lettre de mission du directeur général (lundi 2 octobre 2028)**

« Six mois après le rachat de PÉTALUNE, je demande à l'audit interne de conduire un audit de son système d'information. Cet audit dira si ce système est sûr, si les données de ventes qu'il produit sont fiables et dans quelle mesure PÉTALUNE dépend des éditeurs de ses logiciels loués. Son rapport sera présenté au comité de direction du jeudi 14 décembre 2028, en présence des deux fondateurs de PÉTALUNE. »

**B. Note du responsable de l'audit interne**

- **Les moyens** : je suis seul à l'audit interne, rattaché depuis 2024 au directeur administratif et financier, M. Bertrand SAURVELLE. Je viens du contrôle de gestion et je n'ai jamais audité de logiciels en ligne ni la sécurité d'un système d'information. Le cabinet VARENSIS Conseil peut intervenir pendant huit jours. Mme Gwenaëlle CARBOUNEL propose aussi de me prêter les deux ingénieurs de la DSI qui ont créé, depuis avril 2028, les comptes et les messageries des salariés de PÉTALUNE.
- **Les chiffres de ventes** : chaque mois, la direction administrative et financière reprend les ventes de PÉTALUNE dans le reporting du groupe. M. SAURVELLE souhaite que l'audit « confirme que ces chiffres sont fiables ».
- **L'accès aux données** : les données de PÉTALUNE sont hébergées par les éditeurs de ses quatre logiciels loués. Seuls les deux fondateurs détiennent les comptes d'administrateur. Deux éditeurs ne fournissent que des exports de données et des journaux de connexion conservés trente jours. L'éditeur du logiciel de comptabilité refuse toute visite et n'adresse à ses clients qu'un rapport annuel sur ses propres contrôles, établi par un auditeur qu'il a choisi. Les conditions d'abonnement ont été acceptées en ligne par les fondateurs ; personne, au siège, ne les a lues.
- **Les audités** :
  - Mme Albane TRÉVISOL, présidente de PÉTALUNE : « Cet audit, c'est un contrôle du siège. On cherche à prouver que nos outils ne valent rien. »
  - M. Nathan COURBEYRE, directeur général de PÉTALUNE : « En novembre, toute l'équipe prépare les fêtes : nous n'aurons pas une heure à vous consacrer. »
  - Les 70 salariés de PÉTALUNE n'ont pas été informés de l'audit.
- **Le calendrier** : les travaux sur place sont prévus du lundi 6 au vendredi 24 novembre 2028, au moment où PÉTALUNE réalise, comme OLMIRÈNE, une grande partie de ses ventes en ligne de l'année.
- **Un précédent** : en 2025, un audit des accès au PGI d'OLMIRÈNE, confié par l'audit interne à un cabinet, avait formulé douze recommandations ; deux ont été mises en œuvre. Aucun responsable ni aucune échéance n'avaient été fixés, et le rapport n'a jamais été présenté au comité de direction.

### ANNEXE 3.2 – L'origine des ingrédients et l'authenticité des produits (note de M. Jérôme PALUSSIÈRE, directeur industriel, et de M. Damien ORSELLAC, directeur de l'export, et proposition de la jeune pousse SCELLORA, septembre 2028)

**A. Note du directeur industriel et du directeur de l'export**

- **Les ingrédients naturels importés** : une quarantaine d'ingrédients naturels viennent de l'étranger, dont la vanille de Madagascar, le beurre de karité du Burkina Faso et des huiles végétales du Maroc. OLMIRÈNE les achète à six négociants, qui les achètent eux-mêmes à des coopératives de producteurs. L'origine de chaque lot est attestée par des certificats papier (certificat d'origine, attestation de la coopérative, certificat d'agriculture biologique), que le service achats scanne et classe dans un tableur.
- **Les incidents** : en 2027, une analyse en laboratoire a montré qu'un lot vendu comme « vanille de Madagascar » avait été mélangé avec une vanille d'une autre origine ; la même attestation, photocopiée, accompagnait trois lots différents. Les négociants refusent de communiquer le nom des coopératives qui les fournissent, qu'ils considèrent comme un secret commercial.
- **Les contrefaçons** : en 2028, des copies du sérum phare de la gamme pour le visage et de l'huile sèche pour le corps ont été repérées sur des sites de vente en ligne de deux pays d'Asie où OLMIRÈNE vend par des distributeurs. Les flacons copient l'étiquette et les numéros de lot. Des clientes, persuadées d'avoir acheté un produit d'OLMIRÈNE, se sont plaintes d'irritations auprès de ces distributeurs. Aujourd'hui, ni un client ni un distributeur ne peut vérifier qu'un flacon est authentique.
- **M. Jérôme PALUSSIÈRE** : « Un registre ne vaut que ce qu'on y inscrit : qui garantira que le sac de vanille est bien celui du certificat ? »
- **M. Damien ORSELLAC** : « Nos distributeurs veulent pouvoir vérifier un flacon en dix secondes, dans le magasin. »

**B. Les trois propositions de SCELLORA, jeune pousse spécialisée dans les chaînes de blocs (blockchains)**

| Proposition | Contenu |
|---|---|
| 1. Un registre partagé de traçabilité des ingrédients | une chaîne de blocs de consortium, réservée aux participants autorisés (OLMIRÈNE, les six négociants, les coopératives qui l'accepteront, le laboratoire d'analyses) ; chacun y inscrit, pour chaque lot, les étapes dont il a la charge (récolte, achat, transport, analyse, réception à Ambrevent), avec l'empreinte numérique des certificats, horodatées |
| 2. Un certificat d'authenticité pour chaque flacon | à la fabrication, chaque flacon reçoit un code unique imprimé sur l'étiquette, lisible avec un téléphone ; ce code est inscrit dans le même registre ; en le lisant, un client ou un distributeur voit si le flacon est authentique, quand et où il a été fabriqué, et si le même code a déjà été lu ailleurs |
| 3. Des jetons non fongibles pour le Cercle OLMIRÈNE | chaque membre du Cercle qui achète un coffret de fin d'année reçoit une illustration numérique unique, représentée par un jeton non fongible émis sur une chaîne de blocs publique et conservé dans un portefeuille numérique ; « une façon moderne de fidéliser les clientes les plus jeunes » |

SCELLORA propose de lancer les trois en même temps, « pour profiter de l'effet d'annonce ». M. Rodolphe QUERBANE, directeur du marketing : « Les jetons, voilà ce qui fera parler de nous. »

### ANNEXE 3.3 – La panne de décembre 2027 et la fraude en ligne (note de Mme Solveig MARQUENTIN, directrice du commerce en ligne, et de M. Lucien DORMESSAC, responsable de la sécurité du système d'information, et échelle d'impact, septembre 2028)

**A. Les dépendances entre les applications**

- Le site marchand et l'application, hébergés par l'agence web CORALVIS, consultent toutes les heures les stocks et les prix tenus dans le PGI et transmettent au PGI les commandes payées. En 2027, ils ont enregistré environ un million de commandes, pour un panier moyen d'environ 58 €.
- Le paiement par carte est assuré par le prestataire SOLDAVIA Paiements, qui autorise chaque paiement et le confirme au site.
- Le PGI, installé dans la salle informatique du siège, transmet les commandes au logiciel de gestion de l'entrepôt, qui organise la préparation des colis, puis établit les factures. Chaque nuit, il transmet les achats des membres du Cercle OLMIRÈNE à l'outil de gestion de la relation client, qui calcule leurs points.
- Les commandes des pharmacies, des parfumeries, des filiales et des distributeurs passent elles aussi par le PGI.
- PÉTALUNE vend sur sa propre plateforme louée, sans lien avec le PGI.

**B. La panne de décembre 2027**

Du vendredi 17 décembre 2027 à 20 h au dimanche 19 décembre 2027 à 8 h, soit 36 heures, une panne du système de stockage de la salle informatique a arrêté le PGI.

- **Les commandes payées et perdues** : pendant les quatre premières heures, le site a continué d'encaisser des paiements, mais les commandes, que le PGI ne pouvait plus recevoir, ont été perdues : environ 2 000 clients ont été débités sans que leur commande soit enregistrée. Ces commandes ont été reconstituées à la main en janvier 2028, à partir des relevés de SOLDAVIA Paiements, puis rapprochées une à une des encaissements ; le dernier rapprochement a été fait à la mi-février 2028, avant l'arrêté des comptes de 2027.
- **Le site fermé** : le site a ensuite été fermé pendant 32 heures. Environ 7 000 commandes n'ont pas pu être passées ; selon la direction du commerce en ligne, la moitié environ ont été passées après la panne. Les ventes définitivement perdues sont estimées à environ 0,2 M€ ; un bon d'achat de 10 € a été offert aux 2 000 clients débités.
- **L'entrepôt** : ouvert le samedi en décembre, il n'a reçu aucune commande à préparer. Environ 15 000 colis, pour les clients en ligne et pour les pharmacies, ont pris deux jours de retard ; environ 2 000 ont été livrés après Noël.
- **Les clients** : au total, environ 25 000 clients ont été touchés (commande perdue ou impossible, colis livré en retard). Le service clients a reçu environ 6 000 réclamations en dix jours, contre 1 500 habituellement. Quelques centaines d'avis négatifs ont été publiés sur les réseaux sociaux ; la panne n'a eu aucun écho dans la presse.
- **La facturation** : la facturation des pharmacies et des parfumeries, reprise par lots, n'a été rattrapée que le vendredi 7 janvier 2028 : environ 1,5 M€ de livraisons de décembre 2027 ont été facturées en janvier 2028, et leur encaissement a été retardé d'autant. Les points des achats faits du 17 au 19 décembre n'ont été crédités aux membres du Cercle qu'au début de janvier.
- **Depuis la panne** : le PGI fonctionne toujours dans la seule salle informatique du siège, sans installation de secours, et rien n'a été prévu pour le cas où il s'arrêterait de nouveau. En 2028, les ventes en ligne de novembre et de décembre devraient dépasser d'environ 20 % celles de 2027.

**C. La fraude en ligne**

- **Les paiements** : en 2027, environ 1 200 commandes ont été payées avec des cartes volées, soit environ 0,1 % des commandes en ligne ; les paiements contestés par les titulaires des cartes ont coûté environ 150 k€ à OLMIRÈNE, soit 50 % de plus qu'en 2026.
- **Les points de fidélité** : depuis le printemps 2028, environ 4 000 comptes du Cercle OLMIRÈNE ont été créés en série, avec des adresses électroniques jetables, pour cumuler des points de bienvenue et de parrainage, convertis en bons d'achat puis revendus sur internet. Environ 300 comptes de membres, dont le mot de passe avait été dérobé sur d'autres sites, ont été vidés de leurs points.
- **Le dispositif actuel** : SOLDAVIA Paiements applique des règles fixes (montant supérieur à 400 €, carte émise dans un autre pays que celui de la livraison). Deux personnes du service clients examinent à la main les commandes signalées, plusieurs centaines par jour en décembre. En décembre 2027, environ 2 000 commandes de clients de bonne foi ont été bloquées à tort ; beaucoup n'ont jamais été repassées. Aucun contrôle ne porte sur les points.
- **L'offre de SOLDAVIA Paiements** : un module d'intelligence artificielle attribuerait à chaque commande, à chaque création de compte et à chaque utilisation de points une note de risque, calculée par un modèle d'apprentissage automatique entraîné sur les paiements de l'ensemble des marchands clients du prestataire, puis ajusté sur l'historique d'OLMIRÈNE. Au-delà d'un seuil fixé par SOLDAVIA Paiements, la commande ou l'opération serait refusée automatiquement, sans que le module en donne la raison. La plaquette annonce « 99 % de fraudes bloquées », sans préciser sur quelle période, chez quels marchands ni avec combien de commandes de bonne foi refusées. Le volet consacré aux points de fidélité est nouveau : aucun marchand ne l'utilise encore. Le module suppose de transmettre en continu à SOLDAVIA Paiements l'historique d'achat des membres du Cercle, leurs adresses et les caractéristiques de leurs téléphones et de leurs ordinateurs. Il serait facturé à la commande analysée.
- **Mme Solveig MARQUENTIN** : « En décembre, chaque commande refusée à tort, c'est une cliente perdue. »
- **M. Lucien DORMESSAC** : « Un outil qui refuse seul, sans que nous sachions pourquoi, ne me convient pas. Mais les deux personnes du service clients ne peuvent plus examiner les commandes à la main. »

**D. L'échelle d'impact retenue par le comité de direction**

| Niveau | Processus et clients | Continuité de service | États financiers |
|---|---|---|---|
| 1 – Mineur | un processus ralenti ; moins de 1 000 clients touchés | interruption de moins de 4 heures, en dehors de novembre et de décembre | moins de 0,1 M€ de ventes perdues ou retardées ; aucune opération à reprendre à la main |
| 2 – Significatif | un processus arrêté ; 1 000 à 10 000 clients touchés | interruption de 4 à 24 heures en dehors de novembre et de décembre, ou de moins de 4 heures en novembre ou en décembre | 0,1 à 0,5 M€ de ventes perdues ou retardées ; quelques centaines d'opérations à reprendre à la main |
| 3 – Grave | plusieurs processus arrêtés ; 10 000 à 50 000 clients touchés | interruption de plus de 24 heures en dehors de novembre et de décembre, ou de 4 à 24 heures en novembre ou en décembre | 0,5 à 2 M€ de ventes perdues ou facturées sur l'exercice suivant, ou des milliers d'opérations à reprendre à la main avant l'arrêté des comptes |
| 4 – Critique | plus de 50 000 clients touchés, ou image de la marque durablement atteinte (écho dans la presse) | interruption de plus de 24 heures en novembre ou en décembre | plus de 2 M€ de ventes perdues ou facturées sur l'exercice suivant, ou des ventes de l'exercice dont l'exhaustivité ne peut pas être établie à l'arrêté des comptes |

Le niveau d'un axe est celui du critère le plus élevé atteint ; le niveau d'impact d'un scénario est le plus élevé des niveaux de ses trois axes. Un scénario de niveau 3 ou 4 désigne des processus critiques, qui doivent disposer de mesures de prévention, de continuité et de reprise.

### ANNEXE 3.4 – La sécurité du système d'information du groupe élargi (note de M. Lucien DORMESSAC, responsable de la sécurité du système d'information, et organisation de la sécurité, septembre 2028)

**A. Note du responsable de la sécurité du système d'information**

- **La politique de sécurité** : la politique de sécurité du système d'information d'OLMIRÈNE a été rédigée par la DSI en 2019 et signée par le directeur général de l'époque ; elle n'a jamais été mise à jour. Elle traite de la salle informatique, des postes de travail et du PGI ; elle ignore le site marchand et l'application, les logiciels loués, les filiales et PÉTALUNE, qui n'a aucune règle écrite. Une charte d'utilisation est signée à l'embauche, à Ambrevent seulement.
- **Mon poste** : je suis rattaché au service de l'exploitation de la DSI et je consacre environ 60 % de mon temps à l'administration des serveurs. Je propose les mesures de sécurité, mais c'est ce service qui les met en œuvre et qui en fixe les priorités.
- **La protection des données personnelles** : Mme Ophélie RANSAVET, juriste de la direction administrative et financière, est déléguée à la protection des données à temps partiel depuis 2021. Elle n'a été informée ni de la panne de décembre 2027 ni des comptes du Cercle vidés de leurs points. Les traitements de PÉTALUNE ne figurent pas au registre des traitements du groupe.
- **PÉTALUNE** : les deux fondateurs sont administrateurs de tous les logiciels loués, avec un seul compte d'administrateur par logiciel, dont le mot de passe est aussi connu de trois salariés. Un salarié parti en 2027 pouvait encore se connecter à la plateforme de commerce en ligne en septembre 2028. En mars 2028, un faux courriel d'un fournisseur, qui annonçait un changement de coordonnées bancaires, a failli conduire la comptable de PÉTALUNE à virer 80 k€ sur un compte frauduleux. Mme Albane TRÉVISOL : « Nos éditeurs s'occupent de la sécurité ; chez nous, il ne s'est jamais rien passé de grave. »
- **Les prestataires** : les trois développeurs de CORALVIS disposent d'un accès d'administrateur permanent au site marchand et à l'outil de gestion de la relation client, qui contient les données des 1,2 million de membres du Cercle ; ces accès n'ont jamais été revus. Les équipes d'assistance des éditeurs des logiciels loués de PÉTALUNE peuvent intervenir sur ses données à sa demande, sans que personne en garde la trace.
- **Les crises** : aucune cellule de crise n'est prévue et aucun exercice n'a jamais été organisé. Pendant la panne de décembre 2027, les décisions ont été prises au téléphone, au fil de la nuit, par l'équipe d'astreinte de la DSI ; la direction générale n'a été prévenue que le samedi matin. Il n'existe aucune liste des contacts d'urgence de l'agence web et des éditeurs.
- **La direction** : le comité de direction n'a jamais examiné un risque de sécurité. Un directeur résume : « La sécurité, c'est l'affaire de l'informatique. »
- **La demande du directeur général** : « Je veux une politique de sécurité du système d'information pour tout le groupe, approuvée par le comité de direction avant la fin de mars 2029, et qui ne fasse pas perdre à PÉTALUNE sa rapidité. »

**B. L'organisation de la sécurité (septembre 2028)**

| Fonction | Rattachement | Rôle actuel en matière de sécurité |
|---|---|---|
| Comité de direction | présidé par le directeur général | aucun |
| Direction des systèmes d'information (36 personnes : études et projets, exploitation, assistance aux utilisateurs) | directeur général | rédige et applique seule les règles de sécurité d'OLMIRÈNE |
| Responsable de la sécurité du système d'information | service de l'exploitation de la DSI | propose les mesures ; administre les serveurs |
| Déléguée à la protection des données, à temps partiel | directeur administratif et financier | tient le registre des traitements d'OLMIRÈNE |
| Responsable de l'audit interne | directeur administratif et financier | a fait conduire par un cabinet, en 2025, l'audit des accès au PGI |
| Fondateurs de PÉTALUNE | présidente et directeur général de PÉTALUNE | administrateurs de tous les logiciels loués |
| CORALVIS ; éditeurs des logiciels loués de PÉTALUNE | prestataires d'OLMIRÈNE ou de PÉTALUNE | accès d'administration étendus, jamais revus |

### ANNEXE 3.5 – Les données de durabilité et les projets d'IA générative (note de Mme Inès CAMBERLOT, responsable de la responsabilité sociétale, et projet du marketing, octobre 2028)

**A. Les demandes de deux distributeurs**

Deux clients d'OLMIRÈNE publient un état de durabilité conforme aux ESRS : une chaîne de parfumeries, qui réalise environ 6 % du chiffre d'affaires d'OLMIRÈNE, et un groupe de parapharmacies, environ 5 %. En septembre 2028, ils ont demandé à leurs fournisseurs, pour chaque produit référencé, d'ici le 31 mars 2029 puis chaque année :

- l'empreinte carbone par unité vendue, avec la méthode de calcul ;
- le pays d'origine des ingrédients naturels ;
- la part de matière recyclée dans les emballages.

Chaque donnée doit être accompagnée de ses justificatifs, que le tiers indépendant qui vérifie leur état de durabilité pourra demander. La chaîne de parfumeries attend un fichier par trimestre ; le groupe de parapharmacies, une saisie dans son portail des fournisseurs. Le groupe de parapharmacies précise que les réponses compteront lors du prochain référencement.

**B. Les données aujourd'hui**

| Donnée demandée | Où elle se trouve | État |
|---|---|---|
| Empreinte carbone par produit | aucune mesure par produit ; bilan des émissions de gaz à effet de serre de l'entreprise établi en 2025 par un cabinet, dans un tableur | à l'échelle de l'entreprise seulement ; non mis à jour depuis |
| Origine des ingrédients | certificats papier scannés (annexe 3.2) ; fiches des ingrédients du logiciel de gestion des formules | pays parfois inconnu ; le PGI enregistre les lots de production, mais aucun lien ne relie un lot d'ingrédient à ses certificats ni aux produits fabriqués avec lui |
| Emballages | fiches techniques des fournisseurs d'emballages, en PDF ; part de matière recyclée saisie à la main dans un tableur du service achats | tableur non daté ; aucune source pour un tiers des emballages |
| Transport des produits | données des transporteurs, consultables sur leurs portails | jamais collectées |

PÉTALUNE ne suit aucune de ces données. Le service achats a commencé à remplir à la main le fichier de la chaîne de parfumeries : il lui a fallu trois semaines pour 50 des quelque 300 références qu'elle vend, sans pouvoir justifier les chiffres saisis.

**C. Le projet du marketing (M. Rodolphe QUERBANE, directeur du marketing)**

- **Des visuels générés** : produire par IA générative environ 20 000 visuels de produits par an (mises en scène, déclinaisons par pays et par saison) pour le site, les réseaux sociaux et les distributeurs, à la place d'une partie des séances photo ; chaque visuel publié serait choisi parmi une dizaine d'essais.
- **Un conseiller beauté** : un agent conversationnel, sur le site et l'application, ouvert jour et nuit, qui répondrait aux questions des clientes et leur recommanderait des produits en tenant compte, pour les membres du Cercle, de leur historique d'achat. Il reposerait sur un grand modèle de langage généraliste, proposé par un fournisseur établi hors d'Europe, hébergé dans des centres de données situés hors de l'Union européenne et facturé à la requête. Le lancement est prévu avant les fêtes de 2029. L'énergie qu'il consommerait n'a pas été estimée.
- **M. Rodolphe QUERBANE** : « Nos concurrents le font déjà. »

**D. Les positions**

- **Mme Gwenaëlle CARBOUNEL, directrice des systèmes d'information** : « D'autres solutions existent : un modèle plus petit, spécialisé dans le conseil sur nos produits, hébergé dans l'Union européenne par un hébergeur qui publie l'énergie consommée par ses centres de données et son origine ; ou, pour les questions simples, un questionnaire de diagnostic sans IA générative. Nous ne mesurons aujourd'hui l'empreinte d'aucun de nos services numériques. »
- **Mme Danièle GIRVELLE, présidente du comité de mission** : « Le plan veut un système d'information sobre. Avons-nous besoin de produire des milliers d'images ? Que consommera ce conseiller ? Où iront les données de nos clientes ? »

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton…) ; ce n'est pas une norme d'exigences |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire, certifiable, qui fixe les exigences d'un système de management de la sécurité de l'information fondé sur l'engagement de la direction, l'appréciation et le traitement des risques et l'amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques) |
| Appréciation des risques | EBIOS Risk Manager, version 1.5 (2024), ANSSI, en vigueur | méthode française d'appréciation et de traitement des risques numériques, en cinq ateliers, qui part des sources de risque et des scénarios, y compris ceux qui passent par l'écosystème (prestataires, fournisseurs) |
| Continuité d'activité | ISO 22301:2019, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la continuité d'activité : analyse des effets d'une interruption sur l'activité, stratégies et plans de continuité, exercices réguliers |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des clients, des membres du Cercle OLMIRÈNE (identité, coordonnées, historique d'achat, points) et des salariés sont des données personnelles ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire et protégées par des mesures de sécurité appropriées ; elles ne peuvent être transférées hors de l'Union européenne que dans les conditions prévues par le règlement ; une violation de données présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures ; aucune analyse juridique n'est attendue |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 ; application générale depuis le 2 août 2026 | approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui échangent avec un système d'IA, marquage des contenus générés) ; aucun classement d'un système n'est attendu |
| Information en matière de durabilité | Directive (UE) 2022/2464 (CSRD), modifiée par les directives (UE) 2025/794 et 2026/470 (« Omnibus I »), en vigueur | l'état de durabilité décrit les impacts de l'entreprise sur l'environnement et les personnes, y compris dans sa chaîne de valeur, et les effets des enjeux de durabilité sur l'entreprise (double matérialité) ; il est vérifié par un tiers indépendant ; les deux distributeurs de l'annexe 3.5 publient un état de durabilité conforme aux ESRS ; l'assujettissement d'OLMIRÈNE n'est pas à déterminer |
| Normes de durabilité | Règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027, avec option pour l'exercice 2026 | deux normes transversales (exigences générales, informations générales) et des normes thématiques environnementales (climat, pollution, eau, biodiversité, ressources et économie circulaire), sociales (personnel de l'entreprise, travailleurs de la chaîne de valeur, communautés affectées, consommateurs et utilisateurs finaux) et de gouvernance (conduite des affaires) ; les émissions de gaz à effet de serre publiées comprennent les émissions indirectes de la chaîne de valeur (scope 3), dont celles des produits achetés |
| Écoconception des services numériques | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié le 17 mai 2024 par l'Arcep et l'Arcom, en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement, algorithmie et IA…) : vérifier l'utilité d'un service, le dimensionner au juste besoin et en limiter l'impact dès sa conception |

### Travail à faire

Six mois après le rachat, le système d'information de PÉTALUNE n'a jamais été audité. L'origine des ingrédients repose sur des certificats papier et des contrefaçons circulent à l'export. Une panne de 36 heures a désorganisé les ventes de décembre 2027, tandis que la fraude en ligne augmente. La politique de sécurité de 2019 ignore PÉTALUNE, le commerce en ligne et les logiciels loués. Enfin, deux distributeurs demandent des données de durabilité que personne ne sait produire, et le marketing veut recourir à l'IA générative. M. FERRANDAC vous demande d'auditer, de sécuriser et de rendre responsable le système d'information du groupe. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les conditions de réussite de l'audit du système d'information de PÉTALUNE (2 points)**

Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, quatre facteurs de succès de l'audit du système d'information de PÉTALUNE, chacun assorti du point de vigilance que révèle l'annexe et de la mesure que vous proposez pour y répondre. Aucune démarche complète de la mission, aucun constat d'audit, aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.2 – La blockchain au service de l'origine des ingrédients et de l'authenticité des produits (1,5 point)**

Après avoir présenté les principales catégories d'applications de la blockchain, rattachez chacune des trois propositions de SCELLORA (annexe 3.2) à l'une d'elles et appréciez sa pertinence au regard du troisième objectif d'« OLMIRÈNE 2032 », puis indiquez l'ordre dans lequel vous les retiendriez. Aucune explication du fonctionnement d'un registre, aucun développement et aucune analyse juridique ne sont attendus.

**3.3 – La panne des fêtes et la détection de la fraude (3 points)**

a) Après avoir défini l'analyse d'impact sur l'activité, conduisez, à partir de l'annexe 3.3, l'analyse d'impact d'un arrêt du PGI et du site marchand pendant la période des fêtes : identifiez les processus touchés à partir des dépendances décrites, évaluez avec l'échelle de l'annexe 3.3 D l'impact de la panne de décembre 2027 sur les processus et les clients, sur la continuité de service et sur les états financiers, en justifiant chaque niveau, puis concluez pour les fêtes de 2028. Aucun plan de continuité ni de reprise détaillé, aucune écriture, aucune règle comptable et aucun calcul ne sont attendus.

b) Appréciez les apports et les limites du module d'intelligence artificielle proposé par SOLDAVIA Paiements pour détecter la fraude aux paiements et aux points de fidélité, puis indiquez trois conditions auxquelles vous le retiendriez. Aucun classement de l'outil au regard de l'AI Act n'est attendu.

**3.4 – La politique de sécurité du groupe élargi et les rôles de chacun (3 points)**

a) Après avoir défini la politique de sécurité du système d'information et la résilience organisationnelle, proposez, à partir des annexes 3.3 et 3.4, la politique de sécurité du système d'information du groupe élargi à PÉTALUNE : ses principes, son périmètre, ses dispositions de résilience organisationnelle et son pilotage, que vous illustrerez par un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun paramétrage d'équipement, aucune démarche de reconnaissance formelle d'une norme et aucun essai technique de sécurité ne sont attendus.

b) Précisez, dans un tableau, les rôles et les responsabilités en matière de sécurité de la direction générale et du comité de direction, de la DSI, du responsable de la sécurité du système d'information, de la déléguée à la protection des données, des fondateurs de PÉTALUNE et des prestataires (CORALVIS et éditeurs des logiciels loués), puis indiquez et justifiez le rattachement que vous proposez pour le responsable de la sécurité du système d'information. Aucun assujettissement à un texte sur la cybersécurité n'est à déterminer.

**3.5 – Les données de durabilité et une IA générative responsable (3,5 points)**

a) Présentez, à partir des annexes 3.5 et 3.6, ce que les exigences de la CSRD et des ESRS impliquent pour la collecte, la traçabilité et la fiabilité des données demandées par les deux distributeurs, puis le rôle du système d'information et de la DSI pour y répondre. L'assujettissement d'OLMIRÈNE n'est pas à déterminer et aucune donnée n'est à calculer.

b) Proposez une stratégie de transition numérique responsable pour les deux projets d'IA générative du marketing : le choix de l'hébergement, le recours à des modèles frugaux et une trajectoire en étapes, suivie par un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe ; indiquez ensuite deux limites de cette stratégie. Aucun calcul d'empreinte n'est attendu et l'AI Act n'est à citer qu'en principe.
