# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 40

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |
| DOSSIER 2 | ÉCHANGER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LE SYSTÈME D'INFORMATION | 12 points | 54 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 20 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de QUENTREVAL et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Le plan de création de valeur et le système d'information (extraits du plan présenté par Ombrevelle Capital en 2025 et commentaires de M. Romain CASTERMONT, avril 2028) |
|  | Annexe 1.3 | « Personne ne nous écoute » (verbatims recueillis par le cabinet et constats, avril 2028) |
|  | Annexe 1.4 | De la commande à la facture (description du système d'information par la DSI, avril 2028) |
|  | Annexe 1.5 | La maintenance du logiciel métier (extraits du contrat avec CORVEZAN Informatique et notes de la DSI, avril 2028) |
|  | Annexe 1.6 | Le projet NOMADE (fiche de lancement, avril 2028) |
|  | Annexe 1.7 | Les savoir-faire du terrain (témoignages recueillis dans les agences et les centres de tri, et constat de Mme Hélène VARDOUSSE, responsable qualité-sécurité-environnement, avril 2028) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Ce que demandent nos grands clients (courriels reçus par la direction commerciale et état des échanges établi par la DSI, avril 2028) |
|  | Annexe 2.2 | Le référentiel des points de collecte et des conteneurs (extrait du logiciel métier et constats de la DSI, avril 2028) |
|  | Annexe 2.3 | Optimiser les tournées (note de M. Thierry BALANDRAC, directeur de l'exploitation, et données 2025-2027, avril 2028) |
|  | Annexe 2.4 | Que deviennent les données des tournées ? (inventaire de la DSI, avril 2028) |
|  | Annexe 2.5 | Le reporting du SI au comité de suivi (extrait présenté par M. Romain CASTERMONT au comité de suivi de mars 2028 et remarques de Mme Clémence ROSTERVAL, associée opérationnelle d'Ombrevelle Capital) |
|  | Annexe 2.6 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Pesées et factures : des doutes (note de Mme Laure ESTARDIN, directrice financière, et constats du service de facturation, avril 2028) |
|  | Annexe 3.2 | Tracer les matières recyclées (proposition de VIRMALDE, papetier client de QUENTREVAL, et de deux autres recycleurs, mars 2028) |
|  | Annexe 3.3 | L'IA dans les camions et au centre de tri (note de M. Hugo DESCARVIL, responsable de l'innovation, et position de Mme Sophie LARQUEMIN, déléguée à la protection des données, avril 2028) |
|  | Annexe 3.4 | L'arrêt de la chaîne de tri (récit de M. Didier GASPELLE, responsable des centres de tri, et constats du cabinet, avril 2028) |
|  | Annexe 3.5 | Le numérique dans le reporting ESG (questions de Mme Clémence ROSTERVAL et constats de la DSI, avril 2028) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)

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

---

## DOSSIER 2 – ÉCHANGER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LE SYSTÈME D'INFORMATION (12 points)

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

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – Pesées et factures : des doutes (note de Mme Laure ESTARDIN, directrice financière, et constats du service de facturation, avril 2028)

**A. La chaîne pesée – facturation, telle que la décrit le service de facturation**

| Étape | Qui | Outil |
|---|---|---|
| Fixation du prix à la tonne de chaque matière dans le contrat | commercial, puis assistante d'agence qui saisit le contrat | outil de gestion de la relation client, puis logiciel métier |
| Pesée du camion à l'entrée du centre de tri (et à la sortie, pour la tare) | agent d'accueil du centre | pont-bascule connecté, qui envoie la pesée (camion, date, heure, poids) au logiciel métier |
| Pesée en cas de panne du pont-bascule | agent d'accueil, puis assistante d'agence | bon papier, puis saisie dans le logiciel métier |
| Correction d'une pesée jugée erronée | toute personne des agences et des centres qui a accès au logiciel métier | logiciel métier |
| Répartition du poids d'un camion entre les clients collectés pendant la tournée, au prorata de la contenance des conteneurs vidés | quatre personnes du service de facturation, environ dix jours par mois | tableur alimenté par des exports du logiciel métier (pesées et passages) |
| Calcul et envoi des factures mensuelles | service de facturation | logiciel métier |
| Avoir en cas de réclamation | assistante d'agence, validation par le responsable d'agence | logiciel métier |

**B. Les constats du service de facturation**

| Donnée | 2025 | 2026 | 2027 |
|---|---|---|---|
| Réclamations de clients sur les poids facturés | 300 | 500 | 900 |
| Avoirs émis à la suite de ces réclamations | 0,8 M€ | 1,4 M€ | 2,4 M€, soit environ 1 % du chiffre d'affaires |

- Environ 5 000 clients sont facturés au poids ; les autres le sont au passage. Les ponts-bascules ont enregistré environ 150 000 pesées en 2027.
- En 2027, les ponts-bascules ont été hors service 45 jours au total, cumulés sur les six centres : environ 4 500 pesées ont été notées sur un bon papier, puis saisies dans le logiciel métier ; les bons ne sont pas conservés.
- Environ 6 000 pesées ont été corrigées en 2027 ; le logiciel métier ne garde que la dernière valeur, sans l'auteur ni le motif de la correction.
- Les responsables et les assistantes d'agence peuvent modifier le prix à la tonne d'un contrat dans le logiciel métier, sans validation : environ 1 200 modifications en 2027, que personne ne revoit.
- Le tableur de répartition change chaque mois : les formules sont recopiées d'un mois sur l'autre et ne sont documentées nulle part ; les camions dont un passage manque dans les exports sont répartis « à l'estime ».
- Aucun rapprochement n'est fait entre les avoirs, les pesées corrigées et les prix modifiés.

**C. La note de Mme ESTARDIN à Mme MALVERTIN**

« Les réclamations et les avoirs ont triplé en deux ans. Je ne sais pas dire si nos clients contestent des erreurs réelles, si certains poids ou certains prix sont arrangés, ou si notre répartition est simplement fausse. Je demande que votre cabinet audite le système d'information de la chaîne pesée – facturation, du pont-bascule à l'avoir. Les travaux pourront commencer le lundi 5 juin 2028 ; les centres tournent au ralenti en août. Je souhaite que les conclusions soient présentées au comité de suivi du jeudi 28 septembre 2028. »

Aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus.

### ANNEXE 3.2 – Tracer les matières recyclées (proposition de VIRMALDE, papetier client de QUENTREVAL, et de deux autres recycleurs, mars 2028)

**A. Le besoin**

VIRMALDE fabrique du carton d'emballage à partir de fibres recyclées ; elle achète chaque année à QUENTREVAL environ 40 000 tonnes de balles de carton et de papier, soit environ 2 000 lots. Ses propres clients, des marques de produits de grande consommation, lui demandent de prouver l'origine et la part de matière recyclée de ses emballages. En 2027, VIRMALDE a contesté 120 lots de QUENTREVAL dont le taux d'impuretés lui paraissait supérieur à celui annoncé.

**B. Le registre proposé**

- Un registre distribué à permission, partagé par VIRMALDE, QUENTREVAL et deux autres recycleurs de l'est de la France qui la fournissent ; seuls ces quatre participants, identifiés, peuvent lire et écrire.
- Chaque lot y est inscrit par le centre de tri qui l'a préparé : identifiant du lot, centre, date, matière, tonnage (repris de la pesée du logiciel métier), qualité (taux d'impuretés estimé par un contrôle visuel du chef de quai) et origine (type de producteurs : commerces, industries, bureaux…). VIRMALDE souhaite y ajouter le nom des clients producteurs de chaque lot.
- Chaque participant tient un nœud, qui conserve une copie complète du registre. Les inscriptions d'une heure sont regroupées dans un bloc qui contient l'empreinte du bloc précédent ; un bloc n'est ajouté au registre que si au moins trois des quatre nœuds l'ont validé. Aucun calcul intensif n'est nécessaire.
- Une inscription erronée ne peut pas être effacée : elle ne peut être corrigée que par une nouvelle inscription.
- Selon VIRMALDE, le registre offrirait « une traçabilité infalsifiable, de la benne du client à la bobine de carton ».

Aucun développement, aucun contrat intelligent, aucun jeton et aucun cryptoactif ne sont attendus ; aucun chiffrage du projet n'est attendu.

### ANNEXE 3.3 – L'IA dans les camions et au centre de tri (note de M. Hugo DESCARVIL, responsable de l'innovation, et position de Mme Sophie LARQUEMIN, déléguée à la protection des données, avril 2028)

**A. La note de M. DESCARVIL**

Depuis janvier 2028, dix camions sont équipés à titre de test de deux caméras reliées à un outil d'apprentissage automatique fourni par un éditeur spécialisé : l'une filme le contenu de chaque conteneur au moment où il est vidé, l'autre filme la route et le chauffeur. Un second outil, de maintenance prédictive, est testé sur la chaîne de tri automatisée.

| Usage | Situation en 2027 | Résultats du test |
|---|---|---|
| Erreurs de tri des clients (plastique dans la benne à carton, déchets en mélange dans la benne à bois…) | environ 8 % des balles de carton et de plastique déclassées pour impuretés, donc vendues moins cher | janvier à mars 2028 : environ 30 000 conteneurs vidés, 1 500 signalés mal triés ; sur 500 alertes vérifiées par les chefs d'équipe, 400 étaient justes et 100 fausses (sacs opaques, pluie, levées de nuit) ; on ignore combien de conteneurs mal triés n'ont pas été signalés ; les 40 clients qui ont reçu une photographie de leur conteneur mal trié ont fait deux fois moins d'erreurs le mois suivant |
| Conduite à risque (freinage brusque, téléphone en main, distance trop courte) | environ 70 accidents matériels de camions, dont la moitié en manœuvre ; 2 accidents des dix camions testés au premier trimestre 2027 | 240 alertes transmises aux chefs d'équipe, dont environ un tiers jugées injustifiées (freinage pour éviter un piéton, ralentisseurs) ; aucun accident des dix camions au premier trimestre 2028 |
| Pannes des camions et de la chaîne de tri | environ 900 pannes imprévues de camions, chacune immobilisant un camion une journée en moyenne ; 40 arrêts imprévus de la chaîne de tri, environ 300 heures au total | février à avril 2028, sur la chaîne de tri : 6 des 9 arrêts imprévus annoncés deux à cinq jours à l'avance ; 20 alertes sans suite ; pour les camions, l'outil devrait apprendre sur l'historique des pannes, noté sur papier dans la moitié des agences |

M. DESCARVIL propose d'équiper les 380 camions d'ici fin 2028 et d'étendre la maintenance prédictive aux camions. L'éditeur propose en option d'« analyser le visage du chauffeur pour repérer son stress ou sa colère et prévenir les conflits avec les clients ». « L'IA voit tout, elle ne se trompe pas et ne se fatigue jamais », conclut la note.

**B. La position de Mme LARQUEMIN**

- Les images montrent aussi des passants, des plaques d'immatriculation et l'intérieur de cours d'entreprises ; la caméra tournée vers la cabine filme le chauffeur pendant toute sa tournée.
- Les images sont stockées chez l'éditeur pendant douze mois, durée réglée par défaut ; huit personnes des agences peuvent consulter toutes les images, sans trace de leurs consultations ; aucun document ne fixe ce que l'éditeur peut faire des images.
- Les chauffeurs des dix camions ont été prévenus oralement la veille du test ; 150 chauffeurs ont signé une pétition : « Nous ne voulons pas être filmés toute la journée. »
- Le personnel des agences n'a reçu aucune formation à l'outil ; certains chefs d'équipe transmettent les alertes aux clients sans les vérifier.
- Les caméras ne traitent aucune donnée de santé.

Aucun développement d'apprentissage automatique, aucune analyse juridique et aucun droit du travail ne sont attendus.

### ANNEXE 3.4 – L'arrêt de la chaîne de tri (récit de M. Didier GASPELLE, responsable des centres de tri, et constats du cabinet, avril 2028)

**A. Le récit de M. GASPELLE**

« Le principal centre trie environ 500 tonnes par jour ouvré, soit environ un cinquième des tonnages collectés par QUENTREVAL. Dans la nuit du lundi 7 au mardi 8 février 2028, le fabricant de la chaîne a installé à distance une mise à jour du système de pilotage, sans nous prévenir : il dispose depuis 2019 d'un accès permanent, par un compte partagé entre ses techniciens. Le mardi à 6 h, le système ne démarrait plus. Pendant deux jours, environ 1 000 tonnes se sont accumulées ; 60 camions ont été détournés vers deux autres centres, à 40 kilomètres de plus ; deux industriels n'ont pas reçu leurs balles et nous ont appliqué des pénalités. Un technicien du fabricant est venu sur place le mercredi ; la chaîne a redémarré le jeudi 10 février, avec une configuration de 2025, la seule dont le fabricant disposait encore. Coût estimé : environ 250 k€. Cinq personnes ont appelé le fabricant, chacune de son côté ; la présidente a appris l'arrêt par un client. En mars, les ponts-bascules d'un autre centre ont été hors service trois jours après une coupure de courant : nous avons pesé sur des bons papier, comme nous avons pu. »

**B. Les constats du cabinet**

- QUENTREVAL n'a aucune politique de sécurité du système d'information écrite ; quelques règles figurent dans des notes de la DSI, que les centres de tri ne connaissent pas.
- M. Mathieu CORLIGNAC, ingénieur réseau de la DSI, est désigné responsable de la sécurité du SI depuis 2026 ; il y consacre environ 20 % de son temps et dépend du responsable des infrastructures de la DSI.
- Le système de pilotage de la chaîne de tri et les ponts-bascules sont gérés par les centres de tri et par leurs fabricants, en dehors de la DSI, qui n'en tient pas la liste.
- Cinq prestataires disposent d'un accès permanent à distance à des systèmes de QUENTREVAL ; aucun accès n'est nominatif, aucun n'est soumis à autorisation ni tracé.
- Aucune liste des systèmes critiques, aucune cellule de crise et aucun exercice n'existent ; les procédures de secours (tournées sur papier, pesées sur bons) ne sont écrites nulle part.

**C. L'arrêt supportable des systèmes, selon les directions métiers**

| Système | Ce qui s'arrête | Arrêt supportable sans dommage grave |
|---|---|---|
| Système de pilotage de la chaîne de tri automatisée | le tri automatisé du principal centre ; au-delà, le stockage du centre sature | une journée |
| Ponts-bascules connectés | la pesée, donc la facturation au poids et le suivi des tonnages | quelques heures, si les pesées sur bons sont organisées |
| Logiciel d'optimisation des tournées (SaaS) et application embarquée | le départ des tournées, vers 5 h | deux heures |
| Logiciel métier | les ordres de collecte, les pesées enregistrées, la facturation | une journée |
| PGI | la comptabilité et les achats | une semaine |
| Portail des clients | la consultation des passages et des factures | trois jours |
| Outil de gestion de la relation client | le suivi commercial | une semaine |

**D. La demande de Mme Clémence ROSTERVAL, associée opérationnelle d'Ombrevelle Capital**

« Au prochain comité de suivi, je veux savoir quels systèmes peuvent arrêter QUENTREVAL, qui en répond et comment nous réagirions. »

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus ; NIS 2 n'est pas à mobiliser et aucun assujettissement n'est à déterminer.

### ANNEXE 3.5 – Le numérique dans le reporting ESG (questions de Mme Clémence ROSTERVAL et constats de la DSI, avril 2028)

**A. Les questions du fonds**

« Notre reporting ESG de 2028 comportera une rubrique sur le numérique de chaque participation. Quelle est la politique de QUENTREVAL ? Qui en répond ? Je veux une stratégie de numérique responsable, avec quelques engagements chiffrés, suivis chaque année. Nos propres investisseurs nous interrogent aussi sur l'éthique de l'IA et sur l'inclusion. »

**B. Les constats de la DSI**

| Domaine | Constat |
|---|---|
| Équipements | environ 900 équipements (500 ordinateurs et 400 téléphones professionnels), loués et renouvelés tous les deux ans, quel que soit leur état, soit environ 450 par an ; le loueur reprend les anciens, dont personne ne connaît le devenir |
| Données | environ 60 To stockés par QUENTREVAL et ses fournisseurs fin 2025, 120 To fin 2027 ; les positions des camions et les photographies des conteneurs sont conservées sans limite ; selon l'éditeur des caméras, leur généralisation aux 380 camions multiplierait le volume stocké par environ quatre |
| Hébergement | le logiciel métier et le PGI sont hébergés dans le centre de données d'un hébergeur régional, dont le contrat arrive à échéance fin 2029 ; l'hébergeur ne communique ni sa consommation d'énergie ni l'origine de son électricité ; aucun des six services en mode SaaS ne fournit d'information environnementale, et personne n'en a demandé |
| Inclusion | depuis 2027, les plannings, les demandes de congés et les inscriptions aux formations passent par un portail des salariés, avec un identifiant et un mot de passe ; environ 250 chauffeurs et équipiers ne s'y sont jamais connectés (pas d'adresse électronique professionnelle, identifiant oublié, peu d'aisance avec l'écrit) et passent par leur chef d'équipe |
| Services numériques | le portail des clients et le portail des salariés n'ont jamais été évalués, ni pour leur accessibilité ni pour leur écoconception ; le portail des clients s'affiche mal sur les téléphones anciens |
| Éthique | le test des caméras embarquées est contesté par une partie des chauffeurs (annexe 3.3) ; aucune règle n'encadre l'usage de l'IA |
| Gouvernance | personne n'est chargé du numérique responsable ; Mme Hélène VARDOUSSE, responsable qualité-sécurité-environnement, prépare le reporting ESG sans aucune donnée sur le numérique ; aucun critère environnemental ou social n'intervient dans les choix du SI |

Aucun calcul d'émissions, aucun chiffre d'étude nationale et aucun assujettissement à déterminer ne sont attendus.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des chauffeurs et équipiers (identité, positions des camions, images des caméras embarquées), des personnes filmées et des salariés sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement ; le délégué à la protection des données conseille l'organisme et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, certaines pratiques sont interdites (notation sociale, manipulation, reconnaissance des émotions sur le lieu de travail…) et les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) ; les obligations relatives aux systèmes à haut risque (recrutement, évaluation des salariés, évaluation de la solvabilité des personnes…) s'appliqueront à compter du 2 décembre 2027 ; aucun classement d'un système n'est attendu et aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, politique de sécurité, rôles et responsabilités, appréciation et traitement des risques, mesure de l'efficacité, amélioration continue ; ses mesures couvrent notamment l'inventaire des actifs, le contrôle des accès, la journalisation, la cryptographie, la gestion des changements et les relations avec les fournisseurs |
| Continuité d'activité | ISO 22301:2019, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la continuité d'activité : analyse des effets d'une interruption sur les activités, stratégies et plans de continuité, exercices, amélioration |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Écoconception des services numériques | référentiel général d'écoconception de services numériques (RGESN), version 2024, publié par l'Arcep et l'Arcom en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, interface, contenus, hébergement, algorithmes et IA…) ; par exemple, un service doit rester utilisable sur des équipements anciens ; une déclaration d'écoconception rend compte de la démarche |

### Travail à faire

Les réclamations sur les poids facturés ont triplé, un papetier propose de tracer les matières recyclées dans un registre distribué, l'IA testée dans les camions et au centre de tri promet beaucoup mais inquiète, un arrêt de la chaîne de tri a montré que personne ne savait quels systèmes sont critiques ni comment réagir, et le fonds attend une stratégie de numérique responsable. Mme MALVERTIN et le fonds vous demandent d'auditer, de sécuriser et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La méthodologie de l'audit de la chaîne pesée – facturation (2,5 points)**

Après avoir précisé ce qu'est un audit du système d'information, proposez, à partir de l'annexe 3.1, la méthodologie de l'audit demandé par Mme ESTARDIN : périmètre et objectifs de la mission ; cartographie du processus, du prix du contrat et de la pesée jusqu'à l'avoir ; évaluation des risques à chaque étape ; trois contrôles clés à tester, en indiquant comment chacun sera testé ; étapes, livrables et calendrier de la mission jusqu'au comité de suivi du 28 septembre 2028.

Aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus.

**3.2 – Le registre distribué des matières recyclées (1 point)**

Expliquez au comité de direction, à partir des annexes 3.2 et 3.6, le fonctionnement du registre distribué à permission proposé par VIRMALDE (blocs, empreintes, nœuds, consensus), en le distinguant d'une base de données partagée, puis nuancez la promesse d'une traçabilité « infalsifiable ».

Aucun développement, aucun contrat intelligent et aucun cryptoactif ne sont attendus.

**3.3 – L'IA pour détecter et prévenir les risques, et son encadrement (3,5 points)**

a) Appréciez, à partir de l'annexe 3.3, les apports de l'intelligence artificielle pour détecter et prévenir trois risques de QUENTREVAL — les erreurs de tri des clients, la conduite à risque, les pannes des camions et de la chaîne de tri —, en vous appuyant sur les résultats des tests, puis présentez trois limites de ces outils. (2 points)

b) Présentez, à partir des annexes 3.3 et 3.6, les exigences de principe du RGPD, de l'AI Act et d'ISO/IEC 27001:2022 qui encadrent le projet de caméras embarquées, puis proposez deux mesures qui en découlent, à prendre avant toute généralisation. (1,5 point)

Aucun développement d'apprentissage automatique, aucune analyse juridique et aucun droit du travail ne sont attendus.

**3.4 – Une politique de sécurité qui intègre les systèmes critiques (3,5 points)**

a) Après avoir défini une politique de sécurité du système d'information, identifiez, à partir de l'annexe 3.4, les systèmes critiques de QUENTREVAL en justifiant votre choix, puis proposez les objectifs, le périmètre et les principes d'une politique de sécurité du SI qui les intègre, y compris les systèmes des centres de tri et les accès des prestataires. (2 points)

b) Proposez le dispositif de pilotage de cette politique et de résilience organisationnelle : instances et rôles, cellule de crise et exercices, ainsi que deux indicateurs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe. (1,5 point)

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus ; NIS 2 n'est pas à mobiliser.

**3.5 – Une gouvernance du SI orientée RSE et une stratégie de numérique responsable (3,5 points)**

a) Après avoir précisé ce qu'est une gouvernance du système d'information orientée RSE, proposez-en l'organisation pour QUENTREVAL, à partir de l'annexe 3.5, avec une mesure pour l'inclusion, une pour l'éthique et une pour la sobriété, chacune appliquée au cas. (1,5 point)

b) Proposez, à partir des annexes 3.5 et 3.6, une stratégie de transition numérique responsable en quatre engagements, dont un sur l'hébergement et un sur les données et l'IA, chacun assorti d'un indicateur défini par sa formule, sa source, sa fréquence, sa cible et son axe. (2 points)

Aucun calcul d'émissions, aucun chiffre d'étude nationale et aucun assujettissement à déterminer ne sont attendus.
