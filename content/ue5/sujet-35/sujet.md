# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 35

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | PLANIFIER, CARTOGRAPHIER ET CONDUIRE L'ÉVOLUTION DU SYSTÈME D'INFORMATION | 12 points | 54 min |
| DOSSIER 2 | ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION | 14 points | 1 h 03 |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 18 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de VELMORANE Analyses et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Planifier le système d'information après les rachats (note de la présidente, position du fonds et portefeuille de projets, janvier 2028) |
|  | Annexe 1.3 | La DSI vue par la direction (extraits du comité de direction et témoignages, janvier 2028) |
|  | Annexe 1.4 | Le système d'information après les rachats (inventaire des applications par groupe de laboratoires, février 2028) |
|  | Annexe 1.5 | Le projet de logiciel unique de gestion de laboratoire (note de lancement et extraits de la proposition de QUARVELIS Intégration, février 2028) |
|  | Annexe 1.6 | La base partagée des modes opératoires (note de Mme Solène VERDALIAC, directrice qualité, février 2028) |
|  | Annexe 1.7 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | L'entrepôt de données et les nouveaux besoins (note de Mme Armelle CORVESANT, responsable des données à la DSI, et demandes des clients, février 2028) |
|  | Annexe 2.2 | Les délais de rendu des résultats (extrait des données et tableau de bord actuel, février 2028) |
|  | Annexe 2.3 | Les données d'analyse (note de M. Hervé LAMBRUSSEAU, délégué à la protection des données, et de Mme Solène VERDALIAC, directrice qualité, février 2028) |
|  | Annexe 2.4 | Le tableau de bord du SI et la charte du fonds (extrait de la charte d'ARDESCAL Partenaires et état du suivi, février 2028) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'intégrité des résultats (extraits de la lettre de mission de l'auditrice interne et premiers éléments, janvier 2028) |
|  | Annexe 3.2 | Des rapports d'essais infalsifiables ? (proposition d'EMPRÉVIA et note de M. Mathieu BRACQUENEL, directeur commercial, janvier 2028) |
|  | Annexe 3.3 | Le scénario de rançongiciel et l'outil d'IA (compte rendu de l'exercice sur table du mardi 25 janvier 2028 et proposition de KALVÉDIS) |
|  | Annexe 3.4 | La politique de sécurité de 2021 (extraits et état de son application, note de M. Yann DORVALEC, responsable de l'exploitation à la DSI, janvier 2028) |
|  | Annexe 3.5 | Durabilité : le fonds, les clients et le SI (note de Mme Lucie FORNAVELLE, responsable RSE, février 2028) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – PLANIFIER, CARTOGRAPHIER ET CONDUIRE L'ÉVOLUTION DU SYSTÈME D'INFORMATION (12 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (14 points)

### ANNEXE 2.1 – L'entrepôt de données et les nouveaux besoins (note de Mme Armelle CORVESANT, responsable des données à la DSI, et demandes des clients, février 2028)

**A. L'entrepôt de données aujourd'hui**

- **Ce qu'il contient** : construit en 2019, l'entrepôt de données réunit les échantillons, les résultats validés et les clients des cinq laboratoires historiques. Il est alimenté chaque nuit par le seul logiciel de gestion de laboratoire de ces laboratoires. Les quatre laboratoires rachetés, qui ont traité environ 500 000 des 1,4 million d'échantillons de 2027, en sont absents : leurs chiffres arrivent une fois par mois, dans des tableurs.
- **Le chargement** : chaque nuit, l'entrepôt est vidé puis rechargé en totalité, depuis 2019. Le chargement durait deux heures en 2019 ; il en dure sept en 2027. Lancé à 23 h, il s'achève vers 6 h ; trois fois en janvier 2028, il n'était pas terminé à 8 h, quand les laboratoires et la direction commerciale consultent leurs tableaux.
- **Les sites des clients** : un même site de prélèvement d'un client (une usine, un captage, une station de traitement) est décrit différemment d'un laboratoire à l'autre : nom saisi librement, adresse ou code interne du client.
- **Les données brutes des instruments** : les courbes, les spectres et les images des boîtes de culture produits par les quelque 400 instruments connectés sont conservés sur les disques locaux de chaque laboratoire : environ 60 To, dont la moitié d'images, et environ 10 To de plus chaque année. Le nom des fichiers porte tantôt le numéro de l'échantillon, tantôt seulement la date et l'instrument. Ces données ne sont jamais réutilisées.

**B. Trois nouveaux besoins**

| Demandeur | Besoin | Ce que permet l'entrepôt actuel |
|---|---|---|
| Un groupe laitier client (40 sites de production, suivis par des laboratoires historiques et par des laboratoires rachetés) | les tendances de ses résultats de microbiologie, site par site, sur cinq ans | un historique depuis 2019 pour les seuls laboratoires historiques ; des sites décrits différemment selon les laboratoires |
| Un industriel des plats cuisinés client | être alerté dans l'heure quand un résultat validé dépasse, pour un contaminant, le seuil fixé dans son contrat | des données disponibles le lendemain matin, au mieux ; le client découvre aujourd'hui le dépassement en lisant son rapport |
| L'équipe de microbiologie de Montrévoz | réutiliser les images des boîtes de culture pour un projet d'intelligence artificielle de comptage des colonies | aucune donnée brute dans l'entrepôt |

**C. Les échanges de résultats**

- **Avec les clients** : les rapports d'essais sont remis en PDF. Les industriels de l'agroalimentaire et les exploitants de réseaux d'eau ressaisissent les résultats dans leurs propres systèmes ; le groupe laitier y consacre l'équivalent de deux personnes à temps plein et a signalé une dizaine d'erreurs de recopie en 2027. Ce groupe et un exploitant de réseaux d'eau demandent à recevoir leurs résultats par une API ; des clients plus petits demandent « au moins un fichier que l'on puisse ouvrir dans un tableur ». D'un laboratoire à l'autre, un même paramètre analysé porte un libellé et une unité différents.
- **Avec les instruments** : les quelque 400 instruments connectés, d'une trentaine de fabricants, produisent chacun leurs résultats dans un fichier au format propre à son fabricant. Chaque liaison entre un modèle d'instrument et un logiciel de gestion de laboratoire est une interface particulière : environ 150 interfaces sont à maintenir, et chaque nouvelle version du logiciel d'un instrument en rend quelques-unes inutilisables.

Aucun détail technique des échanges, aucun schéma technique et aucun nom de logiciel ne sont attendus.

### ANNEXE 2.2 – Les délais de rendu des résultats (extrait des données et tableau de bord actuel, février 2028)

**A. Comment chaque laboratoire calcule le délai de rendu**

| Laboratoires | Point de départ | Point d'arrivée | Unité |
|---|---|---|---|
| Laboratoires historiques (A, à Montrévoz, et B à E) | enregistrement de l'échantillon dans le logiciel | validation du rapport d'essais | jours ouvrés |
| Laboratoires rachetés au groupe SOLVÉRIC (F, G et H) | réception de l'échantillon | mise à disposition du rapport au client | jours calendaires |
| Laboratoire racheté en 2027 (I) | réception de l'échantillon | mise à disposition du rapport au client | jours ouvrés |

Dans les laboratoires historiques, les échantillons reçus le vendredi après-midi ou le samedi ne sont enregistrés que le lundi.

**B. Qualité des données des délais (extraction de l'année 2027, neuf laboratoires)**

- **Horodatages manquants** : pour 8 % des échantillons, la date de réception n'est pas renseignée (échantillons déposés de nuit dans la boîte de dépôt ou remis par un transporteur) ; dans les laboratoires qui calculent le délai à partir de la réception, ils sont écartés du calcul sans que personne en soit averti.
- **Doublons** : 3 % des lignes sont des réanalyses (confirmation d'un résultat positif, nouvel essai après un incident) qui portent le même numéro d'échantillon ; chaque ligne est comptée comme un échantillon distinct, avec son propre délai.

**C. Extrait des données de janvier 2028 (six lignes)**

| N° d'échantillon | Laboratoire | Famille d'analyses | Reçu le | Enregistré le | Validé le | Rapport mis à disposition le | Délai calculé par le laboratoire |
|---|---|---|---|---|---|---|---|
| 28-A-01245 | A | microbiologie | vendredi 7 janvier, 16 h | lundi 10 janvier | mercredi 12 janvier | mercredi 12 janvier | 2 jours ouvrés |
| 28-A-01245 | A | microbiologie (réanalyse) | vendredi 7 janvier, 16 h | lundi 10 janvier | vendredi 14 janvier | vendredi 14 janvier | 4 jours ouvrés |
| 28-C-00877 | C | allergènes | jeudi 6 janvier | jeudi 6 janvier | lundi 10 janvier | lundi 10 janvier | 2 jours ouvrés |
| 28-F-00310 | F | contaminants | mardi 4 janvier | mardi 4 janvier | lundi 10 janvier | mardi 11 janvier | 7 jours calendaires |
| 28-F-00311 | F | eaux | — | mercredi 5 janvier | jeudi 6 janvier | jeudi 6 janvier | non calculé |
| 28-I-00052 | I | sols | lundi 3 janvier | mardi 4 janvier | lundi 17 janvier | mardi 18 janvier | 11 jours ouvrés |

**D. Le tableau de bord graphique actuel (diffusé chaque mois au comité de direction et aux directeurs de laboratoire)**

1. **« Échantillons par famille d'analyses »** : un camembert à douze parts, de 31 % à 1 % ; sept parts font moins de 3 % chacune et leurs couleurs sont voisines.
2. **« Délai moyen par groupe de laboratoires, janvier 2028 »** : deux barres, 3,1 jours pour les laboratoires historiques et 3,4 jours pour les laboratoires rachetés ; l'axe des ordonnées commence à 3,0 jours, si bien que la barre des laboratoires rachetés paraît quatre fois plus haute que l'autre.
3. **« Délai moyen de rendu »** : un seul chiffre pour les neuf laboratoires, 3,2 jours en 2027, affiché en vert à côté de l'objectif « moins de 5 jours ».
4. **« Évolution mensuelle des délais en 2027 »** : neuf courbes de couleurs différentes, sans légende ni unité.

**E. Ce que l'on sait par ailleurs**

- Le délai promis au client dépend de l'analyse : de 2 à 3 jours ouvrés pour la plupart des analyses de microbiologie et d'allergènes, de 5 à 10 jours ouvrés pour les contaminants et les sols.
- Un sondage de la DSI, sur les échantillons de janvier 2028 des laboratoires A et F dont toutes les dates sont renseignées, mesuré en jours calendaires de la réception à la mise à disposition du rapport : 70 % des rapports rendus en trois jours ou moins, 18 % entre quatre et sept jours, 12 % au-delà de sept jours. Ces derniers sont surtout des analyses de contaminants confiées à un autre laboratoire du groupe et des échantillons reçus le vendredi.
- Les réclamations des clients pour retard sont passées d'environ 300 en 2026 à environ 600 en 2027.
- **M. Didier CAMPERNOT, directeur des opérations des laboratoires** : « Le tableau dit que tout va bien : 3,2 jours pour un objectif de 5. Les clients, eux, se plaignent. Je veux savoir où et pourquoi nous sommes en retard. »
- **Les publics** : le comité de direction, chaque mois ; les neuf directeurs de laboratoire, chaque jour ; les clients, sur le portail, qui demandent « où en est mon échantillon ? ».

Aucun calcul statistique et aucun nom de logiciel ne sont attendus.

### ANNEXE 2.3 – Les données d'analyse (note de M. Hervé LAMBRUSSEAU, délégué à la protection des données, et de Mme Solène VERDALIAC, directrice qualité, février 2028)

**A. Les données et leur conservation**

| Données | Où elles se trouvent | Conservation aujourd'hui | Durée exigée |
|---|---|---|---|
| Résultats validés et rapports d'essais | trois logiciels de gestion de laboratoire ; portail (PDF) | tout, depuis 2008 dans le logiciel des laboratoires historiques et depuis leur mise en service dans les deux autres | cinq ans au moins, pour l'accréditation, selon la direction qualité ; dix ans pour environ 300 clients dont le contrat le prévoit |
| Données brutes des instruments (courbes, spectres, images de boîtes de culture) | disques locaux des laboratoires | tout, sans limite, « au cas où » : environ 60 To | cinq ans au moins, avec le résultat auquel elles se rapportent |
| Informations sur les échantillons (client, site et date de prélèvement, nature, conditions de transport) | logiciels de gestion de laboratoire | aucune règle | la même durée que le résultat |
| Contacts des clients (nom, fonction, téléphone, adresse électronique) | logiciels de gestion de laboratoire, progiciels, portail | aucune règle : environ 9 000 contacts, dont une partie a quitté l'entreprise cliente | aucune durée fixée |
| Préleveurs (nom, téléphone, signature sur la fiche de prélèvement) | fiches de prélèvement numérisées, logiciels de gestion de laboratoire | aucune règle | aucune durée fixée |

**B. Constats**

- **Aucune règle d'archivage ni de suppression** : rien n'est jamais archivé ni supprimé ; les sauvegardes copient chaque semaine l'ensemble des données, anciennes comprises.
- **Aucun propriétaire** : chaque laboratoire gère ses données comme il l'entend. Quand un client demande ses résultats de 2018, ou quand l'équipe de microbiologie veut réutiliser les images des boîtes de culture, personne ne sait qui peut l'autoriser.
- **Des définitions différentes** : la « date du résultat » est la date de l'analyse dans les laboratoires historiques et la date de validation dans les laboratoires rachetés ; un résultat inférieur au seuil de quantification est écrit « < LQ », « 0 » ou « non détecté » selon les laboratoires.
- **Les données personnelles** se limitent aux contacts des clients, aux préleveurs et aux salariés (identifiant du technicien qui a réalisé l'analyse ou validé le résultat). Les laboratoires n'effectuent aucune analyse médicale : aucune donnée de santé n'est traitée.

Aucune analyse juridique et aucune exigence d'accréditation ne sont à analyser.

### ANNEXE 2.4 – Le tableau de bord du SI et la charte du fonds (extrait de la charte d'ARDESCAL Partenaires et état du suivi, février 2028)

**A. Extrait de la charte d'investissement responsable d'ARDESCAL Partenaires (2025)**

« Chaque semestre, les sociétés du portefeuille présentent à leur comité stratégique des indicateurs environnementaux, sociaux et de gouvernance, chacun avec sa valeur, sa cible et sa tendance. Pour le numérique, nous attendons au moins : la consommation d'énergie et la durée d'usage des équipements ; la cybersécurité (sensibilisation des salariés, incidents) ; l'accessibilité des services numériques offerts aux clients ; la gouvernance éthique des usages de l'intelligence artificielle (inventaire des usages, validation par une instance désignée). »

Le premier tableau est attendu au comité stratégique de juillet 2028.

**B. Ce que la DSI suit aujourd'hui**

| Ce qui est suivi | Comment |
|---|---|
| Dépenses du système d'information | une fois par an, à la clôture de l'exercice, par nature (personnel, licences, matériel, prestations) : environ 5,5 M€ en 2027, soit environ 6 % du chiffre d'affaires et environ 4 € par échantillon traité |
| Demandes d'assistance | nombre de tickets reçus chaque mois : environ 14 000 en 2027 |

Ce qui n'est pas suivi :
- **la disponibilité des trois logiciels de gestion de laboratoire** : en 2027, le logiciel des laboratoires historiques s'est arrêté trois fois pendant les heures d'ouverture des laboratoires, dont neuf heures un lundi de mars ; les échantillons ont alors été enregistrés sur papier ;
- **le délai de mise à disposition des rapports** : dans les laboratoires historiques, les rapports validés sont publiés sur le portail par un transfert toutes les heures, de 7 h à 18 h ; selon un sondage de janvier 2028, 75 % des rapports y sont disponibles dans l'heure qui suit leur validation, et ceux validés après 18 h n'y apparaissent que le lendemain matin ;
- **les risques** : les incidents de sécurité ne sont pas recensés ; 30 % des salariés, tous au siège, ont suivi une sensibilisation à la cybersécurité depuis 2025 ;
- **l'environnement** : la salle informatique du siège consomme environ 400 MWh par an (compteur dédié) ; les postes de travail sont remplacés tous les quatre ans ; ni la consommation des postes ni celle des instruments ne sont mesurées ;
- **l'accessibilité** : le portail clients n'a jamais été évalué ; deux clients ont signalé qu'un de leurs salariés malvoyants ne pouvait pas l'utiliser ;
- **l'intelligence artificielle** : aucun inventaire de ses usages n'existe ; plusieurs services en utilisent sans que personne les ait validés.

**C. La demande de Mme Hélène VARGNOLLE, présidente**

« Je veux un seul tableau de bord du système d'information, que je présenterai chaque mois au comité de direction et chaque semestre au comité stratégique, où siège le fonds : ce que le système d'information apporte aux laboratoires et aux clients, ce qu'il coûte, les risques qu'il nous fait courir, et ce que le fonds attend de nous. Une page, douze indicateurs au plus. »

Aucune analyse d'écarts, aucun coût complet et aucun calcul exigeant une calculatrice ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des préleveurs et des salariés sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le délégué à la protection des données conseille l'organisme et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : la gouvernance des données y est au centre de onze domaines (dont l'architecture, l'intégration et l'interopérabilité, les données de référence, les métadonnées, la qualité) ; il décrit les rôles de propriétaire et d'intendant des données |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Tableau de bord du SI | tableau de bord prospectif appliqué aux systèmes d'information (*IT Balanced Scorecard*), Van Grembergen, 2001 | modèle théorique qui transpose le tableau de bord prospectif au système d'information selon quatre perspectives : la contribution à l'entreprise, l'orientation vers les utilisateurs, l'excellence opérationnelle et l'orientation vers le futur |

### Travail à faire

Le plan « VELMORANE 2031 » veut rendre les résultats plus vite et sous une forme directement exploitable par les clients, et répondre aux attentes environnementales, sociales et de gouvernance du fonds. Or l'entrepôt de données ignore les laboratoires rachetés et ne suit plus, les clients ressaisissent leurs résultats, les délais de rendu sont mesurés de trois façons et mal représentés, les données d'analyse n'ont ni règle de conservation ni propriétaire, et la DSI ne suit que son budget et ses tickets. Mme VARGNOLLE vous demande d'organiser, d'analyser et de gouverner les données et de piloter la performance du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – L'architecture des données et l'interopérabilité des résultats (4 points)**

a) Après avoir défini l'entrepôt de données, appréciez, à partir de l'annexe 2.1, l'entrepôt actuel au regard des trois nouveaux besoins, puis proposez l'évolution de l'architecture orientée données de VELMORANE Analyses, en justifiant chacune de ses composantes, et présentez-en deux limites. Aucun modèle de données, aucune requête et aucun choix de produit ne sont attendus.

b) Après avoir précisé ce qu'est l'interopérabilité, proposez l'organisation des échanges de résultats, d'une part avec les clients, d'autre part avec les instruments, en vous appuyant sur les standards d'interopérabilité (API, formats ouverts et normalisés) et sans omettre leur dimension organisationnelle. Aucun détail technique des échanges n'est attendu.

**2.2 – Les délais de rendu des résultats (4 points)**

a) Décrivez, à partir de l'annexe 2.2, la chaîne de traitement des données des délais de rendu, de la collecte à la restitution, en indiquant comment chacun des trois défauts relevés (définitions différentes, horodatages manquants, doublons) est traité.

b) Critiquez les quatre graphiques du tableau de bord actuel, puis proposez, pour chacun des trois publics (comité de direction, directeurs de laboratoire, clients), une représentation visuelle adaptée et le diagnostic qu'elle permet de formuler. Aucun calcul statistique n'est attendu.

**2.3 – Le cycle de vie et la gouvernance des données d'analyse (2 points)**

Après avoir rappelé les étapes du cycle de vie des données, proposez, à partir des annexes 2.3 et 2.5, les règles du cycle de vie des résultats d'analyse et des données brutes des instruments, de leur création à leur suppression, puis la répartition des rôles de la gouvernance de l'information (propriétaires, intendants des données, comité) en vous appuyant sur le DAMA-DMBOK. Aucune analyse juridique n'est attendue.

**2.4 – Le tableau de bord du système d'information (4 points)**

Après avoir défini le tableau de bord du système d'information, appréciez, à partir de l'annexe 2.4, le suivi actuel de la DSI, puis proposez, en vous appuyant sur l'annexe 2.5, la structure du tableau de bord destiné au comité de direction et au comité stratégique, qui équilibre performance, risques et coûts et intègre les dimensions environnementale, sociale et de gouvernance attendues par le fonds. Définissez enfin quatre indicateurs, dont au moins deux indicateurs environnementaux, sociaux ou de gouvernance, chacun par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – L'intégrité des résultats (extraits de la lettre de mission de l'auditrice interne et premiers éléments, janvier 2028)

**A. Extraits de la lettre de mission (lundi 17 janvier 2028)**

- **Mandant** : Mme Hélène VARGNOLLE, présidente. **Auditrice** : Mme Agnès MALVERDIN, auditrice interne, rattachée à la présidente, assistée d'un ingénieur de la DSI qui n'administre aucun logiciel de gestion de laboratoire.
- **Objet** : apprécier si l'intégrité des résultats d'analyse est maîtrisée dans les neuf laboratoires, de l'acquisition du résultat par l'instrument à la diffusion du rapport d'essais au client.
- **Calendrier** : travaux sur le terrain du lundi 6 mars au vendredi 28 avril 2028 ; restitution au comité de direction le lundi 15 mai 2028.
- **Limites** : la conformité aux exigences de l'accréditation n'est pas analysée ; la mission n'est pas un audit légal ; aucun test technique de sécurité n'est prévu.
- La présidente demande au directeur (à la directrice) des systèmes d'information de proposer la méthodologie de la mission avant son lancement.

**B. Le parcours d'un résultat (description de la direction qualité)**

L'instrument mesure l'échantillon et son logiciel calcule une valeur. Cette valeur rejoint le logiciel de gestion de laboratoire du laboratoire, par une liaison automatique ou par une autre voie. Un second technicien, ou le responsable du poste d'analyse, procède à la validation technique ; un cadre habilité procède ensuite à la validation finale du rapport d'essais. Le logiciel édite le rapport en PDF, qui est publié sur un portail clients, envoyé par courriel, ou les deux selon les laboratoires. Une erreur découverte après la diffusion donne lieu à une correction et à un rapport réédité.

**C. Premiers éléments recueillis par l'auditrice**

| N° | Élément |
|---|---|
| 1 | **Le signalement d'un client** : en octobre 2027, un industriel de l'agroalimentaire a reçu deux versions d'un même rapport ; le résultat du dosage d'un contaminant dans un lot de conserves avait été modifié trois jours après la validation. Le rapport réédité portait le même numéro que l'original ; ni l'auteur ni le motif de la modification n'y figuraient, et personne n'a su les retrouver. |
| 2 | **Des droits larges** : dans le logiciel de gestion de laboratoire des trois laboratoires rachetés au groupe SOLVÉRIC, 85 des 120 utilisateurs, techniciens compris, peuvent modifier un résultat validé ; le logiciel ne conserve que la dernière valeur. |
| 3 | **Une piste d'audit jamais consultée** : le logiciel des laboratoires historiques enregistre depuis 2008 chaque modification (ancienne et nouvelle valeur, auteur, date et heure) ; personne ne consulte ce journal. Il compte environ 2 000 modifications de résultats déjà validés en 2027, « pour la plupart des corrections de saisie », selon les chefs de service. |
| 4 | **Une validation par l'analyste** : dans quatre petits laboratoires, le soir et le samedi, le technicien qui a réalisé l'analyse valide lui-même le résultat ; c'est le cas d'environ 15 % des résultats de ces laboratoires en 2027. |
| 5 | **Des transferts par clé USB** : au laboratoire racheté en 2027, une douzaine d'instruments anciens, en plus de ceux qui sont reliés au logiciel de gestion de laboratoire, n'ont aucune liaison : leurs résultats sont copiés sur une clé USB puis importés ; ceux de trois autres instruments sont ressaisis à la main. |
| 6 | **Des sessions communes** : sur les postes reliés aux instruments, une seule session est ouverte pour tous les techniciens d'un poste d'analyse ; son mot de passe est affiché sur l'écran. |

### ANNEXE 3.2 – Des rapports d'essais infalsifiables ? (proposition d'EMPRÉVIA et note de M. Mathieu BRACQUENEL, directeur commercial, janvier 2028)

**A. Le constat du service clients**

- En 2027, six clients ont signalé qu'un de leurs fournisseurs leur avait transmis un rapport d'essais de VELMORANE Analyses falsifié : le PDF avait été modifié pour faire apparaître des résultats conformes à la place des résultats réels.
- Pour vérifier un rapport, un client appelle aujourd'hui le laboratoire, qui le compare à son exemplaire : environ 1 500 demandes de vérification ont été traitées en 2027.

**B. Extraits de la proposition d'EMPRÉVIA, jeune pousse créée en 2025**

- **Le principe** : à la validation finale de chaque rapport, le logiciel calcule l'empreinte numérique du fichier PDF, une courte suite de caractères propre à ce fichier : la moindre modification du fichier donne une empreinte entièrement différente. L'empreinte est inscrite, avec le numéro du rapport, l'identifiant du laboratoire, la date et l'heure, sur un registre distribué, copié sur plusieurs ordinateurs (les nœuds) qui valident ensemble chaque nouvel enregistrement.
- **La vérification** : celui qui reçoit un rapport le dépose sur une page de vérification ; la page recalcule l'empreinte et la compare à celle du registre, puis affiche « rapport authentique, enregistré le … » ou « rapport inconnu ou modifié ». Le PDF lui-même n'est jamais inscrit sur le registre.
- **Deux options** :

| | Option 1 : chaîne de blocs publique | Option 2 : registre de consortium |
|---|---|---|
| Participants | réseau public existant, ouvert à tous en lecture et en validation, validé par preuve d'enjeu | VELMORANE Analyses, trois autres laboratoires d'analyses de l'ouest de la France et EMPRÉVIA : cinq nœuds, tenus par des participants identifiés et admis par le consortium |
| Inscription | les empreintes de l'heure sont regroupées en une seule inscription toutes les heures ; les frais de chaque inscription sont réglés par EMPRÉVIA | chaque rapport est inscrit dès sa validation finale |
| Règles | fixées par la communauté du réseau public | à écrire par les membres : admission d'un nouveau laboratoire, partage des coûts, sortie d'un membre |
| Coûts pour VELMORANE Analyses | mise en place : 30 k€ ; abonnement : 20 k€ par an | mise en place : 80 k€ ; abonnement : 25 k€ par an ; un nœud à héberger et à exploiter par la DSI |

- **Une suggestion** : EMPRÉVIA propose d'inscrire aussi, à côté de l'empreinte, le nom du client, le lieu du prélèvement et le résultat principal, « pour que la page de vérification soit plus parlante ».
- **Les paiements** : VELMORANE Analyses paie EMPRÉVIA en euros ; elle ne détient ni n'acquiert aucun cryptoactif, et aucun jeton n'est émis.

**C. Note du directeur commercial**

- « Si un technicien s'est trompé de résultat, le registre certifiera-t-il un résultat faux ? »
- « Quand nous rééditons un rapport corrigé, que devient l'empreinte de l'ancien ? »
- « Nos clients ne veulent pas que leurs concurrents sachent ce qu'ils font analyser, ni où. Nos rapports portent aussi le nom et le téléphone du préleveur. »
- « Les trois autres laboratoires sont nos concurrents : qui décidera, dans le consortium ? »

Aucun développement, aucun jeton et aucune analyse juridique ne sont attendus.

### ANNEXE 3.3 – Le scénario de rançongiciel et l'outil d'IA (compte rendu de l'exercice sur table du mardi 25 janvier 2028 et proposition de KALVÉDIS)

**A. Le scénario joué par le comité de direction**

- **Un lundi, à 5 h** : un rançongiciel chiffre les serveurs de la salle informatique du siège, à Montrévoz. Les trois logiciels de gestion de laboratoire et l'entrepôt de données sont inutilisables ; la messagerie et la bureautique en nuage fonctionnent. Les instruments mesurent toujours, mais leurs résultats ne peuvent plus rejoindre les logiciels de gestion de laboratoire.
- **Ce que l'exercice a révélé** : les sauvegardes sont sur le même réseau que les serveurs et l'on ne sait pas si elles seraient touchées ; leur restauration n'a jamais été essayée ; la DSI estime le retour à la normale à deux semaines au moins. Les laboratoires historiques savent enregistrer les échantillons sur papier pendant quelques heures ; les quatre laboratoires rachetés n'ont aucune procédure de ce type.
- **L'activité** : chaque jour ouvré, les neuf laboratoires reçoivent environ 5 500 échantillons et réalisent environ 370 k€ de chiffre d'affaires.

| Type d'échantillons | Part des échantillons reçus | Délai maximal entre la réception et le début de l'analyse |
|---|---|---|
| Microbiologie des aliments | 40 % | 24 heures |
| Eaux (microbiologie et chimie) | 30 % | de 24 heures (microbiologie) à quelques jours (chimie) |
| Contaminants et allergènes des aliments | 20 % | quelques jours, au froid |
| Sols et air | 10 % | plusieurs semaines |

Un échantillon qui n'a pas été analysé dans ce délai doit être prélevé à nouveau, aux frais du laboratoire.

- **Les clients** : environ 300 industriels attendent les résultats de microbiologie pour mettre leurs lots sur le marché ; sans résultat, ils les bloquent. Les contrats de 40 grands comptes prévoient des pénalités en cas de retard de rendu.
- **Les résultats** : un résultat dont on ne peut reconstituer la traçabilité, de l'échantillon au rapport, ne peut pas être émis sous accréditation (fait donné).
- **La facturation** (les deux progiciels de gestion intégrés et l'outil propre au laboratoire racheté en 2027) dépend des logiciels de gestion de laboratoire : sans eux, aucune prestation n'est facturée.
- **Estimation de M. Gilles CASSAGNOL, directeur administratif et financier** (ordres de grandeur, cumulés depuis le début de l'arrêt) :

| Durée de l'arrêt | Prestations non facturées | Pénalités et gestes commerciaux | Coûts de reprise (prestataires, heures supplémentaires, nouveaux prélèvements) |
|---|---|---|---|
| 1 jour ouvré | environ 0,4 M€ | faibles | environ 0,1 M€ |
| 1 semaine | environ 1,8 M€ | environ 0,3 M€ | environ 0,5 M€ |
| 3 semaines | environ 5,5 M€ | environ 1,5 M€, et départ possible de grands comptes | environ 1 M€ |

Le scénario se situe en février, pendant l'établissement des comptes de l'exercice précédent. Le DAF rappelle que des prestations facturées en retard ne sont pas perdues si l'analyse a été faite et tracée.

**B. Échelle d'impact retenue par le comité de direction**

| Niveau | Processus | Continuité de service | États financiers |
|---|---|---|---|
| 1 – mineur | un processus de soutien ralenti | interruption de moins de 4 heures, sans effet sur les clients | effet de moins de 0,1 M€ |
| 2 – significatif | un processus métier ralenti dans un laboratoire | interruption de 4 heures à un jour ; quelques rapports en retard | effet de 0,1 à 1 M€ |
| 3 – grave | plusieurs processus métiers arrêtés dans plusieurs laboratoires | interruption de un à cinq jours ; nouveaux prélèvements, lots bloqués chez les clients | effet de 1 à 5 M€ ; facturation retardée de plusieurs jours |
| 4 – critique | tous les laboratoires arrêtés ou intégrité des résultats en cause | interruption de plus de cinq jours ; accréditation ou confiance des clients en jeu | effet de plus de 5 M€ ou continuité de l'exploitation en question |

**C. La proposition de KALVÉDIS, éditeur d'un outil d'intelligence artificielle**

- **Le principe** : un logiciel d'apprentissage automatique apprend, sur l'historique des résultats et des journaux des logiciels et du réseau, ce qui est habituel, puis signale ce qui s'en écarte :
  - **sur les résultats** : valeurs aberrantes au regard de l'historique du même client et du même point de prélèvement ; séries trop régulières (valeurs identiques ou recopiées) ; modifications après la validation inhabituelles par leur heure, leur auteur ou leur nombre ;
  - **sur le réseau et les comptes** : connexions à des heures ou depuis des lieux inhabituels, accès d'un prestataire non annoncé, chiffrement ou copie massive de fichiers.
- **L'essai** : pendant huit semaines, en décembre 2027 et janvier 2028, dans deux laboratoires historiques, l'outil a émis environ 400 alertes sur les résultats, dont environ 40 justifiées (parmi elles, trois modifications après validation sans motif) ; sur le réseau, il a repéré une nuit la connexion non annoncée d'un fabricant d'instruments, confirmée. L'outil signale une anomalie sans en indiquer la raison.
- **Les engagements annoncés** : « moins de 5 % de fausses alertes après six mois d'apprentissage » ; « un outil fiable à 99 % ».
- **Les conditions** : copier chez l'éditeur, dans son centre de données situé dans l'Union européenne, dix ans d'historique des résultats et des journaux ; abonnement de 90 k€ par an. L'éditeur propose aussi aux directeurs de laboratoire un tableau qui classe les techniciens selon le nombre d'alertes liées à leurs résultats.
- **Mme Solène VERDALIAC, directrice qualité** : « Personne n'est désigné pour examiner les alertes. À 400 alertes pour deux laboratoires, nous n'y arriverons pas. »
- **Un représentant des techniciens** : « Si cet outil sert à nous classer, il ne faudra pas compter sur nous. »

Aucune écriture, aucune règle comptable, aucun paramétrage d'équipement, aucun test technique de sécurité et aucun développement d'algorithme ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – La politique de sécurité de 2021 (extraits et état de son application, note de M. Yann DORVALEC, responsable de l'exploitation à la DSI, janvier 2028)

**A. Extraits de la politique de sécurité du système d'information de 2021 (dix-huit pages)**

- « La présente politique s'applique au siège et aux cinq laboratoires de VELMORANE Analyses. »
- « Les mots de passe comportent au moins douze caractères et sont changés tous les 90 jours. »
- « Les sauvegardes sont réalisées chaque nuit sur le serveur de sauvegarde du siège. »
- « Les ports USB des postes sont désactivés, sauf dérogation accordée par le service informatique. »
- « Les postes se verrouillent après dix minutes d'inactivité. »
- « La présente politique est appliquée par l'ensemble du personnel. »

La politique ne contient ni objectifs, ni analyse des risques, ni désignation de responsables, ni règles pour les prestataires, ni procédure en cas d'incident, ni date de revue.

**B. État de son application (janvier 2028)**

- **Origine** : rédigée en 2021 par le responsable informatique de l'époque avec un consultant, à partir d'un modèle, sans analyse des risques ; jamais présentée au comité de direction ; jamais revue depuis.
- **Périmètre** : jamais diffusée aux quatre laboratoires rachetés, qui emploient environ 250 salariés et appliquent encore les règles de leur ancien propriétaire, ou aucune.
- **Responsabilités** : VELMORANE Analyses n'a aucun responsable de la sécurité du système d'information ; deux administrateurs de la DSI s'occupent de la sécurité « quand ils ont le temps ». Personne ne sait qui accorde les dérogations : environ 60 % des postes des laboratoires en bénéficient, sans liste.
- **Prestataires** : une vingtaine de fabricants d'instruments et l'éditeur du logiciel de gestion de laboratoire des laboratoires historiques accèdent à distance aux postes des instruments et aux serveurs, avec des outils qu'ils ont eux-mêmes installés, sans autorisation préalable ni trace de leurs interventions ; un fabricant utilise le même mot de passe chez tous ses clients.
- **Incidents de 2027** : deux postes d'instruments infectés par la clé USB d'un technicien de maintenance ; le compte de messagerie d'un commercial piraté et utilisé pour envoyer des courriels malveillants à environ 300 clients.
- **Les demandes extérieures** : le fonds ARDESCAL Partenaires demande « une politique de sécurité à jour et pilotée », présentée chaque année au comité stratégique ; en 2027, vingt grands clients industriels ont envoyé à VELMORANE Analyses un questionnaire sur sa sécurité.

**C. Échelle d'évaluation des risques de VELMORANE Analyses**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | rare : moins d'une fois en dix ans | mineure : gêne interne, sans effet sur les clients |
| 2 | possible : une fois en trois à dix ans | significative : retards limités dans un laboratoire, réclamations isolées |
| 3 | probable : une fois en un à trois ans | grave : résultats retardés ou douteux pour de nombreux clients, données confidentielles exposées |
| 4 | fréquente : plusieurs fois par an | critique : résultats faux diffusés ou arrêt de plusieurs laboratoires pendant plusieurs jours ; accréditation ou confiance des clients en jeu |

Niveau de risque = probabilité × gravité : de 1 à 3, faible ; de 4 à 6, moyen ; 8 ou 9, élevé ; 12 ou 16, critique.

Aucun paramétrage d'équipement, aucune démarche de certification et aucun test technique de sécurité ne sont attendus ; NIS 2 n'est pas mobilisé et aucun assujettissement n'est à déterminer.

### ANNEXE 3.5 – Durabilité : le fonds, les clients et le SI (note de Mme Lucie FORNAVELLE, responsable RSE, février 2028)

**A. Ce qu'on nous demande**

- **Le fait** : VELMORANE Analyses n'est pas tenue de publier un état de durabilité.
- **Le fonds** : ARDESCAL Partenaires demande un premier rapport de durabilité établi selon la norme volontaire VSME, module de base et module complet, pour l'exercice 2027, d'ici le 30 juin 2028 : consommation d'énergie, estimation des émissions de gaz à effet de serre, déchets, effectif, accidents du travail, formation, gouvernance.
- **Les clients** : 25 clients industriels, tenus de publier un état de durabilité (fait donné), nous envoient, pour leur état de l'exercice 2027, des questionnaires sur nos propres données (énergie, émissions, sécurité). L'un d'eux, de 300 questions, demande la liste nominative de nos salariés formés à la sécurité et le détail des émissions de nos fournisseurs.
- **Nos résultats comme preuves** : douze de ces clients utilisent nos résultats d'analyse de leurs rejets et de leurs eaux pour étayer les informations sur la pollution et sur l'eau de leur propre état de durabilité. Ils nous demandent l'historique de trois ans de ces résultats, avec, pour chacun, la méthode, la date, le statut d'accréditation et les corrections éventuelles. Ces résultats leur appartiennent : ils figurent déjà dans les rapports d'essais que nous leur remettons au titre de leurs contrats d'analyse.

**B. Où sont nos données aujourd'hui**

| Données | Où elles se trouvent |
|---|---|
| Énergie | factures des neuf sites, réparties entre les deux progiciels de gestion intégrés et l'outil de facturation propre au laboratoire racheté en 2027 |
| Déchets (solvants, échantillons, consommables) | un tableur par laboratoire, tenu par le responsable de chaque site, sans définition commune |
| Effectif, accidents du travail, formation | fichiers mensuels du prestataire de paie et tableurs des responsables des ressources humaines |
| Résultats d'analyse des clients | trois logiciels de gestion de laboratoire ; corrections plus ou moins tracées selon le logiciel |

**C. Trois questions internes**

- **Inclusion** : le portail clients n'a jamais été évalué au regard d'un référentiel d'accessibilité ; une collectivité cliente demande s'il est utilisable par ses agents en situation de handicap.
- **Éthique** : l'outil d'IA de KALVÉDIS (annexe 3.3) pourrait classer les techniciens ; aucune instance ne valide aujourd'hui les usages de l'intelligence artificielle.
- **Sobriété** : les quelque 450 postes de travail du siège et des laboratoires historiques sont remplacés tous les quatre ans, par lot complet, quel que soit leur état ; dans les cinq laboratoires historiques, chaque rapport d'essais est à la fois publié sur le portail, envoyé par courriel au client et imprimé pour le classeur du laboratoire ; l'outil de KALVÉDIS copierait dix ans d'historique dans un autre centre de données.

« Le fonds attend qu'un membre du comité de direction réponde du numérique responsable. »

Aucun assujettissement n'est à déterminer ; aucun calcul d'empreinte n'est attendu et aucun chiffre d'étude nationale n'est fourni.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des préleveurs et des salariés (dont l'identifiant du technicien qui a réalisé ou validé une analyse) sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; le délégué à la protection des données conseille l'organisme et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) ; aucun système d'IA du cas n'est à classer dans une catégorie de risque |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, politique de sécurité, rôles et responsabilités, appréciation et traitement des risques, mesure de l'efficacité, revue de direction, amélioration continue ; ses mesures couvrent notamment les relations avec les fournisseurs, le contrôle des accès et la gestion des incidents |
| Gestion des risques | ISO/IEC 27005:2022 (lignes directrices de gestion des risques de sécurité de l'information) ; EBIOS Risk Manager, méthode de l'ANSSI, version 1.5 (2024) | identifier, analyser, évaluer et traiter les risques ; EBIOS Risk Manager procède en cinq ateliers, du cadrage au traitement des risques, et compte parmi les méthodes compatibles avec ISO/IEC 27005 |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Information en matière de durabilité | directive (UE) 2022/2464 (CSRD), modifiée en 2025 et par la directive (UE) 2026/470 ; règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027 | les entreprises dans le champ de la CSRD publient un état de durabilité selon les normes ESRS, fondé sur la double matérialité (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise) et couvrant sa chaîne de valeur ; les ESRS comprennent des normes transversales et des normes thématiques (environnement : climat, pollution, eau, biodiversité, ressources et économie circulaire ; social ; gouvernance) ; les informations doivent être pertinentes, fidèles, comparables, compréhensibles et vérifiables |
| Norme volontaire | règlement délégué (UE) 2026/1560, norme volontaire de reporting de durabilité pour les PME (VSME), en vigueur | norme que les entreprises qui ne sont pas tenues de publier un état de durabilité, comme VELMORANE Analyses, peuvent appliquer volontairement pour répondre aux demandes des banques, des investisseurs et des entreprises clientes ; un module de base, préalable, et un module complet ; aucun avis d'assurance n'est exigé ; pour les exercices commençant à compter du 1er janvier 2027, une entreprise tenue de publier ne peut exiger, pour son état de durabilité, d'une entreprise de sa chaîne de valeur protégée par ce plafond, ce qui est le cas de VELMORANE Analyses, d'autres informations que celles de la liste fixée par ce règlement ; l'entreprise protégée peut refuser de communiquer davantage ; le plafond ne vise pas les informations demandées à un autre titre |

### Travail à faire

Un client a reçu un résultat modifié sans trace, des rapports d'essais circulent falsifiés, l'exercice sur table d'un rançongiciel a montré que les laboratoires ne sauraient pas fonctionner sans leurs logiciels, la politique de sécurité de 2021 n'est ni appliquée ni pilotée, et le fonds comme les clients demandent des données de durabilité fiables. Mme VARGNOLLE vous demande d'auditer, de sécuriser et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La méthodologie de l'audit de l'intégrité des résultats (2 points)**

Après avoir précisé ce qu'est un audit du système d'information, présentez, à partir de l'annexe 3.1, la méthodologie de l'audit de l'intégrité des résultats demandé par la présidente : cartographiez le processus, de l'acquisition du résultat par l'instrument à la diffusion du rapport d'essais ; évaluez les risques qui pèsent sur l'intégrité des résultats à chaque étape ; proposez enfin trois contrôles internes à tester, en indiquant pour chacun comment l'auditrice le testera.

Aucune exigence d'accréditation n'est à analyser ; aucun audit légal et aucun test technique de sécurité ne sont attendus.

**3.2 – Le registre distribué des rapports d'essais (2 points)**

Après avoir défini un registre distribué, expliquez, à partir des annexes 3.2 et 3.6, le fonctionnement du dispositif proposé par EMPRÉVIA (empreinte, horodatage, réplication entre les nœuds, consensus, immuabilité). Comparez ensuite la chaîne de blocs publique et le registre de consortium pour cet usage, puis indiquez ce que le registre garantit et ce qu'il ne garantit pas.

Aucun développement, aucun jeton et aucune analyse juridique ne sont attendus.

**3.3 – Le scénario de rançongiciel et l'outil d'IA de détection (3,5 points)**

a) Après avoir précisé ce qu'est une analyse d'impact sur l'activité, conduisez, à partir de l'annexe 3.3 et de l'échelle qu'elle fournit, l'analyse d'impact du scénario de rançongiciel sur les processus, la continuité de service et les états financiers de VELMORANE Analyses, pour un arrêt d'un jour, d'une semaine et de trois semaines ; déduisez-en les activités à rétablir en priorité. (2 points)

b) Appréciez, à partir des annexes 3.3 et 3.6, les apports et les limites de l'outil d'IA proposé par KALVÉDIS pour détecter et prévenir les risques, d'une part sur les résultats, d'autre part sur le réseau, puis indiquez à quelles conditions vous le retiendriez. (1,5 point)

Aucune écriture, aucune règle comptable, aucun paramétrage d'équipement et aucun test technique de sécurité ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – La révision et le pilotage de la politique de sécurité (3,5 points)**

a) Après avoir défini une politique de sécurité du système d'information, relevez, à partir de l'annexe 3.4, trois insuffisances de la politique de 2021. Proposez ensuite sa révision fondée sur l'analyse des risques : identifiez trois risques et évaluez-les avec l'échelle de l'annexe 3.4, puis présentez les objectifs, les principes et le périmètre de la politique révisée, étendu aux laboratoires rachetés et aux accès des prestataires. (2 points)

b) Proposez le pilotage de la politique révisée : instances et responsabilités, revue, résilience organisationnelle, et deux indicateurs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe. (1,5 point)

Aucun paramétrage d'équipement, aucune démarche de certification et aucun test technique de sécurité ne sont attendus ; NIS 2 n'est pas mobilisé.

**3.5 – Des données de durabilité fiables et une gouvernance responsable du SI (3 points)**

a) Présentez, à partir des annexes 3.5 et 3.6, ce que la CSRD, les ESRS et la norme volontaire VSME impliquent en principe pour VELMORANE Analyses, qui n'est pas tenue de publier un état de durabilité mais est sollicitée par son fonds et par ses clients, puis montrez le rôle de son système d'information pour fiabiliser les données qu'elle leur transmet. (1,5 point)

b) Après avoir précisé ce qu'est une gouvernance du système d'information orientée RSE, proposez-en l'organisation pour VELMORANE Analyses, avec une mesure pour l'inclusion, une pour l'éthique et une pour la sobriété, chacune appliquée au cas. (1,5 point)

Aucun assujettissement n'est à déterminer ; aucun calcul d'empreinte et aucun chiffre d'étude nationale ne sont attendus.
