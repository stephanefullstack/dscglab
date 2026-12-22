# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 117

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 39, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. ROVANDIS est un groupe de location de matériel aux professionnels du bâtiment, des travaux publics, de l'industrie et de l'événementiel, fondé en 1978 et dont le siège est à Orvaucelle, une ville du nord de la France. La société mère est une société anonyme dont les actions sont cotées sur un marché réglementé depuis 2012 ; la famille fondatrice détient 38 % du capital. Le groupe a racheté en 2025 un loueur spécialisé dans les nacelles et les groupes électrogènes, puis en 2026 un loueur de bâtiments modulaires, qui sont devenus deux filiales. Il loue un parc de 150 000 matériels à 70 000 clients actifs depuis 290 agences en France. En 2027, il a réalisé un chiffre d'affaires consolidé de 760 M€ et employé en moyenne 4 100 collaborateurs. Dans le champ de la directive européenne sur la publication d'informations en matière de durabilité, il publie un état de durabilité conforme aux ESRS depuis l'exercice 2024. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « ROVANDIS 2031 », adopté par le conseil d'administration en décembre 2027, fixe quatre objectifs. Le premier est d'intégrer les deux filiales et d'offrir à chaque client un service unique, quel que soit le réseau. Le deuxième est d'augmenter le taux d'utilisation du parc et de développer la location connectée. Le troisième est de réduire l'empreinte environnementale du parc et de fiabiliser les données de durabilité. Le quatrième est de sécuriser les données et les systèmes. Le système d'information comprend trois logiciels de gestion de la location (un par réseau : réservations, contrats, facturation), un progiciel de gestion intégré pour la comptabilité et les achats, un outil de gestion de la relation client, une plateforme télématique en mode SaaS qui reçoit les données des boîtiers installés sur 55 % des matériels, un logiciel de gestion des ateliers de maintenance, un portail et une application pour les clients, un entrepôt de données et des tableurs pour le reporting de durabilité. La direction des systèmes d'information du groupe compte 65 personnes au siège ; 18 informaticiens restent rattachés aux deux filiales ; les dépenses du système d'information se sont élevées à environ 24 M€ en 2027.

Vous êtes consultant(e) senior dans un cabinet de conseil en management des systèmes d'information. Le président-directeur général de ROVANDIS est M. Frédéric LANCERVAL ; la directrice générale déléguée, Mme Sophie TARDAVEL, a confié à votre cabinet une mission d'appui au directeur des systèmes d'information du groupe, M. Yannick GALVERDIN. Elle vous demande trois travaux : orienter, organiser et faire évoluer le système d'information (dossier 1) ; modéliser, analyser et gouverner les données et revoir le pilotage (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe ROVANDIS et chiffres clés

ROVANDIS est un groupe de location de matériel aux professionnels du bâtiment, des travaux publics, de l'industrie et de l'événementiel, fondé en 1978 ; son siège est à Orvaucelle, une ville du nord de la France. La société mère est une société anonyme dont les actions sont cotées sur un marché réglementé depuis 2012 ; la famille fondatrice détient 38 % du capital. Le groupe est dirigé par M. Frédéric LANCERVAL, président-directeur général, et par Mme Sophie TARDAVEL, directrice générale déléguée, entourés d'un comité exécutif. M. Yannick GALVERDIN est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les trois réseaux du groupe**

| Réseau | Activité | Entrée dans le groupe |
|---|---|---|
| ROVANDIS (réseau historique) | matériel généraliste : engins de terrassement, chariots, outillage | dès la fondation, en 1978 |
| SELMORAC Élévation | nacelles et groupes électrogènes | filiale rachetée en 2025 |
| MORLEVANT Modulaire | bâtiments modulaires | filiale rachetée en 2026 |

Les trois réseaux livrent les matériels sur les chantiers et les entretiennent dans des ateliers de maintenance.

**ROVANDIS en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Parc loué | 150 000 matériels, dont 55 % équipés d'un boîtier télématique |
| Clients actifs | 70 000 |
| Agences | 290, en France |
| Chiffre d'affaires consolidé | 760 M€ |
| Collaborateurs (effectif moyen) | 4 100 |
| Direction des systèmes d'information (DSI) du groupe | 65 personnes, au siège |
| Informaticiens rattachés aux deux filiales | 18 |
| Dépenses du système d'information | environ 24 M€ |

**Le système d'information en quelques lignes**

- trois logiciels de gestion de la location, un par réseau (réservations, contrats, facturation) ;
- un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ;
- un outil de gestion de la relation client ;
- une plateforme télématique en mode SaaS, fournie par TRAMELYS, qui reçoit les données des boîtiers installés sur les matériels (heures de fonctionnement, position, consommation, alertes) ;
- un logiciel de gestion des ateliers de maintenance ;
- un portail et une application pour les clients ;
- un entrepôt de données et des tableurs pour le reporting de durabilité.

**Le plan « ROVANDIS 2031 » (décembre 2027)**

1. Intégrer les deux filiales et offrir à chaque client un service unique, quel que soit le réseau.
2. Augmenter le taux d'utilisation du parc et développer la location connectée.
3. Réduire l'empreinte environnementale du parc et fiabiliser les données de durabilité.
4. Sécuriser les données et les systèmes.

**La durabilité**

Dans le champ de la directive européenne sur la publication d'informations en matière de durabilité, le groupe publie un état de durabilité conforme aux ESRS depuis l'exercice 2024.

### ANNEXE 3.1 – Le retour des matériels et la refacturation des dommages (constats de Mme Solène BRAVERNE, auditrice interne du groupe, février 2028)

**A. Le processus**

| Étape | Qui | Outil |
|---|---|---|
| État du matériel au départ | agent de comptoir, ou chauffeur-livreur sur le chantier | bon papier dans le réseau historique ; tablette du comptoir dans les deux filiales |
| Restitution et état de retour | agent de comptoir, ou chauffeur qui reprend le matériel sur le chantier | bon papier ou tablette, comme au départ ; photographies prises avec la tablette ou un téléphone |
| Contrôle à l'atelier et constat des dommages | technicien d'atelier | logiciel de gestion des ateliers |
| Refacturation du dommage au client | agence, puis service de facturation | logiciel de gestion de la location du réseau |
| Réduction ou annulation éventuelle de la refacturation | agence | logiciel de gestion de la location du réseau |

**B. Les constats de l'auditrice interne (année 2027)**

- **Un point fort** : chaque dommage constaté à l'atelier est enregistré dans le logiciel de gestion des ateliers, avec sa description, une photographie et le coût de la réparation, soit environ 40 000 dommages en 2027. Environ 14 M€ de dommages ont été refacturés aux clients.
- **Constat 1 – Des états de retour sur papier** : dans les 220 agences du réseau historique, l'état du matériel au départ et au retour est noté sur un bon papier, puis ressaisi par le service de facturation ; environ un bon sur dix est incomplet ou illisible. Environ 40 % des retours ont lieu sur un chantier ou en dehors des heures d'ouverture, en l'absence du client.
- **Constat 2 – Des photographies sans date fiable** : les agents photographient les matériels avec les tablettes partagées du comptoir ou avec leur téléphone personnel ; les photographies sont rangées dans un dossier partagé de l'agence, sans date ni heure fiables et sans lien avec le contrat.
- **Constat 3 – Des dommages jamais refacturés** : environ 30 % des dommages constatés à l'atelier, soit environ 12 000, n'ont donné lieu à aucune refacturation. Le chef d'atelier signale chaque dommage à l'agence par courriel ; le logiciel des ateliers et les trois logiciels de gestion de la location ne sont pas reliés. Sur la base du montant moyen d'une refacturation, environ 500 €, l'atelier estime à environ 6 M€ les réparations restées à la charge du groupe.
- **Constat 4 – Des refacturations contestées faute de preuve** : environ une refacturation sur cinq est contestée par le client ; environ deux contestations sur trois aboutissent à une annulation, faute de pouvoir prouver l'état du matériel au départ.
- **Constat 5 – Des réductions sans validation ni trace** : les responsables d'agence et les agents de comptoir peuvent réduire ou annuler une refacturation dans le logiciel de gestion de la location, sans plafond, sans validation par une autre personne et sans motif enregistré ; en 2027, environ 3 M€ de refacturations ont été réduits ou annulés ainsi. Dans une agence, un même client a obtenu l'annulation de toutes ses refacturations de l'année.
- **Constat 6 – Un délai moyen de deux mois** : la refacturation d'un dommage part en moyenne deux mois après la restitution du matériel, alors que la facture de location part une dizaine de jours après. « Deux mois après, le chantier est terminé et le client ne se souvient plus de rien », dit un responsable d'agence.

Aucune démarche d'audit n'est à décrire ; aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus ; aucun droit de la location n'est à analyser.

### ANNEXE 3.2 – Un registre des matériels volés ? (proposition du consortium CROZALIS et solution de l'association MATRÉVIA, janvier 2028)

**A. Le constat commun**

- Selon le consortium CROZALIS, environ 2 000 matériels de location sont volés chaque année en France (engins, nacelles, groupes électrogènes, outillage) ; environ un sur dix est retrouvé. Les matériels volés sont souvent revendus d'occasion, parfois après effacement de leur numéro de série.
- ROVANDIS a déclaré environ 250 vols de matériels en 2027, pour une valeur d'environ 5 M€. Ses trois logiciels de gestion de la location n'enregistrent pas le numéro de série de la même façon : champ libre dans l'un, numéro interne au réseau dans un autre.

**B. La proposition de CROZALIS : un registre distribué**

- **Le principe** : un registre distribué partagé entre loueurs, constructeurs et assureurs. Le constructeur inscrit le numéro de série de chaque matériel neuf ; le loueur inscrit le vol, puis la restitution éventuelle ; l'assureur inscrit l'indemnisation. Un acheteur de matériel d'occasion pourrait vérifier, par le numéro de série, qu'un matériel n'est pas déclaré volé.
- **Le fonctionnement** : chaque membre exploite un nœud ; chaque inscription est horodatée, chaînée aux précédentes et ne peut plus être modifiée ensuite ; elle est validée par les nœuds des membres, tous identifiés, sans calcul intensif. Un constructeur propose plutôt une chaîne de blocs publique validée par preuve de travail, « pour une transparence totale ».
- **Les participants** : CROZALIS a été créé en 2027 par quatre loueurs, dont deux concurrents directs de ROVANDIS ; il annonce douze loueurs, trois constructeurs et deux assureurs intéressés ; à ce jour, quatre loueurs et un constructeur sont engagés, aucun assureur.
- **Les coûts pour ROVANDIS** : 100 k€ d'adhésion, puis 40 k€ par an, exploitation du nœud comprise ; la DSI estime à environ 150 k€ le raccordement des trois logiciels de gestion de la location au registre.
- **La déclaration de vol** comporterait le numéro de série, la date et le lieu du vol, le nom du client locataire et celui de son chef de chantier.

**C. La solution de MATRÉVIA : une base centralisée**

- MATRÉVIA, association professionnelle de loueurs de matériel, tient depuis 2020 une base des matériels volés réservée à ses adhérents : environ 150 loueurs adhérents, dont une soixantaine l'alimentent. Elle propose de l'ouvrir aux constructeurs et aux assureurs.
- La base est administrée par l'association, qui peut corriger ou supprimer une inscription ; son conseil d'administration est présidé par le dirigeant d'un concurrent de ROVANDIS. La base a été indisponible deux semaines en 2026. Les deux assureurs contactés refusent de confier leurs données à une base tenue par des loueurs.
- **Les coûts pour ROVANDIS** : 10 k€ de cotisation par an ; la DSI estime à environ 50 k€ le raccordement des trois logiciels de gestion de la location à la base, par une interface unique.

Aucun développement de chaîne de blocs et aucune règle fiscale ne sont attendus.

### ANNEXE 3.3 – Location connectée et tarification dynamique (note de Mme Agnès PELTRAND, responsable de la sécurité du système d'information, et échelle de cotation des risques du groupe, février 2028)

**A. La coupure à distance du démarrage**

- Environ 82 500 matériels sont équipés d'un boîtier qui transmet à la plateforme de TRAMELYS, toutes les dix minutes, leurs heures de fonctionnement, leur position, leur consommation et leurs alertes. En 2027, la plateforme a connu trois interruptions de plus d'une journée.
- Les boîtiers permettent d'empêcher à distance le prochain démarrage d'un matériel ; un moteur en marche n'est pas arrêté. La direction financière veut utiliser cette fonction contre les clients en retard de paiement de plus de 60 jours, environ 1 200 aujourd'hui : la coupure serait déclenchée depuis la plateforme par le service de recouvrement, sans autre validation. Or, en 2027, environ un retard de paiement sur dix tenait à une erreur de facturation ou à une contestation en cours.
- En 2026, un loueur d'un autre pays européen a vu plusieurs centaines de ses matériels immobilisés pendant deux jours après une commande envoyée par erreur à tous les boîtiers d'une région.

**B. L'outil de tarification dynamique**

- Une jeune pousse propose un outil d'apprentissage automatique qui fixerait chaque jour le prix de location selon la demande, le client et le chantier. Il a été entraîné sur cinq ans d'historique : contrats, prix, réductions accordées par les agences (souvent sans motif enregistré), clients et adresses des chantiers. Ces données, dont les noms et les coordonnées des contacts des clients, ont été copiées chez la jeune pousse, qui se réserve le droit de les utiliser pour améliorer l'outil qu'elle vend à d'autres loueurs.
- **L'essai de janvier 2028 dans douze agences du réseau historique** : le chiffre d'affaires de location des agences a augmenté d'environ 5 % ; pour une même nacelle et une même durée, les artisans travaillant seuls ont payé en moyenne 20 % de plus que les grands comptes ; pendant la tempête du mardi 18 janvier 2028, le prix journalier des groupes électrogènes a triplé dans les agences touchées, ce qui a suscité un écho dans la presse régionale.
- Les agents de comptoir ne savent pas expliquer un prix au client ; aucun n'a été formé à l'outil ; les clients ne sont pas informés que le prix est fixé par un outil d'intelligence artificielle.

**C. L'outil d'IA de détection des vols**

- TRAMELYS propose un module d'apprentissage automatique qui repère les comportements inhabituels à partir des positions et des heures de fonctionnement : déplacement de nuit, sortie de la zone du chantier, boîtier devenu muet.
- **L'essai d'octobre à décembre 2027 sur 5 000 matériels équipés** : sur 12 vols, 8 ont été signalés moins de deux heures après le vol, et 2 de ces matériels ont été retrouvés ; les 4 autres vols n'ont pas été détectés, le boîtier ayant été arraché dans les premières minutes. Le module a émis environ 600 alertes, dont plus de neuf sur dix étaient fausses (travaux de nuit, matériel déplacé par le client d'un chantier à un autre) ; rapporté aux 82 500 matériels équipés, cela représenterait plus de 100 alertes par jour.
- Chaque alerte affiche la trace minute par minute du matériel et, pour les nacelles, le nom du conducteur, qui s'identifie par un badge nominatif. Personne n'est désigné pour traiter les alertes de nuit. Les 45 % de matériels sans boîtier ne sont pas couverts.

**D. L'échelle de cotation des risques du groupe**

| Niveau | Vraisemblance | Gravité |
|---|---|---|
| 1 | peu vraisemblable : jamais observé dans la profession | mineure : gêne interne, sans effet pour les clients |
| 2 | vraisemblable : déjà observé chez d'autres loueurs | significative : quelques clients touchés, perte inférieure à 100 k€ |
| 3 | très vraisemblable : déjà arrivé chez ROVANDIS ou constaté lors d'un essai | grave : nombreux clients touchés, perte de 100 k€ à 1 M€, atteinte aux données personnelles ou mise en cause dans la presse |
| 4 | quasi certain : se produira dès la mise en service ou plusieurs fois par an | critique : atteinte possible à la sécurité des personnes, perte supérieure à 1 M€, activité de nombreux clients arrêtée plusieurs jours ou mise en cause par une autorité |

Niveau de risque = vraisemblance × gravité : de 1 à 3, faible ; de 4 à 6, moyen ; 8 ou 9, élevé ; 12 ou 16, critique.

Aucun développement d'apprentissage automatique et aucune analyse juridique ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – Les accès au système d'information (description de l'architecture actuelle par la DSI et incidents de 2027, février 2028)

**A. L'architecture actuelle**

| Composant | Situation |
|---|---|
| Portail et application des clients | environ 25 000 comptes ; identifiant (adresse électronique) et mot de passe d'au moins six caractères, jamais renouvelé ; un même compte est souvent partagé par plusieurs salariés du client (chefs de chantier, comptable) ; le compte permet de réserver un matériel, d'en demander la livraison à une adresse de chantier saisie librement, et de consulter les contrats et les factures |
| Tablettes des comptoirs | environ 600 tablettes dans les 290 agences ; un compte unique par agence, dont la session reste ouverte toute la journée ; accès au logiciel de gestion de la location (contrats, coordonnées des clients), à la messagerie et aux photographies des matériels ; aucune gestion centralisée : ni verrouillage ni effacement à distance |
| Boîtiers télématiques | environ 82 500 boîtiers reliés à la plateforme de TRAMELYS par le réseau mobile ; la plateforme accepte toute connexion qui présente un numéro de boîtier connu, et le boîtier ne vérifie pas qu'il s'adresse bien à la plateforme : aucune authentification mutuelle ; les boîtiers installés avant 2022, environ 40 % du total, transmettent leurs données en clair ; la coupure à distance du démarrage passerait par ce canal |
| Réseau | un seul réseau pour le siège et les 290 agences : postes de travail, tablettes, serveurs du siège (logiciel de gestion de la location du réseau historique, PGI), bancs de diagnostic des ateliers ; depuis n'importe quel équipement d'une agence, on peut joindre les serveurs du siège |
| Contrats de location | signés sur papier au comptoir, ou sur le chantier à la livraison, puis numérisés le soir par l'agence ; environ 5 % des contrats numérisés sont manquants ou illisibles ; en 2027, environ 300 clients ont contesté l'identité du signataire d'un contrat |
| Administration des serveurs | seuls les administrateurs de la DSI utilisent une authentification à deux facteurs |

**B. Deux incidents de 2027**

- **Septembre 2027** : le compte d'une entreprise de travaux publics cliente, dont le mot de passe avait été dérobé sur un autre site, a servi à réserver six mini-pelles, livrées sur un faux chantier puis disparues, pour une valeur d'environ 240 k€. La fraude a été découverte dix jours plus tard, quand le client a contesté la facture.
- **Novembre 2027** : un chauffeur-livreur a oublié sur un chantier la tablette de son agence, session ouverte ; elle donnait accès aux contrats et aux coordonnées des quelque 900 clients de l'agence. Elle n'a jamais été retrouvée et n'a pas pu être effacée à distance.

**C. La demande de M. Yannick GALVERDIN**

« La location connectée, le libre-service et la facturation à l'usage, prévus pour le second semestre 2029, multiplieront les accès depuis l'extérieur. Je ne veux plus d'un système qui fait confiance à quiconque se trouve déjà dans le réseau. »

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus.

### ANNEXE 3.5 – Les données de durabilité du parc (observations du vérificateur de l'état de durabilité 2026 et constats de M. Thibault MANSERAC, directeur de la durabilité du groupe, février 2028)

**A. Les observations du vérificateur**

L'état de durabilité 2026, établi selon les ESRS de 2023 et publié en avril 2027 dans le rapport de gestion, a été vérifié par un vérificateur indépendant. Dans sa lettre à la direction générale de mai 2027, le vérificateur a formulé cinq observations.

1. **Les émissions liées au carburant des matériels**, premier poste des émissions de gaz à effet de serre publiées par le groupe, sont mesurées par les boîtiers pour les matériels équipés et estimées à partir des factures de carburant des agences pour les autres ; la méthode d'estimation n'est pas documentée, et certains matériels équipés ravitaillés par une agence ont été comptés deux fois.
2. **La consolidation dans des tableurs** : chaque filiale envoie un tableur, recopié à la main dans un tableur central d'une quarantaine d'onglets ; plusieurs versions circulaient ; une erreur de formule a été corrigée avant la publication.
3. **L'absence de piste d'audit** : pour les deux filiales, on ne peut pas remonter d'un chiffre publié aux factures et aux extractions de la plateforme télématique dont il provient ; les corrections ne sont pas tracées.
4. **Les retards** : les données de MORLEVANT Modulaire sont arrivées trois semaines après la date prévue ; celles de décembre ont été estimées.
5. **La part des matériels électriques**, publiée à 18 %, n'est pas traçable : la motorisation n'est enregistrée que dans un des trois logiciels de gestion de la location ; la part a été recomptée à la main à partir des listes d'achats.

**B. Les constats du directeur de la durabilité**

- L'état de durabilité 2027, le premier établi selon les ESRS révisées, doit être publié fin avril 2028 ; le vérificateur a annoncé qu'il examinerait les suites données à ses observations.
- Trois personnes de la direction de la durabilité consacrent chaque année une dizaine de semaines à la collecte, auprès de neuf sources : le PGI, la plateforme télématique, les trois logiciels de gestion de la location, le logiciel de gestion des ateliers, les tableurs des deux filiales et les factures d'énergie des agences.
- Le plan « ROVANDIS 2031 » vise une part de matériels électriques de 35 % en 2031 : « Comment piloter une trajectoire que nous ne savons pas mesurer ? »
- « Nous avons demandé seuls des devis pour un outil de reporting ; la DSI nous répond que les données de durabilité ne sont pas son sujet. »

Aucun calcul d'émissions, aucune analyse comptable et aucun assujettissement à déterminer ne sont attendus.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des conducteurs et préposés des clients (identité, habilitation, position des matériels qu'ils utilisent) et des salariés sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement ; le délégué à la protection des données conseille l'organisme et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) ; aucun système d'IA du cas n'est à classer dans une catégorie de risque |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Services de confiance | règlement (UE) n° 910/2014 (eIDAS), révisé par le règlement (UE) 2024/1183 du 11 avril 2024 (eIDAS 2), en vigueur | cadre européen de l'identification électronique et des services de confiance (signature électronique, cachet électronique, horodatage électronique) ; trois niveaux de signature électronique : simple ; avancée, liée au signataire de manière univoque, qui permet de l'identifier et de détecter toute modification ultérieure du document ; qualifiée, signature avancée reposant sur un certificat qualifié délivré par un prestataire de services de confiance qualifié, équivalente à une signature manuscrite ; aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, mesure de l'efficacité, amélioration continue ; ses mesures couvrent notamment le contrôle des accès, l'authentification, la cryptographie, la sécurité des réseaux et les relations avec les fournisseurs |
| Architecture de confiance | « Le modèle Zero Trust », avis de l'ANSSI (2021) | cadre d'architecture, et non produit : aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau ; chaque accès est authentifié, autorisé selon le besoin et contrôlé ; le réseau est découpé en zones dont les échanges sont limités ; ce modèle complète la défense en profondeur sans la remplacer |
| Information en matière de durabilité | directive (UE) 2022/2464 (CSRD), modifiée en 2025 et par la directive (UE) 2026/470 ; règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027 | les entreprises dans le champ de la CSRD, comme ROVANDIS, publient dans leur rapport de gestion un état de durabilité selon les normes ESRS, fondé sur la double matérialité (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise) et couvrant sa chaîne de valeur ; pour un groupe, il porte sur la société mère et ses filiales ; pour l'exercice 2026, une entreprise pouvait appliquer les ESRS de 2023 ou les ESRS révisées ; les ESRS comprennent des normes transversales et des normes thématiques (environnement : climat, pollution, eau, biodiversité, ressources et économie circulaire ; social ; gouvernance) ; les informations doivent être pertinentes, fidèles, comparables, compréhensibles et vérifiables ; une estimation est admise si ses hypothèses et ses limites sont expliquées ; l'état de durabilité est vérifié par un vérificateur indépendant, qui exprime une conclusion sur sa conformité |

### Travail à faire

Une partie des dommages constatés à l'atelier n'est jamais refacturée, un consortium de loueurs propose un registre distribué des matériels volés, la location connectée et la tarification dynamique font naître des risques nouveaux, les accès au système d'information reposent encore sur la confiance accordée à ce qui se trouve dans le réseau, et le vérificateur de l'état de durabilité juge peu traçables les données du parc. Mme TARDAVEL vous demande d'auditer, de sécuriser et de rendre durable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Le diagnostic d'audit du retour des matériels et de la refacturation des dommages (2 points)**

Après avoir indiqué en une phrase ce qu'est un diagnostic d'audit, rédigez, à partir de l'annexe 3.1, le diagnostic de trois constats du processus de retour des matériels et de refacturation des dommages, en précisant pour chacun le constat, le risque, la recommandation, la priorité et l'échéance. Concluez par une note de dix lignes au plus adressée à Mme TARDAVEL.

Aucune démarche d'audit n'est à décrire ; aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus.

**3.2 – Un registre distribué des matériels volés ? (1 point)**

Après avoir précisé en une phrase ce qui distingue un registre distribué d'une base de données centralisée, appréciez, à partir des annexes 3.2 et 3.6, la valeur ajoutée, les coûts et les limites du registre distribué proposé par CROZALIS, au regard de la base centralisée de MATRÉVIA, puis concluez.

Aucun développement de chaîne de blocs et aucune règle fiscale ne sont attendus.

**3.3 – Les risques de la location connectée et de la tarification dynamique (3,5 points)**

a) Après avoir défini un risque lié au système d'information et précisé ce qui le rend technologique, réglementaire ou éthique, identifiez, à partir des annexes 3.3 et 3.6, quatre risques de la location connectée et de la tarification dynamique, dont au moins un technologique, un réglementaire et un éthique. Évaluez chacun avec l'échelle de l'annexe 3.3, en justifiant sa vraisemblance et sa gravité, puis proposez un traitement. (2,5 points)

b) Appréciez l'apport de l'outil d'IA de détection des vols et deux de ses limites, puis indiquez à quelles conditions vous recommanderiez de le déployer. (1 point)

L'architecture des accès relève de la question 3.4. Aucun développement d'apprentissage automatique et aucune analyse juridique ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – Une architecture de confiance pour les clients, les comptoirs et les boîtiers (4 points)**

Après avoir défini le modèle Zero Trust, proposez, à partir des annexes 3.4 et 3.6, une architecture de confiance pour le portail des clients, les tablettes des comptoirs et les boîtiers télématiques, en cinq mesures : l'authentification forte et l'accès conditionnel au portail ; la sécurisation des tablettes des comptoirs ; l'authentification mutuelle et le chiffrement des échanges des boîtiers ; la segmentation du réseau ; la signature électronique des contrats. Pour chaque mesure, précisez le risque traité, en vous appuyant sur l'annexe 3.4, et un indicateur d'efficacité défini par sa formule, sa source, sa fréquence, sa cible et son axe. Indiquez enfin l'ordre dans lequel vous mettriez ces mesures en œuvre.

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus.

**3.5 – Des données de durabilité du parc fiables et traçables (3,5 points)**

a) Présentez, à partir des annexes 3.5 et 3.6, les exigences de la CSRD et des ESRS en matière de collecte, de traçabilité et de fiabilité des données de durabilité, en les appliquant aux données du parc de ROVANDIS. (1,5 point)

b) Proposez quatre mesures qui précisent le rôle du système d'information et celui de la DSI pour répondre aux observations du vérificateur, chacune rattachée à au moins une observation. (2 points)

Aucun calcul d'émissions, aucune analyse comptable et aucun assujettissement à déterminer ne sont attendus ; les indicateurs de gestion des agences ne sont pas à traiter.
