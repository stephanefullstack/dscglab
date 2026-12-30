# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 142

**DOSSIER 1 – ORIENTER, PILOTER ET ORGANISER LE SYSTÈME D'INFORMATION DE LA CHAMBRE (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 48, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2029. La CCI Arvelonne-Tréfanges est une chambre de commerce et d'industrie territoriale, établissement public dont l'assemblée générale réunit 40 chefs d'entreprise élus. Elle est née le 1er janvier 2022 de la fusion de deux chambres voisines, celle d'Arvelonne, une ville moyenne du nord-ouest de la France où se trouve son siège, et celle de Tréfanges, où elle conserve un campus et une antenne. Son territoire compte 46 000 entreprises du commerce, de l'industrie et des services. La chambre exerce trois métiers : l'appui aux entreprises (création et transmission, développement international et délivrance des documents pour l'export, transitions écologique et numérique), avec 9 500 entreprises accompagnées en 2028 ; la formation, avec une école de commerce et de gestion de 1 100 étudiants, un centre de formation d'apprentis (CFA) de 1 400 apprentis et 6 000 stagiaires de formation continue par an ; la gestion du parc des expositions et du centre des congrès d'Arvelonne, qui accueillent 120 manifestations et 350 000 visiteurs par an. En 2028, ses ressources ont atteint 64 M€, dont 34 M€ pour la formation, 12 M€ pour le parc des expositions et le centre des congrès, 7 M€ de prestations aux entreprises, 9 M€ de ressource fiscale affectée et 2 M€ d'autres produits. La chambre emploie 480 collaborateurs permanents (160 dans la formation, 120 dans l'appui aux entreprises, dont 38 conseillers d'entreprise, 70 au parc des expositions et au centre des congrès, 130 dans les fonctions support) et fait appel à 260 intervenants vacataires. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le projet de mandature « Entreprendre 2031 », adopté par l'assemblée générale en 2027, fixe quatre objectifs : offrir aux entreprises un guichet unique sur tout le territoire ; former aux métiers que recherchent les entreprises locales ; accompagner la transition écologique et numérique des PME ; maîtriser les coûts et sécuriser les services après la fusion. La direction des systèmes d'information, de 22 personnes, gère un système d'information encore marqué par la fusion : deux logiciels de gestion de la relation avec les entreprises, un par ancienne chambre ; deux logiciels de gestion de la formation (inscriptions, plannings, contrats d'apprentissage, facturation), dont le remplacement par un logiciel unique est en cours ; un portail Internet unique depuis 2024, avec des services en ligne (inscriptions, demandes de documents pour l'export) ; une plateforme de formation à distance ; un logiciel de gestion des manifestations et de la billetterie du parc des expositions ; un progiciel de gestion commun depuis 2023 pour la comptabilité, les achats et la paie. L'hébergement, le centre de services et la gestion des postes de travail sont confiés à une entreprise de services du numérique (ESN) par un contrat d'infogérance. Les dépenses du système d'information se sont élevées à environ 3,6 M€ en 2028.

Vous êtes le directeur (la directrice) de la performance et du numérique de la chambre, recruté(e) en septembre 2028 après dix ans dans un cabinet d'audit et de conseil, et rattaché(e) à la directrice générale, Mme Corinne VALMESSAC. Le président, M. Gérald TRAMBERT, dirigeant d'une PME de mécanique de précision, est élu par l'assemblée générale ; le directeur des systèmes d'information, M. Kévin ORDALIER, vous est rattaché. La directrice générale vous confie trois travaux : orienter, piloter et organiser le système d'information de la chambre (dossier 1) ; modéliser, traiter et valoriser les données et analyser les coûts du SI (dossier 2) ; évaluer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de la CCI Arvelonne-Tréfanges et chiffres clés

La CCI Arvelonne-Tréfanges est une chambre de commerce et d'industrie territoriale, établissement public né le 1er janvier 2022 de la fusion de la chambre d'Arvelonne et de celle de Tréfanges, deux chambres voisines. Son siège est à Arvelonne, ville moyenne du nord-ouest de la France ; elle conserve un campus et une antenne à Tréfanges, ville du même territoire. Son assemblée générale réunit 40 chefs d'entreprise élus ; elle a élu président M. Gérald TRAMBERT, dirigeant d'une PME de mécanique de précision. La directrice générale, Mme Corinne VALMESSAC, dirige les services de la chambre. Le directeur (la directrice) de la performance et du numérique, recruté(e) en septembre 2028, lui est rattaché(e) ; M. Kévin ORDALIER, directeur des systèmes d'information, est rattaché au directeur (à la directrice) de la performance et du numérique. Mme Laurence BRAQUENEL dirige l'appui aux entreprises, M. Olivier PELTRIAUX la formation, et M. Julien MARSANGIER le parc des expositions et le centre des congrès. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**La chambre en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Territoire | 46 000 entreprises du commerce, de l'industrie et des services |
| Appui aux entreprises | création et transmission, développement international et délivrance des documents pour l'export, transitions écologique et numérique ; 9 500 entreprises accompagnées ; 38 conseillers d'entreprise, répartis entre Arvelonne et Tréfanges |
| Formation | école de commerce et de gestion : 1 100 étudiants ; centre de formation d'apprentis (CFA) : 1 400 apprentis ; formation continue : 6 000 stagiaires par an ; deux campus, à Arvelonne et à Tréfanges |
| Parc des expositions et centre des congrès d'Arvelonne | 120 manifestations et 350 000 visiteurs par an |
| Ressources | 64 M€ : formation 34 M€ ; parc des expositions et centre des congrès 12 M€ ; prestations aux entreprises 7 M€ ; ressource fiscale affectée 9 M€ ; autres produits 2 M€ |
| Collaborateurs permanents | 480 : formation 160 ; appui aux entreprises 120, dont 38 conseillers d'entreprise ; parc des expositions et centre des congrès 70 ; fonctions support 130, dont les 22 personnes de la direction des systèmes d'information (DSI) |
| Intervenants vacataires | 260 |
| Dépenses du système d'information | environ 3,6 M€ |

**Le système d'information en quelques lignes**

- **Relation avec les entreprises** : le logiciel A, hérité de l'ancienne chambre d'Arvelonne, et le logiciel B, hérité de l'ancienne chambre de Tréfanges, chacun avec son propre fichier des entreprises.
- **Gestion de la formation** (inscriptions, plannings, contrats d'apprentissage, facturation) : le logiciel C au campus d'Arvelonne et le logiciel D au campus de Tréfanges ; leur remplacement par un logiciel unique de gestion de la formation est en cours.
- **Autres applications** : un portail Internet unique depuis 2024, avec des services en ligne (inscriptions, demandes de documents pour l'export) ; une plateforme de formation à distance ; un logiciel de gestion des manifestations et de la billetterie du parc des expositions ; un progiciel de gestion commun depuis 2023 pour la comptabilité, les achats et la paie.
- **Exploitation** : l'hébergement, le centre de services et la gestion des postes de travail sont confiés à une entreprise de services du numérique, l'ESN infogérante, par un contrat d'infogérance.

**Le projet de mandature « Entreprendre 2031 » (adopté par l'assemblée générale en 2027)**

1. Offrir aux entreprises un guichet unique sur tout le territoire.
2. Former aux métiers que recherchent les entreprises locales.
3. Accompagner la transition écologique et numérique des PME.
4. Maîtriser les coûts et sécuriser les services après la fusion.

### ANNEXE 1.2 – Le système d'information trois ans après la fusion (note de M. Kévin ORDALIER et demandes des directions, mai 2029)

**A. Constats de la DSI**

- **Des fonctions en double** : deux logiciels de relation avec les entreprises (A et B), deux logiciels de gestion de la formation (C et D), et deux hébergements, hérités des deux anciennes chambres, que l'ESN infogérante exploite séparément.
- **Deux fichiers des entreprises** : 28 000 fiches d'entreprises dans le logiciel A, 20 000 dans le logiciel B ; environ 6 000 entreprises figurent dans les deux, souvent avec des coordonnées ou des dirigeants différents ; personne n'est chargé de les tenir à jour.
- **Un portail qui renvoie vers deux outils** : une demande d'accompagnement déposée sur le portail est envoyée par courriel au site compétent selon le code postal de l'entreprise, puis ressaisie dans le logiciel A ou dans le logiciel B ; une inscription à une formation est ressaisie dans le logiciel C ou dans le logiciel D.
- **Une DSI absorbée par l'exploitation** : en 2028, environ 70 % du temps des 22 personnes de la DSI est allé à l'exploitation, au support et à la maintenance des applications en double, 20 % aux projets et 10 % au pilotage.
- **Aucune vision d'ensemble** : le dernier schéma directeur, celui de l'ancienne chambre d'Arvelonne, couvrait les années 2017 à 2020 ; depuis la fusion, chaque direction lance ses projets au fil des budgets, et le comité de direction n'a jamais arbitré entre eux.
- **Une capacité limitée** : avec son effectif actuel, la DSI peut mener au plus deux grands projets en même temps, et un seul projet moyen à côté. Un grand projet mobilise une équipe pendant douze mois environ, un projet moyen pendant six mois environ.

**B. Les neuf projets demandés**

| N° | Projet | Demandé par | Taille | Prérequis | Échéance ou état |
|---|---|---|---|---|---|
| P1 | Logiciel unique de gestion de la formation, qui remplace les logiciels C et D | direction de la formation | grand | — | lancé en 2028 ; bascule prévue en juillet 2029, stabilisation jusqu'à la fin de 2029 (annexe 1.6) |
| P2 | Référentiel unique des entreprises : un seul fichier des entreprises et de leurs dirigeants, partagé par toutes les applications | DSI | grand | — | « dès que possible » |
| P3 | Logiciel unique de relation avec les entreprises, qui remplace les logiciels A et B | direction de l'appui aux entreprises | grand | P2 et P8 terminés | demandé pour 2029 |
| P4 | Assistant conversationnel d'orientation des porteurs de projet sur le portail (annexe 1.4) | direction de l'appui aux entreprises | moyen | P3 terminé | demandé pour 2029 |
| P5 | Nouveau logiciel de gestion des manifestations et de la billetterie | direction du parc des expositions | grand | — | l'éditeur du logiciel actuel cessera de le maintenir à la fin de 2032 |
| P6 | Plateforme de données de durabilité proposée aux PME du territoire | direction de l'appui aux entreprises | moyen | P2 terminé | demandé pour 2030 |
| P7 | Capteurs de fréquentation dans les halls du parc des expositions (annexe 1.4) | direction du parc des expositions | moyen | P8 terminé | demandé pour 2029 |
| P8 | Plateforme d'échanges entre les applications | DSI | moyen | — | — |
| P9 | Préparation de l'échéance du contrat d'infogérance : renouvellement ou changement de prestataire, reprise de l'hébergement (annexe 1.5) | DSI | grand | — | contrat échu le 31 décembre 2030 |

**C. Ce qu'ils en disent**

- **Mme Laurence BRAQUENEL, directrice de l'appui aux entreprises** : « Nos entreprises ne comprennent pas pourquoi l'antenne de Tréfanges ignore ce qu'elles ont fait avec Arvelonne. Le logiciel unique de relation et l'assistant d'orientation, c'est maintenant. »
- **M. Julien MARSANGIER, directeur du parc des expositions et du centre des congrès** : « Les capteurs, c'est un petit projet : on peut le faire tout de suite. »
- **M. Kévin ORDALIER** : « Chaque direction croit que son projet passe en premier. Nous n'avons ni l'effectif ni les fondations pour tout faire en même temps. »
- **Mme Corinne VALMESSAC** : « Je veux un document que le bureau puisse adopter à l'automne : où nous allons, dans quel ordre et pourquoi. »

Aucun chiffrage du projet n'est fourni ni attendu, et aucun calcul de rentabilité n'est demandé.

### ANNEXE 1.3 – Le reporting de la DSI et les attentes des élus (extrait du reporting mensuel de mai 2029 et propos recueillis, mai et juin 2029)

**A. Le reporting mensuel de la DSI**

Chaque mois, la DSI remet au comité de direction (la directrice générale et six directeurs) un document de 30 pages qui présente 25 indicateurs techniques, établis pour la plupart à partir des rapports de l'ESN infogérante. Il ne comporte ni cible ni commentaire. Le bureau de la chambre (le président et sept élus) ne l'a jamais reçu.

| Indicateur (extrait) | Avril 2029 | Mai 2029 |
|---|---|---|
| Disponibilité des serveurs | 99,8 % | 99,9 % |
| Tickets ouverts au centre de services | 410 | 430 |
| Tickets clos | 400 | 425 |
| Espace disque occupé | 73 % | 74 % |
| Sauvegardes réussies | 99 % | 98 % |
| Courriels indésirables bloqués | 58 000 | 61 000 |
| … et 19 autres indicateurs du même type | | |

**B. Ce qu'attendent les élus et la directrice générale**

- **M. Patrick SORGUEIL, trésorier** : « On me dit que le système d'information coûte environ 3,6 M€. Je veux savoir chaque trimestre ce que nous gardons des doublons de la fusion et quand ils disparaîtront. »
- **Mme Nadia DORVANCHE, vice-présidente chargée de la formation** : « Un apprenti qui attend son planning, une entreprise qui attend sa facture : voilà ce que je veux voir, pas l'espace disque. »
- **M. Yann VERDALLOU, élu référent pour les transitions** : « Nous demandons aux PME de faire durer leurs équipements et de rendre leurs sites accessibles à tous. Montrons que nous le faisons nous-mêmes. »
- **Mme Corinne VALMESSAC** : « Je veux savoir si nos projets avancent comme prévu, et si nos collaborateurs et nos vacataires savent se protéger. »

**C. Ce que la DSI sait mesurer (juin 2029)**

| Attente | Mesure disponible | Source actuelle | Valeur 2028 | Cible proposée par la directrice générale |
|---|---|---|---|---|
| Coûts et doublons (trésorier) | fonctions assurées par deux applications ou par deux hébergements | inventaire des applications de la DSI | 3 (relation avec les entreprises, gestion de la formation, hébergement) | aucune fin 2031 |
| Coûts (trésorier) | dépenses du SI rapportées aux ressources de la chambre | suivi budgétaire de la DSI | environ 5,6 % | 5 % au plus en 2032 |
| Services aux apprenants et aux entreprises (vice-présidente) | apprenants satisfaits des services en ligne (inscription, planning, documents) | enquête annuelle de la formation (environ 2 000 réponses) | 60 % | 80 % en 2031 |
| Services aux apprenants et aux entreprises (vice-présidente) | délai moyen de traitement d'une inscription déposée sur le portail | relevé manuel des campus | 8 jours ouvrés | 2 jours ouvrés en 2031 |
| Empreinte du SI (élu référent) | équipements numériques réformés remis en réemploi | bordereaux de reprise des équipements | 40 sur 400, soit 10 % | 50 % en 2031 |
| Accessibilité (élu référent) | services en ligne du portail conformes aux règles d'accessibilité retenues par la chambre | revue de la DSI | 3 sur 12 | 12 sur 12 en 2031 |
| Projets (directrice générale) | jalons des projets du SI tenus à la date prévue | comptes rendus des comités de projet | 4 sur 10, soit 40 % | 80 % en 2030 |
| Sécurité (directrice générale) | collaborateurs et vacataires ayant suivi dans l'année la sensibilisation à la sécurité | registre des formations | 30 % | 90 % en 2030 |

Aucun calcul d'émissions, aucun chiffre d'empreinte et aucune analyse des coûts par activité ne sont demandés ; aucune règle de gouvernance des établissements publics n'est à analyser.

### ANNEXE 1.4 – L'architecture héritée et deux projets (note de M. Kévin ORDALIER, mai 2029)

**A. Les applications et leurs échanges**

| Application | Utilisée par | Données des entreprises et des personnes | Échanges avec les autres applications |
|---|---|---|---|
| Logiciel A (relation avec les entreprises, ancienne chambre d'Arvelonne) | conseillers d'Arvelonne | 28 000 fiches d'entreprises et leurs accompagnements | demandes du portail reçues par courriel et ressaisies ; prestations facturées ressaisies dans le progiciel commun |
| Logiciel B (relation avec les entreprises, ancienne chambre de Tréfanges) | conseillers de Tréfanges | 20 000 fiches d'entreprises et leurs accompagnements | idem |
| Logiciels C et D (gestion de la formation, un par campus) | services de la formation des deux campus | apprenants, entreprises d'accueil des apprentis, contrats d'apprentissage | inscriptions du portail ressaisies ; factures transmises chaque mois au progiciel commun par fichier ; listes d'apprenants envoyées à la plateforme de formation à distance |
| Logiciel unique de gestion de la formation (en recette) | remplacera les logiciels C et D | apprenants, entreprises, contrats | liaisons avec le portail, le progiciel commun et la plateforme de formation à distance prévues « après la bascule » |
| Portail Internet (2024) | entreprises, porteurs de projet, apprenants | formulaires en ligne | aucun lien automatique : les demandes partent par courriel |
| Service en ligne des documents pour l'export | entreprises exportatrices, agents de la chambre | fichier propre des entreprises exportatrices | aucun lien avec les logiciels A et B |
| Logiciel de gestion des manifestations et de la billetterie | équipes du parc des expositions | exposants et visiteurs | ventes transmises chaque mois au progiciel commun par fichier ; exposants extraits par tableur pour la prospection des conseillers |
| Plateforme de formation à distance | apprenants, formateurs | comptes des apprenants | comptes créés à la main à partir des listes des campus |
| Progiciel de gestion commun (2023) | fonctions support | clients et fournisseurs | fichiers mensuels et ressaisies |
| Tableurs | toutes les directions | extractions des autres applications | le rapport d'activité trimestriel aux élus est construit à partir de quatre extractions rapprochées à la main |

**B. Constats**

- Aucune cartographie du système d'information n'a été établie depuis la fusion ; le tableau ci-dessus est le premier inventaire commun.
- Une même entreprise peut figurer dans quatre fichiers ou plus (logiciel A ou B, parfois les deux, service des documents pour l'export, billetterie, progiciel commun, et logiciel C ou D si elle accueille des apprentis), sous des noms et des coordonnées différents.
- Chaque liaison est construite au cas par cas entre deux applications, par fichier, par courriel ou par tableur ; les ressaisies occupent environ quatre personnes à temps plein dans les directions.

**C. Deux projets portés par les directions**

1. **Un assistant conversationnel d'IA générative sur le portail**, demandé par Mme Laurence BRAQUENEL et proposé par un fournisseur spécialisé, sous forme d'abonnement, hébergé hors de la chambre : il répondrait aux questions des porteurs de projet (création, reprise, export, aides) et les orienterait vers le bon dispositif et le bon conseiller. Il s'appuierait sur les fiches pratiques des conseillers. Lors d'un essai sur 50 questions réelles, il en a bien orienté 35 ; pour les autres, il a renvoyé vers un dispositif que la chambre ne propose plus depuis la fusion, ou donné deux réponses différentes à la même question posée autrement. Le fournisseur propose que l'assistant recueille le nom, le téléphone et le projet du visiteur, et les envoie « par courriel au site compétent ».
2. **Des capteurs de fréquentation dans les halls du parc des expositions**, demandés par M. Julien MARSANGIER : des capteurs de comptage, aux entrées et dans les six halls, qui ne filment pas et n'identifient personne ; ils donneraient l'occupation de chaque hall en temps réel, pour respecter les jauges de sécurité, et les chiffres de fréquentation remis aux organisateurs de manifestations. Le fournisseur propose de conserver les données sur sa propre plateforme en ligne, accessible par abonnement, sans lien avec la billetterie ; les capteurs seraient reliés au réseau du parc.

Aucun schéma technique, aucun modèle de données et aucun détail technique des échanges ne sont fournis ni attendus ; aucun produit n'est à choisir.

### ANNEXE 1.5 – Le contrat d'infogérance (extraits du contrat et du reporting de l'ESN infogérante, constats de M. Kévin ORDALIER, mai 2029)

**A. Extraits du contrat, signé en 2025**

| Élément | Contenu |
|---|---|
| Durée | cinq ans, du 1er janvier 2026 au 31 décembre 2030 |
| Périmètre | hébergement des applications dans les deux salles héritées des anciennes chambres ; centre de services (support des collaborateurs et des intervenants vacataires) ; gestion des postes de travail |
| Disponibilité | 99,5 % par mois pour les applications hébergées |
| Reporting | rapport mensuel établi par l'ESN à partir de son outil de suivi des incidents |
| Pénalités | dues si le taux mensuel de respect des engagements, mesuré dans le rapport, est inférieur à 95 % |
| Suivi | comité de suivi trimestriel |
| Audit | « La chambre peut faire auditer la prestation une fois par an, par un auditeur de son choix, avec un préavis d'un mois. » |
| Fin du contrat | « L'ESN apportera son concours à la réversibilité dans des conditions à définir d'un commun accord. » |

| Priorité | Définition | Délai de prise en charge | Délai de résolution |
|---|---|---|---|
| 1 | service essentiel interrompu (portail, gestion de la formation, billetterie un jour de manifestation, messagerie) | 30 minutes | 4 heures ouvrées |
| 2 | service dégradé ou utilisateur bloqué | 2 heures ouvrées | 1 jour ouvré |
| 3 | gêne sans blocage, demande courante | 1 jour ouvré | 5 jours ouvrés |

**B. Le reporting de l'ESN pour 2028**

Le rapport annuel de l'ESN affiche un taux de respect des délais de résolution de **97 %**. Les incidents classés « en attente du client » sont exclus du calcul. Le technicien de l'ESN les classe ainsi, par exemple, quand l'utilisateur ne répond pas ou que son poste n'est pas accessible ; aucune durée maximale de ce classement n'est fixée. Le rapport ne dit pas si les incidents exclus ont été résolus dans le délai.

| Priorité | Incidents | dont classés « en attente du client », exclus du calcul | Incidents retenus par l'ESN | dont résolus dans le délai |
|---|---|---|---|---|
| 1 | 100 | 40 | 60 | 54 |
| 2 | 900 | 220 | 680 | 650 |
| 3 | 4 000 | 740 | 3 260 | 3 176 |
| **Total** | **5 000** | **1 000** | **4 000** | **3 880, soit 97 % des incidents retenus** |

**C. Constats**

- Le comité de suivi ne s'est réuni qu'une fois, en mars 2026.
- Le rapport est établi par l'ESN seule ; la chambre n'a aucun accès à l'outil de suivi des incidents.
- Aucune pénalité n'a jamais été due : le taux affiché est toujours resté au-dessus de 95 %.
- La clause d'audit n'a jamais été utilisée.
- La chambre ne détient ni inventaire à jour de ce que l'ESN héberge (applications, données, sauvegardes), ni documentation d'exploitation ; les comptes d'administration des serveurs sont détenus par l'ESN seule.
- Les directions se plaignent : « le portail est tombé deux fois pendant les inscriptions de mai ».
- L'échéance du 31 décembre 2030 est à dix-huit mois ; la chambre devra décider avant la fin de 2029 de renouveler le contrat ou de changer de prestataire (projet P9, annexe 1.2).

Aucune analyse juridique du contrat n'est attendue, aucune procédure de choix d'un prestataire n'est à organiser, et les coûts de l'infogérance ne sont pas à analyser.

### ANNEXE 1.6 – La recette du logiciel unique de gestion de la formation (compte rendu de la revue de projet du 14 juin 2029)

**A. Le projet**

Le logiciel unique de gestion de la formation, un progiciel en ligne d'un éditeur spécialisé, remplacera les logiciels C et D des deux campus. La bascule est prévue en juillet 2029, pour que la rentrée de septembre (enregistrement de 1 400 contrats d'apprentissage, inscriptions de l'école et de la formation continue, premières factures) se fasse sur le nouveau logiciel. Le plan qualité du projet, validé en 2028, prévoit une recette fonctionnelle par huit utilisateurs clés, quatre par campus, conclue par un procès-verbal ; il ne fixe aucun critère d'acceptation chiffré. Les contrats de maintenance des logiciels C et D peuvent être prolongés jusqu'au 31 décembre 2029.

**B. Le plan de tests de l'éditeur**

Chaque fonction a été testée isolément, sur des données fictives : créer un apprenant, un contrat, une séance de planning, une facture. Aucun scénario ne suit un dossier de l'inscription à la facture, aucun test ne porte sur les volumes de la rentrée, et les liaisons avec les autres applications n'ont pas été testées.

**C. Les anomalies ouvertes au 14 juin 2029**

Gravité : **bloquante** (l'opération ne peut pas être réalisée, sans solution de contournement) ; **majeure** (un contournement existe, mais il est lourd) ; **mineure** (gêne sans conséquence sur l'opération).

| Domaine | Bloquantes | Majeures | Mineures | Total |
|---|---|---|---|---|
| Inscriptions et dossiers des apprenants | 0 | 4 | 16 | 20 |
| Plannings | 0 | 6 | 14 | 20 |
| Contrats d'apprentissage | 2 | 6 | 2 | 10 |
| Facturation aux entreprises et aux financeurs | 3 | 8 | 4 | 15 |
| Reprise des données | 1 | 6 | 8 | 15 |
| **Total** | **6** | **30** | **44** | **80** |

70 autres anomalies ont été corrigées depuis le début de la recette, en avril 2029.

**D. Ce qui n'a pas été testé**

- L'enregistrement des contrats d'apprentissage de la rentrée : 50 contrats ont été saisis en recette, pour 1 400 attendus en septembre.
- La facturation aux financeurs des contrats d'apprentissage et aux entreprises de la formation continue : aucun cycle complet, jusqu'à la transmission des factures au progiciel commun.
- La reprise des historiques des deux campus : seul un échantillon du campus d'Arvelonne a été repris ; les données du logiciel D, à Tréfanges, n'ont pas encore été extraites.
- Les liaisons avec le portail, le progiciel commun et la plateforme de formation à distance.

**E. Participants et positions**

- Deux des huit utilisateurs clés prévus ont participé à la recette, tous deux du campus d'Arvelonne ; les autres étaient pris par les examens et les jurys de mai et de juin.
- **L'éditeur** : « Les anomalies bloquantes seront corrigées avant le 30 juin ; les majeures, après la bascule. »
- **M. Olivier PELTRIAUX, directeur de la formation** : « Nous basculons en juillet coûte que coûte : je ne veux pas d'une rentrée de plus sur deux logiciels. »
- **M. Kévin ORDALIER** : « Si la facturation ne fonctionne pas en septembre, ce sont les ressources de la formation qui s'arrêtent. »

Aucun chiffrage du projet n'est fourni ni attendu, aucune règle de l'apprentissage ou de son financement n'est à analyser, et la méthode de projet n'est pas à choisir.

### ANNEXE 1.7 – Les savoirs des conseillers d'entreprise (note de Mme Laurence BRAQUENEL, directrice de l'appui aux entreprises, mai 2029)

**A. Constats**

- **Une même question, des réponses différentes** : en 2028, une enquête par visites mystère a posé la même question, sur la reprise d'un commerce, à six conseillers, trois par site ; elle a obtenu quatre réponses différentes, dont deux renvoyaient à un dispositif supprimé.
- **L'export dans deux têtes** : la connaissance des démarches de l'export et des documents pour l'export est concentrée sur deux conseillers d'Arvelonne ; les conseillers de Tréfanges leur transmettent toutes les questions ; l'un des deux part à la retraite en 2030.
- **Des départs annoncés** : huit des 38 conseillers partiront à la retraite d'ici 2031, dont les plus anciens des deux sites.
- **Des fiches dispersées** : environ 600 fiches pratiques (dispositifs, démarches, modèles de courrier) sont réparties entre les dossiers partagés des deux anciennes chambres et les courriels des conseillers ; personne ne sait lesquelles sont à jour, et les deux sites ont souvent chacun leur fiche sur le même sujet.
- **Des nouveaux formés « sur le tas »** : les six conseillers recrutés depuis 2027 ont appris en suivant un collègue pendant quelques semaines.
- **Aucun temps pour capitaliser** : les objectifs des conseillers portent sur le nombre d'entreprises accompagnées ; rédiger une fiche ou répondre à un collègue « ne compte pas ».

**B. Témoignages**

- **Un conseiller chargé de l'export, à Arvelonne** : « Mes collègues de Tréfanges me posent les mêmes questions plusieurs fois par semaine. Ce que je sais n'est écrit nulle part. »
- **Une conseillère recrutée en 2028, à Tréfanges** : « Je cherche d'abord dans mes courriels, puis j'appelle Arvelonne. Je ne sais jamais si la fiche que je trouve est encore valable. »
- **Mme Laurence BRAQUENEL** : « Le guichet unique d'« Entreprendre 2031 », c'est d'abord la même réponse, juste, partout. »

La gestion des compétences n'est pas à traiter, et aucun choix d'un produit n'est attendu.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Schéma directeur du système d'information | notion de cours | document qui planifie, sur trois à cinq ans et à partir de la stratégie de l'organisation, l'évolution de son système d'information : diagnostic de l'existant, orientations, cible, portefeuille de projets ordonnancé, moyens en ordre de grandeur, pilotage et révision annuelle ; le plan d'un projet organise seulement les tâches, les délais et les ressources de ce projet |
| Tableau de bord du système d'information | IT Balanced Scorecard (Van Grembergen, 2001), modèle théorique | le tableau de bord équilibré appliqué au système d'information le juge sous plusieurs angles à la fois (contribution à l'organisation, utilisateurs, fonctionnement, préparation de l'avenir) ; les dimensions environnementale, sociale et de gouvernance y sont intégrées et reliées aux autres axes ; chaque indicateur a une formule, une source, une fréquence et une cible |
| Gouvernance du système d'information | COBIT 2019 (ISACA), référentiel de gouvernance et de management | la direction évalue les besoins, oriente les choix et surveille les résultats ; le management planifie, construit, exécute et surveille les activités |
| Gestion des services et relation avec un prestataire | ITIL 4 (PeopleCert), référentiel de bonnes pratiques de gestion des services ; notion de cours | engagements de niveau de service mesurables, avec une méthode de mesure connue des deux parties ; instances de suivi ; clause d'audit ; réversibilité : capacité du client à reprendre ses données et ses services, en interne ou chez un autre prestataire, sans rupture ; le client reste responsable de ce qu'il confie |
| Urbanisation du système d'information | notion de cours | découpage du système d'information en zones, quartiers et îlots peu dépendants les uns des autres, qui échangent par une zone d'échange commune ; chaque fonction n'est assurée qu'une fois et chaque donnée de référence a un seul propriétaire ; c'est une démarche au service de la stratégie, et non un inventaire technique |
| Plan qualité et plan de tests | notion de cours | le plan qualité, validé par le client, fixe l'organisation, les responsabilités, les tests, la recette, le traitement des anomalies et les critères d'acceptation ; le plan de tests enchaîne tests unitaires, tests d'intégration, recette fonctionnelle par les utilisateurs et recette technique (volumes, performances, exploitation) ; la revue de projet est un point de contrôle formel qui décide de la suite |
| Gestion des connaissances | notion de cours | les connaissances tacites tiennent aux personnes, les connaissances explicites sont formalisées ; une stratégie de gestion des connaissances combine outils, processus et culture, avec des rôles, des règles de validation et de mise à jour, des indicateurs et des leviers d'appropriation ; elle est distincte de la gestion des compétences |
| IA générative | notion de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), en vigueur, application échelonnée | modèle qui produit des contenus nouveaux, plausibles mais non garantis exacts ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA) |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des dirigeants et des salariés des entreprises, des porteurs de projet, des apprenants, des exposants et des visiteurs, des collaborateurs et des vacataires sont protégées |

### Travail à faire

Trois ans après la fusion, le système d'information de la CCI Arvelonne-Tréfanges garde ses doublons, et neuf projets se disputent une DSI absorbée par l'exploitation ; les élus ne reçoivent aucun reporting, et celui du comité de direction n'aligne que des indicateurs techniques ; l'architecture héritée multiplie les ressaisies, au moment où les directions veulent un assistant d'IA générative et des capteurs ; l'ESN infogérante se contrôle elle-même à dix-huit mois de l'échéance de son contrat ; le logiciel unique de gestion de la formation doit basculer avant la rentrée ; les savoirs des conseillers d'entreprise restent dans quelques têtes. Mme Corinne VALMESSAC vous demande d'orienter, de piloter et d'organiser le système d'information de la chambre. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – Le schéma directeur du système d'information 2029-2032 (3 points)**

Après avoir présenté la démarche et le contenu d'un schéma directeur du système d'information, en le distinguant du plan d'un projet, élaborez, à partir de l'annexe 1.2, le schéma directeur de la chambre pour 2029-2032 : quatre constats du diagnostic, une vision cible, trois axes rattachés chacun à un objectif d'« Entreprendre 2031 », et une feuille de route en trois étapes qui place les neuf projets en respectant leurs prérequis et la capacité de la DSI. Aucun chiffrage du projet ni aucun calcul de rentabilité ne sont demandés.

**1.2 – Le tableau de bord du système d'information pour le bureau et le comité de direction (2,5 points)**

Après avoir présenté les principes d'un tableau de bord du système d'information à quatre axes qui intègre les dimensions environnementale, sociale et de gouvernance, relevez, à partir de l'annexe 1.3, trois défauts du reporting actuel de la DSI. Proposez ensuite le tableau de bord destiné au bureau et au comité de direction : ses quatre axes, dont un axe de durabilité, et un indicateur par axe, avec sa valeur de 2028 et sa cible ; précisez deux de ces indicateurs, dont celui de l'axe de durabilité, par leur formule, leur source, leur fréquence, leur cible et leur axe. Aucun calcul d'émissions et aucune analyse des coûts par activité ne sont demandés.

**1.3 – L'architecture héritée et l'architecture cible (2 points)**

Après avoir présenté les principes d'évaluation d'une architecture et ceux de l'urbanisation, évaluez, à partir de l'annexe 1.4, l'architecture héritée de la fusion en relevant trois faiblesses. Proposez ensuite une architecture cible urbanisée, qui comprend un référentiel unique des entreprises et une plateforme d'échanges, et situez-y l'assistant d'orientation et les capteurs de fréquentation, en posant une condition d'intégration pour chacun. Aucun schéma technique, aucun modèle de données et aucun détail technique des échanges ne sont demandés.

**1.4 – La gouvernance du contrat d'infogérance (2 points)**

Après avoir présenté les leviers de gouvernance de la relation avec un prestataire, analysez, à partir de l'annexe 1.5, le reporting de l'ESN infogérante, en recalculant son taux de respect des délais de résolution avec les incidents exclus. Proposez ensuite les instances de suivi, trois indicateurs de suivi, dont un précisé par sa formule, sa source, sa fréquence, sa cible et son axe, l'usage que la chambre doit faire de la clause d'audit, et le contenu du plan de sortie à préparer à dix-huit mois de l'échéance. Aucune analyse juridique du contrat n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – La recette du logiciel unique de gestion de la formation (1,5 point)**

Après avoir présenté le rôle du plan qualité et du plan de tests d'un projet (recette fonctionnelle et technique, critères d'acceptation, revue de projet), proposez, à partir de l'annexe 1.6, trois critères d'acceptation de la mise en production et trois tests manquants, puis prenez position, de façon argumentée, sur la bascule prévue en juillet 2029. Aucun chiffrage du projet n'est demandé.

**1.6 – Les connaissances des conseillers d'entreprise (2 points)**

Après avoir présenté les composantes d'une stratégie de gestion des connaissances soutenue par le système d'information, proposez, à partir de l'annexe 1.7, celle de la direction de l'appui aux entreprises : deux objectifs reliés à « Entreprendre 2031 », sa gouvernance (rôles), un indicateur de pilotage précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et trois leviers d'appropriation. La gestion des compétences n'est pas à traiter et aucun choix d'un produit n'est attendu.
