# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 119

**DOSSIER 2 – ÉCHANGER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LE SYSTÈME D'INFORMATION (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 40, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2028. QUENTREVAL est une entreprise de collecte, de tri et de valorisation des déchets des entreprises : commerces, industries, chantiers, bureaux et grande distribution. Fondée en 1991, elle a son siège à Faverlis, une ville de l'est de la France. C'est une société par actions simplifiée, détenue depuis 2025 à 65 % par le fonds de capital-investissement Ombrevelle Capital et à 35 % par sa présidente et une douzaine de cadres dirigeants. Depuis 22 agences, elle collecte les déchets de 14 000 clients avec 380 camions et 45 000 conteneurs, dont 30 % sont équipés de capteurs de remplissage, puis les trie dans six centres de tri. En 2027, elle a réalisé un chiffre d'affaires de 240 M€ et employé en moyenne 1 300 salariés, dont 700 chauffeurs et équipiers de collecte. Le fonds lui demande chaque année un reporting environnemental, social et de gouvernance. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « QUENTREVAL 2030 », adopté avec le fonds en 2025, fixe quatre objectifs. Le premier est d'augmenter la part des déchets valorisés et de vendre davantage de matières recyclées aux industriels. Le deuxième est d'optimiser les tournées et la productivité des centres de tri. Le troisième est d'offrir aux clients une traçabilité complète de leurs déchets, de la collecte à la valorisation. Le quatrième est de sécuriser l'exploitation et de réduire l'empreinte environnementale de l'entreprise, y compris celle de son numérique. Le système d'information comprend un logiciel métier développé en 2009 par une entreprise de services du numérique et maintenu par elle (contrats, ordres de collecte, pesées, facturation), un progiciel de gestion intégré pour la comptabilité et les achats, un logiciel d'optimisation des tournées en mode SaaS, une application embarquée sur les tablettes des camions, les ponts-bascules connectés des six centres, le système de pilotage de la chaîne de tri automatisée du principal centre, un portail des clients, un outil de gestion de la relation client et de nombreux tableurs. La direction des systèmes d'information compte 28 personnes ; les dépenses du système d'information se sont élevées à environ 7 M€ en 2027.

Vous êtes associé(e) dans un cabinet d'audit et de conseil en systèmes d'information. La présidente de QUENTREVAL, Mme Agnès MALVERTIN, et le fonds Ombrevelle Capital ont confié à votre cabinet une revue du système d'information à mi-parcours du plan ; vous travaillez avec le directeur des systèmes d'information, M. Romain CASTERMONT. Trois travaux vous sont demandés : aligner, organiser et faire évoluer le système d'information (dossier 1) ; échanger, analyser et gouverner les données et piloter le SI (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de QUENTREVAL et chiffres clés

QUENTREVAL est une entreprise de collecte, de tri et de valorisation des déchets des entreprises (commerces, industries, chantiers, bureaux et grande distribution), fondée en 1991 ; son siège est à Faverlis, une ville de l'est de la France. C'est une société par actions simplifiée non cotée, détenue depuis 2025 à 65 % par le fonds de capital-investissement Ombrevelle Capital et à 35 % par sa présidente et une douzaine de cadres dirigeants ; un comité de suivi réunit chaque trimestre la direction et le fonds. Mme Agnès MALVERTIN est la présidente de QUENTREVAL ; M. Romain CASTERMONT en est le directeur des systèmes d'information. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les activités**

- Collecte des déchets des entreprises : cartons, papiers, plastiques, bois, métaux, déchets non dangereux en mélange et biodéchets.
- Tri dans six centres de tri, dont le principal est équipé d'une chaîne de tri automatisée (tri optique).
- Vente de matières recyclées aux industriels.

QUENTREVAL ne collecte ni les ordures ménagères pour des collectivités, ni les déchets dangereux, ni les déchets d'activités de soins.

**QUENTREVAL en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Agences | 22 |
| Clients | 14 000 |
| Camions | 380 |
| Conteneurs | 45 000, dont 30 % équipés de capteurs de remplissage |
| Centres de tri | 6, dont 1 équipé d'une chaîne de tri automatisée |
| Chiffre d'affaires | 240 M€ |
| Salariés (effectif moyen) | 1 300, dont 700 chauffeurs et équipiers de collecte |
| Direction des systèmes d'information (DSI) | 28 personnes |
| Dépenses du système d'information | environ 7 M€ |

**Le système d'information en quelques lignes**

- un logiciel métier développé en 2009 par une entreprise de services du numérique (ESN), qui en assure toujours la maintenance : contrats, ordres de collecte, pesées, facturation au poids et au passage ;
- un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ;
- un logiciel d'optimisation des tournées en mode SaaS ;
- une application embarquée sur les tablettes des camions : ordres de passage, photographies des conteneurs, signature ;
- les ponts-bascules connectés des six centres de tri ;
- le système de pilotage de la chaîne de tri automatisée du principal centre ;
- un portail des clients ;
- un outil de gestion de la relation client ;
- de nombreux tableurs.

**Le plan « QUENTREVAL 2030 » (2025)**

1. Augmenter la part des déchets valorisés et vendre davantage de matières recyclées aux industriels.
2. Optimiser les tournées et la productivité des centres de tri.
3. Offrir aux clients une traçabilité complète de leurs déchets, de la collecte à la valorisation.
4. Sécuriser l'exploitation et réduire l'empreinte environnementale de l'entreprise, y compris celle de son numérique.

**Le reporting demandé par le fonds**

Ombrevelle Capital demande chaque année à QUENTREVAL un reporting environnemental, social et de gouvernance (ESG).

### ANNEXE 2.1 – Ce que demandent nos grands clients (courriels reçus par la direction commerciale et état des échanges établi par la DSI, avril 2028)

**A. Deux courriels**

- **De la directrice de l'environnement de CORBELLANE, enseigne de 300 supermarchés, cliente de QUENTREVAL dans les 22 agences** : « Nos actionnaires et nos clients nous interrogent sur nos déchets, magasin par magasin. Nous voulons recevoir **chaque jour**, directement dans notre propre outil de pilotage environnemental, les pesées de la veille et le taux de valorisation de chacun de nos 300 magasins, par matière. Aujourd'hui, nous recevons chaque mois 300 rapports en PDF que deux personnes de notre siège recopient à la main ; les noms des matières et les unités changent d'une agence à l'autre. Nos fournisseurs d'énergie et d'eau nous transmettent déjà leurs données automatiquement. »
- **Du directeur des achats de SOLMARDEN Plastiques, fabricant d'emballages, acheteur de balles de plastique et de carton triés** : « Pour planifier notre production, nous avons besoin de connaître **à tout moment**, depuis notre système d'achats, les quantités de balles disponibles dans vos six centres de tri, par matière, avec leur qualité et leur date de disponibilité. Aujourd'hui, nous téléphonons à vos centres, et le tableur que vous nous envoyez le lundi est périmé dès le mardi. Si nous ne pouvons pas réserver vite, nous achèterons ailleurs. »

Les bennes et les compacteurs des magasins de CORBELLANE sont collectés un par un et pesés à chaque passage : chaque pesée se rapporte à un seul magasin.

**B. Les échanges actuels avec les clients**

| Échange | Comment | Constat de la DSI |
|---|---|---|
| Rapports de collecte et de valorisation | rapports en PDF construits à la main chaque mois par les assistantes commerciales, à partir d'exports du logiciel métier et des tableurs des centres de tri | environ 300 heures par mois ; rapport disponible trois semaines après la fin du mois |
| Fichiers de pesées | fichiers tableur envoyés par courriel aux clients qui les demandent | colonnes, libellés des matières (« cartons », « carton-papier », « emballages carton ») et unités (kilogrammes ou tonnes) différents selon les agences |
| Portail des clients | consultation des passages et des factures | aucun téléchargement de données structurées |
| Stocks de balles des centres de tri | un tableur par centre, mis à jour chaque lundi ; seul le principal centre enregistre ses balles dans le système de pilotage de la chaîne de tri | aucun accès des clients industriels |

- Huit autres grands clients et deux autres industriels ont fait des demandes semblables en 2027.
- Le logiciel métier n'offre aucune interface d'accès à ses données : elles en sortent par des exports chaque nuit.

Aucun détail technique des échanges, aucun schéma de données et aucun nom de logiciel ne sont attendus.

### ANNEXE 2.2 – Le référentiel des points de collecte et des conteneurs (extrait du logiciel métier et constats de la DSI, avril 2028)

**A. Extrait du référentiel (dix lignes, trois agences)**

| Code du point | Agence | Client | Adresse du point | Conteneur | Type de conteneur (saisie libre) | Capteur | Statut du conteneur | Dernière mise à jour |
|---|---|---|---|---|---|---|---|---|
| 03-001245 | 03 | CORBELLANE, magasin 112 | 14 rue des Tanneurs | C-03-88412 | compacteur 20 m3 | oui | en service | 12/01/2028 |
| 03-001246 | 03 | CORBELLANE, magasin 112 | 14, r. des Tanneurs | C-03-88413 | Benne 30m3 | non | en service | (vide) |
| 03-002310 | 03 | client 40213 (restaurant) | zone d'activités | C-03-90127 | bac 770 L | non | en service | 05/09/2021 |
| 03-002311 | 03 | client 40213 (restaurant) | zone d'activités, cour arrière | C-03-90128 | BAC 770 | non | en service | (vide) |
| PT11-0457 | 11 | client 51877 (usine) | 2 route de la Gare | C-11-30551 | benne 30 m3 | oui | retiré le 15/03/2027 | 15/03/2027 |
| PT11-0457 | 11 | client 51877 (usine) | 2 route de la Gare | C-11-30899 | bne 30 | non | en service | 16/03/2027 |
| PT11-0912 | 11 | client 52004 (chantier) | (vide) | C-11-31200 | Benne TP 15 | non | en service | 02/02/2028 |
| 17/0088 | 17 | client 60321 (bureaux) | 8 allée des Tilleuls, bâtiment B | C-17-12004 | bac 660 l | non | en service | (vide) |
| 17/0088-A | 17 | client 60321 (bureaux) | 8 allée des Tilleuls, quai | C-17-12005 | bac 660 l | non | en service | 11/11/2027 |
| 17/0091 | 17 | client 60458 (supermarché) | 21 avenue du Lac | C-17-12100 | compacteur | oui | en service | 03/04/2028 |

**B. Constats de la DSI (contrôle de 2 000 points de collecte tirés au hasard, mars 2028)**

- 12 % des adresses sont incomplètes (vides, sans numéro ou réduites à « zone d'activités ») : le logiciel d'optimisation des tournées place mal ces points, et les chauffeurs remplaçants ne les trouvent pas.
- 5 % des points de collecte sont saisis deux fois, avec deux codes différents.
- 35 libellés différents désignent les 9 types de conteneurs réellement utilisés ; le volume n'est pas toujours indiqué.
- Environ 400 capteurs sont encore rattachés à des conteneurs retirés : leurs mesures ne correspondent à aucun conteneur en service.
- La date de dernière mise à jour est vide pour 30 % des lignes.
- Chaque agence a son propre format de code : « 03-001245 », « PT11-0457 », « 17/0088 ».
- Aucune définition partagée du « point de collecte » : pour certaines agences, c'est l'adresse du client ; pour d'autres, chaque emplacement de conteneurs sur un même site (cour, quai, bâtiment).
- Les points de collecte et les conteneurs sont créés et modifiés par les assistantes de chacune des 22 agences ; personne n'en est responsable au niveau de l'entreprise.

Aucune requête, aucun calcul et aucun modèle de données ne sont attendus.

### ANNEXE 2.3 – Optimiser les tournées (note de M. Thierry BALANDRAC, directeur de l'exploitation, et données 2025-2027, avril 2028)

**A. Taux de remplissage moyen des conteneurs au moment de la collecte**

| Famille de déchets | 2025 | 2026 | 2027 | Part des passages « à vide » en 2027 | Passages en 2027 |
|---|---|---|---|---|---|
| Cartons et papiers | 64 % | 61 % | 57 % | 20 % | environ 300 000 |
| Plastiques | 58 % | 55 % | 51 % | 24 % | environ 150 000 |
| Bois | 70 % | 71 % | 70 % | 8 % | environ 100 000 |
| Métaux | 68 % | 67 % | 68 % | 9 % | environ 50 000 |
| Déchets non dangereux en mélange | 79 % | 80 % | 80 % | 4 % | environ 300 000 |
| Biodéchets | 84 % | 85 % | 86 % | 2 % | environ 200 000 |
| **Ensemble** | **72 %** | **71 %** | **69 %** | **11 %, soit environ 120 000 passages** | **environ 1,1 million** |

- Un passage est dit « à vide » quand le conteneur est rempli au quart ou moins au moment de la collecte. Près de 100 000 des quelque 120 000 passages « à vide » de 2027 concernent les cartons, les papiers et les plastiques.
- Le taux de remplissage est mesuré par le capteur pour les conteneurs qui en sont équipés (environ 13 500) ; pour les autres, il est déclaré par le chauffeur sur la tablette (vide, un quart, moitié, trois quarts, plein).
- Les conteneurs équipés de capteurs ont le même taux de remplissage moyen que les autres : leurs mesures, conservées sur la plateforme du fabricant des capteurs, ne servent pas à planifier les passages.

**B. Les données disponibles**

| Données | Où elles se trouvent | Depuis |
|---|---|---|
| Mesures des capteurs (remplissage, toutes les heures) | plateforme du fabricant des capteurs ; export possible chaque jour | 2024, au fur et à mesure de l'équipement |
| Historique des tournées (trajets, horaires, passages réalisés, remplissage déclaré) | logiciel d'optimisation des tournées | 2023 |
| Pesées | logiciel métier | 2009 |
| Contrats (type et volume des conteneurs, fréquence de passage prévue, activité du client) | logiciel métier et référentiel des points de collecte | 2009 |

**C. Note de M. Thierry BALANDRAC**

« J'ai trois demandes.
1. **Comprendre ce qui s'est passé** : le remplissage baisse depuis 2025 pour les cartons, les papiers et les plastiques. Dans quelles agences, pour quels clients, à quels moments de l'année ? Je pense que la baisse vient des quelque 1 500 contrats signés avec des bureaux depuis 2025, avec deux passages par semaine fixés par les commerciaux, mais personne ne l'a vérifié.
2. **Repérer des profils de clients** : je veux savoir quels groupes de clients ont des conteneurs trop grands ou des passages trop fréquents pour ce qu'ils produisent réellement, et lesquels débordent.
3. **Anticiper les remplissages** : je veux savoir la veille quels conteneurs seront pleins le lendemain, pour ne passer que là où il le faut.

Attention : la plupart de nos contrats sont facturés au passage ; si nous passons moins souvent, il faudra revoir nos offres avec la direction commerciale. »

**D. Les outils d'analyse aujourd'hui**

| Outil | Ce qu'il fait | Constats |
|---|---|---|
| Tableurs à macros | 25 fichiers construits depuis 2018 par M. Julien TRESSAUD, contrôleur de gestion de l'exploitation, seul à les comprendre ; alimentés par des exports du logiciel métier et du logiciel d'optimisation | quatre jours de travail par mois ; résultats envoyés aux agences trois semaines après la fin du mois ; aucune analyse produite pendant son absence de six semaines en 2027 ; mesures des capteurs non intégrées |
| Rapports standards du logiciel d'optimisation des tournées (SaaS) | 15 rapports prédéfinis : kilomètres, durées, passages par tournée et par agence | jugés rigides : impossible de les modifier ou d'y croiser les pesées, les contrats ou les mesures des capteurs ; à jour chaque matin |
| Outil décisionnel en libre-service (proposition de la DSI) | connexion aux données du logiciel métier, du logiciel d'optimisation et de la plateforme des capteurs ; tableaux de bord et analyses construits par les utilisateurs | abonnement d'environ 50 000 € par an pour 60 utilisateurs (direction de l'exploitation, responsables d'agence, contrôle de gestion) ; aucun utilisateur formé ; aucune définition commune des indicateurs (« taux de remplissage », « passage à vide ») |

Aucun calcul statistique, aucun modèle de prévision à construire et aucun nom de produit ne sont attendus.

### ANNEXE 2.4 – Que deviennent les données des tournées ? (inventaire de la DSI, avril 2028)

| Données | Créées par | Stockées | Conservation aujourd'hui | Utilisation constatée |
|---|---|---|---|---|
| Positions des camions, toutes les 30 secondes, avec le chauffeur de la tournée | boîtier de géolocalisation de chaque camion | logiciel d'optimisation des tournées (SaaS) | sans limite depuis 2023 : plus de 100 millions de positions par an | suivi en direct par les agences ; réponse aux réclamations des clients sur un passage, déposées dans les trois mois qui suivent ; au-delà, l'exploitation n'utilise que les kilomètres et les durées par tournée |
| Photographies des conteneurs | application embarquée sur les tablettes | serveurs du logiciel métier | sans limite : environ 1,1 million par an | preuve du passage et litiges (conteneur débordant, déchets mal triés), dans les trois mois |
| Images des caméras embarquées | caméras installées à titre de test sur dix camions depuis janvier 2028 | espace de stockage du fournisseur des caméras | durée réglée par défaut par le fournisseur ; personne ne l'a choisie | test en cours, non encore évalué |
| Pesées | ponts-bascules connectés des six centres | logiciel métier | sans limite depuis 2009 | facturation au poids, rapports aux clients, reporting environnemental demandé par le fonds |
| Fichiers des clients (contrats, contacts) | commerciaux et assistantes d'agence | outil de gestion de la relation client et logiciel métier | aucune règle : contacts de clients partis depuis des années encore présents | relation commerciale, facturation |

**Constats**

- Environ 3 000 fichiers tableur, sur les postes et les dossiers partagés des agences, contiennent des copies de positions, de pesées et de contacts ; personne ne sait lesquels sont encore utiles.
- La direction financière demande que les pesées facturées soient conservées aussi longtemps que les factures auxquelles elles se rapportent ; aucune autre durée n'a été fixée.
- Personne ne sait qui décide de la conservation ou de la suppression de ces données : « le logiciel d'optimisation garde tout, personne ne le lui a demandé » (M. Romain CASTERMONT).
- Les positions des camions et les images des caméras se rapportent aux chauffeurs et aux équipiers ; les images peuvent montrer des passants et des plaques d'immatriculation ; les fichiers des clients contiennent les coordonnées de leurs contacts. Aucune donnée de santé n'est traitée.

Aucune analyse juridique, aucune analyse des risques des caméras et aucun droit du travail ne sont attendus.

### ANNEXE 2.5 – Le reporting du SI au comité de suivi (extrait présenté par M. Romain CASTERMONT au comité de suivi de mars 2028 et remarques de Mme Clémence ROSTERVAL, associée opérationnelle d'Ombrevelle Capital)

**A. La page consacrée au système d'information**

| Rubrique | 2026 | 2027 |
|---|---|---|
| Personnel de la DSI (28 personnes) | 2,4 M€ | 2,5 M€ |
| Maintenance du logiciel métier par l'ESN | 0,9 M€ | 0,9 M€ |
| Abonnements SaaS et licences | 1,3 M€ | 1,5 M€ |
| Matériel et télécommunications (tablettes, réseau, ponts-bascules) | 1,2 M€ | 1,3 M€ |
| Autres prestations | 0,8 M€ | 0,8 M€ |
| **Dépenses du système d'information** | **6,6 M€** | **7,0 M€, soit environ 2,9 % du chiffre d'affaires** |
| Tickets d'assistance reçus | 9 600 | 10 800 |
| Tickets d'assistance résolus | 9 400 | 10 500 |

**B. Ce que la page ne dit pas (constats du cabinet)**

- **La disponibilité des applications critiques** : les responsables d'agence signalent des interruptions du logiciel d'optimisation des tournées et de l'application embarquée au départ des camions, vers 5 h, sans que leur nombre ni leur durée soient connus ; les tournées partent alors sur papier.
- **Les risques** : aucun recensement des incidents de sécurité, aucune liste des principaux risques du système d'information ni de leur évolution.
- **L'avancement des projets** du plan « QUENTREVAL 2030 » : ni jalons, ni délais, ni dépenses engagées par projet.
- **La satisfaction des utilisateurs** : jamais mesurée, ni dans les agences ni au siège.

**C. Remarques de Mme Clémence ROSTERVAL**

« Une page de coûts et de tickets ne me dit ni si le système d'information tient, ni s'il sert le plan. Les tickets augmentent de plus de 10 % : est-ce une bonne ou une mauvaise nouvelle ? Je veux un tableau équilibré — ce que le système d'information rend possible, ce qu'il coûte, les risques qu'il nous fait courir —, lisible en cinq minutes : huit indicateurs au plus, chacun avec sa cible et sa tendance, présentés à chaque comité de suivi trimestriel. »

Aucune analyse d'écarts et aucun calcul de coûts complets ne sont attendus.

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des chauffeurs et équipiers (identité, positions des camions, images des caméras embarquées) et des salariés sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; aucune analyse juridique n'est attendue |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : la gouvernance des données y est au centre de onze domaines (dont l'intégration et l'interopérabilité, les données de référence, les métadonnées, la qualité) ; il décrit les rôles de propriétaire et d'intendant des données |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |

### Travail à faire

Le plan « QUENTREVAL 2030 » veut optimiser les tournées et offrir aux clients une traçabilité complète de leurs déchets. Or les grands clients reçoivent des PDF et des tableurs qu'ils recopient, le référentiel des points de collecte et des conteneurs est mal tenu, les analyses des tournées reposent sur les tableurs d'une seule personne, personne ne décide du sort des données des tournées, et le comité de suivi ne voit du système d'information que ses coûts et ses tickets. M. CASTERMONT vous demande de l'aider à échanger, analyser et gouverner les données et à piloter le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Les échanges de données avec les grands clients (2 points)**

Après avoir présenté la notion d'interopérabilité ainsi que le rôle des formats ouverts et des API, proposez, à partir de l'annexe 2.1, le mode d'échange adapté à chacune des deux demandes (CORBELLANE et SOLMARDEN Plastiques), en le justifiant, puis indiquez deux conditions, sémantiques ou organisationnelles, sans lesquelles ces échanges ne fonctionneront pas. Aucun détail technique des échanges et aucun schéma de données ne sont attendus.

**2.2 – La qualité du référentiel des points de collecte et des conteneurs (2 points)**

Diagnostiquez, à partir des annexes 2.2 et 2.6, quatre défauts du référentiel des points de collecte et des conteneurs, en rattachant chacun à une dimension de la qualité des données et en indiquant sa conséquence pour l'exploitation. Proposez ensuite le contenu du dictionnaire de données pour deux attributs du référentiel, puis deux règles de maintien de la qualité. Aucune requête et aucun modèle de données ne sont attendus.

**2.3 – Les méthodes d'analyse et les outils décisionnels des tournées (4 points)**

a) Associez, à partir de l'annexe 2.3, chacune des trois demandes de M. BALANDRAC à une méthode d'analyse (descriptive, exploratoire, prédictive), en précisant pour chacune les données mobilisées et une limite, puis montrez en quoi le mode de facturation des contrats (annexe 2.3) doit orienter l'usage de ces analyses. Aucun calcul statistique et aucun modèle de prévision à construire ne sont attendus.

b) Comparez les tableurs à macros, les rapports standards du logiciel d'optimisation des tournées et un outil décisionnel en libre-service selon quatre critères de votre choix, puis recommandez une solution et ses conditions de réussite. Aucun nom de produit n'est attendu.

**2.4 – Le cycle de vie et la gouvernance des données des tournées (2 points)**

Décrivez, à partir des annexes 2.4 et 2.6, le cycle de vie de deux catégories de données des tournées, de leur création à leur suppression, puis attribuez au sein de QUENTREVAL les rôles de propriétaire et d'intendant des données décrits par le DAMA-DMBOK, ainsi que celui de dépositaire. Aucune analyse juridique n'est attendue.

**2.5 – Le tableau de bord du système d'information pour le comité de suivi (2 points)**

Appréciez, à partir de l'annexe 2.5, le reporting actuel du système d'information, puis proposez la structure d'un tableau de bord du SI destiné au comité de suivi, qui équilibre performance, risques et coûts. Définissez quatre indicateurs, chacun par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.
