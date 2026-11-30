# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 63

**DOSSIER 3 – PILOTER, FIABILISER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION DES MISSIONS (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 21, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en octobre 2027. KALIVÈNE est une association de solidarité internationale, régie par la loi de 1901, créée en 1984 à Lyon. Elle conduit des programmes de sécurité alimentaire, d'eau et d'assainissement et de transferts monétaires aux ménages dans douze pays d'Afrique et du Proche-Orient, à partir de quarante bases opérationnelles. En 2026, ses 96 projets ont accompagné 2,1 millions de personnes. Ses ressources se sont élevées à 148 M€, dont 110 M€ de fonds de 38 bailleurs institutionnels et 32 M€ de dons et legs de 210 000 donateurs. L'association emploie 250 salariés au siège de Lyon, 180 salariés expatriés et 2 400 salariés recrutés dans les pays d'intervention ; 600 bénévoles l'aident en France. Les organisations, les personnes et les données de ce cas sont fictives.

Le plan « KALIVÈNE 2030 », adopté en juin 2027 par le conseil d'administration, fixe quatre objectifs. Le premier est de piloter chaque projet, de la réponse à l'appel du bailleur jusqu'au rapport final, dans une plateforme unique, pour répondre plus vite et réduire les dépenses refusées par les bailleurs. Le deuxième est de capitaliser les savoir-faire acquis dans un pays et de les mettre à la disposition des autres. Le troisième est de fidéliser les donateurs réguliers et de porter les dons et legs de 32 M€ à 40 M€. Le quatrième est de protéger les équipes, les bénéficiaires et leurs données, avec un numérique sobre et adapté au terrain. Le système d'information s'est construit pays par pays : le siège dispose de ses propres outils, et chaque mission a ajouté les siens, souvent sur des liaisons lentes.

Vous êtes directeur (directrice) du support aux opérations de KALIVÈNE depuis mai 2027. Vous dirigez la logistique, les achats, les systèmes d'information et la sécurité des équipes, et vous rendez compte au directeur général, M. Bastien OLLIVRAC. Il vous demande trois travaux : aligner le système d'information sur « KALIVÈNE 2030 » et conduire le projet de plateforme (dossier 1) ; organiser les données des programmes et des donateurs et capitaliser les savoir-faire (dossier 2) ; piloter, fiabiliser, sécuriser et rendre plus sobre le système d'information des missions (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de KALIVÈNE et chiffres clés

KALIVÈNE est une association de solidarité internationale, régie par la loi de 1901, créée en 1984 à Lyon (Rhône), où se trouve son siège. Elle conduit trois types de programmes : la sécurité alimentaire, l'eau et l'assainissement, et les transferts monétaires aux ménages. Elle intervient dans douze pays d'Afrique de l'Ouest, d'Afrique centrale, d'Afrique de l'Est et du Proche-Orient, désignés dans ce cas par les lettres A à L ; chaque pays est une mission. Ses projets sont financés par des bailleurs institutionnels (agences publiques de coopération, organisations internationales, collectivités, fondations) et par des donateurs privés. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**La gouvernance**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale | membres de l'association |
| Conseil d'administration | quinze administrateurs bénévoles, présidé par une présidente bénévole, Mme Odile SARRANCOURT ; il a adopté le plan « KALIVÈNE 2030 » en juin 2027 |
| Direction générale | M. Bastien OLLIVRAC, directeur général salarié |
| Comité de direction | le directeur général et les directeurs (directrices) des opérations, de la collecte et de la relation avec les donateurs, des finances, des ressources humaines, et du support aux opérations |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Pays d'intervention et missions | douze pays, une mission par pays |
| Bases opérationnelles | quarante |
| Projets en cours | 96, financés par 38 bailleurs institutionnels |
| Personnes accompagnées | 2,1 millions |
| Transferts monétaires | versés à 160 000 ménages, par téléphone mobile ou en espèces |
| Donateurs actifs | 210 000, dont 90 000 donateurs réguliers par prélèvement mensuel |

**Les ressources en 2026 (148 M€)**

| Origine | Montant |
|---|---|
| Fonds des bailleurs institutionnels | 110 M€ |
| Dons et legs | 32 M€ ; objectif du plan : 40 M€ |
| Autres ressources | 6 M€ |

Les frais de fonctionnement du siège représentent 8 % des ressources ; ce ratio est suivi par les donateurs et par les bailleurs.

**L'effectif**

| Lieu | Effectif |
|---|---|
| Siège de Lyon | 250 salariés : opérations et qualité des programmes 70 ; collecte et relation avec les donateurs 55 ; finances 40 ; support aux opérations 45, dont systèmes d'information 19 ; ressources humaines 20 ; direction générale 20 |
| Missions | 180 salariés expatriés et 2 400 salariés recrutés dans les pays d'intervention, dont un(e) responsable informatique par mission, soit douze, recrutés par les missions et rattachés à leur chef de mission |
| Bénévoles | 600, en France |

**Le système d'information en quelques lignes**

En 2026, les dépenses du système d'information ont atteint 4,4 M€ : 2,9 M€ au siège et 1,5 M€ dans les missions.

- **Au siège** : progiciel de gestion comptable et financière ; outil de suivi des conventions de financement développé en 2011 par un bénévole (base de données locale, maintenue par une seule personne de la DSI) ; outil de gestion de la relation avec les donateurs, en ligne ; paie et gestion des ressources humaines externalisées ; messagerie et bureautique en ligne ; intranet de 2009, trois wikis et des disques partagés.
- **Dans les missions** : logiciel de comptabilité installé sur un poste par mission, dont les données sont envoyées chaque mois au siège par fichier ; application de collecte de données mobile (formulaires sur téléphones, synchronisés quand le réseau le permet) ; listes des bénéficiaires en tableurs ; serveur de fichiers local dans les grandes bases.
- **Connexions** : fibre au siège ; liaisons satellite ou réseau mobile dans les bases, avec des coupures fréquentes.
- **Parc** : 3 300 postes de travail et 1 900 téléphones.
- **Projet en cours** : la plateforme de gestion des projets et des conventions (projet TRAMÈDE), un progiciel en ligne paramétré par un intégrateur, qui remplacera l'outil de 2011.

**Organigramme simplifié (octobre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | conseil d'administration | présidente : Mme Odile SARRANCOURT |
| Conseil d'administration | direction générale | M. Bastien OLLIVRAC, directeur général |
| Directeur général | direction des opérations et de la qualité des programmes | Mme Hélène VAUDRESSE, directrice des opérations |
| | direction de la collecte et de la relation avec les donateurs | M. Florent CAMBELIER, directeur de la collecte |
| | direction des finances | Mme Nathalie ROUSTERGUE, directrice des finances |
| | direction des ressources humaines | M. Laurent MÉZIBAN, directeur des ressources humaines |
| | direction du support aux opérations : logistique, achats, systèmes d'information, sécurité des équipes | vous ; responsable des systèmes d'information (DSI du siège, 19 personnes) : M. Karim DELVEZAN |
| Directrice des opérations | douze missions (pays A à L), chacune dirigée par un chef (une cheffe) de mission | chefs de mission ; dans chaque mission, un(e) responsable informatique rattaché(e) au chef de mission |

### ANNEXE 3.1 – Le système d'information et les frais de fonctionnement (note de Mme Nathalie ROUSTERGUE, directrice des finances, septembre 2027, et suivi actuel des dépenses du système d'information)

**A. Les dépenses du système d'information de 2024 à 2026 (en k€), telles que le suivi actuel les présente**

| Nature des dépenses | 2024 | 2025 | 2026 |
|---|---|---|---|
| **Siège** | | | |
| Personnel de la DSI du siège (19 personnes) | 1 300 | 1 350 | 1 400 |
| Licences et abonnements en ligne | 500 | 550 | 650 |
| Prestations externes | 300 | 300 | 350 |
| Matériel et réseau du siège | 300 | 300 | 300 |
| Télécommunications du siège | 200 | 200 | 200 |
| **Total du siège** | **2 600** | **2 700** | **2 900** |
| **Missions** | | | |
| Postes, téléphones et serveurs de fichiers | 500 | 550 | 600 |
| Liaisons satellite et réseau mobile des bases | 400 | 450 | 550 |
| Logiciels et abonnements achetés par les missions | 100 | 150 | 200 |
| Maintenance par des prestataires locaux | 100 | 100 | 150 |
| **Total des missions** | **1 100** | **1 250** | **1 500** |
| **Total des dépenses du système d'information** | **3 700** | **3 950** | **4 400** |
| Ressources de l'association | 130 000 | 138 000 | 148 000 |
| Part des dépenses du système d'information dans les ressources | 2,8 % | 2,9 % | 3,0 % |
| Frais de fonctionnement du siège (8 % des ressources) | environ 10 400 | environ 11 000 | environ 11 800 |

**B. Ce que montre, et ne montre pas, le suivi actuel**

- Toutes les dépenses du système d'information du siège sont classées en frais de fonctionnement du siège : elles en représentent environ un quart. Les licences du siège comprennent pourtant, en 2026, l'application de collecte de données mobile utilisée par les équipes de terrain des 96 projets (150 k€), l'outil de gestion de la relation avec les donateurs (200 k€), la messagerie et la bureautique (200 k€) et le progiciel de gestion comptable et financière (100 k€).
- Selon M. Karim DELVEZAN, responsable des systèmes d'information, la moitié du temps de la DSI du siège sert les missions et les projets (assistance aux bases, application de collecte mobile, comptabilité des missions, outil de suivi des conventions), un quart la collecte et la relation avec les donateurs, un quart les autres directions du siège. Ce partage n'est écrit nulle part.
- Les dépenses du système d'information des missions sont dispersées dans les comptabilités des douze missions, sous des libellés différents ; le siège n'en connaît le total qu'à la clôture de l'exercice, en mars de l'année suivante.
- Le suivi est un tableau annuel, établi par la direction des finances au moment de la clôture et joint aux documents présentés au conseil d'administration. Il ne comporte aucun indicateur, et personne ne le revoit en cours d'année.
- Les objectifs du système d'information ont été fixés en 2022 par le précédent directeur général : ramener les dépenses du système d'information du siège à 2,5 M€, équiper chaque mission d'un logiciel de comptabilité, supprimer le papier au siège. Ils n'ont jamais été revus. Aucun ne porte sur les bases, les bailleurs ou la protection des données, et le plan « KALIVÈNE 2030 », adopté en juin 2027, ne s'y réfère pas.

**C. Le débat au conseil d'administration du 22 juin 2027**

**M. Gérard VALCROZE, administrateur bénévole** : « Nos donateurs et nos bailleurs regardent nos frais de fonctionnement. L'informatique en est le premier poste après les salaires du siège, et elle augmente chaque année. Chaque euro de plus pour l'informatique est un euro de moins pour les bénéficiaires. »

**Mme Odile SARRANCOURT, présidente** : « Je demande que la direction générale présente au conseil, en décembre, ce que les dépenses du système d'information apportent à nos programmes, et comment elles seront suivies. »

**Mme Nathalie ROUSTERGUE** (note) : « En 2026, les bailleurs ont refusé environ 2,2 M€ de dépenses (annexe 3.2), qu'il a fallu financer sur les dons. Je ne sais pas dire au conseil quelle part des 4,4 M€ sert à éviter ces refus. »

### ANNEXE 3.2 – De la dépense sur le terrain au rapport financier du bailleur (note de Mme Inès FALCOVIER, auditrice interne, octobre 2027)

**A. La chaîne actuelle, de la dépense au rapport**

| Étape | Pratique actuelle |
|---|---|
| 1. Engagement et paiement | Dans les bases, les achats sont engagés par le chef de base ; les fournisseurs sont payés par virement local, par téléphone mobile ou en espèces. Les espèces servent aux petites dépenses, aux travailleurs journaliers et à une partie des transferts aux ménages ; elles représentent environ un quart des dépenses des missions. |
| 2. Pièces justificatives | Les pièces sont sur papier : factures, reçus manuscrits des petits fournisseurs, listes de paiement en espèces signées par les ménages. Elles sont scannées à la base quand le scanner fonctionne, puis envoyées par messagerie au comptable de la mission. La ligne budgétaire du projet est notée à la main sur la pièce. Les originaux restent dans des cartons, dans chaque base. |
| 3. Comptabilité de la mission | Le comptable de la mission saisit les dépenses dans le logiciel de comptabilité installé sur un seul poste, à la capitale ; il choisit pour chaque dépense un projet et une ligne budgétaire dans une liste propre à la mission. Les pièces scannées sont rangées sur ce poste, dans un dossier par mois. |
| 4. Conversion des devises | Chaque mission convertit ses dépenses en euros à sa façon : taux du jour du paiement, taux mensuel de sa banque ou taux du dernier envoi de fonds du siège. Le taux retenu n'est pas conservé avec l'écriture. |
| 5. Envoi au siège | Chaque mois, le comptable exporte la comptabilité dans un fichier et l'envoie au siège par messagerie. Les pièces scannées ne sont pas envoyées. En 2026, un envoi sur trois est arrivé plus de quinze jours après la fin du mois. |
| 6. Consolidation au siège | La direction des finances importe les fichiers dans le progiciel de gestion comptable et financière, puis fait correspondre, dans un tableur, les lignes budgétaires de chaque mission à celles de chaque convention. |
| 7. Rapport financier au bailleur | Le rapport est établi au siège dans le modèle du bailleur, à partir de ce tableur ; quand le bailleur demande des pièces, le siège les réclame à la mission. |

**B. Les dépenses refusées par les bailleurs en 2026**

En 2026, les bailleurs ont refusé environ 2 % de leurs fonds, soit 2 200 k€ de dépenses, contre 1 % en 2024 et 1,5 % en 2025. Une dépense refusée doit être financée par d'autres ressources de l'association, en pratique par les dons.

| Motif du refus | Montant refusé en 2026 (k€) |
|---|---|
| Pièce justificative manquante ou illisible | 1 100 |
| Dépense imputée à une ligne budgétaire de la convention qui ne la prévoit pas | 600 |
| Taux de change appliqué non justifié | 300 |
| Autres motifs (dépense hors de la période de la convention, notamment) | 200 |
| **Total** | **2 200** |

**C. Le rançongiciel de mars 2027 dans la mission du pays E (Afrique centrale)**

- La mission du pays E dépense environ 12 M€ par an. Son comptable avait quitté l'association en octobre 2026 ; son remplaçant, arrivé en décembre, n'avait envoyé au siège aucun fichier depuis celui des écritures d'octobre.
- En mars 2027, un rançongiciel, arrivé par une pièce jointe ouverte sur le poste comptable, a chiffré le logiciel de comptabilité, sa base de données et les pièces scannées. La seule sauvegarde était un disque externe branché en permanence sur ce poste : il a été chiffré en même temps. Les écritures de novembre 2026 à février 2027, soit environ 6 000 écritures et 9 000 pièces scannées pour environ 4 M€ de dépenses, ont été perdues.
- Pendant trois semaines, la mission n'a plus suivi ni ses comptes bancaires ni les caisses de ses bases ; elle a suspendu le paiement de ses fournisseurs et des partenaires locaux, sauf urgence, et noté ses dépenses sur papier.
- Six mois plus tard, environ la moitié des écritures perdues a été ressaisie à partir des originaux papier retrouvés dans les bases et des relevés des banques. Il manque surtout les pièces des paiements en espèces : une partie des listes signées par les ménages avait été remise aux partenaires locaux.
- Trois conventions de la mission couvrent cette période. Leurs rapports financiers finaux doivent être remis aux trois bailleurs dans six semaines, à la mi-novembre 2027.

Ni écriture, ni règle comptable, ni règle propre à un bailleur ne sont à traiter ; aucune évaluation chiffrée de l'incidence sur les comptes n'est demandée.

### ANNEXE 3.3 – Les données des bénéficiaires (note de Mme Agathe POLMIÈRE, déléguée à la protection des données, et de M. Joachim RENVALLE, responsable de la sécurité des équipes, septembre 2027)

**A. Les données et leur circulation**

- Pour verser les transferts monétaires, chaque base tient dans un tableur la liste des ménages bénéficiaires : nom du chef de ménage, composition du ménage (nombre de personnes, âge des enfants, ménage dirigé par une femme seule), numéro de téléphone pour le transfert, village et coordonnées GPS du logement. En 2026, ces listes concernaient 160 000 ménages.
- Ce sont des données personnelles des bénéficiaires, dont la divulgation peut mettre des personnes en danger : dans plusieurs pays, appartenir à un groupe de population, avoir fui une zone ou recevoir de l'argent expose à des représailles ou à des vols.
- Chaque mois, les bases envoient par messagerie à une trentaine de partenaires locaux, qui organisent les distributions, la liste complète de la base, même quand le partenaire ne sert que quelques villages.
- Les équipes enregistrent les enquêtes auprès des ménages dans l'application de collecte mobile ; les formulaires restent dans le téléphone tant qu'il n'est pas synchronisé, parfois plusieurs jours.

**B. Les événements de 2026 et 2027**

- **Mars 2026, pays C** : des hommes armés se présentant au nom d'un groupe armé ont exigé d'un partenaire local la liste des ménages d'un district. Le partenaire a refusé ; la liste était pourtant sur son ordinateur portable, sans mot de passe.
- **Août 2026, pays G** : une base a été évacuée en quatre heures à l'approche de combats. Son serveur de fichiers, qui contenait les listes de 12 000 ménages et les dossiers du personnel, a été laissé sur place, allumé, sans chiffrement. Il n'en existait aucune copie hors du pays. Les transferts aux ménages ont été suspendus trois semaines ; l'activité a repris au bout de six semaines depuis une autre base de la mission, à partir des fichiers que les salariés retrouvaient dans leur messagerie.
- **Mai 2027, pays B** : un téléphone de collecte a été perdu lors d'un déplacement. Il contenait 300 formulaires d'enquête non synchronisés, non chiffrés ; le téléphone n'avait pas de code de verrouillage.

**C. Les comptes et les accès**

- En 2026, 600 des 2 400 salariés nationaux ont quitté l'association, souvent à la fin du projet pour lequel ils avaient été recrutés. Les missions ne préviennent pas la DSI du siège des départs : en septembre 2027, 350 comptes de messagerie de salariés partis restaient actifs.
- Les comptes de l'application de collecte et des serveurs de fichiers sont créés par le responsable informatique de chaque mission ; personne ne sait combien appartiennent à des salariés partis.
- Dans une base du pays C, un seul mot de passe, inchangé depuis 2024, ouvre le serveur de fichiers et l'application de collecte ; il est connu de toute l'équipe et de deux anciens salariés.
- Les salariés expatriés se connectent à la messagerie avec un mot de passe seul, souvent depuis des lieux publics.

Aucun paramétrage d'équipement ni aucun essai technique n'est attendu.

### ANNEXE 3.4 – L'audit du système d'information de la mission du pays K (notes brutes de Mme Inès FALCOVIER, auditrice interne, septembre 2027)

La mission du pays K, au Proche-Orient, travaille en arabe ; elle compte quatre bases. Le directeur général m'a confié l'audit de son système d'information. J'ai mené une première phase à distance en juillet 2027 (entretiens par visioconférence, documents demandés par messagerie), puis j'ai passé une semaine sur la base principale en septembre.

**A. Mes notes, dans l'ordre où je les ai prises**

1. Le serveur de fichiers de la base principale est sauvegardé chaque semaine sur un disque externe posé à côté de lui, dans la même pièce. Personne n'a jamais essayé de restaurer un fichier.
2. Sur 40 comptes de l'application de collecte, 12 appartiennent à des salariés partis ; les agents de collecte d'une base se partagent en outre un compte « terrain ».
3. Les listes des ménages bénéficiaires sont envoyées en entier aux deux partenaires locaux de la mission, par messagerie, chaque mois.
4. Le poste comptable de la capitale fonctionne sous un système d'exploitation qui ne reçoit plus de mises à jour de sécurité depuis 2024 ; le mot de passe du comptable est collé sous le clavier.
5. Il n'existe aucun inventaire du matériel : sur 60 téléphones envoyés par le siège en 2025, 25 n'ont pas été retrouvés dans les bases.
6. Les formulaires de l'application de collecte sont en français ; un chef d'équipe les traduit sur papier pour les agents, qui lisent l'arabe. Plusieurs réponses sont saisies dans la mauvaise case.
7. Aucune règle de rangement ni de nommage des fichiers n'est écrite ; plusieurs documents demandés à distance (contrats des fournisseurs de liaisons, procédure de sauvegarde) n'ont pas été retrouvés.
8. Le responsable informatique de la mission a démissionné en juin 2027 ; son poste est resté vacant deux mois. Son successeur, arrivé en août, n'a reçu aucune consigne écrite.

**B. Les conditions de la mission**

- Je ne lis pas l'arabe : une partie des documents et des échanges m'a été traduite par le responsable administratif de la mission.
- Deux des quatre bases étaient inaccessibles pour des raisons de sécurité ; mes déplacements étaient fixés chaque matin par le responsable de la sécurité de la mission, avec un retour obligatoire avant 17 heures.
- Pendant la phase à distance, trois entretiens sur huit ont été interrompus par des coupures de la liaison ; plusieurs documents trop lourds ne sont jamais arrivés.
- Mes interlocuteurs ont changé : le responsable informatique interrogé en juillet était parti en septembre, et le chef de mission était en congé pendant ma semaine sur place.

### ANNEXE 3.5 – Le numérique dans les bases (constats de M. Karim DELVEZAN, responsable des systèmes d'information, et de Mme Solène BRUNACQ, responsable de la logistique, septembre 2027)

**A. L'énergie**

- Sur les 40 bases, 32 sont alimentées par des groupes électrogènes, dont le carburant arrive par la route, et 8 par des panneaux solaires et des batteries.
- Dans une base type, la salle informatique (serveur de fichiers, équipements de liaison et climatisation) consomme environ un tiers de l'électricité produite par le groupe électrogène. Le serveur et la climatisation restent allumés jour et nuit, alors que les bureaux ferment à 18 heures.

**B. Les équipements**

- En 2026, environ 900 postes de travail et 600 téléphones ont été achetés pour les missions : la plupart ont été envoyés par le siège, et les missions ont acheté elles-mêmes environ 350 postes. Les postes des missions sont remplacés en moyenne au bout de trois ans.
- À la clôture d'un projet, le matériel est laissé à la base, donné au partenaire local ou abandonné, sans inventaire ni effacement des données. À la clôture de 20 projets en 2026, environ 300 postes et 200 téléphones ont ainsi quitté le suivi de l'association.
- Dans la plupart des pays, aucun réparateur n'est connu de la mission et aucune filière ne reprend les équipements hors d'usage : ils s'entassent dans les magasins des bases.

**C. Les échanges**

- Les liaisons satellite des bases sont facturées au volume au-delà d'un forfait ; en 2026, les liaisons des bases ont coûté 550 k€ (annexe 3.1).
- Une mesure faite dans une base en juin 2027 montre que les mises à jour des postes, téléchargées par chaque poste séparément, et les pièces jointes des courriels (photos en pleine résolution, pièces scannées en couleur, rapports envoyés en plusieurs versions à dix destinataires) représentent les deux tiers du volume.
- Les pièces scannées et les fichiers de l'application de collecte sont envoyés au siège une fois, puis conservés en plusieurs copies dans les bases, à la capitale et au siège, sans durée de conservation.

**D. Les utilisateurs**

- Les outils du système d'information sont en français : l'application de collecte, ses formulaires, les procédures et les messages d'aide. Trois missions travaillent en anglais et deux en arabe ; beaucoup de salariés nationaux sont peu à l'aise à l'écrit en français.
- Les ménages bénéficiaires reçoivent par message texte, en français, l'avis de chaque transfert. Dans la mission du pays A, 70 % des ménages bénéficiaires n'ont qu'un téléphone simple, sans accès à internet, et beaucoup ne lisent pas le français ; la moitié des partenaires locaux n'ont qu'un ordinateur partagé et des téléphones simples.
- L'enquête de vulnérabilité auprès des ménages compte 120 questions ; une trentaine ne sert à aucun rapport ni à aucune décision. L'application enregistre par défaut la position GPS de chaque ménage visité, même quand le formulaire ne la demande pas. L'information donnée aux ménages sur l'usage de leurs données est un texte en français, lu par l'enquêteur.

**E. La plateforme TRAMÈDE**

- À la recette du premier lot, en octobre 2027, une page de suivi d'un projet mettait 40 secondes à s'afficher dans une base, sur liaison satellite, contre 3 secondes au siège. Chaque page charge en entier des cartes, des graphiques animés et des images, et rien ne s'affiche avant la fin du chargement.
- Le contrat du progiciel en ligne laisse à KALIVÈNE, jusqu'à la mise en service, le choix de la région d'hébergement de production parmi deux centres de données de l'éditeur, l'un en Europe, l'autre en Amérique du Nord. L'éditeur ne publie ni l'origine de l'électricité de ses centres de données ni leur efficacité énergétique, et le contrat ne dit rien de l'environnement.

Aucun calcul d'empreinte n'est demandé ; ni la méthode ni la recette du projet TRAMÈDE ne sont à traiter.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes, limitées à ce qui est nécessaire à ces finalités (minimisation), conservées pendant une durée limitée et protégées contre la perte et l'accès non autorisé ; le délégué à la protection des données conseille l'organisation et contrôle le respect du règlement ; toute violation de données présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures ; aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022 | norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques, dans une logique d'amélioration continue ; son annexe A compte 93 mesures en quatre thèmes (organisationnelles, liées aux personnes, physiques, technologiques) |
| Architecture de confiance | Le modèle Zero Trust, avis de l'ANSSI (2021) | modèle d'architecture, et non un produit : aucune confiance n'est accordée d'office selon la place sur le réseau ; chaque accès est authentifié, autorisé et vérifié selon le contexte ; démarche progressive, qui ne remplace pas la défense en profondeur |
| Continuité et reprise | notions de cours | le plan de continuité d'activité (PCA) maintient les activités essentielles, au besoin en mode dégradé, pendant la crise ; le plan de reprise d'activité (PRA) rétablit le système d'information et les données après le sinistre ; la durée maximale d'interruption admissible (RTO) et la perte de données maximale admissible (RPO) fixent leurs objectifs |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2024 (version 2), publié par l'Arcep et l'Arcom avec l'ADEME | référentiel de critères, ni norme ni logiciel, pour concevoir des services numériques plus sobres, regroupés par thèmes (stratégie, spécifications, architecture, ergonomie, contenus, interface, serveur, hébergement, algorithmes) ; il demande notamment qu'un service reste utilisable sur des équipements anciens, de sept ans ou plus, et qu'il fasse l'objet d'une déclaration d'écoconception |
| Numérique responsable | loi n° 2021-1485 du 15/11/2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | sensibilisation au numérique responsable, limitation du renouvellement des terminaux, écoconception des services numériques, centres de données et réseaux moins énergivores |
| Amélioration continue | roue de Deming (planifier, faire, vérifier, agir), notion de cours | un dispositif de pilotage est revu à intervalles réguliers : objectifs fixés, actions menées, résultats mesurés, objectifs et actions ajustés |

### Travail à faire

Le système d'information des missions s'est construit base par base. Ses dépenses ne sont connues qu'à la clôture et le conseil d'administration n'y voit que des frais de fonctionnement ; la chaîne qui va de la dépense sur le terrain au rapport financier du bailleur fait perdre de l'argent à l'association, et un rançongiciel vient d'en effacer quatre mois dans une mission ; les listes des ménages circulent sans protection dans des pays où leur divulgation met des personnes en danger ; l'audit d'une mission confirme ces faiblesses ; et les bases consomment, achètent et échangent sans souci de sobriété. M. OLLIVRAC vous demande de proposer le pilotage des dépenses du système d'information, de fiabiliser la chaîne de la dépense au rapport, de protéger les données des bénéficiaires et d'organiser la reprise d'une mission, d'exploiter l'audit de la mission du pays K et de rendre le numérique des bases plus sobre et plus inclusif. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Le pilotage des dépenses du système d'information (2 points)**

a) Après avoir présenté les fondamentaux du contrôle de gestion appliqué au système d'information (budget, suivi des coûts par service rendu, lien avec la stratégie), montrez, à partir de l'annexe 3.1, comment présenter au conseil d'administration les dépenses du système d'information autrement qu'en charges de structure, puis répondez à M. VALCROZE. Aucun calcul de retour sur investissement ni de coût de possession n'est demandé.

b) Proposez une revue du dispositif actuel de pilotage des dépenses du système d'information et une boucle d'amélioration continue, en précisant leur fréquence, leurs participants et ce qui est revu. Illustrez-les par un indicateur, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est demandée.

**3.2 – La fiabilité de la chaîne de la dépense au rapport financier (3 points)**

a) Après avoir présenté le principe d'une analyse d'impact, analysez, à partir de l'annexe 3.2, l'impact de la perte de la comptabilité de la mission du pays E sur les processus de la mission et du siège, sur la continuité du suivi financier et sur les rapports financiers dus aux trois bailleurs, en identifiant les postes des comptes exposés. Aucune quantification ni aucune règle comptable ne sont attendues.

b) Après avoir défini la fiabilisation d'un système d'information comptable et décisionnel, proposez trois contrôles qui fiabilisent la chaîne de la dépense au rapport financier, chacun relié à l'un des trois premiers motifs de refus de l'annexe 3.2 B. Précisez pour chacun sa nature (préventive ou détective, manuelle ou automatisée) et son responsable.

**3.3 – La protection des données des bénéficiaires et la reprise d'une mission (3,5 points)**

a) Après avoir défini l'architecture de confiance, proposez, à partir de l'annexe 3.3, quatre mesures qui protègent les données des bénéficiaires, portant respectivement sur la minimisation, le chiffrement, le cloisonnement des accès par mission et par partenaire, et l'authentification, chacune reliée à un fait de l'annexe.

b) Proposez une gestion des identités et des accès adaptée à la rotation des salariés nationaux, puis les grandes lignes du plan de reprise d'une mission dont une base doit être évacuée : sauvegardes hors du pays, effacement à distance, reprise depuis une autre base, et objectifs de durée maximale d'interruption et de perte de données maximale admissible, justifiés. Aucun paramétrage d'équipement ni aucun essai technique n'est attendu.

**3.4 – L'audit du système d'information de la mission du pays K (2 points)**

a) Rédigez, à partir des notes brutes de l'annexe 3.4, trois fiches de constat (constat, cause, risque, recommandation et responsable), en regroupant les notes qui relèvent d'un même problème, puis hiérarchisez-les en justifiant l'ordre retenu.

b) Présentez deux facteurs de succès et deux points de vigilance propres à un audit du système d'information mené d'abord à distance, puis sur une base de terrain, en indiquant pour chacun la manière de le réunir ou d'y répondre. Ni la démarche détaillée ni le calendrier de l'audit ne sont demandés.

**3.5 – Un numérique sobre, inclusif et adapté au terrain (3,5 points)**

a) Après avoir distingué le Green IT et la sobriété numérique, proposez, à partir de l'annexe 3.5, trois bonnes pratiques de numérique responsable propres aux bases de terrain, portant respectivement sur l'énergie, le cycle de vie des équipements et le volume des échanges.

b) Montrez comment rendre les outils du système d'information inclusifs et éthiques pour les équipes, les partenaires locaux et les bénéficiaires, en traitant les langues, les téléphones simples et l'usage des données, puis indiquez qui porte cette exigence dans la gouvernance du système d'information.

c) Proposez deux exigences de transition numérique responsable pour la plateforme TRAMÈDE, l'une sur son hébergement de production, l'autre sur l'allègement de ses pages, en situant le RGESN en principe (annexe 3.6).
