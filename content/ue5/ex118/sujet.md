# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 118

**DOSSIER 1 – ALIGNER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 1.2 – Le plan de création de valeur et le système d'information (extraits du plan présenté par Ombrevelle Capital en 2025 et commentaires de M. Romain CASTERMONT, avril 2028)

**A. Les quatre leviers du plan de création de valeur**

| Levier | Ce que prévoit le plan | Ce que le plan dit du système d'information |
|---|---|---|
| 1. Vendre davantage de matières recyclées | porter la part des déchets valorisés de 55 % en 2025 à 70 % en 2030 (58 % en 2027) ; signer des contrats pluriannuels avec des industriels acheteurs de matières | rien |
| 2. Améliorer la productivité des tournées | réduire de 10 % d'ici 2030 les kilomètres parcourus par tonne collectée | « le logiciel d'optimisation des tournées est déjà en place » |
| 3. Lancer une offre de traçabilité « premium », facturée aux grands clients | un rapport mensuel par site du client : tonnages collectés par matière, part valorisée, destination des matières ; offre lancée en janvier 2028 | « les données existent déjà dans les logiciels » |
| 4. Réduire les coûts du système d'information | ramener les dépenses du système d'information d'environ 7 M€ en 2027 à 6 M€ en 2030 | « le système d'information est un poste de frais généraux, à réduire comme les autres » |

**B. Commentaires de M. Romain CASTERMONT**

- « Dans ce plan, le système d'information n'apparaît que comme un coût. Personne ne s'est demandé ce qu'il devait rendre possible. »
- « Les projets numériques du plan ont été décidés à partir des besoins exprimés par les directions métiers, sans examen de ce que notre système d'information sait faire. »
- « La traçabilité premium suppose de relier, pour chaque client, les passages des camions, les pesées et les tonnages triés par matière. Notre logiciel métier, développé en 2009, ne le fait pas, et chaque évolution demande plusieurs mois à l'ESN qui le maintient. »
- « J'ai appris le lancement de l'offre de traçabilité premium en janvier 2028 par un client, qui m'appelait pour obtenir son premier rapport. »
- « Les capteurs de remplissage équipent 30 % des conteneurs, mais leurs mesures restent sur la plateforme de leur fabricant : ni les tournées ni les commerciaux ne s'en servent. Le plan n'en parle pas, alors qu'elles permettraient de collecter un conteneur quand il est plein et de proposer de nouveaux services aux clients. »
- « En 2027, environ 70 % du temps des équipes de la DSI est allé à la maintenance de l'existant. »

Aucun calcul de rentabilité, aucune valorisation et aucune analyse stratégique générale du secteur ne sont attendus.

### ANNEXE 1.3 – « Personne ne nous écoute » (verbatims recueillis par le cabinet et constats, avril 2028)

**A. Verbatims**

- **Mme Agnès MALVERTIN, présidente** : « Quand je demande quelque chose à la DSI, on me répond en termes techniques et en mois. J'ai besoin de savoir ce qui est possible, quand et à quel prix. »
- **Mme Clémence ROSTERVAL, associée opérationnelle d'Ombrevelle Capital** : « Le plan prévoit 1 M€ d'économies sur le système d'information d'ici 2030. À chaque comité de suivi, je veux voir des résultats. Un projet de deux ans ne m'intéresse que s'il rapporte vite. »
- **M. Thierry BALANDRAC, directeur de l'exploitation** : « La DSI est trop lente. Dix agences n'ont pas attendu : en 2026, six ont acheté un outil de planification des bennes en mode SaaS et quatre en ont acheté un autre, sur leur budget. Ces outils marchent, même s'ils ne communiquent pas avec le logiciel métier. »
- **Mme Nadia KERVALOT, directrice commerciale** : « Nous avons vendu la traçabilité premium à 40 grands clients, qui attendent un rapport mensuel par site. Mes assistantes le construisent à la main. La DSI dit que ce n'est pas dans ses priorités : mais qui fixe ses priorités ? »
- **M. Didier GASPELLE, responsable des centres de tri** : « Nos demandes passent toujours après celles du commerce et de l'exploitation, et personne ne nous explique pourquoi. »
- **M. Romain CASTERMONT, directeur des systèmes d'information** : « Je découvre les demandes au comité de suivi, quand le fonds demande où en est un projet dont je n'ai jamais entendu parler. Les demandes m'arrivent par courriel ou dans un couloir : 120 attendent, toutes « urgentes ». Personne ne m'a demandé mon avis avant de vendre la traçabilité premium. »

**B. Constats du cabinet**

- M. CASTERMONT est rattaché à la directrice financière, Mme Laure ESTARDIN ; il ne siège pas au comité de direction. Il est invité au comité de suivi trimestriel pour le seul point consacré au budget du système d'information.
- Aucune instance ne réunit la DSI et les directions métiers pour arbitrer entre les demandes ; aucune direction n'a d'interlocuteur désigné à la DSI, et la DSI n'a d'interlocuteur désigné dans aucune direction.
- Les achats de logiciels par les agences ne sont soumis à aucun avis de la DSI.

La gestion des compétences n'est pas à traiter et aucun droit des sociétés n'est attendu.

### ANNEXE 1.4 – De la commande à la facture (description du système d'information par la DSI, avril 2028)

1. **La demande du client** : les demandes de collecte arrivent à l'agence par le portail des clients (environ 20 %), par téléphone (50 %) ou par courriel (30 %) ; les demandes déposées sur le portail parviennent elles aussi à l'agence par courriel. Les assistantes d'agence saisissent toutes les demandes dans le logiciel métier, qui crée l'ordre de collecte. Les contrats négociés par les commerciaux dans l'outil de gestion de la relation client sont ressaisis dans le logiciel métier.
2. **La planification** : chaque soir, le logiciel métier exporte dans un fichier les ordres de collecte du lendemain, que la DSI charge dans le logiciel d'optimisation des tournées, en mode SaaS, qui calcule les tournées. Dans dix agences, les bennes des chantiers sont planifiées dans l'un des deux outils achetés par les agences en 2026 (annexe 1.3) ; ces ordres sont ensuite ressaisis dans le logiciel métier pour être facturés.
3. **La collecte** : le logiciel d'optimisation envoie les tournées aux tablettes des camions. L'application embarquée affiche les ordres de passage ; le chauffeur photographie le conteneur et fait signer le client. Les passages réalisés, avec les photographies et les signatures, reviennent au logiciel d'optimisation, puis, chaque nuit, au logiciel métier.
4. **Les capteurs** : les capteurs de remplissage (environ 13 500 conteneurs) transmettent leurs mesures à la plateforme de leur fabricant, que quelques agences consultent à la demande ; aucune mesure ne rejoint le logiciel métier ni le logiciel d'optimisation.
5. **La pesée** : à l'entrée du centre de tri, le camion est pesé sur le pont-bascule connecté, qui envoie la pesée (camion, date, heure, poids) au logiciel métier. Un camion contient les déchets de plusieurs clients : la pesée n'est rattachée à aucun client.
6. **Le tri** : le système de pilotage de la chaîne de tri automatisée enregistre les tonnages triés par matière ; les cinq autres centres les notent dans des tableurs. Aucun de ces tonnages ne rejoint le logiciel métier.
7. **Le rapprochement** : chaque mois, le service de facturation rapproche dans un tableur les pesées et les passages pour répartir les tonnages entre les clients facturés au poids ; quatre personnes y consacrent environ dix jours.
8. **La facturation** : le logiciel métier calcule les factures, au poids et au passage, et les envoie aux clients par courrier ou par courriel.
9. **La comptabilité** : une fois par mois, le logiciel métier produit un fichier des écritures de facturation, que le service comptable contrôle puis charge dans le PGI.
10. **Les rapports de traçabilité** : les rapports mensuels des 40 grands clients de l'offre premium sont construits à la main, dans des tableurs, à partir d'exports du logiciel métier, des tableurs des centres de tri et du système de pilotage de la chaîne de tri.

Aucune solution du marché n'est à proposer et aucun détail technique des échanges n'est attendu.

### ANNEXE 1.5 – La maintenance du logiciel métier (extraits du contrat avec CORVEZAN Informatique et notes de la DSI, avril 2028)

**A. Extraits du contrat de maintenance**

CORVEZAN Informatique est l'ESN qui a développé le logiciel métier en 2009 et qui en assure la maintenance.

| Article | Extrait |
|---|---|
| Article 1 – Objet | « CORVEZAN Informatique assure la maintenance corrective et évolutive du logiciel métier de QUENTREVAL. » |
| Article 3 – Durée | « Le contrat est conclu pour un an à compter du 1er janvier 2012. Il est reconduit tacitement d'année en année, sauf dénonciation par l'une des parties six mois avant son échéance. » |
| Article 4 – Prix | « Les interventions sont facturées au temps passé, au tarif journalier en vigueur. » |
| Article 5 – Délais | « CORVEZAN Informatique intervient dans les meilleurs délais. » |
| Article 6 – Évolutions | « Chaque évolution fait l'objet d'un devis accepté par QUENTREVAL. » |

Le contrat ne contient aucune clause sur le code source, la documentation, les niveaux de service, le suivi de la prestation ni la fin du contrat. Son échéance actuelle est le 31 décembre 2028.

**B. Notes de la DSI**

| Donnée 2027 | Valeur |
|---|---|
| Montant facturé par CORVEZAN Informatique | 900 000 € |
| Jours facturés | 1 200, dont 700 de corrections et 500 d'évolutions |
| Délai moyen de correction d'une anomalie bloquante | 9 jours ouvrés |
| Part de QUENTREVAL dans le chiffre d'affaires de CORVEZAN Informatique | environ un quart |

- Une seule personne de CORVEZAN Informatique connaît l'ensemble du code du logiciel ; les autres intervenants s'appuient sur elle pour toute correction complexe. Elle doit partir à la retraite en 2030.
- Le code source et la documentation sont conservés par CORVEZAN Informatique ; QUENTREVAL n'en détient aucune copie.
- Aucun indicateur et aucun comité ne suivent la prestation ; les factures sont contrôlées une à une.
- Le fonds demande de réduire de 20 % le coût de la maintenance, soit environ 180 000 € par an.
- M. CASTERMONT : « Avant d'envisager le remplacement du logiciel métier, qui ne sera pas décidé avant 2029, je veux renégocier ce contrat. Si la négociation échoue, nous devons pouvoir le dénoncer avant la fin du mois de juin. »

Aucune analyse juridique au-delà du principe n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.6 – Le projet NOMADE (fiche de lancement, avril 2028)

**A. La fiche de lancement**

| Rubrique | Contenu |
|---|---|
| Objet | remplacer l'application embarquée des 380 camions par une nouvelle application, installée sur 400 tablettes neuves, dont 20 de secours |
| Pourquoi maintenant | l'application actuelle, mise en service en 2016, ne reçoit plus de mises à jour de sécurité depuis 2027 ; ses tablettes ne sont plus fabriquées |
| Sponsor | M. Thierry BALANDRAC, directeur de l'exploitation |
| Chef de projet | une cheffe de projet de la DSI |
| Éditeur retenu | PIXALBE, éditeur créé en 2023, 15 salariés ; QUENTREVAL serait de loin son plus gros client |
| Intégrations | avec le logiciel d'optimisation des tournées (tournées, passages réalisés) et avec le logiciel métier (ordres de collecte, photographies, signatures) ; l'interface avec le logiciel métier sera développée par CORVEZAN Informatique (annexe 1.5) |
| Calendrier | contrat avec PIXALBE en juin 2028 ; déploiement dans les 22 agences de mars à juin 2029, avant l'été |
| Terrain | environ 15 % des points de collecte sont situés dans des zones sans couverture du réseau mobile (sous-sols, zones industrielles isolées) ; l'application actuelle y perd parfois les passages saisis |
| Utilisateurs | les chauffeurs et équipiers n'ont pas été consultés ; deux chefs d'équipe ont assisté à une démonstration ; environ un tiers des chauffeurs est peu à l'aise avec l'écrit (annexe 1.7) |
| Données traitées | positions des camions, photographies des conteneurs, signatures des clients, identité des chauffeurs |

**B. L'échelle d'évaluation des risques de la DSI**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | faible : peu probable avant la fin du projet | faible : gêne limitée, sans effet sur les clients |
| 2 | moyenne : possible | moyen : retard du déploiement ou service dégradé dans quelques agences |
| 3 | forte : probable | fort : collectes ou facturation perturbées dans de nombreuses agences, ou données exposées |

Criticité d'un risque (lecture de la matrice, sans calcul) :

| Impact \ Probabilité | 1 – faible | 2 – moyenne | 3 – forte |
|---|---|---|---|
| 3 – fort | moyenne | élevée | élevée |
| 2 – moyen | faible | moyenne | élevée |
| 1 – faible | faible | faible | moyenne |

Aucun chiffrage du projet n'est attendu, aucune méthode de projet n'est à choisir et aucun test technique de sécurité n'est à décrire.

### ANNEXE 1.7 – Les savoir-faire du terrain (témoignages recueillis dans les agences et les centres de tri, et constat de Mme Hélène VARDOUSSE, responsable qualité-sécurité-environnement, avril 2028)

**A. Témoignages**

- **M. Kévin LOMBRAIL, chef d'équipe dans une agence** : « Les accès difficiles, le code du portail, le quai trop étroit, l'heure à éviter, on se les passe de bouche à oreille. Quand un remplaçant part seul, il revient avec des passages manqués. Alors j'ai filmé avec mon téléphone 25 vidéos d'une minute, une par accès difficile. Elles circulent sur le groupe de messagerie de l'agence et tout le monde les regarde. »
- **Un chauffeur** : « Les consignes de tri de chaque client, je les connais par cœur : celui-ci ne veut pas de carton dans la benne à bois, celui-là sort ses bacs le jeudi. L'intranet, je ne l'ai jamais ouvert : il faut un ordinateur, un identifiant, et lire des pages. »
- **Une trieuse du principal centre de tri** : « Le geste pour repérer un plastique qui va bloquer la chaîne, ça ne s'écrit pas : on l'apprend à côté d'une ancienne. »

**B. Constat de Mme Hélène VARDOUSSE**

| Donnée | Valeur |
|---|---|
| Intranet documentaire créé par le siège en 2026 | 350 documents (procédures, fiches clients), rédigés au siège |
| Accès à l'intranet | depuis les ordinateurs des agences, avec un identifiant personnel |
| Chauffeurs et équipiers connectés au moins une fois en 2027 | 4 % |
| Départs à la retraite de chauffeurs, d'équipiers et de trieurs prévus d'ici 2030 | environ 120 |
| Chauffeurs peu à l'aise avec l'écrit | environ un tiers |
| Part des passages manqués de 2027 imputables à des chauffeurs remplaçants | environ 60 % |

« Personne n'a demandé aux chauffeurs ce dont ils avaient besoin. Les vidéos de M. LOMBRAIL sont précieuses, mais elles restent sur des téléphones personnels et montrent parfois des visages et des plaques d'immatriculation. »

Aucune règle de sécurité des machines n'est à exposer, aucun droit du travail n'est attendu, la gestion des compétences n'est pas à traiter et aucun choix de produit n'est attendu.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique ; modèle SAM | modèle théorique de Henderson et Venkatraman (1993) | l'alignement est la mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; le modèle croise un axe externe / interne et un axe métier / technologies de l'information, soit quatre domaines ; il décrit des perspectives d'alignement : exécution de la stratégie, transformation technologique, potentiel concurrentiel, niveau de service |
| Relations entre la DSI, la direction générale et les métiers | notions de cours ; COBIT 2019, référentiel de gouvernance et de management de l'informatique publié par l'ISACA, en vigueur | DSI « fournisseur » ou « partenaire » des métiers ; instances (comité stratégique du SI, comité d'arbitrage du portefeuille), rôles (interlocuteurs désignés des métiers), règles d'arbitrage ; la gouvernance évalue, oriente et surveille, le management exécute |
| Cartographie du système d'information | notion de cours | vue fonctionnelle (fonctions regroupées en blocs, indépendamment des logiciels), vue applicative (applications et flux : nature, sens, fréquence, mode), vue technique ; ressaisies, doublons et ruptures |
| Contrat de maintenance applicative | notions de cours (principes) ; ITIL, référentiel de gestion des services informatiques | maintenance corrective et évolutive ; facturation au temps passé, au forfait ou par unités d'œuvre ; niveaux de service (SLA) mesurables et pénalités ; mise à disposition du code source et de la documentation ; réversibilité ; comités de suivi ; une négociation se prépare par des objectifs hiérarchisés, des marges et des contreparties |
| Risques d'un projet | notion de cours | identifier, évaluer (probabilité et impact sur l'échelle donnée), traiter (éviter, réduire, transférer, accepter) et suivre chaque risque, avec un responsable ; risques de maintenance, d'évolutivité et de sécurité |
| Appropriation d'un dispositif de connaissances | notions de cours ; modèle SECI de Nonaka et Takeuchi (1995) ; ADKAR (Prosci) | la gestion des connaissances ne se réduit pas à un outil documentaire ; savoirs tacites et explicites ; leviers : sens, participation, intégration au travail quotidien, relais de proximité, reconnaissance ; ADKAR : conscience, désir, connaissance, capacité, renforcement |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des chauffeurs et équipiers (identité, positions des camions, images) et des salariés sont protégées ; elles ne sont utilisées que pour des finalités déterminées |

### Travail à faire

À mi-parcours du plan « QUENTREVAL 2030 », le système d'information reste vu comme un coût : un plan de création de valeur qui ne dit pas ce qu'il doit rendre possible, une DSI que les métiers contournent, une chaîne de la commande à la facture faite de ressaisies et de tableurs, un contrat de maintenance qui rend QUENTREVAL dépendante d'une seule personne, un projet embarqué lancé vite et des savoir-faire du terrain qui ne circulent que de bouche à oreille. Mme MALVERTIN et le fonds vous demandent d'aligner, d'organiser et de faire évoluer le système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – Le plan de création de valeur au regard de l'alignement stratégique (3 points)**

Présentez le modèle d'alignement stratégique (SAM) de Henderson et Venkatraman et ses perspectives d'alignement. À partir de l'annexe 1.2, identifiez la perspective d'alignement implicite du plan de création de valeur, relevez deux désalignements entre la stratégie de QUENTREVAL et son système d'information, en les situant entre les domaines du modèle, puis recommandez une perspective d'alignement en la justifiant. Aucune analyse stratégique générale du secteur et aucun calcul de rentabilité ne sont attendus.

**1.2 – Les relations entre la DSI, la présidence, le fonds et les directions métiers (3 points)**

Après avoir présenté les positionnements possibles de la DSI à l'égard de la direction générale et des métiers, analysez, à partir de l'annexe 1.3, trois sources de tension entre la DSI, la présidence, le fonds et les directions métiers. Proposez ensuite trois dispositifs de relation (instance, rôle ou règle d'arbitrage), en précisant pour chacun la tension qu'il traite. La gestion des compétences n'est pas à traiter et aucun droit des sociétés n'est attendu.

**1.3 – La cartographie du système d'information de la demande du client à la facture (2,5 points)**

Établissez, à partir de l'annexe 1.4, la cartographie fonctionnelle (blocs fonctionnels) puis la cartographie applicative (applications et flux principaux) du système d'information de QUENTREVAL, de la demande du client à la facture. Relevez ensuite trois faiblesses que cette cartographie révèle. Le format est libre ; aucune solution du marché et aucun détail technique des échanges ne sont attendus.

**1.4 – La renégociation du contrat de maintenance applicative (1,5 point)**

Préparez, à partir de l'annexe 1.5, la renégociation du contrat avec CORVEZAN Informatique : trois objectifs de QUENTREVAL, classés par priorité, deux contreparties envisageables pour l'ESN et deux mesures qui sécurisent la relation, l'une sur le plan opérationnel, l'autre sur le plan juridique. Aucune analyse juridique au-delà du principe n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Les risques du projet NOMADE (2 points)**

Après avoir rappelé les étapes de la gestion des risques d'un projet, identifiez, à partir de l'annexe 1.6, quatre risques du projet NOMADE, dont au moins un risque de maintenance, un risque d'évolutivité et un risque de sécurité. Évaluez chacun avec l'échelle fournie, puis proposez pour chacun une mesure de traitement et son responsable. Aucun chiffrage du projet n'est attendu et aucune méthode de projet n'est à choisir.

**1.6 – L'appropriation d'un dispositif de partage des savoir-faire du terrain (2 points)**

Après avoir précisé ce qu'est l'appropriation d'un dispositif de gestion des connaissances, expliquez, à partir de l'annexe 1.7, pourquoi l'intranet documentaire n'a pas été adopté par les chauffeurs et les équipiers. Proposez ensuite quatre leviers d'appropriation d'un dispositif de partage des savoir-faire du terrain adaptés à des personnels peu à l'aise avec l'écrit, ainsi qu'un indicateur d'appropriation précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune règle de sécurité des machines n'est à exposer et aucun choix de produit n'est attendu.
