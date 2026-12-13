# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 90

**DOSSIER 3 – AUDITER, SÉCURISER ET FIABILISER LE SYSTÈME D'INFORMATION ET LES DONNÉES DE DURABILITÉ (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 30, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2028. CHANTIERS VORTANEL est une société anonyme familiale créée en 1962 à Galmerande, une ville portuaire de la façade atlantique, et détenue par la famille VORTANEL. Elle construit des voiliers de croisière de 9 à 15 mètres et des vedettes à moteur, dont une gamme électrique lancée en 2025, sur deux sites de production : Galmerande et un site intérieur situé à 60 km. Elle vend ses bateaux à des plaisanciers et à des loueurs par un réseau de 140 concessionnaires indépendants dans 30 pays, et elle contrôle trois filiales commerciales en Europe. En 2027, le groupe a livré 1 900 bateaux, réalisé un chiffre d'affaires consolidé de 310 M€, dont 72 % à l'export, et employé 1 100 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « VORTANEL 2031 », adopté par le conseil d'administration en janvier 2028, fixe quatre objectifs. Le premier est de porter de 8 % à 20 % la part des services dans le chiffre d'affaires : abonnements d'entretien, location par les concessionnaires et revente certifiée de bateaux d'occasion. Le deuxième est de réduire de moitié les retours sous garantie. Le troisième est de réduire de 30 % l'empreinte carbone par bateau et de publier un état de durabilité fiable. Le quatrième est de sécuriser le système d'information et les bateaux connectés. Le système d'information comprend un progiciel de gestion intégré qui pilote les deux usines, des logiciels de conception, un portail des concessionnaires avec configurateur, une plateforme en nuage qui reçoit les données des boîtiers connectés installés sur 5 000 bateaux, une application des propriétaires et de nombreux tableurs.

Vous êtes chargé(e) de mission « gouvernance et performance du SI » auprès de la directrice des systèmes d'information, Mme Laurine TERVOSSE, depuis février 2028. Le président-directeur général, M. Bastien VORTANEL, petit-fils du fondateur, vous confie trois travaux : aligner le SI sur la stratégie de services et piloter ses projets (dossier 1) ; organiser, analyser et gouverner les données des bateaux connectés (dossier 2) ; auditer, sécuriser et fiabiliser le système d'information et les données de durabilité (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CHANTIERS VORTANEL et chiffres clés

CHANTIERS VORTANEL est une société anonyme à conseil d'administration, non cotée, créée en 1962 à Galmerande, ville portuaire de la façade atlantique, et détenue par la famille VORTANEL. Son président-directeur général, M. Bastien VORTANEL, est le petit-fils du fondateur. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Le groupe**

| Élément | Description |
|---|---|
| Sites de production | Galmerande (voiliers de croisière ; siège et direction des systèmes d'information) et le site intérieur, à 60 km (vedettes à moteur thermiques et électriques) |
| Filiales commerciales | trois filiales détenues par CHANTIERS VORTANEL : la filiale d'Europe du Nord, la filiale d'Europe du Sud et la filiale d'Europe centrale |
| Réseau de distribution | 140 concessionnaires indépendants dans 30 pays, qui vendent les bateaux neufs, assurent l'entretien et les réparations dans leurs ateliers, et pour certains louent des bateaux |
| Clients finaux | des plaisanciers propriétaires et des loueurs, servis par les concessionnaires |

**Les gammes et l'activité en 2027**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires consolidé | 310 M€, dont 72 % à l'export |
| Bateaux livrés | 1 900 |
| Voiliers de croisière de 9 à 15 mètres | 60 % des bateaux livrés |
| Vedettes à moteur | 40 % des bateaux livrés ; les vedettes électriques, gamme lancée en 2025, représentent 15 % des vedettes livrées |
| Services (entretien, pièces, abonnements) | 8 % du chiffre d'affaires |

**L'effectif et le système d'information**

| Donnée | Valeur |
|---|---|
| Effectif au 31/12/2027 | 1 100 salariés, dont 800 en production |
| Direction des systèmes d'information (DSI) | 38 personnes, à Galmerande, dirigées par Mme Laurine TERVOSSE, directrice des systèmes d'information |
| Dépenses du système d'information en 2027 | environ 9 M€, soit environ 3 % du chiffre d'affaires |
| Bateaux connectés | 5 000 bateaux équipés du boîtier embarqué « VORTANEL Bord », proposé en option depuis 2024 et installé de série sur les vedettes depuis 2026 |

**Le système d'information en quelques lignes**

- **Progiciel de gestion intégré (PGI)** : installé en 2012 dans la salle informatique de Galmerande ; il pilote les achats, la production des deux usines, les ventes, les garanties et la comptabilité.
- **Logiciels de conception** des coques et des aménagements intérieurs.
- **Portail des concessionnaires** avec configurateur : commandes, choix des options, suivi des livraisons et demandes de garantie ; développé en 2019 par l'ESN KORALDIS Numérique, qui en assure la maintenance.
- **Plateforme en nuage** chez l'hébergeur NIMBARELLE : elle reçoit les données des boîtiers « VORTANEL Bord » (position, moteur, batteries, alarmes).
- **Application des propriétaires**, alimentée par la plateforme en nuage.
- **Base de connaissances techniques** du service après-vente.
- **De nombreux tableurs**, notamment pour les données environnementales et sociales.

**Le plan « VORTANEL 2031 » (janvier 2028)**

1. Porter la part des services de 8 % à 20 % du chiffre d'affaires : abonnements d'entretien, location par les concessionnaires et revente certifiée de bateaux d'occasion.
2. Réduire de moitié les retours sous garantie.
3. Réduire de 30 % l'empreinte carbone par bateau et publier un état de durabilité fiable.
4. Sécuriser le système d'information et les bateaux connectés.

**La durabilité**

Depuis l'exercice 2025, le groupe publie volontairement un état de durabilité conforme aux normes européennes d'information en matière de durabilité (ESRS), à la demande de ses banques et de grands loueurs.

### ANNEXE 3.1 – L'audit des demandes de garantie (feuille de travail de Mme Solène CASTRÉVAL, auditrice interne, mai 2028)

**A. La mission**

- **Origine** : le comité de direction a demandé cet audit en février 2028, après l'adoption de « VORTANEL 2031 », dont le deuxième objectif est de réduire de moitié les retours sous garantie. Le président-directeur général attend mon rapport pour la fin de juin 2028 : « Je veux savoir ce qui ne va pas et par quoi commencer. »
- **Objet** : le processus de traitement des demandes de garantie, depuis la saisie d'une demande par l'atelier d'un concessionnaire jusqu'au remboursement du concessionnaire et à la transmission des données aux ingénieurs. Les conditions de la garantie (durée, pièces couvertes) sont fixées par les contrats avec les concessionnaires et ne font pas partie de la mission.
- **Volumes** : environ 5 000 demandes reçues en 2027 ; environ 6 M€ remboursés aux concessionnaires (pièces et main-d'œuvre) en 2027, contre 5 M€ en 2025 ; six gestionnaires au service garantie, à Galmerande.

**B. Le processus tel qu'il fonctionne**

1. L'atelier du concessionnaire saisit la demande sur le portail des concessionnaires : numéro de coque, pièce, description de la panne en texte libre, heures de main-d'œuvre, photos.
2. Chaque nuit, le portail transmet les demandes au PGI.
3. Un gestionnaire du service garantie examine la demande dans le PGI et l'accepte ou la refuse.
4. Pour les pièces de plus de 500 €, le concessionnaire doit renvoyer la pièce remplacée à l'usine pour expertise.
5. Le concessionnaire est remboursé chaque mois des demandes acceptées.
6. Chaque mois, les demandes acceptées sont transmises au bureau d'études et à la qualité, qui analysent les pannes.

**C. Constats bruts (sondage sur un échantillon de 200 demandes de 2027, dont toutes celles de plus de 5 000 € du premier trimestre, et entretiens)**

| N° | Constat | Éléments recueillis |
|---|---|---|
| 1 | Photos non obligatoires | Le portail accepte une demande sans photo. 90 demandes de l'échantillon sur 200, soit 45 %, n'en comportent aucune ; elles ont été acceptées sur la seule description de l'atelier. |
| 2 | Acceptation au-dessus du seuil par une seule personne | La note de service de 2020 impose, au-dessus de 5 000 € par demande, l'accord du responsable du service garantie en plus de celui du gestionnaire. Le PGI permet à chaque gestionnaire d'accepter seul une demande, quel que soit son montant. Sur les 30 demandes de plus de 5 000 € de l'échantillon, 22, soit environ trois sur quatre, ont été acceptées par une seule personne. |
| 3 | Pièces remplacées non rapprochées des retours | Le PGI n'enregistre pas le retour des pièces. Le magasin de l'usine reçoit des colis sans référence à une demande. Sur les 60 demandes de l'échantillon dont la pièce devait être renvoyée, 24 pièces, soit 40 %, n'ont jamais été reçues ; aucune relance n'a été faite et toutes ces demandes ont été remboursées. |
| 4 | Doublons de demandes | Le portail ne signale pas une demande portant sur le même bateau, la même pièce et la même panne qu'une demande déjà saisie. L'échantillon compte 12 doublons, saisis à quelques jours d'intervalle, dont 9 ont été remboursés deux fois. |
| 5 | Délais de traitement non mesurés | Ni le portail ni le PGI ne restituent le délai entre la saisie d'une demande et le remboursement. Reconstitué à la main sur l'échantillon, il va de deux jours à quatre mois. Les concessionnaires s'en plaignent, sans que le service garantie puisse leur répondre. |
| 6 | Données de garantie ressaisies dans un tableur | Chaque mois, un technicien de la qualité exporte du PGI les quelque 400 demandes acceptées, les recopie dans un tableur partagé et classe chaque panne dans l'une des 35 familles du bureau d'études, à partir de descriptions rédigées dans les langues du réseau. Sur 50 lignes vérifiées, 6, soit environ une sur huit, comportent une erreur de pièce ou de famille de panne. Ce tableur sert à suivre l'objectif de réduction des retours sous garantie. |

**D. Entretiens**

- **Le responsable du service garantie** : « Avec six gestionnaires pour 5 000 demandes, nous acceptons ce qui paraît plausible. Nous n'avons jamais eu le temps de vérifier les pièces renvoyées. »
- **Un concessionnaire de la filiale d'Europe du Sud** : « J'attends parfois trois mois mon remboursement, et personne ne sait me dire où en est ma demande. »
- **Le directeur administratif et financier** : « Le coût de la garantie augmente plus vite que le nombre de bateaux livrés. Je ne sais pas quelle part tient aux pannes et quelle part tient à nos contrôles. »

### ANNEXE 3.2 – Le passeport numérique du bateau (proposition de la jeune pousse QUILLARIS, note de la DSI et réactions, mai 2028)

**A. Proposition de QUILLARIS**

- **Le besoin** : environ 35 000 bateaux VORTANEL naviguent encore, et environ 1 200 changent de propriétaire chaque année. Pour sa revente certifiée d'occasion, CHANTIERS VORTANEL veut que l'acheteur puisse se fier à l'historique du bateau.
- **La solution** : un « passeport VORTANEL » tenu sur un registre distribué permissionné. Chaque participant autorisé tient une copie du registre sur son propre serveur (un « nœud ») : CHANTIERS VORTANEL, ses trois filiales, deux assureurs de bateaux de plaisance, un groupement d'experts maritimes et les concessionnaires qui le souhaitent. Seuls des participants identifiés et admis par le groupe peuvent écrire et valider.
- **Le fonctionnement annoncé** : chaque événement de la vie du bateau (livraison, entretien, réparation, sinistre, changement de propriétaire) est enregistré par le participant qui l'a réalisé, signé par lui et daté. Les nouveaux enregistrements sont regroupés et validés par l'accord d'une majorité des nœuds, sans calcul intensif, puis ajoutés à la suite des précédents, chacun portant une empreinte du bloc précédent. L'acheteur d'un bateau d'occasion consulte l'historique à partir d'un code imprimé dans le bateau.
- **L'argument commercial** : « Un historique infalsifiable, la confiance sans intermédiaire. »
- **Les coûts annoncés** : environ 400 k€ de mise en place, puis environ 150 k€ par an, soit environ 1,2 M€ sur cinq ans ; chaque concessionnaire qui veut son propre nœud paie en outre environ 5 k€ par an, les autres passent par un nœud tenu par QUILLARIS. Délai de mise en place : neuf mois.

**B. L'alternative proposée par la DSI**

Une base de données centralisée, le « carnet VORTANEL », hébergée par CHANTIERS VORTANEL : les concessionnaires y saisissent les entretiens et les réparations depuis le portail ; un journal d'audit, que personne ne peut modifier, conserve l'auteur, la date et le contenu de chaque saisie et de chaque correction ; l'acheteur consulte l'historique certifié par CHANTIERS VORTANEL. Coût estimé : environ 150 k€ de développement, puis environ 30 k€ par an, soit environ 0,3 M€ sur cinq ans. Délai : six mois.

**C. Réactions**

- **Sur 20 concessionnaires consultés**, 14 refusent que d'autres concessionnaires voient le nom de leurs clients et les prix de leurs entretiens. Un petit concessionnaire : « Tenir un serveur pour un registre, je n'en ai ni les moyens ni les compétences. »
- **La directrice des services** : « Pour les bateaux de plus de cinq ans, environ 40 % des entretiens sont faits hors du réseau, par des chantiers indépendants ou par les propriétaires eux-mêmes. Qui les enregistrera ? »
- **Un expert maritime** : « Un historique n'a de valeur que si quelqu'un vérifie ce qui y est écrit. Une facture d'entretien inventée reste fausse, même bien datée. »
- **Un assureur** : « Nous serions intéressés par l'historique des sinistres, à condition de ne pas porter les coûts du projet. »
- **La directrice des systèmes d'information** : « Les noms des propriétaires successifs sont des données personnelles. Que fera-t-on si un ancien propriétaire demande à ne plus y figurer, dans un registre qu'on ne peut pas modifier ? »

### ANNEXE 3.3 – Le boîtier connecté et la plateforme (note de M. Tanguy VELLORIN, responsable de la sécurité du système d'information, mai 2028)

- **Le boîtier « VORTANEL Bord »** est fabriqué par un sous-traitant électronique selon le cahier des charges de CHANTIERS VORTANEL, qui le met sur le marché sous sa propre marque et en écrit le logiciel. Il est vendu avec les bateaux dans les 30 pays du réseau ; 72 % du chiffre d'affaires est réalisé à l'export.
- **Les mises à jour** du logiciel des boîtiers sont envoyées à distance par deux développeurs de la DSI, quatre fois en 2027. Aucune procédure écrite ne fixe qui décide une mise à jour, comment elle est vérifiée avant l'envoi, ni comment revenir en arrière. Le mardi 12 octobre 2027, une mise à jour a empêché 300 bateaux d'envoyer leurs alarmes pendant quatre jours.
- **Une vulnérabilité** a été signalée le mardi 11 janvier 2028 par un chercheur en sécurité indépendant, par un courriel adressé au service client : elle permettait de lire les messages d'un boîtier à partir de son seul numéro de série. Le courriel est parvenu à la DSI trois semaines plus tard ; la correction a été installée le mardi 18 avril 2028. Nous ne savons pas si quelqu'un a exploité cette faille. CHANTIERS VORTANEL n'a aucune politique de signalement des vulnérabilités : ni adresse dédiée, ni délai de réponse, ni suivi ; le chercheur a annoncé qu'il publierait sa découverte.
- **L'outil d'installation des boîtiers**, ouvert aux ateliers des 140 concessionnaires pour vérifier qu'un boîtier posé ou remplacé émet bien, affiche la dernière position de n'importe quel bateau connecté à partir de son numéro de boîtier, quel que soit le concessionnaire qui l'a vendu. Cet affichage n'avait pas été prévu dans la conception de l'outil.
- **La plateforme en nuage** est exploitée par NIMBARELLE. Le contrat signé en 2023 ne fixe aucune exigence de sécurité, et NIMBARELLE n'annonce aucune certification de sa sécurité. Nous ne savons pas où sont les copies de sauvegarde des données des boîtiers.
- **L'organisation** : la sécurité du boîtier et de la plateforme est traitée au fil des incidents ; il n'existe ni analyse des risques, ni politique de sécurité couvrant les produits connectés.
- **Un grand loueur de la filiale d'Europe du Nord** demande désormais à ses fournisseurs d'équipements connectés « la preuve d'une démarche de sécurité reconnue, et un engagement sur la durée des mises à jour de sécurité ».

### ANNEXE 3.4 – Les accès et la continuité (note de M. Tanguy VELLORIN, responsable de la sécurité du système d'information, et chronologie de la panne de mars 2028)

**A. Les accès au portail des concessionnaires et aux serveurs**

- **Les identifiants des concessionnaires** : le portail compte 160 identifiants de concessionnaires actifs, alors que le réseau compte 140 concessionnaires. Chaque concession reçoit un seul identifiant à son entrée dans le réseau, partagé par ses vendeurs et ses mécaniciens, soit environ 1 200 utilisateurs ; il est protégé par un mot de passe qui n'est jamais changé. Les 20 identifiants des concessionnaires qui ont quitté le réseau depuis 2019 n'ont jamais été désactivés : deux ont servi en 2028, dont celui d'un ancien concessionnaire qui vend désormais les bateaux d'un concurrent.
- **Les droits** : tous les identifiants ont les mêmes droits (commandes, prix d'achat des bateaux et remises, demandes de garantie, suivi des livraisons), quel que soit le métier de l'utilisateur.
- **Les arrivées et les départs** : le directeur du réseau décide de l'entrée et de la sortie des concessionnaires, mais il n'en informe pas la DSI ; un nouveau salarié d'une concession reçoit l'identifiant de ses collègues.
- **L'ESN KORALDIS Numérique** : ses cinq intervenants utilisent un même compte administrateur, actif en permanence et protégé par un simple mot de passe, pour accéder à distance au portail et au serveur des échanges avec le PGI. Aucune trace ne permet de savoir lequel d'entre eux a fait quoi.
- **La revue des accès** : personne ne revoit jamais la liste des identifiants ni leurs droits.

**B. Chronologie de la panne de la salle informatique de Galmerande**

| Date et heure | Événement |
|---|---|
| lundi 6 mars 2028, 5 h 30 | Panne de la climatisation de la salle informatique ; les serveurs s'arrêtent par surchauffe, dont celui du PGI ; une partie du matériel est endommagée. |
| lundi 6 mars, 7 h | Les deux usines ne peuvent plus lancer les ordres de fabrication ni sortir les pièces du magasin : ces informations n'existent que dans le PGI. Les équipes de production sont affectées au rangement et à la formation. |
| lundi 6 mars, 14 h | La copie de sauvegarde du vendredi 3 mars au soir, faite chaque soir du lundi au vendredi sur des disques placés dans la même salle, est incomplète ; personne ne l'avait remarqué. Seule celle du jeudi 2 mars au soir est utilisable. |
| mercredi 8 mars 2028, 6 h | Le PGI redémarre sur un serveur prêté par son éditeur. Toutes les saisies du vendredi 3 mars (réceptions, sorties de stock, avancement des coques) sont perdues ; leur ressaisie prend deux semaines. |
| mars et avril 2028 | 25 bateaux sont livrés aux concessionnaires avec une à trois semaines de retard, au début de la saison. |

**C. Constats et attentes**

- **Les sauvegardes** : la restauration du PGI n'avait été essayée qu'une fois, en 2021. Il n'existe aucun site de secours ; le site intérieur, à 60 km, dispose d'un local technique peu utilisé.
- **Les procédures** : aucun plan ne prévoit comment les usines, le magasin ou le service des livraisons travaillent sans le PGI, ni qui décide pendant la crise.
- **Le directeur de l'usine de Galmerande** : « Avec des ordres de fabrication imprimés à l'avance, nous pouvons tenir une demi-journée sans le PGI ; au-delà, les équipes s'arrêtent. »
- **La responsable du magasin du site intérieur** : « Ressaisir une heure de mouvements de stock, c'est faisable. Une journée entière, comme en mars, ce sont des semaines d'erreurs de stock. »
- **Le directeur administratif et financier** : « La comptabilité peut attendre quelques jours, pas les usines. »

### ANNEXE 3.5 – Les données de l'état de durabilité (note de Mme Maëlle TRÉGOVAN, responsable de la durabilité, et extrait du rapport du vérificateur, mai 2028)

**A. Note de la responsable de la durabilité**

- **Le contexte** : le groupe a publié volontairement trois états de durabilité conformes aux ESRS, pour les exercices 2025, 2026 et 2027. Les banques et les grands loueurs les lisent de près, et le troisième objectif de « VORTANEL 2031 » (réduire de 30 % l'empreinte carbone par bateau) ne pourra être suivi qu'avec des données fiables.
- **Les données collectées** :

| Données | Source | Mode de collecte |
|---|---|---|
| Énergie des deux usines (électricité, gaz) | factures des fournisseurs, compteurs | tableur rempli chaque trimestre par le service technique de chaque usine et envoyé par courriel |
| Résines et fibres de verre consommées | achats enregistrés dans le PGI | extraction du PGI retraitée dans un tableur par la qualité |
| Déchets de composites (chutes de stratification, moules usagés) | bordereaux papier des prestataires de collecte | saisie dans un tableur par chaque usine |
| Transport des bateaux livrés (camions, navires) | factures des transporteurs | distances estimées par le service des livraisons dans un tableur |
| Données sociales (effectifs, accidents du travail, heures de formation) | logiciel de paie pour CHANTIERS VORTANEL ; tableurs pour les filiales | tableur envoyé par chacune des trois filiales |

- **La consolidation** : une quarantaine de tableurs, reçus par courriel en plusieurs versions, sont consolidés à la main par une assistante et moi ; il nous a fallu dix semaines au printemps 2028.
- **Les formules** : elles sont modifiées d'une année à l'autre par ceux qui remplissent les tableurs, sans trace. Pour l'exercice 2027, une formule modifiée dans le tableur du site intérieur a compté deux fois la consommation de gaz d'un trimestre : l'énergie de ce site était surestimée d'environ 10 %. C'est le vérificateur qui l'a découvert.
- **Les définitions** : la filiale d'Europe du Nord compte ses effectifs en personnes, celle d'Europe du Sud en équivalents temps plein ; certaines filiales comptent tous les accidents du travail, d'autres seulement ceux qui entraînent un arrêt ; les formations en ligne sont comptées ou non selon les filiales.
- **La DSI** : son rôle n'a jamais été défini. Elle a appris en avril 2028 que l'état de durabilité reprenait des extractions du PGI.
- **Le format** : les banques souhaitent recevoir l'état de durabilité dans un format électronique lisible par une machine ; nous publions un document mis en page.

**B. Extrait du rapport du vérificateur sur l'état de durabilité de l'exercice 2027 (observations)**

Le vérificateur est un cabinet indépendant que le groupe a choisi, à la demande de ses banques.

1. Les modalités de collecte et de calcul ne sont décrites par écrit pour aucun des indicateurs environnementaux, et pour une partie seulement des indicateurs sociaux.
2. Pour plusieurs indicateurs, nous n'avons pas pu relier le chiffre publié aux documents sources (factures, bordereaux, extractions) : il manque une piste d'audit entre les sources et l'état publié.
3. Une erreur de calcul dans un tableur a conduit à surestimer la consommation d'énergie du site intérieur ; elle a été corrigée avant publication.
4. Les définitions des indicateurs sociaux ne sont pas homogènes entre les entités du groupe, ce qui nuit à la comparabilité des chiffres consolidés.
5. Les tableurs ne sont protégés par aucun contrôle d'accès : toute personne qui les reçoit peut les modifier, et les modifications ne sont pas conservées.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Diagnostic d'audit | notion de cours | pour chaque constat établi par des faits : le risque qu'il fait courir, sa cause, la recommandation, la priorité, le responsable et l'échéance ; une conclusion adressée au destinataire du rapport donne l'appréciation d'ensemble et les actions prioritaires |
| Registres distribués | ISO 22739:2024, Chaînes de blocs et technologies de registres distribués — Vocabulaire (2e édition) | norme qui fixe le vocabulaire des chaînes de blocs et des registres distribués ; ce n'est pas une norme d'exigences |
| Cyber-résilience des produits connectés | Règlement (UE) 2024/2847 du 23 octobre 2024 (Cyber Resilience Act) | exigences de cybersécurité pour les produits comportant des éléments numériques mis sur le marché, à la charge des fabricants : sécurité dès la conception, gestion des vulnérabilités, mises à jour de sécurité, marquage CE ; signalement des vulnérabilités activement exploitées et des incidents graves depuis le 11 septembre 2026 ; application générale le 11 décembre 2027 |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les positions des bateaux rattachées à leurs propriétaires, les noms des propriétaires et les données des salariés sont des données personnelles ; elles sont limitées à ce qui est nécessaire, accessibles aux seules personnes qui en ont besoin et protégées par des mesures de sécurité adaptées, dès la conception et par défaut ; une violation de données présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures ; aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022 | norme internationale volontaire, certifiable, qui fixe les exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques et sur l'amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques) |
| Continuité d'activité | ISO 22301:2019 | norme internationale volontaire qui fixe les exigences d'un système de management de la continuité d'activité : analyse des effets d'une interruption sur l'activité, plans de continuité, exercices réguliers |
| Information en matière de durabilité | Directive (UE) 2022/2464 (CSRD), modifiée par les directives (UE) 2025/794 et 2026/470 (« Omnibus I ») | les informations de durabilité portent sur les impacts de l'entreprise sur l'environnement et les personnes et sur les effets des enjeux de durabilité sur l'entreprise (double matérialité) ; elles sont publiées dans un état de durabilité et vérifiées par un tiers indépendant ; CHANTIERS VORTANEL publie volontairement selon les ESRS : son assujettissement n'est pas à déterminer |
| Normes de durabilité | Règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027, avec option pour l'exercice 2026 | deux normes transversales (exigences générales, informations générales) et des normes thématiques environnementales (climat, pollution, eau, biodiversité, ressources et économie circulaire), sociales (personnel de l'entreprise, travailleurs de la chaîne de valeur, communautés affectées, consommateurs et utilisateurs finaux) et de gouvernance (conduite des affaires) ; le périmètre de l'état de durabilité est celui du groupe |
| Format électronique | Directive (UE) 2026/470 (« Omnibus I ») | le balisage électronique de l'état de durabilité n'est pas exigible tant que les règles correspondantes ne sont pas adoptées |

### Travail à faire

« VORTANEL 2031 » veut réduire de moitié les retours sous garantie, certifier l'historique des bateaux d'occasion, sécuriser les bateaux connectés et publier un état de durabilité fiable. Or le traitement des demandes de garantie est peu contrôlé, le passeport numérique proposé par une jeune pousse reste à évaluer, le boîtier connecté et sa plateforme sont sécurisés au fil des incidents, les accès au portail et la continuité du PGI ne sont pas maîtrisés, et les données de durabilité circulent dans des tableurs. Mme Laurine TERVOSSE vous demande d'aider l'auditrice interne à rédiger son diagnostic, d'éclairer la décision sur le passeport numérique, de situer le boîtier et la plateforme au regard des textes et des normes qui les concernent, de proposer la gestion des accès et la continuité du PGI, puis de définir le rôle du système d'information et de la DSI dans la fiabilité de l'état de durabilité. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Le diagnostic d'audit des demandes de garantie (2,5 points)**

Rédigez, à partir de l'annexe 3.1, le diagnostic d'audit du processus de traitement des demandes de garantie : pour quatre des six constats, précisez le risque, la cause, la recommandation et la priorité, puis rédigez la conclusion adressée au président-directeur général, en huit lignes au plus. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus ; les conditions de la garantie ne sont pas à discuter.

**3.2 – Le passeport numérique du bateau (2 points)**

a) Expliquez, à partir de l'annexe 3.2, le fonctionnement du registre distribué permissionné proposé par QUILLARIS (registre partagé, consensus, horodatage, immuabilité), en le distinguant de la base de données centralisée proposée par la DSI.

b) Appréciez la valeur ajoutée, les coûts et trois limites du registre distribué face à la base centralisée, puis recommandez une solution. Aucun calcul n'est demandé.

**3.3 – Le boîtier connecté et la plateforme au regard des textes et des normes (3 points)**

Après avoir précisé la nature de chacun d'eux, présentez, à partir des annexes 3.3 et 3.6, ce que le Cyber Resilience Act, le RGPD et la norme ISO/IEC 27001:2022 imposent ou apportent, en principe, au boîtier « VORTANEL Bord » et à la plateforme en nuage, et proposez une action pour chacun d'eux. Aucune analyse juridique, aucune démarche de reconnaissance formelle d'une norme et aucun essai technique de sécurité ne sont attendus.

**3.4 – Les accès et la continuité (3 points)**

a) Proposez, à partir de l'annexe 3.4, le dispositif de gestion des identités et des accès des concessionnaires et de KORALDIS Numérique : cycle de vie des comptes, droits, authentification et revue des accès.

b) Après avoir distingué le plan de continuité d'activité (PCA) et le plan de reprise d'activité (PRA), proposez les grandes lignes du PCA et du PRA du PGI qui pilote les deux usines, avec une durée maximale d'interruption et une perte de données maximale admissibles justifiées par l'annexe. Aucun réglage d'équipement ni aucun chiffrage ne sont demandés.

**3.5 – La fiabilité des données de l'état de durabilité (3,5 points)**

a) Présentez, à partir des annexes 3.5 et 3.6, ce que la CSRD et les ESRS exigent en matière de collecte, de traçabilité et de fiabilité des données de durabilité, et ce que cela implique pour CHANTIERS VORTANEL, qui publie volontairement son état de durabilité.

b) Proposez trois mesures qui définissent le rôle du système d'information et de la DSI pour fiabiliser l'état de durabilité de CHANTIERS VORTANEL. Aucun assujettissement n'est à déterminer, aucun indicateur n'est à calculer et la gouvernance de la responsabilité sociétale n'est pas à traiter.
