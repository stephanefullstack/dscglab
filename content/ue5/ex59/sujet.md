# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 59

**DOSSIER 2 – ORGANISER, EXPLOITER ET PARTAGER LES DONNÉES DES VOYAGES (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 20, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en septembre 2027. VÉLARDIS est un groupement d'intérêt économique (GIE) créé en 1998 à Rouen par douze agences de voyages indépendantes spécialisées dans les voyages d'affaires. Il réunit aujourd'hui 38 agences membres, sociétés indépendantes implantées dans le nord et l'ouest de la France (64 points de vente, 840 salariés). Celles-ci mettent en commun leur système d'information, leurs accords avec les compagnies aériennes et ferroviaires et avec les hôtels, ainsi qu'un centre d'assistance joignable jour et nuit par les voyageurs en déplacement. En 2026, les agences ont traité 950 000 réservations pour 2 400 entreprises clientes, soit un volume d'affaires de 430 M€ et un chiffre d'affaires cumulé de 58 M€ (frais de service et commissions). Le GIE emploie 85 salariés au siège de Rouen et il est financé par les cotisations de ses membres. Les organisations, les personnes et les données de ce cas sont fictives.

Le plan « VÉLARDIS 2030 », adopté en mars 2027 par l'assemblée des membres, fixe quatre objectifs. Le premier est de garder les entreprises clientes face aux plateformes de réservation en ligne et à la vente directe des compagnies aériennes, en portant de 68 % à 85 % la part des réservations faites dans l'outil en ligne commun. Le deuxième est de libérer les conseillers voyage des tâches répétitives, en leur donnant un assistant d'intelligence artificielle générative, pour qu'ils se consacrent au conseil et aux voyages complexes. Le troisième est de fournir aux grands clients des données fiables sur les déplacements de leurs salariés, dont leurs émissions de gaz à effet de serre. Le quatrième est de protéger la plateforme commune, dont dépend l'activité de chaque agence, ainsi que les données des 180 000 voyageurs. Le système d'information commun s'est construit par couches successives depuis 1998, et chaque agence garde ses propres postes de travail et, souvent, ses propres outils commerciaux.

Vous êtes directeur (directrice) des systèmes d'information du GIE VÉLARDIS depuis avril 2027. Vous dirigez une équipe de 28 personnes et vous rendez compte à l'administratrice du GIE, Mme Clémence ARBOUZAC, qui en assure la direction générale. Elle vous demande trois travaux : aligner le SI commun sur « VÉLARDIS 2030 », en préparant l'arrivée de l'IA générative chez les conseillers (dossier 1) ; organiser, exploiter et partager les données des voyages (dossier 2) ; répondre aux demandes de durabilité des clients et sécuriser la plateforme commune (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du GIE VÉLARDIS et chiffres clés

Le GIE VÉLARDIS a été créé en 1998 à Rouen (Seine-Maritime) par douze agences de voyages d'affaires indépendantes. Ses 38 membres sont des agences constituées en SARL ou en SAS, de 4 à 70 salariés chacune, qui restent indépendantes : chacune a ses clients, ses conseillers et ses propres tarifs de frais de service. Le GIE leur fournit le système d'information commun, négocie les accords avec les compagnies aériennes et ferroviaires et le programme hôtelier, et fait fonctionner le centre d'assistance, joignable jour et nuit par les voyageurs en déplacement. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**La gouvernance**

| Instance ou fonction | Composition et rôle |
|---|---|
| Assemblée des membres | les 38 agences, avec une voix chacune ; elle a adopté le plan « VÉLARDIS 2030 » en mars 2027 |
| Conseil des membres | neuf dirigeants d'agences élus ; il suit l'activité du GIE et approuve chaque année ses dépenses ; président : M. Hervé LANDROVAL, dirigeant d'une agence de Caen |
| Administratrice | Mme Clémence ARBOUZAC, salariée du GIE, qui en assure la direction générale |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Agences et points de vente | 38 agences, 64 points de vente dans cinq régions : Normandie, Hauts-de-France, Île-de-France, Bretagne, Pays de la Loire |
| Réservations | 950 000 : avion 40 %, train 30 %, hôtel 22 %, location de voitures et autres 8 % (en nombre) |
| Mode de réservation | 68 % faites par les voyageurs eux-mêmes dans l'outil en ligne commun ; 32 % faites par les conseillers |
| Entreprises clientes | 2 400, dont 45 grands clients (plus de 1 000 salariés chacun) qui représentent 38 % du volume d'affaires ; ces grands clients publient, ou publieront, un rapport de durabilité selon les ESRS |
| Voyageurs | 180 000 profils de voyageurs |
| Centre d'assistance | 120 000 appels par an |
| Programme hôtelier négocié par le GIE | 2 100 hôtels |
| Volume d'affaires | 430 M€ (prestations achetées pour le compte des clients) |
| Chiffre d'affaires cumulé des agences | 58 M€ (frais de service et commissions) |

**L'effectif**

| Entité | Effectif |
|---|---|
| GIE (siège de Rouen) | 85 salariés : DSI 28, centre d'assistance 30, achats et partenariats 9, offre aux entreprises et données 6, administration et finance 8, direction et relation avec les membres 4 |
| Agences membres | 840 salariés, dont 520 conseillers voyage |

**Le budget du GIE en 2026**

Le budget du GIE s'élève à 13 M€. Il est financé par les cotisations des membres (10 M€) et par une part des commissions hôtelières (3 M€). Les dépenses du système d'information du GIE atteignent 7 M€ : outil de réservation en ligne 2,2 M€, accès au système mondial de distribution 1,1 M€, entreprise de services du numérique (ESN) du mid-office 0,9 M€, le reste en hébergement, licences et équipements.

**Le système d'information en quelques lignes**

- **Outil de réservation en ligne** commun (avion, train, hôtel, voiture), en mode SaaS, fourni par un éditeur sous contrat jusqu'en 2029 ; il contient les profils des voyageurs et les politiques voyage des entreprises clientes ; il est relié au **système mondial de distribution** (contrat d'accès), aux interfaces directes de deux compagnies aériennes et du transporteur ferroviaire, et aux hôtels du programme.
- **Mid-office** commun : contrôle des dossiers, application des politiques voyage, files de traitement ; développé en 2012 pour le GIE et maintenu en régie par une ESN.
- **Progiciel de back-office et de facturation** hébergé par le GIE pour 34 agences ; quatre agences gardent le leur.
- **Base du programme hôtelier** : contrats avec les hôtels, commissions encaissées par le GIE et reversées aux agences.
- **Outil de tickets et téléphonie** du centre d'assistance.
- **Reporting aux entreprises clientes** par extractions trimestrielles en tableur ; site vitrine commun.
- **Hébergement** : salle informatique du siège et nuage d'un hébergeur.
- **Dans les agences** : 900 postes de travail achetés et renouvelés par chaque agence ; outils commerciaux et messageries propres à chacune.

**Organigramme simplifié du GIE (septembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | assemblée des membres (38 agences) | — |
| Assemblée des membres | conseil des membres (neuf dirigeants d'agences élus) | président : M. Hervé LANDROVAL |
| Conseil des membres | administration du GIE (direction générale), avec la direction et la relation avec les membres | Mme Clémence ARBOUZAC, administratrice |
| Administratrice | direction des systèmes d'information (DSI) | vous |
| | centre d'assistance | M. Régis TALMONIER, responsable du centre d'assistance |
| | achats et partenariats (compagnies, transporteur ferroviaire, hôtels) | Mme Ophélie VARENGUEL, responsable des achats et partenariats |
| | offre aux entreprises et données | Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données |
| | administration et finance | M. Damien VERCOSTE, responsable administratif et financier |
| | délégation à la protection des données | Mme Inès FAUCHERAND, déléguée à la protection des données |

### ANNEXE 2.1 – Les politiques voyage et les réservations (note de Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données, juin 2027)

**A. Les codes des entreprises clientes et les échanges aujourd'hui**

- **Chaque agence code ses entreprises clientes à sa façon** : numéro d'ordre, abréviation de la raison sociale, parfois numéro SIREN. L'outil de réservation en ligne, le mid-office et le back-office du GIE reprennent le code de l'agence, précédé du numéro de l'agence. On compte ainsi 3 100 codes pour 2 400 entreprises clientes. Une même entreprise, un groupe agroalimentaire de 2 500 salariés, existe sous trois codes dans deux agences : deux à l'agence de Caen, pour son siège et pour sa filiale normande, un à l'agence du Havre, pour une autre filiale. Elle a trois politiques voyage différentes dans nos outils, alors que le groupe n'en a adopté qu'une.
- **Les politiques voyage sont saisies deux fois** : dans l'outil en ligne, qui les montre au voyageur au moment de réserver, puis dans le mid-office, qui les applique au contrôle des dossiers. Sur 200 politiques contrôlées en mai 2027, 30 différaient entre les deux outils (plafond hôtelier ou classe autorisée).
- **Les quatre agences qui gardent leur propre back-office** (environ 100 000 réservations par an) reçoivent les réservations par un fichier envoyé chaque nuit par le mid-office, dans un format propre au mid-office dont il n'existe aucune description écrite. Elles en ressaisissent une partie. Les annulations et les remboursements qu'elles enregistrent dans leur back-office ne reviennent jamais vers la plateforme commune.
- **Les grands clients veulent leurs données dans leurs propres outils.** Trente des 45 grands clients demandent à recevoir chaque réservation, dès qu'elle est faite, dans leur outil de gestion des notes de frais, fourni en ligne par des éditeurs différents, pour que leurs salariés n'aient plus à ressaisir leurs dépenses de voyage. Aujourd'hui, ils reçoivent un tableur chaque trimestre. Deux d'entre eux reçoivent déjà un fichier chaque semaine, construit à la main par leur agence.

**B. Les règles de gestion des politiques voyage et des réservations**

Le modèle ne porte que sur les politiques voyage et les réservations ; les profils complets des voyageurs et les données de durabilité n'en font pas partie.

- **RG1** – Une entreprise cliente est identifiée par un code unique attribué par le GIE ; on connaît sa raison sociale, son numéro SIREN et le code de l'agence qui la gère (son agence gestionnaire).
- **RG2** – Une entreprise cliente a une ou plusieurs politiques voyage successives. Une politique voyage est identifiée par un numéro ; on connaît son numéro de version et sa date d'effet. Une politique appartient à une seule entreprise cliente.
- **RG3** – Une politique voyage comporte une ou plusieurs règles. Une règle est identifiée par un numéro ; on connaît la prestation qu'elle vise (avion, train, hôtel, voiture), la catégorie de voyageurs à laquelle elle s'applique, la durée de trajet à partir de laquelle elle s'applique, la classe autorisée et, pour l'hôtel, la ville et le plafond par nuit. Une règle appartient à une seule politique.
- **RG4** – Un voyageur est identifié par un numéro ; on connaît son nom et sa catégorie (par exemple « dirigeant », « cadre », « autre salarié »). Un voyageur appartient à une seule entreprise cliente ; une entreprise cliente peut n'avoir encore aucun voyageur enregistré.
- **RG5** – Une réservation est identifiée par un numéro ; on connaît sa date, la date du départ, la prestation (avion, train, hôtel, voiture), le fournisseur (compagnie, transporteur ferroviaire, hôtel ou loueur), le montant et l'indicateur de conformité (conforme ou hors politique). Une réservation concerne un seul voyageur ; un voyageur peut n'avoir encore aucune réservation.
- **RG6** – Chaque réservation est contrôlée au regard d'une seule politique voyage, la version en vigueur à sa date ; ce lien est conservé, même après un changement de politique. Une politique peut n'avoir encore servi au contrôle d'aucune réservation.
- **RG7** – Une réservation hors politique porte une dérogation, et une seule, dès qu'elle a été accordée ; une réservation conforme n'en porte aucune. Une dérogation est identifiée par un numéro ; on connaît son motif, le nom de son approbateur et la date de l'accord ; elle porte sur une seule réservation. Une dérogation s'écarte d'une ou de plusieurs règles de la politique ; une règle peut n'avoir donné lieu à aucune dérogation.

### ANNEXE 2.2 – Les billets non utilisés et les réservations hors politique, 2024 à 2026 (tableaux de Mme Solène CARVIGNY, mai 2027)

Conventions : un **billet non utilisé** est un billet d'avion ou de train payé, dont le voyageur ne s'est pas servi et qui n'a été ni échangé ni annulé avant le départ. Sa **valeur** est le prix payé ; la **part remboursée** est la part de cette valeur que les compagnies et le transporteur ferroviaire ont remboursée, à la demande de l'agence. Les **billets émis** sont les billets d'avion et de train. Une **réservation hors politique** est une réservation qui ne respecte pas au moins une règle de la politique voyage du client (toutes prestations).

**A. Les billets non utilisés par mode (chiffres publiés dans le rapport annuel aux membres)**

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| Avion : billets non utilisés | 9 000 | 11 000 | 13 000 |
| Avion : valeur (k€) | 3 400 | 4 300 | 5 000 |
| Avion : part remboursée | 40 % | 35 % | 30 % |
| Train : billets non utilisés | 10 000 | 14 000 | 15 000 |
| Train : valeur (k€) | 700 | 900 | 1 000 |
| Train : part remboursée | 60 % | 60 % | 60 % |
| **Ensemble : billets non utilisés** | **19 000** | **25 000** | **28 000** |
| **Ensemble : valeur (k€)** | **4 100** | **5 200** | **6 000** |
| Billets émis (avion et train) | 630 000 | 650 000 | 665 000 |
| Délai moyen entre la réservation et le départ (avion et train) | 18 jours | 16 jours | 14 jours |

**B. Les billets non utilisés et les réservations hors politique par taille d'entreprise cliente en 2026**

| Taille de l'entreprise cliente | Billets émis | Billets non utilisés | Billets non utilisés pour 100 billets émis | Valeur (k€) | Part remboursée | Part des réservations hors politique |
|---|---|---|---|---|---|---|
| PME (moins de 250 salariés) | 300 000 | 9 000 | 3 | 2 000 | 45 % | 10 % |
| Entreprises de 250 à 1 000 salariés | 165 000 | 5 000 | 3 | 1 000 | 45 % | 15 % |
| Grands clients (plus de 1 000 salariés) | 200 000 | 14 000 | 7 | 3 000 | 25 % | 25 % |
| **Ensemble** | **665 000** | **28 000** | **4** | **6 000** | **35 %** | **16 %** |

Chez les grands clients, les voyageurs réservent eux-mêmes dans l'outil en ligne neuf fois sur dix ; personne, chez le client ni à l'agence, ne suit les billets non utilisés ni ne demande leur remboursement, sauf à la demande du voyageur.

**C. Le délai entre la réservation et le départ et les motifs (avion et train, 2026)**

| Délai entre la réservation et le départ | Part des billets émis | Part des billets non utilisés | Prix moyen d'un billet d'avion |
|---|---|---|---|
| Plus de 21 jours | 20 % | 15 % | 250 € |
| De 8 à 21 jours | 35 % | 30 % | 350 € |
| 7 jours ou moins | 45 % | 55 % | 500 € |

Motifs, d'après l'examen de 500 billets non utilisés de 2026 : réunion annulée ou déplacée 40 % ; retour d'un aller-retour non utilisé, le voyageur étant rentré autrement 25 % ; doublon, deux billets ayant été achetés pour un même trajet, dont l'un hors de l'outil en ligne 15 % ; maladie ou autre imprévu 10 % ; motif inconnu 10 %.

**D. Les réservations hors politique**

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| Part des réservations hors politique (en nombre) | 12 % | 14 % | 16 % |

Motifs des dérogations accordées en 2026 : tarif conforme introuvable dans l'outil en ligne 30 % ; départ urgent 20 % ; classe supérieure accordée par le responsable du voyageur 15 % ; plafond hôtelier dépassé 10 % ; motif non renseigné 25 %. Le motif n'est pas obligatoire dans le mid-office.

**E. Ce que l'on sait de ces chiffres**

- **Définition changée en 2025** : depuis le 1er janvier 2025, le retour non utilisé d'un aller-retour est compté comme un billet non utilisé ; il ne l'était pas auparavant. Cela représente environ 3 000 billets par an, en avion et en train ; les chiffres de 2024 n'ont pas été recalculés.
- **Données manquantes** : l'agence de Saint-Brieuc, l'une des quatre agences qui gardent leur back-office, n'a transmis aucun fichier de janvier à juin 2026, à la suite d'un changement de son progiciel. Ses billets non utilisés de ces six mois, environ 500, manquent dans les chiffres de 2026.
- **Remboursements partiels saisis comme des annulations** : dans le back-office du GIE, quand une compagnie ne rembourse qu'une partie d'un billet non utilisé (les taxes, par exemple), l'opération est saisie comme une annulation ; le billet sort alors des billets non utilisés, et la part non remboursée n'est comptée nulle part. Environ 2 000 billets par an sont concernés, chaque année depuis 2024.

**F. L'affirmation du dirigeant d'une agence d'Amiens, membre du conseil des membres, en juin 2027**

« Les billets perdus viennent des voyageurs qui réservent trop tôt ; il suffit d'interdire les réservations plus de trois semaines avant le départ. »

**G. La restitution des données aux agences et aux clients**

Aujourd'hui, l'équipe de l'offre aux entreprises (six personnes) passe environ 15 jours-personne par trimestre à extraire les données de l'outil en ligne et des back-offices et à les assembler en tableur. Les grands clients reçoivent leur rapport environ six semaines après la fin du trimestre, sans les réservations des quatre agences qui gardent leur back-office. Chaque agence demande ses propres analyses par courriel. Deux options ont été étudiées :

| | Option 1 : tableaux de bord intégrés à l'outil de réservation en ligne, proposés par son éditeur | Option 2 : outil décisionnel en libre-service, alimenté par les données du GIE |
|---|---|---|
| Données couvertes | les réservations faites dans l'outil en ligne (68 % en 2026) ; ni les réservations faites hors de l'outil, ni les données des back-offices (annulations, remboursements, billets non utilisés constatés après le départ) | une base d'analyse alimentée chaque nuit par l'outil en ligne, le mid-office et les back-offices ; les quatre back-offices propres, une fois reliés |
| Ce que voient les utilisateurs | 20 tableaux de bord prédéfinis par l'éditeur, filtrés par entreprise cliente, période et prestation ; les définitions des indicateurs sont celles de l'éditeur | des tableaux de bord communs, et des analyses que chaque utilisateur compose lui-même à partir d'indicateurs définis en commun |
| Utilisateurs | agences et entreprises clientes, avec leurs comptes de l'outil en ligne | équipe de l'offre aux entreprises, agences et grands clients, chacun limité à ses données : environ 300 utilisateurs |
| Mise en service | 3 mois | 9 mois |
| Coûts | 60 k€ par an, sans frais de mise en place | 150 k€ de mise en place, puis 50 k€ par an de licences |
| Compétences | aucune compétence nouvelle | un analyste de données à former ou à recruter, non chiffré ; formation des utilisateurs |
| Maîtrise des données | les données et les indicateurs restent dans l'outil de l'éditeur, sous contrat jusqu'en 2029 | les données sont celles du GIE, hébergées dans son nuage |

Aucune procédure de choix d'un prestataire n'est à organiser, et aucun chiffrage du projet n'est attendu au-delà de ces montants.

### ANNEXE 2.3 – À qui sont les données des voyages ? (extraits d'échanges reçus par la DSI, mai à juillet 2027)

**Courriel du dirigeant d'une agence de Vannes (12 salariés), qui quittera le GIE le 31/12/2027** : « Je pars avec mes clients. Je veux l'export complet des 3 000 profils de voyageurs de mes entreprises clientes, avec leurs préférences, leurs cartes de fidélité et l'historique de leurs réservations. Ce sont mes données : c'est moi qui ai apporté ces clients. »

**Lettre de la directrice des achats d'un grand client (groupe industriel de 4 000 salariés), client d'une agence de Lille** : « Nous avons appris que nos nuitées servent à négocier les tarifs du programme hôtelier, dont profitent aussi d'autres entreprises, parfois nos concurrents. Nos données de déplacement ne doivent pas être utilisées à cette fin sans notre accord. Nous voulons savoir qui les utilise, et pour quoi faire. »

**Note de Mme Ophélie VARENGUEL, responsable des achats et partenariats** : « Pour renégocier le programme hôtelier de 2028, il me faut les nuitées de toutes les agences, par hôtel et par ville. Aujourd'hui, je dois demander les données à chaque agence ; seules 34 me les ont transmises pour 2026, chacune dans son format. »

**Note de Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données** : « Les grands clients nous demandent aussi des comparaisons avec les entreprises de leur secteur. Nous pourrions les leur fournir, si les agences acceptaient que leurs données soient analysées ensemble. »

**Constats de la DSI** : aucune règle commune ne dit qui peut utiliser les données des réservations et des profils, ni à quelles fins, ni ce qu'il advient des données d'une agence qui quitte le GIE. Personne n'est désigné responsable d'un domaine de données. Les contrats entre le GIE et ses membres ne disent rien des données ; chaque entreprise cliente a signé son contrat avec son agence. Mme Inès FAUCHERAND, déléguée à la protection des données, rappelle que les profils contiennent des données personnelles des voyageurs (identité, numéro de passeport, préférences).

### ANNEXE 2.4 – La proposition de TÉLIOVA pour les commissions hôtelières (note de Mme Ophélie VARENGUEL, responsable des achats et partenariats, juin 2027, et extraits de la proposition)

**A. Le problème**

- Le GIE a négocié un programme avec 2 100 hôtels : 300 hôtels appartenant à des groupes hôteliers, qui représentent la moitié des commissions, et 1 800 hôtels indépendants. En 2026, les voyageurs des agences ont effectué environ 150 000 séjours dans ces hôtels, pour environ 80 M€.
- Chaque hôtel doit au GIE une commission de 10 % du prix des nuitées **réellement effectuées** : rien n'est dû pour une réservation annulée à temps ou pour un voyageur qui ne se présente pas. Le GIE encaisse les commissions, en garde une part, qui finance son budget, et reverse le reste aux agences chaque trimestre.
- Chaque mois, les hôtels envoient un relevé des séjours effectués, chacun dans son format (tableur, document PDF, courriel) ; 600 hôtels indépendants n'en envoient aucun sans relance. Quatre personnes de mon équipe comparent à la main les relevés aux réservations du back-office, puis facturent les commissions aux hôtels.
- Sur les 8 M€ de commissions facturées aux hôtels pour 2026, 1,2 M€ étaient encore contestés ou impayés au 30/06/2027. Une commission est encaissée en moyenne 120 jours après le départ du client.
- Motifs des contestations : annulation ou non-présentation déclarée par l'hôtel 40 % ; nombre de nuitées différent (séjour raccourci ou prolongé) 30 % ; séjour réservé directement auprès de l'hôtel par le voyageur, hors de l'outil en ligne 20 % ; tarif différent 10 %. « Aujourd'hui, c'est l'hôtel qui dit si le client est venu », résume l'une de mes collaboratrices.

**B. Extraits de la proposition de TÉLIOVA, jeune entreprise nantaise créée en 2024**

« Nous proposons un **registre partagé des séjours**, fondé sur une chaîne de blocs privée et permissionnée. Le GIE, TÉLIOVA et les groupes hôteliers qui le souhaitent exploiteront chacun un nœud, qui détient une copie complète du registre ; les agences et les autres hôtels y accéderont par un portail en ligne exploité par TÉLIOVA.

Le registre sera alimenté automatiquement par chaque réservation d'hôtel de l'outil en ligne, puis par l'hôtel, qui y inscrira l'arrivée et le départ du client, par un connecteur relié à son logiciel de gestion hôtelière ou par une saisie dans le portail. Chaque inscription sera signée par son auteur et horodatée ; les inscriptions seront regroupées en blocs chaînés par leurs empreintes et validées par les nœuds selon une règle de consensus économe en énergie, sans minage. Le registre contiendra le nom du voyageur, son entreprise, l'hôtel, les dates et le prix du séjour. Tous les participants verront ainsi la même information, infalsifiable : il n'y aura plus de contestation.

Un **contrat automatisé**, programme inscrit dans le registre, calculera la commission dès l'inscription du départ du client et la prélèvera aussitôt sur le portefeuille de l'hôtel, en **jetons de monnaie électronique adossés à l'euro** (un jeton vaut un euro), émis par un établissement de monnaie électronique agréé, notre partenaire. Chaque hôtel alimentera son portefeuille à l'avance, par virement. Le GIE recevra les jetons, gardera sa part et reversera la leur aux agences, en jetons ; un prestataire de services sur crypto-actifs agréé, notre partenaire, conservera les jetons pour le compte du GIE et des agences et les échangera contre des euros à leur demande. Les commissions seront encaissées le jour du départ, au lieu de 120 jours. »

Coûts annoncés : 400 k€ de mise en place en 2028, raccordement à l'outil en ligne et au back-office compris ; un abonnement de 120 k€ par an ; des frais de 0,5 % des commissions réglées en jetons. Pour les hôtels : un connecteur à 2 000 € par hôtel, ou la saisie dans le portail, gratuite. TÉLIOVA propose de commencer par 30 hôtels volontaires.

**C. Avis recueillis**

- **Le directeur d'un hôtel indépendant de 40 chambres à Saint-Malo** : « Mon logiciel n'est relié à rien. Je ne vais pas ouvrir un portefeuille de jetons et y bloquer de l'argent d'avance pour payer 3 000 € de commissions par an. Et je ne saisirai pas chaque départ dans un portail de plus. »
- **Le responsable financier d'un groupe hôtelier (40 hôtels du programme)** : « Nos arrivées et nos départs sont dans notre logiciel ; nous pouvons les transmettre par une interface, avec ou sans registre. Nous réglons nos commissions une fois par mois, par un virement groupé, à toutes les agences de voyages ; nous ne changerons pas cela pour un seul réseau. »
- **La dirigeante d'une agence de Lille (70 salariés)** : « Je veux être payée plus vite, et en euros, sur mon compte bancaire. »

**D. L'alternative : une plateforme centralisée de rapprochement**

L'éditeur du progiciel de back-office et de facturation du GIE propose un module de rapprochement : les hôtels déposent chaque mois leurs séjours effectués dans un format commun, par une interface ou dans un fichier normalisé, ou les saisissent dans un portail ; le module les rapproche automatiquement des réservations, signale les écarts et suit chaque contestation jusqu'à son règlement ; toutes les opérations sont enregistrées dans un journal horodaté, consultable par l'hôtel et par l'agence concernés. Les commissions sont réglées par virement ou par prélèvement autorisé par l'hôtel. Mise en service en six mois ; 150 k€ de mise en place, puis 40 k€ par an.

### ANNEXE 2.5 – Les alertes de l'outil de réservation en ligne (note de M. Régis TALMONIER, responsable du centre d'assistance, août 2027)

**A. Les fraudes de 2026.** En 2026, 120 comptes de voyageurs de l'outil en ligne ont été utilisés par des fraudeurs, qui en avaient obtenu le mot de passe (mot de passe réutilisé sur un autre site, faux courriel). Ils ont servi à réserver 400 billets d'avion, aux noms d'autres personnes, revendus ensuite, pour environ 300 k€ facturés aux entreprises clientes. Sept fois sur dix, la fraude a été découverte après le départ, en moyenne 25 jours plus tard, quand l'entreprise cliente a contesté sa facture. Les règles actuelles de l'outil (alerte au-delà d'un montant, ou d'un nombre de réservations par jour) n'en ont repéré aucune.

**B. Le module proposé par l'éditeur.** L'éditeur de l'outil en ligne propose un module d'intelligence artificielle de détection des comportements anormaux. Fondé sur l'apprentissage automatique, il apprend, à partir de l'historique des connexions et des réservations, le comportement habituel de chaque voyageur (heures et lieux de connexion, appareils utilisés, destinations, délai avant le départ, prix, nom du passager) et de l'ensemble des voyageurs des clients de l'éditeur. Il attribue à chaque réservation un score de risque ; au-delà d'un seuil, la réservation est mise en attente et le centre d'assistance appelle le voyageur avant d'émettre le billet. Le module donne le score, mais pas la raison de l'alerte. Coût : 80 k€ par an.

**C. L'essai de mai et juin 2027.** Sur 40 000 réservations, le module a émis 300 alertes : 40 correspondaient à des fraudes, que le centre d'assistance a bloquées avant l'émission du billet ; les 260 autres concernaient des voyageurs de bonne foi (connexion de nuit depuis l'étranger, nouveau téléphone, réservation pour un collègue). Cinq fraudes n'ont pas été signalées par le module ; elles ont été découvertes ensuite. Chaque alerte a demandé environ 10 minutes de travail au centre d'assistance, de jour comme de nuit. Trente voyageurs de bonne foi n'ont pu obtenir leur billet qu'après plusieurs heures d'attente ; deux grands clients s'en sont plaints. Pendant l'essai, le seuil a été fixé par l'éditeur.

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Crypto-actifs | règlement (UE) 2023/1114 sur les marchés de crypto-actifs (MiCA), applicable depuis le 30/12/2024 ; ses dispositions sur les jetons se référant à des actifs et sur les jetons de monnaie électronique s'appliquent depuis le 30/06/2024 | encadre l'offre au public de crypto-actifs, l'émission de jetons stables, dont les jetons de monnaie électronique, qui visent à garder une valeur stable en se référant à une seule monnaie officielle et dont l'émetteur doit être agréé comme établissement de crédit ou établissement de monnaie électronique, ainsi que l'agrément et les obligations des prestataires de services sur crypto-actifs (conservation pour le compte de clients, échange contre des fonds…). La période transitoire des prestataires enregistrés sous l'ancien régime français a pris fin le 01/07/2026 : depuis le 02/07/2026, seuls les prestataires agréés selon MiCA peuvent exercer |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués – Vocabulaire* (2e édition) | norme de vocabulaire : elle définit les termes du domaine (registre distribué, bloc, nœud, consensus, contrat intelligent, jeton…) ; ce n'est pas une norme d'exigences |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, les données de référence, la sécurité, l'intégration et l'interopérabilité) autour de la gouvernance des données |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | il s'applique aux profils des voyageurs et à leurs réservations ; les données sont collectées pour des finalités déterminées et limitées à ce qui est nécessaire à ces finalités ; le prestataire qui traite des données personnelles pour le compte d'une organisation agit sur ses instructions, dans le cadre d'un contrat qui fixe les obligations de chacun |

### Travail à faire

Les données des voyages sont le premier actif commun du GIE : le plan « VÉLARDIS 2030 » promet aux grands clients des données fiables sur les déplacements de leurs salariés. Or chaque agence code ses clients à sa façon, les politiques voyage sont saisies deux fois, les billets non utilisés augmentent sans que personne ne sache bien pourquoi, les données sont restituées en tableur six semaines après le trimestre, personne ne sait à qui elles sont, les commissions hôtelières se rapprochent à la main et des fraudeurs réservent avec les comptes des voyageurs. Mme ARBOUZAC vous demande d'organiser les données des politiques voyage et des réservations, d'en tirer une analyse fiable des billets non utilisés et un outil de restitution, de proposer une gouvernance des données des voyages, d'apprécier la proposition de TÉLIOVA et le module de détection de la fraude. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Le modèle des politiques voyage et des réservations, et l'interopérabilité (4,5 points)**

a) À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des politiques voyage et des réservations, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez. Aucune requête n'est attendue.

b) Après avoir défini l'interopérabilité, proposez, à partir de l'annexe 2.1 A, trois mesures qui rendront cohérents les codes des entreprises clientes et les échanges entre la plateforme commune, les back-offices des agences et les outils de gestion des notes de frais des grands clients : un référentiel commun, des interfaces de programmation (API) et des formats ouverts. Pour chacune, précisez le niveau d'interopérabilité qu'elle traite et une condition organisationnelle de sa réussite. Aucun détail technique des échanges n'est attendu.

**2.2 – Les billets non utilisés et la restitution des données (4 points)**

a) Décrivez la chaîne de traitement des données qui produira chaque trimestre l'analyse des billets non utilisés, de la collecte à la restitution, en montrant à chaque étape une limite de l'annexe 2.2 qu'elle doit traiter.

b) Formulez trois constats argumentés tirés de l'annexe 2.2, puis appréciez l'affirmation du dirigeant de l'agence d'Amiens. Aucun calcul statistique n'est attendu.

c) Comparez les deux options de restitution de l'annexe 2.2 G selon trois critères, puis recommandez un outil décisionnel pour les agences et leurs grands clients. Proposez enfin la représentation visuelle qui montrerait le mieux les billets non utilisés par mode et par taille d'entreprise cliente, et justifiez-la. Aucune manipulation d'outil n'est attendue.

**2.3 – La gouvernance des données des voyages (1,5 point)**

Après avoir défini la gouvernance des données, proposez, à partir de l'annexe 2.3, celle des données des voyages entre le GIE, les agences et les entreprises clientes : trois rôles, chacun confié à un acteur du cas, et deux règles communes, chacune en réponse à une demande de l'annexe. Les bases légales, les droits des personnes et les obligations des parties au sens du RGPD ne sont pas à analyser.

**2.4 – Le registre partagé des commissions hôtelières (2 points)**

a) Après avoir défini un registre partagé fondé sur une chaîne de blocs, appréciez, à partir de l'annexe 2.4, l'opportunité de la proposition de TÉLIOVA au moyen d'une grille d'opportunité, comparez-la à l'alternative centralisée et concluez. Aucun développement n'est attendu, ni aucun traitement comptable ou fiscal des jetons.

b) Indiquez, en principe et d'après l'annexe 2.6, ce que le règlement MiCA encadre dans le règlement des commissions en jetons de monnaie électronique proposé par TÉLIOVA. Aucune analyse juridique n'est attendue.

**2.5 – L'intelligence artificielle de détection des comportements anormaux (1 point)**

Après avoir précisé à quelle famille de l'intelligence artificielle appartient le module proposé par l'éditeur, présentez, à partir de l'annexe 2.5, deux apports et deux limites de ce module pour la lutte contre la fraude aux comptes des voyageurs. La politique de sécurité de la plateforme n'est pas à traiter.
