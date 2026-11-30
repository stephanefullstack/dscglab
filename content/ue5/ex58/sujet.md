# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 58

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION COMMUN SUR « VÉLARDIS 2030 » ET PRÉPARER L'ARRIVÉE DE L'IA GÉNÉRATIVE CHEZ LES CONSEILLERS (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 1.2 – Ce qui change pour les agences (note de Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données, juillet 2027, et témoignages)

**A. Quatre évolutions du marché.**
1. **La vente directe des compagnies aériennes.** Plusieurs compagnies réservent une partie de leurs tarifs, souvent les moins chers, à leurs propres interfaces de vente. Depuis 2025, deux d'entre elles facturent en outre un supplément de 15 € par billet réservé par le système mondial de distribution. Seules deux compagnies sont reliées directement à notre outil commun ; pour les autres, les conseillers vont chercher le tarif sur le site de la compagnie et ressaisissent le dossier.
2. **Les plateformes de réservation en ligne.** Des plateformes proposent aux PME une offre gratuite : réservation en ligne, sans frais de service, rémunérée par les fournisseurs et par des services payants.
3. **Les assistants d'IA générative grand public.** Ils composent en quelques secondes un voyage complet (vols, train, hôtel) à partir d'une simple demande ; plusieurs voyageurs nous disent préparer leurs déplacements avec eux avant de réserver.
4. **Ce que veulent les clients.** Les entreprises veulent que leurs salariés réservent seuls, en ligne, les voyages simples ; elles veulent un conseiller pour les voyages complexes (plusieurs pays, groupes, salons) et pour les imprévus (grève, annulation, voyageur bloqué).

**B. Quelques chiffres.**

| Indicateur | 2024 | 2025 | 2026 |
|---|---|---|---|
| Réservations | 900 000 | 930 000 | 950 000 |
| Part des réservations faites dans l'outil en ligne commun | 60 % | 64 % | 68 % |
| Frais de service moyens par réservation faite en ligne | 30 € | 28 € | 26 € |
| Frais de service moyens par réservation faite par un conseiller | 50 € | 50 € | 50 € |
| Part des tarifs aériens publiés par les compagnies qui sont disponibles dans l'outil commun | 95 % | 85 % | 75 % |

En 2026, le chiffre d'affaires cumulé des agences (58 M€) se compose de frais de service pour environ 32 M€ et de commissions pour environ 26 M€.

**Entreprises clientes perdues et gagnées en 2025 et 2026, par taille**

| Taille de l'entreprise cliente | Clientes à la fin de 2024 | Perdues en 2025-2026 | Gagnées en 2025-2026 | Clientes à la fin de 2026 |
|---|---|---|---|---|
| PME (moins de 250 salariés) | 2 150 | 300 | 150 | 2 000 |
| Entreprises de 250 à 1 000 salariés | 340 | 20 | 35 | 355 |
| Grands clients (plus de 1 000 salariés) | 40 | 0 | 5 | 45 |
| **Total** | **2 530** | **320** | **190** | **2 400** |

Les PME perdues sont presque toutes parties vers des plateformes gratuites. Les entreprises gagnées citent l'assistance jour et nuit, le conseil pour les voyages complexes et, pour les grands clients, les données sur les déplacements de leurs salariés.

**C. Témoignages recueillis en juin 2027.**

**La dirigeante d'une agence de Lille (70 salariés)** : « Nos grands clients ne nous paient pas pour poser une réservation que leurs salariés font seuls en dix minutes. Ils nous paient quand tout se complique. Si l'IA fait le travail répétitif, mes conseillers feront enfin ce que les clients attendent d'eux. Il faut y aller vite, avant les plateformes. »

**Le dirigeant d'une agence de La Roche-sur-Yon (6 salariés)** : « Mes clients sont des PME. Chaque fois que l'un d'eux réserve en ligne, je touche la moitié de ce que me rapporte un dossier fait par mes conseillers. Et maintenant on me parle d'une IA qui ferait leur travail. Qui paiera cet outil ? Ma cotisation va encore monter, pour un projet pensé pour les grandes agences. »

**Une conseillère voyage d'une agence de Rennes, 20 ans de métier** : « Le voyage simple, je le fais de moins en moins. Mes journées, ce sont les changements de dernière minute, les tarifs introuvables dans l'outil et les clients qui appellent parce qu'un assistant sur leur téléphone leur a promis un prix qui n'existe pas. »

### ANNEXE 1.3 – Le système d'information commun et sa gouvernance (constats de la DSI, juillet 2027)

**A. Le parcours d'une réservation, de la demande au reporting.**

| Étape | Qui agit | Outils utilisés | Ce qui se passe aujourd'hui |
|---|---|---|---|
| 1. Demande | voyageur, ou conseiller de l'agence | outil de réservation en ligne (68 % des réservations) ; sinon courriel ou téléphone, puis outil commercial de l'agence | les demandes reçues par courriel ou par téléphone sont notées dans l'outil commercial de l'agence, qui tient aussi ses propres profils de voyageurs : environ 40 000 profils existent à la fois dans l'outil en ligne commun et dans les outils commerciaux des agences, souvent avec des différences (téléphone, cartes de fidélité, préférences) |
| 2. Réservation | voyageur ou conseiller | outil de réservation en ligne, relié au système mondial de distribution, aux interfaces directes et aux hôtels du programme ; sites des compagnies non reliées | quand le tarif n'est pas dans l'outil, le conseiller réserve sur le site de la compagnie, puis ressaisit le dossier dans l'outil |
| 3. Contrôle par le mid-office | équipe du mid-office et conseillers | mid-office commun | le mid-office contrôle chaque dossier et applique la politique voyage du client ; en 2026, 30 % des dossiers (un dossier par réservation) sont tombés dans une file traitée à la main (donnée manquante, réservation faite hors de l'outil, accord du responsable du voyageur attendu) |
| 4. Facturation | agences | progiciel de back-office et de facturation du GIE (34 agences) ; progiciel propre (4 agences) | pour 34 agences, les dossiers passent automatiquement dans le progiciel ; les quatre autres reçoivent chaque soir un fichier qu'elles ressaisissent en partie dans leur propre progiciel |
| 5. Reporting | équipe de l'offre aux entreprises | extractions en tableur | chaque trimestre, l'équipe extrait les données de l'outil en ligne et des back-offices et les assemble en tableur ; les grands clients reçoivent leur rapport environ six semaines après la fin du trimestre, sans les réservations des quatre agences qui gardent leur progiciel |

**B. La gouvernance du système d'information commun.**
- Les demandes d'évolution arrivent à la DSI par courriel, envoyées par chaque agence à la personne qu'elle connaît. En 2026, la DSI en a reçu 240, venues de 31 agences ; 60 ont été réalisées.
- Sur ces 60 évolutions, 40 ont été demandées par les six plus grandes agences, qui font 45 % des réservations. Les 20 plus petites agences ont envoyé 25 demandes ; 3 ont été réalisées.
- Aucune règle écrite ne dit qui décide, ni selon quels critères. « Celui qui appelle le plus souvent obtient ce qu'il veut », résume un chef de projet de la DSI.
- Le conseil des membres reçoit chaque année, avec le budget du GIE, la liste des dépenses du système d'information (7 M€ en 2026), sans aucun indicateur sur le service rendu, l'avancement des projets ou la satisfaction des agences.
- En 2026, deux projets ont été lancés pour une seule agence : un connecteur entre le mid-office et l'outil commercial d'une agence (150 k€) et un portail de reporting réservé aux clients d'une autre agence (100 k€). Les autres agences l'ont appris par le compte rendu de l'assemblée des membres.
- Le plan « VÉLARDIS 2030 » ne dit rien du système d'information, hormis l'assistant d'IA générative.

### ANNEXE 1.4 – Le projet d'assistant d'IA générative des conseillers (note de M. Julien CASTELBRAN, responsable des études et du mid-office à la DSI, août 2027)

**A. Les usages prévus.** L'assistant serait un service d'IA générative proposé par un éditeur, sous abonnement, intégré au mid-office pour qu'il puisse lire les dossiers et les politiques voyage. Quatre usages sont prévus :
1. rédiger les **propositions de voyage** envoyées par les conseillers aux voyageurs, à partir de la demande et des tarifs trouvés dans l'outil ;
2. préparer la **réponse aux questions des voyageurs** sur la politique voyage de leur entreprise (« ai-je droit à la première classe sur ce trajet ? ») ;
3. préparer les **modifications** d'un dossier (changement de date, d'hôtel) ;
4. **résumer un dossier** pour le centre d'assistance, quand un voyageur appelle en urgence.

**B. Le compte rendu de l'essai (mars à mai 2027).** L'essai a duré trois mois dans trois agences volontaires, avec 40 conseillers, sur un assistant de démonstration fourni par l'éditeur. Environ 2 000 propositions de voyage ont été préparées avec l'assistant.

| Constat | Résultat |
|---|---|
| Temps de préparation d'une proposition de voyage | 20 minutes en moyenne sans l'assistant, 8 minutes avec |
| Temps de préparation du résumé d'un dossier pour le centre d'assistance | 10 minutes sans l'assistant, 2 minutes avec |
| Temps gagné | environ 5 heures par conseiller et par semaine, selon les conseillers interrogés |
| Conseillers qui souhaitent continuer | 30 sur 40 ; quatre disent craindre pour leur emploi |
| Erreurs relevées | une proposition a annoncé un tarif qui n'existait pas ; le voyageur l'a signalé avant de réserver. Une réponse a appliqué à tort une règle de politique voyage (classe affaires accordée à un voyageur qui n'y avait pas droit) et elle a été envoyée au voyageur sans relecture. Un conseiller, pour aller plus vite un jour d'affluence, a collé les noms, les numéros de passeport et les itinéraires de 15 voyageurs dans un assistant grand public gratuit, hors de tout contrat. |

Aucune règle d'usage n'avait été écrite pour l'essai ; chaque agence a fait comme elle l'entendait.

**C. Les coûts prévus pour un déploiement aux 520 conseillers, sur trois ans (2028 à 2030), en milliers d'euros.**

| Poste | Montant |
|---|---|
| Abonnements à l'assistant (environ 32 € par conseiller et par mois) | 200 k€ par an |
| Intégration de l'assistant au mid-office par l'ESN | 300 k€, en 2028 |
| Formation des conseillers, facturée par l'éditeur | 100 k€, en 2028 |
| Supervision et gouvernance à la DSI (suivi des usages, revue des erreurs, paramétrage), en temps de l'équipe | 50 k€ par an |
| Temps des référents des agences (un référent par agence, qui accompagne ses collègues), estimé | 50 k€ par an |

Le temps que les conseillers passeront à relire les contenus produits par l'assistant n'est pas chiffré. L'éditeur se réserve le droit de revoir le prix des abonnements chaque année.

**D. L'intégration par l'ESN.**
- Le mid-office est maintenu depuis 2019 par ALDERVINE Services, une ESN, dans le cadre d'un contrat **en régie** : six ingénieurs facturés au temps passé, dont la DSI dirige les travaux (0,9 M€ en 2026). En 2026, les évolutions du mid-office avaient été estimées à 1 000 jours ; 1 250 jours ont été facturés.
- Pour l'assistant, ALDERVINE Services a décrit en douze pages ce qu'il faut construire : un connecteur entre le mid-office et l'assistant pour les quatre usages, le filtrage des données transmises à l'assistant et le journal des demandes. Elle propose de le réaliser « dans la régie actuelle, au fil de l'eau ». Le déploiement dans les agences est prévu à partir de janvier 2028.
- Aucun contrat n'est rédigé pour cette intégration. Le contrat de régie actuel ne prévoit aucun niveau de service et ne dit pas à qui appartiennent les développements ; le code du mid-office est conservé sur les serveurs de l'ESN.
- Questions ouvertes : le connecteur sera utilisé jour et nuit par le centre d'assistance, alors que l'ESN n'intervient qu'aux heures de bureau ; pour ses essais, l'ESN a demandé une copie de 10 000 dossiers réels de voyageurs ; les dossiers contiennent les tarifs négociés par le GIE avec les compagnies et les hôtels.
- Aucune procédure de choix d'un prestataire n'est à organiser : l'intégration sera confiée à ALDERVINE Services.

### ANNEXE 1.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique | modèle d'alignement stratégique (SAM), J. C. Henderson et N. Venkatraman, *IBM Systems Journal*, 1993 | modèle théorique : cohérence à rechercher entre la stratégie de l'organisation, la stratégie des technologies de l'information, l'organisation et ses processus, et l'infrastructure du SI ; la technologie peut aussi ouvrir des choix stratégiques nouveaux |
| Gouvernance du système d'information | COBIT 2019, ISACA | référentiel de gouvernance et de management de l'information et des technologies, ni norme ni logiciel ; distingue la gouvernance (évaluer, diriger, surveiller) du management |
| Tableau de bord du système d'information | IT Balanced Scorecard, W. Van Grembergen, 2001 | modèle théorique qui applique au SI le tableau de bord prospectif, en plusieurs axes équilibrés (contribution à l'organisation, utilisateurs, processus, orientation future) |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (« AI Act »), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 | approche par les risques. Depuis le 2 février 2025, certaines pratiques sont interdites et les organisations qui utilisent des systèmes d'IA doivent assurer un niveau suffisant de maîtrise de l'IA de leur personnel. Depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui échangent avec une IA, marquage des contenus générés). Les obligations relatives aux systèmes à haut risque (recrutement, évaluation des salariés, évaluation de la solvabilité des personnes…) s'appliqueront à compter du 2 décembre 2027 |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | le prestataire qui traite des données personnelles pour le compte d'une organisation agit sur ses instructions, dans le cadre d'un contrat qui fixe les obligations de chacun |

### Travail à faire

Le plan « VÉLARDIS 2030 » demande au GIE de garder ses clients face à la vente directe et aux plateformes, et de transformer le travail des conseillers. Or le système d'information commun n'a jamais été relié au plan, ses évolutions se décident sans règle, son parcours de réservation multiplie les ressaisies, et le projet d'assistant d'IA générative arrive sans règles d'usage, sans coût complet et sans contrat. Mme ARBOUZAC vous demande d'analyser les effets du marché sur le modèle des agences et d'en tirer les orientations du SI, de proposer une gouvernance du SI commun et le tableau de bord du conseil des membres, de cartographier le parcours et de cadrer l'assistant d'IA générative, d'en établir le coût total de possession, enfin de préparer le contrat de son intégration. Vous mobiliserez pour cela les annexes 1.1 à 1.5 ainsi que vos connaissances professionnelles.

**1.1 – Les effets du marché sur le modèle des agences et les orientations du système d'information (3,5 points)**

a) Analysez, à partir de l'annexe 1.2, les effets des évolutions du marché et des technologies sur le modèle économique des agences et du GIE : les sources de revenus, le rôle du conseiller et la dépendance aux compagnies aériennes. Appuyez votre analyse sur les chiffres de l'annexe.

b) Après avoir défini l'alignement stratégique du système d'information, proposez trois orientations du système d'information commun alignées sur le plan « VÉLARDIS 2030 », chacune justifiée par un objectif du plan et par un constat des annexes. Aucun chiffrage n'est demandé.

**1.2 – La gouvernance du système d'information commun et le tableau de bord du conseil des membres (3 points)**

a) Après avoir défini la gouvernance du système d'information, proposez, à partir de l'annexe 1.3, une gouvernance du SI commun qui associe les agences membres et arbitre entre leurs demandes : les instances, le rôle de chaque acteur et une règle d'arbitrage. Montrez ce que votre proposition change pour les deux projets lancés en 2026 pour une seule agence.

b) Construisez le tableau de bord du système d'information présenté au conseil des membres : quatre axes, dont un axe ESG, et un indicateur par axe, chacun précisé par sa formule, sa source, sa fréquence, sa cible et l'objectif du plan qu'il sert.

**1.3 – La cartographie du parcours et l'assistant d'IA générative (3,5 points)**

a) Établissez, à partir des annexes 1.1 et 1.3, la cartographie fonctionnelle et applicative simplifiée du parcours « demande → réservation → contrôle par le mid-office → facturation → reporting », présentée en couches (métier, fonctionnelle, applicative), et repérez-y trois zones de rupture, chacune avec sa conséquence pour les agences ou pour les clients. Il n'est demandé ni modèle des données, ni solution technique des échanges.

b) Après avoir défini l'IA générative en la distinguant de l'apprentissage automatique, présentez, à partir de l'annexe 1.4, deux opportunités et deux limites de l'assistant pour le GIE, puis trois règles de gouvernance de son usage, chacune en réponse à un constat de l'essai. Situez en principe l'assistant au regard de l'AI Act, d'après l'annexe 1.5, sans analyse juridique.

c) Analysez les effets de l'assistant sur le métier de conseiller voyage : les tâches, les compétences, et la responsabilité en cas d'erreur. La gestion des compétences n'est pas à traiter.

**1.4 – Le coût total de possession de l'assistant (2 points)**

a) Après avoir défini le coût total de possession, calculez de tête, à partir de l'annexe 1.4, celui de l'assistant sur trois ans, en distinguant les coûts directs et les coûts cachés, et commentez le résultat.

b) Proposez deux leviers de maîtrise de ce coût, chacun suivi par un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul actualisé ni aucune analyse d'écarts n'est demandé.

**1.5 – Le contrat d'intégration de l'assistant avec l'ESN (2 points)**

a) Après avoir présenté la régie, le forfait et le contrat de centre de services, recommandez, à partir de l'annexe 1.4, le type de contrat adapté à l'intégration de l'assistant par ALDERVINE Services, en le justifiant.

b) Indiquez quatre clauses à prévoir dans ce contrat (niveaux de service ; confidentialité ; traitement des données des voyageurs pour le compte du GIE ; propriété et réversibilité des développements), chacune avec le risque qu'elle couvre dans le cas. Aucune analyse juridique détaillée n'est attendue.
