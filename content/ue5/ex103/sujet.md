# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 103

**DOSSIER 1 – PLANIFIER, CARTOGRAPHIER ET CONDUIRE L'ÉVOLUTION DU SYSTÈME D'INFORMATION (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 35, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en février 2028. VELMORANE Analyses est une société par actions simplifiée fondée en 1994 par M. Bernard VARGNOLLE ; sa famille en détient 65 % du capital et le fonds d'investissement ARDESCAL Partenaires 35 % depuis 2025. Elle exploite neuf laboratoires d'analyses dans l'ouest de la France, dont le laboratoire principal, à Montrévoz, où se trouve son siège : cinq laboratoires historiques et quatre laboratoires rachetés, trois au groupe SOLVÉRIC en 2026 et un laboratoire indépendant en 2027. Ses laboratoires analysent les aliments (microbiologie, contaminants, allergènes), les eaux, les sols et l'air pour 3 200 clients : industriels de l'agroalimentaire, exploitants de réseaux d'eau, bureaux d'études et collectivités. Ils sont accrédités pour la plupart de leurs analyses et n'effectuent aucune analyse médicale. En 2027, VELMORANE Analyses a traité environ 1,4 million d'échantillons, réalisé un chiffre d'affaires de 92 M€ et employé 860 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « VELMORANE 2031 », adopté par le comité stratégique en novembre 2027, fixe quatre objectifs. Le premier est d'intégrer les laboratoires rachetés en harmonisant les méthodes, les outils et les pratiques. Le deuxième est de rendre les résultats plus vite et sous une forme directement exploitable par les clients. Le troisième est de garantir l'intégrité, la confidentialité et la disponibilité des résultats, dont dépendent l'accréditation et la confiance des clients. Le quatrième est de réduire l'empreinte environnementale de l'activité et de répondre aux attentes environnementales, sociales et de gouvernance du fonds et des clients. Le système d'information comprend trois logiciels de gestion de laboratoire (celui des laboratoires historiques, développé par un éditeur en 2008, et les deux logiciels des laboratoires rachetés), qui enregistrent les échantillons, reçoivent les résultats d'environ 400 instruments connectés et éditent les rapports d'essais ; deux progiciels de gestion intégrés (finance, achats, facturation) ; un portail où les clients téléchargent leurs rapports en PDF ; un entrepôt de données construit en 2019 ; une messagerie et une bureautique en nuage. La direction des systèmes d'information compte 24 personnes, au siège et dans les deux plus grands laboratoires ; les dépenses du système d'information se sont élevées à environ 5,5 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la présidente, Mme Hélène VARGNOLLE, fille du fondateur ; le directeur des opérations des laboratoires est M. Didier CAMPERNOT. La présidente vous confie trois travaux : planifier, cartographier et conduire l'évolution du système d'information (dossier 1) ; organiser, analyser et gouverner les données et piloter la performance du système d'information (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de VELMORANE Analyses et chiffres clés

VELMORANE Analyses est une société par actions simplifiée fondée en 1994 par M. Bernard VARGNOLLE. Son capital est détenu à 65 % par la famille VARGNOLLE et, depuis 2025, à 35 % par le fonds d'investissement ARDESCAL Partenaires, qui siège à son comité stratégique. Son siège est à Montrévoz, dans l'ouest de la France, où se trouve aussi son laboratoire principal. Elle est présidée par Mme Hélène VARGNOLLE, fille du fondateur ; M. Didier CAMPERNOT dirige les opérations des laboratoires. Le directeur (la directrice) des systèmes d'information, en fonction depuis janvier 2028, est membre du comité de direction et rattaché(e) à la présidente. L'exercice correspond à l'année civile : l'exercice 2027, clos le 31 décembre 2027, est le dernier exercice clos.

**Les neuf laboratoires**

| Laboratoires | Nombre | Origine |
|---|---|---|
| Laboratoires historiques | 5, dont le laboratoire principal de Montrévoz | historiques |
| Laboratoires rachetés au groupe SOLVÉRIC | 3 | rachetés en 2026 |
| Laboratoire indépendant racheté | 1 | racheté en 2027 |
| **Total** | **9** | |

Les laboratoires analysent les aliments (microbiologie, contaminants, allergènes), les eaux, les sols et l'air. Ils sont accrédités pour la plupart de leurs analyses et n'effectuent aucune analyse médicale.

**VELMORANE Analyses en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Échantillons traités | environ 1,4 million |
| Clients | 3 200 : industriels de l'agroalimentaire, exploitants de réseaux d'eau, bureaux d'études et collectivités |
| Chiffre d'affaires | 92 M€ |
| Salariés | 860 |
| Direction des systèmes d'information (DSI) | 24 personnes, au siège et dans les deux plus grands laboratoires |
| Dépenses du système d'information | environ 5,5 M€ |

**Le système d'information en quelques lignes**

- trois logiciels de gestion de laboratoire : celui des laboratoires historiques, développé par un éditeur en 2008, et les deux logiciels des laboratoires rachetés ; ils enregistrent les échantillons, reçoivent les résultats d'environ 400 instruments connectés et éditent les rapports d'essais ;
- deux progiciels de gestion intégrés (finance, achats, facturation) ;
- un portail où les clients téléchargent leurs rapports en PDF ;
- un entrepôt de données construit en 2019 ;
- une messagerie et une bureautique en nuage.

**Le plan « VELMORANE 2031 » (novembre 2027)**

1. Intégrer les laboratoires rachetés en harmonisant les méthodes, les outils et les pratiques.
2. Rendre les résultats plus vite et sous une forme directement exploitable par les clients.
3. Garantir l'intégrité, la confidentialité et la disponibilité des résultats, dont dépendent l'accréditation et la confiance des clients.
4. Réduire l'empreinte environnementale de l'activité et répondre aux attentes environnementales, sociales et de gouvernance du fonds et des clients.

### ANNEXE 1.2 – Planifier le système d'information après les rachats (note de la présidente, position du fonds et portefeuille de projets, janvier 2028)

**A. Note de Mme Hélène VARGNOLLE, présidente**

- **Plus de plan depuis 2022** : le dernier schéma directeur du système d'information couvrait les années 2019 à 2022 ; il n'a pas été renouvelé. Depuis, les demandes des laboratoires sont traitées au fil de l'eau : environ 600 demandes d'évolution ont été reçues en 2027.
- **Les rachats ont tout changé** : en deux ans, quatre laboratoires sont arrivés avec leurs logiciels et leurs habitudes. Un autre rachat, celui d'un laboratoire d'analyses de l'air, est à l'étude pour 2028 ou 2029.
- **Une échéance** : l'éditeur du logiciel de gestion de laboratoire des laboratoires historiques cessera de maintenir sa version le 31 décembre 2030.
- **Ma demande** : « Je veux savoir dans quel ordre faire les choses, et pouvoir le présenter au comité stratégique en juin. »

**B. Deux positions au comité de direction du 18 janvier 2028**

- **Le représentant du fonds ARDESCAL Partenaires au comité stratégique** (message lu en séance) : « Nous attendons un plan à quatre ans, aligné sur "VELMORANE 2031", lisible pour le comité stratégique : où va le système d'information, avec quels projets, dans quel ordre et avec quels moyens en ordre de grandeur. »
- **M. Didier CAMPERNOT, directeur des opérations des laboratoires** : « Un plan figé sur quatre ans sera dépassé au prochain rachat. En 2026, personne n'avait prévu que nous aurions trois logiciels de gestion de laboratoire. »

Deux démarches sont en discussion :

- **un schéma directeur sur quatre ans** (2028-2031), établi d'ici juin 2028, qui fixe la cible du système d'information, le portefeuille de projets et les moyens en ordre de grandeur, et qui est revu à mi-parcours ;
- **une feuille de route glissante**, qui ne planifie précisément que les dix-huit mois à venir et qui est révisée chaque semestre par le comité de direction en fonction des priorités et des rachats.

**C. Portefeuille de projets candidats et grille de priorisation**

| Projet | Objet | Durée estimée |
|---|---|---|
| **P1 – Logiciel unique de gestion de laboratoire** | remplacer les trois logiciels par un seul pour les neuf laboratoires d'ici fin 2030 (annexe 1.5) | environ trois ans |
| **P2 – Portail clients avec échanges de données** | un portail unique pour tous les clients, qui leur transmet les résultats sous une forme directement exploitable | environ un an |
| **P3 – Convergence des deux progiciels de gestion intégrés** | un seul progiciel pour la finance, les achats et la facturation des neuf laboratoires | environ dix-huit mois |
| **P4 – Refonte de l'entrepôt de données** | moderniser l'entrepôt de 2019 | environ un an |
| **P5 – Base partagée des modes opératoires étendue aux laboratoires rachetés** | harmoniser les modes opératoires des quatre laboratoires rachetés avec ceux des laboratoires historiques et les intégrer à la base mise en ligne en 2027 (annexe 1.6) | environ un an |
| **P6 – Renouvellement des postes de travail des laboratoires rachetés** | remplacer environ 200 postes, dont environ 70 ne reçoivent plus de mises à jour de sécurité | environ six mois |

Grille établie par la DSI (janvier 2028) :

| Projet | Contribution à « VELMORANE 2031 » | Risque en cas de report | Dépendances | Capacité de la DSI |
|---|---|---|---|---|
| P1 – Logiciel unique de gestion de laboratoire | fort | fort | fort | faible |
| P2 – Portail clients avec échanges de données | fort | moyen | faible | moyen |
| P3 – Convergence des deux progiciels | moyen | moyen | moyen | moyen |
| P4 – Refonte de l'entrepôt de données | moyen | faible | faible | moyen |
| P5 – Base partagée des modes opératoires | fort | moyen | fort | fort |
| P6 – Renouvellement des postes des laboratoires rachetés | moyen | fort | moyen | fort |

Lecture de la grille : pour chaque critère, « fort » est favorable à une priorité élevée.
- **Contribution** : apport du projet aux objectifs de « VELMORANE 2031 ».
- **Risque en cas de report** : gravité des conséquences si le projet est repoussé d'un an.
- **Dépendances** : « fort », d'autres projets ont besoin de celui-ci pour avancer ; « faible », le projet a lui-même besoin que d'autres soient faits avant lui.
- **Capacité de la DSI** : « fort », la DSI peut le conduire avec ses moyens actuels ; « faible », il exige des moyens ou des compétences qu'elle n'a pas.

Aucun calcul, aucune pondération et aucun chiffrage des projets ne sont attendus.

### ANNEXE 1.3 – La DSI vue par la direction (extraits du comité de direction et témoignages, janvier 2028)

**A. Extraits du compte rendu du comité de direction du 18 janvier 2028**

- **Mme Hélène VARGNOLLE, présidente** : « Jusqu'ici, la DSI a été un centre de coûts qui dit non : 5,5 M€ par an, et à chaque demande la même réponse, "pas avant six mois". Je ne sais pas ce que ces 5,5 M€ nous rapportent. »
- Jusqu'en 2027, le responsable informatique était rattaché au directeur administratif et financier. Le budget du système d'information est présenté chaque année par nature de dépense (personnel, licences, matériel, prestations), jamais par service rendu ni par projet.
- Fin janvier 2028, environ 300 demandes des laboratoires sont ouvertes, dont une centaine depuis plus de six mois. Elles arrivent par courriel à une adresse générique ; aucune instance ne les examine ni ne fixe les priorités. « Passe d'abord celui qui insiste le plus », résume un chef de service.
- La DSI n'a pas été associée au rachat du laboratoire indépendant en 2027 : elle l'a appris une semaine avant la signature, et elle a découvert ensuite que ce laboratoire facturait avec un outil qui lui était propre.

**B. Témoignages de directeurs de laboratoire**

- **M. Régis TARNOUVEL, directeur d'un laboratoire historique** : « Je ne sais pas qui appeler à la DSI : ce n'est jamais la même personne. Pour le nouveau chromatographe, j'ai acheté moi-même le logiciel avec l'instrument ; la DSI l'a découvert quand il a fallu le relier au logiciel de gestion de laboratoire. »
- **Mme Nathalie ESCOURVAL, directrice d'un laboratoire racheté au groupe SOLVÉRIC** : « Chez SOLVÉRIC, nous avions un informaticien sur place. Ici, la planification de nos analyses tient dans un tableur qu'une technicienne a construit le soir. »
- **M. Loïc PERDRIGEAN, directeur du laboratoire racheté en 2027** : « Personne à la DSI ne m'a demandé quels étaient nos besoins. On m'a dit ce qui serait possible "après le logiciel unique". »

Depuis 2025, au moins 15 logiciels liés aux instruments ou à la planification ont été achetés directement par les laboratoires, sans la DSI.

Aucun chiffre de masse salariale n'est fourni ; l'organisation de la DSI n'est pas à refondre et la gestion des ressources humaines n'est pas à traiter.

### ANNEXE 1.4 – Le système d'information après les rachats (inventaire des applications par groupe de laboratoires, février 2028)

**A. Les trois groupes de laboratoires**

| Groupe de laboratoires | Laboratoires | Échantillons traités en 2027 | Instruments connectés |
|---|---|---|---|
| Laboratoires historiques | 5, dont Montrévoz | environ 900 000 | environ 240 |
| Laboratoires rachetés au groupe SOLVÉRIC | 3 | environ 400 000 | environ 120 |
| Laboratoire racheté en 2027 | 1 | environ 100 000 | environ 40 |

**B. Applications utilisées, processus par processus**

| Processus | Laboratoires historiques | Laboratoires ex-SOLVÉRIC | Laboratoire racheté en 2027 |
|---|---|---|---|
| Réception et enregistrement des échantillons | logiciel de gestion de laboratoire n° 1 (éditeur, 2008) | logiciel de gestion de laboratoire n° 2 (repris de SOLVÉRIC) | logiciel de gestion de laboratoire n° 3 (propre au laboratoire) |
| Planification des analyses | un tableur par laboratoire | un tableur par laboratoire | un tableur |
| Acquisition des résultats des instruments | logiciels des instruments, reliés au logiciel n° 1 | logiciels des instruments, reliés au logiciel n° 2 | logiciels des instruments, reliés au logiciel n° 3 |
| Validation technique des résultats | logiciel n° 1 | logiciel n° 2 | logiciel n° 3 |
| Édition et diffusion des rapports d'essais | logiciel n° 1, puis portail de VELMORANE Analyses (PDF) | logiciel n° 2, puis portail de l'ancien groupe SOLVÉRIC (PDF) | logiciel n° 3, puis envoi des PDF par courriel |
| Facturation | progiciel de gestion intégré n° 1, alimenté chaque nuit par le logiciel n° 1 | progiciel de gestion intégré n° 2 (repris de SOLVÉRIC), alimenté chaque nuit par le logiciel n° 2 | outil de facturation propre au laboratoire ; comptabilité tenue dans le progiciel n° 1 |
| Relation client (devis, contrats, réclamations) | module commercial du progiciel n° 1 | module commercial du progiciel n° 2 | tableurs et messagerie |

**C. Constats de la DSI**

- **Ressaisies** :
  - chaque jour, dans les neuf laboratoires, les échantillons enregistrés dans le logiciel de gestion de laboratoire sont recopiés dans le tableur de planification, puis l'avancement est reporté à la main dans le logiciel ;
  - chaque mois, environ 700 factures du laboratoire racheté en 2027 sont ressaisies dans le progiciel n° 1 pour la comptabilité ;
  - chaque mois, les ventes des laboratoires ex-SOLVÉRIC sont extraites du progiciel n° 2 et recopiées par tableur dans le progiciel n° 1 pour le suivi commercial du groupe.
- **Clients** : un client est créé dans le logiciel de gestion de laboratoire puis, séparément, dans le progiciel de gestion intégré. Environ 400 clients confient des échantillons à des laboratoires de plusieurs groupes : ils existent sous deux ou trois codes différents et reçoivent deux ou trois factures distinctes.
- **Instruments** : un même modèle d'instrument présent dans les trois groupes est relié trois fois, par trois interfaces différentes, à trois logiciels de gestion de laboratoire.
- **Portail** : le portail de l'ancien groupe SOLVÉRIC est mis à disposition par un accord de transition qui prend fin le 30 juin 2028.

Aucun schéma technique (serveurs, réseaux) n'est fourni ni attendu ; aucun détail technique des échanges n'est attendu.

### ANNEXE 1.5 – Le projet de logiciel unique de gestion de laboratoire (note de lancement et extraits de la proposition de QUARVELIS Intégration, février 2028)

**A. Note de lancement de la présidente (1er février 2028)**

- **Objectif** : un seul logiciel de gestion de laboratoire pour les neuf laboratoires d'ici fin 2030, avant la fin de la maintenance du logiciel de 2008 (31 décembre 2030).
- **L'intégrateur** : j'ai retenu QUARVELIS Intégration, qui distribue et met en place un progiciel de gestion de laboratoire du marché ; aucun autre prestataire n'est consulté. Le contrat doit être signé en avril 2028.
- **Ce qui n'existe pas encore** : aucun cahier des charges n'a été validé par les laboratoires (l'intégrateur propose de le rédiger lui-même « à partir de ses modèles ») ; aucun comité de pilotage n'est constitué ; aucun plan qualité n'est prévu.

**B. Extraits de la proposition de QUARVELIS Intégration**

- **Prix** : forfait global, payé pour moitié à la signature et pour moitié à la mise en service.
- **Réalisation** : le paramétrage du progiciel et les développements spécifiques demandés par les laboratoires sont réalisés par QUARVELIS Intégration.
- **Instruments** : QUARVELIS Intégration développe les interfaces avec les quelque 400 instruments connectés, d'une trentaine de fabricants différents.
- **Bascule** : « les neuf laboratoires basculent en une fois, un même week-end de septembre 2030 ; les trois anciens logiciels sont arrêtés le lundi suivant ».
- **Recette** : réalisée par les consultants de QUARVELIS Intégration, qui remettent un procès-verbal à VELMORANE Analyses.
- **Accès** : pendant le projet puis la maintenance, les consultants accèdent à distance, en permanence, aux serveurs de production, par un compte commun à toute l'équipe ; pour les tests, une copie complète des bases de production (clients, contacts, échantillons, résultats) est installée dans l'environnement de l'intégrateur.
- **Documentation** : livrée à la fin du projet.
- **Maintenance** : corrective et évolutive, assurée par QUARVELIS Intégration seule, après la mise en service.
- La proposition ne contient aucune clause sur la reprise des données des trois anciens logiciels ni sur la propriété des paramétrages et des développements spécifiques.

**C. Note de Mme Solène VERDALIAC, directrice qualité**

« Chaque méthode accréditée devra être vérifiée sur le nouveau logiciel avant que le laboratoire puisse émettre des résultats sous accréditation : environ 300 méthodes pour les neuf laboratoires. Les vérifier toutes en un week-end est impossible. Et je ne sais pas qui, chez nous, validera les paramétrages des calculs de résultats. »

**D. Échelles d'évaluation des risques retenues par la direction**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | rare | mineure : gêne interne, sans effet sur les clients |
| 2 | possible | significative : retards limités et rattrapables |
| 3 | probable | grave : rapports retardés pour de nombreux clients, surcoût important |
| 4 | quasi certaine | critique : résultats faux ou non émis, accréditation ou confiance des clients mise en jeu |

Criticité d'un risque (lecture de la matrice, sans calcul) :

| Gravité \ Probabilité | 1 – rare | 2 – possible | 3 – probable | 4 – quasi certaine |
|---|---|---|---|---|
| 4 – critique | modérée | élevée | critique | critique |
| 3 – grave | modérée | élevée | élevée | critique |
| 2 – significative | faible | modérée | modérée | élevée |
| 1 – mineure | faible | faible | faible | modérée |

Aucune méthode de projet n'est à choisir, aucun planning détaillé ni aucun chiffrage du projet n'est attendu, et aucune exigence d'accréditation n'est à analyser.

### ANNEXE 1.6 – La base partagée des modes opératoires (note de Mme Solène VERDALIAC, directrice qualité, février 2028)

- **Ce qui a été fait** : en mars 2027, la direction qualité a mis en ligne une base partagée des modes opératoires, qui remplace les classeurs papier des laboratoires historiques. Elle contient environ 1 500 modes opératoires, rédigés ou révisés par la direction qualité, à Montrévoz.
- **Ce qui reste à faire** : les quatre laboratoires rachetés travaillent encore avec leurs propres modes opératoires (environ 600), dans leurs classeurs. Ils doivent adopter progressivement les modes opératoires harmonisés du groupe.
- **L'usage** : en 2027, 70 % des consultations de la base ont été faites depuis le siège, à Montrévoz, 25 % depuis les quatre autres laboratoires historiques et 5 % depuis les laboratoires rachetés, qui emploient pourtant 150 des quelque 500 techniciens du groupe.
- **Le terrain** : en zone d'analyse, les techniciens partagent un poste pour une dizaine de personnes ; ils portent des gants et enchaînent les séries d'analyses. Beaucoup impriment un mode opératoire et le gardent près de l'instrument, sans savoir s'il a été révisé depuis.
- **Les experts** : dans chaque laboratoire, deux ou trois techniciens expérimentés sont reconnus par leurs collègues, qui les consultent oralement plutôt que la base.
- **Témoignage d'une technicienne d'un laboratoire racheté au groupe SOLVÉRIC** : « Nos méthodes sont accréditées depuis quinze ans. Personne ne nous a demandé notre avis sur celles de Montrévoz, et on ne nous a jamais montré la base. »

La gestion des compétences n'est pas à traiter et aucun choix d'outil n'est attendu.

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Planification stratégique du système d'information | notion de cours | le schéma directeur planifie l'évolution du SI sur trois à cinq ans à partir de la stratégie (diagnostic, orientations, cible, portefeuille de projets priorisé, moyens, pilotage) ; une feuille de route glissante planifie à court terme et se révise à intervalles fixes ; le portefeuille de projets s'arbitre par la valeur, le risque, les dépendances et les moyens |
| Relations entre la DSI, la direction générale et les métiers | notion de cours | une DSI « fournisseur » répond aux demandes et rend compte de ses coûts ; une DSI « partenaire » construit les solutions avec les métiers, participe aux décisions stratégiques et rend compte de la valeur produite ; instances de gouvernance et interlocuteurs désignés |
| Cartographie du système d'information | notion de cours | vue fonctionnelle (fonctions et informations, indépendamment des logiciels), vue applicative (applications et flux), vue technique (infrastructures) ; décisions sur chaque application : conserver, faire évoluer, remplacer, retirer |
| Contrat avec un intégrateur | notions de cours (principes) | engagements sur un périmètre et un cahier des charges, recette prononcée par le client, paiement par étapes ; données du client ; propriété des développements ; documentation ; réversibilité ; confidentialité et sécurité des accès ; ITIL, référentiel de gestion des services informatiques |
| Pilotage d'un projet | notion de cours | sponsor, maîtrise d'ouvrage et utilisateurs clés, maîtrise d'œuvre ; comité de pilotage et comité de projet ; plan qualité (organisation, revues, tests, critères d'acceptation) ; bascule en une fois, progressive ou en parallèle, avec plan de retour arrière |
| Risques d'un projet | notion de cours | identifier, évaluer (probabilité et gravité sur une échelle donnée), traiter (éviter, réduire, transférer, accepter), suivre ; risques de maintenance (corrective, évolutive), d'évolutivité et de sécurité |
| Appropriation d'un dispositif de connaissances | notion de cours | la gestion des connaissances ne se réduit pas à un outil documentaire ; leviers : sens, participation, intégration au travail quotidien, relais de proximité, reconnaissance ; ADKAR (Prosci) : conscience, désir, connaissance, capacité, renforcement |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des préleveurs et des salariés sont protégées ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement (instructions, sécurité, confidentialité, sort des données en fin de contrat) |

### Travail à faire

VELMORANE Analyses a grandi par des rachats plus vite que son système d'information : plus de plan depuis 2022, une DSI jugée comme un centre de coûts, trois logiciels de gestion de laboratoire et des ressaisies partout, un projet de logiciel unique lancé sans pilotage et une base des modes opératoires que les laboratoires rachetés n'utilisent pas. Mme VARGNOLLE vous demande de planifier, de cartographier et de conduire l'évolution du système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – La planification du système d'information et la priorisation des projets (3,5 points)**

a) Après avoir précisé ce qu'est une démarche de planification stratégique du système d'information, comparez, à partir de l'annexe 1.2, les deux démarches en discussion (schéma directeur sur quatre ans, feuille de route glissante) au regard des attentes du fonds, des craintes de la direction des opérations et de la croissance par rachats, puis recommandez-en une.

b) Classez les six projets candidats à l'aide de la grille fournie, puis justifiez le choix des trois premiers. Aucun calcul, aucune analyse stratégique des rachats et aucun chiffrage ne sont attendus.

**1.2 – La place de la DSI auprès de la direction et des laboratoires (1 point)**

Après avoir distingué une DSI « fournisseur » d'une DSI « partenaire » des métiers, analysez, à partir de l'annexe 1.3, deux causes de la perception de la DSI par la présidente et par les directeurs de laboratoire, puis proposez deux leviers pour faire de la DSI un partenaire des métiers. L'organisation de la DSI n'est pas à refondre.

**1.3 – La cartographie du système d'information après les rachats (2 points)**

Après avoir distingué cartographie fonctionnelle et cartographie applicative, construisez, à partir de l'annexe 1.4, la cartographie fonctionnelle et applicative du système d'information de VELMORANE Analyses (processus, applications, doublons, ressaisies), puis tirez-en trois décisions de rationalisation. Le format est libre ; aucun schéma technique n'est attendu.

**1.4 – La relation contractuelle avec l'intégrateur (1 point)**

Indiquez, à partir de l'annexe 1.5, trois dispositions à prévoir dans le contrat avec QUARVELIS Intégration avant sa signature, en justifiant chacune par un enjeu opérationnel et par un enjeu juridique. Aucune analyse juridique approfondie n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le pilotage et les risques du projet de logiciel unique (3,5 points)**

a) Proposez, à partir de l'annexe 1.5, le dispositif de pilotage du projet de logiciel unique de gestion de laboratoire, du cahier des charges au plan qualité : les étapes et leurs jalons, les instances, le rôle des laboratoires et de la direction qualité, et le mode de bascule.

b) Identifiez quatre risques du projet, dont au moins un risque de maintenance, un risque d'évolutivité et un risque de sécurité ; évaluez chacun avec les échelles de l'annexe 1.5 et proposez une mesure pour le traiter. Aucune méthode de projet n'est à choisir et aucun chiffrage du projet n'est attendu.

**1.6 – L'appropriation de la base partagée des modes opératoires (1 point)**

Après avoir précisé ce qu'est l'appropriation d'un dispositif de gestion des connaissances, proposez, à partir de l'annexe 1.6, deux leviers d'appropriation de la base partagée des modes opératoires par les techniciens des neuf laboratoires, chacun appliqué au cas. La gestion des compétences n'est pas à traiter et aucun choix d'outil n'est attendu.
