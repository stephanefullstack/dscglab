# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 85

**DOSSIER 1 – PLANIFIER LE SYSTÈME D'INFORMATION, L'ORGANISER ET PRÉSERVER LES SAVOIRS DE L'ENTREPRISE (16 points)**

Durée conseillée : 1 h 12 (16 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 29, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2028. ARCAVÈNE Ingénierie est une société coopérative de production (SCOP) constituée en société anonyme, créée en 1979 par douze ingénieurs à Brécéval, une métropole du Sud-Est. Ses salariés associés détiennent la majorité du capital et élisent le conseil d'administration. Bureau d'études spécialisé dans les structures et les ouvrages d'art, elle conçoit des ponts, des passerelles, des murs de soutènement et des structures de bâtiments, et elle inspecte et diagnostique des ouvrages existants pour des collectivités, des gestionnaires de réseaux et des promoteurs. En 2027, ARCAVÈNE a réalisé un chiffre d'affaires de 58 M€ sur 2 400 affaires et employé 480 salariés, dont 310 associés, au siège et dans neuf agences. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ARCAVÈNE 2032 », adopté par l'assemblée générale des associés en décembre 2027, fixe quatre objectifs. Le premier est de transmettre les savoirs des soixante ingénieurs seniors qui partiront à la retraite d'ici 2032. Le deuxième est de ramener de 30 % à 15 % la part des affaires dont les heures dépassent le budget. Le troisième est d'offrir aux maîtres d'ouvrage un suivi numérique de leurs ouvrages, maquettes et rapports d'inspection compris. Le quatrième est de sécuriser le système d'information et d'en réduire l'empreinte environnementale. Le système d'information s'est construit agence par agence : un progiciel de gestion des affaires commun, des logiciels de calcul et de maquette numérique, une application d'inspection sur tablette, des serveurs de fichiers dans chaque agence et de nombreux tableurs.

Vous êtes directeur (directrice) des systèmes d'information d'ARCAVÈNE depuis janvier 2028, chargé(e) de créer une direction des systèmes d'information commune au siège et aux agences. Vous rendez compte à la présidente-directrice générale, Mme Clémence ORTALIVE. Elle vous demande trois travaux : planifier le SI, l'organiser et préserver les savoirs de l'entreprise (dossier 1) ; organiser, analyser et gouverner les données des ouvrages et des affaires (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ARCAVÈNE Ingénierie et chiffres clés

ARCAVÈNE Ingénierie est une société coopérative de production (SCOP) constituée en société anonyme, créée en 1979 par douze ingénieurs à Brécéval, une métropole du Sud-Est. Les salariés associés détiennent la majorité du capital ; chaque associé dispose d'une voix à l'assemblée générale des associés, quel que soit le capital qu'il détient. Le siège est à Brécéval ; les neuf agences, désignées « agence n° 1 » à « agence n° 9 », sont implantées dans le quart sud-est du pays. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les instances**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale des associés | les 310 salariés associés, selon le principe « une personne, une voix » ; elle a adopté le plan « ARCAVÈNE 2032 » en décembre 2027 |
| Conseil d'administration | 12 membres élus par les associés |
| Présidente-directrice générale | Mme Clémence ORTALIVE, ingénieure, élue en 2024 |
| Comité de direction | la présidente-directrice générale ; Mme Hélène CASTRAVEL, directrice technique ; M. Raphaël DORSANGE, directeur des agences ; Mme Sylvie MONTRABEL, directrice administrative et financière ; M. Patrice LORVEZAN, directeur des ressources humaines ; le directeur (la directrice) des systèmes d'information, depuis janvier 2028 |

**Les métiers et les clients**

- **Conception d'ouvrages neufs** : ponts, passerelles et murs de soutènement (études, calculs, plans, maquettes numériques, suivi des travaux).
- **Inspection et diagnostic d'ouvrages existants** : visites, relevés des désordres, rapports d'inspection, diagnostics, projets de réparation.
- **Structures de bâtiments** : calcul et plans des structures de bâtiments.
- **Clients** : des collectivités, des gestionnaires de réseaux (routes, voies ferrées, voies d'eau), des promoteurs et des entreprises.

**L'activité en 2027**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires | 58 M€ |
| Répartition du chiffre d'affaires par activité | conception d'ouvrages neufs 55 % ; inspection et diagnostic d'ouvrages existants 30 % ; structures de bâtiments 15 % |
| Répartition du chiffre d'affaires par client | collectivités 50 % ; gestionnaires de réseaux 30 % ; promoteurs et entreprises 20 % |
| Affaires en cours ou terminées dans l'année | 2 400 |
| Ouvrages inspectés | 1 800 |
| Heures produites | 620 000 |
| Part des affaires dont les heures ont dépassé le budget | 30 % |

**L'effectif au 31/12/2027**

| Donnée | Valeur |
|---|---|
| Salariés | 480, dont 310 associés |
| Ingénieurs et techniciens (projeteurs compris) | 400 |
| Fonctions administratives et de support | 80, dont 12 informaticiens |
| Ingénieurs seniors qui partiront à la retraite d'ici 2032 | 60 |

**L'informatique**

- **Douze informaticiens** : huit au siège ; quatre dans les agences n° 1, n° 3, n° 5 et n° 8, rattachés aux directeurs de ces agences.
- **Un référent informatique volontaire** dans chacune des neuf agences : un ingénieur ou un technicien qui aide ses collègues en plus de son travail.
- **Dépenses du système d'information en 2027** : environ 3 M€, dont près de la moitié en licences de logiciels de calcul et de maquette numérique.

**Le système d'information en quelques lignes**

- **Gestion des affaires** : le progiciel GESTARC, commun depuis 2016 (temps passés, budgets d'heures, facturation, liaison avec la comptabilité).
- **Conception** : des logiciels de calcul de structures et de maquette numérique, sous licences, installés sur des stations graphiques ; deux serveurs de calcul au siège.
- **Inspection** : l'application OUVRASCOPE, sur tablette, développée en 2015 par un prestataire, qui produit les rapports d'inspection.
- **Documents** : un serveur de fichiers au siège et dans chaque agence (plans, notes de calcul, rapports, photos), sans gestion électronique des documents.
- **Bureautique** : messagerie et bureautique en nuage ; de nombreux tableurs d'agence.
- **Infrastructures** : une salle informatique au siège.
- Les agences ont acheté seules une partie de leurs outils.

**Le plan « ARCAVÈNE 2032 » (décembre 2027)**

1. Transmettre les savoirs des 60 ingénieurs seniors qui partiront à la retraite d'ici 2032.
2. Ramener de 30 % à 15 % la part des affaires dont les heures dépassent le budget.
3. Offrir aux maîtres d'ouvrage un suivi numérique de leurs ouvrages, maquettes et rapports d'inspection compris.
4. Sécuriser le système d'information et en réduire l'empreinte environnementale.

### ANNEXE 1.2 – Planifier et organiser le système d'information (extrait du procès-verbal du conseil d'administration, note de la présidente-directrice générale et témoignages, avril 2028)

**A. La demande du conseil d'administration (extrait du procès-verbal de la séance du 14 mars 2028)**

« Le conseil constate que le système d'information n'a jamais fait l'objet d'un plan d'ensemble. Il demande au comité de direction de lui soumettre, avant la fin de 2028, un plan du système d'information couvrant les années 2029 à 2032, relié aux objectifs d'« ARCAVÈNE 2032 » et révisable chaque année. Il souhaite que les agences et les associés soient associés à son élaboration, et que les choix qui engagent l'entreprise pour plusieurs années lui soient présentés avant toute décision. »

**B. Note de Mme Clémence ORTALIVE, présidente-directrice générale**

- **Les décisions** : aucun schéma directeur n'a jamais été établi. Les achats d'applications et d'équipements sont décidés agence par agence : en 2027, environ 15 % des dépenses du système d'information, soit environ 450 k€, ont été engagées par les agences sans avis du siège.
- **Un exemple** : en 2027, l'agence n° 6 a souscrit seule un abonnement à CHANTÉLIA, une application de suivi de chantier, alors que les agences n° 1 et n° 3 en utilisent une autre et que les six autres agences suivent leurs chantiers dans un tableur.
- **Les associés** : lors des réunions d'information de janvier 2028 dans les agences, plusieurs associés ont demandé à être consultés avant les choix qui engagent l'entreprise pour des années : l'abandon des serveurs des agences, le passage au nuage, le choix de nouveaux logiciels de calcul.
- **Les informaticiens** : les huit informaticiens du siège exploitent le progiciel GESTARC, la messagerie, le réseau et les serveurs de calcul, et répondent aux appels des agences. Les quatre informaticiens d'agence dépendent de leur directeur d'agence et ne travaillent que pour leur agence ; les cinq autres agences n'en ont pas.
- **Les référents informatiques** : ce sont des volontaires. Ils dépannent leurs collègues, installent les logiciels et transmettent les demandes au siège. Ils y consacrent en moyenne une demi-journée par semaine, prise sur leurs affaires, sans que ce temps soit prévu ni reconnu.
- **Deux besoins qui coexistent** : les ingénieurs veulent essayer vite de nouveaux outils de calcul (calcul paramétrique, programmes de vérification, outils d'IA) ; GESTARC, la facturation, la paie et la messagerie doivent rester stables et sûrs.
- **Ma demande** : une direction des systèmes d'information commune, qui garde la réactivité des agences.

**C. Témoignages**

- **M. Gilles TRÉMOLAN, directeur de l'agence n° 4** : « Une DSI centrale ? On perdra notre réactivité. Aujourd'hui, quand un client demande un outil, je l'achète dans la semaine. »
- **Mme Agnès BERVANCHE, directrice de l'agence n° 7** : « Le siège ne connaît ni nos clients ni nos chantiers. Si chaque demande doit remonter à Brécéval, nous attendrons des mois. »
- **M. Raphaël DORSANGE, directeur des agences** : « Trois outils de suivi de chantier dans une même entreprise, ce sont trois contrats, trois formations, et aucun moyen de comparer les agences. »
- **Mme Sylvie MONTRABEL, directrice administrative et financière** : « Je découvre les abonnements des agences à la réception des factures. »
- **Mme Hélène CASTRAVEL, directrice technique** : « Nos ingénieurs doivent pouvoir essayer un nouveau logiciel de calcul en quelques semaines, sur quelques affaires, sans mettre en danger GESTARC ni la facturation. »
- **Mme Laure MAZURAC, ingénieure et référente informatique de l'agence n° 2** : « Je suis ingénieure. Je passe une demi-journée par semaine à dépanner, et personne ne le sait au siège. Quand mes affaires prennent du retard, c'est à moi qu'on le reproche. »
- **Un informaticien de l'agence n° 3** : « Je dépends du directeur d'agence. Le siège m'appelle quand une panne touche tout le monde, mais je n'ai jamais vu ses projets. »
- **Un administrateur élu** : « Le conseil ne veut pas un catalogue d'achats, mais un plan sur quatre ans, que nous pourrons revoir chaque année. »

### ANNEXE 1.3 – Les applications et le projet de plateforme de maquettes partagée (inventaire établi par la DSI et note de Mme Hélène CASTRAVEL, directrice technique, avril 2028)

**A. Les grands processus d'ARCAVÈNE (note de la directrice technique)**

| Processus | Activités |
|---|---|
| Répondre à un client | recevoir la demande, chiffrer les heures, rédiger l'offre |
| Concevoir | calculer la structure, construire la maquette numérique, dessiner les plans, rédiger les notes de calcul, suivre les travaux sur le chantier |
| Inspecter et diagnostiquer | visiter l'ouvrage, relever les désordres, rédiger le rapport, proposer une réparation |
| Facturer | saisir les temps, suivre le budget d'heures de l'affaire, facturer |
| Activités de soutien | tenir la comptabilité et la paie, conserver et partager les documents, communiquer, piloter les agences |

**B. L'inventaire des applications (DSI, avril 2028)**

Les noms des applications et de leurs éditeurs sont fictifs.

| N° | Application | Fonction | Utilisateurs | Agences | Hébergement | Échanges avec d'autres applications |
|---|---|---|---|---|---|---|
| 1 | CLIENVÈLE | fichier des clients et des contacts | directeurs d'agence, chargés d'affaires | n° 1, 2 et 5 | en ligne, abonnement souscrit par l'agence n° 1 | aucun |
| 2 | Tableurs de chiffrage des offres | calcul des heures proposées et rédaction de l'offre | chargés d'affaires | toutes, un modèle par agence | serveurs de fichiers des agences | heures ressaisies dans GESTARC à la commande |
| 3 | Base des références | fiches des ouvrages déjà réalisés, jointes aux offres | chargés d'affaires | siège | serveur de fichiers du siège | aucun |
| 4 | STRATÈNE | calcul des ponts et des passerelles | ingénieurs d'ouvrages d'art | toutes | licences sur les stations graphiques ; serveurs de calcul du siège | résultats transmis à MAQUÉLIS par fichier |
| 5 | OSSAVÈRE | calcul des structures de bâtiments | ingénieurs bâtiment | n° 1, 3, 4 et 8 | licences sur les postes | aucun |
| 6 | TALUVIA | calcul des murs de soutènement | ingénieurs | n° 2, 5 et 9 | licences sur les postes | aucun |
| 7 | MAQUÉLIS | maquette numérique des ouvrages | projeteurs, ingénieurs | toutes | licences sur les stations graphiques | maquettes envoyées aux clients par le service gratuit d'envoi de fichiers (n° 25) |
| 8 | TRACÉVO | dessin des plans | projeteurs | toutes | licences sur les postes | plans tirés des maquettes de MAQUÉLIS |
| 9 | Feuilles de calcul maison | vérification des sections, ferraillage, notes de calcul | ingénieurs | toutes ; environ 200 feuilles, dans des versions différentes selon les agences | serveurs de fichiers des agences | aucun |
| 10 | Bibliothèque de détails types | détails de ferraillage et d'appareils d'appui | projeteurs | n° 1, 2 et 3 | serveur de fichiers de l'agence n° 1 | aucun |
| 11 | PILOTRAVÉE | suivi de chantier : comptes rendus, réserves, photos | ingénieurs travaux | n° 1 et 3 | en ligne, abonnement | aucun |
| 12 | CHANTÉLIA | suivi de chantier : comptes rendus, réserves, photos | ingénieurs travaux | n° 6 | en ligne, abonnement souscrit par l'agence en 2027 | aucun |
| 13 | Tableur « suivi de chantier » | suivi de chantier : comptes rendus, réserves | ingénieurs travaux | n° 2, 4, 5, 7, 8 et 9 | serveurs de fichiers des agences | aucun |
| 14 | OUVRASCOPE | inspection sur tablette et production des rapports d'inspection | inspecteurs | toutes | serveur du siège | rapports enregistrés sur les serveurs de fichiers |
| 15 | RAPTÉO | rédaction des rapports de diagnostic | ingénieurs diagnostic | n° 1, 2, 3 et 5 | licences sur les postes | aucun |
| 16 | SYNTHÉRA | rédaction des rapports de diagnostic | ingénieurs diagnostic | n° 4, 6, 7, 8 et 9 | en ligne, abonnement | aucun |
| 17 | Photothèque des inspections | photos des visites d'ouvrages | inspecteurs | toutes | serveurs de fichiers des agences | photos copiées à la main depuis les tablettes |
| 18 | MESURÈVE | traitement des mesures des capteurs posés sur des ouvrages | ingénieurs diagnostic | n° 4 et 9 | licences sur les postes | aucun |
| 19 | GESTARC | gestion des affaires : temps passés, budgets d'heures, facturation | tous les salariés | toutes | salle informatique du siège | écritures envoyées au logiciel de comptabilité (n° 21) |
| 20 | Tableurs de suivi des heures | suivi des heures par affaire | directeurs d'agence, chefs de projet | toutes | serveurs de fichiers des agences | heures recopiées depuis GESTARC |
| 21 | Logiciel de comptabilité | comptabilité générale | service comptable | siège | salle informatique du siège | reçoit les écritures de GESTARC |
| 22 | Logiciel de paie | paie | service du personnel | siège | en ligne, abonnement | aucun |
| 23 | Serveurs de fichiers | plans, notes de calcul, rapports, photos | tous les salariés | siège et neuf agences | un serveur par site | aucun lien entre les dix serveurs |
| 24 | Messagerie et bureautique | messagerie, agendas, visioconférence | tous les salariés | toutes | en nuage | annuaire des comptes des salariés |
| 25 | Service gratuit d'envoi de fichiers | envoi de maquettes et de plans volumineux aux clients | ingénieurs, projeteurs | n° 2, 3, 6 et 7 | en ligne, sans contrat | aucun |
| 26 | Intranet | notes de service de la direction | tous les salariés | toutes | salle informatique du siège | aucun |
| 27 | Wiki de l'agence n° 3 | fiches techniques rédigées par des ingénieurs | ingénieurs | n° 3 | serveur de fichiers de l'agence n° 3 | aucun |
| 28 | Tableaux de bord d'agence | chiffre d'affaires, heures, affaires en dépassement | directeurs d'agence | toutes | serveurs de fichiers des agences | chiffres recopiés depuis GESTARC |

Aucune cartographie du système d'information n'existait avant cet inventaire.

**C. Le projet de plateforme de maquettes partagée MAQUÉLIS Partage (note de la directrice technique)**

- **Aujourd'hui** : chaque maquette est enregistrée sur la station de son auteur et sur le serveur de fichiers de son agence. Quand deux agences travaillent sur un même ouvrage, elles s'envoient des copies. Les maquettes partent chez les clients et chez les entreprises de travaux par le service gratuit d'envoi de fichiers. En 2027, une entreprise de travaux a préparé le coffrage d'un tablier de pont à partir d'une version périmée de la maquette.
- **Le projet** : l'éditeur de MAQUÉLIS propose MAQUÉLIS Partage, une plateforme de maquettes numériques en nuage. Plusieurs ingénieurs et projeteurs, de plusieurs agences, y travaillent en même temps sur la même maquette ; chaque modification est enregistrée avec son auteur. Les maîtres d'ouvrage et les entreprises de travaux y accèdent avec des droits définis par ARCAVÈNE : consulter, annoter, télécharger. La métropole de Brécéval, cliente, souhaite suivre ainsi la passerelle qu'ARCAVÈNE conçoit pour elle.
- **Les conditions** : un abonnement annuel par utilisateur remplacerait les 90 licences de MAQUÉLIS achetées entre 2019 et 2024 et leur maintenance annuelle ; ces licences cesseraient d'être utilisées. Selon l'éditeur, le coût annuel de l'abonnement serait voisin des dépenses actuelles de licences de maquette, mais il serait dû chaque année tant que la plateforme est utilisée. Les maquettes et les plans des ouvrages des clients seraient hébergés par CIRRANTE, hébergeur choisi par l'éditeur. Le contrat proposé est le contrat type de l'éditeur : il limite sa responsabilité et ne dit rien du sort des maquettes à la fin de l'abonnement.
- **Une contrainte des clients** : plusieurs gestionnaires de réseaux interdisent, dans leurs contrats avec ARCAVÈNE, que les plans de leurs ouvrages soient communiqués à un tiers sans leur accord.
- **Les réactions** : un projeteur de l'agence n° 5 : « Si le client voit la maquette en cours, il verra nos erreurs avant nous. » Mme MONTRABEL : « Avec l'abonnement, nous paierons chaque année, même les années creuses ; mais nous n'aurons plus de grosses dépenses de licences d'un coup. » Un ingénieur travaux : « Sur les chantiers, le réseau est souvent faible. »

### ANNEXE 1.4 – Les savoirs qui partent (note de Mme Hélène CASTRAVEL, directrice technique, constats et témoignages, mars 2028)

**A. Les départs par domaine d'expertise**

| Domaine | Ingénieurs seniors qui partiront d'ici 2032 | Ingénieurs du domaine qui resteront, avec plus de dix ans d'expérience |
|---|---|---|
| Réparation et renforcement d'ouvrages anciens (maçonnerie, béton armé ancien) | 14 | 3 |
| Pathologies du béton et des maçonneries | 12 | 4 |
| Conception de ponts et de passerelles neufs | 18 | 40 |
| Structures de bâtiments | 10 | 25 |
| Murs de soutènement | 6 | 8 |
| **Total** | **60** | **80** |

**B. Constats de la directrice technique**

- **Des savoirs non écrits** : la lecture des fissures d'un pont en maçonnerie, le choix d'une méthode de réparation selon l'âge et l'état de l'ouvrage, les solutions qui ont tenu ou non dix ans après : rien de cela n'est écrit. Les retours d'expérience des chantiers sont discutés oralement en réunion d'agence, sans trace.
- **Des documents dispersés** : environ 1,2 million de fichiers (notes de calcul, rapports, plans, photos) sont répartis sur les dix serveurs de fichiers du siège et des agences, classés selon les habitudes de chaque agence ; aucune recherche n'est possible d'une agence à l'autre.
- **Un dossier introuvable** : Mme Françoise TERNIVAL, experte des ponts en maçonnerie de l'agence n° 5, est partie à la retraite en 2026. Ses dossiers étaient rangés sur son poste et dans un répertoire personnel du serveur de l'agence. En 2027, l'agence a dû diagnostiquer à nouveau un pont qu'elle avait étudié en 2019 : personne n'a retrouvé sa note, et le nouveau diagnostic a demandé environ 300 heures.
- **Les jeunes ingénieurs** : environ 120 ingénieurs ont moins de cinq ans d'ancienneté. Quand ils hésitent, ils appellent un senior ; les seniors les plus sollicités reçoivent plusieurs appels par semaine, d'agences différentes.
- **Un essai d'IA générative** : en février 2028, l'agence n° 2 a essayé, sur 500 de ses rapports, un outil d'IA générative qui répond en langage courant aux questions des ingénieurs et cite les rapports dont il tire sa réponse. Les ingénieurs ont apprécié la rapidité des réponses ; certaines s'appuyaient sur des rapports anciens dont les conclusions avaient été revues depuis.
- **Personne n'est chargé des contenus** : le wiki ouvert en 2022 par l'agence n° 3 compte 80 pages ; la dernière a été modifiée en 2023. Aucun salarié n'a pour mission de faire vivre les contenus techniques.

**C. Témoignages**

- **M. Henri VALCOMBE, ingénieur senior de l'agence n° 1, qui partira en 2029** : « J'ai quarante ans de ponts en maçonnerie dans la tête. Je veux bien transmettre, mais pas en écrivant des classeurs que personne ne lira. Emmenez des jeunes avec moi en inspection. »
- **Mme Odile MARSANNE, ingénieure senior de l'agence n° 4, spécialiste des pathologies du béton, qui partira en 2030** : « Chaque diagnostic est un cas particulier. Ce qui compte, c'est de savoir pourquoi on a choisi telle réparation et ce qu'elle est devenue dix ans après. »
- **Un ingénieur de l'agence n° 8, arrivé en 2025** : « Quand je bloque, j'appelle M. VALCOMBE. Le jour où il sera parti, je ne sais pas qui j'appellerai. »
- **M. Gilles TRÉMOLAN, directeur de l'agence n° 4** : « Nos rapports sont notre patrimoine, mais je ne sais jamais ce que les autres agences ont fait sur un ouvrage du même type. »

### ANNEXE 1.5 – Le projet de système de capitalisation « Mémoire des ouvrages » (note de cadrage et extraits de la proposition de BRÉMANTIS Services, avril 2028)

**A. Note de cadrage (directrice technique et DSI)**

- **Objectif** : permettre à chaque ingénieur de retrouver, en une recherche, les documents et les retours d'expérience relatifs à des ouvrages comparables, quelle que soit l'agence, et capter les savoirs des ingénieurs seniors avant leur départ.
- **Les besoins exprimés par les agences (liste sans ordre)** :
  - retrouver tous les rapports et toutes les notes de calcul d'un même ouvrage, quelle que soit l'agence qui les a produits ;
  - chercher par type d'ouvrage, matériau, désordre constaté, année de construction et agence ;
  - rédiger une fiche de retour d'expérience à la fin de chaque chantier et de chaque diagnostic, validée par un ingénieur expérimenté ;
  - savoir qui, dans l'entreprise, connaît un type d'ouvrage ou de désordre (annuaire des expertises) ;
  - consulter les documents depuis le chantier, sur tablette ;
  - voir de courtes vidéos où les seniors expliquent un diagnostic sur l'ouvrage ;
  - poser une question aux collègues des autres agences ;
  - savoir qui a rédigé et qui a validé chaque fiche ;
  - retrouver l'affaire de GESTARC à laquelle se rattache un document ;
  - poser des questions en langage courant, comme dans l'essai de l'agence n° 2.
- **Les données techniques** :
  - environ 1,2 million de fichiers, soit environ 30 To, à reprendre depuis les dix serveurs de fichiers, puis environ 60 000 nouveaux fichiers par an ;
  - 480 utilisateurs, dont environ 60 connectés en même temps aux heures de pointe ; les ingénieurs attendent une réponse à leur recherche en quelques secondes ;
  - sur les chantiers et lors des inspections, le réseau mobile est souvent faible ou absent ;
  - certains documents de clients sont confidentiels : seuls les salariés qui travaillent sur l'affaire doivent y accéder ;
  - les salariés se connectent déjà avec les comptes de la messagerie en nuage ;
  - une partie des rapports antérieurs à 2005 n'existe que sous forme de documents numérisés en image.
- **La décision** : le comité de direction a retenu en avril 2028 la proposition de BRÉMANTIS Services, intégrateur et hébergeur ; aucune procédure de choix d'un prestataire n'est à organiser. Le contrat doit être signé en septembre 2028, pour trois ans.

**B. Extraits de la proposition de BRÉMANTIS Services (mars 2028)**

| Rubrique | Texte de la proposition |
|---|---|
| Objet | « Nous intégrons une solution de gestion documentaire, un wiki et un moteur de recherche, que nous hébergeons dans nos centres de données, et nous reprenons les fichiers des dix serveurs d'ARCAVÈNE. » |
| Niveaux de service | « Nous nous engageons à offrir une disponibilité élevée et un support réactif. Les incidents sont traités dans les meilleurs délais. » |
| Responsabilité | « La responsabilité de BRÉMANTIS Services est limitée au montant d'un mois d'abonnement. Elle ne couvre pas la perte de données. » |
| Exploitation | « Nos équipes peuvent accéder aux contenus pour assurer le support. Nous pouvons confier le stockage des sauvegardes à un partenaire. » |
| Annuaire des expertises | « Les profils des ingénieurs (domaines d'expertise, ouvrages traités, photo) sont saisis dans la solution. Les données des utilisateurs nous servent à améliorer nos services. » |
| Fin du contrat | « À l'échéance, les comptes sont fermés. » |
| Suivi | « Un rapport d'activité vous est adressé sur demande. » |

La proposition ne comporte aucune autre rubrique : rien sur la confidentialité des documents des clients, aucun indicateur de suivi, aucune clause d'audit.

### ANNEXE 1.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Planification stratégique du système d'information | notion de cours | démarche qui fixe, pour plusieurs années, les orientations du système d'information, sa cible et ses projets prioritaires à partir de la stratégie de l'organisation ; elle repose sur un diagnostic, associe les parties prenantes et se révise périodiquement ; le schéma directeur en est le document de référence |
| Modèles organisationnels de la DSI | notions de cours | modèles centralisé, décentralisé, fédéral et bimodal ; un modèle organisationnel répartit les décisions, les responsabilités et les ressources entre le centre et les entités, il ne se réduit pas à un organigramme |
| Cartographies fonctionnelle et applicative | notions de cours | représentations du système d'information par fonctions et par applications, avec leurs échanges ; elles ne décrivent ni les serveurs ni le réseau |
| Application en nuage par abonnement | notion de cours | application fournie en service par un prestataire ; le client reste responsable de ses données, des accès qu'il accorde et de leurs usages ; la réversibilité est sa capacité à reprendre ses données à la fin du contrat |
| Gestion des connaissances | notions de cours | connaissances tacites et explicites ; un dispositif de gestion des connaissances identifie, formalise, organise, diffuse, fait utiliser et met à jour les connaissances ; il combine des outils, des processus, des rôles et une culture du partage et ne se réduit pas à la numérisation de documents |
| Cahier des charges | notion de cours | il exprime les besoins fonctionnels (ce que la solution doit faire) et les exigences techniques (hébergement, accès, performances, volumes, sécurité, interfaces, reprise des données, réversibilité), chacune vérifiable par un critère de recette |
| Contrat de prestation informatique | notions de cours | ses clauses essentielles portent sur la responsabilité, la confidentialité, les niveaux de service mesurables (SLA) et leurs pénalités, les données personnelles, la réversibilité et l'audit ; la gouvernance de la relation repose sur des instances de suivi, des indicateurs et une clause d'audit |
| Règlement général sur la protection des données | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les informations relatives aux salariés (profils d'expertise, comptes) sont des données personnelles ; l'entreprise qui détermine les finalités et les moyens d'un traitement en est responsable ; un prestataire qui traite des données pour son compte agit sur ses instructions, dans le cadre d'un contrat écrit |

### Travail à faire

ARCAVÈNE n'a jamais planifié son système d'information : les agences achètent seules leurs outils, l'informatique est dispersée entre le siège et quatre agences, les mêmes besoins sont couverts par plusieurs applications, et les savoirs des ingénieurs seniors partiront avec eux. Mme ORTALIVE vous demande de proposer la démarche du premier schéma directeur et le modèle de la future DSI, d'établir la cartographie du système d'information et d'éclairer le projet de plateforme de maquettes partagée, puis d'organiser la transmission des savoirs et de préparer le système de capitalisation « Mémoire des ouvrages » avec son prestataire. Vous mobiliserez pour cela les annexes 1.1 à 1.6 ainsi que vos connaissances professionnelles.

**1.1 – La démarche du premier schéma directeur (3 points)**

Après avoir défini la planification stratégique du système d'information et le schéma directeur, présentez, à partir de l'annexe 1.2, la démarche que vous proposez pour construire le premier schéma directeur d'ARCAVÈNE : ses étapes et ce que chacune produit, les acteurs associés à chacune (associés, conseil d'administration, agences, comité de direction), son horizon et sa révision. Le contenu du schéma directeur n'est pas demandé ; aucun chiffrage n'est attendu, et les pouvoirs des instances, donnés par l'énoncé, ne sont pas à analyser.

**1.2 – Le modèle organisationnel de la future DSI (3 points)**

Après avoir présenté les modèles organisationnels centralisé, décentralisé, fédéral et bimodal de la DSI, comparez-les au regard de la situation d'ARCAVÈNE décrite à l'annexe 1.2, puis recommandez le modèle de la future DSI, en précisant la place des quatre informaticiens d'agence et celle des référents informatiques. La gestion des compétences n'est pas à traiter.

**1.3 – La cartographie du système d'information et la plateforme de maquettes partagée (3,5 points)**

a) Après avoir distingué cartographie fonctionnelle et cartographie applicative, construisez, à partir de l'annexe 1.3, la cartographie fonctionnelle et applicative du système d'information d'ARCAVÈNE, sous la forme d'un tableau ou d'un schéma qui fait apparaître les domaines, les applications qui les servent et les doublons, puis tirez-en trois constats.

b) Analysez les impacts organisationnels, juridiques et comptables du projet de plateforme MAQUÉLIS Partage, à raison de deux impacts pour chacune de ces trois natures. Les impacts juridiques et comptables sont attendus au niveau des enjeux : aucune règle comptable ni aucune analyse juridique n'est demandée.

**1.4 – La transmission des savoirs des ingénieurs seniors (3 points)**

a) Après avoir distingué connaissances tacites et connaissances explicites, proposez, à partir de l'annexe 1.4, une stratégie de gestion des connaissances face aux départs des ingénieurs seniors : les savoirs à préserver en priorité, en justifiant ce choix, et les modes de transmission adaptés.

b) Présentez l'architecture fonctionnelle du système de capitalisation « Mémoire des ouvrages » : ses fonctions et, pour chacune, les outils qui la servent.

c) Proposez la gouvernance de ce système : quatre rôles et leurs responsabilités, et deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. La gestion des compétences n'est pas à traiter.

**1.5 – Le cahier des charges de « Mémoire des ouvrages » et la relation avec BRÉMANTIS Services (3,5 points)**

a) Présentez le plan du cahier des charges fonctionnel et technique de « Mémoire des ouvrages », puis formulez, à partir de l'annexe 1.5, deux exigences fonctionnelles et deux exigences techniques, chacune vérifiable.

b) Relevez dans la proposition de BRÉMANTIS Services quatre points à sécuriser au regard du cadre juridique (responsabilité, confidentialité, niveaux de service, données personnelles des ingénieurs) et indiquez pour chacun ce que le contrat devra prévoir. Aucune analyse juridique approfondie ni aucune rédaction de clause n'est attendue.

c) Proposez la gouvernance de la relation avec BRÉMANTIS Services : les instances, deux indicateurs de suivi, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et le contenu d'une clause d'audit. Aucune procédure de choix d'un prestataire n'est à organiser.
