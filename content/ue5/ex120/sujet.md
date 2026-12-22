# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 120

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)**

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
